"""Build mechanical canonical source and document registers.

This pass allocates only S (source/acquisition) and D (document) IDs from the
hash-reconciled migration coverage. The coverage may contain the original
repository inventory and explicitly reviewed supplemental acquisitions. It never reads names as identities,
creates claims, assigns evidence classifications, or modifies legacy files.
Existing allocations are preserved when the tool is rerun.
"""

from __future__ import annotations

import argparse
import csv
import io
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
COVERAGE_PATH = (
    SCRIPT_ROOT
    / "01_MASTER_INDEX"
    / "INDEXES"
    / "ARCHIVE_MIGRATION_COVERAGE.csv"
)
REGISTERS_ROOT = SCRIPT_ROOT / "01_MASTER_INDEX" / "REGISTERS"
ALLOCATION_PATH = REGISTERS_ROOT / "identifier_allocation_register.csv"
SOURCE_REGISTER_PATH = REGISTERS_ROOT / "sources.csv"
DOCUMENT_REGISTER_PATH = REGISTERS_ROOT / "documents.csv"
CROSSWALK_PATH = (
    SCRIPT_ROOT
    / "12_EVIDENCE_CROSS_REFERENCES"
    / "document_source_crosswalk.csv"
)
RECONCILIATION_PATH = (
    SCRIPT_ROOT
    / "14_AUDITS_VALIDATION"
    / "RECONCILIATION"
    / "CANONICAL_SOURCE_DOCUMENT_REGISTER_RECONCILIATION.md"
)
VERIFIED_COVERAGE = "verified-copy"
REFRESHABLE_BATCH = "BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE"

SOURCE_FIELDS = [
    "source_id",
    "source_inventory_id",
    "source_relative_path",
    "file_name",
    "source_type",
    "archive_layer",
    "sha256",
    "declared_size_bytes",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "duplicate_group",
    "migration_batch",
    "migration_status",
    "coverage_state",
    "destination_path",
    "document_id",
    "evidence_classification",
    "verification_status",
    "provenance_status",
    "source_url",
    "retrieval_date",
    "notes",
]
DOCUMENT_FIELDS = [
    "document_id",
    "source_id",
    "source_inventory_id",
    "title_or_filename",
    "document_type",
    "document_state",
    "canonical_path",
    "original_source_path",
    "sha256",
    "size_bytes",
    "extension",
    "archive_layer",
    "duplicate_group",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "evidence_classification",
    "verification_status",
    "source_url",
    "retrieval_date",
    "notes",
]
ALLOCATION_FIELDS = [
    "record_id",
    "record_type",
    "source_inventory_id",
    "source_sha256",
    "allocation_basis",
    "allocation_status",
    "allocated_utc",
    "notes",
]
CROSSWALK_FIELDS = [
    "document_id",
    "source_id",
    "source_inventory_id",
    "relationship_type",
    "canonical_document_path",
    "source_sha256",
    "destination_sha256",
    "hash_reconciled",
    "notes",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def render_csv(fields: list[str], rows: list[dict[str, object]]) -> str:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def write_new(path: Path, fields: list[str], rows: list[dict[str, object]], refresh: bool) -> None:
    content = render_csv(fields, rows)
    if path.exists() and not refresh:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            existing = handle.read()
        if existing != content:
            raise RuntimeError(
                f"{path} already exists and differs; use --refresh-generated only "
                "after reviewing the existing generated register"
            )
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="")


def load_existing_allocations() -> tuple[
    dict[tuple[str, str], str], list[dict[str, str]]
]:
    if not ALLOCATION_PATH.exists():
        return {}, []
    existing: dict[tuple[str, str], str] = {}
    existing_rows: list[dict[str, str]] = []
    record_ids: dict[str, tuple[str, str]] = {}
    for row in read_csv(ALLOCATION_PATH):
        key = (row["record_type"], row["source_inventory_id"])
        record_id = row["record_id"]
        if key in existing and existing[key] != record_id:
            raise RuntimeError(f"conflicting existing allocation for {key}")
        if record_id in record_ids and record_ids[record_id] != key:
            raise RuntimeError(
                f"existing allocation ID {record_id} is assigned to multiple keys"
            )
        existing[key] = record_id
        record_ids[record_id] = key
        existing_rows.append(dict(row))
    return existing, existing_rows


