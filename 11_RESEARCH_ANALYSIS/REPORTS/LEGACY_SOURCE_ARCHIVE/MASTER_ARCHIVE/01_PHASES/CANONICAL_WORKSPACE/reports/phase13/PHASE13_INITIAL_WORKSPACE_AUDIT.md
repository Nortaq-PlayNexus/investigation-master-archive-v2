# PHASE13_INITIAL_WORKSPACE_AUDIT

Date: 2026-11-16
Project: `C:\Users\PlayNexus\investigations\lake-eildon-the-family\`
Phase: 13 (Document Verification & Independent Corroboration) — workspace audit/bootstrap

## Inputs inspected (read/reviewed)
- `reports\phase12\*` (10 files): executive summary, QA, delta, S017 anomaly/identity/dispatch/attorney/property/UK/duplicate reports.
- `data\phase12\*` (11 files): manifests, hashes, claim/provenance/contradiction/lead/request/dependency registers, UK dispatch matrix.
- `sources\` (117 files total), `sources\originals\` (18), `sources\extracted_text\` (83) including `S017_page_images\` (57 JPGs) and S017 text aids.
- `reports\phase11\affidavit_recovery\` (10), `reports\phase10\` (21), `reports\phase9\` (42).
- Phase 11 baseline: `reports\phase11\omnisearch\PROTECTED_BASELINE_INVENTORY.csv` (206 rows).

## Integrity comparison (protected-file baseline)
- Baseline file: `reports\phase11\omnisearch\PROTECTED_BASELINE_INVENTORY.csv` (fields: Path, Bytes, LastWrite, SHA256, Category).
- Comparison scope: 206 baseline rows resolved relative to project root and re-hashed (SHA-256) on 2026-11-16.
- Result: **206 MATCH, 0 MISMATCH, 0 MISSING**. See `data\phase13\PHASE13_INPUT_INTEGRITY.csv`.
- Limitation: this confirms integrity only for entries present in that baseline; it is **not** a universal proof that no other files outside baseline scope changed. Baseline was available and parseable; comparison completed within stated scope.

## S017 source inventory (key)
| Item | Relative path | Type | Pages/units | SHA-256 | Visual status |
|---|---|---|---|---|---|
| Probate scan part 1 | sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf | original scan PDF | 25 pages | 27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830 | NOT VISUALLY INSPECTED |
| Probate scan part 2 | sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf | original scan PDF | 25 pages | 85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB | NOT VISUALLY INSPECTED |
| Probate scan part 3 | sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf | original scan PDF | 7 pages | 70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9 | NOT VISUALLY INSPECTED |
| Derived page images | sources/extracted_text/S017_page_images/G01_P1_p01.jpg–G57_P3_p07.jpg | derivative JPGs | 57 images | see `data\phase12\s017_page_image_hashes.csv` / `reports\phase13\PHASE13_INPUT_INTEGRITY.csv` | NOT VISUALLY INSPECTED |
| Complete archive text | sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt | OCR/transcription aid | n/a | see input integrity register | TEXT ONLY (not visual proof) |
| Research notes / RAW OCR | sources/extracted_text/PROV_9BF05092_Research_Notes.txt; PROV_9BF05092_RAW_OCR.txt | extracted text aids | n/a | see input integrity register | TEXT ONLY |

## Environment/tooling audit
- Available: Python 3.12.10, pip, `Pillow`, `pypdf`, `cv2`/OpenCV, `numpy`, `PyMuPDF`, `pdfplumber`, `pytesseract` (Python package).
- Not available/usable: `tesseract` binary, `ocrmypdf`, `exiftool`, `poppler`/`pdftoppm`, `qpdf`, Transkribus, authenticated court/archive/subscription DB access, and in-session human/vision-capable scan inspection.
- Processing performed on copies/derivatives only: thumbnails in `data\phase13\s017_thumbnails\` and contact sheets in `data\phase13\s017_contact_sheets\` generated from existing S017 page images; originals not modified.

## Unresolved verification requirements (summary)
- Visual inspection of all requested S017 page groups (G01, G08–12, G17–21, G26, G32–37, G44–51, G53): dates, names/spellings, handwriting, signatures/initials, strike-throughs, stamps/seals, page numbering, annexures, certification, boundaries, duplicates, image-vs-OCR discrepancies.
- Independent primary corroboration for William probate/death chronology, PoA terms/custody, UK 2012 dispatch/receipt/return, 2019 inventory form semantics, and 1993 extradition package components/custody.
- Authoritative retrieval of `[1995] 1 VR 129`, `R v Catanzariti [1995] SASC 5298`, and confirmation of treatment/citations.
- All external requests remain draft-only; NAA sent, PROV148202 submitted 16 Nov 2026, SDNY draft not posted (do not duplicate).

## Phase 13 audit outputs
- `reports\phase13\PHASE13_INPUT_INTEGRITY.csv` (70 relevant source records inventoried)
- `data\phase13\PHASE13_INPUT_INTEGRITY.csv` (206-row baseline hash comparison)
- `data\phase13\PHASE13_UNRESOLVED_LEAD_REGISTER.csv` (15 leads)
- `data\phase13\s017_thumbnails\` and `data\phase13\s017_contact_sheets\` (handoff/inspection aids)
