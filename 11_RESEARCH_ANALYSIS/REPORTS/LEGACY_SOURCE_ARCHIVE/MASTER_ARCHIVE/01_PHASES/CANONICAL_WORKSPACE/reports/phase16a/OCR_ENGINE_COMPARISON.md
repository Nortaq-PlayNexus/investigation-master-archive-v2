# OCR Engine Comparison (Phase 16A)

**Date:** 2026-11-16  
**Scope:** Environment/readiness comparison and in-session execution results. No software installed.

| Engine | Package/module | Binary/runtime | Status in-session | Confidence/coords | Notes |
|---|---|---|---|---|---|
| Tesseract | `pytesseract 0.3.13` (wrapper present) | `tesseract` binary **missing** | **Unavailable / not executed** | word-level conf/boxes supported by engine when available | Adapter returns structured unavailable result; no fabricated text. Requires manual install of Tesseract + language packs (approval required). |
| EasyOCR | not installed | n/a | **Missing** | line/word boxes+conf when available | Optional; may be heavy for GTX 1080 8GB in some configs; not installed. |
| PaddleOCR | not installed | n/a | **Missing** | line boxes+conf when available | Optional; not installed. |

## S017 execution
- S017 PDFs are image-only scans (57 pages). Embedded text layer not available as primary content.
- Full 57-page OCR comparison **not completed** because no executable OCR engine was available. Initial runner pass (interrupted/timeout, manually stopped) produced 1 OCR-attempt JSON showing engine-unavailable results for 1 rendered page; no text extracted.
- `compare_ocr_engines` tool implemented: runs available engines independently, reports distinct outputs and does not silently merge conflicts. With <2 successful engines, comparison marked insufficient.

## Recommendation (manual, approval required)
1. Install Tesseract OCR binary + `eng` (and other needed) language packs; verify `tesseract --version`.
2. Optionally evaluate EasyOCR/PaddleOCR on sample pages, comparing accuracy/confidence/coordinates and failure modes on historical degraded scans and handwriting.
3. Always retain raw per-engine outputs and human verification; do not treat OCR as verified transcription.
