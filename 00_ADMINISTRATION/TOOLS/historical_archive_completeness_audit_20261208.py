#!/usr/bin/env python3
"""Checkpointed historical-archive completeness audit.

The scanner is additive and read-only.  It inventories eligible historical
files under explicitly supplied investigation roots, hashes every discovered
candidate, compares source SHA-256 values with raw current-HEAD Git blobs and
Git LFS OIDs, and writes a privacy-reviewed collection index.
It does not execute, extract, delete, overwrite, or relocate source material.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import threading
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Iterable


SCRIPT_VERSION = "historical-completeness-20261208-v2"
HISTORICAL_EXTENSIONS = {
    ".7z", ".avi", ".bmp", ".csv", ".db", ".db3", ".dxf", ".dwg", ".doc",
    ".docx", ".eml", ".eps", ".geojson", ".gif", ".gz", ".heic", ".html", ".jpeg",
    ".jpg", ".json", ".jsonl", ".kml", ".kmz", ".md", ".mht", ".mhtml",
    ".mkv", ".mov", ".mp3", ".mp4", ".msg", ".odt", ".ods", ".odp", ".pdf",
    ".png", ".ppt", ".pptx", ".psd", ".qpj", ".rar", ".raw", ".raf", ".rtf",
    ".shp", ".shx", ".sqlite", ".sqlite3", ".svg", ".tar", ".tif", ".tiff",
    ".tsv", ".txt", ".wav", ".webarchive", ".webm", ".webp", ".xls", ".xlsx",
    ".xml", ".xz", ".zip", ".ai", ".arw", ".cr2", ".dng", ".dbf", ".gpkg",
    ".jp2", ".j2k", ".nef", ".orf", ".pst",
}
HISTORICAL_TERMS = (
    "histor", "archiv", "photograph", "photo", "picture", "scan", "hospital",
    "asylum", "architect", "plan", "map", "newspaper", "press", "prov",
    "public record", "royal commission", "government", "parliament", "police",
    "court", "inquest", "institution", "eildon", "hamilton", "byrne", "family",
    "newhaven", "whitaker", "victoria", "melbourne", "australia", "efta",
    "nara", "archives", "foia", "state department", "doj", "case35",
)
EXCLUDED_RELATIVE_PARTS = {
    ".git", ".hg", ".svn", "node_modules", ".next", "__pycache__", "target",
    "bin", "obj", "dist", "build", "coverage", ".pytest_cache", ".venv", "venv",
    ".tox", ".mypy_cache", ".ruff_cache", ".cache", ".cargo", ".nuget",
    ".ollama", ".rustup", ".docker", ".gradle", ".npm", ".yarn",
    "appdata",
}
SENSITIVE_TERMS = (
    "private", "confidential", "restricted", "sensitive", "survivor", "medical",
    "hospital", "patient", "asylum", "address", "dob", "birth", "credential",
    "password", "private key", "token", "personal archive", "correspondence",
)
ARCHIVE_EXTENSIONS = {".7z", ".gz", ".rar", ".tar", ".xz", ".zip"}
IMAGE_EXTENSIONS = {
    ".bmp", ".gif", ".heic", ".jpeg", ".jpg", ".png", ".tif", ".tiff", ".webp",
}
MEDIA_EXTENSIONS = {".avi", ".mkv", ".mov", ".mp3", ".mp4", ".wav", ".webm"}
ARCHIVAL_IDENTIFIER_PATTERNS = (
    re.compile(r"\bEFTA[_-]?\d{8}\b", re.I),
    re.compile(r"\bC\d{8,}\b", re.I),
    re.compile(r"\b(?:CTJH|EXH|IND)[._/-][A-Z0-9._/-]{2,}\b", re.I),
    re.compile(r"\b(?:VPRS|VIC|VPOL|CCI|PROV|VSC)[._:/-]?\d[A-Z0-9._:/-]{2,}\b", re.I),
    re.compile(r"\bCOM[._/-]\d{2,}(?:[._/-]\d{2,})+\b", re.I),
    re.compile(r"\b(?:FOIA?|CIA|FBI|NSA|JFK|AARO)[._:/-]+[A-Z0-9]*\d[A-Z0-9._:/-]*\b", re.I),
)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def compact(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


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
        CREATE TABLE IF NOT EXISTS files (
            path TEXT PRIMARY KEY,
            scan_root TEXT NOT NULL,
            source_family TEXT NOT NULL,
            relative_path TEXT NOT NULL,
            filename TEXT NOT NULL,
            extension TEXT NOT NULL,
            size_bytes INTEGER NOT NULL,
            mtime_ns INTEGER NOT NULL,
            candidate_reasons TEXT NOT NULL,
            sha256 TEXT,
            hash_status TEXT NOT NULL DEFAULT 'PENDING',
            institution TEXT NOT NULL DEFAULT 'UNKNOWN',
            location TEXT NOT NULL DEFAULT 'UNKNOWN',
            date_or_period TEXT NOT NULL DEFAULT 'UNKNOWN',
            document_type TEXT NOT NULL DEFAULT 'UNKNOWN',
            archival_provenance TEXT NOT NULL DEFAULT 'UNKNOWN',
            sensitivity_flag TEXT NOT NULL DEFAULT 'UNKNOWN',
            repository_match_count INTEGER NOT NULL DEFAULT 0,
            repository_matches TEXT NOT NULL DEFAULT '[]',
            classification_status TEXT NOT NULL DEFAULT 'UNCLASSIFIED',
            updated_utc TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_files_hash ON files(sha256);
        CREATE INDEX IF NOT EXISTS idx_files_status ON files(hash_status, classification_status);
        CREATE TABLE IF NOT EXISTS repo_files (
            repo_path TEXT PRIMARY KEY,
            sha256 TEXT NOT NULL,
            size_bytes INTEGER,
            source_kind TEXT NOT NULL,
            lfs_oid TEXT NOT NULL DEFAULT 'UNKNOWN',
            lfs_local_object INTEGER NOT NULL DEFAULT 0,
            lfs_declared_size TEXT NOT NULL DEFAULT 'UNKNOWN',
            updated_utc TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_repo_hash ON repo_files(sha256);
        CREATE TABLE IF NOT EXISTS lfs_remote_checks (
            check_name TEXT PRIMARY KEY,
            command TEXT NOT NULL,
            exit_code INTEGER NOT NULL,
            result TEXT NOT NULL,
            output_redacted TEXT NOT NULL,
            checked_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS lfs_pointer_checks (
            repo_path TEXT PRIMARY KEY,
            lfs_oid TEXT NOT NULL,
            local_object INTEGER NOT NULL,
            remote_status TEXT NOT NULL,
            evidence TEXT NOT NULL,
            checked_utc TEXT NOT NULL
        );
        """
    )
    columns = {
        row["name"]
        for row in connection.execute("PRAGMA table_info(files)")
    }
    if "archival_identifiers" not in columns:
        connection.execute(
            "ALTER TABLE files ADD COLUMN archival_identifiers TEXT NOT NULL DEFAULT '[]'"
        )
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('script_version',?)",
        (SCRIPT_VERSION,),
    )
    connection.commit()


def is_excluded_relative(relative: Path) -> bool:
    parts = {part.casefold() for part in relative.parts}
    if parts & EXCLUDED_RELATIVE_PARTS:
        return True
    return any(
        part.startswith(("lfs-remote-fetch-", "historical-lfs-empty-"))
        for part in parts
    )


def source_family(root: Path, path: Path) -> str:
    lower = str(path).casefold()
    if "completion_review_intake" in lower:
        return "COMPLETION_REVIEW_INTAKE"
    if "investigation-master-archive-v2" in lower:
        return "REPOSITORY_OR_REPOSITORY_SNAPSHOT"
    if "legacy_source_archive" in lower or "master_archive" in lower:
        return "LEGACY_MASTER_ARCHIVE"
    if "newhaven" in lower:
        return "NEWHAVEN_RESEARCH"
    if "hamilton" in lower or "eildon" in lower or "the_family" in lower:
        return "HAMILTON_BYRNE_LAKE_EILDON"
    if "epstein" in lower or "efta" in lower:
        if any(
            term in lower
            for term in ("justice.gov", "department of justice", "official efta")
        ):
            return "DOJ_EFTA_RESEARCH"
        return "SUPPLEMENTAL_EFTA_REVIEW_REQUIRED"
    if "royal" in lower or "prov" in lower:
        return "AUSTRALIAN_OFFICIAL_ARCHIVES"
    return root.name or "LOCAL_INVESTIGATION_ROOT"


