# Phase 23 Validation Report

Date: 2026-11-17

## Validation state

Final local validation completed after the Phase 23 hash manifest was generated.

## Results

- All six Phase 23 CSV files parsed successfully with equal field counts on every data row.
- Protected Phase 20 baseline: `1,229` rows, `0` missing, `0` changed.
- Phase 21 manifest: `27` rows, `0` missing, `0` changed.
- Phase 22 manifest: `15` rows, `0` missing, `0` changed.
- Phase 23 manifest: `13` deliverable rows across `14` Phase 23 files; the manifest excludes itself and every listed hash matches.
- The Downloads audit contains `32` selected rows; each recorded hash matches the current root-level Downloads file.
- The spreadsheet register contains `27` rows and matches all `27` root-level XLSX files and hashes.
- Five duplicate hash groups were recorded in the selected Downloads audit: Kibby T0148, RTF `153`/`T0153`, Lake Eildon dashboards, Terror Fibercraft intake, and behavioural-study reports.
- No targeted credential, token or private-key patterns were found in Phase 23 files.

The intended checks were:

- Parse every Phase 23 CSV and require equal field counts for every data row.
- Compare all paths listed in the protected Phase 20, Phase 21 and Phase 22 manifests.
- Confirm the Phase 23 manifest excludes itself.
- Confirm duplicate groups recorded in the Downloads audit have matching hashes.
- Confirm the 27 spreadsheet register rows match the 27 root-level XLSX files inspected.
- Confirm no Phase 1-22 file is edited by the Phase 23 process.
- Review for credentials, tokens, private keys or unnecessary sensitive personal data.

## Known expected limitations

- S017 scan-level visual verification is incomplete.
- Non-matching PDF variants have not been page-compared.
- RTF body extraction and caption reconciliation remain incomplete.
- Catalogue exports remain bibliographic metadata rather than recovered works.
