# Canonical source and document register validation

- **Status:** **FAIL**
- **Generated UTC:** `2026-12-07T12:45:45.200563+00:00`
- **Full destination rehash:** `true`
- **Scope:** mechanical source/document registers only; no substantive
  identity, claim, case, or evidence classification was inferred.

## Checks

| Check | Result | Detail |
|---|---|---|
| `file:01_MASTER_INDEX\INDEXES\ARCHIVE_MIGRATION_COVERAGE.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\sources.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\documents.csv` | **PASS** | present |
| `file:01_MASTER_INDEX\REGISTERS\identifier_allocation_register.csv` | **PASS** | present |
| `file:12_EVIDENCE_CROSS_REFERENCES\document_source_crosswalk.csv` | **PASS** | present |
| `count:sources` | **PASS** | 15930 / 15930 |
| `count:documents` | **PASS** | 14172 / 14172 |
| `count:crosswalk` | **PASS** | 14172 / 14172 |
| `count:allocations` | **PASS** | 30102 / 30102 |
| `unique:coverage-inventory` | **PASS** | 15930 unique / 15930 rows |
| `unique:source-ids` | **PASS** | no duplicate source IDs |
| `unique:document-ids` | **PASS** | no duplicate document IDs |
| `unique:allocation-ids` | **PASS** | no duplicate allocation IDs |
| `unique:allocation-keys` | **PASS** | no duplicate allocation keys |
| `id-format:sources` | **PASS** | all source IDs use S###### format |
| `id-format:documents` | **PASS** | all document IDs use D###### format |
| `coverage-link:sources` | **PASS** | every inventory row has exactly one source row |
| `coverage-link:documents` | **PASS** | only hash-reconciled rows have document rows |
| `allocation-link:sources` | **PASS** | all source rows have permanent allocations |
| `allocation-link:documents` | **PASS** | all document rows have permanent allocations |
| `allocation-id:sources` | **PASS** | source allocation IDs match source rows |
| `allocation-id:documents` | **PASS** | document allocation IDs match document rows |
| `provenance:source-links` | **PASS** | 0 mismatched source links |
| `provenance:document-links` | **PASS** | 0 mismatched document links |
| `duplicate:provenance` | **PASS** | 0 duplicate-group mismatches |
| `provenance:crosswalk` | **PASS** | 0 mismatched crosswalk rows |
| `classification:mechanical-pass` | **PASS** | 0 non-UNKNOWN new classifications |
| `orphan:destinations` | **FAIL** | 14 missing or unsafe document destinations |
| `size:destinations` | **FAIL** | 2035 destination size mismatches |
| `hash:declared-crosswalk` | **PASS** | all document crosswalk rows declare reconciled hashes |
| `hash:full-rehash` | **FAIL** | 2035 rehashed destination mismatches |

## Counts

| Measure | Count |
|---|---:|
| Coverage rows | 15,930 |
| Source rows | 15,930 |
| Document rows | 14,172 |
| Crosswalk rows | 14,172 |
| Allocation rows | 30,102 |
| Exact-hash duplicate groups | 2,209 |
| Destination files checked | 14,158 |
| Destination sizes checked | 14,158 |
| Destinations rehashed | 14,158 |

Existing source evidence, legacy registers, classifications, and Git
history were not modified by validation.
