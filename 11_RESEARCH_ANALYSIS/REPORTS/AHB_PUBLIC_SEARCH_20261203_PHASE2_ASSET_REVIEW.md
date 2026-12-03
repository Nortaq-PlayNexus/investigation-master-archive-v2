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

- **PDFs:** page-level text/page review with PDF page citations. `family_diaries_part_one_wayback_20140912.pdf` is image-only; all nine page images were manually checked on 2026-12-03 against the temporary OCR. The page-level synopsis is confirmed, but the OCR remains a reading aid rather than a verified line-level transcription.
- **Videos:** `ffprobe` technical inspection plus full-duration H.264 decode of every video frame (8,751 frames across six assets); one-second dense visual sweep/contact sheets with selected transition-frame checks; and lower-third/subtitle-region OCR. All six assets contain AAC-LC stereo audio streams. `ffmpeg` `silencedetect` at `-50 dB/0.5 s` produced no silence markers. Audio-stream presence is recorded separately from transcript availability: no local speech-to-text engine or verified audio transcript was available.
- **Images:** direct pixel review with recorded dimensions and the originating page or caption context. Context labels and captions are retained as source context, not independently authenticated identity/date/location findings.

## Observation classifications

The matrix uses the following controlled tokens; semicolon-separated tokens indicate more than one basis in the same row.

| Token | Meaning |
|---|---|
| `SOURCE_REPORTED` | Text or on-screen/source content reported by the source, retained with attribution. |
| `VISUAL` | A direct pixel/frame observation from the canonical asset. |
| `EDITORIAL` | Article, review, press-kit, graphic, caption, or other editorial context. |
| `UNRESOLVED` | Identity, date, provenance, OCR wording, or other interpretation remains unresolved. |

Token counts are non-exclusive: `SOURCE_REPORTED` 9, `VISUAL` 46, `EDITORIAL` 44, `UNRESOLVED` 2.

## Sensitivity and limitations

| Sensitivity flag | Assets |
|---|---:|
| `NO` | 28 |
| `YES` | 16 |
| `YES_FLAGGED` | 1 |
| `TEXTUAL_SENSITIVE` | 4 |

The sensitivity flag records visible or textual sensitivity; it is not a legal or evidentiary classification. Court-related, press-kit, De Man/Shenton, repeated-still, editorial-graphic, and minor-visible material remain retained because the user directed inclusion. The row-level limitation fields state what the review does **not** establish.

`NO` means no minor or sensitive content was observed in the full reviewed
visual sweep; `YES` means minors are visibly present; `YES_FLAGGED` preserves
an original minor-sensitive review flag where the full visual sweep is
predominantly adult; `TEXTUAL_SENSITIVE` marks sensitive abuse, trauma, or
spiritual-account content in a text source. The historical sample-based
`NO` note for `S004633` remains in the original-review fields, while the
amended source observation records the minor-visible intervals found by the
full sweep.

### Full-duration video review

The CSV and source-observation matrix contain frame-based locators for each
visual interval. The following is the concise interval record; it is a visual
observation register, not a dialogue transcript:

| Source | Full-review visual intervals |
|---|---|
| `S004632` | `00:00.000-00:10.600` two-adult archival interview; `00:10.600-00:28.920` adult woman close-up; no minor visible. |
| `S004633` | Minor-visible archival material at `00:16.680-00:22.600`, `00:26.880-00:47.480`, `01:05.840-01:08.320`, and `01:40.960-01:44.880`; other intervals contain lake/location imagery, adult interviews/portraits, newspaper graphics, title, and credits. |
| `S004644` | `00:00.000-00:06.640` continuous archival outdoor footage of multiple minors. |
| `S004645` | `00:00.000-00:04.160` minor-visible archival footage; `00:04.160-01:06.200` adult interviews; `01:06.200-01:13.720` lake/location shot; `01:13.720-01:23.240` adult interview. |
| `S004646` | City/news, court/news, media, exterior, walking, and adult-interview segments through `01:18.680`; no minor visible in the full sweep; prior `YES_FLAGGED` status retained. |
| `S004647` | `00:00.000-00:04.080` minor-visible archival footage; `00:04.080-00:19.920` adult interview. |

Each file has an AAC stream, but no verified audio transcript. On-screen
subtitles, lower-thirds, headlines, and credits are retained as visual
source content; they are not treated as independently verified dialogue,
identity, date, location, relationship, allegation, or legal effect.

### Family Diaries page-image verification

The nine page images for `S004631` / `D004144` were checked directly on
2026-12-03. The following records only page-level content visible in the scan;
it does not treat the narrator's account as independently authenticated:

| PDF page | Confirmed page-level source report |
|---:|---|
| 1 | Dedication and introduction; an anonymous first-person narrator describes permission in 1978 to write a separate account of the Master's life, anonymity, a Master-pupil relationship, and a personal spiritual background. |
| 2 | The “Meeting” section dates a meeting to 22 December 1962 and describes the narrator's planned India lecture/travel and a visitor who identifies herself as Anne. |
| 3 | The narrator reports warnings about his wife's health and a return from India to Melbourne in February 1963 after illness; “Early Months (1963)” begins. |
| 4 | The narrator reports background about Anne, Don, and Judy, bereavement, spiritual teaching, and a 4 May 1963 car accident involving Judy. |
| 5 | The account continues with reported hospital treatment and recovery, the narrator's “undoubted miracle” characterization, and further teachings attributed to Anne. |
| 6 | The narrator reports “prototyping,” a seven-year pattern, meditation/fasting guidance, and accounts involving Christ and Babaji. |
| 7 | The narrator reports a planned seven-person group, 1963 meditation/Kriya Yoga, a 22 July experience, and an initiation timeframe. The image reads “September 15th-18th”; the temporary OCR read “15th-16th.” |
| 8 | The narrator reports beliefs about the Great White Brotherhood and initiation, then begins “Initiation and Afterwards.” |
| 9 | The narrator describes the Path of Desire and Path of Light and an account of a 15 September service that he characterizes as initiation. |

The page-level review confirms the synopsis used in the CSV and matrix. It
does **not** verify every word, spelling, punctuation mark, quotation, identity,
date, medical or spiritual claim, or relationship. Exact quotations require a
separate line-level transcription against the page images.

This phase does **not** allocate or update entity, relationship, location, event, claim, case, or evidence-item IDs. It does not authenticate allegations, identity, captions, dates, locations, legal effect, or relationships. Any later reconciliation must use the permanent source/document IDs and independently verified primary records.
