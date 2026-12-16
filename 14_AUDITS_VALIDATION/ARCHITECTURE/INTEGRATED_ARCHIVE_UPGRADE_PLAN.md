# Integrated archive upgrade — baseline and execution map

**Status:** architecture/baseline established; content migration not yet executed  
**Baseline branch:** `main` at `2c7e78ca31a4071826e21b8a5ea86a2aee969990`  
**Working branch:** `upgrade/integrated-archive-2026-12-16`

## Objective

Upgrade this repository as one integrated investigation archive. Do not create a parallel archive, split the work into disconnected repositories, or treat the existing whole-PC capture as the final user-facing structure. The numbered top-level archive domains remain the canonical navigation architecture. Existing source collections and phase workspaces are inputs to that architecture, not competing master archives.

## Baseline findings (16 December 2026)

The recursive Git tree is complete (`truncated=false`) and contains 15,528 entries.

The `99_QUARANTINE` subtree contains 7,624 tree entries. Its unclassified subtree contains 7,619 tracked entries in total, including directory entries and `.gitkeep` placeholders. There are 7,299 substantive files beneath `UNCLASSIFIED`, totaling 110,528,497 bytes:
- 7,293 files / 110,495,578 bytes under the D-drive Case Study 35 DocHunter discovery capture.
- 6 files under the C-drive Hamilton-Byrne refresh capture.
- File types: 5,764 JSON; 1,323 TXT; 149 PNG; 43 HTML; 13 CSV; 2 JSONL; 2 RESPONSE; 1 SHA256; 1 JPG; 1 JS.

These are inventory facts, not a classification of each file's evidentiary value.

## Important existing integration already present

Case Study 35 is not wholly absent from the canonical structure. The repository already contains a substantial copy at:

`00_ADMINISTRATION/CONTROL/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/`

This includes control records, checkpoint history, source inventory, run manifests, acquisition/recovery logs, Phase 2/3/4 recovery material, and the DOJ Epstein Library / Hamilton-Byrne workstream. The quarantine capture contains another copy of the Case Study 35 discovery tree at:

`99_QUARANTINE/UNCLASSIFIED/WHOLE_PC/D_DRIVE/CASE35_DOCHUNTER_DISCOVERY/`

Therefore the next operation must be a path-and-hash reconciliation against the canonical copy. Do not blindly copy the quarantine tree again, and do not delete either copy until every source row has a verified destination and duplicate/provenance disposition.

The six C-drive refresh files should be reconciled individually against existing Hamilton-Byrne / Newhaven / Epstein material. Filenames alone do not establish that they belong in a particular case or evidence class.

## Canonical destination model

Use the existing numbered top-level domains; do not invent a new top-level archive:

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

## Migration execution sequence

### Batch A — reconcile the existing Case Study 35 copies
1. Enumerate all files in the canonical administrative capture and quarantine capture.
2. Compare relative paths, byte sizes, SHA-256 values, and Git blob IDs where available.
3. Identify exact matches, same-path/different-content conflicts, source-only items, and items already represented in canonical registers.
4. Create an append-only reconciliation CSV with source path, destination path, source hash, destination hash, disposition, and review status.
5. Only after the report passes, register missing materials in the correct existing domain. Retain acquisition logs and checkpoint history in administration; place original source documents in the central document archive; link derivatives and reports to their source IDs.

### Batch B — reconcile the six C-drive refresh files
Compare each HTML/JSON file with existing Hamilton-Byrne, Newhaven, and Epstein records. Preserve each source capture and record whether it is a new source, a derivative, an exact duplicate, or a version conflict. Do not infer factual status from the filename.

### Batch C — complete canonical navigation
Extend the existing source/document registers only from reconciled manifests. Add case, person, organisation, location, event, claim, and evidence relationships only where source-supported. Update the master index and domain navigation indexes so each record can be reached from the relevant case and entity pages.

### Batch D — whole-archive integrity
Run hash, duplicate-group, reference, missing-file, orphan, ID-allocation, and cross-index validators. Confirm no original has been overwritten and no duplicate provenance row has been silently collapsed. Publish a batch reconciliation report and update the master index's current-state summary.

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

- [x] Confirm repository identity, privacy state, default branch, and baseline commit.
- [x] Enumerate the complete Git tree and quantify the quarantine subtree.
- [x] Identify the existing canonical Case Study 35 capture.
- [x] Identify the quarantine mirror requiring reconciliation.
- [x] Create a dedicated integration-upgrade working branch.
- [ ] Generate file-by-file SHA-256 reconciliation for the two Case Study 35 trees.
- [ ] Reconcile the six C-drive refresh files.
- [ ] Populate missing canonical document and entity links from verified manifests.
- [ ] Update the integrated master index and run whole-archive validation.
