# Project memory — Investigation Master Archive v2

Updated: 2026-12-08. Baseline before memory changes: `0460f3b453018ae066e481f072096e78d6f4895d`.

## Identity and purpose

Repository: Nortaq-PlayNexus/investigation-master-archive-v2; branch main; private at inspection.
The archive is a structure-first preservation repository for authorized investigation material, including historical Lake Eildon/Hamilton-Byrne research, NXIVM/EFTA supplemental records, and reviewed whole-PC source acquisitions. The previous investigation archive remains a separate authoritative source; do not change it as part of work here unless explicitly authorized.

Owner's durable preference: future AI sessions should reconstruct progress, structure, uploaded material, outstanding tasks and research standards from this repository without requiring repeated explanations. Prioritize primary documents, lawful acquisition, provenance, careful cross-references, and unresolved or overlooked leads, without elevating unverified allegations into facts.

## Verified repository checkpoint

GitHub returned a non-truncated recursive tree at the baseline commit: **4,438 tracked files**. This is a Git metadata count, not a count of unique evidence items or hydrated originals.

| Top-level layer | Tracked files at baseline |
| --- | ---: |
| (root) | 7 |
| 00_ADMINISTRATION | 1498 |
| 01_MASTER_INDEX | 425 |
| 02_PEOPLE | 13 |
| 03_ORGANISATIONS | 3 |
| 04_LOCATIONS_PROPERTIES | 3 |
| 05_RELATIONSHIPS_NETWORKS | 3 |
| 06_CASES_EVENTS | 3 |
| 07_DOCUMENT_ARCHIVE | 1069 |
| 08_LEGAL_RECORDS | 9 |
| 09_GOVERNMENT_RECORDS | 9 |
| 10_MEDIA_ARCHIVE | 9 |
| 11_RESEARCH_ANALYSIS | 1295 |
| 12_EVIDENCE_CROSS_REFERENCES | 9 |
| 13_ACQUISITION_LOGS | 28 |
| 14_AUDITS_VALIDATION | 43 |
| 15_EXPORTS_REPORTS | 8 |
| 99_QUARANTINE | 4 |

[Baseline inventory](memory/BASELINE_INVENTORY.tsv) records each tracked file's path, Git object SHA, mode and size as returned by the tree. These are not content SHA-256 hashes of hydrated LFS files.

## Authoritative navigation

- [Root README](README.md): current repository overview and controlled outputs.
- [Architecture](ARCHITECTURE.md): storage layers, review gates, and canonical contracts.
- [Master index](01_MASTER_INDEX/README.md): source/document provenance and register rules.
- [Source register](01_MASTER_INDEX/REGISTERS/sources.csv), [document register](01_MASTER_INDEX/REGISTERS/documents.csv), [ID allocations](01_MASTER_INDEX/REGISTERS/identifier_allocation_register.csv), [document/source crosswalk](12_EVIDENCE_CROSS_REFERENCES/document_source_crosswalk.csv).
- [Migration coverage](01_MASTER_INDEX/INDEXES/ARCHIVE_MIGRATION_COVERAGE.csv), [full index](01_MASTER_INDEX/INDEXES/REPOSITORY_FULL_INDEX.csv), [domain navigation summary](01_MASTER_INDEX/INDEXES/DOMAIN_NAVIGATION_SUMMARY.csv).
- [Original Phase 1 structure report](MASTER_ARCHIVE_STRUCTURE_REPORT.md): historical baseline of prior source repository, not today's v2 inventory.
- Acquisition manifests: `13_ACQUISITION_LOGS/PROVENANCE/`; validation and reconciliation: `14_AUDITS_VALIDATION/`.
- Original source files: `07_DOCUMENT_ARCHIVE/01_ORIGINALS/`; verified copies, OCR, transcripts, metadata and working copies have separate layers.
- Legacy workspaces and snapshots remain preserved in their existing locations. Refer to the live tree and existing indexes to find their exact paths.

## Recorded project state (reported by existing archive records)

- Phase 1 and additive migration batches A/B complete: README reports 3,477 non-pointer copies and 627 hydrated LFS originals with hash verification.
- NXIVM/EFTA: README reports 15 hash-verified PDFs with collection registers; restricted derivatives stay local-only. The prior 13-count was corrected against the live collection and validation report during the 2026-12-08 scope audit.
- Whole-PC batches E/F/G: 7 reviewed source files copied out of 38 hashed; 405 Newhaven files hashed and deferred with zero copies; 14 public captures copied out of 35 hashed. Broader whole-PC archival remains incomplete.
- Hamilton-Byrne public-search acquisition: README reports 49 assets (4 PDFs, 6 videos, 39 images), with original review and subsequent amendment preserved.
- Batch I: reconciliation dated 2026-12-05 reports 37 additive Lake Eildon files, including two LFS PDFs, source IDs S004683–S004719, document IDs D004190–D004226, and 37 matching source/destination hashes.
- The 2026-12-03 canonical validator reported 4,682 source and 4,189 document rows. Batch I reports additional allocations; do not infer current register counts without parsing the live registers.
- Substantive entity, claim, relationship, event, evidence-item and case registers remain gated.

## Known discrepancies and limits

The Batch I report describes a historical 5,310-row full index at commit f0ff469fbe685baaed6e95ca53456a48c016cda4. The currently inspected Git tree has 4,438 tracked files before this change. The cause has not been established; compare the commits and index scope before treating this as missing evidence. Do not overwrite older reports.
Batch I also records 1,878 older size mismatches associated with LFS/checkout representations in a clean clone and a batch-scoped validation limitation. Do not claim a fresh full-repository validation pass.
The current memory setup inspected metadata and selected text controls/reports only. It did not rehash originals, hydrate LFS, review every file or verify a local computer's inventory.

