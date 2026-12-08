"""Preservation-first intake for the NXIVM Central Intelligence Command stream.

This is an archive tool, not a separate application.  It keeps raw pasted
department reports separate from derived extraction and reviewed findings,
records URL/source checks, and maintains a local operational SQLite index.

The tool deliberately does not allocate global P/O/R/E/C/EV/CA identifiers,
modify the canonical source/document registers, or promote an AI report into a
finding.  New downloaded material is kept in the project verification layer
until a separately reviewed, additive migration is authorised.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import ipaddress
import json
import mimetypes
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import textwrap
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit, urlunsplit
from urllib.request import Request, urlopen


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROJECT_ROOT = (
    REPO_ROOT / "11_RESEARCH_ANALYSIS" / "NXIVM_CENTRAL_INTELLIGENCE_COMMAND"
)
COLLECTION_RELATIVE = Path(
    "01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA"
)
ORIGINALS_RELATIVE = Path("07_DOCUMENT_ARCHIVE/01_ORIGINALS/NXIVM_EFTA")

DEPARTMENTS = {
    "NX-01": "Network Intelligence",
    "NX-02": "Legal and Government Intelligence",
    "NX-03": "Financial and Corporate Intelligence",
    "NX-04": "Historical and Archival Intelligence",
}

EXPORT_TABLES = [
    "research_batches",
    "urls",
    "document_identifiers",
    "dates",
    "people",
    "organisations",
    "entity_mentions",
    "locations",
    "relationships",
    "document_relations",
    "documents",
    "sources",
    "page_references",
    "court_proceedings",
    "financial_transactions",
    "historical_events",
    "missing_documents",
    "unresolved_leads",
    "contradictions",
    "downloads",
    "department_prompts",
]

DATE_PATTERNS = [
    re.compile(
        r"\b(?:19|20)\d{2}-\d{2}-\d{2}\b"
    ),
    re.compile(
        r"\b(?:January|February|March|April|May|June|July|August|September|"
        r"October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|"
        r"Oct|Nov|Dec)\s+\d{1,2}(?:,\s*|\s+)(?:19|20)\d{2}\b",
        re.IGNORECASE,
    ),
    re.compile(r"\b(?:19|20)\d{2}\b"),
]
URL_PATTERN = re.compile(r"https?://[^\s<>'\"`]+", re.IGNORECASE)
EFTA_PATTERN = re.compile(r"\bEFTA\d{8}\b", re.IGNORECASE)
CANONICAL_ID_PATTERN = re.compile(
    r"\b(?:S|D|P|O|L|R|E|C|EV|CA)\d{6}\b", re.IGNORECASE
)
CITATION_PATTERN = re.compile(
    r"\[\s*(?:19|20)\d{2}\s*\]\s*[A-Z][A-Z0-9 .&'-]{1,20}\s+\d+\b"
)
IDENTIFIER_LABEL_PATTERN = re.compile(
    r"\b(?:ACN|ABN|ISBN|ISSN|FOIA|PACER|DOCKET|CASE|EXHIBIT|EXHIBIT NO\.?|"
    r"DOCUMENT|DOC\.?|BATES)\s*[:#-]?\s*[A-Z0-9][A-Z0-9./_-]{1,40}\b",
    re.IGNORECASE,
)
ORG_SUFFIX_PATTERN = re.compile(
    r"\b[A-Z][A-Za-z0-9&.'’()-]*(?:\s+[A-Z][A-Za-z0-9&.'’()-]*){0,8}\s+"
    r"(?:Inc\.?|LLC|Ltd\.?|Limited|Corporation|Corp\.?|Foundation|Institute|"
    r"University|Department|Agency|Bureau|Ministry|Authority|Company|Group|"
    r"Organisation|Organization|Trust|Court|Commission|School|College|Office|"
    r"Press|Media|Network)\b"
)
PERSON_PATTERN = re.compile(
    r"\b[A-Z][a-zA-Z'’-]{1,30}(?:\s+[A-Z][a-zA-Z'’-]{1,30}){1,3}\b"
)
HEADING_PATTERN = re.compile(
    r"^\s{0,3}(?:[-*]\s*)?(people|persons|person|names|witnesses|"
    r"organisations|organizations|organisation|organization|entities|"
    r"companies|corporations)\s*:?\s*(.*)$",
    re.IGNORECASE,
)
REVIEW_LINE_PATTERN = re.compile(
    r"\b(?:lead|unresolved|open question|follow[- ]?up|verify|corroborat|"
    r"unsupported|not established|missing|unavailable|inaccessible|"
    r"contradict|inconsistent|conflict|dispute|exhibit|attachment)\b",
    re.IGNORECASE,
)
SENSITIVE_QUERY_PATTERN = re.compile(
    r"(?:token|secret|password|passwd|api[_-]?key|access[_-]?key|signature|"
    r"x-amz-|bearer|authorization|session)",
    re.IGNORECASE,
)
STOPWORDS = {
    "Central Intelligence Command",
    "Network Intelligence",
    "Legal and Government Intelligence",
    "Financial and Corporate Intelligence",
    "Historical and Archival Intelligence",
    "Executive Summary",
    "Independent Verification",
    "Research Batch",
    "Document Register",
    "Source Register",
    "Known Present",
    "Outstanding Questions",
}

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS research_batches (
    batch_id TEXT PRIMARY KEY,
    department_code TEXT NOT NULL,
    department_name TEXT NOT NULL,
    received_utc TEXT NOT NULL,
    source_filename TEXT NOT NULL,
    raw_path TEXT NOT NULL,
    raw_sha256 TEXT NOT NULL,
    raw_size_bytes INTEGER NOT NULL,
    ingestion_status TEXT NOT NULL,
    extraction_method TEXT NOT NULL,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS urls (
    url_id TEXT PRIMARY KEY,
    batch_id TEXT NOT NULL,
    url TEXT NOT NULL,
    normalized_url TEXT NOT NULL,
    source_line_numbers TEXT NOT NULL DEFAULT '[]',
    url_kind TEXT NOT NULL DEFAULT 'UNCLASSIFIED',
    availability_status TEXT NOT NULL DEFAULT 'NOT_CHECKED',
    http_status INTEGER,
    final_url TEXT,
    content_type TEXT,
    content_length TEXT,
    authenticity_status TEXT NOT NULL DEFAULT 'NOT_ESTABLISHED',
    checked_utc TEXT,
    error TEXT NOT NULL DEFAULT '',
    UNIQUE(batch_id, normalized_url)
);

CREATE TABLE IF NOT EXISTS document_identifiers (
    identifier_key TEXT PRIMARY KEY,
    batch_id TEXT,
    document_key TEXT,
    identifier TEXT NOT NULL,
    identifier_type TEXT NOT NULL,
    source_line_number INTEGER,
    extraction_method TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS dates (
    date_key TEXT PRIMARY KEY,
    batch_id TEXT,
    document_key TEXT,
    raw_value TEXT NOT NULL,
    normalized_start TEXT,
    normalized_end TEXT,
    precision TEXT NOT NULL DEFAULT 'UNKNOWN',
    source_line_number INTEGER,
    extraction_method TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS people (
    person_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    name TEXT NOT NULL,
    aliases_json TEXT NOT NULL DEFAULT '[]',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    status TEXT NOT NULL DEFAULT 'UNRESOLVED_CANDIDATE',
    first_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT '',
    UNIQUE(name)
);

CREATE TABLE IF NOT EXISTS organisations (
    organisation_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    name TEXT NOT NULL,
    aliases_json TEXT NOT NULL DEFAULT '[]',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    status TEXT NOT NULL DEFAULT 'UNRESOLVED_CANDIDATE',
    first_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT '',
    UNIQUE(name)
);

CREATE TABLE IF NOT EXISTS entity_mentions (
    mention_key TEXT PRIMARY KEY,
    batch_id TEXT,
    document_key TEXT,
    mention_type TEXT NOT NULL,
    mention_text TEXT NOT NULL,
    local_entity_key TEXT,
    canonical_id TEXT,
    source_line_number INTEGER,
    context_sha256 TEXT,
    extraction_method TEXT NOT NULL,
    confidence TEXT NOT NULL DEFAULT 'LOW',
    status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS locations (
    location_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    name TEXT NOT NULL,
    location_type TEXT NOT NULL DEFAULT 'UNKNOWN',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    status TEXT NOT NULL DEFAULT 'UNRESOLVED_CANDIDATE',
    first_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS relationships (
    relationship_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    subject_entity_key TEXT,
    predicate TEXT NOT NULL,
    object_entity_key TEXT,
    relationship_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    source_batch_id TEXT,
    supporting_document_keys TEXT NOT NULL DEFAULT '[]',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS document_relations (
    relation_key TEXT PRIMARY KEY,
    source_document_key TEXT,
    related_document_key TEXT,
    external_identifier TEXT,
    relation_type TEXT NOT NULL,
    reference_state TEXT NOT NULL,
    classification TEXT NOT NULL DEFAULT 'PROVENANCE SIGNAL ONLY',
    source_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS documents (
    document_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    source_key TEXT,
    external_identifier TEXT,
    original_filename TEXT NOT NULL,
    source_url TEXT,
    local_path TEXT,
    sha256 TEXT,
    size_bytes INTEGER,
    mime_type TEXT,
    retrieved_utc TEXT,
    availability_status TEXT NOT NULL DEFAULT 'NOT_CHECKED',
    authenticity_status TEXT NOT NULL DEFAULT 'NOT_ESTABLISHED',
    verification_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    duplicate_group TEXT,
    text_extraction_status TEXT NOT NULL DEFAULT 'NOT_ATTEMPTED',
    page_count INTEGER,
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS sources (
    source_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    source_url TEXT,
    viewer_url TEXT,
    source_type TEXT NOT NULL DEFAULT 'UNKNOWN',
    retrieved_utc TEXT,
    sha256 TEXT,
    local_path TEXT,
    availability_status TEXT NOT NULL DEFAULT 'NOT_CHECKED',
    authenticity_status TEXT NOT NULL DEFAULT 'NOT_ESTABLISHED',
    provenance_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS page_references (
    page_reference_key TEXT PRIMARY KEY,
    document_key TEXT NOT NULL,
    page_number INTEGER NOT NULL,
    document_identifier TEXT,
    text_sha256 TEXT,
    text_chars INTEGER,
    identifier_tokens_json TEXT NOT NULL DEFAULT '[]',
    text_path TEXT,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS court_proceedings (
    proceeding_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    title TEXT NOT NULL,
    jurisdiction TEXT,
    docket_identifier TEXT,
    date_start TEXT,
    date_end TEXT,
    proceeding_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    source_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS financial_transactions (
    transaction_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    transaction_date TEXT,
    amount TEXT,
    currency TEXT,
    payer_entity_key TEXT,
    payee_entity_key TEXT,
    description TEXT NOT NULL,
    transaction_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    source_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS historical_events (
    event_key TEXT PRIMARY KEY,
    canonical_id TEXT,
    event_date_start TEXT,
    event_date_end TEXT,
    title TEXT NOT NULL,
    location_key TEXT,
    description TEXT NOT NULL DEFAULT '',
    event_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    source_batch_id TEXT,
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS missing_documents (
    missing_key TEXT PRIMARY KEY,
    batch_id TEXT,
    referenced_identifier TEXT,
    description TEXT NOT NULL,
    requested_url TEXT,
    reason TEXT NOT NULL,
    recovery_status TEXT NOT NULL DEFAULT 'OPEN',
    recovery_path TEXT,
    priority TEXT NOT NULL DEFAULT 'UNASSESSED',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS unresolved_leads (
    lead_key TEXT PRIMARY KEY,
    batch_id TEXT,
    question TEXT NOT NULL,
    evidentiary_value TEXT NOT NULL DEFAULT 'UNASSESSED',
    novelty TEXT NOT NULL DEFAULT 'UNASSESSED',
    recoverability TEXT NOT NULL DEFAULT 'UNASSESSED',
    relevance TEXT NOT NULL DEFAULT 'UNASSESSED',
    priority TEXT NOT NULL DEFAULT 'UNASSESSED',
    lead_status TEXT NOT NULL DEFAULT 'OPEN',
    classification TEXT NOT NULL DEFAULT 'UNKNOWN',
    supporting_urls TEXT NOT NULL DEFAULT '[]',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS contradictions (
    contradiction_key TEXT PRIMARY KEY,
    batch_id TEXT,
    subject TEXT NOT NULL,
    statement_a TEXT NOT NULL,
    statement_b TEXT NOT NULL DEFAULT '',
    source_a TEXT,
    source_b TEXT,
    contradiction_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    notes TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS downloads (
    download_key TEXT PRIMARY KEY,
    batch_id TEXT,
    url_id TEXT,
    original_filename TEXT NOT NULL,
    local_path TEXT,
    sha256 TEXT,
    size_bytes INTEGER,
    content_type TEXT,
    http_status INTEGER,
    final_url TEXT,
    retrieved_utc TEXT,
    verification_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
    text_extraction_status TEXT NOT NULL DEFAULT 'NOT_ATTEMPTED',
    page_count INTEGER,
    duplicate_group TEXT,
    error TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS department_prompts (
    prompt_key TEXT PRIMARY KEY,
    batch_id TEXT,
    department_code TEXT NOT NULL,
    generated_utc TEXT NOT NULL,
    path TEXT NOT NULL,
    content_sha256 TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'GENERATED'
);

CREATE INDEX IF NOT EXISTS idx_urls_batch ON urls(batch_id);
CREATE INDEX IF NOT EXISTS idx_identifiers_identifier ON document_identifiers(identifier);
CREATE INDEX IF NOT EXISTS idx_dates_normalized ON dates(normalized_start);
CREATE INDEX IF NOT EXISTS idx_mentions_text ON entity_mentions(mention_text);
CREATE INDEX IF NOT EXISTS idx_documents_sha256 ON documents(sha256);
CREATE INDEX IF NOT EXISTS idx_sources_url ON sources(source_url);
CREATE INDEX IF NOT EXISTS idx_leads_status ON unresolved_leads(lead_status);
CREATE INDEX IF NOT EXISTS idx_missing_status ON missing_documents(recovery_status);
"""