def next_number(existing: dict[tuple[str, str], str], record_type: str) -> int:
    prefix = {"SOURCE": "S", "DOCUMENT": "D"}[record_type]
    values = [
        int(record_id[len(prefix) :])
        for (allocated_type, _), record_id in existing.items()
        if allocated_type == record_type and record_id.startswith(prefix)
        and record_id[len(prefix) :].isdigit()
    ]
    return max(values, default=0) + 1


def disposition(row: dict[str, str]) -> tuple[str, str]:
    state = row["coverage_state"]
    if state == VERIFIED_COVERAGE:
        return "HASH_VERIFIED_DESTINATION", "source and destination SHA-256 match"
    if state == "represented-by-existing-archive-output":
        return "REPRESENTED_BY_EXISTING_ARCHIVE_OUTPUT", row["migration_reason"]
    if state == "deferred-review":
        return "DEFERRED_SECURITY_OR_REVIEW", row["migration_reason"]
    if state == "excluded-generated-or-backup":
        return "EXCLUDED_GENERATED_OR_BACKUP", row["migration_reason"]
    return "SOURCE_ONLY_REVIEW", row["migration_reason"]


def is_refreshable_batch(row: dict[str, str]) -> bool:
    """Limit in-place refreshes to the reviewed, still-changing LSIC batch."""

    return (
        row["selected_batch"] == REFRESHABLE_BATCH
        and row["source_inventory_id"].startswith("WPC-LSIC-")
    )


def refresh_source_row(
    existing: dict[str, str] | None,
    row: dict[str, str],
    source_id: str,
    document_id: str,
) -> dict[str, object]:
    """Refresh mechanical fields while preserving stable IDs and annotations."""

    verification_status, disposition_note = disposition(row)
    destination = row["canonical_destination_relative_path"] or "NOT_APPLICABLE"
    refreshed: dict[str, object] = dict(existing or {})
    refreshed.update(
        {
            "source_id": source_id,
            "source_inventory_id": row["source_inventory_id"],
            "source_relative_path": row["source_relative_path"],
            "file_name": row["file_name"],
            "source_type": row["archive_layer"],
            "archive_layer": row["archive_layer"],
            "sha256": row["source_sha256"],
            "declared_size_bytes": row["declared_size_bytes"],
            "source_lfs_tracked": row["source_lfs_tracked"],
            "source_lfs_pointer": row["source_lfs_pointer"],
            "duplicate_group": row["duplicate_group"] or "UNKNOWN",
            "migration_batch": row["selected_batch"] or "UNKNOWN",
            "migration_status": row["migration_status"] or "UNKNOWN",
            "coverage_state": row["coverage_state"],
            "destination_path": destination,
            "document_id": document_id,
            "verification_status": verification_status,
            "provenance_status": "INVENTORY_PATH_HASH_AND_MIGRATION_RECORDED",
        }
    )
    if existing is None:
        refreshed.update(
            {
                "evidence_classification": "UNKNOWN",
                "source_url": "UNKNOWN",
                "retrieval_date": "UNKNOWN",
                "notes": (
                    f"{disposition_note}; no substantive classification or identity "
                    "inference made."
                ),
            }
        )
    return refreshed


def refresh_document_row(
    existing: dict[str, str] | None,
    row: dict[str, str],
    source_id: str,
    document_id: str,
) -> dict[str, object]:
    """Refresh mechanical document fields while preserving annotations."""

    refreshed: dict[str, object] = dict(existing or {})
    refreshed.update(
        {
            "document_id": document_id,
            "source_id": source_id,
            "source_inventory_id": row["source_inventory_id"],
            "title_or_filename": row["file_name"],
            "document_type": row["file_type"],
            "document_state": "ORIGINAL_MIGRATED_HASH_VERIFIED",
            "canonical_path": row["canonical_destination_relative_path"],
            "original_source_path": row["source_relative_path"],
            "sha256": row["source_sha256"],
            "size_bytes": row["declared_size_bytes"],
            "extension": row["extension"],
            "archive_layer": row["archive_layer"],
            "duplicate_group": row["duplicate_group"] or "UNKNOWN",
            "source_lfs_tracked": row["source_lfs_tracked"],
            "source_lfs_pointer": row["source_lfs_pointer"],
            "verification_status": "HASH_VERIFIED_DESTINATION",
        }
    )
    if existing is None:
        refreshed.update(
            {
                "evidence_classification": "UNKNOWN",
                "source_url": "UNKNOWN",
                "retrieval_date": "UNKNOWN",
                "notes": (
                    "Mechanical file-level record; filename is not treated as an "
                    "interpreted title."
                ),
            }
        )
    return refreshed


