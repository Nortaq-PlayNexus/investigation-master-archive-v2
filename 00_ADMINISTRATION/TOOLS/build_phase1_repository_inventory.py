"""Build a read-only inventory of the existing archive repository.

The script inventories the existing private archive checkout and writes
metadata-only outputs to the new structure-first repository. It never copies,
moves, renames, deletes, or rewrites files under the source checkout.

LFS pointer files are represented using their declared source size and LFS
SHA-256 object ID. The pointer's small working-tree size is recorded
separately so that a checkout made with LFS smudge disabled is not mistaken
for the original evidence size.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE_ROOT = Path(
    os.environ.get(
        "INVESTIGATION_ARCHIVE_SOURCE",
        r"C:\Users\PlayNexus\investigation-master-archive-publish",
    )
)

INVENTORY_FIELDS = [
    "inventory_id",
    "repository_relative_path",
    "absolute_path",
    "git_tracked",
    "file_name",
    "extension",
    "file_type",
    "archive_layer",
    "register_or_index_candidate",
    "provisional_disposition",
    "size_bytes",
    "working_tree_size_bytes",
    "modified_utc",
    "sha256",
    "hash_status",
    "lfs_tracked",
    "lfs_pointer",
    "lfs_declared_size_bytes",
    "duplicate_group",
    "duplicate_group_size",
    "schema_fields",
    "flags",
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
STRUCTURED_EXTENSIONS = {
    ".csv",
    ".tsv",
    ".json",
    ".jsonl",
    ".ndjson",
    ".yaml",
    ".yml",
}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp", ".gif", ".bmp"}
MEDIA_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".mp4", ".mov", ".avi", ".mkv"}
ARCHIVE_EXTENSIONS = {".zip", ".7z", ".tar", ".gz", ".rar", ".zst", ".lcpdf"}
EXECUTABLE_EXTENSIONS = {".exe", ".msi", ".dll", ".bin", ".iso"}

SENSITIVE_TOKENS = {
    "address",
    "child",
    "children",
    "coroner",
    "coronial",
    "family",
    "foi",
    "medical",
    "patient",
    "police",
    "private",
    "secret",
    "sensitive",
    "victim",
    "witness",
}

LFS_POINTER_PREFIX = b"version https://git-lfs.github.com/spec/v1"


def iso_utc(timestamp: float) -> str:
    return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()


def relative_path(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def normalise_git_path(value: str) -> str:
    return value.replace("\\", "/")


def run_git(root: Path, arguments: list[str]) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), *arguments],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, subprocess.CalledProcessError):
        return ""
    return result.stdout.strip()


def tracked_paths(root: Path) -> set[str]:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=True,
            capture_output=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return set()
    return {
        normalise_git_path(item.decode("utf-8", errors="replace"))
        for item in result.stdout.split(b"\0")
        if item
    }


def lfs_tracked_paths(root: Path) -> set[str]:
    output = run_git(root, ["lfs", "ls-files", "--name-only"])
    return {
        normalise_git_path(line.strip())
        for line in output.splitlines()
        if line.strip()
    }


def iter_files(root: Path) -> Iterable[Path]:
    for current, directories, files in os.walk(root, topdown=True, followlinks=False):
        directories[:] = sorted(
            directory for directory in directories if directory.lower() != ".git"
        )
        for filename in sorted(files):
            yield Path(current) / filename


def file_type(extension: str) -> str:
    if extension in DOCUMENT_EXTENSIONS:
        return "document-or-text"
    if extension in STRUCTURED_EXTENSIONS:
        return "structured-data"
    if extension in IMAGE_EXTENSIONS:
        return "image"
    if extension in MEDIA_EXTENSIONS:
        return "audio-video"
    if extension in ARCHIVE_EXTENSIONS:
        return "archive-container"
    if extension in EXECUTABLE_EXTENSIONS:
        return "executable-or-binary"
    return "other"


def read_lfs_pointer(path: Path) -> tuple[str, int] | None:
    try:
        sample = path.read_bytes()[:2048]
    except OSError:
        return None
    if not sample.startswith(LFS_POINTER_PREFIX):
        return None
    oid_match = re.search(rb"(?m)^oid sha256:([0-9a-f]{64})$", sample)
    size_match = re.search(rb"(?m)^size ([0-9]+)$", sample)
    if not oid_match or not size_match:
        return None
    return oid_match.group(1).decode("ascii"), int(size_match.group(1))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def structured_fields(path: Path, extension: str, is_lfs_pointer: bool) -> str:
    if is_lfs_pointer or extension not in STRUCTURED_EXTENSIONS:
        return ""
    if path.stat().st_size > 25 * 1024 * 1024:
        return "SKIPPED_OVER_25MiB"
    try:
        if extension in {".csv", ".tsv"}:
            with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
                row = next(csv.reader(handle, delimiter="\t" if extension == ".tsv" else ","), [])
            return "|".join(str(value).strip() for value in row[:80])
        sample = path.read_text(encoding="utf-8-sig", errors="replace")[:256 * 1024]
        if extension in {".jsonl", ".ndjson"}:
            first = next((line for line in sample.splitlines() if line.strip()), "")
            value = json.loads(first) if first else {}
        else:
            value = json.loads(sample) if sample.lstrip() else {}
        if isinstance(value, dict):
            return "|".join(str(key) for key in list(value)[:80])
        if isinstance(value, list) and value and isinstance(value[0], dict):
            return "|".join(str(key) for key in list(value[0])[:80])
        return "[non-object JSON]"
    except (OSError, UnicodeError, json.JSONDecodeError, StopIteration):
        return "UNREADABLE_OR_NONSTANDARD"


def path_tokens(relative: str) -> set[str]:
    return {
        token
        for component in relative.lower().replace("-", "_").split("/")
        for token in component.split("_")
        if token
    }


def classify_path(relative: str, extension: str) -> tuple[str, str, str, list[str]]:
    lower = relative.lower()
    tokens = path_tokens(relative)
    flags: list[str] = []

    if any(
        marker in lower
        for marker in (
            "/01_originals/",
            "/02_raw_evidence/",
            "/11_raw_documents/",
            "/extracted_originals/",
            "/sources/",
            "/source/",
            "/evidence/",
            "/attachments/",
            "/media/",
        )
    ):
        layer = "source-or-evidence"
        disposition = "preserve-central-candidate"
    elif "/03_registers/" in lower or any(
        token in lower for token in ("_register.", "register_", "manifest", "crossref", "cross_ref")
    ):
        layer = "register-or-index"
        disposition = "preserve-register"
    elif "/04_reports/" in lower or any(
        token in lower
        for token in ("report", "summary", "gap", "priority", "status", "reconciliation")
    ):
        layer = "derived-research-or-report"
        disposition = "preserve-derived"
    elif "/05_dashboard/" in lower:
        layer = "generated-dashboard"
        disposition = "preserve-derived"
        flags.append("generated-or-presentation")
    elif "/06_security/" in lower:
        layer = "security-and-control"
        disposition = "restricted-review"
    elif "/07_validation/" in lower or "/14_audits_validation/" in lower:
        layer = "audit-and-validation"
        disposition = "preserve-audit"
    elif "/tools/" in lower or "\\tools\\" in lower or extension in {".ps1", ".py", ".js", ".mjs"}:
        layer = "tool-or-script"
        disposition = "preserve-tool"
    elif "/10_config/" in lower:
        layer = "configuration"
        disposition = "preserve-configuration"
    elif "/99_quarantine/" in lower or "unclassified" in lower:
        layer = "quarantine-or-unclassified"
        disposition = "review-required"
        flags.append("unclassified-or-quarantined-path")
    else:
        layer = "repository-administration"
        disposition = "review-required"
        flags.append("top-level-or-unassigned-path")

    if extension in ARCHIVE_EXTENSIONS:
        flags.append("archive-container-not-opened")
    if tokens & SENSITIVE_TOKENS:
        flags.append("sensitive-topic-path-candidate")
    if extension in IMAGE_EXTENSIONS | MEDIA_EXTENSIONS:
        flags.append("binary-or-media")
    return layer, disposition, "register-or-index" if layer == "register-or-index" else "", flags


def register_candidate(relative: str, filename: str, layer: str) -> str:
    lower = f"{relative}/{filename}".lower()
    if layer != "register-or-index":
        return ""
    if "duplicate" in lower:
        return "duplicate-register"
    if "exclusion" in lower:
        return "exclusion-register"
    if "evidence" in lower:
        return "evidence-register"
    if "relationship" in lower:
        return "relationship-register"
    if "claim" in lower or "allegation" in lower:
        return "claim-register"
    if "source" in lower or "acquisition" in lower:
        return "source-register"
    if "phase" in lower:
        return "phase-register"
    if "timeline" in lower or "chronolog" in lower:
        return "event-or-timeline-register"
    if "manifest" in lower:
        return "manifest"
    if "validation" in lower or "hash" in lower:
        return "validation-or-hash-index"
    return "register-or-index"


def inventory_record(
    inventory_number: int,
    path: Path,
    root: Path,
    tracked: set[str],
    lfs_tracked: set[str],
) -> dict[str, object]:
    relative = relative_path(path, root)
    extension = path.suffix.lower()
    stat_result = path.stat()
    pointer = read_lfs_pointer(path)
    is_lfs_tracked = relative in lfs_tracked
    layer, disposition, _, flags = classify_path(relative, extension)
    if pointer:
        source_hash, declared_size = pointer
        hash_status = "lfs_oid_source_hash"
        source_size = declared_size
        flags.append("lfs-pointer-working-tree")
    else:
        if is_lfs_tracked:
            flags.append("lfs-tracked-hydrated-working-tree")
        try:
            source_hash = sha256_file(path)
            hash_status = (
                "lfs_tracked_hydrated_hash"
                if is_lfs_tracked
                else "hashed-working-tree"
            )
            source_size = stat_result.st_size
        except OSError as error:
            source_hash = ""
            hash_status = f"hash-error:{type(error).__name__}"
            source_size = stat_result.st_size
            flags.append("hash-error")

    if not tracked.__contains__(relative):
        flags.append("untracked-working-tree-file")

    schema = structured_fields(path, extension, pointer is not None)
    return {
        "inventory_id": f"REP-{inventory_number:06d}",
        "repository_relative_path": relative,
        "absolute_path": str(path).replace("\\", "/"),
        "git_tracked": relative in tracked,
        "file_name": path.name,
        "extension": extension or "[no-extension]",
        "file_type": file_type(extension),
        "archive_layer": layer,
        "register_or_index_candidate": register_candidate(relative, path.name, layer),
        "provisional_disposition": disposition,
        "size_bytes": source_size,
        "working_tree_size_bytes": stat_result.st_size,
        "modified_utc": iso_utc(stat_result.st_mtime),
        "sha256": source_hash,
        "hash_status": hash_status,
        "lfs_tracked": is_lfs_tracked,
        "lfs_pointer": pointer is not None,
        "lfs_declared_size_bytes": pointer[1] if pointer else "",
        "duplicate_group": "",
        "duplicate_group_size": "",
        "schema_fields": schema,
        "flags": ";".join(sorted(set(flags))),
    }


def add_duplicate_groups(records: list[dict[str, object]]) -> dict[str, list[dict[str, object]]]:
    by_hash: dict[str, list[dict[str, object]]] = defaultdict(list)
    for record in records:
        digest = str(record["sha256"])
        if digest:
            by_hash[digest].append(record)
    duplicate_sets = {
        digest: rows for digest, rows in by_hash.items() if len(rows) > 1
    }
    for group_number, digest in enumerate(sorted(duplicate_sets), start=1):
        rows = duplicate_sets[digest]
        group_id = f"DUP-{group_number:06d}"
        for record in rows:
            record["duplicate_group"] = group_id
            record["duplicate_group_size"] = len(rows)
            current_flags = set(str(record["flags"]).split(";")) if record["flags"] else set()
            current_flags.add("exact-hash-duplicate")
            record["flags"] = ";".join(sorted(flag for flag in current_flags if flag))
    return duplicate_sets


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=INVENTORY_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def markdown_list(values: list[str], limit: int = 100) -> str:
    if not values:
        return "- None identified by path or filename."
    lines = [f"- `{value}`" for value in values[:limit]]
    if len(values) > limit:
        lines.append(f"- ... and {len(values) - limit:,} more; see the CSV/JSON inventory.")
    return "\n".join(lines)


def build_report(
    records: list[dict[str, object]],
    duplicate_sets: dict[str, list[dict[str, object]]],
    source_root: Path,
    generated_at: str,
    head: str,
    remote: str,
    clean: bool,
) -> str:
    total_size = sum(int(record["size_bytes"]) for record in records)
    working_size = sum(int(record["working_tree_size_bytes"]) for record in records)
    extensions = Counter(str(record["extension"]) for record in records)
    file_types = Counter(str(record["file_type"]) for record in records)
    layers = Counter(str(record["archive_layer"]) for record in records)
    dispositions = Counter(str(record["provisional_disposition"]) for record in records)
    flags = Counter(
        flag
        for record in records
        for flag in str(record["flags"]).split(";")
        if flag
    )
    tracked_count = sum(bool(record["git_tracked"]) for record in records)
    lfs_count = sum(bool(record["lfs_pointer"]) for record in records)
    lfs_tracked_count = sum(bool(record["lfs_tracked"]) for record in records)
    hash_errors = [record["repository_relative_path"] for record in records if str(record["hash_status"]).startswith("hash-error")]
    pdfs = [record["repository_relative_path"] for record in records if record["extension"] == ".pdf"]
    structured = [
        record["repository_relative_path"]
        for record in records
        if record["extension"] in STRUCTURED_EXTENSIONS
    ]
    reports = [
        record["repository_relative_path"]
        for record in records
        if record["archive_layer"] == "derived-research-or-report"
    ]
    legal_or_case = [
        record["repository_relative_path"]
        for record in records
        if re.search(
            r"(?i)(court|case|proceeding|judgment|inquest|coroner|legal|police|foi|tribunal)",
            str(record["repository_relative_path"]),
        )
    ]
    cross_refs = [
        record["repository_relative_path"]
        for record in records
        if re.search(r"(?i)(cross.?ref|relationship|claim|allegation|evidence|source|link)",
                     str(record["repository_relative_path"]))
    ]
    unclassified = [
        record["repository_relative_path"]
        for record in records
        if record["provisional_disposition"] == "review-required"
    ]
    register_records = [
        record
        for record in records
        if record["archive_layer"] == "register-or-index"
    ]
    register_lines = []
    for record in register_records:
        fields = record["schema_fields"] or "header not read (LFS pointer or non-tabular)"
        register_lines.append(
            f"| `{record['repository_relative_path']}` | `{record['register_or_index_candidate']}` | `{fields}` |"
        )
    if not register_lines:
        register_lines.append("| None | — | — |")

    top_level = Counter(
        str(record["repository_relative_path"]).split("/", 1)[0]
        for record in records
    )
    top_level_lines = "\n".join(
        f"| `{name}` | {count:,} |" for name, count in top_level.most_common()
    )
    extension_lines = "\n".join(
        f"| `{name}` | {count:,} |" for name, count in extensions.most_common(25)
    )
    layer_lines = "\n".join(
        f"| `{name}` | {count:,} |" for name, count in layers.most_common()
    )
    disposition_lines = "\n".join(
        f"| `{name}` | {count:,} |" for name, count in dispositions.most_common()
    )
    duplicate_examples = []
    for digest, rows in sorted(
        duplicate_sets.items(), key=lambda item: (-len(item[1]), item[0])
    )[:25]:
        names = "; ".join(str(row["repository_relative_path"]) for row in rows[:8])
        if len(rows) > 8:
            names += f"; ... ({len(rows) - 8} more)"
        duplicate_examples.append(f"| `{digest}` | {len(rows)} | {names} |")
    duplicate_table = "\n".join(duplicate_examples) or "| None identified | 0 | — |"

    architecture = [
        "00_ADMINISTRATION",
        "01_MASTER_INDEX",
        "02_PEOPLE",
        "03_ORGANISATIONS",
        "04_LOCATIONS_PROPERTIES",
        "05_RELATIONSHIPS_NETWORKS",
        "06_CASES_EVENTS",
        "07_DOCUMENT_ARCHIVE",
        "08_LEGAL_RECORDS",
        "09_GOVERNMENT_RECORDS",
        "10_MEDIA_ARCHIVE",
        "11_RESEARCH_ANALYSIS",
        "12_EVIDENCE_CROSS_REFERENCES",
        "13_ACQUISITION_LOGS",
        "14_AUDITS_VALIDATION",
        "15_EXPORTS_REPORTS",
        "99_QUARANTINE",
    ]

    return f"""# Master Archive Phase 1 — Repository Structure Report

