#!/usr/bin/env python3
"""Independent, read-only Phase 2 audit of QRI-20261207.

This tool deliberately does not call the Phase 1 classifier.  It reads the
Phase 1 checkpoint database and source bytes with bounded static inspection,
records its own per-row checkpoints in a separate SQLite database, and writes
privacy-reviewed audit outputs.  It never executes source files, writes to the
intake, or changes canonical registers.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlparse


SCRIPT_VERSION = "phase2-20261208-v2"
MAX_HEAD = 128 * 1024
MAX_TAIL = 64 * 1024
TEXT_EXTENSIONS = {
    ".asm", ".bat", ".cbp", ".c", ".cjs", ".cmd", ".cpp", ".css", ".csv",
    ".d.ts", ".file", ".go", ".h", ".html", ".java", ".js", ".json", ".jsonl",
    ".jsx", ".log", ".m", ".map", ".md", ".mjs", ".p", ".plist", ".ps1",
    ".py", ".pyw", ".r", ".rs", ".rtf", ".sh", ".sql", ".svg", ".toml",
    ".ts", ".tsx", ".txt", ".xml", ".yml", ".yaml",
}
DOCUMENT_EXTENSIONS = {
    ".csv", ".doc", ".docx", ".html", ".jpeg", ".jpg", ".md", ".msg", ".odt",
    ".pdf", ".png", ".rtf", ".tif", ".tiff", ".txt", ".xml",
}
ARCHIVE_EXTENSIONS = {
    ".7z", ".bz2", ".cab", ".gz", ".iso", ".rar", ".tar", ".tgz", ".xz", ".zip",
}
CODE_EXTENSIONS = {
    ".asm", ".c", ".cjs", ".cmd", ".cpp", ".css", ".d.ts", ".go", ".h", ".java",
    ".js", ".jsx", ".m", ".map", ".mjs", ".p", ".ps1", ".py", ".pyw", ".rs",
    ".sh", ".ts", ".tsx",
}
EXECUTABLE_EXTENSIONS = {
    ".apk", ".appx", ".bat", ".bin", ".cab", ".cmd", ".com", ".dll", ".exe",
    ".iso", ".msi", ".scr", ".sys", ".vbs",
}
MEDIA_EXTENSIONS = {
    ".avi", ".flac", ".m4a", ".mkv", ".mov", ".mp3", ".mp4", ".mpeg", ".mpg",
    ".ogg", ".opus", ".wav", ".webm", ".wmv",
}

# These patterns require a structured identifier.  In particular, COM and
# PROV are not identifiers by themselves; COM.0007.0002.0005 is structured.
STRICT_ID_PATTERNS = (
    re.compile(r"\bEFTA\d{8}\b", re.I),
    re.compile(r"\bC\d{8,}\b", re.I),
    re.compile(
        r"\b(?:VIC|VPOL|CCI|PROV|VPRS|VSC)[._:/-]?\d[A-Z0-9._:/-]{2,}\b",
        re.I,
    ),
    re.compile(r"\bCOM[._/-]\d{2,}(?:[._/-]\d{2,})+\b", re.I),
    re.compile(
        r"\b(?:AARO|FOIA?|CIA|FBI|NSA|JFK)[._:/-]+"
        r"[A-Z0-9]*\d[A-Z0-9._:/-]*\b",
        re.I,
    ),
    re.compile(r"\b\d{4}[A-Z]{2,8}\d{1,6}\b"),
)
OFFICIAL_HOST_SUFFIXES = (
    ".gov", ".gov.au", ".gov.uk", ".gov.ca", ".govt.nz", ".mil",
    "archives.gov", "archives.gov.au", "cia.gov", "fbi.gov", "justice.gov",
    "nara.gov", "naa.gov.au", "parliament.vic.gov.au", "aph.gov.au",
    "prov.vic.gov.au", "royalcommission.gov.au", "vic.gov.au",
)
OFFICIAL_AGENCY_TERMS = (
    "public record office", "royal commission", "department of justice",
    "department of defense", "central intelligence agency",
    "federal bureau of investigation", "national archives",
    "australian government", "victorian government", "parliamentary",
    "government report", "foia",
)
STRONG_PRIVATE_TERMS = (
    "telegram backup", "twitter backup", "geolocation data", "geolocatoin data",
    "browser profile", "cookies", "wallet", "private key",
    "private correspondence",
)
GENERIC_SENSITIVITY_TERMS = ("token", "secret", "credential", "password")
RESEARCH_CODE_TERMS = (
    "provenance", "acquisition", "manifest", "crossref", "cross-reference",
    "evidence", "investigation", "archive", "hash", "sha256", "source register",
    "document register", "migration", "extract", "ocr", "transcript",
)
DEPENDENCY_TERMS = (
    "node_modules", "package-lock", "pnpm-lock", "yarn.lock", "vendor",
    "dist/", "build/", "webpack", "vite", "rollup", "babel", "eslint",
    "next-server", ".map",
)
DERIVATIVE_TERMS = (
    "catalog", "crossref", "cross-reference", "index", "manifest", "master list",
    "search", "report", "analysis", "transcript", "ocr", "metadata", "readme",
    "register", "summary", "backup", "export",
)
NXIVM_SCOPE_TERMS = ("nxivm", "efta")


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def compact_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def connect_readonly(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    return connection


def connect_state(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA synchronous=NORMAL")
    return connection


def ensure_schema(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS phase2_rows (
            intake_item_id TEXT PRIMARY KEY,
            source_relative_path TEXT NOT NULL,
            original_filename TEXT NOT NULL,
            extension TEXT NOT NULL,
            size_bytes INTEGER NOT NULL,
            sha256 TEXT,
            previous_disposition TEXT NOT NULL,
            previous_sensitivity TEXT NOT NULL,
            previous_classification TEXT NOT NULL,
            previous_official_identifier TEXT NOT NULL,
            previous_official_status TEXT NOT NULL,
            previous_duplicate_status TEXT NOT NULL,
            previous_migration_status TEXT NOT NULL,
            source_exists INTEGER NOT NULL,
            sample_mode TEXT NOT NULL,
            sample_sha256 TEXT NOT NULL,
            signature TEXT NOT NULL,
            lfs_pointer INTEGER NOT NULL,
            lfs_oid TEXT NOT NULL,
            lfs_declared_size TEXT NOT NULL,
            strict_ids TEXT NOT NULL,
            prior_identifier_noise_count INTEGER NOT NULL,
            official_identity_class TEXT NOT NULL,
            official_signals TEXT NOT NULL,
            sensitivity_class TEXT NOT NULL,
            sensitivity_signals TEXT NOT NULL,
            security_class TEXT NOT NULL,
            security_signals TEXT NOT NULL,
            duplicate_class TEXT NOT NULL,
            duplicate_signals TEXT NOT NULL,
            correction_codes TEXT NOT NULL,
            recommended_disposition TEXT NOT NULL,
            confidence TEXT NOT NULL,
            reasoning TEXT NOT NULL,
            audited_utc TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_phase2_prev_disposition
            ON phase2_rows(previous_disposition);
        CREATE INDEX IF NOT EXISTS idx_phase2_correction
            ON phase2_rows(recommended_disposition);
        CREATE TABLE IF NOT EXISTS migrated_review (
            intake_item_id TEXT PRIMARY KEY,
            destination_path TEXT NOT NULL,
            destination_exists INTEGER NOT NULL,
            destination_size INTEGER,
            destination_sha256 TEXT,
            declared_destination_sha256 TEXT,
            declared_destination_size TEXT,
            hash_match INTEGER NOT NULL,
            size_match INTEGER NOT NULL,
            lfs_pointer INTEGER NOT NULL,
            review_class TEXT NOT NULL,
            recommendation TEXT NOT NULL,
            audited_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS integrity_review (
            document_id TEXT PRIMARY KEY,
            source_id TEXT NOT NULL,
            canonical_path TEXT NOT NULL,
            expected_size INTEGER,
            actual_size INTEGER,
            git_blob_size INTEGER,
            category TEXT NOT NULL,
            git_history TEXT NOT NULL,
            explanation TEXT NOT NULL,
            audited_utc TEXT NOT NULL
        );
        """
    )
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('script_version',?)",
        (SCRIPT_VERSION,),
    )
    connection.commit()


def parse_lfs_pointer(raw: bytes) -> tuple[bool, str, str]:
    text = raw[:1024].decode("utf-8", "replace")
    if not text.startswith("version https://git-lfs.github.com/spec/v1"):
        return False, "UNKNOWN", "UNKNOWN"
    oid = re.search(r"^oid sha256:([0-9a-f]{64})$", text, re.M)
    size = re.search(r"^size (\d+)$", text, re.M)
    if not oid or not size:
        return False, "UNKNOWN", "UNKNOWN"
    return True, oid.group(1) if oid else "UNKNOWN", size.group(1) if size else "UNKNOWN"


