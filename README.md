# Investigation Master Archive — Reorganised

This is the new private, structure-first archive for the authorised
investigation material. The prior archive remains a separate authoritative
source and has not been altered.

## Current state

**Phase 1 complete; Batches A and B additive migration complete; the
NXIVM/EFTA supplemental acquisition and whole-PC continuation batches E-G are
preserved, audited, and validated. Whole-PC archival is not complete.**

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

The whole-PC continuation batch hashes 38 files from the separately inventoried
Assange/Hamilton-Byrne session workspace, copies 7 reviewed source-path files
with destination hash verification, and records 31 deferred rows. Six
token/password-bearing files remain local-only after sensitivity review; their
redacted disposition is recorded in
`14_AUDITS_VALIDATION/RECONCILIATION/BATCH_E_WHOLE_PC_ASSANGE_SENSITIVITY_REVIEW.md`.
Batch F hashes all 405 files in the Project Newhaven workspace and defers them:
371 generated OCR/text/page-image derivatives and one identity derivative remain
local-only, with no central copies. Batch G hashes 35 government-document
harvester files, copies 14 reviewed public-document captures with destination
hash verification, and defers 21 runtime, backup, manifest, and sensitive rows.
The remaining whole-PC Phase 1 inventory is still unprocessed; its scope boundary
and next batch decision are recorded in
`14_AUDITS_VALIDATION/RECONCILIATION/WHOLE_PC_ARCHIVE_CONTINUATION_2026-12-03.md`.

The Hamilton-Byrne public-search acquisition adds 49 public assets
(4 PDFs, 6 videos, and 39 images) under the canonical originals layer.
All 49 have hash-verified source/document provenance, acquisition records,
review-amendment records, duplicate analysis, and destination reconciliation.
The 33 items initially marked for exclusion were retained at the user's
direction; the original review record remains preserved alongside the
amendment.

Batch I adds 37 missing Lake Eildon project records from the reviewed
`D:\INVESTIGATION_MASTER` comparison: source notes, two LFS-backed PDFs,
Crawford records, gap-fill reports, and Phase 41 research records. All
source/destination hashes and sizes were verified. Existing path/content
conflicts and excluded generated or restricted artifacts remain untouched;
the batch reconciliation records the clone-specific validation limitation.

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
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_ASSANGE_SESSION_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_E_WHOLE_PC_ASSANGE_SOURCES_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_E_WHOLE_PC_ASSANGE_SOURCES_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_E_WHOLE_PC_ASSANGE_SENSITIVITY_REVIEW.md`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_NEWHAVEN_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_F_WHOLE_PC_NEWHAVEN_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_F_WHOLE_PC_NEWHAVEN_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_F_WHOLE_PC_NEWHAVEN_SENSITIVITY_REVIEW.md`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_GOVDOCS_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_G_WHOLE_PC_GOVDOCS_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_G_WHOLE_PC_GOVDOCS_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_G_WHOLE_PC_GOVDOCS_SENSITIVITY_REVIEW.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/WHOLE_PC_ARCHIVE_CONTINUATION_2026-12-03.md`
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_DOCUMENT_REGISTER.csv`
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_SOURCE_REGISTER.csv`
- `14_AUDITS_VALIDATION/VALIDATION_REPORTS/NXIVM_EFTA_VALIDATION.md`
- `13_ACQUISITION_LOGS/PROVENANCE/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_MANIFEST.csv`
- `13_ACQUISITION_LOGS/RETRIEVAL_LOGS/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_ACQUISITION.csv`
- `13_ACQUISITION_LOGS/RETRIEVAL_LOGS/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_REVIEW_AMENDMENT.csv`
- `14_AUDITS_VALIDATION/DUPLICATE_ANALYSIS/AHB_PUBLIC_SEARCH_20261203_DUPLICATE_ANALYSIS.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/AHB_PUBLIC_SEARCH_20261203_RECONCILIATION.md`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_I_LAKE_EILDON_MISSING_FILES_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_I_LAKE_EILDON_MISSING_FILES_RECONCILIATION.md`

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

## Persistent project memory

For future AI-assisted research sessions, begin with [AGENTS.md](AGENTS.md) and [PROJECT_MEMORY.md](PROJECT_MEMORY.md). The [handover](memory/HANDOVER.md), [session log](memory/SESSION_LOG.md) and [baseline inventory](memory/BASELINE_INVENTORY.tsv) preserve progress and support continuity. Existing canonical registers, policies and migration gates remain authoritative; this memory layer does not replace them.
