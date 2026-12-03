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

## Last completed whole-PC batch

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

## Canonical register result

The mechanical register pass appended source/document provenance only:

- coverage: **4,187** rows;
- source rows: **4,187**;
- hash-reconciled document rows: **4,126**;
- exact-hash duplicate groups: **425**;
- no person, organisation, location, relationship, event, claim,
  evidence-item, or case IDs allocated.

Canonical validation with full destination rehash passed. Existing NXIVM/EFTA
supplemental coverage was preserved as an explicit input and remains a
separate research stream.

## Remaining work

- The remaining **366,290** Phase 1 rows have not been hashed or migrated by
  this operation.
- The next safe review target is a small source-only subset of the
  `PROJECT_NEWHAVEN_CROSS_ARCHIVE` or another named workspace, selected from
  the preserved Phase 1 inventory after current-path and privacy review.
- Downloads, broad home-directory review-required rows, generated/runtime
  material, credentials, archive containers, and large files remain deferred
  or excluded according to the Phase 1 boundary.
- Failed copies, if any arise in later batches, must remain explicit manifest
  rows and must not be retried by overwriting a different destination hash.
