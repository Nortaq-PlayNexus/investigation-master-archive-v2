#!/usr/bin/env python3
"""Validate the QRI-20261207 rows independently of historical LFS defects."""

from __future__ import annotations

import argparse
import csv
import hashlib
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


BATCH_PREFIX = "QRI-20261207-"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(4 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True, type=Path)
    parser.add_argument("--report-dir", required=True, type=Path)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    report_dir = args.report_dir.resolve()
    coverage = read_csv(
        root / "01_MASTER_INDEX" / "INDEXES" / "ARCHIVE_MIGRATION_COVERAGE.csv"
    )
    sources = read_csv(root / "01_MASTER_INDEX" / "REGISTERS" / "sources.csv")
    documents = read_csv(root / "01_MASTER_INDEX" / "REGISTERS" / "documents.csv")
    allocations = read_csv(
        root / "01_MASTER_INDEX" / "REGISTERS" / "identifier_allocation_register.csv"
    )
    crosswalk = read_csv(
        root / "12_EVIDENCE_CROSS_REFERENCES" / "document_source_crosswalk.csv"
    )
    qri_coverage = [
        row for row in coverage
        if str(row.get("source_inventory_id") or "").startswith(BATCH_PREFIX)
    ]
    qri_ids = {row["source_inventory_id"] for row in qri_coverage}
    qri_sources = {
        row["source_inventory_id"]: row
        for row in sources
        if row.get("source_inventory_id") in qri_ids
    }
    qri_documents = {
        row["source_inventory_id"]: row
        for row in documents
        if row.get("source_inventory_id") in qri_ids
    }
    qri_allocations = [
        row for row in allocations
        if row.get("source_inventory_id") in qri_ids
    ]
    qri_crosswalk = [
        row for row in crosswalk
        if row.get("source_inventory_id") in qri_ids
    ]
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, passed: bool, detail: str) -> None:
        checks.append((name, passed, detail))

    verified = [
        row for row in qri_coverage if row.get("coverage_state") == "verified-copy"
    ]
    source_only = [
        row for row in qri_coverage if row.get("coverage_state") == "source-only"
    ]
    document_ids = [row.get("document_id", "") for row in qri_documents.values()]
    allocation_ids = [row.get("record_id", "") for row in qri_allocations]
    check("batch coverage rows", len(qri_coverage) == 1448, f"{len(qri_coverage)}")
    check("batch source rows", len(qri_sources) == len(qri_coverage), f"{len(qri_sources)}")
    check("verified-copy rows", len(verified) == 225, f"{len(verified)}")
    check("source-only rows", len(source_only) == 1223, f"{len(source_only)}")
    check(
        "QRI document IDs unique and non-colliding",
        len(document_ids) == len(set(document_ids))
        and not set(document_ids) & {
            row.get("document_id", "")
            for row in documents
            if not str(row.get("source_inventory_id") or "").startswith(BATCH_PREFIX)
        },
        f"{len(document_ids)} document IDs",
    )
    check(
        "QRI allocation IDs unique and non-colliding",
        len(allocation_ids) == len(set(allocation_ids))
        and not set(allocation_ids) & {
            row.get("record_id", "")
            for row in allocations
            if not str(row.get("source_inventory_id") or "").startswith(BATCH_PREFIX)
        },
        f"{len(allocation_ids)} allocation IDs",
    )
    check(
        "QRI source/document allocation links",
        all(
            any(
                allocation.get("source_inventory_id") == inventory_id
                and allocation.get("record_type") == "SOURCE"
                and allocation.get("record_id") == source.get("source_id")
                for allocation in qri_allocations
            )
            and (
                inventory_id not in qri_documents
                or any(
                    allocation.get("source_inventory_id") == inventory_id
                    and allocation.get("record_type") == "DOCUMENT"
                    and allocation.get("record_id") == qri_documents[inventory_id].get("document_id")
                    for allocation in qri_allocations
                )
            )
            for inventory_id, source in qri_sources.items()
        ),
        "all QRI source/document allocations linked",
    )
    check(
        "QRI crosswalk count and links",
        len(qri_crosswalk) == len(verified)
        and all(
            any(
                link.get("source_inventory_id") == inventory_id
                and link.get("document_id") == qri_documents[inventory_id].get("document_id")
                and link.get("source_sha256") == qri_documents[inventory_id].get("sha256")
                and link.get("destination_sha256") == qri_coverage_row.get("destination_sha256")
                and link.get("hash_reconciled") == "true"
                for link in qri_crosswalk
            )
            for qri_coverage_row in verified
            for inventory_id in [qri_coverage_row["source_inventory_id"]]
        ),
        f"{len(qri_crosswalk)} crosswalk rows",
    )

    destination_failures: list[str] = []
    for row in verified:
        destination_text = str(row.get("canonical_destination_relative_path") or "")
        destination = (root / destination_text.replace("/", "\\")).resolve()
        if not destination.is_relative_to(root) or not destination.is_file():
            destination_failures.append(f"{row['source_inventory_id']}:missing-or-unsafe")
            continue
        if destination.stat().st_size != int(row.get("destination_size_bytes") or -1):
            destination_failures.append(f"{row['source_inventory_id']}:size")
            continue
        destination_hash = sha256_file(destination)
        if (
            destination_hash != row.get("source_sha256")
            or destination_hash != row.get("destination_sha256")
            or row.get("hash_reconciled") != "true"
        ):
            destination_failures.append(f"{row['source_inventory_id']}:hash")
    check(
        "QRI destination existence/size/hash",
        not destination_failures,
        f"{len(destination_failures)} failures",
    )
    check(
        "QRI source-only rows have no document IDs",
        all(
            qri_sources[row["source_inventory_id"]].get("document_id")
            == "NOT_APPLICABLE"
            for row in source_only
        ),
        "source-only rows remain source-only",
    )
    check(
        "QRI evidence classifications remain UNKNOWN",
        all(
            row.get("evidence_classification") == "UNKNOWN"
            for row in qri_sources.values()
        )
        and all(
            row.get("evidence_classification") == "UNKNOWN"
            for row in qri_documents.values()
        ),
        "no substantive classification allocated",
    )

    counts = Counter(row.get("coverage_state", "UNKNOWN") for row in qri_coverage)
    lines = [
        "# QRI-20261207 batch validation",
        "",
        f"- Generated UTC: `{datetime.now(timezone.utc).isoformat()}`",
        f"- Repository: `{root}`",
        f"- Batch prefix: `{BATCH_PREFIX}`",
        "- Scope: QRI rows only; historical repository LFS/checkout defects are "
        "reported separately by the canonical validator.",
        "",
        "| Coverage state | Count |",
        "|---|---:|",
    ]
    lines.extend(f"| `{key}` | {value:,} |" for key, value in sorted(counts.items()))
    lines.extend([
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ])
    lines.extend(
        f"| `{name}` | **{'PASS' if passed else 'FAIL'}** | {detail} |"
        for name, passed, detail in checks
    )
    lines.extend([
        "",
        "The full canonical validator currently retains a historical FAIL for "
        "pre-existing destination mismatches outside this QRI batch. This report "
        "does not suppress that result; it isolates the reviewed batch's own "
        "provenance, destination, and hash checks.",
        "",
    ])
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "QUARANTINE_CANONICAL_BATCH_VALIDATION.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    print("\n".join(lines), end="")
    return 0 if all(passed for _, passed, _ in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
