# Phase 1 inventory

This directory contains the read-only Phase 1 metadata inventory for the
bounded source scope approved on 3 December 2026.

The inventory records paths, file metadata, provisional archive disposition,
Git-tracked status for the original Royal Commission repository, and safety
flags. It does **not** contain source-file contents and it does not establish
investigative facts. Source content hashing was deferred during this phase;
the inventory artifacts themselves are stored in Git LFS where required.

Files:

- `MASTER_ARCHIVE_INVENTORY.csv` — one row per inventoried file.
- `MASTER_ARCHIVE_INVENTORY.json` — the same records plus source/scope
  summaries.
- `PHASE1_SCOPE_REGISTER.csv` — source-root and bounded home-directory scope
  register.

The exact local paths and filenames are sensitive metadata. This repository is
private, and these files must not be copied to a public repository or shared
outside the authorised archive.

To regenerate the artifacts from the repository root:

```powershell
python tools/archive_audit/build_phase1_inventory.py
```

The structure report is at
`MASTER_ARCHIVE/04_REPORTS/MASTER_ARCHIVE_STRUCTURE_REPORT.md`.
