# Phase 23 Starting State

Date: 2026-11-17

## Freeze measurement

- Project root: `C:\Users\PlayNexus\investigations\lake-eildon-the-family\`
- Files before Phase 23 creation: `1,292`
- Bytes before Phase 23 creation: `331,219,121`
- Phase 23 directory existed before the freeze: `False`
- Root-level Downloads candidates with extensions `.pdf`, `.rtf`, `.xlsx`, `.html` or `.txt`: `67`
- Protected Phase 20 baseline: `1,229` rows in `data/phase20/PHASE20_BASELINE_FILE_HASHES.csv`
- Phase 21 reference: `phase21/PHASE21_HASH_MANIFEST.csv`
- Phase 22 reference: `phase22/PHASE22_HASH_MANIFEST.csv`

## Scope decision

The 67 root-level extension candidates are a discovery pool, not 67 investigation sources. Phase 23 records the selected legal, probate, spreadsheet, citation and Lake Eildon dashboard material in `PHASE23_DOWNLOADS_AUDIT.csv`. Unrelated Downloads assets remain untouched and are excluded from evidentiary integration.

## Safety and preservation

- No prior phase or source file was changed.
- No Download file was renamed, deleted, overwritten or rewritten.
- Hashes are local integrity measurements only.
- No external route, custodian, court, archive, company or person was contacted.
- Claims involving children, survivors, living relatives, addresses, health information or personal identifiers are not expanded by this phase.

## Known tool boundary at freeze

- `pdftotext`, `pdfinfo` and `mutool` were not available through the checked command path.
- `openpyxl` was unavailable with `ModuleNotFoundError: No module named 'openpyxl'`; XLSX files were inspected as ZIP/XML packages instead.
- The local PDF reader can parse selected PDFs, including the 21-page `t0148.pdf`. S017 remains image-only and requires visual scan verification before quoting.
- RTF reads expose raw RTF markup; no RTF proposition is upgraded solely from its filename or header.
