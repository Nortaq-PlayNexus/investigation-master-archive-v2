# Case Study 35 — Batch P restructuring audit

**Audit date:** 16 December 2026  
**Branch:** `upgrade/integrated-archive-2026-12-16`  
**Scope:** the five existing Batch P Case Study 35 restructuring manifests and the Batch L D-drive source inventory.

## Result

<badge>PASS — manifest consistency</badge>

The five Batch P manifests contain **7,094 distinct source inventory IDs**. Every row records:

- identical source and destination Git blob IDs;
- identical source and destination SHA-256 values;
- an unchanged byte size; and
- status `git-tree relocation; blob unchanged`.

The five batches are:

| Restructured collection | Rows | Canonical destination |
|---|---:|---|
| EFTA / Hamilton-Byrne research | 496 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/` |
| Forensic sidecars | 1,881 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_FORENSIC_SIDECARS/` |
| OCR outputs | 40 | `07_DOCUMENT_ARCHIVE/03_OCR/CASE35_DOCHUNTER/` |
| Reference-extraction outputs | 4,660 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_REFERENCE_EXTRACTION/` |
| Validation reports | 17 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_DOCHUNTER/` |
| **Total** | **7,094** | |

No duplicate source inventory IDs occur across these five manifests. No source/destination blob, SHA-256, or status discrepancy was found.

## Source inventory coverage

The Batch L inventory contains **7,622 source inventory rows** for the D-drive Case Study 35 discovery scope:

- **7,595** rows are marked SHA-256 verified.
- **27** runtime database/cache/bytecode or backup entries are marked excluded and were not hashed.
- **7,094** rows are covered by the five Batch P restructuring manifests.
- **528** rows are not covered by those five restructuring manifests and remain a separate reconciliation queue.

The 528-row remainder is:

| Existing inventory disposition | Rows | Next handling |
|---|---:|---|
| Preserve control | 144 | Retain in the administrative/control layer; verify destination links. |
| Preserve register | 45 | Retain in the master-index/register layer; validate register semantics and links. |
| Preserve source | 25 | Confirm canonical original-document placement and source IDs. |
| Quarantine/local-only | 283 | Review content and provenance individually; route to the appropriate canonical domain where supported. |
| Exclude runtime/backup | 27 | Keep the exclusion record; do not treat runtime state as source evidence. |
| Review tool | 4 | Review scripts as tooling, not as evidence or factual findings. |
| **Total** | **528** | |

These are inventory dispositions, not conclusions about evidentiary reliability or sensitivity.

## Interpretation

The restructuring work is materially further along than the original upgrade plan's preliminary description suggested. Most of the reference-extraction, forensic-sidecar, OCR, EFTA research, and validation-report material already has canonical destinations. The correct next step is not to copy those 7,094 files again. It is to finish the 528-row remainder, validate the administrative/register/source destinations, and connect the resulting records to case-level navigation and source/document registers.

The original acquisition capture and Batch L history remain useful provenance. A retained acquisition copy is not a second canonical document merely because its bytes remain available. The canonical destination is identified by the Batch P maps.

## Limitations

- This audit validates the five manifest rows against their recorded source/destination Git object IDs, SHA-256 values, sizes, and statuses. It does not independently re-hash external D-drive files.
- It does not hydrate or visually inspect Git LFS objects.
- It does not validate OCR accuracy, the truth of extracted references, identity resolution, claim support, or cross-case relationships.
- It does not establish that a DOJ-submitted item is authentic or endorsed by DOJ.
- It does not establish that all 528 remaining inventory rows are suitable for public export.

## Files reviewed

- `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_D_DRIVE_CASE35_DOCHUNTER_DISCOVERY_INVENTORY.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_P_CASE35_EFTA_RESEARCH_RESTRUCTURE.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_P_CASE35_FORENSIC_SIDECARS_RESTRUCTURE.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_P_CASE35_OCR_RESTRUCTURE.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_P_CASE35_REFERENCE_EXTRACTION_RESTRUCTURE.csv`
- `13_ACQUISITION_LOGS/PROVENANCE/BATCH_P_CASE35_REPORTS_RESTRUCTURE.csv`