- **Generated UTC:** `{generated_at}`
- **Source repository:** `{source_root.as_posix()}`
- **Source HEAD:** `{head or 'UNKNOWN'}`
- **Source working tree clean at inventory time:** `{clean}`
- **Files inventoried:** **{len(records):,}**
- **Declared/source bytes:** **{total_size:,}**
- **Working-tree bytes:** **{working_size:,}**
- **Git-tracked files:** **{tracked_count:,}**
- **LFS-tracked files:** **{lfs_tracked_count:,}**
- **LFS pointer files in the checkout:** **{lfs_count:,}**
- **Hash errors:** **{len(hash_errors):,}**
- **Migration status:** `NOT STARTED`
- **Source mutation:** `NONE`
- **Remote observed:** `{remote or 'UNKNOWN'}`

## Scope and finding

This is a read-only inventory of the existing private archive checkout. It
does not move, rename, delete, overwrite, or reinterpret any existing file.
The source archive already contains a preservation-oriented `MASTER_ARCHIVE`
tree with phase snapshots, raw evidence candidates, registers, reports,
security controls, validation outputs, dashboard material, configuration,
tools, and migration provenance. The new repository contains only the
structure scaffold at this stage.

The source checkout uses Git LFS for large phase archives and source
documents. Where the checkout contains an LFS pointer rather than hydrated
bytes, the inventory records the LFS object SHA-256 and declared source size,
and separately records the pointer's working-tree size. Those rows are not
treated as ordinary 134-byte documents.