def candidate_reason(root: Path, path: Path) -> list[str]:
    reasons: list[str] = []
    extension = path.suffix.casefold()
    lowered = str(path).casefold().replace("\\", "/")
    if extension in HISTORICAL_EXTENSIONS:
        reasons.append(f"extension:{extension}")
    matched = [term for term in HISTORICAL_TERMS if term in lowered]
    if matched:
        reasons.append("path_terms:" + ",".join(matched[:12]))
    relative = path.relative_to(root)
    if any(part.casefold() in {
        "01_originals", "02_raw_evidence", "historical_archives",
        "original_evidence", "evidence", "archive", "archives",
    } for part in relative.parts):
        reasons.append("archival_layer")
    return sorted(set(reasons))


def discover(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    requested_roots = [root.resolve() for root in args.scan_root]
    roots = [root for root in requested_roots if root.exists()]
    missing_roots = [str(root) for root in requested_roots if not root.exists()]
    known = {row["path"] for row in state.execute("SELECT path FROM files")}
    discovered = 0
    skipped = 0
    for root in roots:
        stack = [root]
        while stack:
            current = stack.pop()
            try:
                entries = list(os.scandir(current))
            except OSError:
                skipped += 1
                continue
            for entry in entries:
                try:
                    entry_path = Path(entry.path)
                    relative = entry_path.relative_to(root)
                    if entry.is_dir(follow_symlinks=False):
                        if not is_excluded_relative(relative):
                            stack.append(entry_path)
                        continue
                    if not entry.is_file(follow_symlinks=False):
                        continue
                    reasons = candidate_reason(root, entry_path)
                    if not reasons:
                        continue
                    path_text = str(entry_path)
                    if path_text in known:
                        # A resumable inventory must not silently retain stale
                        # metadata when a source changes between phases.
                        stat = entry.stat(follow_symlinks=False)
                        state.execute(
                            """
                            UPDATE files SET scan_root=?,source_family=?,
                                relative_path=?,filename=?,extension=?,
                                size_bytes=?,mtime_ns=?,candidate_reasons=?,
                                hash_status=CASE
                                    WHEN size_bytes <> ? OR mtime_ns <> ?
                                    THEN 'PENDING' ELSE hash_status END,
                                sha256=CASE
                                    WHEN size_bytes <> ? OR mtime_ns <> ?
                                    THEN NULL ELSE sha256 END,
                                updated_utc=?
                            WHERE path=?
                            """,
                            (
                                str(root), source_family(root, entry_path),
                                relative.as_posix(), entry_path.name,
                                entry_path.suffix.casefold(), int(stat.st_size),
                                int(stat.st_mtime_ns), compact(reasons),
                                int(stat.st_size), int(stat.st_mtime_ns),
                                int(stat.st_size), int(stat.st_mtime_ns),
                                utc_now(), path_text,
                            ),
                        )
                        continue
                    stat = entry.stat(follow_symlinks=False)
                    result = {
                        "path": path_text,
                        "scan_root": str(root),
                        "source_family": source_family(root, entry_path),
                        "relative_path": relative.as_posix(),
                        "filename": entry_path.name,
                        "extension": entry_path.suffix.casefold(),
                        "size_bytes": int(stat.st_size),
                        "mtime_ns": int(stat.st_mtime_ns),
                        "candidate_reasons": compact(reasons),
                        "updated_utc": utc_now(),
                    }
                    fields = list(result)
                    state.execute(
                        f"INSERT OR REPLACE INTO files({','.join(fields)}) "
                        f"VALUES({','.join('?' for _ in fields)})",
                        tuple(result[field] for field in fields),
                    )
                    known.add(path_text)
                    discovered += 1
                    if discovered % 1000 == 0:
                        state.commit()
                        print(f"[historical-discover] {discovered}")
                except OSError:
                    skipped += 1
        state.commit()
        print(f"[historical-discover] root={root} discovered={discovered}")
    previous_roots: list[str] = []
    previous = state.execute(
        "SELECT value FROM meta WHERE key='scan_roots'"
    ).fetchone()
    if previous:
        try:
            previous_roots = list(json.loads(previous[0]))
        except (TypeError, ValueError):
            previous_roots = []
    merged_roots = sorted(set(previous_roots) | {str(root) for root in roots})
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('scan_roots',?)",
        (compact(merged_roots),),
    )
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('requested_scan_roots',?)",
        (compact([str(root) for root in requested_roots]),),
    )
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('missing_scan_roots',?)",
        (compact(missing_roots),),
    )
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('discovery_skipped_directories',?)",
        (str(skipped),),
    )
    state.commit()
    print(f"[historical-discover] complete files={discovered} skipped_dirs={skipped}")


def hash_one(path_text: str, expected_size: int) -> tuple[str, int, str]:
    digest = hashlib.sha256()
    size = 0
    try:
        with Path(path_text).open("rb") as handle:
            while True:
                block = handle.read(8 * 1024 * 1024)
                if not block:
                    break
                digest.update(block)
                size += len(block)
        if size != expected_size:
            return digest.hexdigest(), size, "SIZE_CHANGED_DURING_HASH"
        return digest.hexdigest(), size, "HASHED"
    except OSError as exc:
        return "ERROR", size, f"ERROR:{type(exc).__name__}"


