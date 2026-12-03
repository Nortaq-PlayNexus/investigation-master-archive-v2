# Anne Hamilton-Byrne public-search acquisition reconciliation — 2026-12-03

Status: **PASS**

## Scope

- Reviewed staged assets: 49 (4 documents/PDFs, 6 videos, 39 images).
- Canonicalized assets: 49.
- Initial review disposition: 16 approved and 33 initially marked for exclusion.
- Amended disposition: all 33 initially marked items included at the user's direction; original review notes remain preserved in the review log and amendment log.
- Canonical directory: `07_DOCUMENT_ARCHIVE/01_ORIGINALS/LEGACY_SOURCE_ARCHIVE/MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203/`

## Integrity checks

- Every staged file has a canonical counterpart with matching byte size and SHA-256: **49/49**.
- Every canonical file is represented in both `sources.csv` and `documents.csv`: **49/49**.
- Canonical folder contains exactly the 49 registered files: **PASS**.
- Exact SHA-256 duplicates within this acquisition batch: **0**.
- Duplicate retrieval URLs within this acquisition batch: **0**.
- Destination overwrites: **0**; all files were copied to previously absent paths.
- Content-sensitive, court, press-kit, De Man/Shenton, repeated-still, and editorial-graphic flags are retained as review/provenance metadata, not used to remove the user-directed evidence.

## Records

- Source register rows: `S004628` through `S004676`.
- Document register rows: `D004141` through `D004189`.
- Acquisition records: `AHB-20261203-001` through `AHB-20261203-049`.
- Review amendment records: 33.
- Near-duplicate visual groups retained and recorded: 5 groups / 12 files.

The per-file destination hashes are in `AHB_PUBLIC_SEARCH_20261203_DESTINATION_HASHES.csv`.

## Phase 2 source review

Status: **COMPLETE — source-level review only**.

- All 49 assets have a Phase 2 asset-review row and a source-to-observation
  matrix row.
- The records preserve the original 16-approved/33-excluded disposition and
  the user-directed restoration of all 33 excluded items.
- PDF rows include page citations; video rows include technical measurements
  and keyframe timestamps; image rows include dimensions and source context.
- Family Diaries page-level content was manually checked against all nine page
  images on 2026-12-03. OCR remains a reading aid rather than a verified
  line-level transcription; video review is a keyframe sample without an audio
  transcript.
- No entity, relationship, location, event, claim, case, or evidence-item IDs
  were allocated, and no allegation, identity, caption, date, location, or
  legal conclusion was upgraded.

Controlled outputs:

- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.md`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.csv`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_SOURCE_OBSERVATION_MATRIX.csv`