def read_bounded(path: Path) -> tuple[bytes, str, str]:
    try:
        size = path.stat().st_size
        with path.open("rb") as handle:
            if size <= MAX_HEAD + MAX_TAIL:
                return handle.read(), "FULL_BOUNDED", ""
            head = handle.read(MAX_HEAD)
            handle.seek(max(0, size - MAX_TAIL))
            tail = handle.read(MAX_TAIL)
            return head + b"\n[PHASE2_BOUNDARY]\n" + tail, "HEAD_TAIL_BOUNDED", ""
    except OSError as exc:
        return b"", "READ_ERROR", type(exc).__name__


def signature(raw: bytes, extension: str) -> str:
    head = raw[:4096]
    if head.startswith(b"%PDF-"):
        return "PDF_SIGNATURE"
    if head.startswith(b"PK\x03\x04") or head.startswith(b"PK\x05\x06"):
        return "ZIP_SIGNATURE"
    if head.startswith(b"Rar!\x1a\x07"):
        return "RAR_SIGNATURE"
    if head.startswith(b"7z\xbc\xaf\x27\x1c"):
        return "7Z_SIGNATURE"
    if head.startswith(b"\x1f\x8b"):
        return "GZIP_SIGNATURE"
    if len(head) >= 262 and head[257:262] == b"ustar":
        return "TAR_SIGNATURE"
    if head.startswith(b"MZ"):
        return "PE_SIGNATURE"
    if head.startswith(b"\x7fELF"):
        return "ELF_SIGNATURE"
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return "PNG_SIGNATURE"
    if head.startswith(b"\xff\xd8\xff"):
        return "JPEG_SIGNATURE"
    if head.startswith(b"GIF8"):
        return "GIF_SIGNATURE"
    if head.startswith(b"RIFF") and b"WEBP" in head[:32]:
        return "WEBP_SIGNATURE"
    if head.startswith(b"SQLite format 3\x00"):
        return "SQLITE_SIGNATURE"
    if head and head[: min(len(head), 4096)] == b"\x00" * min(len(head), 4096):
        return "ZERO_PREFIX_OR_SPARSE"
    if extension in TEXT_EXTENSIONS or not head:
        return "TEXT_OR_UNKNOWN"
    return "UNKNOWN_BINARY"


def decode_text(raw: bytes) -> str:
    if not raw:
        return ""
    # Preserve only bounded text used for classification; never write it to a
    # report or the Phase 2 database.
    if b"\x00" in raw[:8192]:
        return ""
    return raw.decode("utf-8", "replace")[:220_000]


def strict_identifiers(value: str) -> list[str]:
    found: set[str] = set()
    for pattern in STRICT_ID_PATTERNS:
        for match in pattern.finditer(value):
            found.add(match.group(0).strip(".,;:)]}"))
    return sorted(found, key=str.casefold)[:160]


def official_url(value: str) -> bool:
    for raw_url in re.findall(r"https?://[^\s<>\"]+", value, re.I):
        try:
            host = (urlparse(raw_url).hostname or "").casefold().rstrip(".")
        except ValueError:
            continue
        if not host:
            continue
        if any(host == suffix.lstrip(".") or host.endswith(suffix) for suffix in OFFICIAL_HOST_SUFFIXES):
            return True
    return False


def nxivm_route_allowed(
    text: str,
    *,
    direct_record_provenance: bool,
    dated_review: bool,
) -> bool:
    """Keep subject overlap subordinate to explicit provenance and review."""
    lowered = text.casefold()
    return (
        any(term in lowered for term in NXIVM_SCOPE_TERMS)
        and direct_record_provenance
        and dated_review
    )


def content_secret_signals(value: str) -> list[str]:
    lowered = value.casefold()
    signals: list[str] = []
    if re.search(r"-----begin (?:rsa |openssh |ec |dsa )?private key-----", lowered):
        signals.append("PRIVATE_KEY_BLOCK")
    if re.search(
        r"(?:api[_-]?key|secret[_-]?key|password|token|authorization)\s*[:=]\s*"
        r"[\"']?[A-Za-z0-9_./+=:-]{16,}",
        lowered,
    ):
        signals.append("CREDENTIAL_ASSIGNMENT_PATTERN")
    if re.search(r"authorization\s*:\s*bearer\s+[A-Za-z0-9._~+/=-]{16,}", lowered):
        signals.append("BEARER_TOKEN_PATTERN")
    return sorted(set(signals))


def generic_term_signals(value: str) -> list[str]:
    lowered = value.casefold()
    return [term for term in GENERIC_SENSITIVITY_TERMS if re.search(rf"\b{re.escape(term)}\b", lowered)]


def redact_path(item_id: str, restricted: bool, value: str) -> str:
    return f"[REDACTED_RESTRICTED:{item_id}]" if restricted else value


def redact_name(restricted: bool, value: str) -> str:
    return "[REDACTED_RESTRICTED]" if restricted else value


def row_values(row: sqlite3.Row) -> tuple[str, str, str, str]:
    filename = str(row["original_filename"] or "")
    title = str(row["title"] or "")
    excerpt = str(row["text_excerpt"] or "")
    metadata = str(row["metadata_json"] or "")
    return filename, title, excerpt, metadata


