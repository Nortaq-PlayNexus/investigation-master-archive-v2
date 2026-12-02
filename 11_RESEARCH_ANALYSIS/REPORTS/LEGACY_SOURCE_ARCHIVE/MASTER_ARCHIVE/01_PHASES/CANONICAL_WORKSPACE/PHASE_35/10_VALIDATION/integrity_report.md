# PHASE 35 INTEGRITY REPORT

Date: 2026-11-17

## Scope

This report covers the additive PHASE_35 package. It does not certify the prior archive as semantically correct. Prior malformed CSVs remain isolated in `01_AUDIT/archive_csv_defects.csv`.

## Inherited workspace changes

The following PHASE_32 and Phase 19 changes were already present when this package was continued by the current session: the Newhaven catalogue search, Newhaven missing-record notes, Newhaven trustee register, Newhaven property chronology, and corresponding Phase 19 search or report updates. They were not reverted. They are not treated as PHASE_35-created evidence.

The PHASE_32 manifest is stale for four existing entries and does not list `PHASE_32/04_NEWHAVEN/prov_catalogue_search.md`. The Phase 19 output hash register remains a separate inherited register and is not replaced by this report.

## Validation state

- 51 package files are present: 28 CSV files, 22 Markdown files and 1 GraphML file.
- All CSVs parse with consistent field counts; no parser errors or duplicate register IDs were found, including the Phase 36 public official register.
- All files are ASCII-only and all P35 source references resolve to the combined source registers.
- GraphML XML parsing passed.
- The final manifest contains 50 non-manifest entries with matching hashes.

The detailed results are in `PHASE_35_VALIDATION_REPORT.md`.

## Interpretation rule

A passing structural check confirms file shape or hash equality only. It does not confirm the truth of a claim, the completeness of a source, or the legal meaning of a record.
