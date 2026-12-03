# Whole-PC archive continuation checkpoint

- **Checkpoint UTC:** `2026-12-03`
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

## Canonical register result

The mechanical register pass appended source/document provenance only:

- coverage: **4,627** rows;
- source rows: **4,627**;
- hash-reconciled document rows: **4,140**;
- exact-hash duplicate groups: **435**;
- no person, organisation, location, relationship, event, claim,
  evidence-item, or case IDs allocated.

Canonical validation with full destination rehash passed. Existing NXIVM/EFTA
supplemental coverage was preserved as an explicit input and remains a
separate research stream.

## Remaining work

- Of the **366,328** Phase 1 baseline rows, **478** have now been hashed in
  Batches E-G; **365,850** remain un-hashed. The 405 Newhaven rows and 21
  deferred GovDocs rows are among the hashed rows but remain un-migrated.
- The next safe review target is a small source-only subset of another named
  workspace, selected from the preserved Phase 1 inventory after current-path
  and privacy review.
- Downloads, broad home-directory review-required rows, generated/runtime
  material, credentials, archive containers, and large files remain deferred
  or excluded according to the Phase 1 boundary.
- Failed copies, if any arise in later batches, must remain explicit manifest
  rows and must not be retried by overwriting a different destination hash.