def utc_now() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def normalise_path(path: Path) -> str:
    return path.as_posix()


def stable_key(prefix: str, *parts: object) -> str:
    payload = "\x1f".join(str(part) for part in parts)
    return f"{prefix}-{hashlib.sha256(payload.encode('utf-8')).hexdigest()[:16]}"


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def safe_project_path(project_root: Path, relative: str) -> Path:
    candidate = (project_root / relative).resolve()
    if not candidate.is_relative_to(project_root.resolve()):
        raise ValueError(f"path escapes project root: {relative}")
    return candidate


def repo_relative(repo_root: Path, path: Path) -> str:
    return path.resolve().relative_to(repo_root.resolve()).as_posix()


def write_new_bytes(path: Path, payload: bytes) -> Path:
    """Write additively; never replace a different existing file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.is_file() and path.read_bytes() == payload:
            return path
        stem = path.stem
        suffix = path.suffix
        index = 2
        while True:
            candidate = path.with_name(f"{stem}__DUP{index}{suffix}")
            if not candidate.exists():
                path = candidate
                break
            index += 1
    with path.open("xb") as handle:
        handle.write(payload)
    return path


def write_new_text(path: Path, text: str) -> Path:
    return write_new_bytes(path, text.encode("utf-8"))


def connect_db(project_root: Path) -> sqlite3.Connection:
    db_path = project_root / "nxivm_intelligence.sqlite3"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path, timeout=120)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = DELETE")
    connection.executescript(SCHEMA)
    connection.commit()
    return connection


def ensure_layout(project_root: Path) -> None:
    for relative in (
        "00_CONTROL",
        "01_RAW_RESEARCH_BATCHES",
        "02_EXTRACTED_METADATA",
        "03_VERIFICATION/downloads",
        "03_VERIFICATION/text",
        "04_VERIFIED_FINDINGS",
        "05_DEPARTMENT_FEEDBACK",
        "06_INGESTION_REPORTS",
        "07_RECOVERY_QUEUE",
        "09_REGISTERS",
    ):
        (project_root / relative).mkdir(parents=True, exist_ok=True)


def set_meta(connection: sqlite3.Connection, key: str, value: str) -> None:
    connection.execute(
        "INSERT INTO meta(key,value) VALUES(?,?) "
        "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
        (key, value),
    )


def insert_ignore(
    connection: sqlite3.Connection, table: str, row: dict[str, object]
) -> None:
    columns = list(row)
    placeholders = ",".join("?" for _ in columns)
    names = ",".join(columns)
    connection.execute(
        f"INSERT OR IGNORE INTO {table} ({names}) VALUES ({placeholders})",
        [row[column] for column in columns],
    )


def normalise_url(url: str) -> str:
    cleaned = html.unescape(url.strip())
    cleaned = cleaned.rstrip(".,;:!?)]}>")
    parts = urlsplit(cleaned)
    if parts.scheme.lower() not in {"http", "https"} or not parts.netloc:
        return cleaned
    host = parts.hostname.lower() if parts.hostname else ""
    port = parts.port
    netloc = host
    if parts.username or parts.password:
        netloc = parts.netloc
    elif port and not ((parts.scheme.lower() == "http" and port == 80) or
                       (parts.scheme.lower() == "https" and port == 443)):
        netloc = f"{host}:{port}"
    return urlunsplit(
        (parts.scheme.lower(), netloc, parts.path or "/", parts.query, "")
    )


def extract_urls(text: str) -> list[tuple[str, list[int]]]:
    occurrences: dict[str, tuple[str, list[int]]] = {}
    for line_number, line in enumerate(text.splitlines(), start=1):
        for match in URL_PATTERN.finditer(line):
            original = html.unescape(match.group(0)).rstrip(".,;:!?)]}>")
            normalized = normalise_url(original)
            if normalized not in occurrences:
                occurrences[normalized] = (original, [])
            occurrences[normalized][1].append(line_number)
    return list(occurrences.values())


def normalize_entity_name(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip(" \t\r\n-–—•:;,.")).strip()


def line_context_hash(line: str) -> str:
    return sha256_bytes(re.sub(r"\s+", " ", line.strip()).encode("utf-8"))


def classify_identifier(identifier: str) -> str:
    value = identifier.upper()
    if value.startswith("EFTA"):
        return "EFTA_IDENTIFIER"
    if re.fullmatch(r"(?:S|D|P|O|L|R|E|C|EV|CA)\d{6}", value):
        return "CANONICAL_ID_SIGNAL"
    if value.startswith("["):
        return "LEGAL_CITATION_CANDIDATE"
    return "LABELLED_IDENTIFIER_CANDIDATE"


def extract_identifiers(
    text: str, batch_id: str | None = None, document_key: str | None = None
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    seen: set[tuple[str, int]] = set()
    for line_number, line in enumerate(text.splitlines(), start=1):
        candidates = (
            list(EFTA_PATTERN.findall(line))
            + list(CANONICAL_ID_PATTERN.findall(line))
            + list(CITATION_PATTERN.findall(line))
            + list(IDENTIFIER_LABEL_PATTERN.findall(line))
        )
        for candidate in candidates:
            identifier = re.sub(r"\s+", " ", candidate.strip())
            key = (identifier.upper(), line_number)
            if not identifier or key in seen:
                continue
            seen.add(key)
            rows.append(
                {
                    "identifier_key": stable_key(
                        "IDENT", batch_id or "", document_key or "", identifier, line_number
                    ),
                    "batch_id": batch_id,
                    "document_key": document_key,
                    "identifier": identifier,
                    "identifier_type": classify_identifier(identifier),
                    "source_line_number": line_number,
                    "extraction_method": "REGEX_CANDIDATE",
                    "status": "UNREVIEWED",
                    "notes": "Identifier signal only; no authenticity or legal effect inferred.",
                }
            )
    return rows


def parse_date(value: str) -> tuple[str | None, str]:
    value_clean = re.sub(r"\s+", " ", value.strip())
    for fmt, precision in (
        ("%Y-%m-%d", "day"),
        ("%B %d, %Y", "day"),
        ("%b %d, %Y", "day"),
    ):
        try:
            parsed = datetime.strptime(value_clean, fmt)
            return parsed.date().isoformat(), precision
        except ValueError:
            continue
    if re.fullmatch(r"(?:19|20)\d{2}", value_clean):
        return f"{value_clean}-01-01", "year"
    return None, "UNKNOWN"


def extract_dates(
    text: str, batch_id: str | None = None, document_key: str | None = None
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    seen: set[tuple[str, int]] = set()
    for line_number, line in enumerate(text.splitlines(), start=1):
        for pattern in DATE_PATTERNS:
            for match in pattern.finditer(line):
                raw = match.group(0)
                key = (raw.lower(), line_number)
                if key in seen:
                    continue
                seen.add(key)
                normalized, precision = parse_date(raw)
                rows.append(
                    {
                        "date_key": stable_key(
                            "DATE", batch_id or "", document_key or "", raw, line_number
                        ),
                        "batch_id": batch_id,
                        "document_key": document_key,
                        "raw_value": raw,
                        "normalized_start": normalized,
                        "normalized_end": normalized,
                        "precision": precision,
                        "source_line_number": line_number,
                        "extraction_method": "REGEX_CANDIDATE",
                        "status": "UNREVIEWED",
                        "notes": "Date signal extracted from supplied text; context requires review.",
                    }
                )
    return rows


def split_heading_values(value: str) -> list[str]:
    if not value:
        return []
    return [
        normalize_entity_name(part)
        for part in re.split(r";|\||•", value)
        if normalize_entity_name(part)
    ]


def candidate_entities(
    text: str, batch_id: str | None = None, document_key: str | None = None
) -> list[dict[str, object]]:
    candidates: list[dict[str, object]] = []
    seen: set[tuple[str, str, int]] = set()
    heading_type: str | None = None
    for line_number, line in enumerate(text.splitlines(), start=1):
        heading = HEADING_PATTERN.match(line)
        if heading:
            label = heading.group(1).lower()
            heading_type = (
                "ORGANISATION"
                if label in {
                    "organisations",
                    "organizations",
                    "organisation",
                    "organization",
                    "entities",
                    "companies",
                    "corporations",
                }
                else "PERSON"
            )
            for value in split_heading_values(heading.group(2)):
                candidates.append(
                    {
                        "mention_type": heading_type,
                        "mention_text": value,
                        "source_line_number": line_number,
                        "context_sha256": line_context_hash(line),
                        "extraction_method": "LABELLED_SECTION_CANDIDATE",
                        "confidence": "MEDIUM",
                    }
                )
            continue
        if not line.strip():
            heading_type = None
        if heading_type and re.match(r"^\s*(?:[-*]|\d+[.)])\s+", line):
            value = re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", line)
            for part in split_heading_values(value):
                key = (heading_type, part.casefold(), line_number)
                if key not in seen:
                    seen.add(key)
                    candidates.append(
                        {
                            "mention_type": heading_type,
                            "mention_text": part,
                            "source_line_number": line_number,
                            "context_sha256": line_context_hash(line),
                            "extraction_method": "LABELLED_SECTION_CANDIDATE",
                            "confidence": "MEDIUM",
                        }
                    )

        for match in ORG_SUFFIX_PATTERN.finditer(line):
            value = normalize_entity_name(match.group(0))
            if value in STOPWORDS:
                continue
            key = ("ORGANISATION", value.casefold(), line_number)
            if key not in seen:
                seen.add(key)
                candidates.append(
                    {
                        "mention_type": "ORGANISATION",
                        "mention_text": value,
                        "source_line_number": line_number,
                        "context_sha256": line_context_hash(line),
                        "extraction_method": "ORG_SUFFIX_CANDIDATE",
                        "confidence": "LOW",
                    }
                )

        for match in PERSON_PATTERN.finditer(line):
            value = normalize_entity_name(match.group(0))
            if value in STOPWORDS or any(
                token in value.casefold()
                for token in (
                    "intelligence command",
                    "research batch",
                    "document register",
                    "source register",
                    "department intelligence",
                )
            ):
                continue
            if ORG_SUFFIX_PATTERN.search(value):
                continue
            key = ("PERSON", value.casefold(), line_number)
            if key not in seen:
                seen.add(key)
                candidates.append(
                    {
                        "mention_type": "PERSON",
                        "mention_text": value,
                        "source_line_number": line_number,
                        "context_sha256": line_context_hash(line),
                        "extraction_method": "CAPITALISED_SPAN_CANDIDATE",
                        "confidence": "LOW",
                    }
                )
    return candidates


def classify_url_kind(url: str) -> str:
    path = urlsplit(url).path.lower()
    extension = Path(path).suffix
    if extension in {".pdf", ".doc", ".docx", ".odt", ".rtf", ".txt", ".md"}:
        return "DOCUMENT_CANDIDATE"
    if extension in {".csv", ".tsv", ".json", ".xml", ".yaml", ".yml"}:
        return "STRUCTURED_DATA_CANDIDATE"
    if extension in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp"}:
        return "IMAGE_CANDIDATE"
    if extension in {".mp3", ".wav", ".mp4", ".mov", ".m4a"}:
        return "MEDIA_CANDIDATE"
    if extension in {".html", ".htm"}:
        return "WEB_CAPTURE_CANDIDATE"
    return "UNCLASSIFIED"


def public_http_url(url: str) -> tuple[bool, str]:
    parts = urlsplit(url)
    if parts.scheme.lower() not in {"http", "https"}:
        return False, "NON_HTTP_SCHEME"
    if not parts.hostname:
        return False, "MISSING_HOST"
    if parts.username or parts.password:
        return False, "URL_CREDENTIALS_PRESENT"
    hostname = parts.hostname.lower().rstrip(".")
    if (
        hostname in {"localhost", "localhost.localdomain"}
        or hostname.endswith(".local")
        or hostname.endswith(".internal")
    ):
        return False, "LOCAL_OR_INTERNAL_HOST"
    try:
        address = ipaddress.ip_address(hostname)
        if not address.is_global:
            return False, "NON_PUBLIC_IP_LITERAL"
    except ValueError:
        pass
    if SENSITIVE_QUERY_PATTERN.search(parts.query):
        return False, "SENSITIVE_QUERY_NOT_FETCHED"
    return True, ""


def probe_url(url: str) -> dict[str, object]:
    allowed, reason = public_http_url(url)
    if not allowed:
        return {
            "availability_status": (
                "NOT_CHECKED_SENSITIVE_URL"
                if reason == "SENSITIVE_QUERY_NOT_FETCHED"
                else "NOT_CHECKED_UNSAFE_URL"
            ),
            "authenticity_status": "NOT_ESTABLISHED",
            "error": reason,
        }
    request = Request(
        url,
        headers={
            "User-Agent": "NXIVM-research-intake/1.0",
            "Accept": "*/*",
            "Range": "bytes=0-4095",
        },
    )
    try:
        with urlopen(request, timeout=30) as response:
            response.read(4096)
            status = int(getattr(response, "status", 200))
            content_type = response.headers.get("Content-Type", "")
            content_length = response.headers.get("Content-Length", "")
            final_url = response.geturl()
            final_allowed, final_reason = public_http_url(final_url)
            return {
                "availability_status": (
                    "REACHABLE_PUBLIC_ENDPOINT"
                    if 200 <= status < 400 and final_allowed
                    else "REDIRECT_NOT_FETCHED"
                ),
                "http_status": status,
                "final_url": final_url,
                "content_type": content_type,
                "content_length": content_length,
                "authenticity_status": "URL_REACHABLE_IDENTITY_UNVERIFIED",
                "error": "" if final_allowed else final_reason,
            }
    except HTTPError as error:
        status = int(error.code)
        availability = {
            401: "ACCESS_RESTRICTED",
            403: "ACCESS_RESTRICTED",
            404: "NOT_FOUND",
            410: "NOT_FOUND",
        }.get(status, "HTTP_ERROR")
        return {
            "availability_status": availability,
            "http_status": status,
            "final_url": error.geturl(),
            "content_type": error.headers.get("Content-Type", ""),
            "authenticity_status": "NOT_ESTABLISHED",
            "error": f"HTTP {status}",
        }
    except (URLError, TimeoutError, OSError) as error:
        return {
            "availability_status": "UNREACHABLE",
            "authenticity_status": "NOT_ESTABLISHED",
            "error": f"{type(error).__name__}: {error}",
        }


def filename_from_response(headers: object, final_url: str) -> str:
    content_disposition = ""
    if hasattr(headers, "get"):
        content_disposition = str(headers.get("Content-Disposition", ""))
    match = re.search(
        r"filename\*\s*=\s*UTF-8''([^;]+)|filename\s*=\s*\"?([^\";]+)",
        content_disposition,
        re.IGNORECASE,
    )
    if match:
        value = match.group(1) or match.group(2)
        return unquote(value).strip()
    value = Path(unquote(urlsplit(final_url).path)).name
    return value or "downloaded_source"


def safe_filename(value: str) -> str:
    value = re.sub(r"[\x00-\x1f<>:\"/\\|?*]", "_", value).strip(" .")
    return value[:240] or "downloaded_source"


def unique_download_path(directory: Path, filename: str) -> Path:
    candidate = directory / safe_filename(filename)
    if not candidate.exists():
        return candidate
    index = 2
    while True:
        candidate = directory / f"{Path(filename).stem}__DUP{index}{Path(filename).suffix}"
        if not candidate.exists():
            return candidate
        index += 1


def existing_source_for_url(
    connection: sqlite3.Connection, url: str
) -> sqlite3.Row | None:
    normalized = normalise_url(url)
    for row in connection.execute(
        "SELECT * FROM sources WHERE source_url IS NOT NULL OR viewer_url IS NOT NULL"
    ):
        if row["source_url"] and normalise_url(row["source_url"]) == normalized:
            return row
        if row["viewer_url"] and normalise_url(row["viewer_url"]) == normalized:
            return row
    return None


def existing_document_for_hash(
    connection: sqlite3.Connection, sha256: str
) -> sqlite3.Row | None:
    return connection.execute(
        "SELECT * FROM documents WHERE sha256=? ORDER BY canonical_id IS NULL, document_key LIMIT 1",
        (sha256,),
    ).fetchone()


def extract_text_from_document(
    path: Path, text_path: Path
) -> tuple[str, list[str], str]:
    extension = path.suffix.lower()
    if extension == ".pdf":
        try:
            from pypdf import PdfReader

            reader = PdfReader(str(path))
            pages = [(page.extract_text() or "") for page in reader.pages]
            text = "\n\f\n".join(pages)
            written = write_new_text(text_path, text)
            return text, pages, f"PYPDF:{repo_relative(REPO_ROOT, written)}"
        except Exception:
            pass
        executable = shutil.which("pdftotext")
        if executable:
            try:
                result = subprocess.run(
                    [executable, "-layout", str(path), "-"],
                    capture_output=True,
                    text=True,
                    timeout=120,
                    check=False,
                )
                if result.returncode == 0 and result.stdout:
                    written = write_new_text(text_path, result.stdout)
                    return result.stdout, result.stdout.split("\f"), (
                        f"PDFTOTEXT:{repo_relative(REPO_ROOT, written)}"
                    )
            except (OSError, subprocess.SubprocessError):
                pass
        return "", [], "TEXT_EXTRACTION_UNAVAILABLE"

    if extension in {".html", ".htm"}:
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
            raw = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", raw)
            text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))
            text = re.sub(r"[ \t]+\n", "\n", text)
            text = re.sub(r"\n{3,}", "\n\n", text).strip()
            written = write_new_text(text_path, text)
            return text, [text], f"HTML_TEXT:{repo_relative(REPO_ROOT, written)}"
        except OSError:
            return "", [], "TEXT_EXTRACTION_FAILED"

    if extension in {
        ".txt",
        ".md",
        ".csv",
        ".tsv",
        ".json",
        ".jsonl",
        ".ndjson",
        ".xml",
        ".yaml",
        ".yml",
        ".rtf",
    }:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
            written = write_new_text(text_path, text)
            return text, [text], f"PLAIN_TEXT:{repo_relative(REPO_ROOT, written)}"
        except OSError:
            return "", [], "TEXT_EXTRACTION_FAILED"
    return "", [], "UNSUPPORTED_TEXT_FORMAT"


def add_extractions(
    connection: sqlite3.Connection,
    text: str,
    batch_id: str | None,
    document_key: str | None,
) -> dict[str, int]:
    identifiers = extract_identifiers(text, batch_id, document_key)
    dates = extract_dates(text, batch_id, document_key)
    entities = candidate_entities(text, batch_id, document_key)
    for row in identifiers:
        insert_ignore(connection, "document_identifiers", row)
    for row in dates:
        insert_ignore(connection, "dates", row)
    entity_count = 0
    for row in entities:
        mention_type = str(row["mention_type"])
        mention_text = str(row["mention_text"])
        table = "people" if mention_type == "PERSON" else "organisations"
        prefix = "PERSON" if mention_type == "PERSON" else "ORG"
        key_column = "person_key" if mention_type == "PERSON" else "organisation_key"
        local_key = stable_key(prefix, mention_text.casefold())
        insert_ignore(
            connection,
            table,
            {
                key_column: local_key,
                "canonical_id": None,
                "name": mention_text,
                "aliases_json": "[]",
                "classification": "UNKNOWN",
                "status": "UNRESOLVED_CANDIDATE",
                "first_batch_id": batch_id,
                "notes": (
                    "Stable local candidate key only. Exact spelling match is not "
                    "identity resolution."
                ),
            },
        )
        mention_key = stable_key(
            "MENTION",
            batch_id or "",
            document_key or "",
            mention_type,
            mention_text,
            row["source_line_number"],
        )
        insert_ignore(
            connection,
            "entity_mentions",
            {
                "mention_key": mention_key,
                "batch_id": batch_id,
                "document_key": document_key,
                "mention_type": mention_type,
                "mention_text": mention_text,
                "local_entity_key": local_key,
                "canonical_id": None,
                "source_line_number": row["source_line_number"],
                "context_sha256": row["context_sha256"],
                "extraction_method": row["extraction_method"],
                "confidence": row["confidence"],
                "status": "UNREVIEWED",
                "notes": "Candidate mention; human review required.",
            },
        )
        entity_count += 1
    return {
        "identifiers": len(identifiers),
        "dates": len(dates),
        "entity_mentions": entity_count,
    }


def report_lines(text: str) -> list[tuple[int, str]]:
    return [
        (number, re.sub(r"\s+", " ", line).strip())
        for number, line in enumerate(text.splitlines(), start=1)
        if line.strip()
    ]


def add_review_candidates(
    connection: sqlite3.Connection, text: str, batch_id: str
) -> dict[str, int]:
    leads = 0
    contradictions = 0
    missing = 0
    for line_number, line in report_lines(text):
        if not REVIEW_LINE_PATTERN.search(line):
            continue
        lowered = line.casefold()
        if any(
            token in lowered
            for token in ("contradict", "inconsistent", "conflict", "dispute")
        ):
            insert_ignore(
                connection,
                "contradictions",
                {
                    "contradiction_key": stable_key("CONTRADICTION", batch_id, line_number),
                    "batch_id": batch_id,
                    "subject": f"Candidate contradiction at source line {line_number}",
                    "statement_a": line[:1500],
                    "statement_b": "",
                    "source_a": f"{batch_id}:line-{line_number}",
                    "source_b": None,
                    "contradiction_status": "UNREVIEWED",
                    "notes": (
                        "Machine-extracted candidate only; a second attributable "
                        "statement is required before this is a contradiction."
                    ),
                },
            )
            contradictions += 1
        if any(
            token in lowered
            for token in (
                "missing",
                "unavailable",
                "inaccessible",
                "exhibit",
                "attachment",
            )
        ):
            insert_ignore(
                connection,
                "missing_documents",
                {
                    "missing_key": stable_key("MISSING", batch_id, line_number),
                    "batch_id": batch_id,
                    "referenced_identifier": None,
                    "description": f"Candidate missing-record reference at source line {line_number}",
                    "requested_url": None,
                    "reason": line[:1500],
                    "recovery_status": "OPEN",
                    "recovery_path": None,
                    "priority": "UNASSESSED",
                    "notes": (
                        "Raw line is preserved in the original batch. This register "
                        "row requires human normalization."
                    ),
                },
            )
            missing += 1
        if any(
            token in lowered
            for token in (
                "lead",
                "unresolved",
                "open question",
                "follow-up",
                "verify",
                "corroborat",
                "unsupported",
                "not established",
            )
        ):
            insert_ignore(
                connection,
                "unresolved_leads",
                {
                    "lead_key": stable_key("LEAD", batch_id, line_number),
                    "batch_id": batch_id,
                    "question": line[:2000],
                    "evidentiary_value": "UNASSESSED",
                    "novelty": "UNASSESSED",
                    "recoverability": "UNASSESSED",
                    "relevance": "UNASSESSED",
                    "priority": "UNASSESSED",
                    "lead_status": "OPEN",
                    "classification": "UNKNOWN",
                    "supporting_urls": "[]",
                    "notes": (
                        "Machine-extracted report lead. It is not a verified claim "
                        "or finding."
                    ),
                },
            )
            leads += 1
    return {"leads": leads, "contradictions": contradictions, "missing": missing}


def insert_probe(
    connection: sqlite3.Connection,
    batch_id: str,
    url_id: str,
    result: dict[str, object],
) -> None:
    connection.execute(
        """
        UPDATE urls SET availability_status=?, http_status=?, final_url=?,
            content_type=?, content_length=?, authenticity_status=?,
            checked_utc=?, error=? WHERE url_id=?
        """,
        (
            result.get("availability_status", "NOT_CHECKED"),
            result.get("http_status"),
            result.get("final_url"),
            result.get("content_type"),
            result.get("content_length"),
            result.get("authenticity_status", "NOT_ESTABLISHED"),
            utc_now(),
            result.get("error", ""),
            url_id,
        ),
    )


def insert_downloaded_document(
    connection: sqlite3.Connection,
    project_root: Path,
    repo_root: Path,
    batch_id: str,
    url_id: str,
    url: str,
    probe: dict[str, object],
    download_path: Path,
    original_filename: str,
    retrieval_utc: str,
) -> dict[str, object]:
    digest = sha256_file(download_path)
    size = download_path.stat().st_size
    existing = existing_document_for_hash(connection, digest)
    duplicate_group = f"HASH-{digest[:16]}"
    download_key = stable_key("DOWNLOAD", batch_id, url)
    text_path = project_root / "03_VERIFICATION" / "text" / f"{digest}.txt"
    text, pages, extraction_status = extract_text_from_document(download_path, text_path)
    connection.execute(
        """
        INSERT OR IGNORE INTO downloads(
            download_key,batch_id,url_id,original_filename,local_path,sha256,
            size_bytes,content_type,http_status,final_url,retrieved_utc,
            verification_status,text_extraction_status,page_count,duplicate_group,error
        ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        (
            download_key,
            batch_id,
            url_id,
            original_filename,
            repo_relative(repo_root, download_path),
            digest,
            size,
            probe.get("content_type", ""),
            probe.get("http_status"),
            probe.get("final_url", url),
            retrieval_utc,
            (
                "EXACT_HASH_DUPLICATE_OF_EXISTING_DOCUMENT"
                if existing
                else "PUBLIC_RETRIEVED_HASHED_UNREVIEWED"
            ),
            extraction_status,
            len(pages) if pages else None,
            duplicate_group,
            "",
        ),
    )

    if existing:
        document_key = str(existing["document_key"])
        verification = "EXACT_HASH_DUPLICATE_OF_EXISTING_DOCUMENT"
    else:
        document_key = f"DOC-{digest}"
        source_key = stable_key("SRC", batch_id, url)
        insert_ignore(
            connection,
            "sources",
            {
                "source_key": source_key,
                "canonical_id": None,
                "source_url": url,
                "viewer_url": None,
                "source_type": "PUBLIC_URL_RETRIEVAL_CANDIDATE",
                "retrieved_utc": retrieval_utc,
                "sha256": digest,
                "local_path": repo_relative(repo_root, download_path),
                "availability_status": "REACHABLE_PUBLIC_ENDPOINT",
                "authenticity_status": probe.get(
                    "authenticity_status", "NOT_ESTABLISHED"
                ),
                "provenance_status": "URL_RETRIEVED_UNREVIEWED",
                "notes": (
                    "Working-layer retrieval only. Host reachability does not "
                    "establish source authenticity."
                ),
            },
        )
        insert_ignore(
            connection,
            "documents",
            {
                "document_key": document_key,
                "canonical_id": None,
                "source_key": source_key,
                "external_identifier": (
                    EFTA_PATTERN.search(original_filename).group(0)
                    if EFTA_PATTERN.search(original_filename)
                    else None
                ),
                "original_filename": original_filename,
                "source_url": url,
                "local_path": repo_relative(repo_root, download_path),
                "sha256": digest,
                "size_bytes": size,
                "mime_type": probe.get("content_type")
                or mimetypes.guess_type(original_filename)[0],
                "retrieved_utc": retrieval_utc,
                "availability_status": "REACHABLE_PUBLIC_ENDPOINT",
                "authenticity_status": probe.get(
                    "authenticity_status", "NOT_ESTABLISHED"
                ),
                "verification_status": "PUBLIC_RETRIEVED_HASHED_UNREVIEWED",
                "duplicate_group": duplicate_group,
                "text_extraction_status": extraction_status,
                "page_count": len(pages) if pages else None,
                "classification": "UNKNOWN",
                "notes": (
                    "Not a canonical D record. Review and additive migration are "
                    "required before promotion."
                ),
            },
        )
    connection.execute(
        """
        UPDATE downloads SET text_extraction_status=?, page_count=?
        WHERE download_key=?
        """,
        (extraction_status, len(pages) if pages else None, download_key),
    )

    if pages:
        for page_number, page_text in enumerate(pages, start=1):
            page_ids = sorted(
                set(EFTA_PATTERN.findall(page_text))
                | set(CANONICAL_ID_PATTERN.findall(page_text))
            )
            page_key = stable_key("PAGE", document_key, page_number)
            insert_ignore(
                connection,
                "page_references",
                {
                    "page_reference_key": page_key,
                    "document_key": document_key,
                    "page_number": page_number,
                    "document_identifier": page_ids[0] if page_ids else None,
                    "text_sha256": sha256_bytes(page_text.encode("utf-8")),
                    "text_chars": len(page_text),
                    "identifier_tokens_json": json.dumps(page_ids),
                    "text_path": repo_relative(repo_root, text_path),
                    "notes": "Page reference generated from local text extraction.",
                },
            )
        add_extractions(connection, text, batch_id, document_key)
    return {
        "download_key": download_key,
        "document_key": document_key,
        "sha256": digest,
        "size_bytes": size,
        "text_extraction_status": extraction_status,
        "page_count": len(pages) if pages else 0,
        "verification_status": verification,
    }


