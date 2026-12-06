# Canonical registers

This directory contains the new archive's canonical file-level registers:

- `sources.csv` — one permanent `S` acquisition/source row per inventory row;
- `documents.csv` — one permanent `D` row per hash-reconciled migrated file;
- `identifier_allocation_register.csv` — append-only ID permanence crosswalk.

The current all-batch global pass contains 14,482 source/coverage rows and
13,947 document/crosswalk rows. Batch O adds 1,062 `WPC-LSIC-*` source rows
and 1,048 hash-reconciled document/crosswalk rows; its 14 deferred source
entries remain in the inventory and migration manifest without document rows.
The Lake Eildon missing-file acquisition adds 37 hash-reconciled source and
document/crosswalk rows.

The coverage input may also contain explicitly reviewed supplemental
acquisitions. Subject-specific registers are kept under
`REGISTERS/COLLECTIONS/<COLLECTION>/`, never alongside the global registers.
The NXIVM/EFTA collection is indexed in
`REGISTERS/COLLECTIONS/NXIVM_EFTA/`; its rows retain canonical `S`/`D`
provenance links and do not alter the preserved legacy register set.

The legacy register set remains under
`REGISTERS/LEGACY_SOURCE_ARCHIVE/` and is preserved as source material. It is
not silently normalized or replaced.

The current pass is mechanical. It records paths, hashes, LFS state, duplicate
groups, migration status, and provenance. It does not allocate entity, claim,
relationship, event, evidence-item, or case IDs, and all new
`evidence_classification` values are `UNKNOWN`.