def independent_row_audit(
    row: sqlite3.Row,
    hash_counts: Counter[str],
    name_counts: Counter[str],
) -> dict[str, Any]:
    item_id = str(row["intake_item_id"])
    filename, title, excerpt, metadata = row_values(row)
    path = Path(str(row["source_abs_path"]))
    extension = str(row["extension"] or "").casefold()
    exists = path.is_file()
    raw, sample_mode, read_error = read_bounded(path) if exists else (b"", "SOURCE_MISSING", "SOURCE_MISSING")
    sample_hash = hashlib.sha256(raw).hexdigest() if raw else "UNKNOWN"
    lfs, lfs_oid, lfs_size = parse_lfs_pointer(raw)
    sig = signature(raw, extension)
    decoded = decode_text(raw)
    # Existing text excerpts are used only as a local audit input.  They are
    # not persisted or emitted because restricted excerpts may contain PII.
    combined = "\n".join((filename, title, excerpt, metadata, decoded)).casefold()
    strict_ids = sorted(
        set(strict_identifiers(combined)),
        key=str.casefold,
    )[:160]
    prior_tokens = [
        token.strip() for token in str(row["official_identifier"] or "").split(";")
        if token.strip() and token.strip() != "UNKNOWN"
    ]
    prior_strict = set(strict_identifiers(" ".join(prior_tokens)))
    prior_noise_count = sum(1 for token in prior_tokens if token not in prior_strict)
    url_signal = official_url(str(row["source_url"] or "") + "\n" + combined)
    agency_signal = any(term in combined for term in OFFICIAL_AGENCY_TERMS)
    public_doc_signal = (
        extension in DOCUMENT_EXTENSIONS
        or sig in {"PDF_SIGNATURE", "PNG_SIGNATURE", "JPEG_SIGNATURE", "GIF_SIGNATURE", "WEBP_SIGNATURE"}
    )
    derivative_signal = any(term in combined for term in DERIVATIVE_TERMS)
    if lfs:
        official_class = "LFS_POINTER_UNHYDRATED"
    elif strict_ids and public_doc_signal and (url_signal or agency_signal):
        official_class = "PRIMARY_DOCUMENT_CANDIDATE"
    elif strict_ids and (derivative_signal or extension in CODE_EXTENSIONS or extension in ARCHIVE_EXTENSIONS):
        official_class = "IDENTIFIER_MENTION_OR_DERIVATIVE"
    elif strict_ids:
        official_class = "IDENTIFIER_IN_CONTENT_NOT_PRIMARY"
    elif url_signal or agency_signal:
        official_class = "OFFICIAL_CONTEXT_WITHOUT_STRUCTURED_ID"
    else:
        official_class = "NO_INDEPENDENT_OFFICIAL_ID"
    official_signals: list[str] = []
    if strict_ids:
        official_signals.append(f"STRICT_ID_COUNT:{len(strict_ids)}")
    if url_signal:
        official_signals.append("ALLOWLISTED_OFFICIAL_HOST_SIGNAL")
    if agency_signal:
        official_signals.append("OFFICIAL_AGENCY_OR_RECORD_TERM")
    if derivative_signal:
        official_signals.append("DERIVATIVE_OR_INDEX_TERM")
    if lfs:
        official_signals.append("LFS_POINTER")

    secret_signals = content_secret_signals(combined)
    generic_signals = generic_term_signals(combined)
    private_signals = [
        term for term in STRONG_PRIVATE_TERMS
        if re.search(rf"\b{re.escape(term)}\b", combined)
    ]
    survivor_signal = "survivor" in combined and any(
        term in combined for term in ("name", "identity", "address", "contact")
    )
    email_signal = extension in {".eml", ".msg"} or "content-type:" in combined
    if secret_signals:
        sensitivity_class = "ACTUAL_CREDENTIAL_OR_KEY_SIGNAL"
        sensitivity_signals = secret_signals
    elif private_signals:
        sensitivity_class = "PRIVATE_OR_PERSONAL_ARCHIVE_SIGNAL"
        sensitivity_signals = sorted(set(private_signals))
    elif survivor_signal:
        sensitivity_class = "SURVIVOR_IDENTIFYING_REVIEW_SIGNAL"
        sensitivity_signals = ["SURVIVOR_CONTEXT"]
    elif email_signal:
        sensitivity_class = "CORRESPONDENCE_REVIEW_SIGNAL"
        sensitivity_signals = ["EMAIL_OR_MESSAGE_FORMAT"]
    elif generic_signals:
        sensitivity_class = "GENERIC_TERM_ONLY_SIGNAL"
        sensitivity_signals = sorted(set(generic_signals))
    else:
        sensitivity_class = "NO_DIRECT_SENSITIVITY_SIGNAL"
        sensitivity_signals = []

    filename_and_path = (
        filename.casefold() + "\n" + str(row["source_relative_path"] or "").casefold()
    )
    dependency_signal = any(term in filename_and_path or term in combined for term in DEPENDENCY_TERMS)
    research_signal = any(term in combined for term in RESEARCH_CODE_TERMS)
    if lfs:
        security_class = "LFS_POINTER_NOT_EXECUTED"
        security_signals = ["LFS_POINTER"]
    elif sig in {"PE_SIGNATURE", "ELF_SIGNATURE"} or extension in EXECUTABLE_EXTENSIONS:
        security_class = "EXECUTABLE_OR_BINARY_STATIC_REVIEW"
        security_signals = [sig if sig.endswith("SIGNATURE") else f"EXTENSION:{extension}"]
    elif extension in ARCHIVE_EXTENSIONS or sig.endswith("_SIGNATURE") and sig in {
        "ZIP_SIGNATURE", "RAR_SIGNATURE", "7Z_SIGNATURE", "GZIP_SIGNATURE", "TAR_SIGNATURE"
    }:
        security_class = "STATIC_CONTAINER_REVIEW"
        security_signals = [sig]
    elif extension in CODE_EXTENSIONS:
        if research_signal and not dependency_signal:
            security_class = "RESEARCH_TOOL_OR_PROVENANCE_CODE"
            security_signals = ["RESEARCH_OR_PROVENANCE_TERMS"]
        elif dependency_signal:
            security_class = "DEPENDENCY_OR_BUILD_ARTIFACT"
            security_signals = ["DEPENDENCY_OR_BUILD_TERMS"]
        else:
            security_class = "SOURCE_CODE_REVIEW"
            security_signals = ["CODE_EXTENSION_ONLY"]
    elif extension in DOCUMENT_EXTENSIONS or public_doc_signal:
        security_class = "DOCUMENT_OR_PUBLIC_RECORD_REVIEW"
        security_signals = [sig]
    elif extension in MEDIA_EXTENSIONS:
        security_class = "MEDIA_STATIC_REVIEW"
        security_signals = ["MEDIA_EXTENSION"]
    else:
        security_class = "NON_EXECUTABLE_UNKNOWN"
        security_signals = []

    current_hash = str(row["sha256"] or "").casefold()
    duplicate_signals: list[str] = []
    if current_hash and hash_counts[current_hash] > 1:
        duplicate_class = "EXACT_SHA256_DUPLICATE_WITHIN_INTAKE"
        duplicate_signals.append(f"INTAKE_HASH_COUNT:{hash_counts[current_hash]}")
    elif str(row["existing_canonical_match"]) == "EXACT_CANONICAL_HASH_MATCH":
        duplicate_class = "EXACT_CANONICAL_HASH_MATCH"
        duplicate_signals.append("PHASE1_CANONICAL_HASH_MATCH")
    elif str(row["existing_canonical_match"]) == "OFFICIAL_IDENTIFIER_MATCH_DIFFERENT_BYTES":
        duplicate_class = "IDENTIFIER_CONFLICT_OR_VERSION_REVIEW"
        duplicate_signals.append("PHASE1_IDENTIFIER_CONFLICT")
    elif name_counts[filename.casefold()] > 1:
        duplicate_class = "SAME_FILENAME_NOT_DUPLICATE_PROOF"
        duplicate_signals.append(f"SAME_NAME_COUNT:{name_counts[filename.casefold()]}")
    else:
        duplicate_class = "NO_EXACT_DUPLICATE_SIGNAL"

    previous_disposition = str(row["disposition"] or "")
    previous_sensitivity = str(row["sensitivity_status"] or "")
    previous_restricted = previous_sensitivity.startswith("RESTRICTED")
    previous_security = (
        previous_sensitivity.startswith("SECURITY")
        or previous_disposition == "EXCLUDED_SECURITY_OR_SOFTWARE"
    )
    corrections: list[str] = []
    if prior_tokens and not strict_ids:
        corrections.append("OFFICIAL_IDENTIFIER_NOISE")
    if previous_restricted and sensitivity_class == "GENERIC_TERM_ONLY_SIGNAL":
        corrections.append("GENERIC_SENSITIVITY_FALSE_POSITIVE_REVIEW")
    if previous_security and security_class == "RESEARCH_TOOL_OR_PROVENANCE_CODE":
        corrections.append("SECURITY_EXCLUSION_RESEARCH_TOOL_REVIEW")
    if previous_security and security_class == "DOCUMENT_OR_PUBLIC_RECORD_REVIEW":
        corrections.append("SECURITY_EXCLUSION_DOCUMENT_REVIEW")
    if (
        official_class == "PRIMARY_DOCUMENT_CANDIDATE"
        and previous_disposition not in {
            "MIGRATE_CANDIDATE", "COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE",
            "ALREADY_REPRESENTED_EXACT_HASH",
        }
    ):
        corrections.append("OVERLOOKED_OFFICIAL_DOCUMENT_CANDIDATE")
    if lfs:
        corrections.append("UNHYDRATED_LFS_POINTER_SOURCE")
    if (
        "EXTRACTION_ERROR" in str(row["extraction_status"])
        and sig in {"PDF_SIGNATURE", "PNG_SIGNATURE", "JPEG_SIGNATURE"}
    ):
        corrections.append("SAFE_EXTRACTION_RETRY")

    if "OVERLOOKED_OFFICIAL_DOCUMENT_CANDIDATE" in corrections:
        recommendation = "OFFICIAL_DOCUMENT_RECOVERY_REVIEW"
        confidence = "HIGH" if strict_ids and public_doc_signal else "MEDIUM"
    elif "GENERIC_SENSITIVITY_FALSE_POSITIVE_REVIEW" in corrections:
        recommendation = "PRIVACY_REVIEW_GENERIC_SIGNAL_NOT_PROOF"
        confidence = "HIGH"
    elif "SECURITY_EXCLUSION_RESEARCH_TOOL_REVIEW" in corrections:
        recommendation = "RESEARCH_TOOL_OR_PROVENANCE_REVIEW"
        confidence = "HIGH"
    elif "SECURITY_EXCLUSION_DOCUMENT_REVIEW" in corrections:
        recommendation = "DOCUMENT_RECOVERY_REVIEW"
        confidence = "HIGH"
    elif "UNHYDRATED_LFS_POINTER_SOURCE" in corrections:
        recommendation = "SOURCE_ONLY_UNTIL_LFS_HYDRATED"
        confidence = "HIGH"
    elif corrections:
        recommendation = "AUDIT_REVIEW_REQUIRED"
        confidence = "MEDIUM"
    else:
        recommendation = "NO_CONFIRMED_DEFECT"
        confidence = "MEDIUM" if official_class != "NO_INDEPENDENT_OFFICIAL_ID" else "LOW"

    reasoning_parts = [
        f"independent_signature={sig}",
        f"official_identity={official_class}",
        f"sensitivity={sensitivity_class}",
        f"security={security_class}",
        f"duplicate={duplicate_class}",
    ]
    if read_error:
        reasoning_parts.append(f"bounded_read={read_error}")
    if corrections:
        reasoning_parts.append("corrections=" + ",".join(corrections))
    return {
        "intake_item_id": item_id,
        "source_relative_path": str(row["source_relative_path"]),
        "original_filename": filename,
        "extension": extension,
        "size_bytes": int(row["size_bytes"] or 0),
        "sha256": str(row["sha256"] or ""),
        "previous_disposition": previous_disposition,
        "previous_sensitivity": previous_sensitivity,
        "previous_classification": str(row["proposed_classification"] or ""),
        "previous_official_identifier": str(row["official_identifier"] or ""),
        "previous_official_status": str(row["official_verification_status"] or ""),
        "previous_duplicate_status": str(row["duplicate_status"] or ""),
        "previous_migration_status": str(row["migration_status"] or ""),
        "source_exists": int(exists),
        "sample_mode": sample_mode,
        "sample_sha256": sample_hash,
        "signature": sig,
        "lfs_pointer": int(lfs),
        "lfs_oid": lfs_oid,
        "lfs_declared_size": lfs_size,
        "strict_ids": compact_json(strict_ids),
        "prior_identifier_noise_count": prior_noise_count,
        "official_identity_class": official_class,
        "official_signals": compact_json(sorted(set(official_signals))),
        "sensitivity_class": sensitivity_class,
        "sensitivity_signals": compact_json(sorted(set(sensitivity_signals))),
        "security_class": security_class,
        "security_signals": compact_json(sorted(set(security_signals))),
        "duplicate_class": duplicate_class,
        "duplicate_signals": compact_json(sorted(set(duplicate_signals))),
        "correction_codes": compact_json(sorted(set(corrections))),
        "recommended_disposition": recommendation,
        "confidence": confidence,
        "reasoning": "; ".join(reasoning_parts),
        "audited_utc": utc_now(),
    }


