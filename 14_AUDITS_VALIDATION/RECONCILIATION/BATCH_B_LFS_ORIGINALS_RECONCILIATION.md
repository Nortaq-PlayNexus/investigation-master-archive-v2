# Batch B reconciliation — hydrated LFS originals

- **Batch:** `BATCH_B_LFS_ORIGINALS`
- **Source repository HEAD:** `1140ab7070513facb30747f45b27e7ff9eae4f00`
- **Operation:** additive copy from a hydrated local clone
- **Source mutation:** none; only the separate clone was hydrated
- **Manifest:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_B_LFS_ORIGINALS_MIGRATION_MANIFEST.csv`

## Result

The batch copied the hydrated LFS-backed originals into the central document
archive and verified each destination against the LFS SHA-256 object ID
recorded during Phase 1.

| Result | Records |
|---|---:|
| Initial `copied-and-hash-verified` | 627 |
| Safe rerun `already-present-same-hash` | 627 |
| Phase 1 outputs already represented | 2 |
| Executable retained at source for security review | 1 |
| **LFS-indexed rows processed** | **630** |

The current manifest is the safe rerun record: it confirms the 627 destination
hashes and records the executable as `deferred-review`. No destination was
overwritten.

## Destination

The copied files are under
`07_DOCUMENT_ARCHIVE/01_ORIGINALS/LEGACY_SOURCE_ARCHIVE/`, with source-relative
paths retained wherever Windows path length permits. The 528 long paths use
deterministic `LONG_PATHS/` destinations; the original source path and
filename remain in the manifest.

The batch includes source PDFs, images, archives, audio, and the extensionless
image object. The executable candidate was not copied into the repository.

## Interpretation

Copying a source document does not assign a `D` document ID, establish a claim,
resolve an identity, or upgrade an evidence classification. Original source
files remain preserved in the legacy archive and its Git history.
