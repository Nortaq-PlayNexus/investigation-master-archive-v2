# PHASE 35 VALIDATION REPORT

Date: 2026-11-17

## Package checks

- All PHASE_35 CSV files were parsed with `Microsoft.VisualBasic.FileIO.TextFieldParser`, comma delimiters and quoted fields enabled.
- All PHASE_35 files were checked for ASCII-only bytes.
- Every manifest entry was checked relative to PHASE_35 and against its SHA-256 hash after the final file set was written.
- First-column identifiers were checked for duplicates within each register.
- PHASE_35 source references were checked against the combined P35-S001 through P35-S028 source registers.
- `07_ORGANISATIONAL_RECONSTRUCTION\network.graphml` was parsed as XML.

## Final package results

- 51 PHASE_35 files are present: 28 CSV files, 22 Markdown files and 1 GraphML file.
- All 28 PHASE_35 CSV files parsed with consistent field counts and no parser errors.
- All 51 files passed the ASCII-only check.
- No duplicate first-column register identifiers were found.
- No unknown P35 source references were found.
- GraphML XML parsing passed.
- The final manifest contains 50 entries, excluding the manifest itself; all paths exist with matching SHA-256 hashes.
- The Phase 36 public official findings and register were included in this validation pass.

## Inherited prior-phase changes

- The current session did not repair prior malformed CSVs.
- Inherited PHASE_32 Newhaven and related Phase 19 changes remain in place and are not represented as PHASE_35 evidence.
- The PHASE_32 manifest remains stale for four entries and omits `PHASE_32\04_NEWHAVEN\prov_catalogue_search.md`.
- The Phase 19 output hash register remains a separate inherited register; its 30 listed outputs were checked in the prior checkpoint.

## Archive-wide audit result

- 465 pre-PHASE_35 CSV files were scanned with `Microsoft.VisualBasic.FileIO.TextFieldParser`.
- 86 field-count defects were found across 35 files.
- 3 parser failures were found and recorded separately.
- The 89 cases are preserved in `01_AUDIT\archive_csv_defects.csv`.
- No prior CSV was repaired, normalized or imported.

## Evidence result

- Official Victorian judgment and catalogue routes remain route confirmations or metadata, not new merits evidence.
- Source-family counts preserve one independent lineage per canonical source family.
- PHASE_35 adds reconstruction, alternatives, record gaps and a typed hypothesis graph; it adds no new title record, court-file record, identity bridge, patient record or financial record.
- The package does not establish a coordinated scheme, hidden assets, fraud, police omission, identity fraud or diverted proceeds.