def hash_sources(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    # Recheck the cheap filesystem identity fields before resuming.  This
    # converts a changed source back to a pending hash instead of treating a
    # previous digest as current evidence.
    for row in state.execute(
        "SELECT path,size_bytes,mtime_ns,hash_status FROM files"
    ).fetchall():
        try:
            stat = Path(row["path"]).stat()
            changed = (
                int(stat.st_size) != int(row["size_bytes"])
                or int(stat.st_mtime_ns) != int(row["mtime_ns"])
            )
        except OSError:
            changed = True
        if changed and row["hash_status"] != "PENDING":
            state.execute(
                "UPDATE files SET hash_status='PENDING',sha256=NULL,updated_utc=? WHERE path=?",
                (utc_now(), row["path"]),
            )
    state.commit()
    rows = state.execute(
        "SELECT path,size_bytes FROM files WHERE hash_status <> 'HASHED' ORDER BY path"
    ).fetchall()
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        futures = {
            executor.submit(hash_one, str(row["path"]), int(row["size_bytes"])): row
            for row in rows
        }
        for index, future in enumerate(as_completed(futures), 1):
            row = futures[future]
            digest, size, status = future.result()
            state.execute(
                "UPDATE files SET sha256=?,size_bytes=?,mtime_ns=?,hash_status=?,updated_utc=? WHERE path=?",
                (
                    digest,
                    size,
                    Path(row["path"]).stat().st_mtime_ns
                    if Path(row["path"]).exists() else 0,
                    status,
                    utc_now(),
                    row["path"],
                ),
            )
            if index % 250 == 0:
                state.commit()
                print(f"[historical-hash] {index}/{len(rows)}")
    state.commit()
    print(f"[historical-hash] complete rows={len(rows)}")


def parse_lfs_line(line: str) -> tuple[str, str, str]:
    match = re.match(r"^([0-9a-f]{64})\s+(\S)\s+(.+)$", line.rstrip("\r\n"))
    if not match:
        return "UNKNOWN", "?", ""
    return match.group(1), match.group(2), match.group(3)


def repo_lfs_index(repo_root: Path) -> dict[str, tuple[str, str]]:
    output = subprocess.check_output(
        ["git", "-C", str(repo_root), "lfs", "ls-files", "-l"],
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    result: dict[str, tuple[str, str]] = {}
    for line in output.splitlines():
        oid, marker, path = parse_lfs_line(line)
        if path:
            result[path.replace("\\", "/")] = (oid, marker)
    return result


def sha256_path(path: Path) -> tuple[str, int, str]:
    return hash_one(str(path), path.stat().st_size)


def lfs_object_path(storage: Path, oid: str) -> Path:
    return storage / "objects" / oid[:2] / oid[2:4] / oid


def git_head_blob_hashes(repo_root: Path, paths: list[str]) -> dict[str, tuple[str, int]]:
    """Return SHA-256/size for raw HEAD blobs, not checkout-filtered files."""
    if not paths:
        return {}
    process = subprocess.Popen(
        ["git", "-C", str(repo_root), "cat-file", "--batch"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    assert process.stdin is not None and process.stdout is not None
    def feed_requests() -> None:
        assert process.stdin is not None
        try:
            for path in paths:
                process.stdin.write(
                    f"HEAD:{path}\n".encode("utf-8", "surrogateescape")
                )
        finally:
            process.stdin.close()

    feeder = threading.Thread(target=feed_requests, daemon=True)
    feeder.start()
    result: dict[str, tuple[str, int]] = {}
    for path in paths:
        header = process.stdout.readline().decode("ascii", "replace").strip()
        parts = header.split()
        if len(parts) < 3 or parts[1] != "blob":
            continue
        try:
            size = int(parts[2])
        except ValueError:
            continue
        data = process.stdout.read(size)
        process.stdout.read(1)  # batch response delimiter
        if len(data) == size:
            result[path] = (hashlib.sha256(data).hexdigest(), size)
    process.stdout.close()
    feeder.join(timeout=30)
    process.wait()
    return result


def build_repo_index(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    repo_commit = subprocess.check_output(
        ["git", "-C", str(args.repo_root), "rev-parse", "HEAD"],
        text=True,
        encoding="ascii",
    ).strip()
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('repo_head_commit',?)",
        (repo_commit,),
    )
    try:
        repo_remote = subprocess.check_output(
            ["git", "-C", str(args.repo_root), "remote", "get-url", "origin"],
            text=True,
            encoding="utf-8",
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        repo_remote = "UNKNOWN"
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('repo_origin',?)",
        (repo_remote,),
    )
    try:
        remote_line = subprocess.check_output(
            [
                "git", "-C", str(args.repo_root), "ls-remote", "origin",
                f"refs/heads/{args.branch}",
            ],
            text=True,
            encoding="ascii",
        ).strip()
        remote_commit = remote_line.split()[0] if remote_line else "UNKNOWN"
    except (OSError, subprocess.CalledProcessError, IndexError):
        remote_commit = "UNKNOWN"
    state.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('repo_remote_branch_head',?)",
        (remote_commit,),
    )
    lfs = repo_lfs_index(args.repo_root)
    tracked = subprocess.check_output(
        ["git", "-C", str(args.repo_root), "ls-files", "-z"],
        text=False,
    ).decode("utf-8", "surrogateescape").split("\x00")
    tracked = [path for path in tracked if path]
    # Rebuild the small repository manifest on each explicit repo phase.  This
    # is intentional: it corrects stale local-cache observations and catches
    # branch/worktree changes without trusting an earlier pointer record.
    state.execute("DELETE FROM repo_files")
    state.execute("DELETE FROM lfs_pointer_checks")
    pending = tracked
    raw_blob_paths = [
        path for path in tracked if path.replace("\\", "/") not in lfs
    ]
    raw_blobs = git_head_blob_hashes(args.repo_root, raw_blob_paths)
    for index, relative in enumerate(pending, 1):
        normalized = relative.replace("\\", "/")
        absolute = args.repo_root / normalized
        if normalized in lfs:
            oid = lfs[normalized][0]
            pointer = subprocess.check_output(
                ["git", "-C", str(args.repo_root), "show", f"HEAD:{normalized}"],
                stderr=subprocess.DEVNULL,
            )[:512].decode("utf-8", "replace")
            size_match = re.search(r"^size (\d+)$", pointer, re.M)
            declared = size_match.group(1) if size_match else "UNKNOWN"
            object_path = (
                args.repo_root / ".git" / "lfs" / "objects" /
                oid[:2] / oid[2:4] / oid
            )
            result = {
                "repo_path": normalized,
                "sha256": oid,
                "size_bytes": int(declared) if declared.isdigit() else None,
                "source_kind": "GIT_LFS_POINTER",
                "lfs_oid": oid,
                "lfs_local_object": int(
                    object_path.is_file() and lfs[normalized][1] == "*"
                ),
                "lfs_declared_size": declared,
                "updated_utc": utc_now(),
            }
        elif normalized in raw_blobs:
            digest, size = raw_blobs[normalized]
            result = {
                "repo_path": normalized,
                "sha256": digest,
                "size_bytes": size,
                "source_kind": "REGULAR_HEAD_GIT_BLOB",
                "lfs_oid": "UNKNOWN",
                "lfs_local_object": 0,
                "lfs_declared_size": "UNKNOWN",
                "updated_utc": utc_now(),
            }
        else:
            result = {
                "repo_path": normalized,
                "sha256": "MISSING",
                "size_bytes": None,
                "source_kind": "MISSING_WORKTREE_FILE",
                "lfs_oid": "UNKNOWN",
                "lfs_local_object": 0,
                "lfs_declared_size": "UNKNOWN",
                "updated_utc": utc_now(),
            }
        fields = list(result)
        state.execute(
            f"INSERT OR REPLACE INTO repo_files({','.join(fields)}) "
            f"VALUES({','.join('?' for _ in fields)})",
            tuple(result[field] for field in fields),
        )
        if index % 250 == 0:
            state.commit()
            print(f"[repo-index] {index}/{len(pending)}")
    state.commit()
    print(f"[repo-index] complete tracked={len(tracked)} lfs={len(lfs)} new={len(pending)}")


def date_or_period(text: str) -> str:
    matches = re.findall(r"\b(?:17|18|19|20)\d{2}(?:[-_]\d{1,2}(?:[-_]\d{1,2})?)?\b", text)
    return sorted(set(matches))[:8][0] if matches else "UNKNOWN"


def archival_identifiers(text: str) -> list[str]:
    values: set[str] = set()
    for pattern in ARCHIVAL_IDENTIFIER_PATTERNS:
        values.update(match.upper().replace("_", "") for match in pattern.findall(text))
    return sorted(values)[:32]


def classify_institution(text: str) -> str:
    checks = [
        ("Public Record Office Victoria / PROV", ("prov", "public record office", "vprs")),
        ("Royal Commission / Victorian official records", ("royal commission", "ctjh", "com.")),
        ("Australian National Archives / NAA", ("naa", "national archives", "australian archives")),
        ("U.S. State Department / FOIA", ("state department", "foia", "c061")),
        ("Hospital or medical institution", ("hospital", "medical", "inquest", "patient")),
        ("Asylum or institutional record", ("asylum", "institution", "orphanage")),
        ("Police or court", ("police", "court", "supreme court", "vpol", "prosecution")),
        ("Parliament or government", ("parliament", "government", "department")),
        ("Hamilton-Byrne / The Family", ("hamilton", "byrne", "the family", "lake eildon")),
        ("Newhaven", ("newhaven",)),
        ("Whitaker", ("whitaker",)),
        ("Newspaper or press archive", ("newspaper", "press clipping", "gazette")),
    ]
    lowered = text.casefold()
    if (
        any(term in lowered for term in ("efta", "epstein"))
        and any(
            term in lowered
            for term in ("justice.gov", "department of justice", "official efta")
        )
    ):
        return "DOJ / EFTA"
    for label, terms in checks:
        if any(term in lowered for term in terms):
            return label
    return "UNKNOWN"


def classify_location(text: str) -> str:
    checks = [
        ("Lake Eildon / Kai Lama", ("lake eildon", "kai lama")),
        ("Newhaven / Melbourne", ("newhaven", "melbourne")),
        ("Victoria / Australia", ("victoria", "victorian", "australia", "prov.vic")),
        (
            "United States",
            ("united states", "u.s.", "usa", "state department", "justice.gov"),
        ),
        ("United Kingdom", ("united kingdom", "england", "uk")),
        ("Unknown location", ()),
    ]
    lowered = text.casefold()
    for label, terms in checks:
        if terms and any(term in lowered for term in terms):
            return label
    return "UNKNOWN"


def classify_type(extension: str, text: str) -> str:
    lowered = text.casefold()
    if extension in IMAGE_EXTENSIONS or any(term in lowered for term in ("photograph", "photo", "portrait", "scan image")):
        return "photograph_or_image"
    if any(term in lowered for term in ("architectural plan", "floor plan", "site plan", "elevation", "blueprint")):
        return "architectural_plan"
    if any(term in lowered for term in ("map", "mapping", "survey", "parcel", "geospatial")):
        return "map_or_survey"
    if any(term in lowered for term in ("newspaper", "press clipping", "gazette", "news scan")):
        return "newspaper_scan_or_press"
    if any(term in lowered for term in ("hospital", "patient", "medical", "inquest", "asylum")):
        return "hospital_asylum_or_medical_record"
    if any(term in lowered for term in ("royal commission", "government", "foia", "parliament", "police", "court", "prov")):
        return "official_or_institutional_record"
    if extension in ARCHIVE_EXTENSIONS:
        return "archive_container"
    if extension in MEDIA_EXTENSIONS:
        return "audio_or_video"
    if any(term in lowered for term in ("transcript", "ocr", "crossref", "catalog", "manifest", "index", "report", "analysis")):
        return "research_derivative_or_index"
    if extension in {".pdf", ".doc", ".docx", ".txt", ".rtf", ".csv", ".json", ".xml", ".html"}:
        return "document_unknown_subject"
    return "UNKNOWN"


def sensitivity(text: str) -> str:
    lowered = text.casefold()
    strong_credential = bool(re.search(
        r"(?:api[_ -]?key|secret[_ -]?key|password|passwd|authorization|bearer)"
        r"\s*[:=]\s*\S+",
        lowered,
    )) or "private key" in lowered
    strong_personal = any(
        term in lowered
        for term in (
            "patient", "medical record", "date of birth", "dob", "survivor",
            "hospital", "asylum",
        )
    )
    path_marker = any(
        term in lowered
        for term in ("private", "confidential", "restricted", "sensitive", "personal")
    )
    if not (strong_credential or strong_personal or path_marker):
        return "NO_DIRECT_SENSITIVITY_SIGNAL"
    if strong_credential:
        return "CREDENTIAL_OR_AUTHENTICATION_REVIEW"
    if strong_personal:
        return "PERSONAL_OR_MEDICAL_REVIEW"
    return "CONFIDENTIAL_OR_RESTRICTED_REVIEW"


def redact_local_paths(
    value: str, args: argparse.Namespace, additional_paths: Iterable[Path] = ()
) -> str:
    replacements = [
        (str(args.repo_root), "<REPO_ROOT>"),
        (str(args.state_db.parent), "<AUDIT_WORK>"),
        (str(args.state_db), "<AUDIT_STATE_DB>"),
    ]
    replacements.extend((str(path), "<AUDIT_TEMP>") for path in additional_paths)
    redacted = value
    for source, target in replacements:
        redacted = redacted.replace(source, target)
        redacted = redacted.replace(source.replace("\\", "/"), target)
    return redacted


def bounded_text(path: Path) -> str:
    try:
        with path.open("rb") as handle:
            raw = handle.read(96 * 1024)
        if b"\x00" in raw[:4096]:
            return ""
        return raw.decode("utf-8", "replace")[:96_000]
    except OSError:
        return ""


def classify_sources(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    rows = state.execute(
        "SELECT * FROM files WHERE hash_status='HASHED' ORDER BY path"
    ).fetchall()
    for index, row in enumerate(rows, 1):
        path = Path(row["path"])
        text = " ".join(
            (
                row["filename"],
                row["relative_path"],
                row["source_family"],
                bounded_text(path),
            )
        )
        institution = classify_institution(text)
        location = classify_location(text)
        period = date_or_period(text)
        doc_type = classify_type(row["extension"], text)
        identifiers = archival_identifiers(text)
        provenance = row["source_family"] + ":" + row["scan_root"]
        sensitive = sensitivity(text)
        if doc_type == "UNKNOWN" or institution == "UNKNOWN" or location == "UNKNOWN":
            status = "UNCLASSIFIED_REVIEW_REQUIRED"
        else:
            status = "CLASSIFIED_PROVISIONALLY"
        state.execute(
            """
            UPDATE files SET institution=?,location=?,date_or_period=?,
                document_type=?,archival_identifiers=?,archival_provenance=?,sensitivity_flag=?,
                classification_status=?,updated_utc=? WHERE path=?
            """,
            (
                institution, location, period, doc_type, compact(identifiers),
                provenance, sensitive,
                status, utc_now(), row["path"],
            ),
        )
        if index % 500 == 0:
            state.commit()
            print(f"[historical-classify] {index}/{len(rows)}")
    state.commit()
    print(f"[historical-classify] complete rows={len(rows)}")


def reconcile_hashes(state: sqlite3.Connection) -> None:
    repo = defaultdict(list)
    for row in state.execute("SELECT * FROM repo_files WHERE sha256 <> 'MISSING'"):
        repo[str(row["sha256"]).casefold()].append(row)
    for row in state.execute("SELECT path,sha256 FROM files WHERE hash_status='HASHED'"):
        matches = repo.get(str(row["sha256"]).casefold(), [])
        paths = [match["repo_path"] for match in matches]
        state.execute(
            "UPDATE files SET repository_match_count=?,repository_matches=?,updated_utc=? WHERE path=?",
            (len(paths), compact(paths[:100]), utc_now(), row["path"]),
        )
    state.commit()


def record_lfs_remote_checks(args: argparse.Namespace, state: sqlite3.Connection) -> None:
    commands: dict[str, list[str]] = {
        "local_pointer_fsck": [
            "git", "-C", str(args.repo_root), "lfs", "fsck", "--pointers",
        ],
    }
    # A dry-run against the normal cache can omit already hydrated objects.
    # Use a fresh, throw-away LFS storage directory so the remote batch request
    # covers every object rather than merely the locally missing subset.
    temp_parent = Path(os.environ.get(
        "OPENCODE_TEMP",
        r"C:\Users\PlayNexus\AppData\Local\Temp\opencode",
    ))
    temp_parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix="historical-lfs-empty-",
        dir=str(temp_parent),
    ) as empty_storage:
        commands["current_branch_fetch_dry_run"] = [
            "git", "-c", f"lfs.storage={empty_storage}", "-C",
            str(args.repo_root), "lfs", "fetch", "--dry-run",
            "origin", args.branch,
        ]
        commands["all_refs_fetch_dry_run"] = [
            "git", "-c", f"lfs.storage={empty_storage}", "-C",
            str(args.repo_root), "lfs", "fetch", "--dry-run",
            "--all", "origin",
        ]
        checks: dict[str, str] = {}
        for name, command in commands.items():
            try:
                completed = subprocess.run(
                    command, capture_output=True, text=True, encoding="utf-8",
                    errors="replace", timeout=1800,
                )
                output = (completed.stdout + "\n" + completed.stderr).strip()
                # Paths are repository paths, not source secrets; cap output to
                # keep the committed report bounded.
                redacted = redact_local_paths(
                    output[-20_000:], args, [Path(empty_storage)]
                )
                result = "PASS" if completed.returncode == 0 else "FAIL"
                code = completed.returncode
            except Exception as exc:
                redacted = type(exc).__name__
                result = "ERROR"
                code = 1
            checks[name] = result
            state.execute(
                """
                INSERT OR REPLACE INTO lfs_remote_checks
                (check_name,command,exit_code,result,output_redacted,checked_utc)
                VALUES(?,?,?,?,?,?)
                """,
                (
                    name,
                    redact_local_paths(
                        " ".join(command), args, [Path(empty_storage)]
                    ),
                    code,
                    result,
                    redacted,
                    utc_now(),
                ),
            )
    # Perform an actual fetch into an audit-only LFS storage directory.  This
    # is deliberately separate from the checkout's .git/lfs cache: a pointer
    # and a dry-run are useful evidence, but only an object fetched from the
    # remote and rehashed against its OID establishes byte availability.
    remote_cache = Path(tempfile.mkdtemp(
        prefix="lfs-remote-fetch-",
        dir=str(args.state_db.parent),
    ))
    actual_command = [
        "git", "-c", f"lfs.storage={remote_cache}", "-C",
        str(args.repo_root), "lfs", "fetch", "origin", args.branch,
    ]
    try:
        actual = subprocess.run(
            actual_command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=3600,
        )
        actual_output = redact_local_paths(
            (actual.stdout + "\n" + actual.stderr).strip(),
            args,
            [remote_cache],
        )
        actual_result = "PASS" if actual.returncode == 0 else "FAIL"
        actual_code = actual.returncode
    except Exception as exc:
        actual_output = type(exc).__name__
        actual_result = "ERROR"
        actual_code = 1
    state.execute(
        """
        INSERT OR REPLACE INTO lfs_remote_checks
        (check_name,command,exit_code,result,output_redacted,checked_utc)
        VALUES(?,?,?,?,?,?)
        """,
        (
            "current_branch_fetch_actual",
            redact_local_paths(
                " ".join(actual_command), args, [remote_cache]
            ),
            actual_code,
            actual_result,
            actual_output[-20_000:],
            utc_now(),
        ),
    )
    remote_ok = (
        checks.get("current_branch_fetch_dry_run") == "PASS"
        and checks.get("all_refs_fetch_dry_run") == "PASS"
    )
    actual_ok = actual_result == "PASS"
    for row in state.execute(
        "SELECT repo_path,lfs_oid,lfs_local_object FROM repo_files "
        "WHERE source_kind='GIT_LFS_POINTER'"
    ).fetchall():
        object_path = lfs_object_path(remote_cache, row["lfs_oid"])
        verified = False
        if actual_ok and object_path.is_file():
            digest, size, hash_status = sha256_path(object_path)
            declared = state.execute(
                "SELECT size_bytes FROM repo_files WHERE repo_path=?",
                (row["repo_path"],),
            ).fetchone()
            verified = (
                hash_status == "HASHED"
                and digest.casefold() == row["lfs_oid"].casefold()
                and (
                    declared is None
                    or declared["size_bytes"] is None
                    or int(size) == int(declared["size_bytes"])
                )
            )
        if verified:
            remote_status = "REMOTE_OBJECT_FETCHED_AND_HASH_VERIFIED"
            evidence = (
                "Remote LFS object was fetched into the audit-only cache and "
                "its SHA-256 matched the pointer OID and declared size."
            )
        elif remote_ok:
            remote_status = "REMOTE_BATCH_ACCEPTED_OBJECT_NOT_REHASHED"
            evidence = (
                "Fresh-cache remote LFS batch dry-run passed, but the actual "
                "object fetch/hash check did not establish this pointer."
            )
        else:
            remote_status = "REMOTE_UNVERIFIED"
            evidence = (
                "Fresh-cache Git LFS remote verification did not establish "
                "individual pointer availability."
            )
        state.execute(
            """
            INSERT OR REPLACE INTO lfs_pointer_checks
            (repo_path,lfs_oid,local_object,remote_status,evidence,checked_utc)
            VALUES(?,?,?,?,?,?)
            """,
            (
                row["repo_path"],
                row["lfs_oid"],
                row["lfs_local_object"],
                remote_status,
                evidence,
                utc_now(),
            ),
        )
    state.commit()


def write_csv(path: Path, fields: list[str], rows: Iterable[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            values = {}
            for field in fields:
                value = str(row.get(field, "") if row.get(field) is not None else "")
                values[field] = re.sub(r"[ \t]+(?=\r?\n)", "", value).rstrip()
            writer.writerow(values)


def maybe_compress_csv(path: Path, threshold_bytes: int = 80 * 1024 * 1024) -> Path:
    """Keep very large generated indexes GitHub-friendly without losing rows."""
    if not path.is_file() or path.stat().st_size <= threshold_bytes:
        return path
    compressed = Path(str(path) + ".gz")
    with path.open("rb") as source, gzip.open(compressed, "wb", compresslevel=6) as target:
        while True:
            block = source.read(8 * 1024 * 1024)
            if not block:
                break
            target.write(block)
    path.unlink()
    return compressed


def csv_sensitive_path_leaks(
    paths: Iterable[Path], sensitive_paths: set[str]
) -> set[str]:
    """Check generated CSV rows without repeatedly rescanning whole files."""
    leaks: set[str] = set()
    if not sensitive_paths:
        return leaks
    for path in paths:
        if not path.is_file():
            continue
        try:
            opener = gzip.open if path.suffix.casefold() == ".gz" else open
            with opener(path, "rt", encoding="utf-8", errors="replace", newline="") as handle:
                for row in csv.DictReader(handle):
                    for value in row.values():
                        if value in sensitive_paths:
                            leaks.add(value)
        except OSError:
            leaks.add(f"[REPORT_READ_ERROR:{path.name}]")
    return leaks


def drive_inventory() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        root = Path(f"{letter}:\\")
        if not root.exists():
            continue
        try:
            usage = shutil.disk_usage(root)
            rows.append(
                {
                    "drive": f"{letter}:",
                    "root": str(root),
                    "total_bytes": usage.total,
                    "used_bytes": usage.used,
                    "free_bytes": usage.free,
                    "accessible": True,
                }
            )
        except OSError as exc:
            rows.append(
                {
                    "drive": f"{letter}:",
                    "root": str(root),
                    "total_bytes": "",
                    "used_bytes": "",
                    "free_bytes": "",
                    "accessible": f"ERROR:{type(exc).__name__}",
                }
            )
    return rows


def output_rows(state: sqlite3.Connection) -> list[sqlite3.Row]:
    return state.execute(
        "SELECT * FROM files ORDER BY institution,location,date_or_period,"
        "document_type,archival_provenance,path"
    ).fetchall()


def report_row(row: sqlite3.Row, include_path: bool = True) -> dict[str, Any]:
    sensitive = row["sensitivity_flag"] != "NO_DIRECT_SENSITIVITY_SIGNAL"
    path = row["path"] if include_path and not sensitive else (
        "[REDACTED_SENSITIVE_FILE]"
        if sensitive else row["path"]
    )
    filename = row["filename"] if not sensitive else "[REDACTED_SENSITIVE]"
    provenance = (
        "[REDACTED_SENSITIVE_ROOT]"
        if sensitive else row["archival_provenance"]
    )
    repository_matches = (
        "[REDACTED_SENSITIVE]"
        if sensitive and int(row["repository_match_count"]) > 0
        else row["repository_matches"]
    )
    return {
        "source_path": path,
        "source_family": row["source_family"],
        "filename": filename,
        "original_filename": filename,
        "sha256": row["sha256"],
        "hash_status": row["hash_status"],
        "size_bytes": row["size_bytes"],
        "institution": row["institution"],
        "location": row["location"],
        "date_or_period": row["date_or_period"],
        "document_type": row["document_type"],
        "archival_identifiers": (
            "[REDACTED_SENSITIVE]"
            if sensitive else row["archival_identifiers"]
        ),
        "archival_provenance": provenance,
        "sensitivity_flag": row["sensitivity_flag"],
        "repository_match_count": row["repository_match_count"],
        "repository_matches": repository_matches,
        "classification_status": row["classification_status"],
        "candidate_reasons": row["candidate_reasons"],
    }


def classification_review_reason(row: sqlite3.Row) -> str:
    """Return a review-only flag for ambiguous or potentially wrong routing."""
    text = " ".join(
        str(row[field])
        for field in (
            "filename", "relative_path", "source_family", "candidate_reasons",
            "document_type", "institution", "location",
        )
    ).casefold()
    signal_groups = {
        "IMAGE": ("photograph", "photo", "portrait", "scan image"),
        "PLAN": ("architectural plan", "floor plan", "site plan", "elevation", "blueprint"),
        "MAP": ("map", "mapping", "survey", "parcel", "geospatial"),
        "PRESS": ("newspaper", "press clipping", "gazette", "news scan"),
        "MEDICAL": ("hospital", "patient", "medical", "inquest", "asylum"),
        "OFFICIAL": (
            "royal commission", "government", "foia", "parliament", "police",
            "court", "prov",
        ),
        "RESEARCH": ("transcript", "ocr", "crossref", "catalog", "manifest", "index", "report", "analysis"),
    }
    matched = [
        label for label, terms in signal_groups.items()
        if any(term in text for term in terms)
    ]
    reasons: list[str] = []
    if row["classification_status"] != "CLASSIFIED_PROVISIONALLY":
        reasons.append("UNCLASSIFIED_DIMENSION_REQUIRES_REVIEW")
    if len(matched) > 1:
        reasons.append("MULTIPLE_SUBJECT_SIGNAL:" + ",".join(matched))
    if (
        row["document_type"] == "document_unknown_subject"
        and any(label in matched for label in ("PLAN", "MAP", "PRESS", "MEDICAL", "OFFICIAL"))
    ):
        reasons.append("GENERIC_DOCUMENT_TYPE_CONFLICT")
    if (
        row["document_type"] == "photograph_or_image"
        and any(label in matched for label in ("PLAN", "MAP", "PRESS", "MEDICAL"))
    ):
        reasons.append("IMAGE_EXTENSION_MAY_MASK_SUBJECT_TYPE")
    if row["institution"] != "UNKNOWN" and row["location"] == "UNKNOWN":
        reasons.append("INSTITUTION_WITHOUT_LOCATION")
    if row["source_family"] == "SUPPLEMENTAL_EFTA_REVIEW_REQUIRED":
        reasons.append("EFTA_DIRECT_PROVENANCE_AND_DATED_REVIEW_REQUIRED")
    if row["archival_identifiers"] not in {"", "[]"} and row["document_type"] in {
        "research_derivative_or_index", "document_unknown_subject", "UNKNOWN",
    }:
        reasons.append("ARCHIVAL_IDENTIFIER_WITH_DERIVATIVE_OR_GENERIC_TYPE")
    return ";".join(reasons)


def write_reports(args: argparse.Namespace, state: sqlite3.Connection) -> dict[str, int]:
    rows = output_rows(state)
    report_dir = args.report_dir
    report_dir.mkdir(parents=True, exist_ok=True)
    meta_values = {
        row["key"]: row["value"]
        for row in state.execute("SELECT key,value FROM meta")
    }
    requested_roots = json.loads(meta_values.get("requested_scan_roots", "[]"))
    existing_roots = json.loads(meta_values.get("scan_roots", "[]"))
    missing_roots = json.loads(meta_values.get("missing_scan_roots", "[]"))
    drives = drive_inventory()
    index_rows = [report_row(row) for row in rows]
    fields = list(index_rows[0]) if index_rows else [
        "source_path", "source_family", "filename", "sha256", "hash_status",
        "size_bytes",
        "original_filename",
        "institution", "location", "date_or_period", "document_type",
        "archival_identifiers", "archival_provenance", "sensitivity_flag",
        "repository_match_count",
        "repository_matches", "classification_status", "candidate_reasons",
    ]
    write_csv(report_dir / "HISTORICAL_COLLECTIONS_INDEX.csv", fields, index_rows)
    missing = [
        row for row in index_rows
        if row["hash_status"] == "HASHED"
        and int(row["repository_match_count"]) == 0
    ]
    hash_errors = [
        row for row in index_rows if row["hash_status"] != "HASHED"
    ]
    unclassified = [
        row for row in index_rows
        if row["hash_status"] == "HASHED"
        and row["classification_status"] != "CLASSIFIED_PROVISIONALLY"
    ]
    duplicates: list[dict[str, Any]] = []
    groups = defaultdict(list)
    for row in index_rows:
        if row["hash_status"] == "HASHED" and row["sha256"] not in {"", "ERROR"}:
            groups[row["sha256"]].append(row)
    for digest, group in groups.items():
        if digest != "ERROR" and len(group) > 1:
            for row in group:
                duplicates.append({**row, "duplicate_group_size": len(group)})
    write_csv(report_dir / "HISTORICAL_MISSING_ORIGINALS.csv", fields, missing)
    write_csv(report_dir / "HISTORICAL_HASH_ERRORS.csv", fields, hash_errors)
    write_csv(report_dir / "HISTORICAL_UNCLASSIFIED_MATERIAL.csv", fields, unclassified)
    write_csv(
        report_dir / "HISTORICAL_DUPLICATE_FILES.csv",
        fields + ["duplicate_group_size"],
        duplicates,
    )
    misclassification_rows = []
    for row in rows:
        reason = classification_review_reason(row)
        if reason:
            item = report_row(row)
            item["classification_review_reason"] = reason
            misclassification_rows.append(item)
    write_csv(
        report_dir / "HISTORICAL_MISCLASSIFICATION_REVIEW.csv",
        fields + ["classification_review_reason"],
        misclassification_rows,
    )
    lfs_rows = [dict(row) for row in state.execute(
        "SELECT * FROM lfs_remote_checks ORDER BY check_name"
    )]
    write_csv(
        report_dir / "HISTORICAL_LFS_REMOTE_VERIFICATION.csv",
        list(lfs_rows[0]) if lfs_rows else [
            "check_name", "command", "exit_code", "result",
            "output_redacted", "checked_utc",
        ],
        lfs_rows,
    )
    lfs_inventory = []
    for row in state.execute(
        "SELECT repo_path,sha256,size_bytes,source_kind,lfs_oid,"
        "lfs_local_object,lfs_declared_size,updated_utc "
        "FROM repo_files WHERE source_kind='GIT_LFS_POINTER' "
        "ORDER BY repo_path"
    ):
        check = state.execute(
            "SELECT remote_status,evidence,checked_utc FROM lfs_pointer_checks "
            "WHERE repo_path=?",
            (row["repo_path"],),
        ).fetchone()
        item = dict(row)
        item["remote_status"] = check["remote_status"] if check else "UNVERIFIED"
        item["remote_evidence"] = check["evidence"] if check else "NO_REMOTE_CHECK"
        item["remote_checked_utc"] = check["checked_utc"] if check else "UNKNOWN"
        lfs_inventory.append(item)
    write_csv(
        report_dir / "HISTORICAL_LFS_POINTER_INVENTORY.csv",
        list(lfs_inventory[0]) if lfs_inventory else [
            "repo_path", "sha256", "size_bytes", "source_kind", "lfs_oid",
            "lfs_local_object", "lfs_declared_size", "updated_utc",
            "remote_status", "remote_evidence", "remote_checked_utc",
        ],
        lfs_inventory,
    )
    lfs_pointer_count = len(lfs_inventory)
    lfs_local_objects = sum(int(row["lfs_local_object"]) for row in lfs_inventory)
    lfs_object_hash_verified = sum(
        row["remote_status"] == "REMOTE_OBJECT_FETCHED_AND_HASH_VERIFIED"
        for row in lfs_inventory
    )
    lfs_batch_accepted = sum(
        row["remote_status"] in {
            "REMOTE_OBJECT_FETCHED_AND_HASH_VERIFIED",
            "REMOTE_BATCH_ACCEPTED_OBJECT_NOT_REHASHED",
        }
        for row in lfs_inventory
    )
    lfs_remote_verified = lfs_object_hash_verified
    lfs_remote_unverified = lfs_pointer_count - lfs_remote_verified
    remote_batch_results = list(state.execute(
        "SELECT result FROM lfs_remote_checks "
        "WHERE check_name IN ('current_branch_fetch_dry_run','all_refs_fetch_dry_run')"
    ))
    remote_batch_failures = sum(
        row["result"] != "PASS" for row in remote_batch_results
    )
    metrics = {
        "discovered_candidates": int(state.execute(
            "SELECT COUNT(*) FROM files"
        ).fetchone()[0]),
        "discovered_candidate_bytes": sum(
            int(row["size_bytes"] or 0) for row in rows
        ),
        "hashed_successfully": sum(row["hash_status"] == "HASHED" for row in rows),
        "hashed_successfully_bytes": sum(
            int(row["size_bytes"] or 0)
            for row in rows if row["hash_status"] == "HASHED"
        ),
        "hash_errors": len(hash_errors),
        "hash_error_bytes": sum(int(row["size_bytes"] or 0) for row in hash_errors),
        "repository_hash_matches": sum(
            row["hash_status"] == "HASHED"
            and int(row["repository_match_count"]) > 0
            for row in rows
        ),
        "verified_byte_identity_matches": sum(
            row["hash_status"] == "HASHED"
            and int(row["repository_match_count"]) > 0
            for row in rows
        ),
        # Hash identity does not prove that a source is an original.  This
        # audit deliberately performs no semantic/authenticity adjudication.
        "verified_originals_adjudicated": 0,
        "missing_from_repository": len(missing),
        "missing_from_repository_bytes": sum(
            int(row["size_bytes"] or 0) for row in missing
        ),
        "unclassified": len(unclassified),
        "outstanding_classification_work": len(unclassified) + len(hash_errors),
        "duplicate_rows": len(duplicates),
        "duplicate_groups": sum(1 for group in groups.values() if len(group) > 1),
        "misclassification_review_rows": len(misclassification_rows),
        "sensitive_flagged": sum(
            row["hash_status"] == "HASHED"
            and row["sensitivity_flag"] != "NO_DIRECT_SENSITIVITY_SIGNAL"
            for row in rows
        ),
        "lfs_pointer_count": lfs_pointer_count,
        "lfs_local_object_count": lfs_local_objects,
        "lfs_local_missing_count": lfs_pointer_count - lfs_local_objects,
        "lfs_remote_verified_count": lfs_remote_verified,
        "lfs_remote_unverified_count": lfs_remote_unverified,
        "lfs_batch_accepted_count": lfs_batch_accepted,
        "lfs_object_hash_verified_count": lfs_object_hash_verified,
        "lfs_remote_batch_failures": remote_batch_failures,
        "failed_lfs_uploads_observed": (
            0
            if lfs_pointer_count > 0
            and lfs_pointer_count == lfs_object_hash_verified
            else None
        ),
        "roots": len(existing_roots),
        "requested_roots": len(requested_roots),
        "missing_roots": len(missing_roots),
        "skipped_directories": int(
            meta_values.get("discovery_skipped_directories", "0")
        ),
        "repo_head_commit": meta_values.get("repo_head_commit", "UNKNOWN"),
        "repo_origin": meta_values.get("repo_origin", "UNKNOWN"),
        "repo_remote_branch_head": meta_values.get(
            "repo_remote_branch_head", "UNKNOWN"
        ),
        "repo_snapshot_matches_remote": (
            meta_values.get("repo_head_commit", "UNKNOWN")
            == meta_values.get("repo_remote_branch_head", "UNKNOWN")
            and meta_values.get("repo_head_commit", "UNKNOWN") != "UNKNOWN"
        ),
        "accessible_fixed_drives": sum(
            row["accessible"] is True for row in drives
        ),
    }
    (report_dir / "HISTORICAL_ARCHIVE_COMPLETENESS_METRICS.json").write_text(
        json.dumps(metrics, indent=2) + "\n", encoding="utf-8"
    )
    def value_counts(field: str) -> dict[str, int]:
        values = []
        for row in rows:
            if (
                field == "archival_provenance"
                and row["sensitivity_flag"] != "NO_DIRECT_SENSITIVITY_SIGNAL"
            ):
                values.append("[REDACTED_SENSITIVE_ROOT]")
            else:
                values.append(str(row[field]))
        return dict(Counter(values).most_common())

    (report_dir / "HISTORICAL_COLLECTIONS_SUMMARY.json").write_text(
        json.dumps(
            {
                "institution": value_counts("institution"),
                "location": value_counts("location"),
                "date_or_period": value_counts("date_or_period"),
                "document_type": value_counts("document_type"),
                "archival_provenance": value_counts("archival_provenance"),
                "source_family": value_counts("source_family"),
                "hash_status": value_counts("hash_status"),
                "sensitivity_flag": value_counts("sensitivity_flag"),
                "repository_match": dict(
                    Counter(
                        "MATCHED" if int(row["repository_match_count"]) > 0
                        else "NO_MATCH"
                        for row in rows
                        if row["hash_status"] == "HASHED"
                    ).most_common()
                ),
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    (report_dir / "HISTORICAL_SCAN_SCOPE.json").write_text(
        json.dumps(
            {
                "requested_roots": requested_roots,
                "existing_roots": existing_roots,
                "missing_roots": missing_roots,
                "excluded_directory_names": sorted(EXCLUDED_RELATIVE_PARTS),
                "accessible_drive_roots_at_report_time": [
                    row["root"] for row in drives if row["accessible"] is True
                ],
                "source_files_modified": False,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    write_csv(
        report_dir / "HISTORICAL_DRIVE_INVENTORY.csv",
        list(drives[0]) if drives else [
            "drive", "root", "total_bytes", "used_bytes", "free_bytes", "accessible"
        ],
        drives,
    )
    generated_csv_paths = [
        report_dir / "HISTORICAL_COLLECTIONS_INDEX.csv",
        report_dir / "HISTORICAL_MISSING_ORIGINALS.csv",
        report_dir / "HISTORICAL_HASH_ERRORS.csv",
        report_dir / "HISTORICAL_UNCLASSIFIED_MATERIAL.csv",
        report_dir / "HISTORICAL_DUPLICATE_FILES.csv",
        report_dir / "HISTORICAL_MISCLASSIFICATION_REVIEW.csv",
    ]
    final_report_paths: list[Path] = []
    for generated_path in generated_csv_paths:
        if generated_path.is_file():
            final_path = maybe_compress_csv(generated_path)
        elif Path(str(generated_path) + ".gz").is_file():
            final_path = Path(str(generated_path) + ".gz")
        else:
            final_path = generated_path
        final_report_paths.append(final_path)
    compressed_outputs = [
        path.name for path in final_report_paths if path.suffix.casefold() == ".gz"
    ]
    metrics["compressed_outputs"] = compressed_outputs
    sensitive_rows = [
        row for row in rows
        if row["sensitivity_flag"] != "NO_DIRECT_SENSITIVITY_SIGNAL"
    ]
    sensitive_paths = {str(row["path"]) for row in sensitive_rows}
    leaked_paths = csv_sensitive_path_leaks(final_report_paths, sensitive_paths)
    privacy_status = "PASS" if not leaked_paths else "FAIL"
    metrics["privacy_sensitive_rows"] = len(sensitive_rows)
    metrics["privacy_raw_path_leaks"] = len(leaked_paths)
    metrics["privacy_validation"] = privacy_status
    (report_dir / "HISTORICAL_ARCHIVE_COMPLETENESS_METRICS.json").write_text(
        json.dumps(metrics, indent=2) + "\n", encoding="utf-8"
    )
    (report_dir / "HISTORICAL_PRIVACY_VALIDATION.json").write_text(
        json.dumps(
            {
                "status": privacy_status,
                "sensitive_rows": len(sensitive_rows),
                "raw_absolute_path_leaks_in_source_reports": len(leaked_paths),
                "checked_reports": [path.name for path in final_report_paths],
                "originals_modified": False,
                "external_access_granted": False,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    lfs = list(state.execute("SELECT * FROM lfs_remote_checks ORDER BY check_name"))
    lfs_ok = (
        len(lfs) >= 3
        and all(row["result"] == "PASS" for row in lfs)
    )
    compressed_set = {path.name for path in final_report_paths}
    index_name = (
        "HISTORICAL_COLLECTIONS_INDEX.csv.gz"
        if "HISTORICAL_COLLECTIONS_INDEX.csv.gz" in compressed_set
        else "HISTORICAL_COLLECTIONS_INDEX.csv"
    )
    missing_name = (
        "HISTORICAL_MISSING_ORIGINALS.csv.gz"
        if "HISTORICAL_MISSING_ORIGINALS.csv.gz" in compressed_set
        else "HISTORICAL_MISSING_ORIGINALS.csv"
    )
    hash_error_name = (
        "HISTORICAL_HASH_ERRORS.csv.gz"
        if "HISTORICAL_HASH_ERRORS.csv.gz" in compressed_set
        else "HISTORICAL_HASH_ERRORS.csv"
    )
    unclassified_name = (
        "HISTORICAL_UNCLASSIFIED_MATERIAL.csv.gz"
        if "HISTORICAL_UNCLASSIFIED_MATERIAL.csv.gz" in compressed_set
        else "HISTORICAL_UNCLASSIFIED_MATERIAL.csv"
    )
    duplicate_name = (
        "HISTORICAL_DUPLICATE_FILES.csv.gz"
        if "HISTORICAL_DUPLICATE_FILES.csv.gz" in compressed_set
        else "HISTORICAL_DUPLICATE_FILES.csv"
    )
    misclassification_name = (
        "HISTORICAL_MISCLASSIFICATION_REVIEW.csv.gz"
        if "HISTORICAL_MISCLASSIFICATION_REVIEW.csv.gz" in compressed_set
        else "HISTORICAL_MISCLASSIFICATION_REVIEW.csv"
    )
    report = [
        "# Historical archive completeness audit",
        "",
        f"- Generated UTC: `{utc_now()}`",
        f"- Script: `{SCRIPT_VERSION}`",
        f"- Repository branch: `{args.branch}`",
        f"- Scan roots: **{metrics['roots']}**",
        f"- Requested scan roots: **{metrics['requested_roots']}**; unavailable at scan time: **{metrics['missing_roots']}**",
        f"- Accessible fixed drives at report time: **{metrics['accessible_fixed_drives']}**",
        f"- Directories skipped because they were inaccessible: **{metrics['skipped_directories']}**",
        f"- Repository HEAD snapshot compared: `{metrics['repo_head_commit']}`",
        f"- Repository remote: `{metrics['repo_origin']}`",
        f"- Remote branch HEAD observed: `{metrics['repo_remote_branch_head']}`",
        f"- Local/remote snapshot agreement: **{'YES' if metrics['repo_snapshot_matches_remote'] else 'NO_OR_UNVERIFIED'}**",
        "",
        "## Exact totals",
        "",
        "| Measure | Count |",
        "|---|---:|",
        f"| Eligible historical/local candidates discovered | {metrics['discovered_candidates']:,} |",
        f"| Candidate bytes discovered | {metrics['discovered_candidate_bytes']:,} |",
        f"| SHA-256 hashes completed | {metrics['hashed_successfully']:,} |",
        f"| SHA-256-hashed bytes | {metrics['hashed_successfully_bytes']:,} |",
        f"| Hash errors, changed, or pending files | {metrics['hash_errors']:,} |",
        f"| Hash-error/pending bytes | {metrics['hash_error_bytes']:,} |",
        f"| Candidates matching a repository SHA-256/LFS OID | {metrics['repository_hash_matches']:,} |",
        f"| Verified byte-identity matches (not authenticity/original adjudications) | {metrics['verified_byte_identity_matches']:,} |",
        f"| Files proven to be originals by this audit | {metrics['verified_originals_adjudicated']:,} |",
        f"| Candidates with no repository hash match | {metrics['missing_from_repository']:,} |",
        f"| No-match recovery-lead bytes | {metrics['missing_from_repository_bytes']:,} |",
        f"| Unclassified candidates | {metrics['unclassified']:,} |",
        f"| Outstanding classification work (unclassified + hash errors/pending) | {metrics['outstanding_classification_work']:,} |",
        f"| Duplicate rows | {metrics['duplicate_rows']:,} |",
        f"| Duplicate hash groups | {metrics['duplicate_groups']:,} |",
        f"| Potential misclassification review rows | {metrics['misclassification_review_rows']:,} |",
        f"| Sensitivity-flagged candidates | {metrics['sensitive_flagged']:,} |",
        f"| Current-branch Git LFS pointers | {metrics['lfs_pointer_count']:,} |",
        f"| Current-branch LFS objects present in local cache | {metrics['lfs_local_object_count']:,} |",
        f"| Current-branch LFS objects absent from local cache | {metrics['lfs_local_missing_count']:,} |",
        f"| Current-branch LFS OIDs accepted by fresh-cache remote dry-run | {metrics['lfs_batch_accepted_count']:,} |",
        f"| Current-branch LFS objects fetched and SHA-256/OID verified | {metrics['lfs_object_hash_verified_count']:,} |",
        f"| Current-branch LFS OIDs not individually remotely established | {metrics['lfs_remote_unverified_count']:,} |",
        f"| Failed LFS remote batch checks | {metrics['lfs_remote_batch_failures']:,} |",
        f"| Failed LFS uploads observed | {metrics['failed_lfs_uploads_observed'] if metrics['failed_lfs_uploads_observed'] is not None else 'NOT_ESTABLISHED'} |",
        f"| Sensitive rows checked for raw-path leakage | {metrics['privacy_sensitive_rows']:,} |",
        f"| Raw sensitive paths found in source reports | {metrics['privacy_raw_path_leaks']:,} |",
        "",
        "## Interpretation",
        "",
        "A repository hash match establishes byte identity with a raw HEAD Git-blob",
        "SHA-256 or a committed Git LFS OID. It does not establish",
        "authenticity, public-release status, privacy clearance, or that a file is",
        "an original rather than a derivative. A no-match row is a recovery lead,",
        "not proof that the material is absent from every remote or historical source.",
        "Institution, location, date, document type, and identifier fields are",
        "provisional bounded classifications. PDF/image visual review and full OCR",
        "were not performed; those rows remain eligible for human review.",
        "NXIVM/EFTA keywords alone are not routing authority; direct provenance and",
        "dated review are required before assigning that bounded supplemental stream.",
        "",
        f"Current-branch LFS remote/local verification aggregate: **{'PASS' if lfs_ok else 'REVIEW_REQUIRED'}**.",
        "The LFS report separately records current-branch dry-run fetch, all-ref",
        "dry-run fetch, actual audit-cache fetch/hash, and local pointer fsck results.",
        "A dry-run proves remote batch endpoint acceptance; an actual fetch/hash match",
        "establishes byte availability for that OID. Neither proves legal authenticity",
        "or historical custody.",
        "",
        "## Privacy boundary",
        "",
        "Sensitive rows are represented by redacted paths/names in committed reports.",
        "Original files remain in place. No source was deleted, overwritten, executed,",
        "or made externally accessible by this audit.",
        "",
        "## Deliverables",
        "",
        f"- `{index_name}` — institution/location/date/type/provenance index.",
        f"- `{missing_name}` — no current repository hash match.",
        f"- `{hash_error_name}` — files not safely hashed or changed during hashing.",
        f"- `{unclassified_name}` — classification gaps.",
        f"- `{duplicate_name}` — exact SHA-256 duplicate groups.",
        f"- `{misclassification_name}` — ambiguous or potentially incorrect provisional classifications.",
        "- `HISTORICAL_LFS_REMOTE_VERIFICATION.csv` — LFS remote/local checks.",
        "- `HISTORICAL_LFS_POINTER_INVENTORY.csv` — every current-branch pointer, OID, declared size and local-cache result.",
        "- `HISTORICAL_ARCHIVE_COMPLETENESS_METRICS.json` — exact totals.",
        "- `HISTORICAL_COLLECTIONS_SUMMARY.json` — aggregate institution/location/date/type/provenance counts.",
        "- `HISTORICAL_PRIVACY_VALIDATION.json` — source-report leakage check and publication boundary.",
        "- `HISTORICAL_SCAN_SCOPE.json` — requested/available roots and bounded exclusions.",
        "- `HISTORICAL_DRIVE_INVENTORY.csv` — accessible fixed-drive inventory at report time.",
        "",
        "No archive-completeness claim is made until missing/hash-error, unclassified,",
        "and potential-misclassification queues are resolved or explicitly accepted",
        "by a separate review gate.",
    ]
    (report_dir / "HISTORICAL_ARCHIVE_COMPLETENESS_REPORT.md").write_text(
        "\n".join(report) + "\n", encoding="utf-8"
    )
    handover = [
        "# Historical archive completeness audit handover",
        "",
        "- State database: retained in the external audit work area; not committed.",
        "- Report directory: `14_AUDITS_VALIDATION/RECONCILIATION/HISTORICAL_ARCHIVE_COMPLETENESS_20261208/`",
        f"- Candidates: **{metrics['discovered_candidates']:,}**",
        f"- Hashes: **{metrics['hashed_successfully']:,}** completed; **{metrics['hash_errors']:,}** errors",
        f"- Repository hash matches: **{metrics['repository_hash_matches']:,}**",
        f"- No-match recovery leads: **{metrics['missing_from_repository']:,}**",
        f"- Unclassified: **{metrics['unclassified']:,}**",
        f"- Potential misclassification review rows: **{metrics['misclassification_review_rows']:,}**",
        f"- Outstanding classification work: **{metrics['outstanding_classification_work']:,}**",
        f"- Files proven to be originals by this audit: **{metrics['verified_originals_adjudicated']:,}** (hash identity is not authenticity/original proof)",
        f"- Sensitivity flagged: **{metrics['sensitive_flagged']:,}**",
        f"- Current-branch LFS pointers: **{metrics['lfs_pointer_count']:,}**; local cache missing: **{metrics['lfs_local_missing_count']:,}**",
        f"- Fresh-cache remote LFS batch accepted: **{metrics['lfs_batch_accepted_count']:,}**; fetched/OID-verified: **{metrics['lfs_object_hash_verified_count']:,}**; unverified: **{metrics['lfs_remote_unverified_count']:,}**",
        "",
        "The scan is additive and read-only. Review redacted reports before any",
        "collaborator access or canonical migration. No claim of completeness is made.",
    ]
    (report_dir / "HISTORICAL_ARCHIVE_COMPLETENESS_HANDOVER.md").write_text(
        "\n".join(handover) + "\n", encoding="utf-8"
    )
    return metrics


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--state-db", type=Path, required=True)
    parser.add_argument("--report-dir", type=Path, required=True)
    parser.add_argument("--branch", default="UNKNOWN")
    parser.add_argument("--scan-root", type=Path, action="append", required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--phase",
        choices=("all", "discover", "hash", "repo", "classify", "reports"),
        default="all",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.repo_root = args.repo_root.resolve()
    args.state_db = args.state_db.resolve()
    args.report_dir = args.report_dir.resolve()
    state = connect_state(args.state_db)
    ensure_schema(state)
    if args.phase in {"all", "discover"}:
        discover(args, state)
    if args.phase in {"all", "hash"}:
        hash_sources(args, state)
    if args.phase in {"all", "repo"}:
        build_repo_index(args, state)
    if args.phase in {"all", "classify"}:
        classify_sources(args, state)
        reconcile_hashes(state)
        record_lfs_remote_checks(args, state)
    if args.phase in {"all", "reports"}:
        metrics = write_reports(args, state)
        print(json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