def download_public_url(
    project_root: Path,
    repo_root: Path,
    batch_id: str,
    url_id: str,
    url: str,
    probe: dict[str, object],
    max_bytes: int,
) -> tuple[dict[str, object] | None, str | None]:
    allowed, reason = public_http_url(url)
    if not allowed:
        return None, reason
    final_url = str(probe.get("final_url") or url)
    final_allowed, final_reason = public_http_url(final_url)
    if not final_allowed:
        return None, final_reason
    directory = project_root / "03_VERIFICATION" / "downloads" / batch_id
    directory.mkdir(parents=True, exist_ok=True)
    request = Request(
        url,
        headers={"User-Agent": "NXIVM-research-intake/1.0", "Accept": "*/*"},
    )
    retrieval_utc = utc_now()
    temporary: Path | None = None
    try:
        with urlopen(request, timeout=60) as response:
            filename = filename_from_response(response.headers, response.geturl())
            destination = unique_download_path(directory, filename)
            temporary = destination.with_name(destination.name + ".part")
            total = 0
            with temporary.open("xb") as handle:
                while True:
                    block = response.read(1024 * 1024)
                    if not block:
                        break
                    total += len(block)
                    if total > max_bytes:
                        raise ValueError(
                            f"download exceeds configured limit of {max_bytes} bytes"
                        )
                    handle.write(block)
            temporary.replace(destination)
            probe_copy = dict(probe)
            probe_copy["final_url"] = response.geturl()
            probe_copy["content_type"] = response.headers.get(
                "Content-Type", probe_copy.get("content_type", "")
            )
            return (
                insert_downloaded_document(
                    sqlite3.connect(":memory:"),  # replaced by caller; never reached
                    project_root,
                    repo_root,
                    batch_id,
                    url_id,
                    url,
                    probe_copy,
                    destination,
                    filename,
                    retrieval_utc,
                ),
                None,
            )
    except Exception as error:
        if temporary and temporary.exists():
            temporary.unlink()
        return None, f"{type(error).__name__}: {error}"


