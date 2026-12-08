# Phase 2 NXIVM scope-drift audit

## Method

This read-only scan reviewed global instructions, project memory, architecture,
README/navigation controls, and collection-specific files separately. It did
not treat a keyword occurrence as evidence of scope drift.

## Findings

- Global-control files with NXIVM/EFTA mentions: **29**.
- Global-control NXIVM/EFTA mention count: **222**.
- The repository architecture explicitly describes NXIVM/EFTA as a supplemental
  stream and separately preserves Hamilton-Byrne, The Family, Lake Eildon,
  Newhaven and other workstreams.
- The Phase 1 classifier's investigation-term map includes NXIVM/EFTA beside
  other domains; that is a routing signal, not permission to assign unrelated
  records to NXIVM.
- Existing architecture audit `14_AUDITS_VALIDATION/ARCHITECTURE/MASTER_ARCHITECTURE_BIAS_AUDIT_2026-12-03.md` already records historical
  NXIVM overrepresentation. This Phase 2 audit preserves that history rather
  than treating it as independent corroboration.

## Scope-control rule required

NXIVM/EFTA is a bounded secondary investigative stream. Subject-term overlap
must never route an unrelated record, folder, tool, or global archive policy
into NXIVM. Routing requires direct record-level provenance and a dated review.
Global archive navigation must remain neutral and preserve Hamilton-Byrne,
The Family, Lake Eildon, Newhaven, Whitaker, and other authorized leads.

Example global paths inspected:

- `PROJECT_MEMORY.md`
- `README.md`
- `memory/HANDOVER.md`
- `00_ADMINISTRATION/CONTROL/DOMAIN_NAVIGATION_POLICY.md`
- `00_ADMINISTRATION/CONTROL/LEGACY_SOURCE_ARCHIVE/MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/PHASE1_INVENTORY/MASTER_ARCHIVE_INVENTORY.json`
- `00_ADMINISTRATION/CONTROL/LEGACY_SOURCE_ARCHIVE/MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/PHASE1_INVENTORY/PHASE1_SCOPE_REGISTER.csv`
- `00_ADMINISTRATION/CONTROL/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/12_DOJ_EPSTEIN_LIBRARY_P0_HAMILTON_BYRNE/00_CONTROL/checkpoint_001.json`
- `00_ADMINISTRATION/CONTROL/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/12_DOJ_EPSTEIN_LIBRARY_P0_HAMILTON_BYRNE/00_CONTROL/checkpoint_003.json`
- `00_ADMINISTRATION/CONTROL/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/12_DOJ_EPSTEIN_LIBRARY_P0_HAMILTON_BYRNE/00_CONTROL/checkpoint_006.json`
- `01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv`
- `01_MASTER_INDEX/REGISTERS/documents.csv`
- `01_MASTER_INDEX/REGISTERS/identifier_allocation_register.csv`
