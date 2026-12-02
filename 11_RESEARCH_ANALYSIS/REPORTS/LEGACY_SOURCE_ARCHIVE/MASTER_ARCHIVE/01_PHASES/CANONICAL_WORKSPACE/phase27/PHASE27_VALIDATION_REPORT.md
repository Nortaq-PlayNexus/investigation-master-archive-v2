# Phase 27 Validation Report

Date: 2026-11-17

## Structural validation

- Phase 27 is isolated in `phase27/` and was created additively.
- All nine Phase 27 CSV registers and the three updated canonical CSVs parse
  under strict `Microsoft.VisualBasic.FileIO.TextFieldParser` validation.
- CSV field counts match their headers, including quoted comma-containing
  fields in the acquisition, property, financial and cross-reference files.
- Identifier columns are unique and nonblank in every checked register.
- All required Phase 27 deliverables are present; the hash manifest was
  generated after this report was finalized and excludes itself.
- Evidence-classification values in the Phase 27 source, visual, property,
  financial, identity and contradiction registers use the approved labels.

## Canonical index validation

- `data/primary_document_requests.csv` now contains unique request IDs through
  `PDR026`; the four new rows are source-linked to Phase 27 records.
- `data/phase5_property_records.csv` now contains unique record IDs through
  `PR007`; the three new rows distinguish testamentary, correspondence and
  inventory evidence.
- `data/claim_source_crossref.csv` now contains unique claim IDs through
  `CL030`; new claims are source-attributed and preserve limitations.
- No prior canonical row was rewritten or deleted.

## Evidence-boundary validation

- The S014 settlement remains separate from merits findings.
- S014 Olinda titles remain separate from S016 Volume 4668 Folio 495 and
  Phase 24/25 Volume 10702 Folio 115.
- S017 visual rows support visible copy contents only; the copy-probate limit
  and missing originals remain explicit.
- The 2012 Howie correspondence remains separate from the 2019 inventory, and
  the `$216,610.01` arithmetic difference is not treated as missing money.
- Helco court findings are separated from party submissions and the RTF's
  unverified official provenance.
- Michael, John Helmer and John Howie name forms remain unresolved hypotheses;
  no name-only identity merge was created.
- Unavailable police, court, title, bank, estate and Helco records are not
  treated as negative evidence.
- No private contact, restricted request, payment, login or access-control
  bypass was made.

## Integrity validation

- Phase 21 manifest: pass, 27 files, per prior validation.
- Phase 22 manifest: pass, 15 files, per prior validation.
- Phase 23 manifest: pass, 13 files, per prior validation.
- Phase 24 manifest: pass, 12 files, per prior validation.
- Phase 25 manifest: pass, 20 files, per prior validation.
- Phase 26 manifest: pass after Phase 27 creation; all 17 listed prior files
  matched their stored SHA-256 values.
- S017 source PDFs matched the hashes recorded in `P27-LOCAL-001`.
- The local Helco RTF matched the SHA-256 recorded in `P27-LOCAL-002`:
  `6F5873C88D39C301E6B875C48FF8EAF7C9E2512CE0EF15B518CFB5B2D7872A9F`.

## Retrieval limitations

- Official VCAT exact searches returned no Helco result.
- Exact Federal Court searches for Blue Cube, Gehlert and FCA 1193 returned no
  result.
- Supreme Court guidance was available, but target Tecoma judgments were not
  imported; previously attempted AustLII requests returned HTTP 403.
- A failed public route is recorded as a retrieval result only and does not
  establish that a judgment or file is nonexistent.

## Residual gaps

The Tobin affidavits, JPT-16, discovery/FOI schedules, certified titles,
estate accounts, bank records, Operation Forest index, Helmer/Cypra records,
official Helco copy and exhibits T112-T128 remain unavailable. Phase 27 is
complete as an additive audit package with unresolved acquisition gaps.
