"""Build a complete, hashed inventory for the ``lsic`` government archive capture.

The source workspace is treated as read-only.  Every file is inventoried and
SHA-256 hashed.  Nonzero source bytes are selected for an additive migration,
with PDFs/HTML captures, text sidecars, and root-level indexes/metadata routed
to distinct archive layers.  Zero-byte entries remain represented in the
inventory but are deferred rather than being presented as complete originals.

This tool intentionally does not infer people, claims, evidence
classifications, or legal effect from filenames or file contents.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE_ROOT = Path(r"C:\Users\PlayNexus\lsic")
DEFAULT_INVENTORY_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY.csv"
)
DEFAULT_DUPLICATE_PATH = (
    SCRIPT_ROOT
    / "14_AUDITS_VALIDATION"
    / "DUPLICATE_ANALYSIS"
    / "BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_DUPLICATE_ANALYSIS.csv"
)
DEFAULT_METADATA_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY_METADATA.json"
)
CANONICAL_SOURCES_PATH = (
    SCRIPT_ROOT / "01_MASTER_INDEX" / "REGISTERS" / "sources.csv"
)
SCOPE_KEY = "LSIC"
SOURCE_SCOPE_ID = "lsic_government_archive"
INVENTORY_PREFIX = "WPC-LSIC-"

INVENTORY_FIELDS = [
    "source_inventory_id",
    "source_scope_id",
    "source_root",
    "source_relative_path",
    "source_absolute_path",
    "file_name",
    "extension",
    "file_type",
    "archive_layer",
    "provisional_disposition",
    "classification_basis",
    "copy_policy",
    "selection_status",
    "selection_reason",
    "size_bytes",
    "modified_utc",
    "sha256",
    "hash_status",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "duplicate_group",
    "duplicate_group_size",
    "flags",
]

DUPLICATE_FIELDS = [
    "sha256",
    "duplicate_group",
    "existing_canonical_member_count",
    "external_batch_member_count",
    "total_exact_hash_member_count",
    "existing_source_inventory_ids",
    "existing_destination_paths",
    "batch_relative_paths",
    "assessment",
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

# These root-level files are text extracted from or accompanying acquired
# public records.  The remaining root-level text files are URL/index/control
# material and are routed to acquisition provenance.
ROOT_TEXT_DERIVATIVES = {
    "deman.txt",
    "r1.txt",
    "r2.txt",
    "vicpol.txt",
}
VOLATILE_CRAWLER_FILES = {
    "inq-rank.txt",
    "tmp.html",
}


def normalise_path(path: Path | str) -> str:
    return str(path).replace("\\", "/")


def utc_iso(timestamp: float) -> str:
    return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def file_type(extension: str) -> str:
    if extension in DOCUMENT_EXTENSIONS:
        return "document-or-text"
    if extension in STRUCTURED_EXTENSIONS:
        return "structured-data"
    if extension == ".js":
        return "web-asset"
    if extension == ".sha256":
        return "hash-manifest"
    return "unknown"


def source_is_lfs_pointer(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            prefix = handle.read(200)
    except OSError:
        return False
    return prefix.startswith(b"version https://git-lfs.github.com/spec/v1")


def read_existing_hash_members(
    path: Path,
) -> tuple[dict[str, list[dict[str, str]]], dict[str, set[str]]]:
    if not path.is_file():
        return defaultdict(list), defaultdict(set)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    members: dict[str, list[dict[str, str]]] = defaultdict(list)
    groups: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        digest = row.get("sha256", "").strip().lower()
        if not digest:
            continue
        members[digest].append(row)
        group = row.get("duplicate_group", "").strip()
        if group and group != "UNKNOWN":
            groups[digest].add(group)
    return members, groups


def classify(
    relative: str,
    extension: str,
    size_bytes: int,
) -> tuple[str, str, str, str, str, str, list[str]]:
    """Return layer, disposition, basis, policy, selection, reason, flags."""

    lower = relative.lower()
    filename = Path(relative).name
    lower_name = filename.lower()
    flags = ["content-hash-recorded"]

    if size_bytes == 0:
        flags.append("zero-byte-incomplete")
        reason = (
            "zero-byte placeholder; the Operation Forest 40,000-record archive "
            "is not present and this entry is not treated as that archive"
            if lower_name == "prov-of.html"
            else "zero-byte/incomplete source entry; no complete document copy"
        )
        return (
            "quarantine-or-unclassified",
            "incomplete-or-runtime",
            "Zero-byte source entry cannot establish a complete original.",
            "retain at source; defer until completion/provenance review",
            "deferred-review",
            reason,
            flags,
        )

    if not lower.startswith("docs/") and lower_name in VOLATILE_CRAWLER_FILES:
        flags.append("volatile-crawler-workfile")
        return (
            "register-or-index",
            "excluded-generated-or-backup",
            (
                "Volatile crawler working file observed changing during the "
                "source acquisition; it is not treated as a completed "
                "government-document original."
            ),
            "retain at source; re-inventory after the crawler is stopped",
            "deferred-review",
            "volatile crawler work file; source changed during acquisition",
            flags,
        )

    flags.append("government-archive-workspace-capture")
    if lower.startswith("docs/") and extension == ".txt":
        flags.append("text-sidecar-derivative")
        return (
            "ocr-or-transcript",
            "preserve-derived",
            (
                "Text sidecar under the downloaded documents path; preserved as "
                "a derivative/readability aid and not treated as the PDF original."
            ),
            "preserve and copy after hash verification",
            "selected-for-copy",
            "selected nonzero text sidecar for controlled additive copy",
            flags,
        )

    if not lower.startswith("docs/") and lower_name in ROOT_TEXT_DERIVATIVES:
        flags.append("text-derivative")
        return (
            "ocr-or-transcript",
            "preserve-derived",
            (
                "Root-level transcript/text extraction accompanying the "
                "government archive capture."
            ),
            "preserve and copy after hash verification",
            "selected-for-copy",
            "selected nonzero root text derivative for controlled additive copy",
            flags,
        )

    if not lower.startswith("docs/") and extension in {
        ".json",
        ".xml",
        ".tsv",
        ".sha256",
    }:
        flags.append("capture-index-or-metadata")
        return (
            "register-or-index",
            "preserve-provenance",
            (
                "Root-level structured response, index, XML capture, or hash "
                "manifest preserved as acquisition provenance."
            ),
            "preserve and copy after hash verification",
            "selected-for-copy",
            "selected nonzero index/metadata file for controlled additive copy",
            flags,
        )

    if not lower.startswith("docs/") and extension == ".txt":
        flags.append("capture-index-or-control-text")
        return (
            "register-or-index",
            "preserve-provenance",
            (
                "Root-level URL list, manifest, control list, correspondence, "
                "or other acquisition-support text preserved as provenance."
            ),
            "preserve and copy after hash verification",
            "selected-for-copy",
            "selected nonzero acquisition-support text for controlled additive copy",
            flags,
        )

    if lower.startswith("docs/") and extension == ".pdf":
        flags.append("pdf-original-candidate")
    if extension in {".html", ".htm"}:
        flags.append("html-capture")
    if lower.startswith("docs/"):
        basis = (
            "Nonzero downloaded document capture under the government archive "
            "workspace docs path; source bytes and relative path are preserved."
        )
    else:
        basis = (
            "Nonzero root-level page or web-asset capture accompanying the "
            "government archive workspace; source bytes are preserved."
        )
    return (
        "source-or-evidence",
        "preserve-central-candidate",
        basis,
        "preserve and copy after hash verification",
        "selected-for-copy",
        "selected nonzero source capture for controlled additive copy",
        flags,
    )


def write_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def existing_inventory_ids() -> tuple[dict[str, str], int]:
    """Preserve LSIC IDs already allocated by an earlier reviewed pass.

    The first canonical register pass may have allocated IDs before a later
    source extraction added sidecars.  IDs therefore follow the preserved
    source-relative path, not the current sorted-file position.  If a prior
    generated register contains a duplicate from an interrupted regeneration,
    its first occurrence is the preserved allocation.
    """

    if not CANONICAL_SOURCES_PATH.is_file():
        return {}, 1
    by_relative: dict[str, str] = {}
    numbers: list[int] = []
    with CANONICAL_SOURCES_PATH.open(
        "r", encoding="utf-8-sig", newline=""
    ) as handle:
        for row in csv.DictReader(handle):
            inventory_id = row.get("source_inventory_id", "")
            if not inventory_id.startswith(INVENTORY_PREFIX):
                continue
            match = re.fullmatch(r"WPC-LSIC-(\d+)", inventory_id)
            if match:
                numbers.append(int(match.group(1)))
            relative = row.get("source_relative_path", "")
            if relative and relative not in by_relative:
                by_relative[relative] = inventory_id
    return by_relative, max(numbers, default=0) + 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--inventory-path", type=Path, default=DEFAULT_INVENTORY_PATH)
    parser.add_argument("--duplicate-path", type=Path, default=DEFAULT_DUPLICATE_PATH)
    parser.add_argument("--metadata-path", type=Path, default=DEFAULT_METADATA_PATH)
    args = parser.parse_args()

    source_root = args.source_root.resolve()
    if not source_root.is_dir():
        raise SystemExit(f"Source root does not exist or is not a directory: {source_root}")

    files: list[Path] = []
    for current, directories, names in os.walk(source_root, topdown=True, followlinks=False):
        directories[:] = sorted(directory for directory in directories if directory != ".git")
        for name in sorted(names):
            path = Path(current) / name
            if path.is_file():
                files.append(path)
    files.sort(key=lambda path: path.relative_to(source_root).as_posix().lower())

    generated_utc = datetime.now(timezone.utc).isoformat()
    preserved_ids, next_new_id = existing_inventory_ids()
    records: list[dict[str, object]] = []
    for number, path in enumerate(files, start=1):
        relative = path.relative_to(source_root).as_posix()
        inventory_id = preserved_ids.get(relative)
        if not inventory_id:
            inventory_id = f"{INVENTORY_PREFIX}{next_new_id:06d}"
            next_new_id += 1
        extension = path.suffix.lower()
        try:
            stat_result = path.stat()
            size_bytes = stat_result.st_size
            digest = sha256_file(path)
            hash_status = "sha256-verified"
            modified_utc = utc_iso(stat_result.st_mtime)
        except OSError as error:
            size_bytes = ""
            digest = ""
            hash_status = f"hash-error:{type(error).__name__}"
            modified_utc = ""
            layer = "quarantine-or-unclassified"
            disposition = "hash-error"
            basis = "Source hash failed; no migration copy is permitted."
            policy = "retain at source; review hash error"
            selection = "deferred-review"
            reason = f"source hash failed; migration deferred: {type(error).__name__}"
            flags = ["hash-error"]
            lfs_pointer = False
        else:
            (
                layer,
                disposition,
                basis,
                policy,
                selection,
                reason,
                flags,
            ) = classify(relative, extension, int(size_bytes))
            lfs_pointer = source_is_lfs_pointer(path)
            if lfs_pointer:
                flags.append("source-lfs-pointer")

        records.append(
            {
                "source_inventory_id": inventory_id,
                "source_scope_id": SOURCE_SCOPE_ID,
                "source_root": normalise_path(source_root),
                "source_relative_path": relative,
                "source_absolute_path": normalise_path(path),
                "file_name": path.name,
                "extension": extension or "[no-extension]",
                "file_type": file_type(extension),
                "archive_layer": layer,
                "provisional_disposition": disposition,
                "classification_basis": basis,
                "copy_policy": policy,
                "selection_status": selection,
                "selection_reason": reason,
                "size_bytes": size_bytes,
                "modified_utc": modified_utc,
                "sha256": digest,
                "hash_status": hash_status,
                "source_lfs_tracked": False,
                "source_lfs_pointer": lfs_pointer,
                "duplicate_group": "",
                "duplicate_group_size": "",
                "flags": ";".join(sorted(set(flags))),
            }
        )

    existing_by_hash, existing_groups = read_existing_hash_members(
        CANONICAL_SOURCES_PATH
    )
    by_hash: dict[str, list[dict[str, object]]] = defaultdict(list)
    for record in records:
        digest = str(record["sha256"]).lower()
        if digest:
            by_hash[digest].append(record)

    duplicate_rows: list[dict[str, object]] = []
    for digest, batch_members in sorted(by_hash.items()):
        existing_members = existing_by_hash.get(digest, [])
        if not existing_members and len(batch_members) < 2:
            continue
        known_groups = sorted(existing_groups.get(digest, set()))
        group = (
            known_groups[0]
            if len(known_groups) == 1
            else f"DUP-WPC-LSIC-{digest[:16]}"
        )
        total_members = len(existing_members) + len(batch_members)
        for record in batch_members:
            record["duplicate_group"] = group
            record["duplicate_group_size"] = total_members
            flags = set(str(record["flags"]).split(";"))
            flags.add("exact-hash-duplicate")
            record["flags"] = ";".join(sorted(flag for flag in flags if flag))
        duplicate_rows.append(
            {
                "sha256": digest,
                "duplicate_group": group,
                "existing_canonical_member_count": len(existing_members),
                "external_batch_member_count": len(batch_members),
                "total_exact_hash_member_count": total_members,
                "existing_source_inventory_ids": ";".join(
                    row.get("source_inventory_id", "") for row in existing_members
                ),
                "existing_destination_paths": ";".join(
                    row.get("destination_path", "") for row in existing_members
                ),
                "batch_relative_paths": ";".join(
                    str(row["source_relative_path"]) for row in batch_members
                ),
                "assessment": (
                    "Exact SHA-256 match retained as separate provenance; no "
                    "source or destination was collapsed."
                ),
            }
        )

    write_csv(args.inventory_path, INVENTORY_FIELDS, records)
    write_csv(args.duplicate_path, DUPLICATE_FIELDS, duplicate_rows)
    args.metadata_path.parent.mkdir(parents=True, exist_ok=True)
    zero_byte_paths = [
        str(row["source_relative_path"])
        for row in records
        if str(row["size_bytes"]) == "0"
    ]
    metadata = {
        "inventory_version": "whole-pc-lsic-government-archive-2026-12-06",
        "generated_utc": generated_utc,
        "source_scope_id": SOURCE_SCOPE_ID,
        "source_root": normalise_path(source_root),
        "operation": "read-only complete inventory with SHA-256 hashing",
        "source_files_changed": False,
        "record_count": len(records),
        "selection_counts": dict(
            Counter(str(row["selection_status"]) for row in records)
        ),
        "archive_layer_counts": dict(
            Counter(str(row["archive_layer"]) for row in records)
        ),
        "extension_counts": dict(Counter(str(row["extension"]) for row in records)),
        "hash_status_counts": dict(Counter(str(row["hash_status"]) for row in records)),
        "duplicate_group_count": len(duplicate_rows),
        "zero_byte_count": len(zero_byte_paths),
        "zero_byte_relative_paths": zero_byte_paths,
        "volatile_deferred_relative_paths": [
            str(row["source_relative_path"])
            for row in records
            if "volatile-crawler-workfile" in str(row["flags"])
        ],
        "duplicate_analysis_path": normalise_path(args.duplicate_path),
    }
    args.metadata_path.write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Inventoried {len(records):,} files from {source_root}")
    print(f"Selection: {dict(Counter(str(row['selection_status']) for row in records))}")
    print(f"Archive layers: {dict(Counter(str(row['archive_layer']) for row in records))}")
    print(f"Zero-byte entries: {len(zero_byte_paths):,}")
    print(f"Duplicate groups involving the batch: {len(duplicate_rows):,}")
    print(f"Wrote {args.inventory_path}")
    print(f"Wrote {args.duplicate_path}")
    print(f"Wrote {args.metadata_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
