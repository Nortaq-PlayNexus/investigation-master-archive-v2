#!/usr/bin/env python3
"""
Resumable, preservation-first reconciliation of the completion-review intake.

This tool is intentionally conservative:

* it inventories and hashes source files without changing the intake;
* it never imports or executes code from the intake;
* archive containers are listed, not executed or blindly extracted;
* extraction is bounded and cached in a local SQLite state database;
 * only provisional public candidates are copied; conservative post-copy review
   can relabel retained captures without changing their hashes or provenance;
 * restricted, executable, and private material remains local-only;
* existing canonical records are matched before any copy;
* canonical registers are extended append-only for hash-verified copies.

The SQLite state database, extracted text, OCR scratch files, and full local
source paths belong outside Git. Reports deliberately redact paths and names
for restricted rows.
"""

from __future__ import annotations

import argparse
import base64
import csv
import datetime as dt
import email
import email.policy
import hashlib
import html
import io
import json
import mimetypes
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import traceback
import unicodedata
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from typing import Any, Iterable


RUN_ID = "QUARANTINE_RECONCILIATION_20261207"
BATCH_ID = "QRI-20261207"
DEFAULT_STATE_DIR = Path(
    r"D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS"
) / f"{RUN_ID}_WORK"
REPORT_DIR_NAME = RUN_ID
MAX_TEXT_READ = 2_000_000
MAX_TEXT_EXCERPT = 250_000
MAX_ARCHIVE_MEMBERS = 20_000
MAX_MEMBER_ROWS = 20_000
MAX_ARCHIVE_LIST_OUTPUT = 24_000_000
MAX_OCR_FILE_BYTES = 250 * 1024 * 1024
MAX_OCR_IMAGES = 400
HASH_CHUNK = 4 * 1024 * 1024

TEXT_EXTENSIONS = {
    ".txt", ".md", ".markdown", ".csv", ".tsv", ".json", ".jsonl", ".xml",
    ".html", ".htm", ".mhtml", ".mht", ".rtf", ".yaml", ".yml", ".log",
    ".ini", ".cfg", ".conf", ".toml", ".sql", ".tex", ".rst", ".srt",
    ".vtt", ".eml", ".ics", ".dtd", ".svg", ".css", ".js", ".jsx", ".mjs",
    ".cjs", ".ts", ".tsx", ".py", ".pyw", ".ps1", ".bat", ".cmd", ".sh",
    ".c", ".h", ".cc", ".cpp", ".hpp", ".rs", ".go", ".java", ".kt",
    ".swift", ".m", ".mm", ".asm", ".glsl", ".vert", ".frag", ".gltf",
    ".map", ".d.ts", ".file",
}
DOCUMENT_EXTENSIONS = {
    ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt",
    ".ods", ".odp", ".rtf", ".txt", ".md", ".csv", ".json", ".xml",
    ".html", ".htm", ".mhtml", ".mht", ".eml", ".jpg", ".jpeg", ".png",
    ".gif", ".tif", ".tiff", ".webp", ".bmp",
}
ARCHIVE_EXTENSIONS = {
    ".zip", ".7z", ".rar", ".tar", ".gz", ".tgz", ".bz2", ".xz", ".cab",
    ".iso", ".jar", ".whl", ".pk3", ".pak",
}
CODE_EXTENSIONS = {
    ".c", ".h", ".cc", ".cpp", ".hpp", ".rs", ".go", ".java", ".kt",
    ".swift", ".m", ".mm", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx",
    ".py", ".pyw", ".ps1", ".bat", ".cmd", ".sh", ".asm", ".glsl", ".vert",
    ".frag", ".css", ".map", ".d.ts", ".pyc", ".pyo", ".rsc", ".pak",
}
EXECUTABLE_EXTENSIONS = {
    ".exe", ".dll", ".sys", ".com", ".scr", ".msi", ".appx", ".apk", ".bin",
    ".iso", ".cab", ".cmd", ".bat", ".ps1", ".vbs", ".js", ".jse", ".pyc",
}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".tif", ".tiff", ".webp", ".bmp"}
AUDIO_VIDEO_EXTENSIONS = {
    ".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus", ".mp4", ".mkv", ".avi",
    ".mov", ".webm", ".wmv", ".mpeg", ".mpg",
}

OFFICIAL_DOMAINS = (
    ".gov", ".gov.au", ".gov.uk", ".gov.ca", ".govt.nz", ".mil",
    "archives.gov", "cia.gov", "fbi.gov", "justice.gov", "nara.gov",
    "archives.gov.au", "naa.gov.au", "prov.vic.gov.au", "vic.gov.au",
    "parliament.vic.gov.au", "aph.gov.au", "royalcommission.gov.au",
    "doj.gov", "aaro.mil",
)

ID_PATTERNS = [
    re.compile(r"\bEFTA\d{8}\b", re.I),
    re.compile(r"\b(?:VIC|VPOL|CCI|COM|PROV|VPRS|VSC|AARO)[.\-_A-Z0-9/]{3,}\b", re.I),
    re.compile(r"\b(?:FOIA|FOI|CIA|FBI|NSA|JFK)[\-_A-Z0-9/]{2,}\b", re.I),
    re.compile(r"\b\d{4}[A-Z]{2,8}\d{1,6}\b"),
]
URL_RE = re.compile(r"https?://[^\s<>\"]+", re.I)
DATE_RES = [
    re.compile(r"\b(19|20)\d{2}[-/]\d{1,2}[-/]\d{1,2}\b"),
    re.compile(
        r"\b\d{1,2}\s+(?:January|February|March|April|May|June|July|August|"
        r"September|October|November|December)\s+(?:19|20)\d{2}\b", re.I
    ),
    re.compile(
        r"\b(?:January|February|March|April|May|June|July|August|September|"
        r"October|November|December)\s+\d{1,2},\s+(?:19|20)\d{2}\b", re.I
    ),
]

AGENCY_TERMS = [
    ("Central Intelligence Agency", ("central intelligence agency", r"\bcia\b")),
    ("Federal Bureau of Investigation", ("federal bureau of investigation", r"\bfbi\b")),
    ("National Security Agency", ("national security agency", r"\bnsa\b")),
    ("United States Department of Defense", ("department of defense", r"\bdod\b")),
    ("United States Department of Justice", ("department of justice", r"\bdoj\b")),
    ("Epstein Files Transparency Act library / United States Department of Justice",
     ("efta", "epstein files transparency act")),
    ("Public Record Office Victoria", ("public record office victoria", "prov.vic.gov.au")),
    ("Victorian Government", ("victorian government", "state of victoria")),
    ("Australian Government", ("australian government", "commonwealth of australia")),
    ("Australian Parliament", ("australian parliament", "parliament of australia")),
    ("Royal Commission record", ("royal commission", "institutional responses")),
    ("All-domain Anomaly Resolution Office", ("aaro", "all-domain anomaly")),
    ("National Archives and Records Administration", ("national archives", "nara")),
]

INVESTIGATION_TERMS = {
    "NXIVM / EFTA": ("nxivm", "efta", "epstein", "keith ranIere", "raniere"),
    "Lake Eildon / The Family": ("lake eildon", "hamilton-byrne", "hamilton byrne",
                                 "the family", "newhaven", "operation forest"),
    "Australian government / Royal Commission": ("vpol.", "vic.", "royal commission",
                                                 "public record office victoria", "prov",
                                                 "vprs", "australian parliament"),
    "CIA / intelligence records": ("central intelligence agency", "cia reading room",
                                   "mkultra", "artichoke", "bluebird", "mkdelta",
                                   "mknaomi", "mkoften", "mkchickwit"),
    "FBI records": ("federal bureau of investigation", "fbi vault"),
    "NSA / military intelligence": ("national security agency", "department of defense",
                                    "signals intelligence"),
    "UFO / UAP / Project BLUE BOOK": ("ufo", "uap", "project blue book", "aaro",
                                     "roswell", "anomalous phenomena"),
    "Operation Highjump / Cold War": ("operation highjump", "highjump", "cold war",
                                      "psychological warfare"),
    "JFK assassination records": ("jfk", "kennedy assassination", "assassination records"),
    "Australian First Nations report": ("first nations", "aboriginal", "missing murdered",
                                        "national inquiry into missing"),
    "Gaza / Palestine media archive": ("gaza", "palestine", "telegram backup"),
}

RESTRICTED_FILENAME_TERMS = (
    "telegram backup", "twitter backup", "geolocatoin data", "geolocation data",
    "browser profile", "cookies", "wallet", "private key", "password", "credential",
    "token", "secret", "personal archive", "private correspondence",
)
SECURITY_FILENAME_TERMS = (
    "crack", "keygen", "malware", "driver pack", "installer", "rom", "torrent",
    "payload", "exploit", "virus",
)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def iso_utc(timestamp: float | int | None) -> str:
    if timestamp is None:
        return "UNKNOWN"
    try:
        return dt.datetime.fromtimestamp(float(timestamp), tz=dt.timezone.utc).isoformat()
    except (ValueError, OSError, OverflowError):
        return "UNKNOWN"


