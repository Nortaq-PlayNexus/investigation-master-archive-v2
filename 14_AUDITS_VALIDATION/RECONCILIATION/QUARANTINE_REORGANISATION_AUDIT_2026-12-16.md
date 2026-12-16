# Quarantine reorganisation audit — 16 December 2026

## Scope and repository state

- Repository: `Nortaq-PlayNexus/investigation-master-archive-v2`
- Audited branch: `main`
- Main HEAD at audit: `2c7e78ca31a4071826e21b8a5ea86a2aee969990`
- Repository visibility at audit: private
- `99_QUARANTINE` tracked entries: **7625**
- File entries: **7303**
- Directory entries: **322**
- Full repository tree: 15528 entries; GitHub reported the tree as not truncated.

## File distribution

- `UNCLASSIFIED`: 7300 files
- `DUPLICATES`: 1 files
- `README.md`: 1 files
- `SENSITIVE_LOCAL_ONLY`: 1 files

The principal collection is `UNCLASSIFIED/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY` with 7,293 files:
- `01_REFERENCE_EXTRACTION`: 4,660
- `04_VERIFICATION`: 1,921
- `12_DOJ_EPSTEIN_LIBRARY_P0_HAMILTON_BYRNE`: 496
- `10_PHASE3_LIVE_RECOVERY`: 156
- `11_PHASE4_UNRESOLVED_RECORD_RECOVERY`: 33
- `06_REPORTS`: 17
- `08_PHASE2_TARGETED_RECOVERY`: 10

The remaining six files are under the C-drive Cult Education refresh. The `DUPLICATES` and `SENSITIVE_LOCAL_ONLY` folders currently contain only placeholder files; their names do not describe the bulk of the 7,293-file collection.

## Existing provenance and duplication findings

The existing Batch L inventory records 7,622 source rows: 7,591 selected for copy, 27 excluded generated/backup/runtime items, and 4 deferred tool/script rows. Its reconciliation reports all 7,591 selected destination rows as already present with matching source/destination SHA-256 values. The 7,293 files in the main Case35 collection all match source-relative paths in that migration manifest and are currently stored at the quarantine destination paths. The prior duplicate analysis records 689 exact-hash duplicate groups; duplicate members were retained as separate provenance records.

The existing Batch L SHA-256 manifest and migration manifest should remain authoritative for their recorded values. The Git blob SHA values in the new map are Git object identifiers, **not** SHA-256 hashes.

## Proposed routing

The accompanying CSV maps every tracked file to a proposed destination based on its function:
- extracted reference metadata: 4660
- forensic verification sidecars: 1881
- DOJ/EFTA OCR and transcript derivatives: 348
- DOJ/EFTA metadata and provenance derivatives: 114
- recovery logs, queues, verification and reports: 57
- document metadata: 42
- OCR verification derivatives: 40
- captured source documents: 37
- page images, renders and crops: 24
- unresolved recovery research and reports: 22
- extracted text and OCR: 20
- validation and audit reports: 17
- source-linked records and public interface captures: 11
- phase 2 controls and integrity: 9
- DOJ/EFTA analysis and output records: 8
- C-drive public captures and EFTA source metadata: 6
- unclassified root/placeholder: 2
- source captures and extracted source records: 2
- duplicate staging placeholder: 1
- local-only staging placeholder: 1
- target and recovery registers: 1

Routing principles:
- Extracted references and forensic metadata go to the metadata layer.
- OCR and transcript derivatives go to the OCR/transcript layers.
- Downloaded/public source captures go to originals.
- Page renders and crops go to working copies.
- Acquisition logs, controls and provenance go to acquisition/audit areas.
- Research analysis and unresolved recovery outputs go to research reports.
- Duplicate analysis and validation reports go to audit areas.

## Actions taken

- Read-only scan of the complete Git tree.
- Generated a file-by-file routing map using current path, Git blob SHA, byte size, extension, functional classification and proposed destination.
- Created a separate working branch for this audit.

## Actions not taken

- No file has been moved, renamed, deleted, overwritten or re-hashed.
- No existing manifests or source records have been altered.
- `main` has not been changed.

The next migration step is to apply this map in batches on the working branch, preserve every original path in an append-only move manifest, and validate the resulting tree and all available SHA-256 records before proposing any merge.
