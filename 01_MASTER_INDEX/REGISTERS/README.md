# Canonical registers

This directory contains the new archive's canonical file-level registers:

- `sources.csv` — one permanent `S` acquisition/source row per inventory row;
- `documents.csv` — one permanent `D` row per hash-reconciled migrated file;
- `identifier_allocation_register.csv` — append-only ID permanence crosswalk.

The coverage input may also contain explicitly reviewed supplemental
acquisitions. The NXIVM/EFTA collection is indexed separately in the
`NXIVM_EFTA_*` registers; those rows retain the same canonical `S`/`D`
provenance links and do not alter the preserved legacy register set.

The legacy register set remains under
`REGISTERS/LEGACY_SOURCE_ARCHIVE/` and is preserved as source material. It is
not silently normalized or replaced.

The current pass is mechanical. It records paths, hashes, LFS state, duplicate
groups, migration status, and provenance. It does not allocate entity, claim,
relationship, event, evidence-item, or case IDs, and all new
`evidence_classification` values are `UNKNOWN`.
