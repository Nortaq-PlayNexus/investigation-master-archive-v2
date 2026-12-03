# BATCH_G_WHOLE_PC_GOVDOCS reconciliation

- **Generated UTC:** `2026-12-03T03:07:49.590899+00:00`
- **Batch:** `BATCH_G_WHOLE_PC_GOVDOCS`
- **Inventory:** `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_GOVDOCS_INVENTORY.csv`
- **Manifest:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_G_WHOLE_PC_GOVDOCS_MIGRATION_MANIFEST.csv`
- **Operation:** additive copy only; source root was not modified
- **Content handling:** file contents are not reproduced in this report
- **Sensitivity review:** `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_G_WHOLE_PC_GOVDOCS_SENSITIVITY_REVIEW.md`

## Result

| Measure | Records |
|---|---:|
| Inventory rows | 35 |
| Rows selected for copy | 14 |
| Hash-verified destination rows | 14 |
| Deferred-review rows | 21 |

## Status counts

| Status | Records |
|---|---:|
| `deferred-review` | 21 |
| `already-present-same-hash` | 14 |

Deferred and failed rows remain represented in the migration manifest
and source inventory. No source file was deleted, moved, renamed, or
overwritten. Exact-hash duplicate groups remain separate provenance
records.
