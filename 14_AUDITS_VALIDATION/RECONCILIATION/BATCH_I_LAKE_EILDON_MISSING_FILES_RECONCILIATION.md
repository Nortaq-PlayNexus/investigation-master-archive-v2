# Batch I Lake Eildon missing-files reconciliation

- **Batch:** `BATCH_I_LAKE_EILDON_MISSING_FILES`
- **Recorded UTC:** `2026-12-05`
- **Source scope:** `D:/INVESTIGATION_MASTER/03_INVESTIGATION_PROJECTS/lake-eildon-the-family`
- **Destination commit:** `f0ff469fbe685baaed6e95ca53456a48c016cda4`
- **Operation:** additive copy only; no existing destination path was overwritten

## Batch result

| Measure | Result |
|---|---:|
| Source files copied | 37 |
| Source/destination bytes | 8,771,416 |
| Source/destination SHA-256 matches | 37 |
| New source IDs | `S004683`–`S004719` |
| New document IDs | `D004190`–`D004226` |
| Git LFS PDFs | 2 |
| Generated, backup, restricted, or duplicate artifacts added | 0 |

The batch contains four source records, seventeen Crawford records, four gap-fill
reports, and twelve Phase 41 research records. The files remain under the
repository's existing document and research layers.

## Verification

The source project manifest, destination working-tree hashes, migration manifest,
coverage rows, and canonical document rows all agree on the 37 SHA-256 values and
sizes. Git LFS upload completed for both PDFs and `git lfs fsck --pointers` passed.
The batch-scoped destination check found zero missing files, size mismatches, or
hash mismatches.

The repository-wide full index was refreshed from commit
`f0ff469fbe685baaed6e95ca53456a48c016cda4`; its 5,310 rows match that Git tree,
including the 37 published paths.

The repository-wide canonical validator was not used as the batch acceptance gate
in this clean clone: it reports 1,878 older destination-size mismatches caused by
existing LFS/checkout representations outside the `EXT-LEF-20261205-*` rows. The
prior passing repository-wide validation report is preserved; this report records
the verified scope of Batch I only.

The remaining source comparison rows were not changed: 949 existing-path/content
conflicts remain untouched, and 47 generated, backup, restricted, or otherwise
unmapped artifacts remain excluded.
