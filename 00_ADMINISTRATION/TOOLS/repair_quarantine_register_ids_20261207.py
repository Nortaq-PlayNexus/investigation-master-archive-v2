#!/usr/bin/env python3
"""Repair only the newly generated QRI document-ID allocation rows.

The first reconciliation pass used a generic numeric-ID helper that selected
``source_id`` before ``document_id`` in the document register. This tool
preserves every row and source inventory ID, but corrects the QRI document IDs
and all links that point to them. It is idempotent once QRI IDs are unique.
"""

from __future__ import annotations

import argparse
import csv
import re
import sqlite3
from pathlib import Path


BATCH_PREFIX = "QRI-20261207-"


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def max_numeric(rows: list[dict[str, str]], field: str, prefix: str) -> int:
    maximum = 0
    pattern = re.compile(re.escape(prefix) + r"(\d+)")
    for row in rows:
        match = pattern.fullmatch(str(row.get(field) or ""))
        if match:
            maximum = max(maximum, int(match.group(1)))
    return maximum


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True, type=Path)
    parser.add_argument("--state-db", type=Path)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    registers = root / "01_MASTER_INDEX" / "REGISTERS"
    sources_path = registers / "sources.csv"
    documents_path = registers / "documents.csv"
    allocations_path = registers / "identifier_allocation_register.csv"
    crosswalk_path = root / "12_EVIDENCE_CROSS_REFERENCES" / "document_source_crosswalk.csv"

    source_fields, sources = read_csv(sources_path)
    document_fields, documents = read_csv(documents_path)
    allocation_fields, allocations = read_csv(allocations_path)
    crosswalk_fields, crosswalk = read_csv(crosswalk_path)
    qri_documents = [
        row for row in documents
        if str(row.get("source_inventory_id") or "").startswith(BATCH_PREFIX)
    ]
    if not qri_documents:
        print("No QRI document rows found; nothing to repair.")
        return 0
    qri_ids = [str(row.get("document_id") or "") for row in qri_documents]
    non_qri_ids = {
        str(row.get("document_id") or "")
        for row in documents
        if not str(row.get("source_inventory_id") or "").startswith(BATCH_PREFIX)
    }
    if len(qri_ids) == len(set(qri_ids)) and not set(qri_ids) & non_qri_ids:
        print("QRI document IDs are already unique; nothing to repair.")
        return 0

    next_document = max_numeric(
        [
            row for row in documents
            if not str(row.get("source_inventory_id") or "").startswith(BATCH_PREFIX)
        ],
        "document_id",
        "D",
    ) + 1
    mapping: dict[str, str] = {}
    source_to_document: dict[str, str] = {}
    for row in sorted(qri_documents, key=lambda item: item["source_inventory_id"]):
        inventory_id = row["source_inventory_id"]
        new_id = f"D{next_document:06d}"
        next_document += 1
        mapping[inventory_id] = new_id
        source_to_document[row["source_id"]] = new_id

    for row in documents:
        inventory_id = str(row.get("source_inventory_id") or "")
        if inventory_id in mapping:
            row["document_id"] = mapping[inventory_id]
    for row in sources:
        inventory_id = str(row.get("source_inventory_id") or "")
        if inventory_id in mapping:
            row["document_id"] = mapping[inventory_id]
    for row in allocations:
        inventory_id = str(row.get("source_inventory_id") or "")
        if (
            inventory_id in mapping
            and str(row.get("record_type") or "") == "DOCUMENT"
        ):
            row["record_id"] = mapping[inventory_id]
    for row in crosswalk:
        inventory_id = str(row.get("source_inventory_id") or "")
        if inventory_id in mapping:
            row["document_id"] = mapping[inventory_id]

    write_csv(sources_path, source_fields, sources)
    write_csv(documents_path, document_fields, documents)
    write_csv(allocations_path, allocation_fields, allocations)
    write_csv(crosswalk_path, crosswalk_fields, crosswalk)

    if args.state_db and args.state_db.is_file():
        connection = sqlite3.connect(args.state_db)
        for source_id, document_id in source_to_document.items():
            connection.execute(
                "UPDATE files SET document_id=? WHERE source_id=?",
                (document_id, source_id),
            )
        connection.commit()
        connection.close()

    print(
        f"Repaired {len(mapping)} QRI document IDs; "
        f"assigned range D{next_document - len(mapping):06d}-D{next_document - 1:06d}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
