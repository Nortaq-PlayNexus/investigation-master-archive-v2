"""Copy the first controlled batch from the legacy archive.

This is an additive migration helper. It reads the Phase 1 repository
inventory, copies eligible files into the new architecture, and writes an
append-only-style manifest. It never deletes or modifies the source checkout.

The first batch deliberately defers LFS pointer-only originals, generated
cache/bytecode material, and restricted local-only paths. A pointer is not
copied as though it were the original document.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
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

DESTINATION_ROOTS = {
    "source-or-evidence": "07_DOCUMENT_ARCHIVE/01_ORIGINALS/LEGACY_SOURCE_ARCHIVE",
    "register-or-index": "01_MASTER_INDEX/REGISTERS/LEGACY_SOURCE_ARCHIVE",
    "derived-research-or-report": "11_RESEARCH_ANALYSIS/REPORTS/LEGACY_SOURCE_ARCHIVE",
    "tool-or-script": "00_ADMINISTRATION/TOOLS/LEGACY_SOURCE_ARCHIVE",
    "generated-dashboard": "15_EXPORTS_REPORTS/REPORTS/LEGACY_DASHBOARD",
    "security-and-control": "00_ADMINISTRATION/CONTROL/LEGACY_SOURCE_ARCHIVE",
    "audit-and-validation": "14_AUDITS_VALIDATION/LEGACY_SOURCE_ARCHIVE",
    "configuration": "00_ADMINISTRATION/CONTROL/LEGACY_SOURCE_ARCHIVE",
    "repository-administration": "00_ADMINISTRATION/CONTROL/LEGACY_SOURCE_ARCHIVE",
    "quarantine-or-unclassified": "99_QUARANTINE/UNCLASSIFIED/LEGACY_SOURCE_ARCHIVE",
    "unreadable": "99_QUARANTINE/UNCLASSIFIED/LEGACY_SOURCE_ARCHIVE",
}

PHASE1_SOURCE_OUTPUTS = {
    "MASTER_ARCHIVE_INVENTORY.csv",
    "MASTER_ARCHIVE_INVENTORY.json",
    "PHASE1_SCOPE_REGISTER.csv",
    "PHASE1_ARTIFACT_MANIFEST.csv",
}
MAX_DESTINATION_PATH_CHARS = 240


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def is_restricted(relative: str) -> bool:
    return bool(
        re.search(
            r"(?i)(?:^|/)(?:local_only|sensitive_local_only|secrets|credentials|private_keys)(?:/|$)",
            relative,
        )
    )


def is_generated(relative: str, filename: str) -> bool:
    lower = relative.lower()
    return (
        filename.lower().endswith((".pyc", ".pyo", ".bak", ".tmp"))
        or "/__pycache__/" in lower
        or "/node_modules/" in lower
        or "/dist/" in lower
        or "/browser-profile/" in lower
    )


def is_untrusted_executable(filename: str) -> bool:
    return filename.lower().endswith((".exe", ".msi", ".dll"))


def destination_for(
    record: dict[str, object],
    include_lfs_hydrated: bool = False,
) -> tuple[str, str]:
    relative = str(record["repository_relative_path"])
    filename = str(record["file_name"])
    if filename in PHASE1_SOURCE_OUTPUTS and "PHASE1_INVENTORY" in relative:
        return "", "already represented by the new repository Phase 1 inventory"
    if is_restricted(relative):
        return "", "restricted local-only path; retain source and manifest only"
    if is_generated(relative, filename):
        return "", "generated/cache/bytecode material is excluded from first batch"
    if is_untrusted_executable(filename):
        return "", "executable/binary retained at source pending security review"
    if bool(record["lfs_pointer"]) and not include_lfs_hydrated:
        return "", "LFS pointer-only source deferred until controlled hydration"
    root = DESTINATION_ROOTS.get(str(record["archive_layer"]))
    if not root:
        return "", "no approved destination mapping; review required"
    return f"{root}/{relative}", ""


def shorten_destination(
    destination: str,
    record: dict[str, object],
    destination_root: Path,
) -> tuple[str, str]:
    """Keep Windows checkout paths below the ordinary MAX_PATH boundary.

    The original source path and filename remain unchanged in the migration
    manifest. Only the new copy's path is shortened, with a stable inventory
    ID and source hash so the mapping is explicit and collision-resistant.
    """

    if len(str(destination_root / Path(destination))) <= MAX_DESTINATION_PATH_CHARS:
        return destination, ""

    if "/LEGACY_SOURCE_ARCHIVE/" in destination:
        prefix = destination.split("/LEGACY_SOURCE_ARCHIVE/", 1)[0]
        short_root = f"{prefix}/LEGACY_SOURCE_ARCHIVE/LONG_PATHS"
    elif "/LEGACY_DASHBOARD/" in destination:
        prefix = destination.split("/LEGACY_DASHBOARD/", 1)[0]
        short_root = f"{prefix}/LEGACY_DASHBOARD/LONG_PATHS"
    else:
        short_root = "99_QUARANTINE/UNCLASSIFIED/LONG_PATHS"

    original_name = str(record["file_name"])
    suffix = Path(original_name).suffix
    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", original_name)
    inventory_id = str(record["inventory_id"])
    digest = str(record["sha256"])[:16] or inventory_id
    candidate = f"{short_root}/{inventory_id}_{safe_name[:72]}"
    if len(str(destination_root / Path(candidate))) > MAX_DESTINATION_PATH_CHARS:
        candidate = f"{short_root}/{inventory_id}_{digest}{suffix}"
    return candidate, "destination path shortened; original source path retained in manifest"


def base_manifest_row(record: dict[str, object], batch: str, recorded: str) -> dict[str, object]:
    return {
        "migration_id": f"MIG-{int(str(record['inventory_id']).split('-')[-1]):06d}",
        "batch": batch,
        "source_inventory_id": record["inventory_id"],
        "source_relative_path": record["repository_relative_path"],
        "source_absolute_path": record["absolute_path"],
        "destination_relative_path": "",
        "operation": "copy",
        "status": "",
        "reason": "",
        "source_sha256": record["sha256"],
        "destination_sha256": "",
        "source_size_bytes": record["size_bytes"],
        "destination_size_bytes": "",
        "source_lfs_tracked": record["lfs_tracked"],
        "source_lfs_pointer": record["lfs_pointer"],
        "recorded_utc": recorded,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inventory",
        type=Path,
        default=SCRIPT_ROOT / "MASTER_ARCHIVE_INVENTORY.json",
    )
    parser.add_argument(
        "--destination-root",
        type=Path,
        default=SCRIPT_ROOT,
    )
    parser.add_argument("--batch", default="BATCH_A_METADATA_DERIVED")
    parser.add_argument(
        "--include-lfs-hydrated",
        action="store_true",
        help="Copy LFS-tracked rows only when their source checkout is hydrated.",
    )
    parser.add_argument(
        "--only-lfs",
        action="store_true",
        help="Process only rows marked as LFS-tracked in the inventory.",
    )
    args = parser.parse_args()

    inventory = json.loads(args.inventory.read_text(encoding="utf-8"))
    records = inventory["records"]
    recorded = datetime.now(timezone.utc).isoformat()
    manifest: list[dict[str, object]] = []
    statuses: Counter[str] = Counter()

    for record in records:
        if args.only_lfs and not bool(record["lfs_tracked"]):
            continue
        row = base_manifest_row(record, args.batch, recorded)
        destination, reason = destination_for(
            record,
            include_lfs_hydrated=args.include_lfs_hydrated,
        )
        if not destination:
            if (
                "LFS pointer-only" in reason
                and not args.include_lfs_hydrated
            ):
                row["status"] = "deferred-lfs-hydration"
            elif any(
                marker in reason
                for marker in ("review", "restricted", "security")
            ):
                row["status"] = "deferred-review"
            else:
                row["status"] = "not-copied-represented-or-generated"
            row["reason"] = reason
            manifest.append(row)
            statuses[str(row["status"])] += 1
            continue

        original_destination = destination
        destination, path_reason = shorten_destination(
            destination,
            record,
            args.destination_root,
        )
        row["destination_relative_path"] = destination
        source = Path(str(record["absolute_path"]))
        target = args.destination_root / Path(destination)
        prior_target = args.destination_root / Path(original_destination)
        if not source.exists():
            row["status"] = "source-missing"
            row["reason"] = "source path disappeared after inventory"
            manifest.append(row)
            statuses[str(row["status"])] += 1
            continue
        if (
            bool(record["lfs_pointer"])
            and args.include_lfs_hydrated
            and source.stat().st_size != int(record["size_bytes"])
        ):
            row["status"] = "deferred-lfs-hydration"
            row["reason"] = (
                "LFS source is still a pointer or has not reached its declared size"
            )
            manifest.append(row)
            statuses[str(row["status"])] += 1
            continue

        try:
            if (
                prior_target != target
                and prior_target.exists()
                and not target.exists()
            ):
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(prior_target), str(target))
                reason = (
                    "relocated a prior partial copy to the safe destination path"
                )
            if target.exists():
                destination_hash = sha256_file(target)
                row["destination_sha256"] = destination_hash
                row["destination_size_bytes"] = target.stat().st_size
                if destination_hash == str(record["sha256"]):
                    row["status"] = "already-present-same-hash"
                    row["reason"] = (
                        reason
                        or "destination already contains the verified bytes"
                    )
                else:
                    row["status"] = "collision-review-required"
                    row["reason"] = "destination exists with a different SHA-256; no overwrite performed"
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
                destination_hash = sha256_file(target)
                row["destination_sha256"] = destination_hash
                row["destination_size_bytes"] = target.stat().st_size
                if destination_hash == str(record["sha256"]):
                    row["status"] = "copied-and-hash-verified"
                    row["reason"] = (
                        path_reason
                        or "additive copy; source retained"
                    )
                else:
                    row["status"] = "hash-mismatch-review-required"
                    row["reason"] = "destination hash differs from inventory; source retained and operation halted for this row"
        except OSError as error:
            row["status"] = "copy-error"
            row["reason"] = f"{type(error).__name__}: {error}"
        manifest.append(row)
        statuses[str(row["status"])] += 1

    manifest_path = (
        args.destination_root
        / "13_ACQUISITION_LOGS"
        / "PROVENANCE"
        / f"{args.batch}_MIGRATION_MANIFEST.csv"
    )
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        writer.writerows(manifest)

    print(f"Processed {len(manifest):,} inventory rows")
    for status, count in statuses.most_common():
        print(f"{status}: {count:,}")
    print(f"Wrote {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