Read [HANDOVER.md](memory/HANDOVER.md) for the next queue and [SESSION_LOG.md](memory/SESSION_LOG.md) for continuity. A future assistant must have access and read the current files; this is durable project context, not guaranteed permanent ChatGPT recall or automatic background operation.

## 2026-12-07 quarantine reconciliation checkpoint

- Working branch: `review/quarantine-classification-20261207`; inspected base
  HEAD before the final batch commit: `73540e5563672d02e28d476dc25eb7b1febb39d0`.
- Intake baseline is **5,750 flat files / 40,155,810,860 bytes**. The intake
  remained unchanged; all rows are SHA-256 hashed and have explicit
  dispositions. Local SQLite state is outside Git at
  `D:\INVESTIGATION_MASTER\14_ARCHIVE_HISTORY_AND_AUDITS\QUARANTINE_RECONCILIATION_20261207_WORK`.
- QRI-20261207 has **1,448 source-only/verified coverage rows**: 1,223
  source-only rows and 225 hash-verified copies. Canonical allocations are
  additive: sources `S014483`–`S015930`, documents `D013949`–`D014173`,
  with no substantive entity, claim, case, relationship, or evidence IDs.
- A conservative post-copy correction relabeled the 225 retained captures:
  15 provisional public candidates, 35 excluded containers, 1 container-review
  capture, 54 research-review captures, 91 unresolved local-review captures,
  and 29 unresolved-official captures. No source bytes, destination hashes, or
  provenance links changed; restricted/security rows remain outside Git.
- QRI batch validation passes all identity, allocation, crosswalk, destination
  existence/size/hash, source-only, and `UNKNOWN` evidence-classification
  checks. The full canonical validator passes all register/link/classification
  checks but retains the known historical checkout limitation: 14 missing or
  unsafe legacy destinations and 2,035 legacy LFS/checkout size/hash
  mismatches.
- Bounded official-source verification recorded 709 rows (654 canonical hash
  matches, 45 local-identifier-only rows, 4 reachable identifier matches,
  1 reachable unmatched endpoint, 1 HTTP error, 1 unreachable endpoint, and
  3 URL-policy exclusions). This does not establish authenticity or legal
  effect.
- The privacy audit found zero redaction failures across 4,302
  restricted/security rows. Final commit, push, and PR #2 update remain
  pending.

## 2026-12-08 NXIVM intake setup

- Added the additive research workstream
  `11_RESEARCH_ANALYSIS/NXIVM_CENTRAL_INTELLIGENCE_COMMAND/` and the
  preservation-first tool
  `00_ADMINISTRATION/TOOLS/nxivm_research_intake.py`.
- The initial audit confirmed 15/15 existing NXIVM/EFTA PDFs present with
  matching source-register hashes and sizes (13,909,596 bytes), 92 page rows,
  45 relation rows, 4 attachment references, and 7 duplicate-review rows.
- Seeded a separate operational SQLite cross-index and timestamped exports with
  existing collection S/D records only. No canonical register, original,
  substantive entity/claim/relationship/event/evidence/case ID, or existing
  report was changed.
- Four baseline department prompts are present. Future reports must be saved
  byte-for-byte as raw batches; candidate extraction and public retrievals
  remain unreviewed until independent verification.

## 2026-12-08 historical archive completeness checkpoint

- The bounded historical audit covered 26 requested roots on accessible C: and
  D: drives; it did not scan every byte of either drive. It found **238,745**
  eligible candidates totaling **281,441,388,421** bytes, completed **238,738**
  SHA-256 hashes, and retained **7** audit-work SQLite/WAL/SHM hash-error or
  size-change rows for review.
- The raw-HEAD repository manifest contained **14,467** tracked paths and
  **2,520** current-branch LFS pointers. All 2,520 were locally available,
  accepted by fresh-cache dry-runs, fetched into an audit-only cache, rehashed
  against their OIDs/declared sizes, and passed pointer fsck.
- Reconciliation found **39,548** byte-identity matches and **199,190**
  no-match recovery leads. **152,904** candidates remain unclassified and
  **200,793** are potential misclassification-review rows. Hash identity does
  not establish originality, authenticity, provenance, or legal effect.
- Historical reports are under
  `14_AUDITS_VALIDATION/RECONCILIATION/HISTORICAL_ARCHIVE_COMPLETENESS_20261208/`;
  their privacy validation passed with zero raw sensitive-path leaks. The
  source intake, originals, and canonical registers were not modified.
- Phase 2 remains independent and review-only: **5,750** rows audited, **3,742**
  review proposals, **187** canonical-hash recovery candidates, **12** official
  recovery leads, **0** strict recovered official records, and self-test
  **8/8** passed. No canonical recovery or substantive-ID correction was
  applied.

## 2026-12-08 historical audit publication completion

- Final publication commit is
  `69ded6dd18c868a2e92d8256ea9511382b233ec9`
  (`Publish historical completeness and Phase 2 audit findings`). It was
  pushed without force, and the local branch matches its remote tracking branch.
- The publication contained **107** reviewed paths and excluded canonical
  registers and source-intake paths. The branch now has **2,525** LFS-tracked
  files; all-ref remote dry-run, fresh-cache all-ref fetch, and pointer fsck
  passed after the push.
- PR [#2](https://github.com/Nortaq-PlayNexus/investigation-master-archive-v2/pull/2)
  contains the final report links and findings and remains **open, draft, and
  unmerged**. Its verified head is
  `69ded6dd18c868a2e92d8256ea9511382b233ec9`.
- Reviewer work remains limited to the published unresolved queues. No
  original, canonical register, intake byte, substantive identifier, or
  recovery candidate was promoted or modified by this publication.
