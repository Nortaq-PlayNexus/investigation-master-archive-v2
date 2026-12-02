# Phase 20 Research Log

## Scope

- Review the official Victorian Reports captures for `[1995] 1 VR 129`.
- Separate full-judgment, stated-case, extradition-package, Operation Forest, and solicitor-identity components.
- Preserve the Phase 19 no-contact, no-duplicate, and minor-safety controls.

## Entries

### 2026-11-17 - R20-001 - Protected workspace review

- Reviewed the Phase 20 baseline, Phase 19 provenance registers, official Victorian Reports JSON captures, PROV API captures, S009, S011, and S016.
- No prior file was intentionally modified. No external request, submission, login, payment, call, or email was made.
- The new Phase 20 files are registers and analysis logs; no new primary document has been represented as recovered.

### 2026-11-17 - R20-002 - Victorian Reports classification

- The official metadata confirms `[1995] 1 VR 129`, `Re ANNE HAMILTON-BYRNE and Others`, Supreme Court of Victoria Appeal Division, Tadgell, Ormiston and Smith JJ, pages 129-149, and DOI `10.25291/VR/1995-1-VR-129`.
- The metadata reports `hasContent=true`, but also `canViewFull=false` and `canDownload=false`.
- The official view response is marked `truncated=true`. It is retained as an official excerpt, not as the complete judgment, complete reasons, orders, or stated-case papers.

### 2026-11-17 - R20-003 - PROV and Operation Forest classification

- PROV has an exact physical catalogue lead: `VPRS 18582/C5/178`, `S CI 1994 04660`, Volume 1, with PID `ACA29A0F-1127-11F1-8856-01FFF508396A`.
- The record page and API response do not provide the underlying physical volume. Catalogue access fields are not treated as acquisition or orderability confirmation.
- The exact phrase search for `Operation Forest` returned three forestry-related records: `VPRS 11563/P0001/9385`, `VPRS 11563/P0001/33869`, and `VPRS 11563/P0001/25602`. They are retained as false-positive evidence only.

### 2026-11-17 - R20-004 - Affidavit and identity classification

- S009 supports the existence and general composition of an approximately 400-page Australian submission presented on 9 July 1993, including police and solicitor affidavits and exhibits.
- S009 does not name the solicitor or reproduce the affidavit or exhibits.
- S011 and S016 support Peter Kibby as a solicitor and relevant person in separate records. They do not establish that he authored the anonymous 1993 affidavit.

### 2026-11-17 - R20-005 - Excel workbook comparison

- Reviewed 27 State Library Victoria XLSX exports from the Downloads folder without modifying the source files.
- The workbooks contain 35 catalogue data rows: 26 single-record exports and one 9-row combined export.
- Normalizing the final path component of each State Library permalink produced 16 exact record-key groups. Seven Alma records repeat across the single-record exports; eight CDI provider records repeat in `Export_All`; one Askewsholts provider record appears only in `Export_All`.
- Same-work clusters were kept separate from exact record duplicates: Cusack 2020, `Dark Enlightenment`, and Johnston and Jones publication variants.
- The exports provide bibliographic metadata only. They do not provide full text, and they do not change the Phase 20 status of the judgment, stated-case papers, Operation Forest records, or affidavits.

## Controls

- Catalogue entries, reported descriptions, testimony, and excerpts remain distinct evidence classes.
- No survivor personal-data collection was performed.
- Existing NAA, PROV, Victoria Police, and other request statuses were not duplicated.
- Any institutional inquiry, fee, login, or submission remains approval-gated and unsent.

## Open Work

- Identify the precise stated-case and court-file components, if any, through lawful public research or an approved pathway.
- Find archival series or file identifiers for Operation Forest before considering any request.
- Keep the solicitor identity unresolved until a signature block, exhibit index, or other discriminating primary record is obtained.
