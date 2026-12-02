# Phase 21 Next Actions

## Priority 1 - Approval-Gated Recovery

1. Ask a trusted adult to decide whether a lawful NLA reading-room, Copies Direct, Westlaw onsite, SCV/PROV, or SDNY/FRC pathway is appropriate. Do not submit anything from Phase 21 without that approval.
2. If approved, start with the least sensitive and most discriminating route: confirm whether NLA can identify the bound `[1995] 1 VR` volume and whether a page-limited reproduction is available.
3. If approved, use `VPRS 18582/C5/178`, `S CI 1994 04660`, and PID `ACA29A0F-1127-11F1-8856-01FFF508396A` exactly; do not describe the physical volume as the judgment until contents are verified.
4. If approved, use SDNY docket `93 Cr Misc 1 (VLB)` to seek a finding-aid or docket index before asking about the 400-page package.

## Priority 2 - Identifier Research Without Contact

1. Continue public research for Operation Forest series and file identifiers using agency, period, court, and event terms rather than the exact phrase alone.
2. Compare the local Kibby PDF extraction and source note line by line for caption, dates, parties, holdings, and limitations; preserve the PDF as the primary local capture.
3. Search the local S011 extraction for every occurrence of `Kibby`, `statement`, `perjury`, `taskforce`, `Operation Forest`, and agency names, then cite page numbers without treating testimony as the underlying records.
4. Keep the 1995 target, the 10 February 1994 Farrow entry, and the PROV court-file lead as separate identifiers.

## Priority 3 - QA and Closure

1. Generate the final Phase 21 SHA-256 manifest after all files are stable.
2. Compare every pre-existing file against `data/phase20/PHASE20_BASELINE_FILE_HASHES.csv` and record zero missing or changed files.
3. Validate every CSV for equal column counts, quoted fields, stable IDs, and evidence-class values.
4. Run a targeted secret scan over new Phase 21 text and CSV files.
5. Mark Phase 21 complete only if the source-integrity audit, baseline comparison, and completion matrix agree.
