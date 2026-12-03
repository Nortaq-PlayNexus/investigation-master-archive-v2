# BATCH_K_WHOLE_PC_ROYAL_COMMISSION_CASE35 reconciliation

- **Generated UTC:** `2026-12-03T12:58:34.142203+00:00`
- **Batch:** `BATCH_K_WHOLE_PC_ROYAL_COMMISSION_CASE35`
- **Inventory:** `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_ROYAL_COMMISSION_CASE35_INVENTORY.csv`
- **Manifest:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_K_WHOLE_PC_ROYAL_COMMISSION_CASE35_MIGRATION_MANIFEST.csv`
- **Operation:** additive copy only; source root was not modified
- **Content handling:** file contents are not reproduced in this report
- **Sensitivity review:** `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_K_WHOLE_PC_ROYAL_COMMISSION_CASE35_SENSITIVITY_REVIEW.md`

## Result

| Measure | Records |
|---|---:|
| Inventory rows | 1,051 |
| Rows selected for copy | 1,050 |
| Hash-verified destination rows | 1,050 |
| Deferred-review rows | 1 |

## Status counts

| Status | Records |
|---|---:|
| `already-present-same-hash` | 1,050 |
| `deferred-review` | 1 |

Deferred and failed rows remain represented in the migration manifest
and source inventory. No source file was deleted, moved, renamed, or
overwritten. Exact-hash duplicate groups remain separate provenance
records.