def download_public_url_with_connection(
    connection: sqlite3.Connection,
    project_root: Path,
    repo_root: Path,
    batch_id: str,
    url_id: str,
    url: str,
    probe: dict[str, object],
    max_bytes: int,
) -> tuple[dict[str, object] | None, str | None]:
    """Connection-aware wrapper kept separate to make partial failures explicit."""
    allowed, reason = public_http_url(url)
    if not allowed:
        return None, reason
    final_url = str(probe.get("final_url") or url)
    final_allowed, final_reason = public_http_url(final_url)
    if not final_allowed:
        return None, final_reason
    directory = project_root / "03_VERIFICATION" / "downloads" / batch_id
    directory.mkdir(parents=True, exist_ok=True)
    request = Request(
        url,
        headers={"User-Agent": "NXIVM-research-intake/1.0", "Accept": "*/*"},
    )
    retrieval_utc = utc_now()
    temporary: Path | None = None
    try:
        with urlopen(request, timeout=60) as response:
            filename = filename_from_response(response.headers, response.geturl())
            destination = unique_download_path(directory, filename)
            temporary = destination.with_name(destination.name + ".part")
            total = 0
            with temporary.open("xb") as handle:
                while True:
                    block = response.read(1024 * 1024)
                    if not block:
                        break
                    total += len(block)
                    if total > max_bytes:
                        raise ValueError(
                            f"download exceeds configured limit of {max_bytes} bytes"
                        )
                    handle.write(block)
            temporary.replace(destination)
            probe_copy = dict(probe)
            probe_copy["final_url"] = response.geturl()
            probe_copy["content_type"] = response.headers.get(
                "Content-Type", probe_copy.get("content_type", "")
            )
            return (
                insert_downloaded_document(
                    connection,
                    project_root,
                    repo_root,
                    batch_id,
                    url_id,
                    url,
                    probe_copy,
                    destination,
                    filename,
                    retrieval_utc,
                ),
                None,
            )
    except Exception as error:
        if temporary and temporary.exists():
            temporary.unlink()
        return None, f"{type(error).__name__}: {error}"


