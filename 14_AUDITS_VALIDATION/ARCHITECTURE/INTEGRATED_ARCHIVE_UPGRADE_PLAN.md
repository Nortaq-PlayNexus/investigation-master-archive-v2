# Integrated archive upgrade — baseline and execution map

**Status:** active staged consolidation; Batch P manifest consistency checked, but independent raw-blob SHA-256 spot-check found mismatches.  
**Working branch:** `upgrade/integrated-archive-2026-12-16`

## Objective

Upgrade this repository as one integrated investigation archive. Do not create a parallel archive, split the work into disconnected repositories, or treat the existing whole-PC capture as the final user-facing structure. The numbered top-level archive domains remain the canonical navigation architecture. Existing source collections and phase workspaces are inputs to that architecture, not competing master archives.

## Canonical destination model

Use the existing numbered top-level domains:

- `00_ADMINISTRATION`: governance, migration manifests, controls, reproducible tools.
- `01_MASTER_INDEX`: canonical source/document registers and cross-domain navigation.
- `02_PEOPLE`, `03_ORGANISATIONS`, `04_LOCATIONS_PROPERTIES`, `05_RELATIONSHIPS_NETWORKS`: entity and relationship records that reference canonical document IDs.
- `06_CASES_EVENTS`: case/proceeding and event records, with source-linked chronology.
- `07_DOCUMENT_ARCHIVE`: one canonical storage location per acquired original, with separate verified-copy, OCR, transcript, metadata, and working-copy layers.
- `08_LEGAL_RECORDS`, `09_GOVERNMENT_RECORDS`, `10_MEDIA_ARCHIVE`, `11_RESEARCH_ANALYSIS`: navigation and analytical views; do not create competing copies of originals.
- `12_EVIDENCE_CROSS_REFERENCES`: claim/evidence/source relationships and cross-case links.
- `13_ACQUISITION_LOGS`: acquisition, source provenance, and migration manifests.
- `14_AUDITS_VALIDATION`: hash, duplicate, reference, orphan, classification, and migration reconciliation reports.
- `15_EXPORTS_REPORTS`: generated outputs and publication-ready derivatives with disclosure review.

## Integrated workstreams

Treat these as connected workstreams in one archive, not separate repositories:

1. Hamilton-Byrne / The Family / Santiniketan Park Association / Newhaven / Lake Eildon.
2. Case Study 35 / DocHunter discovery and government-record recovery.
3. DOJ Epstein Library candidate records, including EFTA references, with submission status and provenance clearly distinguished from verification or endorsement.
4. NXIVM source material and cross-references, kept analytically distinct unless a source establishes a relationship.
5. Shared people, organisations, locations, proceedings, events, claims, and source records where supported by evidence.

A shared entity may be referenced by multiple cases. A cross-case link is a research relationship, not proof of coordination or wrongdoing.

## Case Study 35 source inventory and restructuring audit

The D-drive Case Study 35 inventory contains **7,622 source inventory rows**. Of these, 7,595 are marked SHA-256 verified and 27 runtime database/cache/bytecode or backup entries are marked excluded and were not hashed.

The five existing Batch P restructuring manifests contain **7,094 distinct source inventory IDs**. They route material into the canonical archive as follows:

| Collection | Rows | Destination |
|---|---:|---|
| EFTA / Hamilton-Byrne research | 496 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/` |
| Forensic sidecars | 1,881 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_FORENSIC_SIDECARS/` |
| OCR derivatives | 40 | `07_DOCUMENT_ARCHIVE/03_OCR/CASE35_DOCHUNTER/` |
| Reference extraction | 4,660 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_REFERENCE_EXTRACTION/` |
| Validation reports | 17 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_DOCHUNTER/` |
| **Total** | **7,094** | |

Every row in these five manifests has equal source/destination Git blob IDs, equal recorded SHA-256 fields, and equal recorded byte sizes. However, an independent raw-byte SHA-256 spot-check of four representative current Git blobs found four mismatches against the recorded hashes. The manifests are internally consistent, but the recorded hashes are not yet independently verified against current Git blob bytes. Do not call the 7,094 files content-hash verified until the full set is rehashed and compared with the original D-drive files. See [the raw-blob SHA-256 spot-check](../RECONCILIATION/CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md).

The separate 528-row remainder consists of 144 control records, 45 register records, 25 source records, 283 provisionally local-only/unclassified records, 27 excluded runtime/backup records, and 4 tools awaiting review. These are inventory dispositions, not conclusions about evidentiary value. See [the Batch P restructuring audit](../RECONCILIATION/CASE35_BATCH_P_RESTRUCTURE_AUDIT_2026-12-16.md).

## Migration execution sequence

### Batch A — complete the Case Study 35 remainder
1. Review the 528 inventory rows not covered by Batch P.
2. Verify the 144 control and 45 register destinations and their links.
3. Confirm the 25 source records have canonical original-document paths and source IDs.
4. Review the 283 provisionally local-only/unclassified records individually; route each to the correct numbered domain only when content and provenance support that route.
5. Keep 27 runtime/backup exclusions and 4 tool-review items explicitly recorded.