def refresh_crosswalk_row(
    existing: dict[str, str] | None,
    row: dict[str, str],
    source_id: str,
    document_id: str,
) -> dict[str, object]:
    refreshed: dict[str, object] = dict(existing or {})
    refreshed.update(
        {
            "document_id": document_id,
            "source_id": source_id,
            "source_inventory_id": row["source_inventory_id"],
            "relationship_type": "DOCUMENT_SOURCE_PROVENANCE",
            "canonical_document_path": row["canonical_destination_relative_path"],
            "source_sha256": row["source_sha256"],
            "destination_sha256": row["destination_sha256"],
            "hash_reconciled": row["hash_reconciled"],
        }
    )
    if existing is None:
        refreshed["notes"] = (
            "One source row and one document row retained for this inventory item."
        )
    return refreshed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--refresh-generated",
        action="store_true",
        help="Refresh generated outputs only after reviewing existing content.",
    )
    args = parser.parse_args()

    # The coverage generator preserves the established legacy order and
    # appends each reviewed supplemental inventory.  Consume that order
    # directly so new source/document rows and allocations remain append-only
    # across batches.
    coverage = read_csv(COVERAGE_PATH)
    coverage_by_inventory = {
        row["source_inventory_id"]: row for row in coverage
    }
    existing, allocation_rows = load_existing_allocations()
    existing_source_rows = (
        read_csv(SOURCE_REGISTER_PATH) if SOURCE_REGISTER_PATH.exists() else []
    )
    existing_document_rows = (
        read_csv(DOCUMENT_REGISTER_PATH) if DOCUMENT_REGISTER_PATH.exists() else []
    )
    existing_crosswalk_rows = (
        read_csv(CROSSWALK_PATH) if CROSSWALK_PATH.exists() else []
    )
    existing_source_ids = {
        row["source_inventory_id"] for row in existing_source_rows
    }
    existing_document_ids = {
        row["source_inventory_id"] for row in existing_document_rows
    }
    existing_crosswalk_ids = {
        row["source_inventory_id"] for row in existing_crosswalk_rows
    }
    if len(existing_source_ids) != len(existing_source_rows):
        raise RuntimeError("existing source register contains duplicate inventory IDs")
    if len(existing_document_ids) != len(existing_document_rows):
        raise RuntimeError("existing document register contains duplicate inventory IDs")
    if len(existing_crosswalk_ids) != len(existing_crosswalk_rows):
        raise RuntimeError("existing crosswalk contains duplicate inventory IDs")
    source_next = next_number(existing, "SOURCE")
    document_next = next_number(existing, "DOCUMENT")
    allocation_time = datetime.now(timezone.utc).isoformat()
    source_ids: dict[str, str] = {}
    document_ids: dict[str, str] = {}
    new_allocations: list[dict[str, object]] = []

    for row in coverage:
        inventory_id = row["source_inventory_id"]
        source_key = ("SOURCE", inventory_id)
        source_id = existing.get(source_key)
        if not source_id:
            source_id = f"S{source_next:06d}"
            source_next += 1
            existing[source_key] = source_id
            new_allocations.append(
                {
                    "record_id": source_id,
                    "record_type": "SOURCE",
                    "source_inventory_id": inventory_id,
                    "source_sha256": row["source_sha256"],
                    "allocation_basis": "one stable source ID per migration coverage row",
                    "allocation_status": "ACTIVE",
                    "allocated_utc": allocation_time,
                    "notes": "Does not merge exact-hash duplicates.",
                }
            )
        source_ids[inventory_id] = source_id

        if row["coverage_state"] != VERIFIED_COVERAGE:
            continue
        document_key = ("DOCUMENT", inventory_id)
        document_id = existing.get(document_key)
        if not document_id:
            document_id = f"D{document_next:06d}"
            document_next += 1
            existing[document_key] = document_id
            new_allocations.append(
                {
                    "record_id": document_id,
                    "record_type": "DOCUMENT",
                    "source_inventory_id": inventory_id,
                    "source_sha256": row["source_sha256"],
                    "allocation_basis": "one document ID per hash-reconciled migrated row",
                    "allocation_status": "ACTIVE",
                    "allocated_utc": allocation_time,
                    "notes": "Exact-hash duplicates retain separate document IDs.",
                }
            )
        document_ids[inventory_id] = document_id

    # Existing allocation rows retain their IDs, timestamps, basis, and notes;
    # new allocations append. Current source hashes are refreshed below without
    # reconstructing or renumbering historical ID decisions.
    allocation_rows.extend(new_allocations)

    # Existing rows retain their stable IDs and human-entered annotations, while
    # mechanical fields are refreshed from current coverage. New rows append in
    # coverage order so a rerun cannot reorder legacy provenance.
    source_rows: list[dict[str, object]] = []
    source_seen: set[str] = set()
    document_rows: list[dict[str, object]] = []
    document_seen: set[str] = set()
    crosswalk_rows: list[dict[str, object]] = []
    crosswalk_seen: set[str] = set()

    for existing_row in existing_source_rows:
        inventory_id = existing_row["source_inventory_id"]
        coverage_row = coverage_by_inventory.get(inventory_id)
        if coverage_row is None or not is_refreshable_batch(coverage_row):
            source_rows.append(dict(existing_row))
            source_seen.add(inventory_id)
            continue
        source_rows.append(
            refresh_source_row(
                existing_row,
                coverage_row,
                source_ids[inventory_id],
                document_ids.get(inventory_id, "NOT_APPLICABLE"),
            )
        )
        source_seen.add(inventory_id)

    for existing_row in existing_document_rows:
        inventory_id = existing_row["source_inventory_id"]
        coverage_row = coverage_by_inventory.get(inventory_id)
        document_id = document_ids.get(inventory_id)
        if coverage_row is None or document_id is None:
            if coverage_row is None or not is_refreshable_batch(coverage_row):
                document_rows.append(dict(existing_row))
                document_seen.add(inventory_id)
            continue
        if not is_refreshable_batch(coverage_row):
            document_rows.append(dict(existing_row))
            document_seen.add(inventory_id)
            continue
        document_rows.append(
            refresh_document_row(
                existing_row,
                coverage_row,
                source_ids[inventory_id],
                document_id,
            )
        )
        document_seen.add(inventory_id)

    for existing_row in existing_crosswalk_rows:
        inventory_id = existing_row["source_inventory_id"]
        coverage_row = coverage_by_inventory.get(inventory_id)
        document_id = document_ids.get(inventory_id)
        if coverage_row is None or document_id is None:
            if coverage_row is None or not is_refreshable_batch(coverage_row):
                crosswalk_rows.append(dict(existing_row))
                crosswalk_seen.add(inventory_id)
            continue
        if not is_refreshable_batch(coverage_row):
            crosswalk_rows.append(dict(existing_row))
            crosswalk_seen.add(inventory_id)
            continue
        crosswalk_rows.append(
            refresh_crosswalk_row(
                existing_row,
                coverage_row,
                source_ids[inventory_id],
                document_id,
            )
        )
        crosswalk_seen.add(inventory_id)

    for row in coverage:
        inventory_id = row["source_inventory_id"]
        source_id = source_ids[inventory_id]
        document_id = document_ids.get(inventory_id, "NOT_APPLICABLE")
        if inventory_id not in source_seen:
            source_rows.append(
                refresh_source_row(
                    None,
                    row,
                    source_id,
                    document_id,
                )
            )
            source_seen.add(inventory_id)
        if document_id == "NOT_APPLICABLE":
            continue
        if inventory_id not in document_seen:
            document_rows.append(
                refresh_document_row(
                    None,
                    row,
                    source_id,
                    document_id,
                )
            )
            document_seen.add(inventory_id)
        if inventory_id not in crosswalk_seen:
            crosswalk_rows.append(
                refresh_crosswalk_row(
                    None,
                    row,
                    source_id,
                    document_id,
                )
            )
            crosswalk_seen.add(inventory_id)

    current_hashes = {
        ("SOURCE", row["source_inventory_id"]): row["source_sha256"]
        for row in coverage
    }
    current_hashes.update(
        {
            ("DOCUMENT", row["source_inventory_id"]): row["source_sha256"]
            for row in coverage
            if row["coverage_state"] == VERIFIED_COVERAGE
        }
    )
    for allocation in allocation_rows:
        current_hash = current_hashes.get(
            (allocation["record_type"], allocation["source_inventory_id"])
        )
        if current_hash is not None:
            allocation["source_sha256"] = current_hash

    write_new(ALLOCATION_PATH, ALLOCATION_FIELDS, allocation_rows, args.refresh_generated)
    write_new(SOURCE_REGISTER_PATH, SOURCE_FIELDS, source_rows, args.refresh_generated)
    write_new(DOCUMENT_REGISTER_PATH, DOCUMENT_FIELDS, document_rows, args.refresh_generated)
    write_new(CROSSWALK_PATH, CROSSWALK_FIELDS, crosswalk_rows, args.refresh_generated)

    coverage_counts = Counter(row["coverage_state"] for row in coverage)
    duplicate_groups = {
        row["duplicate_group"]
        for row in coverage
        if row["duplicate_group"]
    }
    report = [
        "# Canonical source and document register reconciliation",
        "",
        f"- **Generated UTC:** `{allocation_time}`",
        "- **Input:** `01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv`",
        "- **Operation:** mechanical register creation from preserved paths and hashes",
        "- **Legacy source mutation:** none",
        "",
        "## Register result",
        "",
        "| Register | Rows |",
        "|---|---:|",
        f"| `sources.csv` | {len(source_rows):,} |",
        f"| `documents.csv` | {len(document_rows):,} |",
        f"| `document_source_crosswalk.csv` | {len(crosswalk_rows):,} |",
        f"| `identifier_allocation_register.csv` | {len(allocation_rows):,} |",
        "",
        "Coverage represented in `sources.csv`:",
        "",
        "| Coverage state | Rows |",
        "|---|---:|",
    ]
    for state, count in sorted(coverage_counts.items()):
        report.append(f"| `{state}` | {count:,} |")
    report.extend(
        [
            "",
            f"Exact-hash duplicate groups retained: **{len(duplicate_groups):,}**.",
            f"Every migration-coverage row has an `S` source ID. Only the {len(document_rows):,} rows with a",
            "hash-reconciled destination have a `D` document ID.",
            "",
            "## Deliberate gate",
            "",
            "No person, organisation, location, relationship, event, claim,",
            "evidence-item, or case IDs were allocated. All new register rows use",
            "`evidence_classification=UNKNOWN`; existing `FACT`, `STRONGLY SUPPORTED`,",
            "`REPORTED`, `INVESTIGATIVE LEAD`, `HYPOTHESIS`, `NOT ESTABLISHED`, and",
            "`CONTRADICTED` classifications remain in preserved legacy records.",
            "Names in filenames were not resolved into identities, and no substantive",
            "claim was created.",
            "",
            "The allocation register is the permanence crosswalk. Future runs must",
            "preserve its existing IDs and append new allocations rather than",
            "renumbering or reusing identifiers.",
            "",
        ]
    )
    report_text = "\n".join(report)
    RECONCILIATION_PATH.parent.mkdir(parents=True, exist_ok=True)
    if RECONCILIATION_PATH.exists() and not args.refresh_generated:
        existing_report = RECONCILIATION_PATH.read_text(encoding="utf-8")
        generated_line = re.compile(
            r"(?m)^- \*\*Generated UTC:\*\* `[^`]+`$"
        )
        if generated_line.sub(
            "- **Generated UTC:** `PRESERVED`", existing_report
        ) != generated_line.sub("- **Generated UTC:** `PRESERVED`", report_text):
            raise RuntimeError(
                f"{RECONCILIATION_PATH} already exists and differs; use "
                "--refresh-generated only after reviewing the generated report"
            )
    else:
        RECONCILIATION_PATH.write_text(report_text, encoding="utf-8")

    print(f"Coverage rows: {len(coverage):,}")
    print(f"Source IDs: {len(source_rows):,}")
    print(f"Document IDs: {len(document_rows):,}")
    print(f"Duplicate groups retained: {len(duplicate_groups):,}")
    print(f"Wrote {SOURCE_REGISTER_PATH}")
    print(f"Wrote {DOCUMENT_REGISTER_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
