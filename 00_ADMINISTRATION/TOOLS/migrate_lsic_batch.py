"""Copy the reviewed ``lsic`` inventory through the controlled archive path.

This migration is additive.  It never modifies the source workspace and never
overwrites a destination with different bytes.  Each selected file is
re-hashed immediately before copying and the destination is hashed again after
copying.  Inventory rows for zero-byte/incomplete entries remain represented
in the manifest but receive no canonical document copy.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import shutil
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY_PATH = (
    SCRIPT_ROOT
    / "13_ACQUISITION_LOGS"
    / "PROVENANCE"
    / "WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY.csv"
)
BATCH = "BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE"
COLLECTION_ROOT = "WHOLE_PC/LSIC_GOVERNMENT_ARCHIVE"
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
MAX_DESTINATION_PATH_CHARS = 240


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def destination_for(layer: str, relative: str) -> str:
    roots = {
        "source-or-evidence": "07_DOCUMENT_ARCHIVE/01_ORIGINALS",
        "ocr-or-transcript": "07_DOCUMENT_ARCHIVE/03_OCR",
        "register-or-index": "13_ACQUISITION_LOGS/PROVENANCE",
    }
    root = roots.get(layer)
    if not root:
        raise ValueError(f"no approved destination mapping for archive layer {layer!r}")
    return f"{root}/{COLLECTION_ROOT}/{relative}"


def shorten_destination(
    destination: str,
    record: dict[str, str],
    destination_root: Path,
) -> tuple[str, str]:
    if len(str(destination_root / Path(destination))) <= MAX_DESTINATION_PATH_CHARS:
        return destination, ""
    prefix, _, _ = destination.partition(f"/{COLLECTION_ROOT}/")
    short_root = f"{prefix}/{COLLECTION_ROOT}/LONG_PATHS"
    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", record["file_name"])
    candidate = f"{short_root}/{record['source_inventory_id']}_{safe_name[:72]}"
    if len(str(destination_root / Path(candidate))) > MAX_DESTINATION_PATH_CHARS:
        suffix = Path(record["file_name"]).suffix
        candidate = (
            f"{short_root}/{record['source_inventory_id']}_"
            f"{record['sha256'][:16]}{suffix}"
        )
    return candidate, "destination path shortened; source path retained in manifest"


def manifest_row(
    record: dict[str, str],
    recorded: str,
) -> dict[str, object]:
    return {
        "migration_id": f"MIG-{record['source_inventory_id']}",
        "batch": BATCH,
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


def write_csv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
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
        row = migration_by_id[record["source_inventory_id"]]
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
                    and str(row["destination_sha256"]) == str(record["sha256"])
                ).lower(),
            }
        )
    write_csv(path, fields, rows)


def write_reports(
    destination_root: Path,
    inventory_path: Path,
    manifest_path: Path,
    inventory: list[dict[str, str]],
    rows: list[dict[str, object]],
) -> None:
    reconciliation_path = (
        destination_root
        / "14_AUDITS_VALIDATION"
        / "RECONCILIATION"
        / f"{BATCH}_RECONCILIATION.md"
    )
    counts = Counter(str(row["status"]) for row in rows)
    selected = [
        row
        for row in rows
        if next(
            record
            for record in inventory
            if record["source_inventory_id"] == row["source_inventory_id"]
        )["selection_status"]
        == "selected-for-copy"
    ]
    verified = [row for row in rows if row["status"] in VERIFIED_STATUSES]
    deferred = [row for row in rows if row["status"] == "deferred-review"]
    zero_paths = [
        row["source_relative_path"]
        for row in inventory
        if str(row["size_bytes"]) == "0"
    ]
    lines = [
        f"# {BATCH} reconciliation",
        "",
        f"- **Generated UTC:** `{datetime.now(timezone.utc).isoformat()}`",
        f"- **Batch:** `{BATCH}`",
        f"- **Inventory:** `{inventory_path.as_posix()}`",
        f"- **Manifest:** `{manifest_path.as_posix()}`",
        "- **Operation:** additive copy only; source workspace was not modified",
        "- **Content handling:** file contents are not reproduced in this report",
        "",
        "## Result",
        "",
        "| Measure | Records | Bytes |",
        "|---|---:|---:|",
        f"| Inventory rows | {len(inventory):,} | {sum(int(r['size_bytes'] or 0) for r in inventory):,} |",
        f"| Rows selected for copy | {len(selected):,} | {sum(int(r['source_size_bytes'] or 0) for r in selected):,} |",
        f"| Hash-verified destination rows | {len(verified):,} | {sum(int(r['destination_size_bytes'] or 0) for r in verified):,} |",
        f"| Deferred/incomplete rows | {len(deferred):,} | {sum(int(r['source_size_bytes'] or 0) for r in deferred):,} |",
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
            "## Incomplete source entries",
            "",
            "Zero-byte entries remain represented in the inventory and migration",
            "manifest, but are not presented as complete originals.",
            "",
        ]
    )
    lines.extend(f"- `{path}`" for path in zero_paths)
    lines.extend(
        [
            "",
            "No source file was deleted, moved, renamed, or overwritten. Exact-hash",
            "duplicates remain separate provenance records.",
            "",
            "Volatile crawler work files are represented in the inventory but remain",
            "deferred until a stopped-source re-inventory establishes stable bytes.",
            "",
        ]
    )
    reconciliation_path.parent.mkdir(parents=True, exist_ok=True)
    reconciliation_path.write_text("\n".join(lines), encoding="utf-8")

    provenance_path = (
        destination_root
        / "13_ACQUISITION_LOGS"
        / "PROVENANCE"
        / f"{BATCH}_PROVENANCE.md"
    )
    layer_counts = Counter(str(row["archive_layer"]) for row in inventory)
    provenance_lines = [
        f"# {BATCH} provenance",
        "",
        f"- **Source workspace:** `C:/Users/PlayNexus/lsic`",
        f"- **Source scope ID:** `lsic_government_archive`",
        f"- **Inventory:** `{inventory_path.as_posix()}`",
        f"- **Migration manifest:** `{manifest_path.as_posix()}`",
        "- **Acquisition declaration:** The requester states that the files in the",
        "  source workspace are legitimate originals obtained directly from",
        "  government archives. This batch preserves that declaration, the source",
        "  relative paths, source bytes, and SHA-256 values without inferring",
        "  identities, claims, or evidence classifications.",
        "- **Operation:** additive copy; the source workspace remains unchanged.",
        "- **Operation Forest boundary:** the missing Operation Forest 40,000-record",
        "  archive was not present in this source workspace. A zero-byte `prov-of.html`",
        "  placeholder, where present, is recorded as incomplete and is not treated",
        "  as that archive.",
        "- **Volatile crawler files:** `inq-rank.txt` and `tmp.html` were observed",
        "  changing during acquisition. They remain source-only/deferred rather than",
        "  being copied as completed government-document originals.",
        "",
        "## Inventory accounting",
        "",
        "| Archive layer | Files | Bytes |",
        "|---|---:|---:|",
    ]
    for layer, count in sorted(layer_counts.items()):
        provenance_lines.append(
            f"| `{layer}` | {count:,} | "
            f"{sum(int(row['size_bytes'] or 0) for row in inventory if row['archive_layer'] == layer):,} |"
        )
    provenance_lines.extend(
        [
            "",
            "PDFs and HTML/page captures are routed to the originals layer. Text",
            "sidecars are routed to `07_DOCUMENT_ARCHIVE/03_OCR` as derivatives.",
            "Root-level indexes, manifests, API/XML responses, and acquisition",
            "support files are routed under `13_ACQUISITION_LOGS/PROVENANCE`.",
            "Incomplete zero-byte entries and volatile crawler work files remain",
            "source-only/deferred.",
            "",
        ]
    )
    provenance_path.write_text("\n".join(provenance_lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", type=Path, default=DEFAULT_INVENTORY_PATH)
    parser.add_argument("--destination-root", type=Path, default=SCRIPT_ROOT)
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()

    inventory = read_csv(args.inventory)
    if not inventory:
        raise SystemExit(f"LSIC inventory is empty: {args.inventory}")
    manifest_path = (
        args.destination_root
        / "13_ACQUISITION_LOGS"
        / "PROVENANCE"
        / f"{BATCH}_MIGRATION_MANIFEST.csv"
    )
    if manifest_path.exists() and not args.refresh:
        raise SystemExit(
            f"{manifest_path} already exists; use --refresh only after reviewing it"
        )

    recorded = datetime.now(timezone.utc).isoformat()
    rows: list[dict[str, object]] = []
    for record in inventory:
        row = manifest_row(record, recorded)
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
                "current source size or SHA-256 differs from the complete inventory; "
                "no copy performed"
            )
            rows.append(row)
            continue

        destination = destination_for(
            record["archive_layer"], record["source_relative_path"]
        )
        original_destination = destination
        destination, path_reason = shorten_destination(
            destination, record, args.destination_root
        )
        row["destination_relative_path"] = destination
        target = args.destination_root / Path(destination)
        prior_target = args.destination_root / Path(original_destination)
        try:
            if prior_target != target and prior_target.exists() and not target.exists():
                raise OSError(
                    "prior destination collision at the unshortened path; "
                    "no relocation or overwrite is permitted"
                )
            if target.exists():
                destination_hash = sha256_file(target)
                row["destination_sha256"] = destination_hash
                row["destination_size_bytes"] = target.stat().st_size
                if destination_hash == record["sha256"]:
                    row["status"] = "already-present-same-hash"
                    row["reason"] = (
                        path_reason or "destination already contains the verified bytes"
                    )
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
                    row["reason"] = path_reason or "additive copy; source retained"
                else:
                    row["status"] = "hash-mismatch-review-required"
                    row["reason"] = (
                        "destination SHA-256 differs from source inventory; source retained"
                    )
        except OSError as error:
            row["status"] = "copy-error"
            row["reason"] = f"{type(error).__name__}: {error}"
        rows.append(row)

    write_csv(manifest_path, MANIFEST_FIELDS, rows)
    hash_manifest_path = (
        args.destination_root
        / "14_AUDITS_VALIDATION"
        / "HASH_MANIFESTS"
        / f"{BATCH}_SHA256_MANIFEST.csv"
    )
    write_hash_manifest(hash_manifest_path, inventory, rows)
    write_reports(
        args.destination_root,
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
    print(
        "Wrote "
        f"{args.destination_root / '14_AUDITS_VALIDATION' / 'RECONCILIATION' / (BATCH + '_RECONCILIATION.md')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
