# Anne ZIP — repository reconciliation

**Input archive:** `anne.zip`  
**Archive SHA-256:** `34431185c7e2f4ad24057c83d41b2988b6027f8e588217d239ce90be2091dcb5`  
**Archive inventory:** 39 entries; 16,587,595 uncompressed bytes.  
**Per-entry SHA-256:** 39/39 calculated.  
**Duplicate SHA-256 groups:** 0.  
**Repository:** `Nortaq-PlayNexus/investigation-master-archive-v2`  
**Repository tree inspected:** 14,217 blobs; recursive listing not truncated.  
**Base revision inspected:** `053afc9bdcb5f5e6740068053d4f5541f4a442f8`

## Scope and limitations

This is a filename/path-level reconciliation, not a full content-equivalence audit. The archive entries were inventoried by filename, byte count, SHA-256 and basic PDF signature/EOF checks. Their substantive contents were not extracted or reviewed in this reconciliation. Repository matching used the recursive tree and known extradition-related paths; semantic duplicates may exist under different names.

## Findings

- **Hamilton-Byrne, 831 F. Supp. 287:** related repository material exists: a 5,380-byte Leagle HTML capture, zero-byte CourtListener HTML placeholders, two 130-byte external-download pointer files, and a user-supplied transcription. Earlier review also identified Git LFS pointer records for PDF attachments. No intact complete PDF counterpart was confirmed.
- **Leitner, 627 F. Supp. 739:** no standalone judgment identified by filename. The ZIP includes a Federal Supplement volume capture and search-result captures; the volume must not be assumed to contain the judgment without inspection.
- **Leitner, 784 F.2d 159:** no standalone comparator document identified by filename in the repository tree.
- **Leon, Borodin, Mapp and Wright:** no standalone matching case documents identified by filename.
- **Treaty/protocol:** related repository analysis exists. One protocol PDF path is only 131 bytes, so it is a pointer/placeholder rather than a verified complete PDF.
- **NARA/PROV:** related record-group registers and a NARA portal capture already exist; new snapshots require content-level comparison.
- **Existing research:** phase 8/9/15/18 extradition analysis, docket research, recovery reports and exhibit registers already exist. Avoid creating duplicate broad reports.

## Disposition

1. Preserve the received ZIP unchanged; its SHA-256 is recorded above.
2. Use the companion CSV as the per-entry inventory and sidecar.
3. Keep the `.crdownload` entry classified as an unfinished browser download, not a verified source.
4. Do not infer that PDF header/EOF checks establish completeness, authenticity, accuracy or substantive suitability.
5. Full judicial-text files are listed as HOLD in the manifest; this repository update adds metadata only, not those full texts.
6. Statute, policy, treaty, court-portal and archival-reference captures remain candidates for a separate content-level comparison.
7. No source files were overwritten. This update is on a dedicated branch, not main.

## Existing repository records worth reconciling

- `S009_EXTRADITION_LEGAL_ANALYSIS.md`
- `US_EXTRADITION_DOCKET_RESEARCH.md`
- `SDNY_PAPER_FILE_RECOVERY_PLAN.md`
- `PACER_ACCESS_LIMITATION_ANALYSIS.md`
- `SDNY_COURT_FILE_REQUEST_DRAFT.md`
- `EXTRADITION_DOCUMENT_TIMELINE.csv`
- `EXTRADITION_PACKAGE_RECOVERY_SUMMARY.md`
- `HB-DK-001` through `HB-DK-004`
- `SDNY-01` through `SDNY-03`

**Legal-analysis correction to track:** section 18 U.S.C. §3184 concerns extradition proceedings; it should not be treated as the complete source of extradition-bail authority. Keep extradition authority, bail authority, review mechanism and review standard analytically distinct.

## Companion inventory

See `ANNE_ZIP_ADDITION_MANIFEST.csv` for the 39 archive entries, sizes, SHA-256 values, broad categories and conservative dispositions.
