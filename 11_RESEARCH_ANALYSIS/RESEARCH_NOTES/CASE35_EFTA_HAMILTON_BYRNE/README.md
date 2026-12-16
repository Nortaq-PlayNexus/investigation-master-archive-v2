# Case Study 35 — EFTA / Hamilton-Byrne research collection

This is the integrated research workspace for the DocHunter DOJ Epstein Library
P0 / Hamilton-Byrne workstream. It preserves the original internal folder
structure and file bytes from the source capture while moving the collection
out of the quarantine-only path and into the archive's research domain.

## Contents

- `01_PRIMARY_SOURCES/` — extracted source-record metadata for the candidate
  EFTA items. These are source pointers/extraction records, not a substitute
  for the original DOJ-hosted PDFs.
- `04_TRANSCRIPTS/` — OCR/transcription outputs and checkpoint-specific
  variants. They are derivatives and must be checked against the original
  source pages.
- `14_AUSTRALIAN_EFTA_MASTER_COMPARISON/` — comparison work, registers,
  page-render artifacts, and review outputs.
- `17_JODIE_STEEN_AUTHOR_PROVENANCE_O_NEILL_C005/` — source/version and
  author-provenance research materials.

## 4 December 2026 transcription refresh

Two additional six-page EFTA transcription JSON derivatives for EFTA00129247 and EFTA00129253 are retained at `04_TRANSCRIPTS/REFRESH_20261204/`. They are separate from the existing PDF text-extraction variants and must not overwrite them. The residual six-file subset of the original 18-file Batch N C-drive refresh also contained three blocked/403 challenge pages and one HTTP 404 response; these are preserved as retrieval-failure captures under `13_ACQUISITION_LOGS/WEB_CAPTURE_FAILURES/`, not as substantive source pages. Their second-stage relocation is recorded in `13_ACQUISITION_LOGS/PROVENANCE/BATCH_N_C_DRIVE_CULTED_HAMILTON_BYRNE_REFRESH_20261204_SUPPLEMENT_RELOCATION.csv`.

## Evidentiary handling

- DOJ library inclusion does not establish authenticity, accuracy, or DOJ
  endorsement of a submitted item.
- Similar or duplicate EFTA submissions are not independent corroboration.
- Parsed names, references, OCR text, and inferred matches are leads until
  checked against the underlying document and independent sources.
- Preserve candidate, verified, contradicted, and unresolved statuses
  separately. Do not convert a candidate match into a factual assertion.
- Any PNG blob of 131 bytes is a Git LFS pointer, not a rendered page image.
  Hydrate the referenced LFS object before visual inspection; never describe
  the pointer itself as an image or verified page.

## Provenance

The original source capture was
`99_QUARANTINE/UNCLASSIFIED/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/12_DOJ_EPSTEIN_LIBRARY_P0_HAMILTON_BYRNE/`.
The Batch P EFTA restructuring manifest in
`13_ACQUISITION_LOGS/PROVENANCE/BATCH_P_CASE35_EFTA_RESEARCH_RESTRUCTURE.csv`
maps every relocated file to its new path and records the unchanged Git blob
ID, source SHA-256, and byte size. The earlier Batch L source inventory and
migration manifest remain preserved as acquisition history.


## Consolidated checkpoint research material

The 37 legacy checkpoint work products have been integrated into this EFTA research workspace: executive status, submission forensic analysis, full/checkpoint transcriptions, analysis notes, Australian EFTA comparison outputs, and the C005 Jodie Steen / O'Neill author-provenance work. The external-source search log is in `13_ACQUISITION_LOGS/RECOVERY_LOGS/CASE35_EFTA_HAMILTON_BYRNE/`; the large relevant-text dump is a transcript derivative in `07_DOCUMENT_ARCHIVE/04_TRANSCRIPTS/CASE35_EFTA_HAMILTON_BYRNE/`.

Maintain the evidence boundary throughout: these EFTA items are candidate submissions/research materials, not automatically authenticated facts. DOJ library inclusion is not DOJ endorsement; duplicate pages are not independent corroboration. Cross-case references to NXIVM, Assange, or other investigations remain separate investigative leads unless independently supported by primary records.
