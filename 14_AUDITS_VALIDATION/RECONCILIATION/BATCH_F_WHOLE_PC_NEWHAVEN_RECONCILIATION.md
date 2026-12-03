# BATCH_F_WHOLE_PC_NEWHAVEN reconciliation

- **Generated UTC:** `2026-12-03T03:01:33.348678+00:00`
- **Batch:** `BATCH_F_WHOLE_PC_NEWHAVEN`
- **Inventory:** `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_NEWHAVEN_INVENTORY.csv`
- **Manifest:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_F_WHOLE_PC_NEWHAVEN_MIGRATION_MANIFEST.csv`
- **Operation:** additive copy only; source root was not modified
- **Content handling:** file contents are not reproduced in this report
- **Sensitivity review:** `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_F_WHOLE_PC_NEWHAVEN_SENSITIVITY_REVIEW.md`

## Result

| Measure | Records |
|---|---:|
| Inventory rows | 405 |
| Rows selected for copy | 0 |
| Hash-verified destination rows | 0 |
| Deferred-review rows | 405 |

## Status counts

| Status | Records |
|---|---:|
| `deferred-review` | 405 |

Deferred and failed rows remain represented in the migration manifest
and source inventory. No source file was deleted, moved, renamed, or
overwritten. Exact-hash duplicate groups remain separate provenance
records.
