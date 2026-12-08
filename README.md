# Investigation Master Archive — Reorganised

This is the new private, structure-first archive for the authorised
investigation material. The prior archive remains a separate authoritative
source and has not been altered.

## Current state

**Phase 1 complete; Batches A and B additive migration complete; the
NXIVM/EFTA supplemental acquisition, whole-PC continuation batches E-G, the
Batch H parliamentary-record review, and Case 35 Batch L are preserved,
audited, and validated. The Hamilton-Byrne public-search acquisition, Phase 2
source-level review, and the C-drive Cult Education batches M-N are also
preserved and validated. Whole-PC archival is not complete.**

The structure scaffold and repository-level Phase 1 inventory are complete.
Batch A copied 3,477 non-pointer source, register, report, tool, and
administrative records with SHA-256 verification. Batch B added 627 hydrated
LFS-backed originals with SHA-256 verification. Generated backups, represented
Phase 1 outputs, and one executable security candidate remain explicitly
recorded with their dispositions in the migration manifests.
The NXIVM/EFTA batch adds 15 hash-verified EFTA PDFs with separate collection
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
The Batch H parliamentary-record review hashes 6 files, creates source-only
provenance rows, and defers all 6 without canonical copies because provenance
and privacy review remain outstanding.

The Lake Eildon missing-file acquisition adds 37 reviewed project records from
the `D:\INVESTIGATION_MASTER` comparison: source notes, two LFS-backed PDFs,
Crawford records, gap-fill reports, and Phase 41 research records. Source and
destination hashes and sizes were verified; excluded generated or restricted
artifacts remain outside this additive batch.

Case 35 Batch L hashes 7,622 files from
`D:\INVESTIGATION_MASTER\CASE35_DOCHUNTER_DISCOVERY`, preserves 7,591
hash-verified source-path copies totaling 339,330,196 selected bytes, excludes
27 generated/cache/backup rows, and records 4 deferred scripts. Exact-hash
duplicates remain separate provenance records.

The C-drive Cult Education Batch M preserves 9 initial HTML captures totaling
221,713 bytes. Batch N preserves the refreshed folder state as 18 files
totaling 4,384,445 bytes, including 9 HTML captures, 3 relevant EFTA PDF
copies, structured EFTA records, blocked/negative retrieval responses, and the
local SHA-256 manifest. The original source folder was left unchanged and
exact-hash duplicates were not collapsed.

The LSIC government-archive Batch O inventories 1,062 source-workspace files
(683,705,308 bytes at the recorded snapshot), including 520 PDFs, and preserves
1,048 complete files (683,598,919 bytes) with destination SHA-256 verification.
PDFs and page captures are in the originals layer; 458 text sidecars are
separate OCR/text derivatives; and 24 complete root-level indexes, manifests,
API/XML responses, and acquisition-support files are preserved under the
provenance layer. Twelve zero-byte entries and two volatile crawler work files
remain explicitly deferred and source-only. The missing Operation Forest
40,000-record archive was not present in the source workspace and is not
represented by a placeholder. Exact-hash duplicates remain separate
provenance records.

The v6 release of
`rhowardstone/Epstein-research-data` was checked read-only for the EFTA
handwriting derivative. Its six `EFTA00129247` rows exactly match the already
preserved local derivative; no separate `EFTA00129253` handwriting or media
transcript rows were found. No new claim or corroboration was created.
The remaining whole-PC Phase 1 inventory is still unprocessed; its scope boundary
and next batch decision are recorded in
`14_AUDITS_VALIDATION/RECONCILIATION/WHOLE_PC_ARCHIVE_CONTINUATION_2026-12-03.md`.

## 2026-12-08 independent audits

The Phase 2 adversarial quarantine audit and the read-only historical archive
completeness audit are separate, checkpointed workstreams. Their reports,
classification queues, duplicate registers, LFS verification results, privacy
checks, and bounded historical collections index are under
`14_AUDITS_VALIDATION/RECONCILIATION/PHASE2_ADVERSARIAL_QUARANTINE_AUDIT_20261208/`
and
`14_AUDITS_VALIDATION/RECONCILIATION/HISTORICAL_ARCHIVE_COMPLETENESS_20261208/`.
They preserve originals and canonical registers, and make no completeness claim
until hash-error, missing, privacy, and classification queues are resolved.

The Hamilton-Byrne public-search acquisition adds 49 public assets
(4 PDFs, 6 videos, and 39 images) under the canonical originals layer.
All 49 have hash-verified source/document provenance, acquisition records,
review-amendment records, duplicate analysis, and destination reconciliation.
The 33 items initially marked for exclusion were retained at the user's
direction; the original review record remains preserved alongside the
amendment.

The Phase 2 review records source-level observations for all 49 assets with
page, timestamp, dimension, attribution, sensitivity, and limitation fields.
It does not allocate entity, claim, case, relationship, event, or evidence-item
IDs. Entity resolution and substantive claim/case registers remain gated.