## Existing top-level structure

| Top-level path | Files |
|---|---:|
{top_level_lines}

## File profile

| File type | Files |
|---|---:|
{chr(10).join(f'| `{name}` | {count:,} |' for name, count in file_types.most_common())}

### Extensions

| Extension | Files |
|---|---:|
{extension_lines}

## Archive layers

| Provisional layer | Files |
|---|---:|
{layer_lines}

These are archive-organisation labels, not investigative classifications.

## Provisional dispositions

| Disposition | Files |
|---|---:|
{disposition_lines}

## Registers and cross-reference systems

The existing archive contains the following register/index candidates. Header
fields are shown where safely readable; no register row was changed.

| Path | Candidate type | Header/schema hint |
|---|---|---|
{chr(10).join(register_lines)}

Cross-reference and semantic candidates identified by path/filename:

{markdown_list(cross_refs)}

## Documents, reports, legal material, and evidence systems

- **PDF documents:** {len(pdfs):,}; see the inventory for each path, hash status,
  LFS status, and declared size.
- **CSV/JSON/JSONL/YAML structured files:** {len(structured):,}.
- **Derived reports, summaries, and research outputs:** {len(reports):,}.
- **Court/case/legal/inquest/government-reference candidates:** {len(legal_or_case):,}.
- **Evidence/source/provenance/manifest candidates:** identified through the
  register and path indexes above; they remain in their existing locations.

