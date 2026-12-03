"""Validate the additive NXIVM/EFTA collection.

This validator is intentionally separate from the mechanical canonical
source/document validator. It checks the reviewed collection registers,
original hashes, API-derived cross-references, attachment limitations,
classification boundaries, restricted-derivative inventory, and the
unchanged legacy-material integrity anchor. It does not resolve identities or
upgrade allegations.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
COLLECTION_IDS = [
    "EFTA00129111",
    "EFTA00129247",
    "EFTA00129253",
    "EFTA00155102",
    "EFTA00155104",
    "EFTA00159130",
    "EFTA00732367",
    "EFTA01651430",
    "EFTA01658495",
    "EFTA01660879",
    "EFTA01660880",
    "EFTA01660883",
    "EFTA01660885",
    "EFTA01660888",
    "EFTA01681961",
]
DOCUMENT_REGISTER = (
    ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_DOCUMENT_REGISTER.csv"
)
SOURCE_REGISTER = (
    ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_SOURCE_REGISTER.csv"
)
PAGE_REGISTER = ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_PAGE_REGISTER.csv"
RELATION_REGISTER = (
    ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_RELATION_REGISTER.csv"
)
ATTACHMENT_REGISTER = (
    ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_ATTACHMENT_REGISTER.csv"
)
TRANSCRIPTION_REGISTER = (
    ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_TRANSCRIPTION_REGISTER.csv"
)
PAGE_COMPARISON = (
    ROOT / "01_MASTER_INDEX" / "REGISTERS" / "COLLECTIONS" / "NXIVM_EFTA" / "NXIVM_EFTA_PAGE_COMPARISON.csv"
)
DUPLICATE_REPORT = (
    ROOT
    / "14_AUDITS_VALIDATION"
    / "DUPLICATE_ANALYSIS"
    / "NXIVM_EFTA_DUPLICATE_REPORT.csv"
)
HASH_MANIFEST = (
    ROOT
    / "14_AUDITS_VALIDATION"
    / "HASH_MANIFESTS"
    / "NXIVM_EFTA_SHA256_MANIFEST.csv"
)
SEARCH_COVERAGE = (
    ROOT
    / "14_AUDITS_VALIDATION"
    / "RECONCILIATION"
    / "NXIVM_EFTA_SEARCH_COVERAGE.json"
)
FOLLOWUP_SEARCH_COVERAGE = (
    ROOT
    / "14_AUDITS_VALIDATION"
    / "RECONCILIATION"
    / "NXIVM_EFTA_FOLLOWUP_SEARCH_COVERAGE.json"
)
LEGACY_BASELINE = (
    ROOT / "14_AUDITS_VALIDATION" / "RECONCILIATION" / "NXIVM_LEGACY_BASELINE.json"
)
REPORT = (
    ROOT
    / "14_AUDITS_VALIDATION"
    / "VALIDATION_REPORTS"
    / "NXIVM_EFTA_VALIDATION.md"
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


def safe_path(relative: str) -> Path | None:
    path = (ROOT / relative.replace("/", "\\")).resolve()
    if not path.is_relative_to(ROOT):
        return None
    return path


def legacy_integrity() -> tuple[int, str]:
    result = subprocess.run(
        ["git", "ls-files", "*LEGACY_SOURCE_ARCHIVE*"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    lines: list[str] = []
    for relative in result.stdout.splitlines():
        path = ROOT / relative
        if not path.is_file():
            lines.append(f"{relative}\tMISSING\t0")
            continue
        lines.append(f"{relative}\t{sha256_file(path)}\t{path.stat().st_size}")
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    return len(lines), hashlib.sha256(payload).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--allow-missing-restricted-derivatives",
        action="store_true",
        help="Allow a clean clone without ignored raw derivative files.",
    )
    args = parser.parse_args()

    checks: list[tuple[str, bool, str]] = []
    failures = 0

    def check(name: str, condition: bool, detail: str) -> None:
        nonlocal failures
        checks.append((name, condition, detail))
        if not condition:
            failures += 1

    required = [
        DOCUMENT_REGISTER,
        SOURCE_REGISTER,
        PAGE_REGISTER,
        RELATION_REGISTER,
        ATTACHMENT_REGISTER,
        TRANSCRIPTION_REGISTER,
        PAGE_COMPARISON,
        DUPLICATE_REPORT,
        HASH_MANIFEST,
        SEARCH_COVERAGE,
        FOLLOWUP_SEARCH_COVERAGE,
        LEGACY_BASELINE,
    ]
    for path in required:
        check(
            f"file:{path.relative_to(ROOT)}",
            path.is_file(),
            "present" if path.is_file() else "missing",
        )
    if failures:
        return finish(checks, failures, {}, args)

    documents = read_csv(DOCUMENT_REGISTER)
    sources = read_csv(SOURCE_REGISTER)
    pages = read_csv(PAGE_REGISTER)
    relations = read_csv(RELATION_REGISTER)
    attachments = read_csv(ATTACHMENT_REGISTER)
    transcriptions = read_csv(TRANSCRIPTION_REGISTER)
    page_comparison = read_csv(PAGE_COMPARISON)
    duplicates = read_csv(DUPLICATE_REPORT)
    manifest = read_csv(HASH_MANIFEST)
    coverage = json.loads(SEARCH_COVERAGE.read_text(encoding="utf-8"))
    followup_coverage = json.loads(
        FOLLOWUP_SEARCH_COVERAGE.read_text(encoding="utf-8")
    )
    baseline = json.loads(LEGACY_BASELINE.read_text(encoding="utf-8"))

    document_by_efta = {row["efta_number"]: row for row in documents}
    source_by_efta = {row["efta_number"]: row for row in sources}
    page_by_efta: dict[str, list[dict[str, str]]] = {}
    for row in pages:
        page_by_efta.setdefault(row["efta_number"], []).append(row)

    check(
        "collection:document-count",
        len(documents) == len(COLLECTION_IDS)
        and set(document_by_efta) == set(COLLECTION_IDS),
        f"{len(documents)} rows / {len(COLLECTION_IDS)} expected",
    )
    check(
        "collection:source-count",
        len(sources) == len(COLLECTION_IDS)
        and set(source_by_efta) == set(COLLECTION_IDS),
        f"{len(sources)} rows / {len(COLLECTION_IDS)} expected",
    )
    check(
        "collection:document-ids",
        len({row["document_id"] for row in documents}) == len(documents)
        and all(re.fullmatch(r"D\d{6}", row["document_id"]) for row in documents),
        "unique permanent D IDs in canonical format",
    )
    check(
        "collection:source-ids",
        len({row["source_id"] for row in sources}) == len(sources)
        and all(re.fullmatch(r"S\d{6}", row["source_id"]) for row in sources),
        "unique permanent S IDs in canonical format",
    )
    check(
        "collection:classification-vocabulary",
        all(
            row["evidence_classification"]
            in {"FACT", "REPORTED", "INVESTIGATIVE LEAD", "NOT ESTABLISHED"}
            for row in documents
        ),
        "collection classifications use the controlled taxonomy",
    )
    check(
        "collection:no-entity-or-claim-ids",
        not any(
            re.search(r"\b(?:P|O|L|R|E|C|EV|CA)\d{6}\b", json.dumps(row))
            for row in documents + sources
        ),
        "collection registers allocate only existing S/D IDs",
    )

    bad_originals = 0
    bad_document_links = 0
    bad_urls = 0
    for efta in COLLECTION_IDS:
        doc = document_by_efta.get(efta, {})
        source = source_by_efta.get(efta, {})
        expected_path = (
            f"07_DOCUMENT_ARCHIVE/01_ORIGINALS/NXIVM_EFTA/{efta}.pdf"
        )
        canonical = safe_path(expected_path)
        if canonical is None or not canonical.is_file():
            bad_originals += 1
        elif (
            sha256_file(canonical) != source.get("sha256")
            or str(canonical.stat().st_size) != source.get("size_bytes")
        ):
            bad_originals += 1
        if doc.get("canonical_original_path") != expected_path:
            bad_originals += 1
        if (
            doc.get("source_id") != source.get("source_id")
            or doc.get("source_inventory_id") != source.get("source_inventory_id")
            or doc.get("document_id") == ""
        ):
            bad_document_links += 1
        for field in ("source_url", "viewer_url", "pdf_url"):
            if not re.fullmatch(r"https://epstein-data\.com/.*", source.get(field, "")):
                bad_urls += 1
    check("originals:hashes-and-paths", bad_originals == 0, f"{bad_originals} failures")
    check(
        "provenance:collection-register-links",
        bad_document_links == 0,
        f"{bad_document_links} document/source link failures",
    )
    check("provenance:urls", bad_urls == 0, f"{bad_urls} invalid or missing URLs")

    expected_pages = {
        efta: int(
            next(
                row["page_count"]
                for row in documents
                if row["efta_number"] == efta
            )
        )
        for efta in COLLECTION_IDS
    }
    bad_page_maps = 0
    for efta, expected in expected_pages.items():
        rows = sorted(page_by_efta.get(efta, []), key=lambda row: int(row["pdf_page_1_indexed"]))
        bates = [row["bates_id"] for row in rows]
        if len(rows) != expected or [int(row["pdf_page_1_indexed"]) for row in rows] != list(
            range(1, expected + 1)
        ):
            bad_page_maps += 1
        if len(set(bates)) != len(bates) or not all(
            re.fullmatch(r"EFTA\d{8}", value) for value in bates
        ):
            bad_page_maps += 1
    check(
        "references:page-bates",
        bad_page_maps == 0,
        f"{bad_page_maps} documents have incomplete or invalid page/Bates maps",
    )

    bad_relations = sum(
        1
        for row in relations
        if row["efta_number"] not in COLLECTION_IDS
        or (
            row["related_efta_number"] not in COLLECTION_IDS
            and row["reference_state"] != "EXTERNAL_RELATED_RECORD_NOT_ACQUIRED"
        )
    )
    check(
        "references:related-records",
        bad_relations == 0,
        f"{bad_relations} dangling relation rows",
    )
    comparison_records = {
        row["record_a"] for row in page_comparison
    } | {row["record_b"] for row in page_comparison}
    comparison_assessments = {row["assessment"] for row in page_comparison}
    check(
        "references:page-comparison",
        len(page_comparison) == 10
        and comparison_records
        == {
            "EFTA00129111",
            "EFTA00155104",
            "EFTA01660880",
            "EFTA01681961",
            "EFTA01660885",
        }
        and "SAME_UNDERLYING_LETTER_PACKAGE_CANDIDATE" in comparison_assessments,
        f"{len(page_comparison)} comparison rows retained",
    )
    check(
        "transcriptions:derivative-register",
        len(transcriptions) == 7
        and all(
            row["parent_efta_number"] in COLLECTION_IDS
            and row["classification"] == "DERIVATIVE_NOT_INDEPENDENT_TESTIMONY"
            for row in transcriptions
        ),
        f"{len(transcriptions)} reader-contributed derivative rows retained",
    )
    check(
        "attachments:explicit-occurrences",
        len(attachments) == 4
        and {row["parent_efta_number"] for row in attachments}
        == {
            "EFTA00155102",
            "EFTA00159130",
            "EFTA01660879",
            "EFTA01660883",
        },
        f"{len(attachments)} explicit attachment filename occurrences",
    )
    check(
        "attachments:no-fabricated-document",
        all(
            row["attachment_document_id"] == "NOT_ALLOCATED"
            and row["attachment_source_status"] == "CONTENT_NOT_SEPARATELY_VERIFIED"
            for row in attachments
        ),
        "attachment bytes and a separate D ID were not inferred",
    )

    hashes = [row["sha256"] for row in manifest if row["layer"] == "CANONICAL_ORIGINAL"]
    check(
        "duplicates:exact-hashes",
        len(hashes) == len(COLLECTION_IDS) and len(set(hashes)) == len(hashes),
        "all acquired collection PDFs have distinct exact hashes",
    )
    expected_manifest_originals = {
        f"07_DOCUMENT_ARCHIVE/01_ORIGINALS/NXIVM_EFTA/{efta}.pdf"
        for efta in COLLECTION_IDS
    }
    manifest_originals = {
        row["path"]
        for row in manifest
        if row["layer"] == "CANONICAL_ORIGINAL"
    }
    check(
        "hash-manifest:collection-original-inventory",
        manifest_originals == expected_manifest_originals,
        f"{len(manifest_originals)} canonical original paths inventoried",
    )
    check(
        "duplicates:near-duplicate-report",
        len(duplicates) >= 4
        and all(row["disposition"] in {"RETAIN_SEPARATELY", "EXTERNAL_REFERENCE_ONLY"} for row in duplicates),
        f"{len(duplicates)} relation/candidate rows retained without collapse",
    )

    missing_restricted = 0
    bad_manifest = 0
    for row in manifest:
        path = safe_path(row["path"])
        if path is None:
            bad_manifest += 1
            continue
        if not path.is_file():
            if row["access"] == "SENSITIVE_LOCAL_ONLY_IGNORED_BY_GIT":
                missing_restricted += 1
                continue
            bad_manifest += 1
            continue
        if sha256_file(path) != row["sha256"] or path.stat().st_size != int(row["size_bytes"]):
            bad_manifest += 1
    check("hash-manifest:tracked-originals", bad_manifest == 0, f"{bad_manifest} manifest mismatches")
    restricted_detail = (
        f"{missing_restricted} restricted derivatives absent (allowed in a clean clone)"
        if missing_restricted
        else "all restricted derivatives present in this working archive"
    )
    check(
        "hash-manifest:restricted-derivatives",
        missing_restricted == 0 or args.allow_missing_restricted_derivatives,
        restricted_detail,
    )

    exact = coverage.get("queries", {}).get("NXIVM documents.pdf")
    # The retained query key is quoted by the JSON producer.
    if exact is None:
        exact = coverage.get("queries", {}).get('"NXIVM documents.pdf"')
    exact_ids = {
        row.get("efta_number")
        for row in (exact or {}).get("rows", [])
    }
    check(
        "search-coverage:attachment-query",
        exact_ids
        == {
            "EFTA00155102",
            "EFTA00159130",
            "EFTA01660879",
            "EFTA01660883",
        },
        f"{len(exact_ids)} exact-query records retained",
    )
    check(
        "search-coverage:followup",
        isinstance(followup_coverage.get("queries"), list)
        and len(followup_coverage["queries"]) >= 10
        and all(
            isinstance(row, dict)
            and isinstance(row.get("query"), str)
            and "matching_documents" in row
            and "matching_pages" in row
            for row in followup_coverage["queries"]
        ),
        f"{len(followup_coverage.get('queries', []))} follow-up queries retained",
    )

    current_legacy_count, current_legacy_hash = legacy_integrity()
    check(
        "legacy-integrity:baseline",
        current_legacy_count == int(baseline["file_count"])
        and current_legacy_hash == baseline["sha256_of_sorted_path_hash_size_lines"],
        f"{current_legacy_count} files; aggregate {current_legacy_hash}",
    )
    tracked_sensitive = subprocess.run(
        ["git", "ls-files", "99_QUARANTINE/SENSITIVE_LOCAL_ONLY"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    check(
        "privacy:raw-derivatives-not-tracked",
        tracked_sensitive == ["99_QUARANTINE/SENSITIVE_LOCAL_ONLY/.gitkeep"],
        f"{len(tracked_sensitive)} tracked paths under sensitive quarantine",
    )

    counts = {
        "documents": len(documents),
        "sources": len(sources),
        "pages": len(pages),
        "relations": len(relations),
        "attachments": len(attachments),
        "duplicate_rows": len(duplicates),
        "manifest_rows": len(manifest),
        "restricted_derivatives_missing": missing_restricted,
        "legacy_files": current_legacy_count,
    }
    return finish(checks, failures, counts, args)


def finish(
    checks: list[tuple[str, bool, str]],
    failures: int,
    counts: dict[str, int],
    args: argparse.Namespace,
) -> int:
    generated = datetime.now(timezone.utc).isoformat()
    status = "PASS" if failures == 0 else "FAIL"
    lines = [
        "# NXIVM/EFTA collection validation",
        "",
        f"- **Status:** **{status}**",
        f"- **Generated UTC:** `{generated}`",
        f"- **Restricted derivative missing files allowed:** `{str(args.allow_missing_restricted_derivatives).lower()}`",
        "- **Scope:** additive NXIVM/EFTA provenance, preservation, cross-reference,",
        "  classification-boundary, privacy-path, and legacy-integrity checks.",
        "",
        "## Checks",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for name, passed, detail in checks:
        lines.append(f"| `{name}` | **{'PASS' if passed else 'FAIL'}** | {detail} |")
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
        for key, value in counts.items():
            lines.append(f"| {key.replace('_', ' ').title()} | {value:,} |")
    lines.extend(
        [
            "",
            "The validation does not authenticate source-reported allegations, resolve identities,",
            "or allocate claim/entity/event/evidence/case IDs. Raw sensitive derivatives remain",
            "outside ordinary tracked publication paths.",
            "",
        ]
    )
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(REPORT.read_text(encoding="utf-8"), end="")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
