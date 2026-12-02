# PHASE13_HASH_AND_INTEGRITY_REPORT

Date: 2026-11-16

## Protected baseline comparison
- Baseline: `reports\phase11\omnisearch\PROTECTED_BASELINE_INVENTORY.csv` (206 rows; fields Path, Bytes, LastWrite, SHA256, Category)
- Comparison performed: 2026-11-16, SHA-256 recomputed for each baseline-relative path resolved under project root.
- Result: **206 MATCH / 0 MISMATCH / 0 MISSING**.
- Detail file: `data\phase13\PHASE13_INPUT_INTEGRITY.csv`.
- Scope/limitation: Confirms integrity only for listed baseline entries. Not a universal proof that files outside baseline scope are unchanged. Baseline was available and parseable.

## S017 source hashes/pages (verified this phase)
| File | Pages | SHA-256 |
|---|---|---|
| sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf | 25 | 27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830 |
| sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf | 25 | 85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB |
| sources/originals/PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf | 7 | 70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9 |

S017 derived page images (57): hashes recorded in prior/project manifests including `data\phase12\s017_page_image_hashes.csv` and inventoried in `reports\phase13\PHASE13_INPUT_INTEGRITY.csv`; no source image modifications performed.

## Derivative processing (copies/derivatives only)
- Created: `data\phase13\s017_thumbnails\` (57 JPG thumbnails) and `data\phase13\s017_contact_sheets\` (7 contact sheets for requested groups) generated from existing S017 page images for handoff/inspection. Originals and prior phase outputs not modified.
- PDF text-layer check (PyMuPDF): 0 pages with embedded text in all three S017 PDFs (image-only scans).

## CSV validation
PowerShell `Import-Csv` parse check succeeded for Phase 13 CSVs in `reports\phase13`, `data\phase13`, and `reports\phase13\agents\agent_01..10` (see QA report).

## Tooling recorded
Python 3.12.10; available libs included Pillow, pypdf, OpenCV, numpy, PyMuPDF, pdfplumber, pytesseract (package). Missing/unavailable for OCR/forensics workflow: Tesseract binary, OCRmyPDF, ExifTool, Poppler/qpdf, Transkribus, authenticated access tools/credentials.
