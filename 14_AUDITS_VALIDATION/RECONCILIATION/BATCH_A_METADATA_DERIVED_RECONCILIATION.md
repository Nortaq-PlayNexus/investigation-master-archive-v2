# Batch A reconciliation — metadata and derived material

- **Batch:** `BATCH_A_METADATA_DERIVED`
- **Source repository HEAD:** `1140ab7070513facb30747f45b27e7ff9eae4f00`
- **Operation:** additive copy only
- **Source mutation:** none
- **Manifest:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_A_METADATA_DERIVED_MIGRATION_MANIFEST.csv`

## Result

| Status | Records |
|---|---:|
| `initial copied-and-hash-verified` | 3,477 |
| `re-run confirmed already-present-same-hash` | 3,477 |
| `deferred-lfs-hydration` | 628 |
| `not-copied-represented-or-generated` | 29 |
| **Total inventory rows** | **4,134** |

The initial copy verified all 3,477 destination hashes. A later safe rerun
confirmed all 3,477 destinations still contained the same hashes; it
overwrote none. The current manifest records the rerun status
`already-present-same-hash` for those rows.

The copied material is distributed by provisional archive layer:

- administrative controls, source-repository metadata, and tools under
  `00_ADMINISTRATION`;
- legacy registers and indexes under `01_MASTER_INDEX/REGISTERS`;
- ordinary source/evidence files under
  `07_DOCUMENT_ARCHIVE/01_ORIGINALS/LEGACY_SOURCE_ARCHIVE`;
- derived reports under `11_RESEARCH_ANALYSIS/REPORTS`;
- audit/validation material under `14_AUDITS_VALIDATION`;
- dashboard outputs under `15_EXPORTS_REPORTS`;
- unresolved path classifications under quarantine.

## Deferred rows

The 628 deferred rows are LFS pointer-only files in the source checkout. They
include original PDFs, images, audio, archives, and other evidence candidates.
They are recorded in the manifest with their source LFS object hashes and
declared sizes; pointer text was not copied as if it were original evidence.
They require a separate hydration, copy, and hash-reconciliation batch.

Twenty-five `.bak` files in historical pre-modification backup directories
were retained in the source and recorded as generated/backup material rather
than copied into the active archive. Four prior Phase 1 inventory artifacts
are already represented by the new repository's current inventory and were
not duplicated.

## Interpretation

This batch does not allocate person, organisation, location, document, claim,
case, or evidence IDs. It does not merge identities, alter classifications,
or establish findings. The original archive remains authoritative until the
remaining evidence batches and later register reconciliation are complete.
