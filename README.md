# Investigation Master Archive — Reorganised

This is the new private, structure-first archive for the authorised
investigation material. The prior archive remains a separate authoritative
source and has not been altered.

## Current state

**Phase 1 complete; Batches A and B additive migration complete; the
NXIVM/EFTA supplemental acquisition is preserved and validated.**

The structure scaffold and repository-level Phase 1 inventory are complete.
Batch A copied 3,477 non-pointer source, register, report, tool, and
administrative records with SHA-256 verification. Batch B added 627 hydrated
LFS-backed originals with SHA-256 verification. Generated backups, represented
Phase 1 outputs, and one executable security candidate remain explicitly
recorded with their dispositions in the migration manifests.
The NXIVM/EFTA batch adds 13 hash-verified EFTA PDFs with separate collection
registers, page/Bates mappings, acquisition records, duplicate analysis, and
redacted research outputs. Raw API/OCR derivatives remain in the ignored
`99_QUARANTINE/SENSITIVE_LOCAL_ONLY/NXIVM_EFTA/` area.

The next controlled step is substantive review of the collection and
entity/claim reconciliation. Entity resolution and substantive claim/case
registers remain gated.

Current controlled outputs:

- `MASTER_ARCHIVE_INVENTORY.csv`
- `MASTER_ARCHIVE_INVENTORY.json`
- `MASTER_ARCHIVE_STRUCTURE_REPORT.md`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_A_METADATA_DERIVED_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_A_METADATA_DERIVED_RECONCILIATION.md`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_B_LFS_ORIGINALS_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_B_LFS_ORIGINALS_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/ARCHIVE_MIGRATION_COVERAGE.md`
- `01_MASTER_INDEX/INDEXES/DOMAIN_NAVIGATION_SUMMARY.csv`
- `01_MASTER_INDEX/REGISTERS/sources.csv`
- `01_MASTER_INDEX/REGISTERS/documents.csv`
- `01_MASTER_INDEX/REGISTERS/identifier_allocation_register.csv`
- `12_EVIDENCE_CROSS_REFERENCES/document_source_crosswalk.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/CANONICAL_SOURCE_DOCUMENT_REGISTER_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/CANONICAL_SOURCE_DOCUMENT_REGISTER_VALIDATION.md`
- `01_MASTER_INDEX/REGISTERS/NXIVM_EFTA_DOCUMENT_REGISTER.csv`
- `01_MASTER_INDEX/REGISTERS/NXIVM_EFTA_SOURCE_REGISTER.csv`
- `14_AUDITS_VALIDATION/VALIDATION_REPORTS/NXIVM_EFTA_VALIDATION.md`

## Navigation axes

The archive is designed to be navigable by:

1. **Entity:** person, organisation, location/property, relationship, event, or
   case.
2. **Evidence:** immutable document, source, acquisition event, hash,
   provenance, verification status, and linked claim.

Entity folders contain canonical profiles and references to permanent IDs.
They must not become duplicate document stores.

## Top-level structure

| Directory | Contract |
|---|---|
| `00_ADMINISTRATION` | Governance, policies, controls, and archive tooling. |
| `01_MASTER_INDEX` | Schemas, registers, indexes, and controlled vocabularies. |
| `02_PEOPLE` | Canonical person profiles and aliases. |
| `03_ORGANISATIONS` | Canonical organisation profiles and aliases. |
| `04_LOCATIONS_PROPERTIES` | Canonical locations, properties, and spatial references. |
| `05_RELATIONSHIPS_NETWORKS` | Structured relationships and network views. |
| `06_CASES_EVENTS` | Cases, proceedings, and historical events. |
| `07_DOCUMENT_ARCHIVE` | Central document store separated by document state. |
| `08_LEGAL_RECORDS` | Court, inquest, judgment, and filing material. |
| `09_GOVERNMENT_RECORDS` | FOI, regulatory, archival, and government records. |
| `10_MEDIA_ARCHIVE` | Images, audio, video, and captures. |
| `11_RESEARCH_ANALYSIS` | Reports, chronologies, notes, hypotheses, and unresolved work. |
| `12_EVIDENCE_CROSS_REFERENCES` | Claims, evidence links, and entity/document links. |
| `13_ACQUISITION_LOGS` | Source acquisition, retrieval, and provenance records. |
| `14_AUDITS_VALIDATION` | Hash manifests, duplicate analysis, and validation results. |
| `15_EXPORTS_REPORTS` | Reviewed exports and publication-safe report packages. |
| `99_QUARANTINE` | Unclassified, duplicate, or restricted material awaiting review. |

## Preservation rules

- Never delete, overwrite, silently rename, or modify source material.
- Preserve existing Git history, hashes, URLs, retrieval dates, classifications,
  duplicates, and provenance.
- Keep allegations, hypotheses, leads, and unresolved identities explicitly
  classified; do not upgrade them through filing or summarisation.
- Do not place secrets, caches, browser profiles, or unnecessary sensitive
  personal information in the repository.
- Use Git LFS or another controlled evidence store for large immutable files.