Legal and case-reference examples:

{markdown_list(legal_or_case)}

Report and research outputs:

{markdown_list(reports)}

## Duplicate assessment

Exact duplicate groups were calculated from ordinary-file SHA-256 values and
LFS object SHA-256 values. Duplicate membership is evidence for reconciliation,
not permission to delete or collapse files.

- **Duplicate hash groups:** {len(duplicate_sets):,}
- **Files in duplicate groups:** {sum(len(rows) for rows in duplicate_sets.values()):,}

| SHA-256 | Members | Example paths |
|---|---:|---|
{duplicate_table}

## Unclassified and review-required material

The following rows are provisionally review-required because their path does
not establish a safe archive layer or because they are top-level control
material. This label is not `NOT ESTABLISHED` and is not an investigative
conclusion.

- **Review-required rows:** {len(unclassified):,}
- **Sensitive-topic path flags:** {flags['sensitive-topic-path-candidate']:,}
- **Archive containers not opened:** {flags['archive-container-not-opened']:,}
- **Generated/presentation flags:** {flags['generated-or-presentation']:,}

{markdown_list(unclassified)}

## Proposed destination architecture

The new private repository has been created with the following structure-only
scaffold. No source files have been migrated:

```text
{chr(10).join(architecture)}
```

The detailed directory contracts are in `ARCHITECTURE.md` and each
top-level `README.md`. The central document archive is the only intended
canonical document location; entity profiles reference document IDs instead
of duplicating files.

