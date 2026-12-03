"""Copy one reviewed supplemental inventory through the archive migration path.

The manifest schema and status vocabulary intentionally match
``migrate_metadata_batch.py`` so the normal coverage, canonical-register, and
validation tools can consume this batch.  Source files are never modified and
existing destinations are never overwritten.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import shutil
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "WHOLE_PC_ASSANGE_SESSION_INVENTORY.csv"
)
MANIFEST_FIELDS = [
    "migration_id",
    "batch",
    "source_inventory_id",
    "source_relative_path",
    "source_absolute_path",
    "destination_relative_path",
    "operation",
    "status",
    "reason",
    "source_sha256",
    "destination_sha256",
    "source_size_bytes",
    "destination_size_bytes",
    "source_lfs_tracked",
    "source_lfs_pointer",
    "recorded_utc",
]
VERIFIED_STATUSES = {"copied-and-hash-verified", "already-present-same-hash"}
COLLECTION_ROOT = "WHOLE_PC/ASSANGE_HAMILTON_BYRNE_SESSION"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def destination_for(
    layer: str,
    relative: str,
    collection_root: str = COLLECTION_ROOT,
) -> str:
    roots = {
        "source-or-evidence": "07_DOCUMENT_ARCHIVE/01_ORIGINALS",
        "register-or-index": "01_MASTER_INDEX/REGISTERS",
        "derived-research-or-report": "11_RESEARCH_ANALYSIS/REPORTS",
        "tool-or-script": "00_ADMINISTRATION/TOOLS",
        "security-and-control": "00_ADMINISTRATION/CONTROL",
        "audit-and-validation": "14_AUDITS_VALIDATION",
        "repository-administration": "00_ADMINISTRATION/CONTROL",
        "quarantine-or-unclassified": "99_QUARANTINE/UNCLASSIFIED",
    }
    root = roots.get(layer)
    if not root:
        raise ValueError(f"no approved destination mapping for archive layer {layer!r}")
    return f"{root}/{collection_root}/{relative}"


def manifest_row(
    record: dict[str, str],
    batch: str,
    recorded: str,
) -> dict[str, object]:
    return {
        "migration_id": f"MIG-{record['source_inventory_id']}",
        "batch": batch,
        "source_inventory_id": record["source_inventory_id"],
        "source_relative_path": record["source_relative_path"],
        "source_absolute_path": record["source_absolute_path"],
        "destination_relative_path": "",
        "operation": "copy",
        "status": "",
        "reason": "",
        "source_sha256": record["sha256"],
        "destination_sha256": "",
        "source_size_bytes": record["size_bytes"],
        "destination_size_bytes": "",
        "source_lfs_tracked": record["source_lfs_tracked"],
        "source_lfs_pointer": record["source_lfs_pointer"],
        "recorded_utc": recorded,
    }


def write_manifest(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def write_csv(
    path: Path,
    fields: list[str],
    rows: list[dict[str, object]],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_hash_manifest(
    path: Path,
    inventory: list[dict[str, str]],
    migration: list[dict[str, object]],
) -> None:
    fields = [
        "source_inventory_id",
        "source_relative_path",
        "source_size_bytes",
        "source_sha256",
        "hash_status",
        "selection_status",
        "migration_status",
        "destination_relative_path",
        "destination_size_bytes",
        "destination_sha256",
        "hash_reconciled",
    ]
    migration_by_id = {str(row["source_inventory_id"]): row for row in migration}
    rows: list[dict[str, object]] = []
    for record in inventory:
        row = migration_by_id[str(record["source_inventory_id"])]
        rows.append(
            {
                "source_inventory_id": record["source_inventory_id"],
                "source_relative_path": record["source_relative_path"],
                "source_size_bytes": record["size_bytes"],
                "source_sha256": record["sha256"],
                "hash_status": record["hash_status"],
                "selection_status": record["selection_status"],
                "migration_status": row["status"],
                "destination_relative_path": row["destination_relative_path"],
                "destination_size_bytes": row["destination_size_bytes"],
                "destination_sha256": row["destination_sha256"],
                "hash_reconciled": str(
                    bool(row["destination_sha256"])
                    and str(row["destination_sha256"])
                    == str(record["sha256"])
                ).lower(),
            }
        )
    write_csv(path, fields, rows)


def write_reconciliation(
    path: Path,
    batch: str,
    inventory_path: Path,
    manifest_path: Path,
    inventory: list[dict[str, str]],
    rows: list[dict[str, object]],
) -> None:
    counts = Counter(str(row["status"]) for row in rows)
    selected = [
        row
        for row in rows
        if next(
            (
                record
                for record in inventory
                if record["source_inventory_id"] == row["source_inventory_id"]
            ),
            {},
        ).get("selection_status")
        == "selected-for-copy"
    ]
    verified = [row for row in rows if row["status"] in VERIFIED_STATUSES]
    deferred = [row for row in rows if row["status"] == "deferred-review"]
    sensitivity_candidates = [
        path.parent / f"{batch}_SENSITIVITY_REVIEW.md",
        path.parent
        / f"{batch.removesuffix('_SOURCES')}_SENSITIVITY_REVIEW.md",
    ]
    sensitivity_review = next(
        (candidate for candidate in sensitivity_candidates if candidate.is_file()),
        sensitivity_candidates[0],
    )
    lines = [
        f"# {batch} reconciliation",
        "",
        f"- **Generated UTC:** `{datetime.now(timezone.utc).isoformat()}`",
        f"- **Batch:** `{batch}`",
        f"- **Inventory:** `{inventory_path.as_posix()}`",
        f"- **Manifest:** `{manifest_path.as_posix()}`",
        "- **Operation:** additive copy only; source root was not modified",
        "- **Content handling:** file contents are not reproduced in this report",
        (
            f"- **Sensitivity review:** `{sensitivity_review.as_posix()}`"
            if sensitivity_review.is_file()
            else "- **Sensitivity review:** no separate report supplied"
        ),
        "",
        "## Result",
        "",
        "| Measure | Records |",
        "|---|---:|",
        f"| Inventory rows | {len(inventory):,} |",
        f"| Rows selected for copy | {len(selected):,} |",
        f"| Hash-verified destination rows | {len(verified):,} |",
        f"| Deferred-review rows | {len(deferred):,} |",
        "",
        "## Status counts",
        "",
        "| Status | Records |",
        "|---|---:|",
    ]
    lines.extend(
        f"| `{status}` | {count:,} |" for status, count in counts.most_common()
    )
    lines.extend(
        [
            "",
            "Deferred and failed rows remain represented in the migration manifest",
            "and source inventory. No source file was deleted, moved, renamed, or",
            "overwritten. Exact-hash duplicate groups remain separate provenance",
            "records.",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", type=Path, default=DEFAULT_INVENTORY_PATH)
    parser.add_argument(
        "--destination-root",
        type=Path,
        default=SCRIPT_ROOT,
    )
    parser.add_argument(
        "--batch",
        default="BATCH_E_WHOLE_PC_ASSANGE_SOURCES",
    )
    parser.add_argument(
        "--collection-root",
        default=COLLECTION_ROOT,
        help=(
            "Relative collection root below each archive-layer destination; "
            "defaults to the Assange supplemental collection."
        ),
    )
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()

    inventory = read_csv(args.inventory)
    if not inventory:
        raise SystemExit(f"Supplemental inventory is empty: {args.inventory}")
    manifest_path = (
        args.destination_root
        / "13_ACQUISITION_LOGS"
        / "PROVENANCE"
        / f"{args.batch}_MIGRATION_MANIFEST.csv"
    )
    if manifest_path.exists() and not args.refresh:
        raise SystemExit(
            f"{manifest_path} already exists; use --refresh only after reviewing it"
        )

    recorded = datetime.now(timezone.utc).isoformat()
    rows: list[dict[str, object]] = []
    for record in inventory:
        row = manifest_row(record, args.batch, recorded)
        if record["selection_status"] == "excluded-generated-or-backup":
            row["status"] = "excluded-generated-or-backup"
            row["reason"] = record["selection_reason"]
            rows.append(row)
            continue
        if record["selection_status"] != "selected-for-copy":
            row["status"] = "deferred-review"
            row["reason"] = record["selection_reason"]
            rows.append(row)
            continue

        source = Path(record["source_absolute_path"])
        if not source.is_file():
            row["status"] = "source-missing"
            row["reason"] = "source path disappeared after scoped inventory"
            rows.append(row)
            continue
        try:
            observed_size = source.stat().st_size
            observed_hash = sha256_file(source)
        except OSError as error:
            row["status"] = "source-hash-error"
            row["reason"] = f"{type(error).__name__}: {error}"
            rows.append(row)
            continue
        if observed_size != int(record["size_bytes"]) or observed_hash != record["sha256"]:
            row["status"] = "source-changed-since-inventory"
            row["reason"] = (
                "current source size or SHA-256 differs from the scoped inventory; "
                "no copy performed"
            )
            rows.append(row)
            continue

        destination = destination_for(
            record["archive_layer"],
            record["source_relative_path"],
            args.collection_root,
        )
        row["destination_relative_path"] = destination
        target = args.destination_root / Path(destination)
        try:
            if target.exists():
                destination_hash = sha256_file(target)
                row["destination_sha256"] = destination_hash
                row["destination_size_bytes"] = target.stat().st_size
                if destination_hash == record["sha256"]:
                    row["status"] = "already-present-same-hash"
                    row["reason"] = "destination already contains the verified bytes"
                else:
                    row["status"] = "collision-review-required"
                    row["reason"] = (
                        "destination exists with a different SHA-256; no overwrite performed"
                    )
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
                destination_hash = sha256_file(target)
                row["destination_sha256"] = destination_hash
                row["destination_size_bytes"] = target.stat().st_size
                if destination_hash == record["sha256"]:
                    row["status"] = "copied-and-hash-verified"
                    row["reason"] = "additive copy; source retained"
                else:
                    row["status"] = "hash-mismatch-review-required"
                    row["reason"] = (
                        "destination SHA-256 differs from source inventory; source retained"
                    )
        except OSError as error:
            row["status"] = "copy-error"
            row["reason"] = f"{type(error).__name__}: {error}"
        rows.append(row)

    write_manifest(manifest_path, rows)
    hash_manifest_path = (
        args.destination_root
        / "14_AUDITS_VALIDATION"
        / "HASH_MANIFESTS"
        / f"{args.batch}_SHA256_MANIFEST.csv"
    )
    write_hash_manifest(hash_manifest_path, inventory, rows)
    reconciliation_path = (
        args.destination_root
        / "14_AUDITS_VALIDATION"
        / "RECONCILIATION"
        / f"{args.batch}_RECONCILIATION.md"
    )
    write_reconciliation(
        reconciliation_path,
        args.batch,
        args.inventory,
        manifest_path,
        inventory,
        rows,
    )

    counts = Counter(str(row["status"]) for row in rows)
    print(f"Processed {len(rows):,} inventory rows")
    for status, count in counts.most_common():
        print(f"{status}: {count:,}")
    print(f"Wrote {manifest_path}")
    print(f"Wrote {hash_manifest_path}")
    print(f"Wrote {reconciliation_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