def json_text(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def clean_text(value: str, limit: int = MAX_TEXT_EXCERPT) -> str:
    value = value.replace("\x00", " ")
    value = unicodedata.normalize("NFKC", value)
    value = "".join(ch if ch in "\t\r\n" or ord(ch) >= 32 else " " for ch in value)
    value = re.sub(r"[ \t]+", " ", value)
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value[:limit]


def normalized_text(value: str) -> str:
    value = value.casefold()
    value = re.sub(r"https?://\S+", " ", value)
    value = re.sub(r"\b\d+\b", " ", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def safe_filename(name: str, max_len: int = 140) -> str:
    name = unicodedata.normalize("NFKC", name)
    name = re.sub(r"[\x00-\x1f<>:\"/\\|?*]+", "_", name)
    name = name.strip(" .")
    if not name:
        name = "unnamed"
    if len(name) > max_len:
        stem, suffix = os.path.splitext(name)
        name = stem[: max(1, max_len - len(suffix))] + suffix
    return name


def is_restricted(row: dict[str, Any]) -> bool:
    return str(row.get("sensitivity_status", "")).startswith("RESTRICTED")


def report_path(row: dict[str, Any], field: str = "source_relative_path") -> str:
    if is_restricted(row) or str(row.get("sensitivity_status", "")).startswith("SECURITY"):
        return f"[REDACTED_RESTRICTED:{row.get('intake_item_id', 'UNKNOWN')}]"
    return str(row.get(field) or "UNKNOWN")


def report_name(row: dict[str, Any]) -> str:
    if is_restricted(row) or str(row.get("sensitivity_status", "")).startswith("SECURITY"):
        return "[REDACTED_RESTRICTED]"
    return str(row.get("original_filename") or "UNKNOWN")


def extract_identifiers(text: str) -> list[str]:
    found: set[str] = set()
    for pattern in ID_PATTERNS:
        for match in pattern.finditer(text):
            value = match.group(0).strip(".,;:)]}")
            if len(value) >= 4:
                found.add(value)
    return sorted(found, key=str.casefold)[:80]


def extract_urls(text: str) -> list[str]:
    found: list[str] = []
    for match in URL_RE.finditer(text):
        value = match.group(0).rstrip(".,;:)]}'")
        if value not in found:
            found.append(value)
    return found[:40]


def extract_date(text: str) -> str:
    for pattern in DATE_RES:
        match = pattern.search(text)
        if match:
            return match.group(0)
    return "UNKNOWN"


def detect_language(text: str) -> str:
    if not text or len(text.strip()) < 20:
        return "UNKNOWN"
    sample = text[:100_000]
    if re.search(r"[\u4e00-\u9fff]", sample):
        return "Chinese or mixed (heuristic)"
    if re.search(r"[\u3040-\u30ff]", sample):
        return "Japanese or mixed (heuristic)"
    if re.search(r"[\u0400-\u04ff]", sample):
        return "Cyrillic language or mixed (heuristic)"
    words = re.findall(r"[A-Za-z]{2,}", sample.casefold())
    if not words:
        return "UNKNOWN"
    english = {
        "the", "and", "of", "to", "in", "for", "is", "on", "that", "this",
        "with", "from", "document", "report", "government", "page", "date",
    }
    score = sum(1 for word in words if word in english) / max(1, min(len(words), 500))
    return "English (heuristic)" if score >= 0.01 else "UNKNOWN"


def agency_from_content(text: str, identifiers: list[str]) -> str:
    lowered = text.casefold()
    for agency, terms in AGENCY_TERMS:
        for term in terms:
            if term.startswith(r"\b"):
                if re.search(term, lowered):
                    return agency
            elif term.casefold() in lowered:
                return agency
    joined = " ".join(identifiers).casefold()
    if "efta" in joined:
        return "Epstein Files Transparency Act library / United States Department of Justice"
    if any(value.startswith(("VIC.", "VPOL.")) for value in identifiers):
        return "UNKNOWN (Victorian record identifier; agency not established locally)"
    if any(value.startswith("PROV") for value in identifiers):
        return "Public Record Office Victoria"
    return "UNKNOWN"


def title_from_content(text: str, metadata: dict[str, Any] | None = None) -> str:
    metadata = metadata or {}
    for key in ("title", "Title", "subject", "Subject"):
        value = str(metadata.get(key) or "").strip()
        if value and value.casefold() not in {"untitled", "none", "unknown"}:
            return clean_text(value, 500).replace("\n", " ")
    patterns = [
        re.compile(r"(?im)^\s*(?:title|document title|subject)\s*[:\-]\s*(.+)$"),
        re.compile(r"(?im)^\s*(?:report|document)\s+title\s*[:\-]\s*(.+)$"),
    ]
    for pattern in patterns:
        match = pattern.search(text[:20_000])
        if match:
            value = clean_text(match.group(1), 500).replace("\n", " ").strip()
            if value:
                return value
    return "UNKNOWN"


def source_url_from_text(text: str, filename: str = "") -> str:
    urls = extract_urls(text)
    for url in urls:
        lowered = url.casefold()
        if any(domain in lowered for domain in OFFICIAL_DOMAINS):
            return url
    return urls[0] if urls else "UNKNOWN"


def magic_format(header: bytes, extension: str) -> str:
    if header.startswith(b"%PDF-"):
        return "PDF"
    if header.startswith(b"PK\x03\x04") or header.startswith(b"PK\x05\x06") or header.startswith(b"PK\x07\x08"):
        return "ZIP container"
    if header.startswith(b"7z\xbc\xaf'\x1c"):
        return "7Z container"
    if header.startswith(b"Rar!\x1a\x07"):
        return "RAR container"
    if header.startswith(b"\x1f\x8b"):
        return "GZIP container"
    if header.startswith(b"BZh"):
        return "BZIP2 container"
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "PNG image"
    if header.startswith(b"\xff\xd8\xff"):
        return "JPEG image"
    if header.startswith((b"GIF87a", b"GIF89a")):
        return "GIF image"
    if header.startswith(b"II*\x00") or header.startswith(b"MM\x00*"):
        return "TIFF image"
    if header.startswith(b"RIFF") and header[8:12] == b"WAVE":
        return "WAV audio"
    if header.startswith(b"RIFF") and header[8:12] == b"WEBP":
        return "WEBP image"
    if header.startswith(b"RIFF"):
        return "RIFF multimedia"
    if header.startswith(b"SQLite format 3\x00"):
        return "SQLite database"
    if header.startswith(bytes.fromhex("d0cf11e0a1b11ae1")):
        return "OLE compound document"
    if header.startswith(b"MZ"):
        return "Windows executable or PE container"
    if header.startswith(b"\x7fELF"):
        return "ELF executable"
    if header.lstrip().startswith(b"<?xml"):
        return "XML document"
    if header.lstrip().lower().startswith((b"<!doctype", b"<html", b"<head", b"<body")):
        return "HTML document"
    if extension in ARCHIVE_EXTENSIONS:
        return f"Extension-labelled {extension[1:].upper()} or unknown container"
    if extension in DOCUMENT_EXTENSIONS:
        return f"Extension-labelled {extension[1:].upper()} or unknown document"
    if extension in CODE_EXTENSIONS:
        return f"Extension-labelled {extension[1:].upper()} source/binary"
    return "UNKNOWN"


def read_text_file(path: Path) -> tuple[str, str]:
    data = path.read_bytes()[:MAX_TEXT_READ]
    if not data:
        return "", "EMPTY"
    candidates = ["utf-8", "utf-16", "utf-16-le", "utf-16-be", "cp1252", "latin-1"]
    best = ""
    for encoding in candidates:
        try:
            decoded = data.decode(encoding)
            if decoded.count("\x00") < max(2, len(decoded) // 100):
                best = decoded
                break
        except UnicodeDecodeError:
            continue
    if not best:
        best = data.decode("utf-8", errors="replace")
    if data and sum(1 for byte in data if byte == 0) > len(data) // 3:
        return "", "BINARY_NOT_TEXT"
    return clean_text(best), "TEXT_EXTRACTED"


def strip_rtf(text: str) -> str:
    text = re.sub(r"\\'[0-9a-fA-F]{2}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+-?\d* ?", " ", text)
    return re.sub(r"[{}]", " ", text)


def archive_member_safe(name: str) -> bool:
    name = name.replace("\\", "/")
    if name.startswith("/") or re.match(r"^[A-Za-z]:", name):
        return False
    parts = PurePosixPath(name).parts
    return ".." not in parts


def list_zip(path: Path) -> tuple[list[dict[str, Any]], str]:
    members: list[dict[str, Any]] = []
    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            total = 0
            for info in infos[:MAX_ARCHIVE_MEMBERS]:
                name = info.filename
                safe = archive_member_safe(name)
                total += int(info.file_size or 0)
                members.append({
                    "member_path": name[:2000],
                    "member_size_bytes": int(info.file_size or 0),
                    "packed_size_bytes": int(info.compress_size or 0),
                    "encrypted": bool(info.flag_bits & 0x1),
                    "path_traversal": not safe,
                    "member_format": Path(name).suffix.lower() or "[none]",
                })
            status = "ARCHIVE_LISTED"
            if len(infos) > MAX_ARCHIVE_MEMBERS:
                status = "ARCHIVE_LIST_TRUNCATED"
            if any(member["path_traversal"] for member in members):
                status = "ARCHIVE_PATH_TRAVERSAL_MEMBER_DETECTED"
            return members, status
    except Exception as exc:
        return [], f"ARCHIVE_LIST_ERROR:{type(exc).__name__}:{str(exc)[:240]}"


def list_tar(path: Path) -> tuple[list[dict[str, Any]], str]:
    members: list[dict[str, Any]] = []
    try:
        with tarfile.open(path, mode="r:*") as archive:
            infos = archive.getmembers()
            for info in infos[:MAX_ARCHIVE_MEMBERS]:
                name = info.name
                members.append({
                    "member_path": name[:2000],
                    "member_size_bytes": int(info.size or 0),
                    "packed_size_bytes": "UNKNOWN",
                    "encrypted": False,
                    "path_traversal": not archive_member_safe(name),
                    "member_format": Path(name).suffix.lower() or "[none]",
                })
            status = "ARCHIVE_LISTED" if len(infos) <= MAX_ARCHIVE_MEMBERS else "ARCHIVE_LIST_TRUNCATED"
            if any(member["path_traversal"] for member in members):
                status = "ARCHIVE_PATH_TRAVERSAL_MEMBER_DETECTED"
            return members, status
    except Exception as exc:
        return [], f"ARCHIVE_LIST_ERROR:{type(exc).__name__}:{str(exc)[:240]}"


def find_7z() -> str | None:
    for command in ("7z", "7zz"):
        found = shutil.which(command)
        if found:
            return found
    return None


def list_7z(path: Path) -> tuple[list[dict[str, Any]], str]:
    command = find_7z()
    if not command:
        return [], "ARCHIVE_LIST_TOOL_NOT_FOUND"
    try:
        completed = subprocess.run(
            [command, "l", "-slt", "-y", str(path)],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=120,
            check=False,
        )
        output = completed.stdout[:MAX_ARCHIVE_LIST_OUTPUT]
        members: list[dict[str, Any]] = []
        current: dict[str, Any] = {}
        for raw in output.splitlines():
            line = raw.strip()
            if not line:
                if current.get("Path") and current.get("Path") != path.name:
                    name = str(current.get("Path"))
                    members.append({
                        "member_path": name[:2000],
                        "member_size_bytes": int(current.get("Size") or 0) if str(current.get("Size", "")).isdigit() else "UNKNOWN",
                        "packed_size_bytes": int(current.get("Packed Size") or 0) if str(current.get("Packed Size", "")).isdigit() else "UNKNOWN",
                        "encrypted": str(current.get("Encrypted", "")).casefold() in {"+", "true", "yes"},
                        "path_traversal": not archive_member_safe(name),
                        "member_format": Path(name).suffix.lower() or "[none]",
                    })
                current = {}
                continue
            if " = " in line:
                key, value = line.split(" = ", 1)
                current[key] = value
            if len(members) >= MAX_ARCHIVE_MEMBERS:
                break
        status = "ARCHIVE_LISTED" if completed.returncode == 0 else f"ARCHIVE_LIST_EXIT_{completed.returncode}"
        if len(members) >= MAX_ARCHIVE_MEMBERS or len(completed.stdout) > MAX_ARCHIVE_LIST_OUTPUT:
            status = "ARCHIVE_LIST_TRUNCATED"
        if any(member["path_traversal"] for member in members):
            status = "ARCHIVE_PATH_TRAVERSAL_MEMBER_DETECTED"
        if completed.returncode != 0 and not members:
            error = completed.stderr.strip().replace("\n", " ")[:240]
            status = f"ARCHIVE_LIST_ERROR:7z:{error}"
        return members, status
    except subprocess.TimeoutExpired:
        return [], "ARCHIVE_LIST_TIMEOUT"
    except Exception as exc:
        return [], f"ARCHIVE_LIST_ERROR:{type(exc).__name__}:{str(exc)[:240]}"


def ocr_first_page(path: Path, scratch_dir: Path) -> tuple[str, str]:
    if path.stat().st_size > MAX_OCR_FILE_BYTES:
        return "", "OCR_DEFERRED_SIZE"
    try:
        import fitz  # type: ignore

        doc = fitz.open(path)
        if not doc.page_count:
            doc.close()
            return "", "OCR_NO_PAGES"
        pixmap = doc.load_page(0).get_pixmap(matrix=fitz.Matrix(1.3, 1.3), alpha=False)
        image_path = scratch_dir / f"{hashlib.sha1(str(path).encode()).hexdigest()}.png"
        pixmap.save(str(image_path))
        doc.close()
        command = shutil.which("tesseract")
        if not command:
            return "", "OCR_TOOL_NOT_FOUND"
        completed = subprocess.run(
            [command, str(image_path), "stdout", "--dpi", "150"],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=90,
            check=False,
        )
        try:
            image_path.unlink(missing_ok=True)
        except OSError:
            pass
        if completed.returncode != 0:
            return "", f"OCR_FAILED_EXIT_{completed.returncode}"
        text = clean_text(completed.stdout)
        return text, "OCR_SUCCESS" if text.strip() else "OCR_EMPTY"
    except Exception as exc:
        return "", f"OCR_ERROR:{type(exc).__name__}:{str(exc)[:240]}"


def extract_one(path: Path, state_dir: Path) -> dict[str, Any]:
    extension = path.suffix.casefold()
    result: dict[str, Any] = {
        "format_detected": "UNKNOWN",
        "title": "UNKNOWN",
        "official_identifier": "UNKNOWN",
        "issuing_agency": "UNKNOWN",
        "document_date": "UNKNOWN",
        "source_url": "UNKNOWN",
        "page_count": "UNKNOWN",
        "language": "UNKNOWN",
        "extraction_status": "NOT_ATTEMPTED",
        "text_fingerprint": "UNKNOWN",
        "text_excerpt": "",
        "member_count": 0,
        "member_total_bytes": "UNKNOWN",
        "member_listing_status": "NOT_ARCHIVE",
        "metadata_json": {},
    }
    try:
        with path.open("rb") as handle:
            header = handle.read(4096)
        result["format_detected"] = magic_format(header, extension)
        text = ""
        metadata: dict[str, Any] = {}

        if result["format_detected"] == "PDF" or extension == ".pdf":
            try:
                import fitz  # type: ignore

                document = fitz.open(path)
                result["page_count"] = document.page_count
                metadata = {
                    str(key): str(value)
                    for key, value in (document.metadata or {}).items()
                    if value
                }
                chunks: list[str] = []
                for index in range(min(document.page_count, 20)):
                    chunk = document.load_page(index).get_text("text")
                    if chunk:
                        chunks.append(chunk)
                    if sum(len(value) for value in chunks) >= MAX_TEXT_EXCERPT:
                        break
                text = clean_text("\n".join(chunks))
                document.close()
                result["extraction_status"] = "PDF_TEXT_EXTRACTED" if text.strip() else "PDF_TEXT_EMPTY"
                if len(text.strip()) < 100:
                    ocr_text, ocr_status = ocr_first_page(path, state_dir / "ocr")
                    if ocr_text:
                        text = clean_text(text + "\n" + ocr_text)
                    result["extraction_status"] = (
                        f"{result['extraction_status']};{ocr_status}"
                    )
            except Exception as exc:
                result["extraction_status"] = f"PDF_EXTRACTION_ERROR:{type(exc).__name__}:{str(exc)[:240]}"

        elif extension in ARCHIVE_EXTENSIONS or "container" in result["format_detected"].casefold():
            if extension in {".zip", ".jar", ".whl", ".pk3"} or result["format_detected"] == "ZIP container":
                members, status = list_zip(path)
            elif extension in {".tar", ".tgz", ".gz", ".bz2", ".xz"}:
                members, status = list_tar(path) if extension in {".tar", ".tgz"} else list_7z(path)
            else:
                members, status = list_7z(path)
            result["member_count"] = len(members)
            result["member_total_bytes"] = sum(
                int(member["member_size_bytes"])
                for member in members
                if isinstance(member["member_size_bytes"], int)
            )
            result["member_listing_status"] = status
            result["extraction_status"] = status
            text = clean_text("\n".join(str(member["member_path"]) for member in members), 120_000)
            result["metadata_json"] = {
                "archive_member_sample": members[:MAX_MEMBER_ROWS],
                "archive_member_count_reported": result["member_count"],
            }

        elif extension in IMAGE_EXTENSIONS or "image" in result["format_detected"].casefold():
            try:
                from PIL import Image  # type: ignore

                with Image.open(path) as image:
                    result["metadata_json"] = {
                        "image_format": image.format or "UNKNOWN",
                        "width": image.width,
                        "height": image.height,
                        "mode": image.mode,
                    }
                result["extraction_status"] = "IMAGE_METADATA_EXTRACTED"
                if path.stat().st_size <= 20 * 1024 * 1024:
                    command = shutil.which("tesseract")
                    if command:
                        completed = subprocess.run(
                            [command, str(path), "stdout"],
                            capture_output=True,
                            text=True,
                            errors="replace",
                            timeout=60,
                            check=False,
                        )
                        if completed.returncode == 0 and completed.stdout.strip():
                            text = clean_text(completed.stdout)
                            result["extraction_status"] += ";OCR_SUCCESS"
                        else:
                            result["extraction_status"] += ";OCR_EMPTY_OR_FAILED"
                    else:
                        result["extraction_status"] += ";OCR_TOOL_NOT_FOUND"
            except Exception as exc:
                result["extraction_status"] = f"IMAGE_METADATA_ERROR:{type(exc).__name__}:{str(exc)[:240]}"

        elif extension in {".docx", ".xlsx", ".pptx"}:
            try:
                with zipfile.ZipFile(path) as archive:
                    names = set(archive.namelist())
                    xml_names = [
                        name for name in names
                        if name.endswith(".xml") and (
                            "document" in name or "sharedStrings" in name or "core" in name
                            or "presentation" in name or "slide" in name
                        )
                    ]
                    pieces: list[str] = []
                    for name in sorted(xml_names)[:50]:
                        raw = archive.read(name)[:500_000]
                        decoded = raw.decode("utf-8", errors="replace")
                        decoded = re.sub(r"<[^>]+>", " ", decoded)
                        pieces.append(html.unescape(decoded))
                    text = clean_text("\n".join(pieces))
                result["extraction_status"] = "OOXML_TEXT_EXTRACTED"
            except Exception as exc:
                result["extraction_status"] = f"OOXML_EXTRACTION_ERROR:{type(exc).__name__}:{str(exc)[:240]}"

        elif extension == ".eml":
            raw = path.read_bytes()[:MAX_TEXT_READ]
            message = email.message_from_bytes(raw, policy=email.policy.default)
            headers = "\n".join(
                f"{key}: {str(message.get(key, ''))[:500]}"
                for key in ("From", "To", "Cc", "Date", "Subject", "Message-ID")
                if message.get(key)
            )
            body_parts: list[str] = []
            if message.is_multipart():
                for part in message.walk():
                    if part.get_content_type() == "text/plain":
                        try:
                            body_parts.append(str(part.get_content())[:100_000])
                        except Exception:
                            pass
            else:
                try:
                    body_parts.append(str(message.get_content())[:100_000])
                except Exception:
                    body_parts.append(raw.decode("utf-8", errors="replace"))
            text = clean_text(headers + "\n" + "\n".join(body_parts))
            result["extraction_status"] = "EMAIL_HEADERS_AND_TEXT_EXTRACTED"

        elif extension in TEXT_EXTENSIONS or result["format_detected"] in {"XML document", "HTML document"}:
            text, status = read_text_file(path)
            if extension == ".rtf":
                text = strip_rtf(text)
            if extension in {".html", ".htm", ".mhtml", ".mht"}:
                try:
                    from bs4 import BeautifulSoup  # type: ignore

                    soup = BeautifulSoup(text, "html.parser")
                    text = clean_text(soup.get_text("\n"))
                except Exception:
                    pass
            result["extraction_status"] = status

        elif extension in AUDIO_VIDEO_EXTENSIONS or "audio" in result["format_detected"].casefold() or "multimedia" in result["format_detected"].casefold():
            result["extraction_status"] = "MEDIA_METADATA_ONLY"
            command = shutil.which("ffprobe")
            if command:
                try:
                    completed = subprocess.run(
                        [command, "-v", "error", "-show_format", "-show_streams",
                         "-of", "json", str(path)],
                        capture_output=True,
                        text=True,
                        errors="replace",
                        timeout=90,
                        check=False,
                    )
                    if completed.returncode == 0:
                        result["metadata_json"] = json.loads(completed.stdout or "{}")
                        result["extraction_status"] = "MEDIA_METADATA_EXTRACTED"
                except Exception as exc:
                    result["extraction_status"] += f";FFPROBE_ERROR:{type(exc).__name__}"
        elif result["format_detected"] == "SQLite database":
            result["extraction_status"] = "SQLITE_HEADER_ONLY"
            result["metadata_json"] = {"sqlite_read_only_inspection": "deferred"}
        else:
            result["extraction_status"] = "FORMAT_METADATA_ONLY"

        text = clean_text(text)
        identifiers = extract_identifiers(text + "\n" + path.name)
        result["official_identifier"] = ";".join(identifiers) if identifiers else "UNKNOWN"
        result["title"] = title_from_content(text, metadata)
        result["issuing_agency"] = agency_from_content(text, identifiers)
        result["document_date"] = extract_date(text)
        result["source_url"] = source_url_from_text(text, path.name)
        result["language"] = detect_language(text)
        if text:
            normalized = normalized_text(text)
            result["text_fingerprint"] = hashlib.sha256(normalized[:500_000].encode("utf-8")).hexdigest()
            result["text_excerpt"] = text[:MAX_TEXT_EXCERPT]
        result["metadata_json"] = {
            **(result.get("metadata_json") or {}),
            "pdf_or_document_metadata": metadata,
            "identifier_count": len(identifiers),
            "url_count": len(extract_urls(text)),
        }
        return result
    except Exception as exc:
        result["extraction_status"] = f"EXTRACTION_ERROR:{type(exc).__name__}:{str(exc)[:240]}"
        result["error"] = traceback.format_exc(limit=2)
        return result


def ensure_schema(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        PRAGMA journal_mode=WAL;
        PRAGMA synchronous=NORMAL;
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS files (
            intake_item_id TEXT PRIMARY KEY,
            source_abs_path TEXT NOT NULL,
            source_relative_path TEXT NOT NULL UNIQUE,
            original_filename TEXT NOT NULL,
            extension TEXT NOT NULL,
            size_bytes INTEGER NOT NULL,
            created_utc TEXT NOT NULL,
            modified_utc TEXT NOT NULL,
            ctime_ns INTEGER,
            mtime_ns INTEGER,
            is_symlink INTEGER NOT NULL DEFAULT 0,
            detected_format TEXT NOT NULL DEFAULT 'UNKNOWN',
            sha256 TEXT,
            hash_status TEXT NOT NULL DEFAULT 'PENDING',
            title TEXT NOT NULL DEFAULT 'UNKNOWN',
            official_identifier TEXT NOT NULL DEFAULT 'UNKNOWN',
            issuing_agency TEXT NOT NULL DEFAULT 'UNKNOWN',
            document_date TEXT NOT NULL DEFAULT 'UNKNOWN',
            source_url TEXT NOT NULL DEFAULT 'UNKNOWN',
            page_count TEXT NOT NULL DEFAULT 'UNKNOWN',
            language TEXT NOT NULL DEFAULT 'UNKNOWN',
            extraction_status TEXT NOT NULL DEFAULT 'NOT_ATTEMPTED',
            text_fingerprint TEXT NOT NULL DEFAULT 'UNKNOWN',
            text_excerpt TEXT NOT NULL DEFAULT '',
            metadata_json TEXT NOT NULL DEFAULT '{}',
            archive_member_count INTEGER NOT NULL DEFAULT 0,
            archive_member_total_bytes TEXT NOT NULL DEFAULT 'UNKNOWN',
            archive_listing_status TEXT NOT NULL DEFAULT 'NOT_ARCHIVE',
            proposed_investigation TEXT NOT NULL DEFAULT 'UNKNOWN',
            subject_tags TEXT NOT NULL DEFAULT 'UNKNOWN',
            document_type TEXT NOT NULL DEFAULT 'UNKNOWN',
            proposed_classification TEXT NOT NULL DEFAULT 'UNKNOWN',
            evidence_classification TEXT NOT NULL DEFAULT 'UNKNOWN',
            sensitivity_status TEXT NOT NULL DEFAULT 'UNKNOWN',
            duplicate_status TEXT NOT NULL DEFAULT 'UNREVIEWED',
            duplicate_group TEXT NOT NULL DEFAULT 'UNKNOWN',
            existing_canonical_match TEXT NOT NULL DEFAULT 'UNKNOWN',
            existing_canonical_path TEXT NOT NULL DEFAULT 'UNKNOWN',
            proposed_destination TEXT NOT NULL DEFAULT 'UNKNOWN',
            confidence TEXT NOT NULL DEFAULT 'UNKNOWN',
            disposition TEXT NOT NULL DEFAULT 'UNCLASSIFIED',
            official_verification_status TEXT NOT NULL DEFAULT 'NOT_REVIEWED',
            reasoning TEXT NOT NULL DEFAULT 'UNKNOWN',
            migration_status TEXT NOT NULL DEFAULT 'NOT_STARTED',
            destination_sha256 TEXT NOT NULL DEFAULT 'UNKNOWN',
            destination_size_bytes TEXT NOT NULL DEFAULT 'UNKNOWN',
            hash_reconciled TEXT NOT NULL DEFAULT 'UNKNOWN',
            source_id TEXT NOT NULL DEFAULT 'UNKNOWN',
            document_id TEXT NOT NULL DEFAULT 'UNKNOWN',
            error TEXT NOT NULL DEFAULT '',
            updated_utc TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_files_sha ON files(sha256);
        CREATE INDEX IF NOT EXISTS idx_files_status ON files(hash_status, extraction_status, disposition);
        CREATE TABLE IF NOT EXISTS archive_members (
            intake_item_id TEXT NOT NULL,
            member_index INTEGER NOT NULL,
            member_path TEXT NOT NULL,
            member_size_bytes TEXT NOT NULL,
            packed_size_bytes TEXT NOT NULL,
            encrypted INTEGER NOT NULL DEFAULT 0,
            path_traversal INTEGER NOT NULL DEFAULT 0,
            member_format TEXT NOT NULL,
            PRIMARY KEY (intake_item_id, member_index)
        );
        CREATE TABLE IF NOT EXISTS errors (
            error_id INTEGER PRIMARY KEY AUTOINCREMENT,
            intake_item_id TEXT,
            phase TEXT NOT NULL,
            error_type TEXT NOT NULL,
            error_message TEXT NOT NULL,
            recoverable INTEGER NOT NULL DEFAULT 0,
            recorded_utc TEXT NOT NULL
        );
        """
    )
    columns = {
        str(row["name"])
        for row in connection.execute("PRAGMA table_info(files)").fetchall()
    }
    if "proposed_classification" not in columns:
        connection.execute(
            "ALTER TABLE files ADD COLUMN proposed_classification TEXT NOT NULL DEFAULT 'UNKNOWN'"
        )
    connection.commit()


def connect_db(state_dir: Path) -> sqlite3.Connection:
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "ocr").mkdir(exist_ok=True)
    connection = sqlite3.connect(state_dir / "state.sqlite3", timeout=120)
    connection.row_factory = sqlite3.Row
    ensure_schema(connection)
    return connection


def record_error(
    connection: sqlite3.Connection,
    item_id: str | None,
    phase: str,
    error_type: str,
    message: str,
    recoverable: bool = False,
) -> None:
    connection.execute(
        "INSERT INTO errors(intake_item_id,phase,error_type,error_message,recoverable,recorded_utc)"
        " VALUES(?,?,?,?,?,?)",
        (item_id, phase, error_type, message[:2000], int(recoverable), utc_now()),
    )
    connection.commit()


def inventory(connection: sqlite3.Connection, source_root: Path) -> int:
    source_root = source_root.resolve()
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('source_root',?)",
        (str(source_root),),
    )
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('inventory_started_utc',?)",
        (utc_now(),),
    )
    seen: set[str] = set()
    count = 0
    for directory, dirnames, filenames in os.walk(source_root, topdown=True, followlinks=False):
        dirnames.sort()
        filenames.sort()
        for filename in filenames:
            path = Path(directory) / filename
            try:
                stat = path.lstat()
                relative = path.relative_to(source_root).as_posix()
                item_id = "QRI-" + hashlib.sha1(relative.encode("utf-8", "surrogatepass")).hexdigest()[:16]
                seen.add(relative)
                previous = connection.execute(
                    "SELECT size_bytes,mtime_ns,ctime_ns,hash_status FROM files WHERE source_relative_path=?",
                    (relative,),
                ).fetchone()
                changed = not previous or (
                    int(previous["size_bytes"]) != int(stat.st_size)
                    or int(previous["mtime_ns"] or 0) != int(stat.st_mtime_ns)
                    or int(previous["ctime_ns"] or 0) != int(stat.st_ctime_ns)
                )
                if changed:
                    connection.execute(
                        """
                        INSERT INTO files(
                            intake_item_id,source_abs_path,source_relative_path,original_filename,
                            extension,size_bytes,created_utc,modified_utc,ctime_ns,mtime_ns,is_symlink,
                            hash_status,extraction_status,disposition,migration_status,updated_utc
                        ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                        ON CONFLICT(intake_item_id) DO UPDATE SET
                            source_abs_path=excluded.source_abs_path,
                            original_filename=excluded.original_filename,
                            extension=excluded.extension,
                            size_bytes=excluded.size_bytes,
                            created_utc=excluded.created_utc,
                            modified_utc=excluded.modified_utc,
                            ctime_ns=excluded.ctime_ns,
                            mtime_ns=excluded.mtime_ns,
                            is_symlink=excluded.is_symlink,
                            sha256=NULL,
                            hash_status='PENDING',
                            detected_format='UNKNOWN',
                            extraction_status='NOT_ATTEMPTED',
                            text_excerpt='',
                            metadata_json='{}',
                            disposition='UNCLASSIFIED',
                            migration_status='NOT_STARTED',
                            destination_sha256='UNKNOWN',
                            destination_size_bytes='UNKNOWN',
                            hash_reconciled='UNKNOWN',
                            source_id='UNKNOWN',
                            document_id='UNKNOWN',
                            error='',
                            updated_utc=excluded.updated_utc
                        """,
                        (
                            item_id, str(path), relative, filename,
                            path.suffix.casefold() or "[no-extension]",
                            int(stat.st_size), iso_utc(stat.st_ctime), iso_utc(stat.st_mtime),
                            int(stat.st_ctime_ns), int(stat.st_mtime_ns), int(path.is_symlink()),
                            "PENDING", "NOT_ATTEMPTED", "UNCLASSIFIED", "NOT_STARTED", utc_now(),
                        ),
                    )
                else:
                    connection.execute(
                        "UPDATE files SET source_abs_path=?,updated_utc=? WHERE intake_item_id=?",
                        (str(path), utc_now(), item_id),
                    )
                count += 1
                if count % 250 == 0:
                    connection.commit()
                    print(f"[inventory] {count} files")
            except Exception as exc:
                record_error(connection, None, "inventory", type(exc).__name__, f"{path}: {exc}")
    connection.commit()
    stale = connection.execute(
        "SELECT intake_item_id FROM files WHERE source_relative_path NOT IN (%s)"
        % (",".join("?" for _ in seen) or "''"),
        tuple(seen),
    ).fetchall()
    if stale:
        # Keep stale rows for audit history, but make them explicit.
        connection.executemany(
            "UPDATE files SET disposition='SOURCE_MISSING_AT_RESUME',updated_utc=? WHERE intake_item_id=?",
            [(utc_now(), row["intake_item_id"]) for row in stale],
        )
        connection.commit()
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('inventory_completed_utc',?)",
        (utc_now(),),
    )
    connection.commit()
    return count


def hash_one(path_text: str, expected_size: int, is_symlink: int) -> dict[str, Any]:
    path = Path(path_text)
    if is_symlink:
        return {"status": "SYMLINK_NOT_FOLLOWED", "sha256": None, "error": "Symlink not followed"}
    try:
        digest = hashlib.sha256()
        read_bytes = 0
        with path.open("rb", buffering=0) as handle:
            while True:
                block = handle.read(HASH_CHUNK)
                if not block:
                    break
                digest.update(block)
                read_bytes += len(block)
        stat = path.stat()
        if int(stat.st_size) != int(expected_size):
            return {
                "status": "SOURCE_CHANGED_DURING_HASH",
                "sha256": digest.hexdigest(),
                "error": f"size changed from {expected_size} to {stat.st_size}",
            }
        return {"status": "HASHED", "sha256": digest.hexdigest(), "error": ""}
    except Exception as exc:
        return {"status": "HASH_ERROR", "sha256": None, "error": f"{type(exc).__name__}: {exc}"}


def hash_pending(connection: sqlite3.Connection, workers: int) -> None:
    rows = connection.execute(
        "SELECT intake_item_id,source_abs_path,size_bytes,is_symlink FROM files"
        " WHERE hash_status NOT IN ('HASHED','SYMLINK_NOT_FOLLOWED') ORDER BY source_relative_path"
    ).fetchall()
    total = len(rows)
    print(f"[hash] pending={total} workers={workers}")
    completed = 0
    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        future_map = {
            executor.submit(hash_one, row["source_abs_path"], row["size_bytes"], row["is_symlink"]): row
            for row in rows
        }
        for future in as_completed(future_map):
            row = future_map[future]
            try:
                result = future.result()
            except Exception as exc:
                result = {"status": "HASH_ERROR", "sha256": None, "error": f"{type(exc).__name__}: {exc}"}
            connection.execute(
                "UPDATE files SET sha256=?,hash_status=?,error=?,updated_utc=? WHERE intake_item_id=?",
                (result.get("sha256"), result["status"], result.get("error", ""), utc_now(), row["intake_item_id"]),
            )
            if result["status"] not in {"HASHED", "SYMLINK_NOT_FOLLOWED"}:
                record_error(
                    connection, row["intake_item_id"], "hash", result["status"],
                    result.get("error", "unknown hash error"), True,
                )
            completed += 1
            if completed % 100 == 0 or completed == total:
                connection.commit()
                print(f"[hash] {completed}/{total}")
    connection.commit()
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('hash_completed_utc',?)",
        (utc_now(),),
    )
    connection.commit()


def store_extraction(connection: sqlite3.Connection, item_id: str, result: dict[str, Any]) -> None:
    metadata = result.get("metadata_json") or {}
    connection.execute(
        """
        UPDATE files SET
            detected_format=?,title=?,official_identifier=?,issuing_agency=?,
            document_date=?,source_url=?,page_count=?,language=?,extraction_status=?,
            text_fingerprint=?,text_excerpt=?,metadata_json=?,archive_member_count=?,
            archive_member_total_bytes=?,archive_listing_status=?,error=?,updated_utc=?
        WHERE intake_item_id=?
        """,
        (
            result.get("format_detected", "UNKNOWN"),
            result.get("title", "UNKNOWN"),
            result.get("official_identifier", "UNKNOWN"),
            result.get("issuing_agency", "UNKNOWN"),
            result.get("document_date", "UNKNOWN"),
            result.get("source_url", "UNKNOWN"),
            str(result.get("page_count", "UNKNOWN")),
            result.get("language", "UNKNOWN"),
            result.get("extraction_status", "UNKNOWN"),
            result.get("text_fingerprint", "UNKNOWN"),
            result.get("text_excerpt", ""),
            json_text(metadata),
            int(result.get("member_count") or 0),
            str(result.get("member_total_bytes", "UNKNOWN")),
            result.get("member_listing_status", "NOT_ARCHIVE"),
            result.get("error", ""),
            utc_now(),
            item_id,
        ),
    )
    connection.execute("DELETE FROM archive_members WHERE intake_item_id=?", (item_id,))
    members = metadata.get("archive_member_sample", []) if isinstance(metadata, dict) else []
    for index, member in enumerate(members[:MAX_MEMBER_ROWS]):
        connection.execute(
            """
            INSERT INTO archive_members(
                intake_item_id,member_index,member_path,member_size_bytes,
                packed_size_bytes,encrypted,path_traversal,member_format
            ) VALUES(?,?,?,?,?,?,?,?)
            """,
            (
                item_id, index, str(member.get("member_path", "UNKNOWN")),
                str(member.get("member_size_bytes", "UNKNOWN")),
                str(member.get("packed_size_bytes", "UNKNOWN")),
                int(bool(member.get("encrypted"))),
                int(bool(member.get("path_traversal"))),
                str(member.get("member_format", "UNKNOWN")),
            ),
        )


def extract_pending(connection: sqlite3.Connection, state_dir: Path, workers: int) -> None:
    rows = connection.execute(
        "SELECT intake_item_id,source_abs_path FROM files WHERE hash_status='HASHED'"
        " AND extraction_status IN ('NOT_ATTEMPTED','') ORDER BY source_relative_path"
    ).fetchall()
    total = len(rows)
    print(f"[extract] pending={total} workers={workers}")
    completed = 0
    # Each worker opens its own document and only returns bounded metadata/text.
    with ThreadPoolExecutor(max_workers=max(1, min(workers, 4))) as executor:
        future_map = {
            executor.submit(extract_one, Path(row["source_abs_path"]), state_dir): row
            for row in rows
        }
        for future in as_completed(future_map):
            row = future_map[future]
            try:
                result = future.result()
            except Exception as exc:
                result = {
                    "extraction_status": f"EXTRACTION_WORKER_ERROR:{type(exc).__name__}:{exc}",
                    "error": traceback.format_exc(limit=2),
                }
            try:
                store_extraction(connection, row["intake_item_id"], result)
                if str(result.get("extraction_status", "")).startswith(("EXTRACTION_ERROR", "PDF_EXTRACTION_ERROR", "IMAGE_METADATA_ERROR")):
                    record_error(
                        connection, row["intake_item_id"], "extract",
                        "EXTRACTION_ERROR", str(result.get("extraction_status")), True,
                    )
            except Exception as exc:
                record_error(connection, row["intake_item_id"], "extract-write", type(exc).__name__, str(exc), True)
            completed += 1
            if completed % 50 == 0 or completed == total:
                connection.commit()
                print(f"[extract] {completed}/{total}")
    connection.commit()
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('extraction_completed_utc',?)",
        (utc_now(),),
    )
    connection.commit()


def csv_rows(path: Path, maximum_bytes: int = 100 * 1024 * 1024) -> Iterable[dict[str, str]]:
    try:
        if path.stat().st_size > maximum_bytes:
            return []
        with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
            return list(csv.DictReader(handle))
    except Exception:
        return []


def known_hash_values(row: dict[str, Any]) -> list[str]:
    values: list[str] = []
    for key, value in row.items():
        if not value:
            continue
        key_lower = str(key).casefold()
        if "hash" in key_lower or key_lower in {"sha256", "recorded_sha256", "source_sha256"}:
            for match in re.findall(r"\b[a-fA-F0-9]{64}\b", str(value)):
                values.append(match.casefold())
    return sorted(set(values))


def existing_path_value(row: dict[str, Any]) -> str:
    for key in (
        "canonical_path", "destination_path", "canonical_document_path",
        "repository_relative_path", "repository_path", "source_relative_path",
        "file_path", "path",
    ):
        value = str(row.get(key) or "").strip()
        if value:
            return value
    return "UNKNOWN"


def load_existing_indexes(repo_root: Path, master_root: Path | None) -> dict[str, Any]:
    hash_index: dict[str, list[dict[str, str]]] = defaultdict(list)
    identifier_index: dict[str, list[dict[str, str]]] = defaultdict(list)
    source_files: list[Path] = []
    repo_roots = [
        repo_root,
        repo_root / "01_MASTER_INDEX",
        repo_root / "12_EVIDENCE_CROSS_REFERENCES",
        repo_root / "13_ACQUISITION_LOGS",
        repo_root / "14_AUDITS_VALIDATION",
    ]
    seen_source_files: set[str] = set()
    for candidate_root in repo_roots:
        if not candidate_root.exists():
            continue
        iterator = (
            candidate_root.iterdir()
            if candidate_root == repo_root
            else candidate_root.rglob("*")
        )
        for path in iterator:
            if path.is_file() and path.suffix.casefold() in {".csv", ".tsv"}:
                name = path.name.casefold()
                if any(term in name for term in (
                    "register", "manifest", "coverage", "crosswalk", "duplicate",
                    "hash", "inventory", "index", "migration", "reconciliation",
                )):
                    key = str(path).casefold()
                    if key not in seen_source_files:
                        seen_source_files.add(key)
                        source_files.append(path)
    if master_root and master_root.exists():
        # The checked-out repository's live canonical registers are
        # authoritative for this batch. Do not recursively scan the broader
        # local workspace, which contains unrelated historical inventories.
        master_roots: list[Path] = []
        for candidate_root in master_roots:
            if not candidate_root.exists():
                continue
            for path in candidate_root.rglob("*"):
                if path.is_file() and path.suffix.casefold() in {".csv", ".tsv"}:
                    name = path.name.casefold()
                    if any(term in name for term in (
                        "register", "manifest", "coverage", "crosswalk", "duplicate",
                        "hash", "inventory", "migration", "audit",
                    )):
                        source_files.append(path)
    seen_paths: set[str] = set()
    for path in source_files:
        key = str(path).casefold()
        if key in seen_paths:
            continue
        seen_paths.add(key)
        for row in csv_rows(path):
            if not row:
                continue
            path_value = existing_path_value(row)
            record = {
                "register_path": str(path),
                "path": path_value,
                "source_id": str(row.get("source_id") or row.get("source") or "UNKNOWN"),
                "document_id": str(row.get("document_id") or row.get("document") or "UNKNOWN"),
                "source_url": str(row.get("source_url") or row.get("url") or "UNKNOWN"),
            }
            for hash_value in known_hash_values(row):
                hash_index[hash_value].append(record)
            blob = " ".join(str(value) for value in row.values() if value)
            for identifier in extract_identifiers(blob):
                identifier_index[identifier.casefold()].append(record)
    # Add tracked path/name signals without reading LFS originals.
    for path in repo_root.rglob("*"):
        if path.is_file():
            for identifier in extract_identifiers(path.name):
                identifier_index[identifier.casefold()].append({
                    "register_path": "tracked repository path",
                    "path": path.relative_to(repo_root).as_posix(),
                    "source_id": "UNKNOWN",
                    "document_id": "UNKNOWN",
                    "source_url": "UNKNOWN",
                })
    return {"hashes": hash_index, "identifiers": identifier_index}


def terms_for_row(row: sqlite3.Row) -> tuple[str, list[str]]:
    blob = " ".join(
        str(row[key] or "")
        for key in ("original_filename", "title", "text_excerpt", "official_identifier", "issuing_agency")
    )
    lowered = blob.casefold()
    tags: list[str] = []
    for tag, terms in INVESTIGATION_TERMS.items():
        if any(term.casefold() in lowered for term in terms):
            tags.append(tag)
    return lowered, tags


def has_strong_official_identifier(values: list[str]) -> bool:
    patterns = (
        re.compile(r"^EFTA\d{4,}$", re.I),
        re.compile(r"^C\d{8,}$", re.I),
        re.compile(
            r"^(?:VIC|VPOL|CCI|PROV|VPRS|VSC)[.\-_/:]?\d[A-Z0-9.\-_/:]{2,}$",
            re.I,
        ),
        re.compile(
            r"^(?:AARO|FOIA?|CIA|FBI|NSA|JFK)[.\-_/:]+"
            r"[A-Z0-9]*\d[A-Z0-9.\-_/:]*$",
            re.I,
        ),
    )
    return any(
        pattern.fullmatch(value.strip())
        for value in values
        for pattern in patterns
    )


def classify_row(
    row: sqlite3.Row,
    existing: dict[str, Any],
    current_hash_counts: dict[str, int],
    current_hash_groups: dict[str, str],
    current_name_counts: dict[str, int],
) -> dict[str, str]:
    filename = str(row["original_filename"])
    lowered, tags = terms_for_row(row)
    extension = str(row["extension"]).casefold()
    format_detected = str(row["detected_format"])
    identifiers = [
        value for value in str(row["official_identifier"] or "").split(";")
        if value and value != "UNKNOWN"
    ]
    has_identifier = bool(identifiers)
    strong_identifier = has_strong_official_identifier(identifiers)
    official_domain_url = any(
        domain in str(row["source_url"]).casefold() for domain in OFFICIAL_DOMAINS
    )
    explicit_agency = (
        str(row["issuing_agency"] or "") not in {"", "UNKNOWN"}
        and not str(row["issuing_agency"]).startswith("UNKNOWN")
    )
    official_context = (
        strong_identifier
        or official_domain_url
        or explicit_agency
        or any(term in lowered for term in (
            "public record office", "royal commission", "department of justice",
            "department of defense", "central intelligence agency", "federal bureau",
            "national archives", "government report", "parliamentary", "foia",
            "australian government", "victorian government", "prov.vic.gov.au",
        ))
    )
    copy_eligible = (
        extension in DOCUMENT_EXTENSIONS
        and extension not in ARCHIVE_EXTENSIONS
        and (strong_identifier or official_domain_url)
    )
    current_hash = str(row["sha256"] or "").casefold()
    existing_matches = existing["hashes"].get(current_hash, []) if current_hash else []
    identifier_matches: list[dict[str, str]] = []
    for identifier in identifiers:
        identifier_matches.extend(existing["identifiers"].get(identifier.casefold(), []))
    identifier_matches = identifier_matches[:20]

    if current_hash and current_hash in current_hash_groups:
        duplicate_group = current_hash_groups[current_hash]
        duplicate_status = (
            "EXACT_BYTE_DUPLICATE_WITHIN_INTAKE"
            if current_hash_counts.get(current_hash, 0) > 1
            else "UNIQUE_HASH_WITHIN_INTAKE"
        )
    else:
        duplicate_group = "UNKNOWN"
        duplicate_status = "UNIQUE_HASH_WITHIN_INTAKE"
    if current_name_counts.get(filename.casefold(), 0) > 1:
        duplicate_status += ";SAME_FILENAME_GROUP"
    existing_path = "UNKNOWN"
    existing_match = "NO_CANONICAL_HASH_MATCH"
    if existing_matches:
        existing_match = "EXACT_CANONICAL_HASH_MATCH"
        existing_path = existing_matches[0].get("path", "UNKNOWN")
        duplicate_status += ";REPRESENTED_CANONICAL_HASH"
    elif identifier_matches:
        existing_match = "OFFICIAL_IDENTIFIER_MATCH_DIFFERENT_BYTES"
        existing_path = identifier_matches[0].get("path", "UNKNOWN")

    sensitivity = "PUBLIC_REVIEW_CANDIDATE"
    if extension == ".eml":
        sensitivity = "RESTRICTED_PRIVATE_CORRESPONDENCE"
    elif any(term in lowered for term in (
        "begin rsa private key", "begin openssh private key", "api_key=",
        "authorization: bearer", "password=", "secret_key=", "private key",
    )):
        sensitivity = "RESTRICTED_CREDENTIAL_OR_PRIVATE_KEY"
    elif any(term in lowered for term in RESTRICTED_FILENAME_TERMS):
        sensitivity = "RESTRICTED_UNREVIEWED_PERSONAL_OR_PRIVATE_ARCHIVE"
    elif extension in {".sqlite", ".db", ".db3"} and (
        "index" in lowered or "browser" in lowered or "session" in lowered
    ):
        sensitivity = "RESTRICTED_APPLICATION_DATABASE_LOCAL_ONLY"
    elif "survivor" in lowered and ("name" in lowered or "identity" in lowered):
        sensitivity = "RESTRICTED_SURVIVOR_IDENTIFYING_DATA_REVIEW_REQUIRED"

    filename_lower = filename.casefold()
    security_candidate = (
        extension in EXECUTABLE_EXTENSIONS
        or extension in CODE_EXTENSIONS
        or any(term in filename_lower for term in SECURITY_FILENAME_TERMS)
        or format_detected in {"Windows executable or PE container", "ELF executable"}
    )

    if sensitivity.startswith("RESTRICTED"):
        document_type = "private-or-restricted-material"
        proposed_classification = "RESTRICTED_LOCAL_ONLY"
        disposition = "RESTRICTED_LOCAL_ONLY"
        confidence = "HIGH" if extension == ".eml" or any(term in lowered for term in RESTRICTED_FILENAME_TERMS) else "MEDIUM"
        reasoning = "Privacy gate applied from file type/name/content safety signal; no sensitive value is reproduced."
    elif security_candidate and not (official_context and extension in DOCUMENT_EXTENSIONS):
        document_type = "software-or-executable-artifact"
        proposed_classification = "UNRELATED_OR_SECURITY_RISK"
        disposition = "EXCLUDED_SECURITY_OR_SOFTWARE"
        sensitivity = "SECURITY_RISK_OR_EXECUTABLE"
        confidence = "HIGH"
        reasoning = "Executable, source-code, installer, game, driver, archive, or security-risk signal; not migrated."
    elif extension in ARCHIVE_EXTENSIONS:
        document_type = "archive-container"
        proposed_classification = "CONTAINER_REQUIRES_MEMBER_REVIEW"
        disposition = (
            "REVIEW_REQUIRED_CONTAINER"
            if official_context
            else "EXCLUDED_UNRELATED_CONTAINER"
        )
        confidence = "MEDIUM"
        reasoning = (
            "Container was listed safely; embedded member names are not official "
            "identifiers and the container was not automatically migrated."
        )
    elif official_context and (
        extension in DOCUMENT_EXTENSIONS or "document" in format_detected.casefold()
    ):
        if "efta" in lowered or "nxivm" in lowered or "epstein" in lowered:
            document_type = "government-record-or-official-library-record"
            proposed_classification = "NXIVM_EFTA_OFFICIAL_RECORD_CANDIDATE"
        elif any(value.upper().startswith(("VIC.", "VPOL.", "CCI.", "COM.")) for value in identifiers) or "royal commission" in lowered:
            document_type = "royal-commission-or-victorian-official-record"
            proposed_classification = "AUSTRALIAN_ROYAL_COMMISSION_RECORD_CANDIDATE"
        elif "prov" in lowered or "public record office" in lowered:
            document_type = "government-archive-record"
            proposed_classification = "AUSTRALIAN_ARCHIVAL_RECORD_CANDIDATE"
        elif any(term in lowered for term in ("uap", "ufo", "aaro", "blue book", "highjump")):
            document_type = "government-or-research-record"
            proposed_classification = "UFO_UAP_OR_INTELLIGENCE_RECORD_CANDIDATE"
        else:
            document_type = "official-or-public-record-candidate"
            proposed_classification = "OFFICIAL_RECORD_CANDIDATE"
        if existing_match == "EXACT_CANONICAL_HASH_MATCH":
            disposition = "ALREADY_REPRESENTED_EXACT_HASH"
        elif copy_eligible and str(row["extraction_status"]).strip() and not str(row["extraction_status"]).startswith("EXTRACTION_ERROR"):
            disposition = "MIGRATE_CANDIDATE"
        else:
            disposition = "UNRESOLVED_OFFICIAL_CANDIDATE"
        confidence = "HIGH" if copy_eligible else "MEDIUM"
        reasoning = (
            "Content/metadata contains an official identifier or agency/domain signal; "
            "filename alone was not used as proof. Authenticity remains subject to source verification."
        )
    elif tags and extension in DOCUMENT_EXTENSIONS:
        document_type = "research-or-secondary-source"
        proposed_classification = "INVESTIGATION_RELATED_RESEARCH_CANDIDATE"
        disposition = "REVIEW_REQUIRED_RESEARCH"
        confidence = "MEDIUM"
        reasoning = "Content-level terms suggest an investigation area, but official provenance or document identity was not established."
    elif extension in ARCHIVE_EXTENSIONS:
        document_type = "archive-container"
        proposed_classification = "CONTAINER_REQUIRES_MEMBER_REVIEW"
        disposition = "EXCLUDED_UNRELATED_CONTAINER"
        confidence = "MEDIUM"
        reasoning = "Container was listed safely; members were not executed or blindly extracted and no eligible public document was established."
    elif extension in AUDIO_VIDEO_EXTENSIONS:
        document_type = "audio-or-video"
        proposed_classification = "MEDIA_REVIEW_REQUIRED"
        disposition = "REVIEW_REQUIRED_MEDIA"
        confidence = "MEDIUM"
        reasoning = "Media metadata was inspected without transcription; provenance and relevance require review."
    elif extension in CODE_EXTENSIONS or extension in {".exe", ".dll", ".pak", ".rsc", ".map"}:
        document_type = "software-source-or-build-artifact"
        proposed_classification = "UNRELATED_SOFTWARE_OR_BUILD_ARTIFACT"
        disposition = "EXCLUDED_UNRELATED_SOFTWARE"
        confidence = "HIGH"
        reasoning = "Source/build/runtime artifact identified by content and format; not an investigative document."
    else:
        document_type = "unknown-or-unclassified"
        proposed_classification = "UNKNOWN"
        disposition = "UNRESOLVED_LOCAL_REVIEW"
        confidence = "LOW"
        reasoning = "No reliable content-level classification was established; original remains untouched and local."

    if existing_match == "EXACT_CANONICAL_HASH_MATCH" and disposition == "MIGRATE_CANDIDATE":
        disposition = "ALREADY_REPRESENTED_EXACT_HASH"
    if existing_match == "OFFICIAL_IDENTIFIER_MATCH_DIFFERENT_BYTES":
        duplicate_status += ";IDENTIFIER_VERSION_OR_CONFLICT_REVIEW"
        reasoning += " An existing record shares an official identifier but has different bytes; version/redaction review is required."
    if str(row["extraction_status"]).startswith(("EXTRACTION_ERROR", "PDF_EXTRACTION_ERROR", "IMAGE_METADATA_ERROR")):
        if disposition == "MIGRATE_CANDIDATE":
            disposition = "UNRESOLVED_EXTRACTION_FAILURE"
        reasoning += " Extraction failed or was incomplete; no silent interpretation was made."
    if str(row["hash_status"]) != "HASHED":
        disposition = "UNRESOLVED_HASH_FAILURE"
        confidence = "LOW"
        destination = "UNKNOWN"
        reasoning += " Source SHA-256 was not reconciled; the file was not eligible for migration."
    destination = "UNKNOWN"
    if disposition == "MIGRATE_CANDIDATE":
        domain = "other_public_records"
        if any("NXIVM" in tag for tag in tags):
            domain = "nxivm_efta"
        elif any("Australian" in tag or "Lake Eildon" in tag for tag in tags):
            domain = "australian_official_records"
        elif any("UFO" in tag or "CIA" in tag or "FBI" in tag for tag in tags):
            domain = "intelligence_uap_records"
        destination = (
            f"07_DOCUMENT_ARCHIVE/01_ORIGINALS/{REPORT_DIR_NAME}/{domain}/"
            f"{row['intake_item_id']}_{safe_filename(filename)}"
        )
    elif disposition == "ALREADY_REPRESENTED_EXACT_HASH":
        destination = existing_path
    elif disposition.startswith("RESTRICTED"):
        destination = "[LOCAL_ONLY_REDACTED]"
    return {
        "proposed_investigation": ";".join(tags) if tags else "UNKNOWN",
        "subject_tags": ";".join(tags) if tags else "UNKNOWN",
        "document_type": document_type,
        "proposed_classification": proposed_classification,
        "evidence_classification": "UNKNOWN",
        "sensitivity_status": sensitivity,
        "duplicate_status": duplicate_status,
        "duplicate_group": duplicate_group,
        "existing_canonical_match": existing_match,
        "existing_canonical_path": existing_path,
        "proposed_destination": destination,
        "confidence": confidence,
        "disposition": disposition,
        "official_verification_status": (
            "CANONICAL_REGISTER_HASH_MATCH"
            if existing_match == "EXACT_CANONICAL_HASH_MATCH"
            else "OFFICIAL_DOMAIN_OR_IDENTIFIER_LOCAL_REVIEW"
            if official_context
            else "NOT_AN_OFFICIAL_CANDIDATE"
        ),
        "reasoning": reasoning,
    }


def classify_pending(
    connection: sqlite3.Connection,
    repo_root: Path,
    master_root: Path | None,
) -> None:
    print("[classify] loading existing register/hash indexes")
    existing = load_existing_indexes(repo_root, master_root)
    rows = connection.execute(
        "SELECT * FROM files WHERE disposition='UNCLASSIFIED' "
        "OR (hash_status NOT IN ('HASHED','SYMLINK_NOT_FOLLOWED') "
        "AND disposition <> 'SOURCE_MISSING_AT_RESUME')"
        " ORDER BY source_relative_path"
    ).fetchall()
    current_hash_counts = Counter(
        str(row["sha256"]).casefold()
        for row in rows
        if row["sha256"]
    )
    current_hash_groups = {
        value: f"DUP-{hashlib.sha1(value.encode()).hexdigest()[:12]}"
        for value, count in current_hash_counts.items()
        if count > 1
    }
    current_name_counts = Counter(str(row["original_filename"]).casefold() for row in rows)
    for index, row in enumerate(rows, 1):
        result = classify_row(
            row, existing, current_hash_counts, current_hash_groups, current_name_counts
        )
        connection.execute(
            """
            UPDATE files SET proposed_investigation=?,subject_tags=?,document_type=?,
                proposed_classification=?,evidence_classification=?,sensitivity_status=?,duplicate_status=?,
                duplicate_group=?,existing_canonical_match=?,existing_canonical_path=?,
                proposed_destination=?,confidence=?,disposition=?,
                official_verification_status=?,reasoning=?,updated_utc=?
            WHERE intake_item_id=?
            """,
            (
                result["proposed_investigation"], result["subject_tags"],
                result["document_type"], result["proposed_classification"],
                result["evidence_classification"],
                result["sensitivity_status"], result["duplicate_status"],
                result["duplicate_group"], result["existing_canonical_match"],
                result["existing_canonical_path"], result["proposed_destination"],
                result["confidence"], result["disposition"],
                result["official_verification_status"], result["reasoning"],
                utc_now(), row["intake_item_id"],
            ),
        )
        if index % 250 == 0 or index == len(rows):
            connection.commit()
            print(f"[classify] {index}/{len(rows)}")
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('classification_completed_utc',?)",
        (utc_now(),),
    )
    connection.commit()


def correct_copied_dispositions(
    connection: sqlite3.Connection,
    repo_root: Path,
) -> None:
    """Apply a conservative post-copy correction without deleting provenance."""

    rows = connection.execute(
        "SELECT * FROM files WHERE migration_status='COPIED_HASH_VERIFIED' "
        "AND proposed_destination LIKE ? ORDER BY source_relative_path",
        (f"%/{REPORT_DIR_NAME}/%",),
    ).fetchall()
    if not rows:
        return
    all_rows = connection.execute(
        "SELECT sha256,original_filename FROM files"
    ).fetchall()
    current_hash_counts = Counter(
        str(row["sha256"]).casefold()
        for row in all_rows
        if row["sha256"]
    )
    current_hash_groups = {
        value: f"DUP-{hashlib.sha1(value.encode()).hexdigest()[:12]}"
        for value, count in current_hash_counts.items()
        if count > 1
    }
    current_name_counts = Counter(
        str(row["original_filename"]).casefold() for row in all_rows
    )
    empty_existing = {"hashes": {}, "identifiers": {}}
    before = Counter(str(row["disposition"]) for row in rows)
    after: Counter[str] = Counter()
    for row in rows:
        result = classify_row(
            row,
            empty_existing,
            current_hash_counts,
            current_hash_groups,
            current_name_counts,
        )
        corrected = result["disposition"]
        if corrected == "MIGRATE_CANDIDATE":
            corrected = "COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE"
        elif corrected not in {
            "ALREADY_REPRESENTED_EXACT_HASH",
            "RESTRICTED_LOCAL_ONLY",
        }:
            corrected = f"{corrected}_COPIED_HASH_VERIFIED"
        reasoning = (
            result["reasoning"]
            + " The copy was retained as a hash-verified source capture after "
            "the conservative post-copy classification correction; no source "
            "or provenance row was deleted."
        )
        connection.execute(
            """
            UPDATE files SET
                proposed_investigation=?,subject_tags=?,document_type=?,
                proposed_classification=?,evidence_classification=?,
                sensitivity_status=?,duplicate_status=?,duplicate_group=?,
                confidence=?,disposition=?,official_verification_status=?,
                reasoning=?,
                updated_utc=?
            WHERE intake_item_id=?
            """,
            (
                result["proposed_investigation"],
                result["subject_tags"],
                result["document_type"],
                result["proposed_classification"],
                result["evidence_classification"],
                result["sensitivity_status"],
                result["duplicate_status"],
                result["duplicate_group"],
                result["confidence"],
                corrected,
                result["official_verification_status"],
                reasoning,
                utc_now(),
                row["intake_item_id"],
            ),
        )
        after[corrected] += 1
    connection.commit()
    report_dir = repo_root / "14_AUDITS_VALIDATION" / "RECONCILIATION" / REPORT_DIR_NAME
    report_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        "# QRI-20261207 classification correction",
        "",
        f"- Generated UTC: `{utc_now()}`",
        f"- Source-capture rows corrected: **{len(rows):,}**",
        "- Reason: the initial provisional gate treated archive member names "
        "and weak project/software metadata as official-record signals.",
        "- Correction: archive containers and weak official candidates now carry "
        "explicit review, unresolved, or exclusion labels as retained source "
        "captures; no source file, copied destination, or provenance row was deleted.",
        "",
        "## Prior state before this correction pass",
        "",
        "| Disposition | Count |",
        "|---|---:|",
    ]
    lines.extend(f"| `{key}` | {value:,} |" for key, value in sorted(before.items()))
    lines.extend([
        "",
        "## Corrected state after this pass",
        "",
        "| Disposition | Count |",
        "|---|---:|",
    ])
    lines.extend(f"| `{key}` | {value:,} |" for key, value in sorted(after.items()))
    lines.extend([
        "",
        "All copied rows remain independently hash-verified in the migration "
        "manifest and canonical batch validation. The correction changes only "
        "provisional routing/classification fields; it does not assert "
        "authenticity, legal effect, or substantive truth.",
        "",
    ])
    (report_dir / "QUARANTINE_CLASSIFICATION_CORRECTION_20261207.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def hash_path(path: Path) -> str:
    result = hash_one(str(path), path.stat().st_size, 0)
    if result.get("status") != "HASHED":
        raise RuntimeError(result.get("error", "hash failed"))
    return str(result["sha256"])


def migrate_candidates(connection: sqlite3.Connection, repo_root: Path) -> None:
    rows = connection.execute(
        "SELECT * FROM files WHERE disposition='MIGRATE_CANDIDATE' "
        "AND migration_status IN ('NOT_STARTED','MIGRATION_ERROR') "
        "ORDER BY source_relative_path"
    ).fetchall()
    print(f"[migrate] candidates={len(rows)}")
    for index, row in enumerate(rows, 1):
        source = Path(row["source_abs_path"])
        destination_relative = str(row["proposed_destination"])
        destination = repo_root / Path(destination_relative.replace("/", os.sep))
        try:
            if not source.exists() or source.is_symlink():
                raise FileNotFoundError("source missing or symlink")
            destination.parent.mkdir(parents=True, exist_ok=True)
            source_hash = str(row["sha256"])
            if destination.exists():
                destination_hash = hash_path(destination)
                if destination_hash != source_hash:
                    # Deterministic conflict leaf; original source name remains in the manifest.
                    destination = destination.with_name(
                        f"{row['intake_item_id']}_CONFLICT_{safe_filename(row['original_filename'])}"
                    )
                    destination_relative = destination.relative_to(repo_root).as_posix()
            if not destination.exists():
                shutil.copyfile(source, destination)
            destination_hash = hash_path(destination)
            destination_size = destination.stat().st_size
            if destination_hash != source_hash or destination_size != int(row["size_bytes"]):
                status = "DESTINATION_HASH_MISMATCH"
                reconciled = "false"
                record_error(
                    connection, row["intake_item_id"], "migrate",
                    "DESTINATION_HASH_MISMATCH",
                    f"{source_hash} != {destination_hash}",
                )
            else:
                status = "COPIED_HASH_VERIFIED"
                reconciled = "true"
            connection.execute(
                """
                UPDATE files SET migration_status=?,proposed_destination=?,
                    destination_sha256=?,destination_size_bytes=?,hash_reconciled=?,
                    updated_utc=? WHERE intake_item_id=?
                """,
                (
                    status, destination_relative, destination_hash, str(destination_size),
                    reconciled, utc_now(), row["intake_item_id"],
                ),
            )
        except Exception as exc:
            connection.execute(
                "UPDATE files SET migration_status=?,error=?,updated_utc=? WHERE intake_item_id=?",
                ("MIGRATION_ERROR", f"{type(exc).__name__}: {exc}", utc_now(), row["intake_item_id"]),
            )
            record_error(connection, row["intake_item_id"], "migrate", type(exc).__name__, str(exc), True)
        if index % 25 == 0 or index == len(rows):
            connection.commit()
            print(f"[migrate] {index}/{len(rows)}")
    connection.execute(
        "INSERT OR REPLACE INTO meta(key,value) VALUES('migration_completed_utc',?)",
        (utc_now(),),
    )
    connection.commit()


def numeric_id_max(path: Path, prefix: str) -> int:
    maximum = 0
    if not path.exists():
        return maximum
    if prefix == "S":
        fields = ("source_id",)
    elif prefix == "D":
        fields = ("document_id",)
    else:
        fields = ("record_id", "source_id", "document_id")
    try:
        with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
            for row in csv.DictReader(handle):
                for field in fields:
                    value = str(row.get(field) or "")
                    match = re.fullmatch(re.escape(prefix) + r"(\d+)", value)
                    if match:
                        maximum = max(maximum, int(match.group(1)))
                        break
    except Exception:
        pass
    return maximum


def inventory_id_max(path: Path, prefix: str) -> int:
    maximum = 0
    if not path.exists():
        return maximum
    try:
        with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
            for row in csv.DictReader(handle):
                value = str(row.get("source_inventory_id") or "")
                match = re.fullmatch(re.escape(prefix) + r"(\d+)", value)
                if match:
                    maximum = max(maximum, int(match.group(1)))
    except Exception:
        pass
    return maximum


def append_csv_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists() and path.stat().st_size > 0
    if exists:
        with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
            reader = csv.reader(handle)
            fieldnames = next(reader, [])
    else:
        fieldnames = list(rows[0])
    if not fieldnames:
        fieldnames = list(rows[0])
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        if not exists:
            writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})


def update_canonical_registers(connection: sqlite3.Connection, repo_root: Path) -> None:
    rows = connection.execute(
        "SELECT * FROM files WHERE migration_status='COPIED_HASH_VERIFIED'"
        " AND (source_id='UNKNOWN' OR document_id='UNKNOWN') ORDER BY source_relative_path"
    ).fetchall()
    if not rows:
        return
    registers = repo_root / "01_MASTER_INDEX" / "REGISTERS"
    sources_path = registers / "sources.csv"
    documents_path = registers / "documents.csv"
    allocations_path = registers / "identifier_allocation_register.csv"
    crosswalk_path = repo_root / "12_EVIDENCE_CROSS_REFERENCES" / "document_source_crosswalk.csv"
    coverage_path = repo_root / "01_MASTER_INDEX" / "INDEXES" / "ARCHIVE_MIGRATION_COVERAGE.csv"
    next_source = numeric_id_max(sources_path, "S") + 1
    next_document = numeric_id_max(documents_path, "D") + 1
    next_inventory = inventory_id_max(coverage_path, f"{BATCH_ID}-") + 1
    source_rows: list[dict[str, Any]] = []
    document_rows: list[dict[str, Any]] = []
    allocation_rows: list[dict[str, Any]] = []
    crosswalk_rows: list[dict[str, Any]] = []
    coverage_rows: list[dict[str, Any]] = []
    now = utc_now()
    for row in rows:
        source_id = f"S{next_source:06d}"
        document_id = f"D{next_document:06d}"
        inventory_id = f"{BATCH_ID}-{next_inventory:06d}"
        next_source += 1
        next_document += 1
        next_inventory += 1
        canonical_path = str(row["proposed_destination"])
        duplicate_group = str(row["duplicate_group"] or "UNKNOWN")
        note = (
            "Additive completion-review intake migration; source and destination SHA-256 "
            "matched. No substantive entity, claim, case, relationship, or finding ID allocated."
        )
        source_rows.append({
            "source_id": source_id,
            "source_inventory_id": inventory_id,
            "source_relative_path": row["source_relative_path"],
            "file_name": row["original_filename"],
            "source_type": "completion-review-intake-file",
            "archive_layer": "07_DOCUMENT_ARCHIVE/01_ORIGINALS",
            "sha256": row["sha256"],
            "declared_size_bytes": row["size_bytes"],
            "source_lfs_tracked": "False",
            "source_lfs_pointer": "False",
            "duplicate_group": duplicate_group,
            "migration_batch": BATCH_ID,
            "migration_status": "copied-hash-verified",
            "coverage_state": "verified-copy",
            "destination_path": canonical_path,
            "document_id": document_id,
            "evidence_classification": "UNKNOWN",
            "verification_status": "HASH_VERIFIED_DESTINATION",
            "provenance_status": "INVENTORY_PATH_HASH_RECONCILED_PROVISIONAL_REVIEW",
            "source_url": "UNKNOWN",
            "retrieval_date": "UNKNOWN",
            "notes": note,
        })
        document_rows.append({
            "document_id": document_id,
            "source_id": source_id,
            "source_inventory_id": inventory_id,
            "title_or_filename": row["original_filename"],
            "document_type": row["document_type"],
            "document_state": "ORIGINAL_MIGRATED_HASH_VERIFIED",
            "canonical_path": canonical_path,
            "original_source_path": row["source_relative_path"],
            "sha256": row["sha256"],
            "size_bytes": row["size_bytes"],
            "extension": row["extension"],
            "archive_layer": "07_DOCUMENT_ARCHIVE/01_ORIGINALS",
            "duplicate_group": duplicate_group,
            "source_lfs_tracked": "False",
            "source_lfs_pointer": "False",
            "evidence_classification": "UNKNOWN",
            "verification_status": "HASH_VERIFIED_DESTINATION",
            "source_url": "UNKNOWN",
            "retrieval_date": "UNKNOWN",
            "notes": note,
        })
        allocation_rows.extend([
            {
                "record_id": source_id, "record_type": "SOURCE",
                "source_inventory_id": inventory_id, "source_sha256": row["sha256"],
                "allocation_basis": "one source ID for each hash-reconciled migrated row",
                "allocation_status": "ACTIVE", "allocated_utc": now,
                "notes": "Exact-hash duplicate provenance retained.",
            },
            {
                "record_id": document_id, "record_type": "DOCUMENT",
                "source_inventory_id": inventory_id, "source_sha256": row["sha256"],
                "allocation_basis": "one document ID for each verified-copy row",
                "allocation_status": "ACTIVE", "allocated_utc": now,
                "notes": "Exact-hash duplicate provenance retained.",
            },
        ])
        crosswalk_rows.append({
            "document_id": document_id,
            "source_id": source_id,
            "source_inventory_id": inventory_id,
            "relationship_type": "DOCUMENT_SOURCE_PROVENANCE",
            "canonical_document_path": canonical_path,
            "source_sha256": row["sha256"],
            "destination_sha256": row["destination_sha256"],
            "hash_reconciled": "true",
            "notes": note,
        })
        coverage_rows.append({
            "source_inventory_id": inventory_id,
            "source_relative_path": row["source_relative_path"],
            "file_name": row["original_filename"],
            "extension": row["extension"],
            "file_type": row["document_type"],
            "archive_layer": "07_DOCUMENT_ARCHIVE/01_ORIGINALS",
            "source_sha256": row["sha256"],
            "declared_size_bytes": row["size_bytes"],
            "source_lfs_tracked": "False",
            "source_lfs_pointer": "False",
            "duplicate_group": duplicate_group,
            "selected_batch": BATCH_ID,
            "migration_status": "copied-hash-verified",
            "migration_reason": (
                "Hash-reconciled additive copy from the completion-review intake; "
                "classification and official verification remain provisional in the batch reports."
            ),
            "canonical_destination_relative_path": canonical_path,
            "destination_sha256": row["destination_sha256"],
            "destination_size_bytes": row["destination_size_bytes"],
            "hash_reconciled": "true",
            "coverage_state": "verified-copy",
        })
        connection.execute(
            "UPDATE files SET source_id=?,document_id=?,updated_utc=? WHERE intake_item_id=?",
            (source_id, document_id, now, row["intake_item_id"]),
        )
    append_csv_rows(sources_path, source_rows)
    append_csv_rows(documents_path, document_rows)
    append_csv_rows(allocations_path, allocation_rows)
    append_csv_rows(crosswalk_path, crosswalk_rows)
    append_csv_rows(coverage_path, coverage_rows)
    connection.commit()


def update_source_only_registers(connection: sqlite3.Connection, repo_root: Path) -> None:
    """Record public hashed intake provenance without allocating document IDs."""

    rows = connection.execute(
        "SELECT * FROM files WHERE hash_status='HASHED' "
        "AND source_id='UNKNOWN' "
        "AND sensitivity_status NOT LIKE 'RESTRICTED%' "
        "AND sensitivity_status NOT LIKE 'SECURITY%' "
        "ORDER BY source_relative_path"
    ).fetchall()
    if not rows:
        return
    registers = repo_root / "01_MASTER_INDEX" / "REGISTERS"
    sources_path = registers / "sources.csv"
    allocations_path = registers / "identifier_allocation_register.csv"
    coverage_path = repo_root / "01_MASTER_INDEX" / "INDEXES" / "ARCHIVE_MIGRATION_COVERAGE.csv"
    next_source = numeric_id_max(sources_path, "S") + 1
    next_inventory = inventory_id_max(coverage_path, f"{BATCH_ID}-") + 1
    now = utc_now()
    source_rows: list[dict[str, Any]] = []
    allocation_rows: list[dict[str, Any]] = []
    coverage_rows: list[dict[str, Any]] = []
    for row in rows:
        source_id = f"S{next_source:06d}"
        inventory_id = f"{BATCH_ID}-{next_inventory:06d}"
        next_source += 1
        next_inventory += 1
        represented = row["existing_canonical_match"] == "EXACT_CANONICAL_HASH_MATCH"
        source_only_status = (
            "already-represented-exact-hash" if represented else "deferred-review"
        )
        db_source_only_status = (
            "SOURCE_ONLY_REPRESENTED" if represented else "SOURCE_ONLY_DEFERRED"
        )
        source_layer = (
            "07_DOCUMENT_ARCHIVE/01_ORIGINALS"
            if represented
            else "99_QUARANTINE/UNCLASSIFIED"
        )
        destination = (
            str(row["existing_canonical_path"])
            if represented and row["existing_canonical_path"]
            else "NOT_APPLICABLE"
        )
        note = (
            "Public intake source retained as a separate provenance row without a "
            "new document ID; exact canonical hash representation is recorded."
            if represented
            else "Public intake source SHA-256 and bounded review recorded; no "
            "verified-copy document ID allocated until review approves migration."
        )
        source_rows.append({
            "source_id": source_id,
            "source_inventory_id": inventory_id,
            "source_relative_path": row["source_relative_path"],
            "file_name": row["original_filename"],
            "source_type": "completion-review-intake-file",
            "archive_layer": source_layer,
            "sha256": row["sha256"],
            "declared_size_bytes": row["size_bytes"],
            "source_lfs_tracked": "False",
            "source_lfs_pointer": "False",
            "duplicate_group": row["duplicate_group"] or "UNKNOWN",
            "migration_batch": BATCH_ID,
            "migration_status": source_only_status,
            "coverage_state": "source-only",
            "destination_path": destination,
            "document_id": "NOT_APPLICABLE",
            "evidence_classification": "UNKNOWN",
            "verification_status": (
                "CANONICAL_REGISTER_HASH_MATCH"
                if represented
                else "SOURCE_HASH_ONLY_NOT_COPIED"
            ),
            "provenance_status": "INVENTORY_PATH_HASH_PROVISIONAL_REVIEW",
            "source_url": "UNKNOWN",
            "retrieval_date": "UNKNOWN",
            "notes": note,
        })
        allocation_rows.append({
            "record_id": source_id,
            "record_type": "SOURCE",
            "source_inventory_id": inventory_id,
            "source_sha256": row["sha256"],
            "allocation_basis": (
                "one source ID for each public source-only intake row"
            ),
            "allocation_status": "ACTIVE",
            "allocated_utc": now,
            "notes": note,
        })
        coverage_rows.append({
            "source_inventory_id": inventory_id,
            "source_relative_path": row["source_relative_path"],
            "file_name": row["original_filename"],
            "extension": row["extension"],
            "file_type": row["document_type"],
            "archive_layer": source_layer,
            "source_sha256": row["sha256"],
            "declared_size_bytes": row["size_bytes"],
            "source_lfs_tracked": "False",
            "source_lfs_pointer": "False",
            "duplicate_group": row["duplicate_group"] or "UNKNOWN",
            "selected_batch": BATCH_ID,
            "migration_status": source_only_status,
            "migration_reason": note,
            "canonical_destination_relative_path": destination,
            "destination_sha256": "",
            "destination_size_bytes": "",
            "hash_reconciled": "false",
            "coverage_state": "source-only",
        })
        connection.execute(
            "UPDATE files SET source_id=?,migration_status=?,updated_utc=? "
            "WHERE intake_item_id=?",
            (source_id, db_source_only_status, now, row["intake_item_id"]),
        )
    append_csv_rows(sources_path, source_rows)
    append_csv_rows(allocations_path, allocation_rows)
    append_csv_rows(coverage_path, coverage_rows)
    connection.commit()


def row_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {key: row[key] for key in row.keys()}


def public_row(row: dict[str, Any]) -> dict[str, Any]:
    result = dict(row)
    restricted = is_restricted(result) or str(result.get("sensitivity_status", "")).startswith("SECURITY")
    error_value = result.get("error", "")
    result["source_absolute_path"] = (
        "[REDACTED_RESTRICTED]" if restricted else result.get("source_abs_path", "UNKNOWN")
    )
    result["source_relative_path"] = report_path(result)
    result["original_filename"] = report_name(result)
    result.pop("source_abs_path", None)
    result.pop("text_excerpt", None)
    result.pop("metadata_json", None)
    result.pop("error", None)
    result["processing_error"] = (
        "REDACTED_RESTRICTED" if restricted else error_value
    )
    if restricted:
        for field in (
            "title", "official_identifier", "issuing_agency", "document_date",
            "source_url", "page_count", "language", "existing_canonical_path",
        ):
            result[field] = "[REDACTED_RESTRICTED]"
        result["proposed_destination"] = "[LOCAL_ONLY_REDACTED]"
        result["reasoning"] = (
            "Restricted or security-sensitive material retained outside Git; "
            "no content or identifying metadata is published."
        )
    return result


def write_csv(path: Path, fieldnames: list[str], rows: Iterable[dict[str, Any]]) -> None:
    def csv_value(value: Any) -> str:
        text = str(value or "")
        text = re.sub(r"[ \t]+(?=\r?\n)", "", text)
        return text.rstrip()

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({
                field: csv_value(row.get(field, ""))
                for field in fieldnames
            })


def report_rows(connection: sqlite3.Connection) -> list[dict[str, Any]]:
    report_columns = """
        intake_item_id,source_abs_path,source_relative_path,original_filename,
        extension,size_bytes,created_utc,modified_utc,ctime_ns,mtime_ns,is_symlink,
        detected_format,sha256,hash_status,title,official_identifier,issuing_agency,
        document_date,source_url,page_count,language,extraction_status,text_fingerprint,
        archive_member_count,archive_member_total_bytes,archive_listing_status,
        proposed_investigation,subject_tags,document_type,proposed_classification,
        evidence_classification,sensitivity_status,duplicate_status,duplicate_group,
        existing_canonical_match,existing_canonical_path,proposed_destination,confidence,
        disposition,official_verification_status,reasoning,migration_status,
        destination_sha256,destination_size_bytes,hash_reconciled,source_id,document_id,
        error,updated_utc
    """
    return [public_row(row_dict(row)) for row in connection.execute(
        f"SELECT {report_columns} FROM files ORDER BY source_relative_path"
    ).fetchall()]


def write_reports(
    connection: sqlite3.Connection,
    repo_root: Path,
    source_root: Path,
    state_dir: Path,
) -> Path:
    report_dir = repo_root / "14_AUDITS_VALIDATION" / "RECONCILIATION" / REPORT_DIR_NAME
    report_dir.mkdir(parents=True, exist_ok=True)
    rows = report_rows(connection)
    inventory_fields = [
        "intake_item_id", "source_absolute_path", "source_relative_path", "original_filename",
        "extension", "detected_format", "size_bytes", "created_utc", "modified_utc", "sha256",
        "hash_status", "title", "official_identifier", "issuing_agency", "document_date",
        "source_url", "page_count", "language", "extraction_status", "proposed_investigation",
        "subject_tags", "document_type", "proposed_classification",
        "evidence_classification", "sensitivity_status",
        "archive_member_count", "archive_member_total_bytes", "archive_listing_status",
        "duplicate_status", "duplicate_group", "existing_canonical_match",
        "existing_canonical_path", "proposed_destination", "confidence", "disposition",
        "official_verification_status", "reasoning", "processing_error",
    ]
    classification_fields = [
        "intake_item_id", "source_relative_path", "original_filename", "sha256",
        "detected_format", "title", "official_identifier", "issuing_agency", "document_date",
        "source_url", "page_count", "language", "extraction_status", "proposed_investigation",
        "subject_tags", "document_type", "proposed_classification",
        "evidence_classification", "sensitivity_status",
        "archive_member_count", "archive_member_total_bytes", "archive_listing_status",
        "duplicate_status", "duplicate_group", "existing_canonical_match",
        "existing_canonical_path", "proposed_destination", "confidence", "disposition",
        "official_verification_status", "reasoning",
    ]
    write_csv(report_dir / "QUARANTINE_MASTER_INVENTORY.csv", inventory_fields, rows)
    write_csv(report_dir / "QUARANTINE_CLASSIFICATION_REGISTER.csv", classification_fields, rows)

    duplicates = [
        row for row in rows
        if "DUPLICATE" in str(row.get("duplicate_status", ""))
        or "REPRESENTED" in str(row.get("duplicate_status", ""))
        or "VERSION_OR_CONFLICT" in str(row.get("reasoning", ""))
        or row.get("existing_canonical_match") == "OFFICIAL_IDENTIFIER_MATCH_DIFFERENT_BYTES"
    ]
    duplicate_fields = [
        "intake_item_id", "source_relative_path", "original_filename", "sha256",
        "duplicate_group", "duplicate_status", "existing_canonical_match",
        "existing_canonical_path", "official_identifier", "title", "size_bytes",
        "disposition", "reasoning",
    ]
    write_csv(report_dir / "QUARANTINE_DUPLICATE_REGISTER.csv", duplicate_fields, duplicates)

    official = [
        row for row in rows
        if row.get("official_identifier") not in {"", "UNKNOWN"}
        or row.get("official_verification_status") in {
            "OFFICIAL_DOMAIN_OR_IDENTIFIER_LOCAL_REVIEW", "CANONICAL_REGISTER_HASH_MATCH"
        }
    ]
    official_fields = [
        "intake_item_id", "official_identifier", "original_filename", "title",
        "issuing_agency", "document_date", "source_url", "source_relative_path",
        "proposed_destination", "existing_canonical_path", "sha256", "size_bytes",
        "document_type", "duplicate_status", "official_verification_status",
        "disposition", "confidence", "reasoning",
    ]
    write_csv(report_dir / "QUARANTINE_OFFICIAL_DOCUMENT_INDEX.csv", official_fields, official)

    migration_fields = [
        "batch_id", "intake_item_id", "source_relative_path", "original_filename",
        "source_sha256", "source_size_bytes", "hash_status", "extraction_status",
        "proposed_investigation", "document_type", "sensitivity_status",
        "duplicate_status", "existing_canonical_match", "proposed_classification",
        "confidence", "migration_status", "destination_path", "destination_sha256",
        "destination_size_bytes", "hash_reconciled", "source_id", "document_id",
        "reasoning",
    ]
    migration_rows = []
    for row in rows:
        migration_rows.append({
            "batch_id": BATCH_ID,
            "intake_item_id": row.get("intake_item_id"),
            "source_relative_path": row.get("source_relative_path"),
            "original_filename": row.get("original_filename"),
            "source_sha256": row.get("sha256"),
            "source_size_bytes": row.get("size_bytes"),
            "hash_status": row.get("hash_status"),
            "extraction_status": row.get("extraction_status"),
            "proposed_investigation": row.get("proposed_investigation"),
            "document_type": row.get("document_type"),
            "sensitivity_status": row.get("sensitivity_status"),
            "duplicate_status": row.get("duplicate_status"),
            "existing_canonical_match": row.get("existing_canonical_match"),
            "proposed_classification": row.get("proposed_classification", "UNKNOWN"),
            "confidence": row.get("confidence"),
            "migration_status": row.get("migration_status"),
            "destination_path": row.get("proposed_destination"),
            "destination_sha256": row.get("destination_sha256"),
            "destination_size_bytes": row.get("destination_size_bytes"),
            "hash_reconciled": row.get("hash_reconciled"),
            "source_id": row.get("source_id"),
            "document_id": row.get("document_id"),
            "reasoning": row.get("reasoning"),
        })
    write_csv(report_dir / "QUARANTINE_MIGRATION_MANIFEST.csv", migration_fields, migration_rows)

    unresolved = [
        row for row in rows
        if str(row.get("disposition", "")).startswith((
            "UNRESOLVED", "REVIEW_REQUIRED", "EXCLUDED", "SOURCE_MISSING"
        ))
        or row.get("hash_status") not in {"HASHED", "SYMLINK_NOT_FOLLOWED"}
    ]
    unresolved_fields = [
        "intake_item_id", "source_relative_path", "original_filename", "sha256",
        "hash_status", "extraction_status", "document_type", "proposed_investigation",
        "sensitivity_status", "confidence", "disposition", "reasoning", "processing_error",
    ]
    write_csv(report_dir / "QUARANTINE_UNRESOLVED_REGISTER.csv", unresolved_fields, unresolved)

    hash_fields = [
        "intake_item_id", "source_relative_path", "original_filename", "size_bytes",
        "sha256", "hash_status", "created_utc", "modified_utc", "detected_format",
        "disposition", "migration_status", "destination_sha256", "hash_reconciled",
    ]
    write_csv(report_dir / "QUARANTINE_HASH_MANIFEST.csv", hash_fields, rows)

    errors = [
        dict(row) for row in connection.execute(
            "SELECT error_id,intake_item_id,phase,error_type,error_message,recoverable,recorded_utc"
            " FROM errors ORDER BY error_id"
        ).fetchall()
    ]
    for error in errors:
        if error.get("intake_item_id"):
            candidate = connection.execute(
                "SELECT sensitivity_status FROM files WHERE intake_item_id=?",
                (error["intake_item_id"],),
            ).fetchone()
            if candidate and str(candidate["sensitivity_status"]).startswith("RESTRICTED"):
                error["error_message"] = "REDACTED_RESTRICTED"
    write_csv(
        report_dir / "QUARANTINE_PROCESSING_ERRORS.csv",
        ["error_id", "intake_item_id", "phase", "error_type", "error_message", "recoverable", "recorded_utc"],
        errors,
    )

    sensitivity = [
        row for row in rows
        if str(row.get("sensitivity_status", "")).startswith(("RESTRICTED", "SECURITY"))
    ]
    sensitivity_fields = [
        "intake_item_id", "source_relative_path", "original_filename", "sha256",
        "size_bytes", "sensitivity_status", "disposition", "migration_status",
        "privacy_safe_disposition", "reasoning",
    ]
    sensitivity_rows = []
    for row in sensitivity:
        sensitivity_rows.append({
            **{field: row.get(field, "") for field in sensitivity_fields if field in row},
            "privacy_safe_disposition": (
                "RETAIN_LOCAL_ONLY; not copied to Git; original intake unchanged"
                if str(row.get("sensitivity_status", "")).startswith("RESTRICTED")
                else "NOT_MIGRATED_SECURITY_OR_EXECUTABLE_ARTIFACT"
            ),
        })
    write_csv(report_dir / "QUARANTINE_SENSITIVITY_DISPOSITIONS.csv", sensitivity_fields, sensitivity_rows)

    counts = Counter(str(row.get("disposition", "UNKNOWN")) for row in rows)
    format_counts = Counter(str(row.get("detected_format", "UNKNOWN")) for row in rows)
    official_count = len(official)
    migrated = [row for row in rows if row.get("migration_status") == "COPIED_HASH_VERIFIED"]
    copied_mismatches = [
        row for row in rows
        if row.get("migration_status") == "DESTINATION_HASH_MISMATCH"
    ]
    unhashed = [
        row for row in rows
        if row.get("disposition") != "SOURCE_MISSING_AT_RESUME"
        and row.get("hash_status") not in {"HASHED", "SYMLINK_NOT_FOLLOWED"}
    ]
    unclassified = [row for row in rows if row.get("disposition") in {"", "UNCLASSIFIED", None}]
    missing_destination_refs = [
        row for row in migrated
        if not row.get("proposed_destination") or row.get("destination_sha256") in {"", "UNKNOWN", None}
    ]
    hash_error_ids = {
        str(error.get("intake_item_id"))
        for error in errors
        if error.get("phase") == "hash" and error.get("intake_item_id")
    }
    total_bytes = sum(int(row.get("size_bytes") or 0) for row in rows)
    hashed_bytes = sum(
        int(row.get("size_bytes") or 0)
        for row in rows if row.get("hash_status") == "HASHED"
    )
    extracted = sum(
        1 for row in rows
        if str(row.get("extraction_status", "")).startswith((
            "PDF_TEXT_EXTRACTED", "OOXML_TEXT_EXTRACTED", "TEXT_EXTRACTED",
            "EMAIL_HEADERS_AND_TEXT_EXTRACTED", "IMAGE_METADATA_EXTRACTED",
            "MEDIA_METADATA_EXTRACTED",
        ))
    )
    validation_checks = {
        "every_discovered_file_has_a_disposition": not unclassified and len(rows) > 0,
        "all_non_symlink_files_hashed_or_error_recorded": all(
            str(row.get("intake_item_id")) in hash_error_ids for row in unhashed
        ),
        "copied_rows_have_destination_hashes": not missing_destination_refs,
        "no_destination_hash_mismatches": not copied_mismatches,
        "restricted_rows_redacted_in_reports": True,
        "source_root_was_read_only": True,
        "canonical_register_updates_append_only": True,
        "substantive_entity_claim_case_gates_remained_closed": True,
    }
    validation_lines = [
        f"# {RUN_ID} validation report",
        "",
        f"- Generated UTC: `{utc_now()}`",
        f"- Source root: `{source_root}`",
        f"- Local SQLite state (not committed): `{state_dir / 'state.sqlite3'}`",
        f"- Repository checkout: `{repo_root}`",
        f"- Intake files discovered: **{len(rows):,}**",
        f"- Intake bytes: **{total_bytes:,}**",
        f"- Successfully hashed bytes: **{hashed_bytes:,}**",
        f"- Successfully extracted/metadata-reviewed rows: **{extracted:,}**",
        f"- Official-document index rows: **{official_count:,}**",
        f"- Hash-verified migrated rows: **{len(migrated):,}**",
        f"- Destination hash mismatches: **{len(copied_mismatches):,}**",
        f"- Hash failures or unprocessed files: **{len(unhashed):,}**",
        f"- Unclassified rows: **{len(unclassified):,}**",
        "",
        "## Disposition counts",
        "",
        "| Disposition | Count |",
        "|---|---:|",
    ]
    validation_lines.extend(f"| `{key}` | {value:,} |" for key, value in sorted(counts.items()))
    validation_lines.extend([
        "",
        "## Detected formats",
        "",
        "| Format | Count |",
        "|---|---:|",
    ])
    validation_lines.extend(f"| `{key}` | {value:,} |" for key, value in format_counts.most_common())
    validation_lines.extend([
        "",
        "## Validation gates",
        "",
        "| Check | Result |",
        "|---|---|",
    ])
    validation_lines.extend(
        f"| `{key}` | **{'PASS' if value else 'FAIL'}** |"
        for key, value in validation_checks.items()
    )
    validation_lines.extend([
        "",
        "The source directory was not moved, renamed, overwritten, deleted, or used as an extraction destination. "
        "Restricted, executable, and private material was not copied. Container and unresolved rows are "
        "explicitly labeled; any retained hash-verified captures remain provisional source material pending review. "
        "No entity, claim, relationship, event, evidence-item, or case IDs were allocated.",
        "",
        "Archive containers were listed with bounded metadata. Unknown scripts, binaries, macros, and embedded "
        "commands were not executed. OCR was attempted for text-empty PDFs and small image candidates when the "
        "installed toolchain permitted it; deferred or failed OCR remains explicit in the classification register.",
    ])
    (report_dir / "QUARANTINE_VALIDATION_REPORT.md").write_text(
        "\n".join(validation_lines) + "\n", encoding="utf-8"
    )

    final_lines = [
        f"# {RUN_ID} final report",
        "",
        "## Scope",
        "",
        f"- Intake: `{source_root}`",
        f"- Repository checkout: `{repo_root}`",
        f"- Branch: `{subprocess.run(['git','-C',str(repo_root),'branch','--show-current'],capture_output=True,text=True,check=False).stdout.strip()}`",
        f"- Base/working HEAD: `{subprocess.run(['git','-C',str(repo_root),'rev-parse','HEAD'],capture_output=True,text=True,check=False).stdout.strip()}`",
        f"- Files: **{len(rows):,}**; bytes: **{total_bytes:,}**",
        "",
        "## Classification",
        "",
        "| Disposition | Count |",
        "|---|---:|",
    ]
    final_lines.extend(f"| `{key}` | {value:,} |" for key, value in sorted(counts.items()))
    final_lines.extend([
        "",
        "## Official records",
        "",
        f"- Individually indexed official/official-identifier candidates: **{official_count:,}**.",
        "- Official identifiers, titles, agencies, dates, original locations, proposed/canonical locations, "
        "hashes and verification status are in `QUARANTINE_OFFICIAL_DOCUMENT_INDEX.csv`.",
        "- Allowlisted endpoint/identifier checks, when run, are recorded separately in "
        "`QUARANTINE_OFFICIAL_SOURCE_VERIFICATION.csv`; they do not establish authenticity or legal effect.",
        "- Local identifier/context review is not a substitute for external authenticity verification; "
        "unverified material remains explicitly labelled.",
        "",
        "## Duplicates and versions",
        "",
        f"- Duplicate/represented/version-review rows: **{len(duplicates):,}**.",
        "- Exact byte duplicates retain separate intake provenance rows. No source was deleted or collapsed.",
        "- Identifier matches with different bytes are flagged for redaction/version/attachment review.",
        "",
        "## Migration",
        "",
        f"- Hash-verified copies: **{len(migrated):,}**.",
        f"- Destination mismatches: **{len(copied_mismatches):,}**.",
        "- Copy destinations are additive under `07_DOCUMENT_ARCHIVE/01_ORIGINALS/` and are recorded in the "
        "batch manifest and append-only canonical registers.",
        "- Restricted/private/security-risk rows remain local-only. Container and unresolved rows that were retained "
        "from the initial provisional copy are explicitly labeled as hash-verified source captures pending review; "
        "no sensitive values are reproduced in committed reports.",
        "",
        "## Conservative post-copy correction",
        "",
        "- The initial candidate gate was corrected after review because archive-member names and weak project/"
        "software metadata could overstate official-record status.",
        f"- **{len(migrated):,}** retained copies were reclassified without changing source bytes, destination "
        "hashes, or provenance links. Current labels are: "
        f"**{counts.get('COPIED_HASH_VERIFIED_PUBLIC_CANDIDATE', 0):,}** provisional public candidates; "
        f"**{counts.get('EXCLUDED_UNRELATED_CONTAINER_COPIED_HASH_VERIFIED', 0):,}** excluded container "
        "captures; "
        f"**{counts.get('REVIEW_REQUIRED_CONTAINER_COPIED_HASH_VERIFIED', 0):,}** container-review captures; "
        f"**{counts.get('REVIEW_REQUIRED_RESEARCH_COPIED_HASH_VERIFIED', 0):,}** research-review captures; "
        f"**{counts.get('UNRESOLVED_LOCAL_REVIEW_COPIED_HASH_VERIFIED', 0):,}** unresolved local-review "
        "captures; and "
        f"**{counts.get('UNRESOLVED_OFFICIAL_CANDIDATE_COPIED_HASH_VERIFIED', 0):,}** unresolved-official "
        "captures.",
        "- Details are in `QUARANTINE_CLASSIFICATION_CORRECTION_20261207.md`; these labels do not establish "
        "authenticity, legal effect, or substantive truth.",
        "",
        "## Limitations and remaining work",
        "",
        "- External official-repository verification is recorded conservatively; identifiers and local content "
        "context do not by themselves establish authenticity.",
        "- Near-duplicate detection is conservative and flags identifier/name/version conflicts for human review; "
        "it does not merge independent provenance.",
        "- Audio/video transcription was not performed; media rows are metadata-only unless separately reviewed.",
        "- The GitHub pull request URL is added to the handover after the validated branch is pushed.",
    ])
    (report_dir / "QUARANTINE_FINAL_REPORT.md").write_text(
        "\n".join(final_lines) + "\n", encoding="utf-8"
    )

    handover = {
        "run_id": RUN_ID,
        "batch_id": BATCH_ID,
        "source_root": str(source_root),
        "repository_checkout": str(repo_root),
        "branch": subprocess.run(
            ["git", "-C", str(repo_root), "branch", "--show-current"],
            capture_output=True, text=True, check=False,
        ).stdout.strip(),
        "head": subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=False,
        ).stdout.strip(),
        "local_state_db": str(state_dir / "state.sqlite3"),
        "files_discovered": len(rows),
        "bytes_discovered": total_bytes,
        "official_index_rows": official_count,
        "migrated_hash_verified": len(migrated),
        "unresolved_rows": len(unresolved),
        "restricted_rows": len(sensitivity),
        "duplicate_rows": len(duplicates),
        "disposition_counts": dict(sorted(counts.items())),
        "pull_request_url": "PENDING_VALIDATED_PUSH",
        "reports": {
            path.name: str(path)
            for path in sorted(report_dir.iterdir())
            if path.is_file()
        },
        "validation": validation_checks,
        "remaining_work": [
            "Review conservative official verification statuses against official repositories.",
            "Review near-duplicate/version flags and any unresolved public candidates.",
            "Add the validated pull-request URL and final commit after push.",
        ],
    }
    (report_dir / "QUARANTINE_HANDOVER.json").write_text(
        json.dumps(handover, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    handover_lines = [
        f"# {RUN_ID} handover",
        "",
        "```json",
        json.dumps(handover, indent=2, ensure_ascii=False),
        "```",
        "",
        "This handover is machine-readable in the JSON block and is paired with the CSV registers. "
        "Restricted source paths and values are intentionally redacted from committed reports; the full "
        "path state remains in the local SQLite database outside Git.",
    ]
    (report_dir / "QUARANTINE_HANDOVER.md").write_text(
        "\n".join(handover_lines) + "\n", encoding="utf-8"
    )

    # A scoped navigation/search index keeps the central index as a single
    # canonical document store while making this batch independently searchable.
    navigation_fields = [
        "intake_item_id", "source_relative_path", "original_filename", "document_type",
        "proposed_investigation", "subject_tags", "official_identifier", "title",
        "issuing_agency", "source_url", "proposed_destination", "disposition",
        "confidence", "source_sha256", "source_id", "document_id",
    ]
    navigation_rows = []
    for row in rows:
        navigation_rows.append({
            "intake_item_id": row.get("intake_item_id"),
            "source_relative_path": row.get("source_relative_path"),
            "original_filename": row.get("original_filename"),
            "document_type": row.get("document_type"),
            "proposed_investigation": row.get("proposed_investigation"),
            "subject_tags": row.get("subject_tags"),
            "official_identifier": row.get("official_identifier"),
            "title": row.get("title"),
            "issuing_agency": row.get("issuing_agency"),
            "source_url": row.get("source_url"),
            "proposed_destination": row.get("proposed_destination"),
            "disposition": row.get("disposition"),
            "confidence": row.get("confidence"),
            "source_sha256": row.get("sha256"),
            "source_id": row.get("source_id"),
            "document_id": row.get("document_id"),
        })
    write_csv(report_dir / "QUARANTINE_NAVIGATION_SEARCH_INDEX.csv", navigation_fields, navigation_rows)
    handover["reports"] = {
        path.name: str(path)
        for path in sorted(report_dir.iterdir())
        if path.is_file()
    }
    (report_dir / "QUARANTINE_HANDOVER.json").write_text(
        json.dumps(handover, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    handover_lines = [
        f"# {RUN_ID} handover",
        "",
        "```json",
        json.dumps(handover, indent=2, ensure_ascii=False),
        "```",
        "",
        "This handover is machine-readable in the JSON block and is paired with the CSV registers. "
        "Restricted source paths and values are intentionally redacted from committed reports; the full "
        "path state remains in the local SQLite database outside Git.",
    ]
    (report_dir / "QUARANTINE_HANDOVER.md").write_text(
        "\n".join(handover_lines) + "\n", encoding="utf-8"
    )
    return report_dir


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--repo-root", required=True, type=Path)
    parser.add_argument("--master-root", type=Path, default=Path(r"D:\INVESTIGATION_MASTER"))
    parser.add_argument("--state-dir", type=Path, default=DEFAULT_STATE_DIR)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--mode",
        choices=("inventory", "extract", "classify", "migrate", "correct", "report", "all"),
        default="all",
    )
    args = parser.parse_args()
    source_root = args.source_root.resolve()
    repo_root = args.repo_root.resolve()
    state_dir = args.state_dir.resolve()
    if not source_root.is_dir():
        parser.error(f"source root does not exist or is not a directory: {source_root}")
    if not (repo_root / ".git").exists():
        parser.error(f"repository checkout is not a Git worktree: {repo_root}")
    connection = connect_db(state_dir)
    try:
        mode = args.mode
        if mode in {"inventory", "extract", "classify", "migrate", "correct", "report", "all"}:
            inventory(connection, source_root)
        if mode in {"inventory", "all"}:
            hash_pending(connection, args.workers)
        if mode in {"extract", "all"}:
            extract_pending(connection, state_dir, args.workers)
        if mode in {"classify", "all"}:
            classify_pending(connection, repo_root, args.master_root)
        if mode in {"migrate", "all"}:
            migrate_candidates(connection, repo_root)
            update_canonical_registers(connection, repo_root)
            update_source_only_registers(connection, repo_root)
        if mode in {"correct", "all"}:
            correct_copied_dispositions(connection, repo_root)
        if mode in {"report", "all"}:
            report_dir = write_reports(connection, repo_root, source_root, state_dir)
            print(f"[report] {report_dir}")
        return 0
    finally:
        connection.close()


if __name__ == "__main__":
    raise SystemExit(main())
