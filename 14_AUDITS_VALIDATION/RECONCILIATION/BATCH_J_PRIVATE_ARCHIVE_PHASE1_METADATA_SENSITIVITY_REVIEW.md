# BATCH_J_PRIVATE_ARCHIVE_PHASE1_METADATA sensitivity and disposition review

- **Review scope:** four existing repository-inventory rows (`REP-004120` through `REP-004123`) from the private archive checkout
- **Source handling:** the private source checkout was read and hashed only; no source file was modified, moved, renamed, or deleted
- **Publication result:** four administrative Phase 1 metadata artifacts copied into the private v2 archive; no public publication
- **Report handling:** exact local paths and inventory contents are not reproduced here
- **Migration record:** `13_ACQUISITION_LOGS/PROVENANCE/BATCH_J_PRIVATE_ARCHIVE_PHASE1_METADATA_MIGRATION_MANIFEST.csv`
- **Legacy integrity anchor:** refreshed to include these four additive paths; prior legacy bytes were not rewritten

## Decision

The private source repository contains four Phase 1 metadata artifacts whose
source rows were already represented in v2 coverage but whose destination bytes
were not retained. Their source hashes and sizes were rechecked before an
additive copy into the existing private administrative Phase 1 inventory
directory. The two large inventory files remain LFS-backed in the destination.

These artifacts contain sensitive local path and filename metadata. They are
administrative provenance, not substantive evidence, and remain confined to the
private archive. Their contents are not reproduced in this report.

| Source inventory ID | File | Bytes | Handling |
|---|---|---:|---|
| `REP-004120` | `MASTER_ARCHIVE_INVENTORY.csv` | 217,802,087 | `copied-and-hash-verified`; source and destination SHA-256 match |
| `REP-004121` | `MASTER_ARCHIVE_INVENTORY.json` | 309,831,965 | `copied-and-hash-verified`; source and destination SHA-256 match |
| `REP-004122` | `PHASE1_ARTIFACT_MANIFEST.csv` | 1,301 | `copied-and-hash-verified`; source and destination SHA-256 match |
| `REP-004123` | `PHASE1_SCOPE_REGISTER.csv` | 29,573 | `copied-and-hash-verified`; source and destination SHA-256 match |

## Excluded unique source content

Read-only comparison found 13 Python bytecode files under `__pycache__` and
one executable candidate that are unique by content to the private checkout.
They were not copied: generated/cache material remains excluded, and the
executable remains deferred for security review under the existing v2 records.

No person, organisation, location, relationship, event, claim, evidence-item,
or case IDs were allocated by this synchronization. Existing source/document
provenance rows were updated only to record the verified destination copies.
