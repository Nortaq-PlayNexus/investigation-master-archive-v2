# Project memory — Investigation Master Archive v2

Updated: 2026-12-06. Baseline before memory changes: `0460f3b453018ae066e481f072096e78d6f4895d`.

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
- NXIVM/EFTA: README reports 13 hash-verified PDFs with collection registers; restricted derivatives stay local-only.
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
