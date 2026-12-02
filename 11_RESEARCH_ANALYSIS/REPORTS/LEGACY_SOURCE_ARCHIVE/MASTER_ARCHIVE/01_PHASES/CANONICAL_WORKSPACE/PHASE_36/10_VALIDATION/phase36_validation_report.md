# PHASE 36 VALIDATION REPORT

Status: complete within the bounded public/local acquisition scope.

## Checks required

- All raw files exist under `11_RAW_DOCUMENTS` and are covered by `SHA256SUMS.txt`.
- All CSV files parse with consistent field counts and quoted values.
- Every Phase 36 source ID resolves to a source register row.
- Every raw source path in the source and acquisition ledgers exists.
- No private contact, patient, adoption or protected-person data is reproduced in derived files.
- Court records are labelled as procedural or merits findings according to their actual scope.
- Zero-result and inaccessible routes are not converted into negative factual findings.
- Earlier phase files and manifests remain unchanged.

## Results

- 50 Phase 36 files are present: 16 CSV, 14 Markdown, 13 JSON, 4 PDF, 1 HTML, 1 GraphML and 1 SHA-256 manifest file.
- All 16 CSV files parse with consistent field counts; 175 data rows were checked.
- No duplicate first-column register IDs were found.
- All master claim source references resolve to the Phase 36 master source register.
- All 18 captured raw files are present; JSON parsing and PDF signatures pass.
- Derived CSV, Markdown and JSON files are ASCII-only. The raw PROV HTML is preserved as captured and is not normalized.
- GraphML XML parsing passes with 13 nodes and 14 edges.
- `SHA256SUMS.txt` contains 49 non-manifest entries and every entry re-verifies.
- All captured documents have `hash_status=recorded` in the document acquisition ledger.
- Phase 36 edits were confined to the `PHASE_36` tree; no earlier phase file was a write target.

## Corrected acquisition exception

`P36-R008_LASSI_Lot2_geometry.json` initially failed because the first attempt used the invalid hostname `lassi.land.vic.vic.gov.au`. The corrected public route was captured and is included in the final hash manifest.

## Residual scope limits

Validation confirms file structure, provenance links, raw-file integrity and preservation. It does not convert a financial report into title evidence, a settlement into a merits decision, a catalogue record into file content or a missing record into proof of non-occurrence.
