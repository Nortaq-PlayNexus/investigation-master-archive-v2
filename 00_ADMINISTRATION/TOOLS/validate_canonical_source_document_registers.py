"""Validate the mechanical canonical source/document register layer.

The validator checks register relationships and destination files without
changing any archive evidence. Use --rehash for a full SHA-256 pass over every
hash-reconciled destination.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import re


SCRIPT_ROOT = Path(__file__).resolve().parents[2]
REGISTERS_ROOT = SCRIPT_ROOT / "01_MASTER_INDEX" / "REGISTERS"
COVERAGE_PATH = (
    SCRIPT_ROOT / "01_MASTER_INDEX" / "INDEXES" / "ARCHIVE_MIGRATION_COVERAGE.csv"
)
SOURCES_PATH = REGISTERS_ROOT / "sources.csv"
DOCUMENTS_PATH = REGISTERS_ROOT / "documents.csv"
ALLOCATION_PATH = REGISTERS_ROOT / "identifier_allocation_register.csv"
CROSSWALK_PATH = (
    SCRIPT_ROOT / "12_EVIDENCE_CROSS_REFERENCES" / "document_source_crosswalk.csv"
)
REPORT_PATH = (
    SCRIPT_ROOT
    / "14_AUDITS_VALIDATION"
    / "RECONCILIATION"
    / "CANONICAL_SOURCE_DOCUMENT_REGISTER_VALIDATION.md"
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def safe_destination(relative_path: str) -> Path | None:
    if not relative_path or relative_path == "NOT_APPLICABLE":
        return None
    destination = (SCRIPT_ROOT / relative_path.replace("/", "\\")).resolve()
    if not destination.is_relative_to(SCRIPT_ROOT):
        return None
    return destination


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--rehash",
        action="store_true",
        help="Recompute SHA-256 for every hash-reconciled destination.",
    )
    args = parser.parse_args()

    generated_utc = datetime.now(timezone.utc).isoformat()
    checks: list[tuple[str, bool, str]] = []
    failures = 0

    def check(name: str, condition: bool, detail: str) -> None:
        nonlocal failures
        checks.append((name, condition, detail))
        if not condition:
            failures += 1

    required = [
        COVERAGE_PATH,
        SOURCES_PATH,
        DOCUMENTS_PATH,
        ALLOCATION_PATH,
        CROSSWALK_PATH,
    ]
    for path in required:
        check(
            f"file:{path.relative_to(SCRIPT_ROOT)}",
            path.is_file(),
            "present" if path.is_file() else "missing",
        )
    if failures:
        report = render_report(
            generated_utc,
            args.rehash,
            checks,
            {},
            "FAIL",
        )
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(report, encoding="utf-8")
        print(report, end="")
        return 1

    coverage = read_csv(COVERAGE_PATH)
    sources = read_csv(SOURCES_PATH)
    documents = read_csv(DOCUMENTS_PATH)
    allocations = read_csv(ALLOCATION_PATH)
    crosswalk = read_csv(CROSSWALK_PATH)
    coverage_by_id = {row["source_inventory_id"]: row for row in coverage}
    source_by_inventory = {row["source_inventory_id"]: row for row in sources}
    document_by_inventory = {row["source_inventory_id"]: row for row in documents}
    document_by_id = {row["document_id"]: row for row in documents}
    crosswalk_by_id = {row["document_id"]: row for row in crosswalk}

    expected_verified = {
        row["source_inventory_id"]
        for row in coverage
        if row["coverage_state"] == "verified-copy"
    }
    duplicate_groups = {
        row["duplicate_group"] for row in coverage if row["duplicate_group"]
    }
    allocation_keys = {
        (row["record_type"], row["source_inventory_id"]) for row in allocations
    }
    allocation_by_key = {
        (row["record_type"], row["source_inventory_id"]): row["record_id"]
        for row in allocations
    }
    allocation_ids = [row["record_id"] for row in allocations]

    check("count:sources", len(sources) == len(coverage), f"{len(sources)} / {len(coverage)}")
    check(
        "count:documents",
        len(documents) == len(expected_verified),
        f"{len(documents)} / {len(expected_verified)}",
    )
    check(
        "count:crosswalk",
        len(crosswalk) == len(documents),
        f"{len(crosswalk)} / {len(documents)}",
    )
    check(
        "count:allocations",
        len(allocations) == len(sources) + len(documents),
        f"{len(allocations)} / {len(sources) + len(documents)}",
    )
    check(
        "unique:coverage-inventory",
        len(coverage_by_id) == len(coverage),
        f"{len(coverage_by_id)} unique / {len(coverage)} rows",
    )
    check(
        "unique:source-ids",
        len({row["source_id"] for row in sources}) == len(sources),
        "no duplicate source IDs" if len({row["source_id"] for row in sources}) == len(sources) else "duplicates found",
    )
    check(
        "unique:document-ids",
        len(document_by_id) == len(documents),
        "no duplicate document IDs" if len(document_by_id) == len(documents) else "duplicates found",
    )
    check(
        "unique:allocation-ids",
        len(set(allocation_ids)) == len(allocation_ids),
        "no duplicate allocation IDs" if len(set(allocation_ids)) == len(allocation_ids) else "duplicates found",
    )
    check(
        "unique:allocation-keys",
        len(allocation_keys) == len(allocations),
        "no duplicate allocation keys" if len(allocation_keys) == len(allocations) else "duplicates found",
    )
    check(
        "id-format:sources",
        all(re.fullmatch(r"S\d{6}", row["source_id"]) for row in sources),
        "all source IDs use S###### format",
    )
    check(
        "id-format:documents",
        all(re.fullmatch(r"D\d{6}", row["document_id"]) for row in documents),
        "all document IDs use D###### format",
    )
    check(
        "coverage-link:sources",
        set(source_by_inventory) == set(coverage_by_id),
        "every inventory row has exactly one source row",
    )
    check(
        "coverage-link:documents",
        set(document_by_inventory) == expected_verified,
        "only hash-reconciled rows have document rows",
    )

    bad_source_links = 0
    bad_document_links = 0
    bad_duplicate_links = 0
    bad_classifications = 0
    bad_destinations = 0
    bad_sizes = 0
    rehashed = 0
    bad_hashes = 0
    for inventory_id, source in source_by_inventory.items():
        coverage_row = coverage_by_id.get(inventory_id)
        if coverage_row is None:
            bad_source_links += 1
            continue
        if source["sha256"] != coverage_row["source_sha256"]:
            bad_source_links += 1
        expected_duplicate_group = coverage_row["duplicate_group"] or "UNKNOWN"
        if source["duplicate_group"] != expected_duplicate_group:
            bad_duplicate_links += 1
        if source["evidence_classification"] != "UNKNOWN":
            bad_classifications += 1
        if inventory_id in expected_verified:
            document = document_by_inventory.get(inventory_id)
            if document is None:
                bad_document_links += 1
                continue
            if (
                source["document_id"] != document["document_id"]
                or document["source_id"] != source["source_id"]
                or document["sha256"] != source["sha256"]
                or document["duplicate_group"] != expected_duplicate_group
            ):
                bad_document_links += 1
            if document["evidence_classification"] != "UNKNOWN":
                bad_classifications += 1
            destination = safe_destination(document["canonical_path"])
            if destination is None or not destination.is_file():
                bad_destinations += 1
                continue
            if destination.stat().st_size != int(document["size_bytes"]):
                bad_sizes += 1
            if args.rehash:
                rehashed += 1
                if sha256_file(destination) != document["sha256"]:
                    bad_hashes += 1
        elif source["document_id"] != "NOT_APPLICABLE":
            bad_document_links += 1

    bad_crosswalk = 0
    for link in crosswalk:
        document = document_by_id.get(link["document_id"])
        source = source_by_inventory.get(link["source_inventory_id"])
        coverage_row = coverage_by_id.get(link["source_inventory_id"])
        if (
            document is None
            or source is None
            or coverage_row is None
            or link["source_id"] != source["source_id"]
            or link["document_id"] != document["document_id"]
            or link["canonical_document_path"] != document["canonical_path"]
            or link["source_sha256"] != link["destination_sha256"]
            or link["source_sha256"] != document["sha256"]
            or link["destination_sha256"] != coverage_row["destination_sha256"]
            or link["hash_reconciled"] != "true"
        ):
            bad_crosswalk += 1

    source_allocation_keys = {
        ("SOURCE", row["source_inventory_id"]) for row in sources
    }
    document_allocation_keys = {
        ("DOCUMENT", row["source_inventory_id"]) for row in documents
    }
    allocation_key_set = allocation_keys
    check(
        "allocation-link:sources",
        source_allocation_keys <= allocation_key_set,
        "all source rows have permanent allocations",
    )
    check(
        "allocation-link:documents",
        document_allocation_keys <= allocation_key_set,
        "all document rows have permanent allocations",
    )
    check(
        "allocation-id:sources",
        all(
            allocation_by_key.get(("SOURCE", row["source_inventory_id"]))
            == row["source_id"]
            for row in sources
        ),
        "source allocation IDs match source rows",
    )
    check(
        "allocation-id:documents",
        all(
            allocation_by_key.get(("DOCUMENT", row["source_inventory_id"]))
            == row["document_id"]
            for row in documents
        ),
        "document allocation IDs match document rows",
    )
    check(
        "provenance:source-links",
        bad_source_links == 0,
        f"{bad_source_links} mismatched source links",
    )
    check(
        "provenance:document-links",
        bad_document_links == 0,
        f"{bad_document_links} mismatched document links",
    )
    check(
        "duplicate:provenance",
        bad_duplicate_links == 0,
        f"{bad_duplicate_links} duplicate-group mismatches",
    )
    check(
        "provenance:crosswalk",
        bad_crosswalk == 0,
        f"{bad_crosswalk} mismatched crosswalk rows",
    )
    check(
        "classification:mechanical-pass",
        bad_classifications == 0,
        f"{bad_classifications} non-UNKNOWN new classifications",
    )
    check(
        "orphan:destinations",
        bad_destinations == 0,
        f"{bad_destinations} missing or unsafe document destinations",
    )
    check(
        "size:destinations",
        bad_sizes == 0,
        f"{bad_sizes} destination size mismatches",
    )
    check(
        "hash:declared-crosswalk",
        all(row["hash_reconciled"] == "true" for row in crosswalk),
        "all document crosswalk rows declare reconciled hashes",
    )
    if args.rehash:
        check("hash:full-rehash", bad_hashes == 0, f"{bad_hashes} rehashed destination mismatches")

    counts = {
        "coverage_rows": len(coverage),
        "source_rows": len(sources),
        "document_rows": len(documents),
        "crosswalk_rows": len(crosswalk),
        "allocation_rows": len(allocations),
        "duplicate_groups": len(duplicate_groups),
        "destination_files_checked": len(documents) - bad_destinations,
        "destination_sizes_checked": len(documents) - bad_destinations,
        "destinations_rehashed": rehashed,
    }
    status = "PASS" if failures == 0 else "FAIL"
    report = render_report(generated_utc, args.rehash, checks, counts, status)
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(report, end="")
    return 0 if failures == 0 else 1


def render_report(
    generated_utc: str,
    rehash: bool,
    checks: list[tuple[str, bool, str]],
    counts: dict[str, int],
    status: str,
) -> str:
    lines = [
        "# Canonical source and document register validation",
        "",
        f"- **Status:** **{status}**",
        f"- **Generated UTC:** `{generated_utc}`",
        f"- **Full destination rehash:** `{str(rehash).lower()}`",
        "- **Scope:** mechanical source/document registers only; no substantive",
        "  identity, claim, case, or evidence classification was inferred.",
        "",
        "## Checks",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for name, passed, detail in checks:
        result = "PASS" if passed else "FAIL"
        lines.append(f"| `{name}` | **{result}** | {detail} |")
    if counts:
        lines.extend(
            [
                "",
                "## Counts",
                "",
                "| Measure | Count |",
                "|---|---:|",
            ]
        )
        labels = {
            "coverage_rows": "Coverage rows",
            "source_rows": "Source rows",
            "document_rows": "Document rows",
            "crosswalk_rows": "Crosswalk rows",
            "allocation_rows": "Allocation rows",
            "duplicate_groups": "Exact-hash duplicate groups",
            "destination_files_checked": "Destination files checked",
            "destination_sizes_checked": "Destination sizes checked",
            "destinations_rehashed": "Destinations rehashed",
        }
        for key, label in labels.items():
            if key in counts:
                lines.append(f"| {label} | {counts[key]:,} |")
    lines.extend(
        [
            "",
            "Existing source evidence, legacy registers, classifications, and Git",
            "history were not modified by validation.",
            "",
        ]
    )
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main())
