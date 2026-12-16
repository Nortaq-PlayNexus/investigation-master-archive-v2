# Case Study 35 — Batch P restructuring audit

**Audit date:** 16 December 2026  
**Branch:** `upgrade/integrated-archive-2026-12-16`  
**Scope:** the five existing Batch P Case Study 35 restructuring manifests and the Batch L D-drive source inventory.

## Result

<badge color="warning">Manifest consistent; independent SHA-256 verification open</badge>

The five Batch P manifests contain **7,094 distinct source inventory IDs**. Every row records equal source/destination Git blob IDs, equal source/destination SHA-256 fields, an unchanged recorded byte size, and status `git-tree relocation; blob unchanged`. No duplicate source inventory IDs occur across the five manifests.

This is a manifest-level consistency result. It is **not** proof that the recorded SHA-256 values match the raw bytes currently stored in Git. A raw-byte spot-check of four representative files from four Batch P collections found that all four actual Git blob SHA-256 values differ from the corresponding manifest values. See [the raw-blob SHA-256 spot-check](CASE35_BATCH_P_RAW_BLOB_SHA256_SPOTCHECK_2026-12-16.md).

The five batches are:

| Restructured collection | Rows | Canonical destination |
|---|---:|---|
| EFTA / Hamilton-Byrne research | 496 | `11_RESEARCH_ANALYSIS/RESEARCH_NOTES/CASE35_EFTA_HAMILTON_BYRNE/` |
| Forensic sidecars | 1,881 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_FORENSIC_SIDECARS/` |
| OCR outputs | 40 | `07_DOCUMENT_ARCHIVE/03_OCR/CASE35_DOCHUNTER/` |
| Reference-extraction outputs | 4,660 | `07_DOCUMENT_ARCHIVE/05_METADATA/CASE35_REFERENCE_EXTRACTION/` |
| Validation reports | 17 | `14_AUDITS_VALIDATION/VALIDATION_REPORTS/CASE35_DOCHUNTER/` |
| **Total** | **7,094** | |

## Source inventory coverage

The Batch L inventory contains **7,622 source inventory rows** for the D-drive Case Study 35 discovery scope:

- **7,595** rows are marked SHA-256 verified in the inventory.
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

Most of the reference-extraction, forensic-sidecar, OCR, EFTA research, and validation-report material already has canonical destinations. Do not copy those 7,094 files again. The recorded Batch P maps show source/destination Git object identity, but the raw SHA-256 discrepancy means the original source-byte identity is not yet independently established.

The correct next step is to rehash the current raw Git blobs, compare them with the original D-drive files or another trusted byte-identical source, and retain any mismatched versions separately. In parallel, complete the 528-row remainder and connect verified records to case-level navigation and source/document registers.

## Limitations

- The manifest comparison validates source/destination Git blob ID equality and equality of the recorded SHA-256 fields. The separate raw-byte spot-check found a mismatch in all four sampled files; full 7,094-file raw SHA-256 verification remains outstanding.
- The audit does not independently re-hash external D-drive files.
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