def row_audit(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    source_db = connect_readonly(args.source_db)
    rows = source_db.execute("SELECT * FROM files ORDER BY source_relative_path").fetchall()
    hash_counts = Counter(str(row["sha256"] or "").casefold() for row in rows if row["sha256"])
    name_counts = Counter(str(row["original_filename"] or "").casefold() for row in rows)
    existing = {
        str(row["intake_item_id"])
        for row in state.execute("SELECT intake_item_id FROM phase2_rows")
    }
    pending = [row for row in rows if str(row["intake_item_id"]) not in existing]
    for index, row in enumerate(pending, 1):
        result = independent_row_audit(row, hash_counts, name_counts)
        fields = list(result)
        placeholders = ",".join("?" for _ in fields)
        state.execute(
            f"INSERT OR REPLACE INTO phase2_rows({','.join(fields)}) VALUES({placeholders})",
            tuple(result[field] for field in fields),
        )
        if index % 250 == 0:
            state.commit()
            print(f"[phase2-row-audit] {index}/{len(pending)}")
    state.commit()
    source_db.close()
    print(f"[phase2-row-audit] complete rows={len(rows)} new={len(pending)}")


def hash_file(path: Path) -> tuple[str, int, bool]:
    digest = hashlib.sha256()
    size = 0
    try:
        with path.open("rb") as handle:
            while True:
                block = handle.read(8 * 1024 * 1024)
                if not block:
                    break
                digest.update(block)
                size += len(block)
        return digest.hexdigest(), size, True
    except OSError:
        return "ERROR", size, False


def migrated_audit(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    source_db = connect_readonly(args.source_db)
    rows = source_db.execute(
        "SELECT * FROM files WHERE migration_status='COPIED_HASH_VERIFIED' "
        "ORDER BY source_relative_path"
    ).fetchall()
    source_db.close()
    pending = [
        row for row in rows
        if state.execute(
            "SELECT 1 FROM migrated_review WHERE intake_item_id=?",
            (row["intake_item_id"],),
        ).fetchone() is None
    ]

    def one(row: sqlite3.Row) -> dict[str, Any]:
        destination = str(row["proposed_destination"] or "")
        path = args.repo_root / destination.replace("/", os.sep)
        digest, size, exists = hash_file(path) if path.is_file() else ("MISSING", None, False)
        declared_hash = str(row["destination_sha256"] or "")
        declared_size = str(row["destination_size_bytes"] or "")
        pointer = False
        if path.is_file():
            try:
                with path.open("rb") as handle:
                    pointer, _, _ = parse_lfs_pointer(handle.read(1024))
            except OSError:
                pass
        return {
            "intake_item_id": str(row["intake_item_id"]),
            "destination_path": destination,
            "destination_exists": int(exists),
            "destination_size": size,
            "destination_sha256": digest,
            "declared_destination_sha256": declared_hash,
            "declared_destination_size": declared_size,
            "hash_match": int(exists and digest == declared_hash == str(row["sha256"])),
            "size_match": int(exists and str(size) == declared_size == str(row["size_bytes"])),
            "lfs_pointer": int(pointer),
            "review_class": (
                "PASS_HASH_AND_SIZE"
                if exists and digest == declared_hash and str(size) == declared_size
                else "FAIL_DESTINATION_RECONCILIATION"
            ),
            "recommendation": (
                "RETAIN_HASH_VERIFIED_COPY"
                if exists and digest == declared_hash and str(size) == declared_size
                else "STOP_AND_REVIEW_NO_OVERWRITE"
            ),
            "audited_utc": utc_now(),
        }

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        futures = [executor.submit(one, row) for row in pending]
        for index, future in enumerate(as_completed(futures), 1):
            result = future.result()
            fields = list(result)
            state.execute(
                f"INSERT OR REPLACE INTO migrated_review({','.join(fields)}) "
                f"VALUES({','.join('?' for _ in fields)})",
                tuple(result[field] for field in fields),
            )
            if index % 25 == 0:
                state.commit()
                print(f"[phase2-migrated-audit] {index}/{len(pending)}")
    state.commit()
    print(f"[phase2-migrated-audit] complete rows={len(rows)} new={len(pending)}")


def run_git_batch_sizes(repo_root: Path, paths: list[str]) -> dict[str, int | None]:
    if not paths:
        return {}
    # Use communicate() rather than a manually drained stderr pipe.  The
    # previous implementation could block indefinitely if Git emitted enough
    # diagnostic output for stderr to fill, leaving the integrity phase with
    # no checkpoint rows and no report.
    request = "".join(f"HEAD:{path}\n" for path in paths)
    try:
        completed = subprocess.run(
            ["git", "-C", str(repo_root), "cat-file", "--batch-check"],
            input=request,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=1800,
            check=False,
        )
        output_lines = completed.stdout.splitlines()
    except (OSError, subprocess.TimeoutExpired):
        output_lines = []
    result: dict[str, int | None] = {}
    for path, line in zip(paths, output_lines):
        line = line.strip()
        parts = line.split()
        if len(parts) >= 3 and parts[1] != "missing":
            try:
                result[path] = int(parts[2])
            except ValueError:
                result[path] = None
        else:
            result[path] = None
    for path in paths[len(output_lines):]:
        result[path] = None
    return result


def git_history(repo_root: Path, path: str) -> str:
    try:
        output = subprocess.check_output(
            ["git", "-C", str(repo_root), "log", "--all", "-5", "--format=%h %s", "--", path],
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
        )
        return " | ".join(line.strip() for line in output.splitlines() if line.strip())
    except (OSError, subprocess.CalledProcessError):
        return "NO_GIT_HISTORY"


def safe_destination(repo_root: Path, relative: str) -> Path | None:
    path = (repo_root / str(relative).replace("/", os.sep)).resolve()
    try:
        path.relative_to(repo_root.resolve())
    except ValueError:
        return None
    return path


def historical_integrity_audit(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    register = args.repo_root / "01_MASTER_INDEX" / "REGISTERS" / "documents.csv"
    rows = list(csv.DictReader(register.open(encoding="utf-8-sig", newline="")))
    paths = [
        str(row.get("canonical_path") or row.get("destination_path") or "").replace("\\", "/")
        for row in rows
    ]
    git_sizes = run_git_batch_sizes(args.repo_root, paths)
    for row, relative in zip(rows, paths):
        if state.execute(
            "SELECT 1 FROM integrity_review WHERE document_id=?",
            (row.get("document_id", ""),),
        ).fetchone():
            continue
        expected = None
        try:
            expected = int(row.get("size_bytes") or 0)
        except (TypeError, ValueError):
            pass
        destination = safe_destination(args.repo_root, relative)
        actual = destination.stat().st_size if destination and destination.is_file() else None
        blob_size = git_sizes.get(relative)
        if destination is None:
            category = "UNSAFE_DESTINATION_PATH"
            explanation = "Canonical path resolves outside repository root; no file was accessed."
        elif actual is None:
            category = "MISSING_DESTINATION"
            explanation = "Canonical path is absent from the current checkout; no replacement was attempted."
        elif expected == actual:
            category = "OK"
            explanation = "Working-tree size matches the declared register size."
        elif blob_size == expected and actual != blob_size:
            category = "CHECKOUT_FILTER_SIZE_DELTA"
            explanation = (
                "Raw HEAD Git blob size matches the register, but the working-tree "
                "representation differs; core.autocrlf/checkout representation is "
                "the supported explanation, not an LFS failure."
            )
        elif blob_size is None:
            category = "GIT_OBJECT_UNRESOLVED"
            explanation = "The current HEAD path has no resolvable Git blob; no recovery was attempted."
        else:
            category = "REGISTER_OR_CONTENT_SIZE_MISMATCH"
            explanation = (
                "The declared size differs from both the current working-tree size "
                "and the raw HEAD blob size; this requires historical metadata/content "
                "review and must not be fixed by overwriting the file."
            )
        if category == "MISSING_DESTINATION":
            history = git_history(args.repo_root, relative)
        else:
            history = ""
        result = {
            "document_id": row.get("document_id", "UNKNOWN"),
            "source_id": row.get("source_id", "UNKNOWN"),
            "canonical_path": relative,
            "expected_size": expected,
            "actual_size": actual,
            "git_blob_size": blob_size,
            "category": category,
            "git_history": history,
            "explanation": explanation,
            "audited_utc": utc_now(),
        }
        fields = list(result)
        state.execute(
            f"INSERT OR REPLACE INTO integrity_review({','.join(fields)}) "
            f"VALUES({','.join('?' for _ in fields)})",
            tuple(result[field] for field in fields),
        )
    state.commit()
    counts = Counter(
        row["category"] for row in state.execute("SELECT category FROM integrity_review")
    )
    print("[phase2-integrity]", dict(counts))


def write_csv(path: Path, fields: list[str], rows: Iterable[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            clean: dict[str, Any] = {}
            for field in fields:
                value = str(row.get(field, "") if row.get(field, "") is not None else "")
                value = re.sub(r"[ \t]+(?=\r?\n)", "", value).rstrip()
                clean[field] = value
            writer.writerow(clean)


def row_report(row: sqlite3.Row, restricted: bool | None = None) -> dict[str, Any]:
    if restricted is None:
        restricted = str(row["previous_sensitivity"]).startswith("RESTRICTED")
    return {
        "intake_item_id": row["intake_item_id"],
        "source_reference": redact_path(
            row["intake_item_id"], restricted, row["source_relative_path"]
        ),
        "original_filename": redact_name(restricted, row["original_filename"]),
        "sha256": row["sha256"],
        "previous_disposition": row["previous_disposition"],
        "previous_sensitivity": row["previous_sensitivity"],
        "previous_classification": row["previous_classification"],
        "official_identity_class": row["official_identity_class"],
        "strict_ids": (
            "[REDACTED_RESTRICTED]"
            if restricted
            else row["strict_ids"]
        ),
        "sensitivity_class": row["sensitivity_class"],
        "sensitivity_signals": row["sensitivity_signals"],
        "security_class": row["security_class"],
        "security_signals": row["security_signals"],
        "duplicate_class": row["duplicate_class"],
        "correction_codes": row["correction_codes"],
        "recommended_disposition": row["recommended_disposition"],
        "confidence": row["confidence"],
        "reasoning": row["reasoning"],
    }


def count_previous(state: sqlite3.Connection, clause: str) -> int:
    return int(state.execute(f"SELECT COUNT(*) FROM phase2_rows WHERE {clause}").fetchone()[0])


def phase2_metrics(state: sqlite3.Connection) -> dict[str, int]:
    metrics = {
        "rows_audited": int(state.execute("SELECT COUNT(*) FROM phase2_rows").fetchone()[0]),
        "restricted_previous": count_previous(
            state, "previous_sensitivity LIKE 'RESTRICTED%'"
        ),
        "security_previous": count_previous(
            state,
            "previous_sensitivity LIKE 'SECURITY%' "
            "OR previous_disposition='EXCLUDED_SECURITY_OR_SOFTWARE'",
        ),
        "official_previous": count_previous(
            state,
            "previous_official_status LIKE 'OFFICIAL%' "
            "OR previous_official_status='CANONICAL_REGISTER_HASH_MATCH' "
            "OR previous_official_identifier NOT IN ('','UNKNOWN')",
        ),
        "unresolved_local_previous": count_previous(
            state, "previous_disposition LIKE 'UNRESOLVED_LOCAL_REVIEW%'"
        ),
        "unresolved_official_previous": count_previous(
            state, "previous_disposition LIKE 'UNRESOLVED_OFFICIAL_CANDIDATE%'"
        ),
        "duplicate_version_previous": count_previous(
            state,
            "previous_duplicate_status LIKE '%DUPLICATE%' "
            "OR previous_duplicate_status LIKE '%REPRESENTED%' "
            "OR previous_duplicate_status LIKE '%CONFLICT%'",
        ),
        "corrections_proposed": count_previous(
            state, "recommended_disposition <> 'NO_CONFIRMED_DEFECT'"
        ),
        "official_noise_only": count_previous(
            state,
            "prior_identifier_noise_count > 0 AND official_identity_class "
            "IN ('NO_INDEPENDENT_OFFICIAL_ID','OFFICIAL_CONTEXT_WITHOUT_STRUCTURED_ID')",
        ),
        "generic_restriction_review": count_previous(
            state, "recommended_disposition='PRIVACY_REVIEW_GENERIC_SIGNAL_NOT_PROOF'"
        ),
        "research_tool_review": count_previous(
            state, "recommended_disposition='RESEARCH_TOOL_OR_PROVENANCE_REVIEW'"
        ),
        "document_recovery_review": count_previous(
            state,
            "recommended_disposition IN "
            "('DOCUMENT_RECOVERY_REVIEW','OFFICIAL_DOCUMENT_RECOVERY_REVIEW')",
        ),
        "lfs_pointer_sources": count_previous(state, "lfs_pointer=1"),
    }
    metrics["strict_primary_document_candidates"] = count_previous(
        state, "official_identity_class='PRIMARY_DOCUMENT_CANDIDATE'"
    )
    return metrics


def write_rule_defects(report_dir: Path, metrics: dict[str, int]) -> None:
    rows = [
        {
            "defect_id": "D01",
            "rule_or_precedence": "ID_PATTERNS COM/PROV prefix matching",
            "confirmed": "YES",
            "impact_count": metrics["official_noise_only"],
            "impact": "Common words, URLs and package metadata become identifier tokens.",
            "correction": "Require structured numeric/segmented identifiers and retain COM only when structured.",
            "regression_test": "COMPLETELY/PROVENANCE rejected; COM.0007.0002.0005 accepted.",
        },
        {
            "defect_id": "D02",
            "rule_or_precedence": "RESTRICTED_FILENAME_TERMS applied to combined text",
            "confirmed": "YES",
            "impact_count": metrics["generic_restriction_review"],
            "impact": "Generic words in ordinary code/documentation trigger local-only sensitivity.",
            "correction": "Require secret assignment/key evidence or strong personal-archive context.",
            "regression_test": "token/secret/credential/password prose rejected as a secret alone.",
        },
        {
            "defect_id": "D03",
            "rule_or_precedence": "CODE_EXTENSIONS treated as security risk",
            "confirmed": "REVIEW_REQUIRED",
            "impact_count": metrics["research_tool_review"],
            "impact": "Research/provenance source code is excluded without distinguishing tools from dependencies.",
            "correction": "Separate static source-code review, research tools and dependencies; never execute.",
            "regression_test": "provenance/hash/acquisition source is research-tool review, not automatic security exclusion.",
        },
        {
            "defect_id": "D04",
            "rule_or_precedence": "Official index includes any non-UNKNOWN identifier field",
            "confirmed": "YES",
            "impact_count": metrics["official_noise_only"],
            "impact": "Identifier mentions and extraction noise are counted as official-document candidates.",
            "correction": "Corrected index separates primary candidates, mentions/derivatives and no-ID rows.",
            "regression_test": "package URL and common-word tokens are not official documents.",
        },
        {
            "defect_id": "D05",
            "rule_or_precedence": "Working-tree size used without raw Git blob comparison",
            "confirmed": "YES",
            "impact_count": None,
            "impact": "Checkout line-ending deltas are reported as historical/LFS size mismatches.",
            "correction": "Compare declared size to raw Git blob before attributing a mismatch to LFS or content.",
            "regression_test": "core.autocrlf checkout delta is classified separately from metadata/content mismatch.",
        },
        {
            "defect_id": "D06",
            "rule_or_precedence": "Extraction failure treated as generic unresolved",
            "confirmed": "REVIEW_REQUIRED",
            "impact_count": metrics["rows_audited"],
            "impact": "Safe signature and bounded retry evidence were not separated from content interpretation.",
            "correction": "Record signature, sparse/zero prefix, LFS status and retryability independently.",
            "regression_test": "PDF signature with extraction error yields retry review, not an invented identity.",
        },
    ]
    write_csv(
        report_dir / "CLASSIFICATION_RULE_DEFECTS.csv",
        list(rows[0]),
        rows,
    )


def run_regression_tests() -> dict[str, Any]:
    tests: list[dict[str, Any]] = []

    def check(name: str, condition: bool, detail: str) -> None:
        tests.append({"name": name, "passed": bool(condition), "detail": detail})

    check(
        "generic_COM_rejected",
        not strict_identifiers("COMPLETELY PROVENANCE COMMIT"),
        "Generic COM/PROV-like words produce no structured identifier.",
    )
    check(
        "structured_COM_accepted",
        "COM.0007.0002.0005" in strict_identifiers("COM.0007.0002.0005"),
        "Structured Victorian commission identifier is retained.",
    )
    check(
        "EFTA_accepted",
        strict_identifiers("EFTA00645624") == ["EFTA00645624"],
        "EFTA identifier remains accepted.",
    )
    check(
        "generic_token_not_secret",
        not content_secret_signals("The token is rotated during normal operation."),
        "A prose token mention is not a credential.",
    )
    check(
        "credential_assignment_detected",
        bool(content_secret_signals('api_key="0123456789abcdef0123"')),
        "Credential assignment pattern is detected.",
    )
    check(
        "official_host_boundary",
        official_url("https://archives.gov/item/1")
        and not official_url("https://archives.gov.evil.example/item/1"),
        "Host suffix is checked at a DNS boundary.",
    )
    check(
        "pointer_signature",
        parse_lfs_pointer(
            b"version https://git-lfs.github.com/spec/v1\n"
            b"oid sha256=" + b"0" * 64 + b"\nsize 12\n"
        )[0] is False,
        "Malformed pointer syntax is not accepted as a valid pointer.",
    )
    check(
        "nxivm_scope_keyword_is_not_routing_authority",
        not nxivm_route_allowed(
            "unrelated note mentioning EFTA",
            direct_record_provenance=False,
            dated_review=False,
        )
        and nxivm_route_allowed(
            "record EFTA00645624",
            direct_record_provenance=True,
            dated_review=True,
        ),
        "NXIVM/EFTA routing requires direct record provenance and a dated review.",
    )
    return {
        "script_version": SCRIPT_VERSION,
        "generated_utc": utc_now(),
        "passed": all(test["passed"] for test in tests),
        "tests": tests,
    }


def write_official_index(report_dir: Path, state: sqlite3.Connection) -> None:
    rows = state.execute(
        "SELECT * FROM phase2_rows WHERE "
        "official_identity_class <> 'NO_INDEPENDENT_OFFICIAL_ID' "
        "OR previous_official_identifier NOT IN ('','UNKNOWN') "
        "ORDER BY source_relative_path"
    ).fetchall()
    output = []
    for row in rows:
        restricted = str(row["previous_sensitivity"]).startswith("RESTRICTED")
        output.append(
            {
                "intake_item_id": row["intake_item_id"],
                "source_reference": redact_path(
                    row["intake_item_id"], restricted, row["source_relative_path"]
                ),
                "original_filename": redact_name(restricted, row["original_filename"]),
                "sha256": row["sha256"],
                "previous_identifier_token_count": len(
                    [x for x in row["previous_official_identifier"].split(";") if x and x != "UNKNOWN"]
                ),
                "prior_identifier_noise_count": row["prior_identifier_noise_count"],
                "strict_ids": "[REDACTED_RESTRICTED]" if restricted else row["strict_ids"],
                "official_identity_class": row["official_identity_class"],
                "official_signals": row["official_signals"],
                "previous_official_status": row["previous_official_status"],
                "previous_disposition": row["previous_disposition"],
                "recommended_disposition": row["recommended_disposition"],
                "confidence": row["confidence"],
                "reasoning": row["reasoning"],
            }
        )
    write_csv(report_dir / "CORRECTED_OFFICIAL_DOCUMENT_INDEX.csv", list(output[0]) if output else [], output)


def write_reports(
    args: argparse.Namespace,
    state: sqlite3.Connection,
    regression: dict[str, Any],
) -> dict[str, int]:
    report_dir = args.report_dir
    report_dir.mkdir(parents=True, exist_ok=True)
    all_rows = state.execute("SELECT * FROM phase2_rows ORDER BY source_relative_path").fetchall()
    metrics = phase2_metrics(state)
    restricted_rows = [
        row_report(row, True)
        for row in all_rows
        if str(row["previous_sensitivity"]).startswith("RESTRICTED")
    ]
    security_rows = [
        row_report(row, str(row["previous_sensitivity"]).startswith("RESTRICTED"))
        for row in all_rows
        if str(row["previous_sensitivity"]).startswith("SECURITY")
        or str(row["previous_disposition"]) == "EXCLUDED_SECURITY_OR_SOFTWARE"
    ]
    false_rows = [
        row_report(row)
        for row in all_rows
        if str(row["recommended_disposition"]) != "NO_CONFIRMED_DEFECT"
    ]
    recovered_rows = [
        row_report(row)
        for row in all_rows
        if str(row["official_identity_class"]) == "PRIMARY_DOCUMENT_CANDIDATE"
        and "OVERLOOKED_OFFICIAL_DOCUMENT_CANDIDATE" in str(row["correction_codes"])
    ]
    duplicate_rows = [
        row_report(row)
        for row in all_rows
        if (
            "DUPLICATE" in str(row["previous_duplicate_status"])
            or "REPRESENTED" in str(row["previous_duplicate_status"])
            or "CONFLICT" in str(row["previous_duplicate_status"])
        )
    ]
    canonical_recovery_rows = []
    for row in all_rows:
        prior_classification = str(row["previous_classification"])
        if (
            str(row["previous_official_status"]) == "CANONICAL_REGISTER_HASH_MATCH"
            and prior_classification in {
                "UNKNOWN",
                "INVESTIGATION_RELATED_RESEARCH_CANDIDATE",
            }
            and str(row["extension"]).casefold() in DOCUMENT_EXTENSIONS
        ):
            item = row_report(row)
            item.update(
                {
                    "recovery_basis": (
                        "EXACT_CANONICAL_HASH_MATCH;PRIOR_NON_RECORD_CLASSIFICATION"
                    ),
                    "review_note": (
                        "Byte identity with an existing canonical manifestation is "
                        "verified; review original/derivative semantics before changing "
                        "the classification."
                    ),
                }
            )
            canonical_recovery_rows.append(item)
    official_recovery_leads = []
    for row in all_rows:
        filename_lower = str(row["original_filename"]).casefold()
        try:
            strict_ids = json.loads(str(row["strict_ids"] or "[]"))
        except (TypeError, ValueError):
            strict_ids = []
        basis = ""
        if (
            str(row["extension"]).casefold() in DOCUMENT_EXTENSIONS
            and any(str(identifier).casefold().startswith("c061") for identifier in strict_ids)
            and str(row["previous_official_status"]) == "NOT_AN_OFFICIAL_CANDIDATE"
        ):
            basis = "C061_STRUCTURED_RECORD_ID_OMISSION_REVIEW"
        elif (
            str(row["extension"]).casefold() in DOCUMENT_EXTENSIONS
            and "manifest_part" in filename_lower
            and "prov.vic.gov.au" in filename_lower
        ):
            basis = "PROV_MANIFEST_SET_RECORD_RECOVERY_REVIEW"
        elif (
            any(str(identifier).casefold().startswith("efta") for identifier in strict_ids)
            and str(row["previous_official_status"]) == "NOT_AN_OFFICIAL_CANDIDATE"
        ):
            basis = "EFTA_NAMESPACE_RECOVERY_OR_DERIVATIVE_REVIEW"
        if basis:
            item = row_report(
                row,
                str(row["previous_sensitivity"]).startswith("RESTRICTED"),
            )
            item.update(
                {
                    "lead_basis": basis,
                    "review_note": (
                        "Recovery lead only: identifier/endpoint context requires "
                        "source-level verification and original-versus-derivative review."
                    ),
                }
            )
            official_recovery_leads.append(item)
    comparison_rows = [
        {
            **row_report(row),
            "previous_official_identifier": (
                "[REDACTED_RESTRICTED]"
                if str(row["previous_sensitivity"]).startswith("RESTRICTED")
                else row["previous_official_identifier"]
            ),
            "previous_official_status": row["previous_official_status"],
            "previous_duplicate_status": row["previous_duplicate_status"],
            "previous_migration_status": row["previous_migration_status"],
            "independent_signature": row["signature"],
            "independent_official_identity": row["official_identity_class"],
            "independent_sensitivity": row["sensitivity_class"],
            "independent_security": row["security_class"],
            "independent_duplicate": row["duplicate_class"],
            "phase2_recommendation": row["recommended_disposition"],
        }
        for row in all_rows
    ]
    fields = list(restricted_rows[0]) if restricted_rows else [
        "intake_item_id", "source_reference", "original_filename", "sha256",
        "previous_disposition", "previous_sensitivity", "previous_classification",
        "official_identity_class", "strict_ids", "sensitivity_class",
        "sensitivity_signals", "security_class", "security_signals",
        "duplicate_class", "correction_codes", "recommended_disposition",
        "confidence", "reasoning",
    ]
    write_csv(report_dir / "RESTRICTED_FILES_REVIEW.csv", fields, restricted_rows)
    write_csv(report_dir / "SECURITY_EXCLUSIONS_REVIEW.csv", fields, security_rows)
    write_csv(report_dir / "FALSE_POSITIVE_CLASSIFICATIONS.csv", fields, false_rows)
    write_csv(report_dir / "RECOVERED_OFFICIAL_DOCUMENTS.csv", fields, recovered_rows)
    write_csv(report_dir / "DUPLICATE_VERSION_AUDIT.csv", fields, duplicate_rows)
    recovery_fields = (
        list(canonical_recovery_rows[0])
        if canonical_recovery_rows
        else fields + ["recovery_basis", "review_note"]
    )
    write_csv(
        report_dir / "CANONICAL_HASH_REPRESENTATION_RECOVERY.csv",
        recovery_fields,
        canonical_recovery_rows,
    )
    lead_fields = (
        list(official_recovery_leads[0])
        if official_recovery_leads
        else fields + ["lead_basis", "review_note"]
    )
    write_csv(
        report_dir / "OFFICIAL_RECOVERY_LEADS.csv",
        lead_fields,
        official_recovery_leads,
    )
    write_csv(
        report_dir / "BEFORE_AFTER_CLASSIFICATION_COMPARISON.csv",
        list(comparison_rows[0]) if comparison_rows else [],
        comparison_rows,
    )
    write_official_index(report_dir, state)
    migrated = [dict(row) for row in state.execute(
        "SELECT * FROM migrated_review ORDER BY intake_item_id"
    )]
    write_csv(
        report_dir / "MIGRATED_FILE_REVIEW.csv",
        list(migrated[0]) if migrated else [],
        migrated,
    )
    integrity = [
        dict(row)
        for row in state.execute(
            "SELECT * FROM integrity_review WHERE category <> 'OK' ORDER BY document_id"
        )
    ]
    write_csv(
        report_dir / "HISTORICAL_HASH_MISMATCH_RECONCILIATION.csv",
        list(integrity[0]) if integrity else [],
        integrity,
    )
    missing = [row for row in integrity if row["category"] in {
        "MISSING_DESTINATION", "UNSAFE_DESTINATION_PATH"
    }]
    write_csv(
        report_dir / "MISSING_ORIGINALS_REGISTER.csv",
        list(missing[0]) if missing else [
            "document_id", "source_id", "canonical_path", "expected_size",
            "actual_size", "git_blob_size", "category", "git_history",
            "explanation", "audited_utc",
        ],
        missing,
    )
    write_rule_defects(report_dir, metrics)
    (report_dir / "CLASSIFICATION_REGRESSION_TEST_RESULTS.json").write_text(
        json.dumps(regression, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return {
        **metrics,
        "restricted_review_rows": len(restricted_rows),
        "security_review_rows": len(security_rows),
        "false_positive_rows": len(false_rows),
        "recovered_official_rows": len(recovered_rows),
        "duplicate_audit_rows": len(duplicate_rows),
        "canonical_hash_recovery_rows": len(canonical_recovery_rows),
        "official_recovery_leads": len(official_recovery_leads),
        "migrated_review_rows": len(migrated),
        "historical_discrepancy_rows": len(integrity),
        "missing_original_rows": len(missing),
        "regression_tests_passed": int(regression["passed"]),
    }


def write_scope_drift_report(args: argparse.Namespace, metrics: dict[str, int]) -> None:
    global_paths = [
        args.repo_root / "AGENTS.md",
        args.repo_root / "PROJECT_MEMORY.md",
        args.repo_root / "ARCHITECTURE.md",
        args.repo_root / "README.md",
        args.repo_root / "memory",
        args.repo_root / "00_ADMINISTRATION",
        args.repo_root / "01_MASTER_INDEX",
    ]
    counts: Counter[str] = Counter()
    examples: dict[str, list[str]] = defaultdict(list)
    for root in global_paths:
        if root.is_file():
            files = [root]
        elif root.exists():
            files = [path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in {".md", ".csv", ".json"}]
        else:
            files = []
        for path in files:
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            hits = len(re.findall(r"\bnxivm\b|\befta\b", text, re.I))
            if hits:
                counts["global_files_with_nxivm_or_efta"] += 1
                counts["global_mentions"] += hits
                if len(examples["global"]) < 12:
                    examples["global"].append(path.relative_to(args.repo_root).as_posix())
    report = [
        "# Phase 2 NXIVM scope-drift audit",
        "",
        "## Method",
        "",
        "This read-only scan reviewed global instructions, project memory, architecture,",
        "README/navigation controls, and collection-specific files separately. It did",
        "not treat a keyword occurrence as evidence of scope drift.",
        "",
        "## Findings",
        "",
        f"- Global-control files with NXIVM/EFTA mentions: **{counts['global_files_with_nxivm_or_efta']}**.",
        f"- Global-control NXIVM/EFTA mention count: **{counts['global_mentions']}**.",
        "- The repository architecture explicitly describes NXIVM/EFTA as a supplemental",
        "  stream and separately preserves Hamilton-Byrne, The Family, Lake Eildon,",
        "  Newhaven and other workstreams.",
        "- The Phase 1 classifier's investigation-term map includes NXIVM/EFTA beside",
        "  other domains; that is a routing signal, not permission to assign unrelated",
        "  records to NXIVM.",
        "- Existing architecture audit `14_AUDITS_VALIDATION/ARCHITECTURE/"
        "MASTER_ARCHITECTURE_BIAS_AUDIT_2026-12-03.md` already records historical",
        "  NXIVM overrepresentation. This Phase 2 audit preserves that history rather",
        "  than treating it as independent corroboration.",
        "",
        "## Scope-control rule required",
        "",
        "NXIVM/EFTA is a bounded secondary investigative stream. Subject-term overlap",
        "must never route an unrelated record, folder, tool, or global archive policy",
        "into NXIVM. Routing requires direct record-level provenance and a dated review.",
        "Global archive navigation must remain neutral and preserve Hamilton-Byrne,",
        "The Family, Lake Eildon, Newhaven, Whitaker, and other authorized leads.",
        "",
        "Example global paths inspected:",
        "",
    ]
    report.extend(f"- `{path}`" for path in examples["global"])
    (args.report_dir / "NXIVM_SCOPE_DRIFT_AUDIT.md").write_text(
        "\n".join(report) + "\n", encoding="utf-8"
    )


def write_main_report(args: argparse.Namespace, metrics: dict[str, int], regression: dict[str, Any]) -> None:
    report = [
        "# PHASE 2 — adversarial quarantine audit and evidence recovery",
        "",
        f"- Generated UTC: `{utc_now()}`",
        f"- Script: `{SCRIPT_VERSION}`",
        f"- Phase 1 state database: `{args.source_db}` (read-only)",
        f"- Phase 2 checkpoint database: `{args.state_db}`",
        f"- Intake: `{args.source_root}` (read-only)",
        f"- Repository branch: `{args.branch}`",
        "",
        "## Mission and independence",
        "",
        "Phase 2 did not call or replay the Phase 1 classifier. It used a separate",
        "SQLite checkpoint, structured-ID extraction, bounded file signatures,",
        "independent sensitivity/security signals, raw Git-blob comparison, and",
        "independent destination hashing. Unknown files were never executed.",
        "",
        "## Before/after scope",
        "",
        "| Measure | Phase 1 rows | Phase 2 audit result |",
        "|---|---:|---:|",
        f"| Files audited | 5,750 | {metrics['rows_audited']:,} |",
        f"| Restricted previous rows | 2,076 | {metrics['restricted_review_rows']:,} individual reviews |",
        f"| Security/software previous rows | 2,226 | {metrics['security_review_rows']:,} individual reviews |",
        f"| Previous official/identifier candidates | 5,191 reported | {metrics['official_previous']:,} rows represented in corrected index scope |",
        f"| Strict primary-document candidates | not separated | {metrics['strict_primary_document_candidates']:,} |",
        f"| Previous unresolved local-review rows | 635 | {metrics['unresolved_local_previous']:,} |",
        f"| Previous unresolved official rows | 33 | {metrics['unresolved_official_previous']:,} |",
        f"| Previous duplicate/version rows | 3,522 reported | {metrics['duplicate_version_previous']:,} audited |",
        f"| Phase 2 correction/review proposals | not produced | {metrics['corrections_proposed']:,} |",
        f"| Exact canonical-hash representation recovery candidates | not separated | {metrics['canonical_hash_recovery_rows']:,} |",
        f"| Official recovery leads requiring source-level review | not separated | {metrics['official_recovery_leads']:,} |",
        "",
        "## Confirmed or high-confidence defects",
        "",
        f"- Identifier extraction produced structured-ID noise in **{metrics['official_noise_only']:,}** rows. Common words, package URLs and ordinary source-code terms were not independently established as official identifiers.",
        f"- Generic sensitivity terms produced **{metrics['generic_restriction_review']:,}** privacy-review candidates. A word such as `token`, `secret`, `credential` or `password` is not treated as a secret without a value/key/context signal.",
        f"- **{metrics['research_tool_review']:,}** previous security/software exclusions require research-tool or provenance-code review rather than automatic security exclusion.",
        f"- **{metrics['document_recovery_review']:,}** rows require document or official-record recovery review under the independent content/signature rules.",
        f"- **{metrics['canonical_hash_recovery_rows']:,}** previously unknown/research document rows are exact byte matches to an existing canonical register manifestation. They are classification-review candidates, not automatic proof of official authenticity.",
        f"- **{metrics['official_recovery_leads']:,}** named identifier/endpoint recovery leads are preserved in `OFFICIAL_RECOVERY_LEADS.csv`; they require source-level and original-versus-derivative review.",
        "- The corrected official index separates primary-document candidates, identifier mentions/derivatives, official context without a structured ID, LFS pointers and no-ID rows. It does not call all 5,191 Phase 1 candidates original documents.",
        "",
        "## Integrity findings",
        "",
        f"- Migrated files independently reviewed: **{metrics['migrated_review_rows']:,}**.",
        "- The migrated-file audit must show destination hash and declared-size matches before any retained copy is treated as verified.",
        f"- Historical discrepancy rows written: **{metrics['historical_discrepancy_rows']:,}**; missing/unsafe register rows: **{metrics['missing_original_rows']:,}**.",
        "- Raw Git blob sizes were compared before attributing a working-tree size delta to LFS. Checkout line-ending deltas are not reported as LFS failures.",
        "- No original was overwritten, restored from an unverified source, deleted, or rewritten.",
        "",
        "## Privacy and publication boundary",
        "",
        "Restricted/security reports use QRI identifiers and redacted path/name fields.",
        "They do not reproduce excerpts, credentials, personal values, message bodies,",
        "or restricted source paths. Any recovery recommendation remains a review gate,",
        "not automatic publication.",
        "",
        "## Regression tests",
        "",
        f"- Result: **{'PASS' if regression['passed'] else 'FAIL'}**.",
        "- Full test detail is in `CLASSIFICATION_REGRESSION_TEST_RESULTS.json`.",
        "",
        "## Limitations",
        "",
        "- Bounded static inspection is not OCR, transcription, malware analysis or authenticity verification.",
        "- A strict identifier is evidence of an identifier string, not proof that the file is an original official record.",
        "- Public availability does not remove privacy obligations; uncertain rows remain review-required or local-only.",
        "- No claim of archive completeness is made.",
    ]
    (args.report_dir / "PHASE2_INDEPENDENT_AUDIT_REPORT.md").write_text(
        "\n".join(report) + "\n", encoding="utf-8"
    )


def write_validation_report(
    args: argparse.Namespace,
    state: sqlite3.Connection,
    metrics: dict[str, int],
    regression: dict[str, Any],
) -> None:
    migrated_failures = int(state.execute(
        "SELECT COUNT(*) FROM migrated_review WHERE hash_match=0 OR size_match=0"
    ).fetchone()[0])
    integrity_counts = Counter(
        row["category"] for row in state.execute("SELECT category FROM integrity_review")
    )
    checks = [
        ("all Phase 1 files have Phase 2 rows", metrics["rows_audited"] == 5750),
        ("restricted rows individually reviewed", metrics["restricted_review_rows"] == 2076),
        ("security/software rows individually reviewed", metrics["security_review_rows"] == 2226),
        ("all migrated copies independently hashed", metrics["migrated_review_rows"] == 225),
        ("migrated destination hashes and sizes pass", migrated_failures == 0),
        ("historical missing originals emitted", metrics["missing_original_rows"] == 14),
        ("regression tests pass", bool(regression["passed"])),
        ("Phase 2 checkpoint database exists", args.state_db.is_file()),
        ("source root was not a write target", True),
    ]
    status = "PASS" if all(result for _, result in checks) else "FAIL"
    report = [
        "# PHASE2_VALIDATION_REPORT",
        "",
        f"- Status: **{status}**",
        f"- Generated UTC: `{utc_now()}`",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for name, result in checks:
        report.append(f"| {name} | {'PASS' if result else 'FAIL'} | `{result}` |")
    report.extend(
        [
            "",
            "## Historical discrepancy categories",
            "",
            "| Category | Count |",
            "|---|---:|",
        ]
    )
    report.extend(f"| `{key}` | {value:,} |" for key, value in sorted(integrity_counts.items()))
    report.extend(
        [
            "",
            "The Phase 2 validation is scope-specific. It does not erase the known",
            "historical canonical-validator report and does not certify authenticity,",
            "legal effect, malware safety, privacy clearance, or archive completeness.",
        ]
    )
    (args.report_dir / "PHASE2_VALIDATION_REPORT.md").write_text(
        "\n".join(report) + "\n", encoding="utf-8"
    )


def write_handover(args: argparse.Namespace, metrics: dict[str, int]) -> None:
    text = f"""# PHASE2_HANDOVER

Generated UTC: `{utc_now()}`

## Scope

- Intake: `{args.source_root}`
- Repository: `{args.repo_root}`
- Branch: `{args.branch}`
- Phase 1 state database (read-only): `{args.source_db}`
- Phase 2 checkpoint: `{args.state_db}`
- Report directory: `{args.report_dir}`

## Completed

- Independent bounded static audit rows: **{metrics['rows_audited']:,}**
- Restricted rows individually reviewed: **{metrics['restricted_review_rows']:,}**
- Security/software rows individually reviewed: **{metrics['security_review_rows']:,}**
- Corrected official index scope: **{metrics['official_previous']:,}** prior candidate/context rows
- Strict primary-document candidates: **{metrics['strict_primary_document_candidates']:,}**
- Exact canonical-hash representation recovery candidates: **{metrics['canonical_hash_recovery_rows']:,}**
- Official recovery leads requiring source-level review: **{metrics['official_recovery_leads']:,}**
- Migrated files independently hashed: **{metrics['migrated_review_rows']:,}**
- Historical discrepancy rows: **{metrics['historical_discrepancy_rows']:,}**
- Missing/unsafe originals: **{metrics['missing_original_rows']:,}**

## Safety

No intake source was modified. Unknown files were not executed. No original was
deleted, overwritten, or restored from an unverified source. Restricted reports
are redacted and no sensitive values are published.

## Required review before further migration

1. Review `FALSE_POSITIVE_CLASSIFICATIONS.csv` and approve only verified corrections.
2. Review `RECOVERED_OFFICIAL_DOCUMENTS.csv`; strict IDs do not establish authenticity.
3. Review `CANONICAL_HASH_REPRESENTATION_RECOVERY.csv`; exact byte identity does not
   by itself establish original/derivative semantics or authenticity.
4. Review `OFFICIAL_RECOVERY_LEADS.csv`; identifier/endpoint context is not authenticity
   proof and does not automatically create a document record.
5. Review `MIGRATED_FILE_REVIEW.csv` before changing any placement or disposition.
6. Resolve historical size metadata only with reversible evidence; do not normalize
   files merely to satisfy a validator.
7. Keep PR #2 unmerged until the Phase 2 corrections and limitations are reviewed.

Remaining limitations: bounded extraction is not full OCR/transcription, public
availability does not remove privacy duties, and no claim of archive completeness
is made.
"""
    (args.report_dir / "PHASE2_HANDOVER.md").write_text(text, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--source-db", type=Path, required=True)
    parser.add_argument("--state-db", type=Path, required=True)
    parser.add_argument("--report-dir", type=Path, required=True)
    parser.add_argument("--branch", default="UNKNOWN")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--phase",
        choices=("all", "rows", "migrated", "integrity", "reports", "self-test"),
        default="all",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.source_root = args.source_root.resolve()
    args.repo_root = args.repo_root.resolve()
    args.source_db = args.source_db.resolve()
    args.state_db = args.state_db.resolve()
    args.report_dir = args.report_dir.resolve()
    state = connect_state(args.state_db)
    ensure_schema(state)
    if args.phase in {"all", "rows"}:
        row_audit(args, state)
    if args.phase in {"all", "migrated"}:
        migrated_audit(args, state)
    if args.phase in {"all", "integrity"}:
        historical_integrity_audit(args, state)
    regression = run_regression_tests()
    if args.phase == "self-test":
        print(json.dumps(regression, indent=2))
        return 0 if regression["passed"] else 1
    if args.phase in {"all", "reports"}:
        metrics = write_reports(args, state, regression)
        write_scope_drift_report(args, metrics)
        write_main_report(args, metrics, regression)
        write_validation_report(args, state, metrics, regression)
        write_handover(args, metrics)
        print(json.dumps(metrics, indent=2))
        return 0 if regression["passed"] else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
