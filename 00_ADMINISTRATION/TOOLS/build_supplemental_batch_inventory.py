"""Build a hashed inventory for one explicitly selected external source root.

This is the supplemental counterpart to ``build_phase1_repository_inventory``.
It is deliberately scope-limited: it hashes the selected source root, records
every file found, and marks only the requested path subset as eligible for the
following controlled copy step.  It never changes the source root.

The output uses a distinct ``source_inventory_id`` namespace so that the
canonical source/document register can append these rows without rewriting the
legacy repository inventory.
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
DEFAULT_SOURCE_ROOT = Path(
    r"C:\Users\PlayNexus\ASSANGE_HAMILTON_BYRNE_4TH_SESSION_2026-12-03"
)
DEFAULT_INVENTORY_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "WHOLE_PC_ASSANGE_SESSION_INVENTORY.csv"
)
DEFAULT_DUPLICATE_PATH = (
    SCRIPT_ROOT
    / "14_AUDITS_VALIDATION"
    / "DUPLICATE_ANALYSIS"
    / "BATCH_E_WHOLE_PC_ASSANGE_SOURCES_DUPLICATE_ANALYSIS.csv"
)
DEFAULT_METADATA_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "WHOLE_PC_ASSANGE_SESSION_INVENTORY_METADATA.json"
)
DEFAULT_DEFERRED_RELATIVES = [
    "sources/ug_test.txt",
    "sources/guardian_2010-07-25_profile_wayback.html",
    "sources/guardian_2011-01-30_profile_wayback.html",
    "sources/guardian_2011-02-05_reveal-everything_wayback.html",
    "sources/guardian_2011-07-15_father-interview_wayback.html",
    "sources/guardian_2012-08-24_who-is-julian-assange_wayback.html",
    "sources/underground_dreyfus_readingroo.txt",
]
SENSITIVITY_DEFER_REASONS = {
    "sources/guardian_2010-07-25_profile_wayback.html": (
        "local-only: Wayback replay token metadata identified during sensitivity review"
    ),
    "sources/guardian_2011-01-30_profile_wayback.html": (
        "local-only: Wayback replay token metadata identified during sensitivity review"
    ),
    "sources/guardian_2011-02-05_reveal-everything_wayback.html": (
        "local-only: Wayback replay token metadata identified during sensitivity review"
    ),
    "sources/guardian_2011-07-15_father-interview_wayback.html": (
        "local-only: Wayback replay token metadata identified during sensitivity review"
    ),
    "sources/guardian_2012-08-24_who-is-julian-assange_wayback.html": (
        "local-only: Wayback replay token metadata identified during sensitivity review"
    ),
    "sources/underground_dreyfus_readingroo.txt": (
        "local-only: password strings identified during sensitivity review; values not reproduced"
    ),
    "docs/ff90fc0c53d7d8bf0920.json": (
        "local-only: harvester sensitivity markers identify classified/PII content; values not reproduced"
    ),
}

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
DATABASE_EXTENSIONS = {".db", ".sqlite", ".sqlite3", ".duckdb"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp", ".gif", ".bmp"}
MEDIA_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".mp4", ".mov", ".avi", ".mkv"}
ARCHIVE_EXTENSIONS = {".zip", ".7z", ".tar", ".gz", ".rar", ".zst", ".lcpdf"}
EXECUTABLE_EXTENSIONS = {".exe", ".msi", ".dll", ".bin", ".iso"}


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


def path_tokens(relative: str) -> set[str]:
    return {
        token
        for component in relative.lower().replace("-", "_").split("/")
        for token in component.split("_")
        if token
    }


def classify(
    relative: str,
    extension: str,
    selected_prefixes: tuple[str, ...],
    explicitly_deferred: set[str],
    defer_reasons: dict[str, str],
) -> tuple[str, str, str, str, str, str, list[str]]:
    """Return archive layer, disposition, basis, policy, selection, reasons."""

    lower = relative.lower()
    filename = Path(relative).name
    lower_name = filename.lower()
    flags: list[str] = []

    if extension in IMAGE_EXTENSIONS | MEDIA_EXTENSIONS:
        flags.append("binary-or-media")
    if extension in ARCHIVE_EXTENSIONS:
        flags.append("archive-container-not-inspected")
    if any(token in lower_name for token in ("sha256", "hash", "manifest", "checksum")):
        flags.append("existing-hash-or-manifest-candidate")
    if path_tokens(relative) & {
        "assange",
        "hamilton",
        "byrne",
        "family",
        "child",
        "children",
        "identity",
        "address",
        "contact",
        "witness",
    }:
        flags.append("sensitive-topic-candidate")

    if lower_name == "draft_contact_enquiry_assange_do_not_send.md":
        layer = "security-and-control"
        disposition = "restricted-review"
        basis = "Draft correspondence explicitly marked do-not-send; no private contact material is staged."
        policy = "retain at source; local-only review before any migration"
        selection = "deferred-review"
        reason = "sensitive draft correspondence; local-only until explicit privacy review"
    elif lower_name == "person_identity_disambiguation.csv":
        layer = "register-or-index"
        disposition = "restricted-review"
        basis = "Identity-resolution derivative requiring a separate privacy and substantive review."
        policy = "retain at source; local-only review before any migration"
        selection = "deferred-review"
        reason = "identity-resolution derivative deferred for privacy and substantive review"
    elif (
        lower.startswith("extracted/")
        or "/extracted/" in lower
        or lower.startswith("page_images/")
        or "/page_images/" in lower
    ):
        layer = "security-and-control"
        disposition = "restricted-review"
        basis = (
            "Generated OCR, text, metadata, or page-image derivative; raw "
            "derivatives require separate privacy and provenance review."
        )
        policy = "retain at source and ignored local-only quarantine; do not publish"
        selection = "deferred-review"
        reason = "generated/raw derivative deferred from the controlled source batch"
        flags.append("raw-derivative-local-only")
    elif lower.startswith("raw/"):
        layer = "source-or-evidence"
        disposition = "preserve-central-candidate"
        basis = (
            "Structured capture of public catalogue or search responses under a "
            "named archival investigation raw-capture path; it is not treated "
            "as a copy of the original archival media."
        )
        policy = "preserve and copy after hash verification"
        selection = (
            "selected-for-copy"
            if any(lower.startswith(prefix.lower()) for prefix in selected_prefixes)
            else "deferred-review"
        )
        reason = (
            "selected public catalogue-capture subset for controlled additive copy"
            if selection == "selected-for-copy"
            else "outside the selected path subset"
        )
    elif lower.startswith("docs/"):
        layer = "source-or-evidence"
        disposition = "preserve-central-candidate"
        basis = (
            "Downloaded public-document capture under the government-document "
            "harvester docs path; source URL and acquisition metadata remain in "
            "the source workspace manifest."
        )
        policy = "preserve and copy after hash verification"
        selection = (
            "selected-for-copy"
            if any(lower.startswith(prefix.lower()) for prefix in selected_prefixes)
            else "deferred-review"
        )
        reason = (
            "selected public-document subset for controlled additive copy"
            if selection == "selected-for-copy"
            else "outside the selected path subset"
        )
    elif lower == "sources/ug_test.txt":
        layer = "source-or-evidence"
        disposition = "review-required"
        basis = "File is under a source directory but appears to be an unrelated public-domain test fixture."
        policy = "retain at source; review relevance before migration"
        selection = "deferred-review"
        reason = "unrelated test-fixture candidate; not copied in the source-only batch"
    elif lower.startswith("sources/"):
        layer = "source-or-evidence"
        disposition = "preserve-central-candidate"
        basis = "Source-path candidate in the selected named investigation workspace; no evidence classification inferred."
        policy = "preserve and copy after hash verification"
        selection = (
            "selected-for-copy"
            if any(lower.startswith(prefix.lower()) for prefix in selected_prefixes)
            else "deferred-review"
        )
        reason = (
            "selected source-path subset for controlled additive copy"
            if selection == "selected-for-copy"
            else "outside the selected path subset"
        )
    elif extension in {".py", ".ps1", ".js", ".mjs", ".ts"}:
        layer = "tool-or-script"
        disposition = "preserve-tool"
        basis = "Project-specific tool or script; content and security review are separate from source migration."
        policy = "retain at source; tool review before migration"
        selection = "deferred-review"
        reason = "tool/script deferred from the source-only batch"
    elif any(
        marker in lower
        for marker in (
            "report",
            "research",
            "finding",
            "gap",
            "comparison",
            "search_log",
        )
    ):
        layer = "derived-research-or-report"
        disposition = "preserve-derived"
        basis = "Derived research/report candidate; copied only after provenance and privacy review."
        policy = "retain at source; derived-material review before migration"
        selection = "deferred-review"
        reason = "derived report/research deferred from the source-only batch"
    elif any(
        marker in lower
        for marker in (
            "register",
            "manifest",
            "chronology",
            "cross_archive",
            "contradiction",
            "source_dependency",
            "search_log",
            "unresolved",
        )
    ):
        layer = "register-or-index"
        disposition = "preserve-register"
        basis = "Register/index candidate; preserved as provenance but not substantively normalized."
        policy = "retain at source; register review before migration"
        selection = "deferred-review"
        reason = "register/index deferred from the source-only batch"
    else:
        layer = "repository-administration"
        disposition = "review-required"
        basis = "Unassigned workspace material requiring document-level review."
        policy = "retain at source; review before migration"
        selection = "deferred-review"
        reason = "unassigned workspace material deferred from the source-only batch"

    if relative in defer_reasons:
        disposition = "restricted-review"
        basis = (
            "Sensitivity review identified credential-like or access-token-like "
            "content; original remains local-only and is not published."
        )
        policy = "retain at source and ignored local-only quarantine; do not publish"
        selection = "deferred-review"
        reason = defer_reasons[relative]
        flags.append("sensitivity-review-local-only")
    elif relative in explicitly_deferred:
        selection = "deferred-review"
        reason = "explicitly deferred by the controlled batch selection"

    flags.append("content-hash-recorded")
    return layer, disposition, basis, policy, selection, reason, flags


def read_existing_hash_members(
    path: Path,
    excluded_inventory_prefix: str = "",
) -> tuple[
    dict[str, list[dict[str, str]]],
    dict[str, set[str]],
]:
    """Read existing canonical source rows for cross-batch duplicate analysis."""

    if not path.is_file():
        return defaultdict(list), defaultdict(set)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    members: dict[str, list[dict[str, str]]] = defaultdict(list)
    groups: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        if (
            excluded_inventory_prefix
            and row.get("source_inventory_id", "").startswith(
                excluded_inventory_prefix
            )
        ):
            continue
        digest = row.get("sha256", "").strip().lower()
        if not digest:
            continue
        members[digest].append(row)
        group = row.get("duplicate_group", "").strip()
        if group and group != "UNKNOWN":
            groups[digest].add(group)
    return members, groups


def write_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--scope-key", default="ASSANGE")
    parser.add_argument("--source-scope-id", default="assange_hamilton_byrne_session")
    parser.add_argument(
        "--selected-prefix",
        action="append",
        default=None,
        help="Relative path prefix eligible for the controlled copy (repeatable).",
    )
    parser.add_argument(
        "--defer-relative",
        action="append",
        default=None,
        help="Relative path explicitly deferred even when under a selected prefix.",
    )
    parser.add_argument("--inventory-path", type=Path, default=DEFAULT_INVENTORY_PATH)
    parser.add_argument("--duplicate-path", type=Path, default=DEFAULT_DUPLICATE_PATH)
    parser.add_argument("--metadata-path", type=Path, default=DEFAULT_METADATA_PATH)
    parser.add_argument(
        "--canonical-sources",
        type=Path,
        default=SCRIPT_ROOT / "01_MASTER_INDEX" / "REGISTERS" / "sources.csv",
    )
    args = parser.parse_args()

    source_root = args.source_root.resolve()
    if not source_root.is_dir():
        raise SystemExit(f"Source root does not exist or is not a directory: {source_root}")

    selected_prefixes = (
        list(args.selected_prefix)
        if args.selected_prefix is not None
        else (["sources/"] if args.scope_key.upper() == "ASSANGE" else [])
    )
    deferred_relatives = (
        list(args.defer_relative)
        if args.defer_relative is not None
        else (
            list(DEFAULT_DEFERRED_RELATIVES)
            if args.scope_key.upper() == "ASSANGE"
            else []
        )
    )
    scope_prefix = (
        f"WPC-{re.sub(r'[^A-Za-z0-9]+', '-', args.scope_key.upper()).strip('-')}-"
    )
    existing_by_hash, existing_groups = read_existing_hash_members(
        args.canonical_sources,
        excluded_inventory_prefix=scope_prefix,
    )
    files: list[Path] = []
    for current, directories, names in os.walk(source_root, topdown=True, followlinks=False):
        directories[:] = sorted(
            directory for directory in directories if directory not in {".git"}
        )
        for name in sorted(names):
            path = Path(current) / name
            if path.is_file():
                files.append(path)
    files.sort(key=lambda path: path.relative_to(source_root).as_posix().lower())

    generated_utc = datetime.now(timezone.utc).isoformat()
    records: list[dict[str, object]] = []
    for number, path in enumerate(files, start=1):
        relative = path.relative_to(source_root).as_posix()
        extension = path.suffix.lower()
        layer, disposition, basis, policy, selection, reason, flags = classify(
            relative,
            extension,
            tuple(selected_prefixes),
            set(deferred_relatives),
            {
                relative_path: SENSITIVITY_DEFER_REASONS[relative_path]
                for relative_path in deferred_relatives
                if relative_path in SENSITIVITY_DEFER_REASONS
            },
        )
        inventory_id = f"WPC-{re.sub(r'[^A-Za-z0-9]+', '-', args.scope_key.upper()).strip('-')}-{number:06d}"
        try:
            stat_result = path.stat()
            digest = sha256_file(path)
            hash_status = "sha256-verified"
            size_bytes: int | str = stat_result.st_size
            modified_utc = utc_iso(stat_result.st_mtime)
        except OSError as error:
            digest = ""
            hash_status = f"hash-error:{type(error).__name__}"
            size_bytes = ""
            modified_utc = ""
            flags.append("hash-error")
            selection = "deferred-review"
            reason = f"source hash failed; migration deferred: {type(error).__name__}"

        records.append(
            {
                "source_inventory_id": inventory_id,
                "source_scope_id": args.source_scope_id,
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
                "source_lfs_pointer": False,
                "duplicate_group": "",
                "duplicate_group_size": "",
                "flags": ";".join(sorted(set(flags))),
            }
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
        group = known_groups[0] if len(known_groups) == 1 else f"DUP-WPC-{digest[:16]}"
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
    metadata = {
        "inventory_version": "whole-pc-supplemental-batch-2026-12-03",
        "generated_utc": generated_utc,
        "source_scope_id": args.source_scope_id,
        "source_root": normalise_path(source_root),
        "operation": "read-only scoped inventory with SHA-256 hashing",
        "source_files_changed": False,
        "selected_prefixes": selected_prefixes,
        "explicitly_deferred": deferred_relatives,
        "record_count": len(records),
        "selection_counts": dict(
            Counter(str(row["selection_status"]) for row in records)
        ),
        "hash_status_counts": dict(Counter(str(row["hash_status"]) for row in records)),
        "duplicate_group_count": len(duplicate_rows),
        "duplicate_analysis_path": normalise_path(args.duplicate_path),
    }
    args.metadata_path.write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Inventoried {len(records):,} files from {source_root}")
    print(f"Selection: {dict(Counter(str(row['selection_status']) for row in records))}")
    print(f"Duplicate groups involving the batch: {len(duplicate_rows):,}")
    print(f"Wrote {args.inventory_path}")
    print(f"Wrote {args.duplicate_path}")
    print(f"Wrote {args.metadata_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
