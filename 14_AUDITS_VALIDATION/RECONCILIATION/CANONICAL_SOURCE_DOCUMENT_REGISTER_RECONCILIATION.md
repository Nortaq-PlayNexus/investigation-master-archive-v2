# Canonical source and document register reconciliation

- **Generated UTC:** `2026-12-03T01:31:00.758977+00:00`
- **Input:** `01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv`
- **Operation:** mechanical register creation from preserved paths and hashes
- **Legacy source mutation:** none

## Register result

| Register | Rows |
|---|---:|
| `sources.csv` | 4,147 |
| `documents.csv` | 4,117 |
| `document_source_crosswalk.csv` | 4,117 |
| `identifier_allocation_register.csv` | 8,264 |

Coverage represented in `sources.csv`:

| Coverage state | Rows |
|---|---:|
| `deferred-review` | 1 |
| `excluded-generated-or-backup` | 25 |
| `represented-by-existing-archive-output` | 4 |
| `verified-copy` | 4,117 |

Exact-hash duplicate groups retained: **424**.
Every migration-coverage row has an `S` source ID. Only the 4,117 rows with a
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
