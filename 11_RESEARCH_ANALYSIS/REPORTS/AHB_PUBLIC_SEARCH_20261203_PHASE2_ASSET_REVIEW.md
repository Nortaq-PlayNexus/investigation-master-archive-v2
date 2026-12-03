# Hamilton-Byrne public-search Phase 2 source review — 2026-12-03

- **Status:** **COMPLETE — source-level review only**
- **Scope:** 49 canonical public-search assets: 4 PDFs, 6 videos, and 39 images.
- **Provenance range:** `S004628`–`S004676`; `D004141`–`D004189`; external inventory `EXT-AHB-20261203-001`–`EXT-AHB-20261203-049`.
- **Canonical source folder:** `07_DOCUMENT_ARCHIVE/01_ORIGINALS/LEGACY_SOURCE_ARCHIVE/MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203/`
- **Complete detail:** [`AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.csv`](AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.csv)
- **Source-to-observation matrix:** [`AHB_PUBLIC_SEARCH_20261203_SOURCE_OBSERVATION_MATRIX.csv`](AHB_PUBLIC_SEARCH_20261203_SOURCE_OBSERVATION_MATRIX.csv)

## Review disposition preserved

| Disposition | Assets |
|---|---:|
| Original `APPROVE` | 16 |
| Original `EXCLUDE` | 33 |
| Amended `APPROVED_UNIQUE` | 16 |
| Amended `INCLUDED_PER_USER_DIRECTION` | 33 |
| **Total** | **49** |

The original review record remains at
`13_ACQUISITION_LOGS/RETRIEVAL_LOGS/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_REVIEW.csv`.
All 33 original exclusions were restored by the user-directed amendment at
`13_ACQUISITION_LOGS/RETRIEVAL_LOGS/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_REVIEW_AMENDMENT.csv`.
No source, hash, URL, canonical path, or permanent `S`/`D` ID was changed.

## Review method and locators

- **PDFs:** page-level text/page review with PDF page citations. `family_diaries_part_one_wayback_20140912.pdf` is image-only; its temporary OCR was used only to identify review targets and must be checked against the page images before quoting.
- **Videos:** `ffprobe` dimensions/frame-rate/duration plus a five-point keyframe sample. The timestamps in the CSV are the review locators. No audio transcript was prepared; sampled frames are not an exhaustive review.
- **Images:** direct pixel review with recorded dimensions and the originating page or caption context. Context labels and captions are retained as source context, not independently authenticated identity/date/location findings.

## Observation classifications

The matrix uses the following controlled tokens; semicolon-separated tokens indicate more than one basis in the same row.

| Token | Meaning |
|---|---|
| `SOURCE_REPORTED` | Text or on-screen/source content reported by the source, retained with attribution. |
| `VISUAL` | A direct pixel/frame observation from the canonical asset. |
| `EDITORIAL` | Article, review, press-kit, graphic, caption, or other editorial context. |
| `UNRESOLVED` | Identity, date, provenance, OCR wording, or other interpretation remains unresolved. |

Token counts are non-exclusive: `SOURCE_REPORTED` 7, `VISUAL` 45, `EDITORIAL` 42, `UNRESOLVED` 2.

## Sensitivity and limitations

| Sensitivity flag | Assets |
|---|---:|
| `NO` | 29 |
| `YES` | 15 |
| `YES_FLAGGED` | 1 |
| `TEXTUAL_SENSITIVE` | 4 |

The sensitivity flag records visible or textual sensitivity; it is not a legal or evidentiary classification. Court-related, press-kit, De Man/Shenton, repeated-still, editorial-graphic, and minor-visible material remain retained because the user directed inclusion. The row-level limitation fields state what the review does **not** establish.

`NO` means no minor or sensitive content was observed in the reviewed
sample; `YES` means minors are visibly present; `YES_FLAGGED` preserves an
original minor-sensitive review flag where the recorded sample is
predominantly adult; `TEXTUAL_SENSITIVE` marks sensitive abuse, trauma, or
spiritual-account content in a text source.

This phase does **not** allocate or update entity, relationship, location, event, claim, case, or evidence-item IDs. It does not authenticate allegations, identity, captions, dates, locations, legal effect, or relationships. Any later reconciliation must use the permanent source/document IDs and independently verified primary records.