## Phase 1 limitations

- File relevance and entity identity were not inferred from filenames.
- Existing classifications were not changed.
- Source content was not copied into the new repository.
- LFS pointers were not hydrated; their declared sizes and object hashes were
  retained.
- Archive containers were not opened or restructured.
- No claims, relationships, people, organisations, locations, or cases were
  newly asserted.
- A later migration requires a reviewed map, source-by-source provenance,
  privacy review, and hash reconciliation.

## Required review decisions

1. Confirm the proposed directory contracts and permanent-ID policy.
2. Approve which existing records qualify for each master register.
3. Approve privacy and local-only handling for sensitive material.
4. Approve Git LFS/external storage boundaries for original evidence.
5. Review duplicate groups and unresolved/unclassified rows.
6. Only then authorize a controlled migration map and register population.
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--output-root", type=Path, default=SCRIPT_ROOT)
    args = parser.parse_args()
    source_root = args.source_root.resolve()
    output_root = args.output_root.resolve()
    if not source_root.exists():
        raise SystemExit(f"Source root does not exist: {source_root}")
    output_root.mkdir(parents=True, exist_ok=True)

    generated_at = datetime.now(timezone.utc).isoformat()
    tracked = tracked_paths(source_root)
    lfs_tracked = lfs_tracked_paths(source_root)
    records: list[dict[str, object]] = []
    for number, path in enumerate(iter_files(source_root), start=1):
        try:
            records.append(inventory_record(number, path, source_root, tracked, lfs_tracked))
        except OSError as error:
            relative = relative_path(path, source_root)
            records.append(
                {
                    "inventory_id": f"REP-{number:06d}",
                    "repository_relative_path": relative,
                    "absolute_path": str(path).replace("\\", "/"),
                    "git_tracked": relative in tracked,
                    "file_name": path.name,
                    "extension": path.suffix.lower() or "[no-extension]",
                    "file_type": "unreadable",
                    "archive_layer": "unreadable",
                    "register_or_index_candidate": "",
                    "provisional_disposition": "review-required",
                    "size_bytes": "",
                    "working_tree_size_bytes": "",
                    "modified_utc": "",
                    "sha256": "",
                    "hash_status": f"read-error:{type(error).__name__}",
                    "lfs_tracked": relative in lfs_tracked,
                    "lfs_pointer": False,
                    "lfs_declared_size_bytes": "",
                    "duplicate_group": "",
                    "duplicate_group_size": "",
                    "schema_fields": "",
                    "flags": "read-error",
                }
            )

    records.sort(key=lambda row: str(row["repository_relative_path"]).lower())
    duplicate_sets = add_duplicate_groups(records)
    inventory_csv = output_root / "MASTER_ARCHIVE_INVENTORY.csv"
    inventory_json = output_root / "MASTER_ARCHIVE_INVENTORY.json"
    report_path = output_root / "MASTER_ARCHIVE_STRUCTURE_REPORT.md"
    write_csv(inventory_csv, records)

    metadata = {
        "inventory_version": "repository-phase1-2026-12-03",
        "generated_utc": generated_at,
        "source_root": str(source_root).replace("\\", "/"),
        "source_head": run_git(source_root, ["rev-parse", "HEAD"]),
        "source_remote": run_git(source_root, ["remote", "get-url", "origin"]),
        "lfs_tracked_count": len(lfs_tracked),
        "source_working_tree_clean": not bool(run_git(source_root, ["status", "--porcelain"])),
        "operation": "read-only repository inventory",
        "source_files_changed": False,
        "migration_started": False,
        "records": records,
        "duplicate_groups": [
            {
                "sha256": digest,
                "member_count": len(rows),
                "paths": [row["repository_relative_path"] for row in rows],
            }
            for digest, rows in sorted(duplicate_sets.items())
        ],
    }
    with inventory_json.open("w", encoding="utf-8") as handle:
        json.dump(metadata, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    report_path.write_text(
        build_report(
            records=records,
            duplicate_sets=duplicate_sets,
            source_root=source_root,
            generated_at=generated_at,
            head=metadata["source_head"],
            remote=metadata["source_remote"],
            clean=metadata["source_working_tree_clean"],
        ),
        encoding="utf-8",
    )
    print(f"Inventoried {len(records):,} files from {source_root}")
    print(f"Duplicate groups: {len(duplicate_sets):,}")
    print(f"Wrote {inventory_csv}")
    print(f"Wrote {inventory_json}")
    print(f"Wrote {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
