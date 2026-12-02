#!/usr/bin/env python3
"""Validate the Phase 40 register structure, source paths and hashes."""

import csv
import hashlib
import sys
from pathlib import Path


EXPECTED_DIRS = [
    "00_PROJECT_AUDIT",
    "01_SOURCE_REGISTER",
    "02_TCC_2021_FUNDS",
    "03_LFAC_2020_2024",
    "04_SPA_1968_2020",
    "05_PROPERTY_PARCELS",
    "06_ENTITY_IDENTITY",
    "07_GOVERNANCE_AUDIT",
    "08_ACCOUNTS_RECONSTRUCTION",
    "09_FREE_EVIDENCE",
    "10_ANALYTICS",
    "11_FINDINGS",
    "12_NEXT_PHASE",
    "13_VALIDATION",
    "14_RAW_DOCUMENTS",
    "15_DERIVED_DOCUMENTS",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors: list[str] = []

    for directory in EXPECTED_DIRS:
        if not (root / directory).is_dir():
            errors.append(f"missing directory: {directory}")

    csv_paths = sorted(root.rglob("*.csv"))
    counts: dict[str, int] = {}
    for path in csv_paths:
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
        relative = str(path.relative_to(root)).replace("/", "\\")
        counts[relative] = max(0, len(rows) - 1)
        if not rows:
            errors.append(f"empty CSV: {relative}")
            continue
        width = len(rows[0])
        bad_rows = [index + 1 for index, row in enumerate(rows) if len(row) != width]
        if bad_rows:
            errors.append(f"field-count mismatch: {relative}: {bad_rows}")
        records = read_csv(path)
        if records:
            key = next(iter(records[0]))
            values = [record[key] for record in records if record.get(key)]
            duplicates = sorted({value for value in values if values.count(value) > 1})
            if duplicates:
                errors.append(f"duplicate {key} values in {relative}: {duplicates}")

    source_register = root / "01_SOURCE_REGISTER" / "phase40_master_source_register.csv"
    source_rows = read_csv(source_register)
    source_ids = [row["source_id"] for row in source_rows]
    expected_ids = [f"P40-S{index:03d}" for index in range(41)]
    if source_ids != expected_ids:
        errors.append(f"source IDs do not equal P40-S000 through P40-S040: {source_ids}")

    for row in source_rows:
        path = root / row["local_locator"]
        if not path.exists():
            errors.append(f"missing source path: {row['source_id']}: {path}")
            continue
        actual_hash = sha256(path)
        if actual_hash != row["sha256"]:
            errors.append(
                f"hash mismatch: {row['source_id']}: expected {row['sha256']} got {actual_hash}"
            )

    claims_path = root / "11_FINDINGS" / "phase40_claim_register.csv"
    for row in read_csv(claims_path):
        for source_id in row["source_ids"].split(";"):
            if source_id.startswith("P40-") and source_id not in source_ids:
                errors.append(f"unresolved Phase 40 claim source: {row['claim_id']}: {source_id}")

    bundle = root / "14_RAW_DOCUMENTS" / "P40-R000_combined_source_bundle.pdf"
    try:
        import fitz

        document = fitz.open(bundle)
        if document.page_count != 828:
            errors.append(f"unexpected bundle page count: {document.page_count}")
        document.close()
    except Exception as error:  # pragma: no cover - environment diagnostic
        errors.append(f"PDF validation error: {error}")

    manifest = root / "13_VALIDATION" / "SHA256SUMS.txt"
    if not manifest.exists():
        errors.append("missing SHA256SUMS.txt")
    else:
        expected_manifest = {
            path.relative_to(root).as_posix(): sha256(path)
            for path in root.rglob("*")
            if path.is_file()
            and path != manifest
            and "__pycache__" not in path.parts
            and path.suffix != ".pyc"
        }
        actual_manifest: dict[str, str] = {}
        for line_number, line in enumerate(manifest.read_text(encoding="ascii").splitlines(), 1):
            try:
                digest, relative = line.split("  ", 1)
            except ValueError:
                errors.append(f"invalid manifest line: {line_number}")
                continue
            actual_manifest[relative] = digest.upper()
        if actual_manifest != expected_manifest:
            missing = sorted(set(expected_manifest) - set(actual_manifest))
            extra = sorted(set(actual_manifest) - set(expected_manifest))
            mismatched = sorted(
                path
                for path in set(expected_manifest) & set(actual_manifest)
                if expected_manifest[path] != actual_manifest[path]
            )
            errors.append(
                f"manifest mismatch: missing={missing} extra={extra} hash_mismatch={mismatched}"
            )

    print(f"phase40_csv_files={len(csv_paths)}")
    print(f"phase40_source_rows={len(source_rows)}")
    print(f"phase40_register_rows={sum(counts.values())}")
    print(f"phase40_manifest_entries={len(actual_manifest) if manifest.exists() else 0}")
    print(f"phase40_errors={len(errors)}")
    for error in errors:
        print(error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
