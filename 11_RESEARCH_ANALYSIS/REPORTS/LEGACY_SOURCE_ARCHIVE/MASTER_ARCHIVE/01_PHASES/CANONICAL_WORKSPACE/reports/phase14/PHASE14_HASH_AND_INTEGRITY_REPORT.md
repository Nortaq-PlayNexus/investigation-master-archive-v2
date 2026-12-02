# PHASE14_HASH_AND_INTEGRITY_REPORT

Date: 2026-11-16

## Actions
- Baseline recheck: 206/206 SHA-256 matches vs `reports\phase11\omnisearch\PROTECTED_BASELINE_INVENTORY.csv` (`data\phase14\PHASE14_BASELINE_RECHECK.csv`).
- S017 originals re-hashed and matched Phase 13 values.
- 27 S017 rendered derivatives hashed in `data\phase14\s017_render_manifest.csv`.
- Phase 14 CSVs validated with PowerShell `Import-Csv`.

## Tooling
Python 3.12.10, Pillow 13.0.0, pypdf 7.1.0, OpenCV 5.0.0, numpy 2.5.4, PyMuPDF 2.1, pdfplumber 0.11.10, pytesseract 0.3.13 (package). Unavailable: tesseract binary, ocrmypdf, exiftool, Poppler/pdfinfo/pdftoppm, qpdf, ImageMagick, vision-capable inspection.

## Limitations
Hash checks confirm checked file bytes; not historical authenticity/provenance. No OCR or visual inspection performed.
