# Whole-PC archive continuation checkpoint

- **Checkpoint UTC:** `2026-12-03` (refreshed after Batch I source-only copy)
- **Operation:** controlled, append-only supplemental migration
- **Legacy source mutation:** none
- **Whole-PC completion:** **not established**

## Phase 1 baseline

The separate whole-PC Phase 1 inventory remains the scope authority for the
broader operation. It recorded **366,328 files** and
**275,899,159,006 bytes** across the approved roots. That baseline did not
calculate content hashes and did not copy source files.

| Source scope | Files at Phase 1 | Provisional candidate | Review-required | Exclude-default |
|---|---:|---:|---:|---:|
| `D:/INVESTIGATION_MASTER` | 203,997 | 186,468 | 0 | 17,529 |
| `Downloads` | 153,075 | 0 | 15,267 | 137,808 |
| `investigation-hq` | 5,118 | 359 | 0 | 4,759 |
| `Royal Commision` | 3,570 | 25 | 0 | 3,545 |
| `PROJECT_NEWHAVEN_CROSS_ARCHIVE` | 405 | 405 | 0 | 0 |
| `govdoc-harvester/govdocs` | 35 | 35 | 0 | 0 |
| `ASSANGE_HAMILTON_BYRNE_SESSION` | 38 | 38 | 0 | 0 |
| direct home files | 90 | 0 | 90 | 0 |

These are inventory dispositions, not evidence classifications.

## Completed whole-PC batches

`BATCH_E_WHOLE_PC_ASSANGE_SOURCES` hashed all **38** files in the named
session workspace and recorded a controlled selection:

| Result | Records |
|---|---:|
| SHA-256 inventory rows | 38 |
| Additive, hash-verified copies | 7 |
| Deferred-review rows | 31 |
| Copy/hash failures | 0 |
| Exact-hash duplicate groups involving the batch | 1 |

The 7 final selected source-path files are under the canonical originals layer.
The unrelated test fixture, five token-bearing Wayback captures, password-bearing
full-text material, scripts, registers, reports, identity derivative, and
do-not-send draft remain at source and are represented as deferred rows. The six
sensitivity-deferred files are retained only in the ignored local-only quarantine;
their hashes and prior copy disposition are recorded in
`BATCH_E_WHOLE_PC_ASSANGE_SENSITIVITY_REVIEW.md`. No raw derivative or private
draft was staged. The duplicate pair remains as two source/document rows with
separate provenance.

## Batch F — Project Newhaven workspace

`BATCH_F_WHOLE_PC_NEWHAVEN` hashed all **405** files in the named workspace.
No file was selected for central copy:

| Result | Records |
|---|---:|
| SHA-256 inventory rows | 405 |
| Additive, hash-verified copies | 0 |
| Deferred-review rows | 405 |
| Raw OCR/text/page-image derivatives local-only | 371 |
| Identity-resolution derivatives local-only | 1 |
| Exact-hash duplicate groups involving the batch | 8 |

The workspace contained generated derivatives, registers, reports, and scripts,
but no PDF or archive-container original suitable for this source-only migration.
No source file was modified or moved. No substantive entity, organisation,
location, relationship, event, claim, evidence-item, or case IDs were allocated.

## Batch G — government-document harvester workspace

`BATCH_G_WHOLE_PC_GOVDOCS` hashed all **35** files and copied **14** reviewed
public-document captures:

| Result | Records |
|---|---:|
| SHA-256 inventory rows | 35 |
| Additive, hash-verified copies | 14 |
| Deferred-review rows | 21 |
| Sensitivity-deferred rows | 1 |
| Exact-hash duplicate groups involving the batch | 3 |

The copied captures are under
`07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/GOVDOCS/docs/`. Database backups,
runtime state, manifests, reports, and the harvester language JSON marked
`classified,pii` remain at source and were not copied. No source file was
modified, moved, or deleted.

## Batch H — master parliamentary-record review

The separately inventoried parliamentary-record subset hashes **6** files and
keeps all 6 deferred at source. No canonical copies or `D` document rows were
created. The six source-only provenance rows are `S004677`–`S004682`.
The review is recorded in
`WHOLE_PC_MASTER_PARLIAMENTARY_RECORDS_REVIEW_2026-12-03.md`. This is a
read-only review artifact, not a migration approval.

