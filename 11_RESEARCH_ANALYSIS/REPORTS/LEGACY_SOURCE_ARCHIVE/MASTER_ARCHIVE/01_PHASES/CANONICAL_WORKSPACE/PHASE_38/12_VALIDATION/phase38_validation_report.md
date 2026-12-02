# PHASE 38 VALIDATION REPORT

Status: complete within the bounded public/local acquisition scope.

## Required checks

- All required PHASE_38 directories and named deliverables are present.
- All Phase 38 CSV files parse with consistent field counts and no duplicate first-column register identifiers.
- Every claim source ID resolves to `09_EVIDENCE/master_source_register.csv`.
- Every inherited raw locator in the source and acquisition registers resolves to an existing PHASE_36 or PHASE_37 file or is explicitly a route-only record.
- Mermaid files contain a status legend or status-labelled nodes and distinguish verified, reported, inferred, unresolved and contradicted relationships where applicable.
- No Phase 38 derived file adds private contact, patient, adoption or protected-person data.
- PHASE_36 and PHASE_37 files remain unchanged.
- SHA-256 entries cover every Phase 38 file except the manifest itself.

## Results

- All 15 required directories are present.
- 36 Phase 38 files were created before the manifest: 18 CSV files with 175 data rows; 14 Markdown files; and 4 Mermaid files.
- All 18 CSV files parse with consistent field counts and no duplicate first-column register identifiers.
- Every source ID used by the master claim register resolves to `09_EVIDENCE/master_source_register.csv`; the source register contains 17 Phase 38 source IDs.
- All inherited local source paths resolve to existing PHASE_36 or PHASE_37 files. Route-only records are explicitly marked as captured routes rather than documents.
- All four Mermaid diagrams contain status classes or status-labelled relationships and distinguish evidence categories.
- All Phase 36 and Phase 37 manifest entries re-verify: 49 Phase 36 entries and 61 Phase 37 entries with zero mismatches.
- No new raw document was acquired; the raw-document boundary is documented in `13_RAW_DOCUMENTS\README.md`.
- The Phase 38 SHA-256 manifest contains 36 non-manifest entries and excludes itself.
- All writes made by this phase are confined to `PHASE_38`.

## Scope note

Structural validation cannot convert a financial report into title evidence, a secondary property listing into a registered transfer, a historic court reference into a modern title mapping or an unresolved alias into an entity identity.
