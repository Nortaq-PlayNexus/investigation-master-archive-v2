# Phase 26 Validation Report

Date: 2026-11-17

## Structural validation

- Phase 26 is isolated in `phase26/` and was created additively.
- All substantive Phase 26 CSVs parse under strict `TextFieldParser` validation and PowerShell `Import-Csv`.
- Identifier columns are unique and nonblank within each Phase 26 register.
- Evidence classifications use the approved labels.
- Required Phase 26 outputs are present, including all nine requested deliverable categories and machine-readable graph files.
- The DOT graph contains solid and dashed edges and a legend.

## Evidence-boundary validation

- *Creese* settlement approval remains separate from merits findings.
- S014 Olinda titles remain separate from S016 Volume 4668 Folio 495 and Phase 24/25 Volume 10702 Folio 115.
- S017 OCR and research notes remain marked pending visual verification.
- The 2012 Howie asset letter remains separate from the 2019 probate inventory and Bill's estate figures.
- No alias, property, financial, fire, arson, police-failure or concealment conclusion was created from a name/address/amount match.
- AustLII pages returned HTTP 403 and supplied no imported evidence; separate official Victorian archive copies of Helmer, Spear, VSC 299 and VSC 61 were later accessed and logged in Phase 32.

## Integrity validation

- Phase 21 manifest: pass, 27 files.
- Phase 22 manifest: pass, 15 files.
- Phase 23 manifest: pass, 13 files.
- Phase 24 manifest: pass, 12 files.
- Phase 25 manifest: pass, 20 files.
- Phase 26 manifest: pass after final file creation; entries exclude the manifest itself.

## Limitations

- The underlying Mills Oakley affidavits, discovery schedules, FOI records, asset/alias work product and executed settlement agreement are not local.
- Certified title, bank, sale, estate-account and company/trust records are not local.
- The Helmer and Spear judgments and two VSC Tecoma judgments are now available from the official archive, but the Helmer court file, Cypra records, Operation Forest, extradition, Helco, VCAT/VSCA/Federal Tecoma decisions and underlying title records remain missing or inaccessible.
- No external request, private contact, payment, login or access-control bypass was made.
