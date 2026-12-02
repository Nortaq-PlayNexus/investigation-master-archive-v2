"""Build the Phase 1 inventory for the Investigation Master Archive.

This script is intentionally an inventory-only operation:

* it reads directory metadata;
* it does not copy, move, rename, delete, or rewrite source files;
* it does not calculate content hashes;
* it does not contact GitHub or any external service.

The broad C:\\Users\\PlayNexus root is represented by its direct files and a
top-level directory scope table. The named investigation roots are scanned
recursively. This avoids treating operating-system state and unrelated
software projects as archive material while keeping the scope decision
auditable.
"""

from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
USER_ROOT = Path(os.environ.get("USERPROFILE", r"C:\Users\PlayNexus"))
INVENTORY_OUTPUT_DIR = (
    REPOSITORY_ROOT
    / "MASTER_ARCHIVE"
    / "11_ARCHIVE_MIGRATION"
    / "PHASE1_INVENTORY"
)
REPORT_OUTPUT_DIR = REPOSITORY_ROOT / "MASTER_ARCHIVE" / "04_REPORTS"

SOURCE_DEFINITIONS = [
    ("existing_repository", USER_ROOT / "Royal Commision", "recursive"),
    ("downloads", USER_ROOT / "Downloads", "recursive"),
    ("master_workspace", Path(r"D:\INVESTIGATION_MASTER"), "recursive"),
    (
        "assange_hamilton_byrne_session",
        USER_ROOT / "ASSANGE_HAMILTON_BYRNE_4TH_SESSION_2026-12-03",
        "recursive",
    ),
    (
        "newhaven_cross_archive",
        USER_ROOT / "PROJECT_NEWHAVEN_CROSS_ARCHIVE_2026-12-03",
        "recursive",
    ),
    ("government_document_harvester", USER_ROOT / "govdoc-harvester" / "govdocs", "recursive"),
    ("investigations_directory", USER_ROOT / "investigations", "recursive"),
    ("investigation_hq", USER_ROOT / "investigation-hq", "recursive"),
    ("home_root_direct_files", USER_ROOT, "direct-files-only"),
]

DOCUMENT_EXTENSIONS = {
    ".pdf",
    ".doc",
    ".docx",
    ".docm",
    ".odt",
    ".rtf",
    ".txt",
    ".md",
    ".html",
    ".htm",
    ".xml",
}
STRUCTURED_EXTENSIONS = {".csv", ".tsv", ".json", ".jsonl", ".ndjson", ".yaml", ".yml"}
DATABASE_EXTENSIONS = {".db", ".sqlite", ".sqlite3", ".duckdb"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp", ".gif", ".bmp"}
MEDIA_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".mp4", ".mov", ".avi", ".mkv"}
ARCHIVE_EXTENSIONS = {".zip", ".7z", ".tar", ".gz", ".rar", ".lcpdf"}
EXECUTABLE_EXTENSIONS = {".exe", ".msi", ".dll", ".bin", ".iso"}
SENSITIVE_TOKENS = {
    "assange",
    "hamilton",
    "byrne",
    "newhaven",
    "storey",
    "story",
    "eildon",
    "epstein",
    "coronial",
    "coroner",
    "police",
    "medical",
    "patient",
    "child",
    "children",
    "family",
    "victim",
    "foi",
    "witness",
    "address",
    "title",
    "probate",
}
GENERATED_COMPONENTS = {
    ".git",
    ".venv",
    ".pytest_cache",
    "__pycache__",
    "node_modules",
    "dist",
    "browser-profile",
    ".cache",
}
SECRET_NAMES = {".env", ".env.local", ".env.production", ".env.development"}
HASH_NAME_TOKENS = {"sha256", "hash", "manifest", "checksum", "checksums", "sums"}

INVENTORY_FIELDS = [
    "source_id",
    "source_root",
    "scan_mode",
    "absolute_path",
    "relative_path",
    "filename",
    "extension",
    "file_type",
    "size_bytes",
    "modified_utc",
    "hidden_or_system",
    "git_tracked",
    "disposition",
    "classification_basis",
    "flags",
    "hash_status",
]


def utc_iso(timestamp: float | None) -> str:
    if timestamp is None:
        return ""
    return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()


def normalise_path(path: Path) -> str:
    return str(path).replace("\\", "/")


def tokens_for(path: Path) -> set[str]:
    return {
        token
        for part in path.parts
        for token in part.lower().replace("-", "_").split("_")
        if token
    }