def prompt_text(
    department_code: str,
    batch_id: str,
    open_leads: list[str],
    missing: list[str],
    failed_urls: list[str],
) -> str:
    known_present = (
        "The existing NXIVM/EFTA collection contains 15 canonical PDFs "
        "(D004105-D004119; EFTA00129111, EFTA00129247, EFTA00129253, "
        "EFTA00155102, EFTA00155104, EFTA00159130, EFTA00732367, "
        "EFTA01651430, EFTA01658495, EFTA01660879, EFTA01660880, "
        "EFTA01660883, EFTA01660885, EFTA01660888, EFTA01681961). "
        "Do not retrieve those merely to repeat material already present; "
        "independent verification is appropriate only when it answers a "
        "specific outstanding question."
    )
    common = [
        "Treat the supplied AI report as an unverified research lead.",
        "Return source URLs, exact document identifiers, retrieval dates, and page references.",
        "Separate direct record observations from reported statements, hypotheses, and unknowns.",
        "Do not infer wrongdoing from a shared name, association, officer, organisation, or date overlap.",
        "Do not bypass authentication, sealed-record restrictions, paywalls, or access controls.",
        known_present,
    ]
    department_questions = {
        "NX-01": [
            "Can each newly mentioned person or organisation be resolved from attributable independent records without conflating name matches?",
            "Are any person, organisation, or document overlaps with the other three departments independently documented?",
            "Do public records establish a relationship, or only co-occurrence and transmission context?",
            "Which referenced exhibits, attachments, or related records remain missing and recoverable through lawful public sources?",
        ],
        "NX-02": [
            "What official court, regulatory, legislative, or agency record independently verifies the report's substantive assertions?",
            "Can each docket, case, exhibit, filing, or agency identifier be confirmed at an authoritative public endpoint?",
            "What is the procedural status and provenance of each located record, and what remains legally unestablished?",
            "Are any referenced official records unavailable, restricted, sealed, or only described by a secondary source?",
        ],
        "NX-03": [
            "Which corporate registry records independently confirm each named organisation, officer, subsidiary, or historical name?",
            "Are any officer or ownership overlaps documented by dated filings rather than name similarity?",
            "Are any financial transactions supported by primary statements, filings, invoices, judgments, or other attributable records?",
            "Which corporate or financial records are missing, recoverable, or restricted, and what exact identifiers are needed?",
        ],
        "NX-04": [
            "Which contemporaneous archival, library, newspaper, or institutional records can independently date and contextualise the report?",
            "Do historical records document organisational changes, predecessor/successor entities, or terminology changes?",
            "Can the provenance and custody of each cited historical record be established without relying on repeated AI summaries?",
            "Which referenced archival series, exhibits, or source records are missing, and what lawful access route exists?",
        ],
    }
    lines = [
        f"# {department_code} follow-up research prompt",
        "",
        f"Research batch: `{batch_id}`",
        "",
        "## Scope",
        "",
        *[f"- {item}" for item in common],
        "",
        "## Outstanding questions for this department",
        "",
        *[f"- {item}" for item in department_questions[department_code]],
    ]
    if open_leads:
        lines.extend(["", "## Batch-specific open lead references", ""])
        lines.extend(f"- {item}" for item in open_leads[:25])
    if missing:
        lines.extend(["", "## Batch-specific recovery questions", ""])
        lines.extend(f"- {item}" for item in missing[:25])
    if failed_urls:
        lines.extend(["", "## URL verification failures to resolve", ""])
        lines.extend(f"- {item}" for item in failed_urls[:25])
    lines.extend(
        [
            "",
            "Return only questions answered, sources checked, records obtained, "
            "records not obtained, and residual uncertainty. Do not present an "
            "unverified proposition as an established fact.",
            "",
        ]
    )
    return "\n".join(lines)