| Result | Records |
|---|---:|
| Inventory rows | 6 |
| SHA-256 verified | 6 |
| Canonical copies | 0 |
| Source-only rows | 6 |
| Deferred-review rows | 6 |

## Batch I — bounded public-policy Downloads source

`BATCH_I_WHOLE_PC_PUBLIC_POLICY` reviewed one named Phase 1 Downloads
candidate after official-URL, provenance, duplicate, and privacy checks:

| Result | Records |
|---|---:|
| Inventory rows | 1 |
| SHA-256 verified | 1 |
| Additive, hash-verified copies | 1 |
| Deferred-review rows | 0 |
| Exact-hash duplicate groups involving the batch | 0 |

The public Australian Parliament PDF is preserved unchanged under
`07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/PUBLIC_POLICY/`. The source URL is
recorded in the Batch I acquisition log and canonical source/document rows.
The source path remained untouched; all EFTA, PROV, Newhaven, and newer
out-of-scope Downloads candidates remain deferred.

## Canonical register result

The mechanical register pass appended source/document provenance only:

- coverage: **4,683** rows;
- source rows: **4,683**;
- hash-reconciled document rows: **4,190**;
- document/source crosswalk rows: **4,190**;
- allocation-register rows: **8,873**;
- exact-hash duplicate groups: **441**;
- no person, organisation, location, relationship, event, claim,
  evidence-item, or case IDs allocated.

Canonical validation with full destination rehash passed. Existing NXIVM/EFTA
supplemental coverage was preserved as an explicit input and remains a
separate research stream.

These archive-wide register totals must not be read as whole-PC completion
totals. The whole-PC continuation has **485 hashed files** (38 in Batch E,
405 in Batch F, 35 in Batch G, 6 in Batch H, and 1 in Batch I), of which
**22** have canonical copies (7 in Batch E, 14 in Batch G, and 1 in Batch I).
The separate external
Hamilton-Byrne public-search acquisition contains **49** hash-verified assets
and is not a whole-PC batch.

## Hamilton-Byrne Phase 2 source review

All **49** Hamilton-Byrne assets were reviewed at source level: 4 PDFs, 6
videos, and 39 images. The original disposition remains visible as 16
approved and 33 excluded; all 33 were restored at the user's direction.
The Phase 2 records provide PDF page citations, full-duration video frame
intervals and technical measurements, image dimensions/context, source
attribution, sensitivity flags, and row-level limitations:

- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.md`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.csv`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_SOURCE_OBSERVATION_MATRIX.csv`

This review allocates no entity, relationship, location, event, claim, case,
or evidence-item IDs. The nine Family Diaries page images were manually checked
on 2026-12-03, confirming the page-level synopsis; OCR remains a reading aid
rather than a verified line-level transcription. All six videos were decoded
through their full video durations: **8,751/8,751 video frames** decoded,
with one-second dense visual sweeps, selected transition-frame checks, and
on-screen text OCR. Each video has an AAC-LC stereo stream; no verified audio
transcript was available, so audio presence is not treated as transcript
availability. The full sweep adds a `YES` sensitivity observation for
`S004633` at minor-visible archival intervals; existing `YES` classifications
for `S004644`, `S004645`, and `S004647`, and the prior `YES_FLAGGED` status for
`S004646`, are retained. No allegation, caption, identity, date, location,
or legal conclusion was upgraded.

## Remaining work

- Of the **366,328** Phase 1 baseline rows, **485** have now been hashed in
  the whole-PC continuation subsets; **365,843** remain un-hashed. The 405
  Newhaven rows, 31 deferred Assange rows, 21 deferred GovDocs rows, and 6
  deferred parliamentary-record rows are among the hashed rows but remain
  un-migrated; the single Batch I public-policy file is the only new copy in
  this continuation checkpoint.
- Further review remains limited to a small source-only subset selected from
  the preserved Phase 1 inventory after current-path and privacy review.
- Downloads, broad home-directory review-required rows, generated/runtime
  material, credentials, archive containers, and large files remain deferred
  or excluded according to the Phase 1 boundary.
- Failed copies, if any arise in later batches, must remain explicit manifest
  rows and must not be retried by overwriting a different destination hash.