### Batch B — reconcile the six C-drive Hamilton-Byrne refresh files — complete
The original 18-file Batch N inventory and migration were reviewed. Twelve records already had canonical destinations; the six residual records have now been relocated byte-for-byte. Two EFTA JSON files are retained as distinct third-party transcription derivatives; two endpoint captures are HTTP 403 / Cloudflare challenge responses, one HTML file is a Whitepages challenge capture, and one HTML file is an HTTP 404 response. The failure captures are stored as acquisition outcomes, not substantive source records. The supplement and audit are `13_ACQUISITION_LOGS/PROVENANCE/BATCH_N_C_DRIVE_CULTED_HAMILTON_BYRNE_REFRESH_20261204_SUPPLEMENT_RELOCATION.csv` and `14_AUDITS_VALIDATION/RECONCILIATION/C_DRIVE_HB_REFRESH_20261204_AUDIT.md`.

### Batch C — Phase 3/4 content review and canonical routing
1. Correct the Phase 3 verification layer: 19 of 42 verification records labelled `AUTHENTICATED_OFFICIAL` have HTTP 202 / 2,424-byte HTML responses; three sampled bodies are AWS WAF/JavaScript challenge pages. The other 16 require body-by-body review. Re-run the Phase 3 completion audit.
2. Route verified Phase 3 source captures, challenge/failure responses, extracted text, OCR, metadata, and verification records into the corresponding canonical document, acquisition, and validation domains without overwriting the original capture.
3. Review the 33 Phase 4 records and route public-interface captures, catalogue routes, acquisition ledgers, cross-reference matrices, lawful enquiries, Storey entity graph, and unavailable-record addenda into their canonical domains.

### Batch D — complete canonical navigation and registers
The case-level navigation hubs now exist under `06_CASES_EVENTS/CASES/`. Extend the existing source/document registers only from reconciled manifests. Add person, organisation, location, event, claim, and evidence relationships only where source-supported. Update domain navigation indexes so each record can be reached from the relevant case and entity pages.

### Batch E — whole-archive integrity
Rehash the 7,094 current Batch P Git blobs from raw bytes and compare with the original D-drive files or another trusted byte-identical source. Preserve and document mismatches; do not reconstruct content from guessed transformations. Then run hash, duplicate-group, reference, missing-file, orphan, ID-allocation, and cross-index validators. Confirm no original has been overwritten and no duplicate provenance row has been silently collapsed. Publish a batch reconciliation report and update the master index's current-state summary.

## Completion criteria

- All source files in scope have a reconciliation row.
- Every canonical document points to a verified original or an explicitly documented source-only/LFS state.
- Exact duplicates remain separately traceable to their acquisition paths.
- Derivatives identify their parent source/document.
- Case, person, organisation, location, event, and claim references resolve.
- No unsupported factual relationship is created by filename/path inference.
- Validation reports pass, with unresolved items explicitly listed rather than hidden.
- The integrated master index links all relevant workstreams.

## Preservation and publication boundary

This upgrade is additive and staged. The current main branch remains untouched during this work. Never rewrite source evidence or erase acquisition history to make the structure look cleaner. Local-only or otherwise restricted material must not be exposed by an export or publication step; its handling must follow the archive's existing governance and access controls.

## Current progress

- [x] Confirm repository identity, privacy state, default branch, and working branch.
- [x] Inspect the D-drive Case Study 35 source inventory (7,622 rows).
- [x] Compare all five Batch P manifests internally (7,094 rows; source/destination Git blob IDs and recorded SHA-256 fields agree).
- [ ] Complete raw-byte SHA-256 verification of all 7,094 Batch P destination blobs (four-file spot-check found four mismatches).
- [x] Add case-level navigation hubs for Case Study 35 and Hamilton-Byrne / The Family.
- [x] Link the hubs and Batch P audit from the master index.
- [x] Disable Git text/EOL conversion for acquired and derived archive layers in `.gitattributes`.
- [x] Route the ten remaining Phase 2 Targeted Recovery files into canonical registry, validation, provenance, cross-reference, and research domains; Batch S manifest and audit committed.
- [ ] Resolve the 19 Phase 2 classification exceptions and 15 relationship conflicts only after the specified primary-source checks.
- [x] Consolidate 76 legacy report/work-product files into the canonical Phase 2, Phase 3, Phase 4, EFTA, validation, and reconciliation workspaces; Batch T manifest and audit committed.
- [ ] Complete the final 253-row inventory reconciliation: verify 214 existing canonical control/register/source records, retain 27 documented runtime/backup exclusions, review four deferred tool scripts without executing them, and account for eight untracked log files.
- [x] Reconcile and relocate the six residual files from the original 18-file Batch N C-drive refresh with source/destination Git blob identity preserved.
- [ ] Complete Phase 3 challenge-response correction and rerun completion validation.
- [x] Relocate 157 tracked Phase 3 files into canonical document, metadata, acquisition, and validation domains; Batch R manifest and audit committed.
- [x] Reconcile and relocate all 33 Phase 4 capture records into canonical domains; Batch Q manifest and audit committed.
- [ ] Populate missing canonical document and entity links from verified manifests.
- [ ] Run whole-archive validation.
