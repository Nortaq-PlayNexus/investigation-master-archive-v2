# Installation and Usage (Phase 16A)

## Environment (audited)
- Windows 11, Python 3.12.10. Core deps present: Pillow, OpenCV, NumPy, PyMuPDF, pdfplumber, pypdf, pytesseract (wrapper only), torch (CUDA available).
- Missing for full OCR/HTR: `tesseract` binary + language packs, EasyOCR/PaddleOCR, ocrmypdf/poppler/qpdf/exiftool/ImageMagick, Ollama/vision models. **Do not install without explicit approval.**

## Optional manual installation (approval required)
1. Tesseract OCR: install Windows build, add to PATH, install `eng` (and required) traineddata; verify `tesseract --version` and `pytesseract`.
2. Optional engines: `pip install easyocr` and/or `paddleocr` (evaluate size/GPU fit for GTX 1080 8GB).
3. Optional UI: `pip install PySide6`.
4. Optional PDF tools: poppler/ocrmypdf/qpdf/exiftool per vendor instructions.

## Usage
From PowerShell:
```powershell
# Tool CLI (sets PYTHONPATH)
.\tools\visual_evidence\run_visual_cli.ps1 inspect-pdf "sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf"
.\tools\visual_evidence\run_visual_cli.ps1 render-page "<pdf>" 1 "data\phase16a\s017\renders" --dpi 200
.\tools\visual_evidence\run_visual_cli.ps1 extract-text "<pdf>" 1
.\tools\visual_evidence\run_visual_cli.ps1 run-ocr "<image.png>" --lang eng
.\tools\visual_evidence\run_visual_cli.ps1 compare-ocr "<image.png>"
.\tools\visual_evidence\run_visual_cli.ps1 dispatch inspect_pdf "{\"pdf_path\":\"...\"}"
# S017 validation run
.\tools\visual_evidence\run_s017.ps1
```

## Outputs
- Reports: `reports/phase16a/*`
- Data/derivatives/DB/exports: `data/phase16a/*`
- Source code: `tools/visual_evidence/*`

## Historical evidence workflows (ready to process when recovered/available)
- US extradition package (~400 pages, 9 July 1993): ingest/render/OCR/region/exhibit indexing once recovered (not recovered).
- Operation Forest/Kibby ~365pp handwritten: handwriting uncertainty workflow + human verification required.
- Probate/property/PoA/dispatch maps: region detection, table/signature candidates, comparison; no ownership/authorship/forgery conclusions from automation alone.

## Safety/integrity
- Never modify originals or prior phases. Do not claim visual verification or verified transcription from machine output. Record human verification separately.