The archive-wide mechanical registers currently contain 14,482 coverage/source
rows, 13,947 hash-reconciled document/crosswalk rows, and 28,429 allocation
rows. These totals do not establish whole-PC completion: the remaining
whole-PC scope is still separately governed, while the Hamilton-Byrne public
search, C-drive captures, LSIC government archive, and Lake Eildon records
remain additive source batches.

The root-level `MASTER_ARCHIVE_INVENTORY.csv` and
`MASTER_ARCHIVE_INVENTORY.json` remain the preserved Phase 1 baseline snapshot.
The current all-batch coverage is governed by
`01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv` and the canonical
source/document registers below.

Current controlled outputs:

- `MASTER_ARCHIVE_INVENTORY.csv`
- `MASTER_ARCHIVE_INVENTORY.json`
- `MASTER_ARCHIVE_STRUCTURE_REPORT.md`
- `01_MASTER_INDEX/INDEXES/PHASE_31_FULL_INDEX.csv`
- `01_MASTER_INDEX/INDEXES/REPOSITORY_FULL_INDEX.csv`
- `01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv`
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
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_PUBLIC_POLICY_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_PUBLIC_POLICY_INVENTORY_METADATA.json`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_I_WHOLE_PC_PUBLIC_POLICY_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/HASH_MANIFESTS/BATCH_I_WHOLE_PC_PUBLIC_POLICY_SHA256_MANIFEST.csv`
- `14_AUDITS_VALIDATION/DUPLICATE_ANALYSIS/BATCH_I_WHOLE_PC_PUBLIC_POLICY_DUPLICATE_ANALYSIS.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_I_WHOLE_PC_PUBLIC_POLICY_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_I_WHOLE_PC_PUBLIC_POLICY_SENSITIVITY_REVIEW.md`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_I_LAKE_EILDON_MISSING_FILES_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_I_LAKE_EILDON_MISSING_FILES_RECONCILIATION.md`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_MASTER_PARLIAMENTARY_RECORDS_INVENTORY.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/WHOLE_PC_MASTER_PARLIAMENTARY_RECORDS_REVIEW_2026-12-03.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/WHOLE_PC_ARCHIVE_CONTINUATION_2026-12-03.md`
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_DOCUMENT_REGISTER.csv`
- `01_MASTER_INDEX/REGISTERS/COLLECTIONS/NXIVM_EFTA/NXIVM_EFTA_SOURCE_REGISTER.csv`
- `14_AUDITS_VALIDATION/VALIDATION_REPORTS/NXIVM_EFTA_VALIDATION.md`
- `13_ACQUISITION_LOGS/PROVENANCE/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_MANIFEST.csv`
- `13_ACQUISITION_LOGS/RETRIEVAL_LOGS/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_ACQUISITION.csv`
- `13_ACQUISITION_LOGS/RETRIEVAL_LOGS/HAMILTON_BYRNE_PUBLIC_SEARCH_20261203_REVIEW_AMENDMENT.csv`
- `14_AUDITS_VALIDATION/DUPLICATE_ANALYSIS/AHB_PUBLIC_SEARCH_20261203_DUPLICATE_ANALYSIS.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/AHB_PUBLIC_SEARCH_20261203_RECONCILIATION.md`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.md`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_PHASE2_ASSET_REVIEW.csv`
- `11_RESEARCH_ANALYSIS/REPORTS/AHB_PUBLIC_SEARCH_20261203_SOURCE_OBSERVATION_MATRIX.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_MIGRATION_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_L_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_RECONCILIATION.md`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_C_DRIVE_CULTED_HAMILTON_BYRNE_LEADS_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_M_C_DRIVE_CULTED_HAMILTON_BYRNE_LEADS_MIGRATION_MANIFEST.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_C_DRIVE_CULTED_HAMILTON_BYRNE_LEADS_REFRESH_20261204_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_N_C_DRIVE_CULTED_HAMILTON_BYRNE_LEADS_REFRESH_20261204_MIGRATION_MANIFEST.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_INVENTORY_METADATA.json`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_MIGRATION_MANIFEST.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_PROVENANCE.md`
- `14_AUDITS_VALIDATION/HASH_MANIFESTS/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_SHA256_MANIFEST.csv`
- `14_AUDITS_VALIDATION/DUPLICATE_ANALYSIS/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_DUPLICATE_ANALYSIS.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/BATCH_O_WHOLE_PC_LSIC_GOVERNMENT_ARCHIVE_RECONCILIATION.md`
- `14_AUDITS_VALIDATION/RECONCILIATION/RHOWARDSTONE_EPSTEIN_RESEARCH_DATA_V6_EFTA_CROSSCHECK.json`
- `13_ACQUISITION_LOGS/PROVENANCE/PEOPLE_ALIASES_COPY_MANIFEST.csv`
- `14_AUDITS_VALIDATION/RECONCILIATION/PEOPLE_ALIASES_COPY_RECONCILIATION.md`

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
