# Canonical source and document register reconciliation

- **Generated UTC:** `2026-12-03T13:41:24.132050+00:00`
- **Input:** `01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv`
- **Operation:** mechanical register creation from preserved paths and hashes
- **Legacy source mutation:** none

## Register result

| Register | Rows |
|---|---:|
| `sources.csv` | 13,383 |
| `documents.csv` | 12,862 |
| `document_source_crosswalk.csv` | 12,862 |
| `identifier_allocation_register.csv` | 26,245 |

Coverage represented in `sources.csv`:

| Coverage state | Rows |
|---|---:|
| `deferred-review` | 469 |
| `excluded-generated-or-backup` | 52 |
| `verified-copy` | 12,862 |

Exact-hash duplicate groups retained: **1,148**.
Every migration-coverage row has an `S` source ID. Only the 12,862 rows with a
hash-reconciled destination have a `D` document ID.

## Deliberate gate

No person, organisation, location, relationship, event, claim,
evidence-item, or case IDs were allocated. All new register rows use
`evidence_classification=UNKNOWN`; existing `FACT`, `STRONGLY SUPPORTED`,
`REPORTED`, `INVESTIGATIVE LEAD`, `HYPOTHESIS`, `NOT ESTABLISHED`, and
`CONTRADICTED` classifications remain in preserved legacy records.
Names in filenames were not resolved into identities, and no substantive
claim was created.

The allocation register is the permanence crosswalk. Future runs must
preserve its existing IDs and append new allocations rather than
renumbering or reusing identifiers.
