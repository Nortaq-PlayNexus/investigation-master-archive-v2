# BATCH_H_WHOLE_PC_WHOI_TITANIC reconciliation

- **Generated UTC:** `2026-12-03T05:53:00.873242+00:00`
- **Batch:** `BATCH_H_WHOLE_PC_WHOI_TITANIC`
- **Inventory:** `C:/Users/PlayNexus/investigation-master-archive-v2/13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_WHOI_TITANIC_INVENTORY.csv`
- **Manifest:** `C:/Users/PlayNexus/investigation-master-archive-v2/13_ACQUISITION_LOGS/PROVENANCE/BATCH_H_WHOLE_PC_WHOI_TITANIC_MIGRATION_MANIFEST.csv`
- **Operation:** additive copy only; source root was not modified
- **Content handling:** file contents are not reproduced in this report
- **Sensitivity review:** `C:/Users/PlayNexus/investigation-master-archive-v2/14_AUDITS_VALIDATION/RECONCILIATION/BATCH_H_WHOLE_PC_WHOI_TITANIC_SENSITIVITY_REVIEW.md`

## Result

| Measure | Records |
|---|---:|
| Inventory rows | 23 |
| Rows selected for copy | 4 |
| Hash-verified destination rows | 4 |
| Deferred-review rows | 19 |

## Status counts

| Status | Records |
|---|---:|
| `deferred-review` | 19 |
| `copied-and-hash-verified` | 4 |

Deferred and failed rows remain represented in the migration manifest
and source inventory. No source file was deleted, moved, renamed, or
overwritten. Exact-hash duplicate groups remain separate provenance
records.
