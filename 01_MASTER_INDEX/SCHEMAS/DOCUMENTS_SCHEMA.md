# Canonical `documents.csv` schema

`documents.csv` contains one row for each hash-reconciled file copied into the
new archive. It references the canonical file and does not contain a second
copy of its bytes.

| Field | Meaning |
|---|---|
| `document_id` | Permanent `D000001`-style document ID. |
| `source_id` | Related acquisition/source ID. |
| `source_inventory_id` | Retained Phase 1 inventory reference. |
| `title_or_filename` | Original filename only; not an interpreted title. |
| `document_type` | Mechanical inventory file-type value. |
| `document_state` | Hash-reconciled migrated original/file state. |
| `canonical_path` | One canonical destination path in the archive. |
| `original_source_path` | Original repository-relative path. |
| `sha256` / `size_bytes` | Verified source/destination integrity values. |
| `extension` | Original extension. |
| `archive_layer` | Provisional source archive layer. |
| `duplicate_group` | Exact-hash duplicate group or `UNKNOWN`. |
| `source_lfs_tracked` / `source_lfs_pointer` | Preserved LFS state. |
| `evidence_classification` | `UNKNOWN` until substantive review. |
| `verification_status` | Hash/provenance disposition. |
| `source_url` / `retrieval_date` | `UNKNOWN` unless separately reviewed. |
| `notes` | Mechanical-register limitations. |