def generate_prompts(
    connection: sqlite3.Connection, project_root: Path, batch_id: str
) -> list[Path]:
    leads = [
        row["question"]
        for row in connection.execute(
            "SELECT question FROM unresolved_leads WHERE lead_status='OPEN' "
            "AND (batch_id=? OR batch_id='BASELINE-NXIVM-EFTA') ORDER BY lead_key",
            (batch_id,),
        )
    ]
    missing = [
        row["description"]
        for row in connection.execute(
            "SELECT description FROM missing_documents WHERE recovery_status='OPEN' "
            "AND (batch_id=? OR batch_id='BASELINE-NXIVM-EFTA') ORDER BY missing_key",
            (batch_id,),
        )
    ]
    failed_urls = [
        f"{row['url']} — {row['availability_status']}: {row['error']}"
        for row in connection.execute(
            "SELECT url,availability_status,error FROM urls WHERE batch_id=? "
            "AND availability_status NOT IN ('REACHABLE_PUBLIC_ENDPOINT',"
            "'ALREADY_PRESENT_CANONICAL') ORDER BY url",
            (batch_id,),
        )
    ]
    directory = project_root / "05_DEPARTMENT_FEEDBACK" / batch_id
    directory.mkdir(parents=True, exist_ok=True)
    generated = utc_now()
    stamp = generated.replace("-", "").replace(":", "").replace("Z", "")
    paths: list[Path] = []
    for code in DEPARTMENTS:
        content = prompt_text(code, batch_id, leads, missing, failed_urls)
        path = directory / f"{code}_FOLLOWUP_{stamp}.md"
        path = write_new_text(path, content)
        key = stable_key("PROMPT", batch_id, code, path.name)
        insert_ignore(
            connection,
            "department_prompts",
            {
                "prompt_key": key,
                "batch_id": batch_id,
                "department_code": code,
                "generated_utc": generated,
                "path": repo_relative(REPO_ROOT, path),
                "content_sha256": sha256_bytes(content.encode("utf-8")),
                "status": "GENERATED",
            },
        )
        paths.append(path)
    return paths


