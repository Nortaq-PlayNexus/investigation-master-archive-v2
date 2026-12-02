# PHASE 37 VALIDATION REPORT

Status: complete within the bounded public/local acquisition scope.

## Required checks

- All new raw documents are present under `11_RAW_DOCUMENTS` and have source and document-ledger entries.
- All Phase 37 CSV files parse with consistent field counts and no duplicate register identifiers.
- Every Phase 37 claim source ID resolves to `07_EVIDENCE/master_source_register.csv`.
- Every captured raw path exists and receives a SHA-256 entry.
- Raw PDFs have valid signatures and JSON/HTML captures are non-empty.
- GraphML XML parses and every edge has a status and source citation.
- Derived files contain no private contact, patient, adoption or protected-person data.
- Visualizations distinguish verified, secondary, unresolved and hypothesis edges.
- Phase 36 and earlier phase files remain unchanged.

## Results

- 62 Phase 37 files are present: 24 CSV, 21 Markdown, 7 Mermaid, 1 GraphML, 1 PDF, 7 HTML and 1 SHA-256 manifest file.
- All 24 CSV files parse with consistent field counts; 214 data rows were checked.
- No duplicate first-column register IDs were found.
- All master claim source IDs resolve to the Phase 37 master source register.
- All Phase 37 source paths and captured raw paths exist.
- Eight raw captures are present; the Kibby PDF signature and all raw-file non-empty checks pass.
- Derived CSV, Markdown, Mermaid and GraphML files are ASCII-only.
- GraphML XML parses with 11 nodes and 12 edges; every edge has a relationship, status and source citation.
- The eight visualizations distinguish spatial, financial, court, secondary, unresolved and hypothesis relationships.
- `SHA256SUMS.txt` contains 61 non-manifest entries and every entry re-verifies.
- Phase 37 writes were confined to the `PHASE_37` tree.

## Scope note

Structural validation cannot convert a financial report into title evidence, a secondary property listing into a registered transfer or a historic court reference into a modern title mapping.
