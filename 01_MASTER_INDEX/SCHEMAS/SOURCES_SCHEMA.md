# Canonical `sources.csv` schema

`sources.csv` contains one acquisition/source row for every migration-coverage
row, including original inventory rows and explicitly reviewed supplemental
acquisitions. It is a provenance register, not a claim or identity register.

| Field | Meaning |
|---|---|
| `source_id` | Permanent `S000001`-style source/acquisition ID. |
| `source_inventory_id` | Phase 1 inventory reference, retained verbatim. |
| `source_relative_path` | Original repository-relative path. |
| `file_name` | Original filename. |
| `source_type` | Provisional archive-layer value from the inventory. |
| `archive_layer` | Phase 1 organisational layer. |
| `sha256` | Source or LFS object SHA-256. |
| `declared_size_bytes` | Inventory-declared source size. |
| `source_lfs_tracked` / `source_lfs_pointer` | Preserved LFS state. |
| `duplicate_group` | Exact-hash duplicate group or `UNKNOWN`. |
| `migration_batch` | Selected migration manifest batch. |
| `migration_status` | Selected manifest status. |
| `coverage_state` | Cumulative migration coverage state. |
| `destination_path` | Canonical destination when copied; otherwise `NOT_APPLICABLE`. |
| `document_id` | Related `D` ID when hash-reconciled; otherwise `NOT_APPLICABLE`. |
| `evidence_classification` | `UNKNOWN` in this mechanical pass. |
| `verification_status` | Preservation/hash disposition, not an investigative finding. |
| `provenance_status` | What provenance fields were recorded. |
| `source_url` / `retrieval_date` | `UNKNOWN` unless separately reviewed. |
| `notes` | Mechanical-register limitations and disposition notes. |