def export_snapshot(
    connection: sqlite3.Connection, project_root: Path, label: str
) -> Path:
    stamp = utc_now().replace("-", "").replace(":", "").replace("Z", "")
    safe_label = re.sub(r"[^A-Za-z0-9_.-]+", "_", label)
    directory = project_root / "09_REGISTERS" / f"SNAPSHOT_{stamp}_{safe_label}"
    directory.mkdir(parents=True, exist_ok=False)
    counts: dict[str, int] = {}
    for table in EXPORT_TABLES:
        rows = connection.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall()
        columns = [description[0] for description in connection.execute(
            f"SELECT * FROM {table} LIMIT 0"
        ).description]
        with (directory / f"{table}.csv").open(
            "w", encoding="utf-8", newline=""
        ) as handle:
            writer = csv.writer(handle)
            writer.writerow(columns)
            for row in rows:
                writer.writerow([row[column] for column in columns])
        counts[table] = len(rows)
    (directory / "register_counts.json").write_text(
        json.dumps(
            {
                "generated_utc": utc_now(),
                "snapshot_label": label,
                "database": "nxivm_intelligence.sqlite3",
                "counts": counts,
                "canonical_register_note": (
                    "Operational project snapshot only. Global archive "
                    "registers remain authoritative."
                ),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    readme = (
        f"# Register snapshot — {label}\n\n"
        f"Generated UTC: `{utc_now()}`\n\n"
        "These CSVs are additive operational exports from the project SQLite "
        "database. They do not replace the archive's canonical global source/"
        "document registers and do not promote unreviewed candidates.\n"
    )
    (directory / "README.md").write_text(readme, encoding="utf-8")
    return directory


def seed_existing_collection(
    connection: sqlite3.Connection, repo_root: Path
) -> dict[str, int]:
    if connection.execute(
        "SELECT value FROM meta WHERE key='existing_collection_seeded'"
    ).fetchone():
        return {"documents": 0, "sources": 0, "pages": 0, "relations": 0}

    collection = repo_root / COLLECTION_RELATIVE
    source_rows = read_csv(collection / "NXIVM_EFTA_SOURCE_REGISTER.csv")
    document_rows = read_csv(collection / "NXIVM_EFTA_DOCUMENT_REGISTER.csv")
    page_rows = read_csv(collection / "NXIVM_EFTA_PAGE_REGISTER.csv")
    relation_rows = read_csv(collection / "NXIVM_EFTA_RELATION_REGISTER.csv")
    source_by_efta = {
        row.get("efta_number", ""): row for row in source_rows
    }
    for row in source_rows:
        source_id = row.get("source_id", "")
        source_key = f"SRC-{source_id}"
        insert_ignore(
            connection,
            "sources",
            {
                "source_key": source_key,
                "canonical_id": source_id,
                "source_url": row.get("pdf_url") or row.get("source_url"),
                "viewer_url": row.get("viewer_url"),
                "source_type": row.get("source_type", "DOJ/EFTA public production PDF"),
                "retrieved_utc": row.get("retrieved_utc"),
                "sha256": row.get("sha256"),
                "local_path": row.get("canonical_original_path"),
                "availability_status": "PRESENT_CANONICAL",
                "authenticity_status": "PUBLIC_PRODUCTION_PROVENANCE_ONLY",
                "provenance_status": row.get("provenance_status", "REVIEWED"),
                "notes": row.get("notes", ""),
            },
        )
    for row in document_rows:
        document_id = row.get("document_id", "")
        document_key = f"DOC-{document_id}"
        source = source_by_efta.get(row.get("efta_number", ""), {})
        insert_ignore(
            connection,
            "documents",
            {
                "document_key": document_key,
                "canonical_id": document_id,
                "source_key": f"SRC-{row.get('source_id', '')}",
                "external_identifier": row.get("efta_number"),
                "original_filename": f"{row.get('efta_number', 'UNKNOWN')}.pdf",
                "source_url": source.get("pdf_url") or row.get("pdf_url"),
                "local_path": row.get("canonical_original_path"),
                "sha256": source.get("sha256"),
                "size_bytes": int(source.get("size_bytes", "0") or 0),
                "mime_type": "application/pdf",
                "retrieved_utc": source.get("retrieved_utc"),
                "availability_status": "PRESENT_CANONICAL",
                "authenticity_status": "PUBLIC_PRODUCTION_PROVENANCE_ONLY",
                "verification_status": row.get(
                    "verification_status", "HASH_VERIFIED_DESTINATION"
                ),
                "duplicate_group": None,
                "text_extraction_status": "COLLECTION_REGISTERED",
                "page_count": row.get("page_count"),
                "classification": row.get("evidence_classification", "UNKNOWN"),
                "notes": row.get("notes", ""),
            },
        )
    for row in page_rows:
        document_key = f"DOC-{row.get('document_id', '')}"
        page_number = int(row.get("pdf_page_1_indexed", "0") or 0)
        insert_ignore(
            connection,
            "page_references",
            {
                "page_reference_key": stable_key("PAGE", document_key, page_number),
                "document_key": document_key,
                "page_number": page_number,
                "document_identifier": row.get("bates_id"),
                "text_sha256": None,
                "text_chars": row.get("text_content_chars"),
                "identifier_tokens_json": json.dumps([row.get("bates_id")]),
                "text_path": None,
                "notes": row.get("notes", "Existing NXIVM/EFTA page register reference."),
            },
        )
    for relation_index, row in enumerate(relation_rows, start=1):
        source_document_key = f"DOC-{row.get('document_id', '')}"
        related_document_key = (
            f"DOC-{row.get('related_document_id', '')}"
            if row.get("related_document_id")
            else None
        )
        insert_ignore(
            connection,
            "document_relations",
            {
                "relation_key": stable_key(
                    "DOCREL",
                    relation_index,
                    source_document_key,
                    related_document_key,
                    row.get("relation_type"),
                ),
                "source_document_key": source_document_key,
                "related_document_key": related_document_key,
                "external_identifier": row.get("related_efta_number"),
                "relation_type": row.get("relation_type", "UNKNOWN"),
                "reference_state": row.get("reference_state", "TRACKED_INTERNAL"),
                "classification": "PROVENANCE SIGNAL ONLY",
                "source_batch_id": "BASELINE-NXIVM-EFTA",
                "notes": row.get("notes", ""),
            },
        )

    baseline_report = repo_root / "11_RESEARCH_ANALYSIS/UNRESOLVED/NXIVM_EFTA_UNRESOLVED_QUESTIONS.md"
    baseline_hash = sha256_file(baseline_report) if baseline_report.is_file() else ""
    insert_ignore(
        connection,
        "research_batches",
        {
            "batch_id": "BASELINE-NXIVM-EFTA",
            "department_code": "ARCHIVE",
            "department_name": "Existing NXIVM/EFTA collection",
            "received_utc": utc_now(),
            "source_filename": baseline_report.name
            if baseline_report.is_file()
            else "existing collection registers",
            "raw_path": repo_relative(repo_root, baseline_report)
            if baseline_report.is_file()
            else normalise_path(COLLECTION_RELATIVE),
            "raw_sha256": baseline_hash,
            "raw_size_bytes": baseline_report.stat().st_size
            if baseline_report.is_file()
            else 0,
            "ingestion_status": "BASELINE_REFERENCE_ONLY",
            "extraction_method": "EXISTING_CANONICAL_COLLECTION_REGISTERS",
            "notes": (
                "Seeded as a read-only operational cross-index. Existing "
                "canonical registers remain authoritative."
            ),
        },
    )
    baseline_leads = [
        (
            "LEAD-NXIVM-EFTA-001",
            "Resolve the identity of the alleged Australian woman without speculative name matching.",
            "HIGH",
            "HIGH",
            "MEDIUM",
            "HIGH",
            "HIGH",
            "INVESTIGATIVE LEAD",
        ),
        (
            "LEAD-NXIVM-EFTA-002",
            "Locate independent attributable corroboration for the reported cross-group connection.",
            "HIGH",
            "MEDIUM",
            "MEDIUM",
            "HIGH",
            "HIGH",
            "NOT ESTABLISHED",
        ),
        (
            "LEAD-NXIVM-EFTA-003",
            "Determine whether the explicitly referenced NXIVM_documents.pdf attachment can be recovered or independently identified.",
            "HIGH",
            "HIGH",
            "LOW",
            "HIGH",
            "HIGH",
            "UNKNOWN",
        ),
        (
            "LEAD-NXIVM-EFTA-004",
            "Maintain separate records for the image-related documents and test any future same-underlying-record proposition without collapsing them.",
            "MEDIUM",
            "MEDIUM",
            "HIGH",
            "HIGH",
            "MEDIUM",
            "UNKNOWN",
        ),
        (
            "LEAD-NXIVM-EFTA-005",
            "Clarify the date and custody distinction between postmarks, email headers, authorship, and creation of the underlying material.",
            "MEDIUM",
            "MEDIUM",
            "MEDIUM",
            "MEDIUM",
            "MEDIUM",
            "UNKNOWN",
        ),
    ]
    for key, question, value, novelty, recoverability, relevance, priority, classification in baseline_leads:
        insert_ignore(
            connection,
            "unresolved_leads",
            {
                "lead_key": key,
                "batch_id": "BASELINE-NXIVM-EFTA",
                "question": question,
                "evidentiary_value": value,
                "novelty": novelty,
                "recoverability": recoverability,
                "relevance": relevance,
                "priority": priority,
                "lead_status": "OPEN",
                "classification": classification,
                "supporting_urls": "[]",
                "notes": "Condensed from the existing unresolved-questions report; not a new finding.",
            },
        )
    insert_ignore(
        connection,
        "missing_documents",
        {
            "missing_key": "MISSING-NXIVM-EFTA-ATTACHMENT",
            "batch_id": "BASELINE-NXIVM-EFTA",
            "referenced_identifier": "NXIVM_documents.pdf",
            "description": "Explicit attachment filename occurrence in four existing EFTA/thread records; no separately verified bytes.",
            "requested_url": None,
            "reason": "Existing attachment metadata is insufficient for a separately verified retrieval.",
            "recovery_status": "OPEN",
            "recovery_path": None,
            "priority": "HIGH",
            "notes": "No attachment document ID was fabricated. See existing attachment register.",
        },
    )
    set_meta(connection, "existing_collection_seeded", utc_now())
    connection.commit()
    return {
        "documents": len(document_rows),
        "sources": len(source_rows),
        "pages": len(page_rows),
        "relations": len(relation_rows),
    }


def ingest_batch(
    connection: sqlite3.Connection,
    project_root: Path,
    repo_root: Path,
    batch_file: Path,
    department: str,
    check_urls: bool,
    download_public: bool,
    max_download_bytes: int,
) -> tuple[str, dict[str, int], list[Path]]:
    if department not in DEPARTMENTS:
        raise ValueError(f"unknown department: {department}")
    raw_bytes = batch_file.read_bytes()
    raw_hash = sha256_bytes(raw_bytes)
    existing_batch = connection.execute(
        "SELECT batch_id,raw_path FROM research_batches WHERE raw_sha256=? "
        "AND department_code=? ORDER BY received_utc LIMIT 1",
        (raw_hash, department),
    ).fetchone()
    if existing_batch:
        return (
            str(existing_batch["batch_id"]),
            {"duplicate_batch": 1},
            generate_prompts(connection, project_root, str(existing_batch["batch_id"])),
        )
    received = utc_now()
    stamp = received.replace("-", "").replace(":", "").replace("Z", "")
    batch_id = f"RB-{stamp}-{department}-{raw_hash[:10]}"
    raw_suffix = batch_file.suffix.lower() if batch_file.suffix else ".md"
    destination = project_root / "01_RAW_RESEARCH_BATCHES" / (
        f"{batch_id}__ORIGINAL{raw_suffix}"
    )
    destination = write_new_bytes(destination, raw_bytes)
    text = raw_bytes.decode("utf-8", errors="replace")
    insert_ignore(
        connection,
        "research_batches",
        {
            "batch_id": batch_id,
            "department_code": department,
            "department_name": DEPARTMENTS[department],
            "received_utc": received,
            "source_filename": batch_file.name,
            "raw_path": repo_relative(repo_root, destination),
            "raw_sha256": raw_hash,
            "raw_size_bytes": len(raw_bytes),
            "ingestion_status": "RAW_PRESERVED",
            "extraction_method": "REGEX_AND_CONSERVATIVE_CANDIDATE_EXTRACTION",
            "notes": (
                "Complete original response preserved. Automated extraction is "
                "triage only and requires independent review."
            ),
        },
    )
    counts = add_extractions(connection, text, batch_id, None)
    counts.update(add_review_candidates(connection, text, batch_id))
    url_rows = extract_urls(text)
    counts["urls"] = len(url_rows)
    counts["downloads"] = 0
    counts["download_failures"] = 0
    counts["already_present"] = 0
    for original_url, line_numbers in url_rows:
        normalized = normalise_url(original_url)
        url_id = stable_key("URL", batch_id, normalized)
        insert_ignore(
            connection,
            "urls",
            {
                "url_id": url_id,
                "batch_id": batch_id,
                "url": original_url,
                "normalized_url": normalized,
                "source_line_numbers": json.dumps(line_numbers),
                "url_kind": classify_url_kind(original_url),
                "availability_status": "NOT_CHECKED",
                "http_status": None,
                "final_url": None,
                "content_type": None,
                "content_length": None,
                "authenticity_status": "NOT_ESTABLISHED",
                "checked_utc": None,
                "error": "",
            },
        )
        existing = existing_source_for_url(connection, original_url)
        if existing:
            connection.execute(
                """
                UPDATE urls SET availability_status='ALREADY_PRESENT_CANONICAL',
                    authenticity_status=?, checked_utc=?, error=? WHERE url_id=?
                """,
                (
                    existing["authenticity_status"] or "NOT_ESTABLISHED",
                    utc_now(),
                    f"Existing source {existing['canonical_id'] or existing['source_key']}; no duplicate retrieval.",
                    url_id,
                ),
            )
            counts["already_present"] += 1
            continue
        probe: dict[str, object] = {
            "availability_status": "NOT_CHECKED",
            "authenticity_status": "NOT_ESTABLISHED",
        }
        if check_urls:
            probe = probe_url(original_url)
            insert_probe(connection, batch_id, url_id, probe)
        if (
            probe.get("availability_status") not in {"REACHABLE_PUBLIC_ENDPOINT"}
            and probe.get("availability_status") != "NOT_CHECKED"
        ):
            insert_ignore(
                connection,
                "missing_documents",
                {
                    "missing_key": stable_key("MISSING-URL", batch_id, normalized),
                    "batch_id": batch_id,
                    "referenced_identifier": None,
                    "description": "URL referenced by supplied research batch was not retrieved.",
                    "requested_url": original_url,
                    "reason": str(
                        probe.get("error")
                        or probe.get("availability_status")
                        or "URL check not successful"
                    ),
                    "recovery_status": "OPEN",
                    "recovery_path": None,
                    "priority": "UNASSESSED",
                    "notes": "Record the failed check; do not represent the source as obtained.",
                },
            )
            counts["download_failures"] += 1
            continue
        if download_public and probe.get("availability_status") == "REACHABLE_PUBLIC_ENDPOINT":
            download, error = download_public_url_with_connection(
                connection,
                project_root,
                repo_root,
                batch_id,
                url_id,
                original_url,
                probe,
                max_download_bytes,
            )
            if download:
                counts["downloads"] += 1
            else:
                counts["download_failures"] += 1
                insert_ignore(
                    connection,
                    "missing_documents",
                    {
                        "missing_key": stable_key(
                            "MISSING-DOWNLOAD", batch_id, normalized
                        ),
                        "batch_id": batch_id,
                        "referenced_identifier": None,
                        "description": "Public URL was reachable but download failed.",
                        "requested_url": original_url,
                        "reason": error or "download failed",
                        "recovery_status": "OPEN",
                        "recovery_path": None,
                        "priority": "UNASSESSED",
                        "notes": "Retry only through lawful public access.",
                    },
                )
    connection.execute(
        "UPDATE research_batches SET ingestion_status='INGESTED' WHERE batch_id=?",
        (batch_id,),
    )
    connection.commit()
    prompt_paths = generate_prompts(connection, project_root, batch_id)
    connection.commit()
    return batch_id, counts, prompt_paths


def write_ingestion_report(
    connection: sqlite3.Connection,
    project_root: Path,
    repo_root: Path,
    batch_id: str,
    counts: dict[str, int],
    prompt_paths: list[Path],
) -> Path:
    batch = connection.execute(
        "SELECT * FROM research_batches WHERE batch_id=?", (batch_id,)
    ).fetchone()
    urls = connection.execute(
        "SELECT availability_status,COUNT(*) AS count FROM urls WHERE batch_id=? "
        "GROUP BY availability_status ORDER BY availability_status",
        (batch_id,),
    ).fetchall()
    downloads = connection.execute(
        "SELECT verification_status,COUNT(*) AS count FROM downloads WHERE batch_id=? "
        "GROUP BY verification_status ORDER BY verification_status",
        (batch_id,),
    ).fetchall()
    stamp = utc_now().replace("-", "").replace(":", "").replace("Z", "")
    path = project_root / "06_INGESTION_REPORTS" / f"{batch_id}_INGESTION_{stamp}.md"
    lines = [
        f"# Ingestion and intelligence report — {batch_id}",
        "",
        f"- Department: `{batch['department_code']}` — {batch['department_name']}",
        f"- Received UTC: `{batch['received_utc']}`",
        f"- Original response: `{batch['raw_path']}`",
        f"- Original SHA-256: `{batch['raw_sha256']}`",
        "- Mechanical status: **preserved and indexed; substantive verification remains open**",
        "",
        "## Intake counts",
        "",
        "| Item | Count |",
        "|---|---:|",
    ]
    for key, value in sorted(counts.items()):
        lines.append(f"| {key} | {value} |")
    lines.extend(["", "## URL checks", "", "| Status | Count |", "|---|---:|"])
    lines.extend(f"| {row['availability_status']} | {row['count']} |" for row in urls)
    if downloads:
        lines.extend(["", "## Downloads", "", "| Status | Count |", "|---|---:|"])
        lines.extend(
            f"| {row['verification_status']} | {row['count']} |" for row in downloads
        )
    lines.extend(
        [
            "",
            "## Verification boundary",
            "",
            "- URL reachability is not source authenticity.",
            "- Extracted names, organisations, dates, identifiers, leads, and contradictions are candidate metadata only.",
            "- No global person, organisation, relationship, event, claim, evidence-item, case, source, or document IDs were allocated by this intake.",
            "- Downloaded files remain in the project verification layer and are not canonical originals.",
            "- Failed or restricted retrievals are recorded in the recovery queue.",
            "",
            "## Department prompts",
            "",
        ]
    )
    lines.extend(
        f"- `{repo_relative(repo_root, prompt)}`" for prompt in prompt_paths
    )
    lines.extend(
        [
            "",
            "## Next controlled action",
            "",
            "Review candidate extraction against the complete original response, "
            "independently verify substantive claims, reconcile exact document "
            "identifiers and hashes, and only then prepare an additive migration "
            "manifest for the canonical archive.",
            "",
        ]
    )
    return write_new_text(path, "\n".join(lines))


def audit_existing_collection(
    repo_root: Path, project_root: Path
) -> tuple[Path, dict[str, object]]:
    collection = repo_root / COLLECTION_RELATIVE
    documents = read_csv(collection / "NXIVM_EFTA_DOCUMENT_REGISTER.csv")
    sources = read_csv(collection / "NXIVM_EFTA_SOURCE_REGISTER.csv")
    pages = read_csv(collection / "NXIVM_EFTA_PAGE_REGISTER.csv")
    relations = read_csv(collection / "NXIVM_EFTA_RELATION_REGISTER.csv")
    attachments = read_csv(collection / "NXIVM_EFTA_ATTACHMENT_REGISTER.csv")
    duplicates = read_csv(
        repo_root / "14_AUDITS_VALIDATION/DUPLICATE_ANALYSIS/NXIVM_EFTA_DUPLICATE_REPORT.csv"
    )
    manifest = read_csv(
        repo_root / "14_AUDITS_VALIDATION/HASH_MANIFESTS/NXIVM_EFTA_SHA256_MANIFEST.csv"
    )
    hash_matches = 0
    hash_failures: list[str] = []
    total_bytes = 0
    for row in documents:
        relative = row.get("canonical_original_path", "")
        path = repo_root / relative
        if path.is_file():
            actual_hash = sha256_file(path)
            total_bytes += path.stat().st_size
            source = next(
                (item for item in sources if item.get("efta_number") == row.get("efta_number")),
                {},
            )
            if actual_hash == source.get("sha256") and path.stat().st_size == int(
                source.get("size_bytes", "0") or 0
            ):
                hash_matches += 1
            else:
                hash_failures.append(relative)
        else:
            hash_failures.append(f"{relative} (missing)")
    restricted_root = repo_root / "99_QUARANTINE/SENSITIVE_LOCAL_ONLY/NXIVM_EFTA"
    restricted_files = (
        list(restricted_root.rglob("*")) if restricted_root.is_dir() else []
    )
    restricted_file_count = sum(1 for path in restricted_files if path.is_file())
    try:
        status = subprocess.run(
            ["git", "status", "--short", "--branch"],
            cwd=repo_root,
            text=True,
            capture_output=True,
            check=True,
        ).stdout.strip()
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_root,
            text=True,
            capture_output=True,
            check=True,
        ).stdout.strip()
        branch = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=repo_root,
            text=True,
            capture_output=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        status, head, branch = "UNAVAILABLE", "UNAVAILABLE", "UNAVAILABLE"
    report = [
        "# NXIVM investigation directory audit",
        "",
        f"- Audit generated UTC: `{utc_now()}`",
        f"- Active archive repository: `{repo_root}`",
        f"- Branch at audit: `{branch}`",
        f"- HEAD at audit: `{head}`",
        "- Scope: read-only audit of the existing bounded NXIVM/EFTA stream plus setup of the additive research-intake layer.",
        "",
        "## Existing canonical NXIVM/EFTA evidence",
        "",
        f"- Canonical document rows: **{len(documents)}**",
        f"- Canonical source rows: **{len(sources)}**",
        f"- Canonical PDF files present and hash/size matching their collection source rows: **{hash_matches}/{len(documents)}**",
        f"- Canonical PDF bytes at audit: **{total_bytes:,}**",
        f"- PDF hash mismatches or missing files: **{len(hash_failures)}**",
        f"- Page/Bates rows: **{len(pages)}**",
        f"- Document-relation rows: **{len(relations)}**",
        f"- Explicit attachment-reference rows: **{len(attachments)}**",
        f"- Duplicate/near-duplicate review rows: **{len(duplicates)}**",
        f"- Hash-manifest rows: **{len(manifest)}**",
        f"- Existing canonical document ID range: `D004105`–`D004119`",
        f"- Existing canonical source ID range: `S004135`–`S004149`",
        "",
        "The existing validation report records a PASS for the reviewed collection "
        "and states that it does not authenticate source-reported allegations or "
        "allocate entity/claim/event/evidence/case IDs. The collection remains "
        "bounded; a keyword or AI report does not automatically enter NXIVM/EFTA.",
        "",
        "## Restricted derivative boundary",
        "",
        f"- Sensitive-local-only NXIVM/EFTA files visible in this checkout: **{restricted_file_count}**",
        "- The collection manifest describes raw API/OCR/transcription derivatives as local-only. Their absence from this checkout is recorded as a checkout limitation, not treated as evidence deletion.",
        "- No restricted derivative was copied, opened, or published by this setup.",
        "",
        "## Repository state observed",
        "",
        "The repository was not clean at inspection. Existing user/audit changes "
        "were preserved; this work does not reset, revert, overwrite, move, or "
        "delete them.",
        "",
        "```text",
        status,
        "```",
        "",
        "## Additive intake layer",
        "",
        f"- Project folder: `{repo_relative(repo_root, project_root)}`",
        "- Raw responses are preserved byte-for-byte in `01_RAW_RESEARCH_BATCHES`.",
        "- Derived extraction and public URL retrieval candidates are separate from raw responses.",
        "- Four department prompts are generated per batch.",
        "- SQLite and timestamped CSV snapshots are operational cross-indexes; global canonical registers remain authoritative.",
        "- No new evidence was acquired and no global canonical register was modified during initialization.",
        "",
        "## Immediate operating instruction",
        "",
        "Save each complete pasted department response as an exact UTF-8 file, "
        "label it NX-01, NX-02, NX-03, or NX-04, and run the intake tool. "
        "Review all candidate extraction before treating any statement as a "
        "verified finding.",
        "",
    ]
    stamp = utc_now().replace("-", "").replace(":", "").replace("Z", "")
    path = project_root / "00_CONTROL" / f"INITIAL_AUDIT_{stamp}.md"
    return write_new_text(path, "\n".join(report)), {
        "documents": len(documents),
        "sources": len(sources),
        "pages": len(pages),
        "relations": len(relations),
        "attachments": len(attachments),
        "hash_matches": hash_matches,
        "hash_failures": len(hash_failures),
        "canonical_bytes": total_bytes,
        "restricted_files_visible": restricted_file_count,
    }


def init_project(
    connection: sqlite3.Connection, project_root: Path, repo_root: Path
) -> Path:
    seeded = seed_existing_collection(connection, repo_root)
    prompt_paths = generate_prompts(connection, project_root, "BASELINE-NXIVM-EFTA")
    connection.commit()
    snapshot = export_snapshot(connection, project_root, "INITIAL")
    initialization = {
        "initialized_utc": utc_now(),
        "project_root": repo_relative(repo_root, project_root),
        "existing_collection_seed": seeded,
        "initial_register_snapshot": repo_relative(repo_root, snapshot),
        "department_prompt_paths": [
            repo_relative(repo_root, path) for path in prompt_paths
        ],
        "canonical_registers_unchanged": True,
        "substantive_ids_allocated": False,
    }
    write_new_text(
        project_root / "00_CONTROL" / "INITIALIZATION.json",
        json.dumps(initialization, indent=2) + "\n",
    )
    return snapshot


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Preservation-first NXIVM research batch intake"
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=REPO_ROOT,
        help="Active archive repository root",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        default=DEFAULT_PROJECT_ROOT,
        help="NXIVM intake workstream directory",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("init", help="Initialize and seed the operational index")
    subparsers.add_parser("audit", help="Audit the existing NXIVM/EFTA collection")
    subparsers.add_parser("export", help="Write an additive register snapshot")
    ingest = subparsers.add_parser("ingest", help="Ingest one complete department report")
    ingest.add_argument("--department", choices=sorted(DEPARTMENTS), required=True)
    ingest.add_argument("--batch-file", type=Path, required=True)
    ingest.add_argument(
        "--skip-url-check",
        action="store_true",
        help="Do not contact public URLs; record them as NOT_CHECKED",
    )
    ingest.add_argument(
        "--download-public",
        action="store_true",
        help="Download reachable public URLs into the verification layer",
    )
    ingest.add_argument(
        "--max-download-bytes",
        type=int,
        default=100 * 1024 * 1024,
        help="Maximum bytes per public URL download",
    )
    return parser


def main() -> int:
    parser = make_parser()
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    project_root = args.project_root.resolve()
    ensure_layout(project_root)
    connection = connect_db(project_root)
    try:
        if args.command == "init":
            snapshot = init_project(connection, project_root, repo_root)
            print(f"Initialized: {repo_relative(repo_root, project_root)}")
            print(f"Snapshot:   {repo_relative(repo_root, snapshot)}")
            return 0
        if args.command == "audit":
            report, counts = audit_existing_collection(repo_root, project_root)
            print(f"Audit: {repo_relative(repo_root, report)}")
            print(json.dumps(counts, indent=2))
            return 0
        if args.command == "export":
            snapshot = export_snapshot(connection, project_root, "MANUAL")
            print(f"Snapshot: {repo_relative(repo_root, snapshot)}")
            return 0
        if args.command == "ingest":
            batch_file = args.batch_file.resolve()
            if not batch_file.is_file():
                raise FileNotFoundError(batch_file)
            seed_existing_collection(connection, repo_root)
            batch_id, counts, prompt_paths = ingest_batch(
                connection,
                project_root,
                repo_root,
                batch_file,
                args.department,
                not args.skip_url_check,
                args.download_public,
                args.max_download_bytes,
            )
            connection.commit()
            report = write_ingestion_report(
                connection, project_root, repo_root, batch_id, counts, prompt_paths
            )
            snapshot = export_snapshot(connection, project_root, batch_id)
            print(f"Batch:    {batch_id}")
            print(f"Report:   {repo_relative(repo_root, report)}")
            print(f"Snapshot: {repo_relative(repo_root, snapshot)}")
            print(json.dumps(counts, indent=2))
            return 0
        parser.error("unknown command")
    finally:
        connection.close()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(2)