def file_type(extension: str) -> str:
    if extension in DOCUMENT_EXTENSIONS:
        return "document-or-text"
    if extension in STRUCTURED_EXTENSIONS:
        return "structured-data"
    if extension in DATABASE_EXTENSIONS:
        return "database"
    if extension in IMAGE_EXTENSIONS:
        return "image"
    if extension in MEDIA_EXTENSIONS:
        return "audio-video"
    if extension in ARCHIVE_EXTENSIONS:
        return "archive"
    if extension in EXECUTABLE_EXTENSIONS:
        return "executable-or-binary"
    return "unknown"


def git_tracked_paths(repository: Path) -> set[str]:
    git_directory = repository / ".git"
    if not git_directory.exists():
        return set()
    try:
        result = subprocess.run(
            ["git", "-C", str(repository), "ls-files", "-z"],
            check=True,
            capture_output=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return set()
    return {
        item.decode("utf-8", errors="replace").replace("\\", "/")
        for item in result.stdout.split(b"\0")
        if item
    }


def iter_files(
    root: Path, scan_mode: str
) -> tuple[Iterable[tuple[Path, os.stat_result]], dict[str, int]]:
    """Yield files plus best-effort directory and error counts."""

    stats = {"directory_count": 0, "error_count": 0}

    if scan_mode == "direct-files-only":
        try:
            entries = list(os.scandir(root))
        except OSError:
            stats["error_count"] = 1
            return (), stats

        def direct_generator() -> Iterable[tuple[Path, os.stat_result]]:
            for entry in entries:
                try:
                    if entry.is_file(follow_symlinks=False):
                        yield Path(entry.path), entry.stat(follow_symlinks=False)
                except OSError:
                    stats["error_count"] += 1

        return direct_generator(), stats

    def recursive_generator() -> Iterable[tuple[Path, os.stat_result]]:
        stack = [root]
        while stack:
            current = stack.pop()
            try:
                entries = list(os.scandir(current))
            except OSError:
                stats["error_count"] += 1
                continue
            for entry in entries:
                path = Path(entry.path)
                try:
                    if entry.is_dir(follow_symlinks=False):
                        stats["directory_count"] += 1
                        if entry.is_symlink():
                            continue
                        stack.append(path)
                    elif entry.is_file(follow_symlinks=False):
                        yield path, entry.stat(follow_symlinks=False)
                except OSError:
                    stats["error_count"] += 1

    return recursive_generator(), stats


def classify(
    source_id: str,
    root: Path,
    scan_mode: str,
    path: Path,
    stat_result: os.stat_result,
    tracked: set[str],
) -> dict[str, object]:
    relative = path.relative_to(root).as_posix() if path != root else path.name
    extension = path.suffix.lower()
    path_tokens = tokens_for(path)
    lower_name = path.name.lower()
    components = {part.lower() for part in path.parts}
    flags: list[str] = []

    generated = bool(components & GENERATED_COMPONENTS)
    if generated:
        flags.append("generated-runtime-or-cache")
    if lower_name in SECRET_NAMES or extension in {".pem", ".key", ".p12", ".pfx"}:
        flags.append("secret-or-credential-candidate")
    if stat_result.st_size > 50 * 1024 * 1024:
        flags.append("large-over-50MiB")
    if file_type(extension) in {"image", "audio-video", "archive", "executable-or-binary"}:
        flags.append("binary-or-media")
    if path_tokens & SENSITIVE_TOKENS:
        flags.append("sensitive-topic-candidate")
    if path_tokens & HASH_NAME_TOKENS:
        flags.append("existing-hash-or-manifest-candidate")
    if extension in ARCHIVE_EXTENSIONS:
        flags.append("archive-container-not-inspected")
    flags.append("content-hash-deferred")

    relative_lower = relative.lower()
    if generated:
        disposition = "exclude-default"
        basis = "Runtime, dependency, cache, or generated path; retain in inventory but do not migrate by default."
    elif source_id in {
        "master_workspace",
        "assange_hamilton_byrne_session",
        "newhaven_cross_archive",
        "government_document_harvester",
        "investigations_directory",
        "investigation_hq",
    }:
        disposition = "candidate"
        basis = "Named investigation or evidence workspace; subject to document-level review."
    elif source_id == "existing_repository":
        disposition = "candidate"
        basis = "Original repository material; preserve source path and Git provenance before any reorganisation."
    else:
        disposition = "review-required"
        basis = "Broad home/download scope; relevance cannot be established from path alone."

    if lower_name in SECRET_NAMES or extension in {".pem", ".key", ".p12", ".pfx"}:
        disposition = "exclude-default"
        basis = "Credential or secret candidate; never migrate without explicit security review."
    if "investigations" in relative_lower or "investigation" in relative_lower:
        flags.append("investigation-named-path")

    tracked_path = relative.replace("/", os.sep)
    return {
        "source_id": source_id,
        "source_root": normalise_path(root),
        "scan_mode": scan_mode,
        "absolute_path": normalise_path(path),
        "relative_path": relative,
        "filename": path.name,
        "extension": extension or "[no-extension]",
        "file_type": file_type(extension),
        "size_bytes": stat_result.st_size,
        "modified_utc": utc_iso(getattr(stat_result, "st_mtime", None)),
        "hidden_or_system": bool(path.name.startswith(".") or getattr(stat_result, "st_file_attributes", 0) & 0x2),
        "git_tracked": tracked_path.replace("\\", "/") in tracked if source_id == "existing_repository" else False,
        "disposition": disposition,
        "classification_basis": basis,
        "flags": ";".join(sorted(set(flags))),
        "hash_status": "NOT_CALCULATED_PHASE_1",
    }


def inventory_source(source_id: str, root: Path, scan_mode: str) -> tuple[list[dict[str, object]], dict[str, object]]:
    exists = root.exists()
    tracked = git_tracked_paths(root) if source_id == "existing_repository" else set()
    records: list[dict[str, object]] = []
    directory_count = 0
    error_count = 0
    if exists:
        iterator, stats = iter_files(root, scan_mode)
        for path, stat_result in iterator:
            records.append(classify(source_id, root, scan_mode, path, stat_result, tracked))
        directory_count = stats["directory_count"]
        error_count = stats["error_count"]
    summary = {
        "source_id": source_id,
        "root_path": normalise_path(root),
        "exists": exists,
        "scan_mode": scan_mode,
        "file_count": len(records),
        "directory_count_best_effort": directory_count,
        "bytes": sum(int(record["size_bytes"]) for record in records),
        "access_or_scan_errors": error_count,
        "git_tracked_count": sum(1 for record in records if record["git_tracked"]),
        "notes": (
            "No source files were changed."
            if exists
            else "Path was absent at inventory time; no placeholder source was created."
        ),
    }
    return records, summary


def top_level_home_scope() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    try:
        entries = sorted(os.scandir(USER_ROOT), key=lambda entry: entry.name.lower())
    except OSError:
        return rows
    for entry in entries:
        try:
            kind = "directory" if entry.is_dir(follow_symlinks=False) else "file" if entry.is_file(follow_symlinks=False) else "other"
            rows.append(
                {
                    "name": entry.name,
                    "kind": kind,
                    "path": normalise_path(Path(entry.path)),
                    "named_source_or_direct_file": any(Path(entry.path) == root for _, root, _ in SOURCE_DEFINITIONS)
                    or kind == "file",
                    "notes": (
                        "Named investigation source or direct home file."
                        if any(Path(entry.path) == root for _, root, _ in SOURCE_DEFINITIONS) or kind == "file"
                        else "Top-level home directory; not recursively inventoried by the home-root scope."
                    ),
                }
            )
        except OSError:
            continue
    return rows


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def markdown_report(
    records: list[dict[str, object]],
    source_summaries: list[dict[str, object]],
    home_scope: list[dict[str, object]],
    generated_at: str,
) -> str:
    by_source = Counter(record["source_id"] for record in records)
    by_disposition = Counter(record["disposition"] for record in records)
    by_type = Counter(record["file_type"] for record in records)
    by_extension = Counter(record["extension"] for record in records)
    by_flag = Counter(
        flag
        for record in records
        for flag in str(record["flags"]).split(";")
        if flag
    )
    total_bytes = sum(int(record["size_bytes"]) for record in records)
    inaccessible = sum(int(summary["access_or_scan_errors"]) for summary in source_summaries)
    named_home_dirs = [
        row["name"]
        for row in home_scope
        if row["kind"] == "directory" and row["named_source_or_direct_file"]
    ]
    lines = [
        "# Master Archive Phase 1 — Structure and Scope Report",
        "",
        f"- **Generated UTC:** `{generated_at}`",
        "- **Phase:** `1 — complete inventory and scope review`",
        "- **Migration status:** `NOT STARTED`",
        "- **Source mutation:** `NONE`",
        "- **Content hashing:** `DEFERRED; no file bytes were read for hashing`",
        "- **Remote/publish status:** `NO GITHUB REMOTE CONFIGURED; NOTHING PUSHED`",
        "",
        "## Executive finding",
        "",
        f"The named source roots yielded **{len(records):,} file records** totalling **{total_bytes:,} bytes** at inventory time. The inventory is a scope and provenance baseline, not an approval to migrate every file. The broad home directory and Downloads contain substantial unrelated software, cache, installer, media, and personal material; those records are retained as `review-required` or `exclude-default` rather than silently treated as evidence.",
        "",
        "The original Royal Commission repository is included as a source root. Its tracked application and documentation files are distinguished from `node_modules`, `dist`, browser-profile data, and other generated/runtime material. Existing investigation workspaces remain in their original locations and have not been merged.",
        "",
        "## Source inventory",
        "",
        "| Source | Exists | Files | Bytes | Directories | Scan mode | Scan errors | Git-tracked |",
        "|---|---:|---:|---:|---:|---|---:|---:|",
    ]
    for summary in source_summaries:
        lines.append(
            f"| `{summary['source_id']}` | {summary['exists']} | {summary['file_count']:,} | {summary['bytes']:,} | {summary['directory_count_best_effort']:,} | `{summary['scan_mode']}` | {summary['access_or_scan_errors']} | {summary['git_tracked_count']:,} |"
        )
    lines.extend(
        [
            "",
            "## Provisional disposition counts",
            "",
            "| Disposition | Files | Meaning |",
            "|---|---:|---|",
            f"| `candidate` | {by_disposition['candidate']:,} | Named investigation/evidence material or original repository material requiring document-level review. |",
            f"| `review-required` | {by_disposition['review-required']:,} | Broad Downloads/home scope where filename/path alone is insufficient to establish relevance. |",
            f"| `exclude-default` | {by_disposition['exclude-default']:,} | Runtime/cache/credential candidates or generated material not to migrate by default. |",
            "",
            "These are **provisional inventory labels**, not evidence classifications. They must not be converted into FACT, REPORTED, or any other investigative conclusion.",
            "",
            "## File-type profile",
            "",
            "| File type | Files |",
            "|---|---:|",
        ]
    )
    for file_type_name, count in by_type.most_common():
        lines.append(f"| `{file_type_name}` | {count:,} |")
    lines.extend(
        [
            "",
            "Top extensions:",
            "",
            ", ".join(f"`{extension}` ({count:,})" for extension, count in by_extension.most_common(20)),
            "",
            "## Safety and review flags",
            "",
            "| Flag | Files |",
            "|---|---:|",
        ]
    )
    for flag, count in by_flag.most_common():
        lines.append(f"| `{flag}` | {count:,} |")
    lines.extend(
        [
            "",
            "Credential candidates, browser profiles, virtual environments, dependency trees, caches, generated distributions, and operating-system files are not eligible for automatic migration. Large files and archive containers require a storage/LFS decision before any copy operation.",
            "",
            "## Home-directory scope boundary",
            "",
            "The `C:\\Users\\PlayNexus` source is intentionally represented by direct files plus a top-level scope register. The named investigation directories are scanned separately. Other top-level directories are not recursively included because the home directory contains unrelated projects, applications, caches, installers, media, and system state.",
            "",
            f"Named/direct top-level entries recorded: {len(named_home_dirs):,}. See `PHASE1_SCOPE_REGISTER.csv` and the JSON inventory for the exact paths.",
            "",
            "## Proposed destination architecture",
            "",
            "The following architecture is recorded for review and is **not yet populated**:",
            "",
            "```text",
            "00_ADMINISTRATION/",
            "01_MASTER_INDEX/",
            "02_PEOPLE/",
            "03_ORGANISATIONS/",
            "04_LOCATIONS_PROPERTIES/",
            "05_RELATIONSHIPS_NETWORKS/",
            "06_CASES_EVENTS/",
            "07_DOCUMENT_ARCHIVE/",
            "08_LEGAL_RECORDS/",
            "09_GOVERNMENT_RECORDS/",
            "10_MEDIA_ARCHIVE/",
            "11_RESEARCH_ANALYSIS/",
            "12_EVIDENCE_CROSS_REFERENCES/",
            "13_ACQUISITION_LOGS/",
            "14_AUDITS_VALIDATION/",
            "15_EXPORTS_REPORTS/",
            "99_QUARANTINE/",
            "```",
            "",
            "The canonical document archive should hold one copy of each acquired source file. Entity and case records should reference permanent document IDs rather than duplicating PDFs. Existing source folders, checkpoints, classifications, and append-only histories must remain preserved as provenance during later migration.",
            "",
            "## Phase 1 limitations",
            "",
            f"- {inaccessible:,} best-effort access/scan errors were observed; these require a follow-up access log.",
            "- No content hashes were calculated. Existing SHA-256 manifests were only identified by filename/path and were not rewritten.",
            "- Archive containers were not opened or restructured.",
            "- No entity resolution, claim assessment, relationship merging, or investigative research was performed.",
            "- File relevance is provisional and may require manual review of metadata or authorised content.",
            "- The inventory can change as source workspaces continue to change; rerun the script before Phase 2 approval.",
            "",
            "## Required Phase 2 review decisions",
            "",
            "1. Approve the destination architecture and permanent-ID policy.",
            "2. Define which `review-required` Downloads/home records are in scope.",
            "3. Decide whether original documents are stored locally, through Git LFS, or in another controlled evidence store.",
            "4. Approve treatment of duplicates: preserve all originals, record same-hash relationships, and never delete silently.",
            "5. Define redaction and access rules for living-person, victim, medical, address, correspondence, and other sensitive material.",
            "6. Approve a migration map before any copy, rename, or directory restructuring.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    generated_at = datetime.now(timezone.utc).isoformat()
    records: list[dict[str, object]] = []
    source_summaries: list[dict[str, object]] = []
    for source_id, root, scan_mode in SOURCE_DEFINITIONS:
        source_records, summary = inventory_source(source_id, root, scan_mode)
        records.extend(source_records)
        source_summaries.append(summary)
        print(
            f"{source_id}: {summary['file_count']:,} files, "
            f"{summary['bytes']:,} bytes, errors={summary['access_or_scan_errors']}",
            file=sys.stderr,
        )

    records.sort(key=lambda record: (str(record["source_id"]), str(record["relative_path"]).lower()))
    home_scope = top_level_home_scope()

    inventory_metadata = {
        "inventory_version": "phase1-2026-12-03",
        "generated_utc": generated_at,
        "operation": "read-only metadata inventory",
        "hash_status": "NOT_CALCULATED_PHASE_1",
        "source_files_changed": False,
        "remote_operations": False,
        "source_summaries": source_summaries,
        "home_scope": home_scope,
        "records": records,
    }

    INVENTORY_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    inventory_csv = INVENTORY_OUTPUT_DIR / "MASTER_ARCHIVE_INVENTORY.csv"
    inventory_json = INVENTORY_OUTPUT_DIR / "MASTER_ARCHIVE_INVENTORY.json"
    structure_report = REPORT_OUTPUT_DIR / "MASTER_ARCHIVE_STRUCTURE_REPORT.md"
    scope_csv = INVENTORY_OUTPUT_DIR / "PHASE1_SCOPE_REGISTER.csv"

    write_csv(inventory_csv, records, INVENTORY_FIELDS)
    with inventory_json.open("w", encoding="utf-8") as handle:
        json.dump(inventory_metadata, handle, ensure_ascii=False, separators=(",", ":"))
        handle.write("\n")
    structure_report.write_text(
        markdown_report(records, source_summaries, home_scope, generated_at),
        encoding="utf-8",
    )

    scope_rows = [
        {
            "source_id": summary["source_id"],
            "root_path": summary["root_path"],
            "exists": summary["exists"],
            "scan_mode": summary["scan_mode"],
            "file_count": summary["file_count"],
            "directory_count_best_effort": summary["directory_count_best_effort"],
            "bytes": summary["bytes"],
            "access_or_scan_errors": summary["access_or_scan_errors"],
            "git_tracked_count": summary["git_tracked_count"],
            "notes": summary["notes"],
        }
        for summary in source_summaries
    ]
    scope_rows.extend(
        {
            "source_id": "home_top_level_scope",
            "root_path": row["path"],
            "exists": True,
            "scan_mode": "scope-only",
            "file_count": "",
            "directory_count_best_effort": "",
            "bytes": "",
            "access_or_scan_errors": "",
            "git_tracked_count": "",
            "notes": row["notes"],
        }
        for row in home_scope
    )
    write_csv(
        scope_csv,
        scope_rows,
        [
            "source_id",
            "root_path",
            "exists",
            "scan_mode",
            "file_count",
            "directory_count_best_effort",
            "bytes",
            "access_or_scan_errors",
            "git_tracked_count",
            "notes",
        ],
    )

    print(f"wrote {inventory_csv}", file=sys.stderr)
    print(f"wrote {inventory_json}", file=sys.stderr)
    print(f"wrote {structure_report}", file=sys.stderr)
    print(f"wrote {scope_csv}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
