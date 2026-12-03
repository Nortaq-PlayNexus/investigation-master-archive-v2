# BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY reconciliation

- **Generated UTC:** `2026-12-03T13:27:55.622438+00:00`
- **Batch:** `BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY`
- **Inventory:** `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_INVENTORY.csv`
- **Manifest:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_MIGRATION_MANIFEST.csv`
- **Operation:** additive copy only; source root was not modified
- **Content handling:** file contents are not reproduced in this report
- **Sensitivity review:** `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_SENSITIVITY_REVIEW.md`

## Result

| Measure | Records |
|---|---:|
| Inventory rows | 7,622 |
| Rows selected for copy | 7,591 |
| Hash-verified destination rows | 7,591 |
| Deferred-review rows | 4 |

## Status counts

| Status | Records |
|---|---:|
| `already-present-same-hash` | 7,591 |
| `excluded-generated-or-backup` | 27 |
| `deferred-review` | 4 |

Deferred and failed rows remain represented in the migration manifest
and source inventory. No source file was deleted, moved, renamed, or
overwritten. Exact-hash duplicate groups remain separate provenance
records.
