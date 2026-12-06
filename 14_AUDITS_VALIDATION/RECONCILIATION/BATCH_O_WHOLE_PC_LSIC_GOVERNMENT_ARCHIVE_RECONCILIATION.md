# BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE reconciliation

- **Generated UTC:** `2026-12-06T06:28:21.567906+00:00`
- **Batch:** `BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE`
- **Inventory:** `C:/Users/PlayNexus/investigation-master-archive-v2/13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY.csv`
- **Manifest:** `C:/Users/PlayNexus/investigation-master-archive-v2/13_ACQUISITION_LOGS/PROVENANCE/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_MIGRATION_MANIFEST.csv`
- **Operation:** additive copy only; source workspace was not modified
- **Content handling:** file contents are not reproduced in this report

## Result

| Measure | Records | Bytes |
|---|---:|---:|
| Inventory rows | 1,062 | 683,705,308 |
| Rows selected for copy | 1,048 | 683,598,919 |
| Hash-verified destination rows | 1,048 | 683,598,919 |
| Deferred/incomplete rows | 14 | 106,389 |

## Status counts

| Status | Records |
|---|---:|
| `already-present-same-hash` | 1,048 |
| `deferred-review` | 14 |

## Incomplete source entries

Zero-byte entries remain represented in the inventory and migration
manifest, but are not presented as complete originals.

- `docs/media.txt`
- `nohup.out`
- `prov-adopt.html`
- `prov-explore.html`
- `prov-hb.html`
- `prov-justice.html`
- `prov-of.html`
- `prov-rdas.html`
- `prov-topics.html`
- `retry.txt`
- `subs_only.txt`
- `t.html`

No source file was deleted, moved, renamed, or overwritten. Exact-hash
duplicates remain separate provenance records.

Volatile crawler work files are represented in the inventory but remain
deferred until a stopped-source re-inventory establishes stable bytes.
