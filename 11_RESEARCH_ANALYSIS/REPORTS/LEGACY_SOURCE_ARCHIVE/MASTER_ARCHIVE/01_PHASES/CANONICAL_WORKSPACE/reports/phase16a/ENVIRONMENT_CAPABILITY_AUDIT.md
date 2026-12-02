# Phase 16A Environment Capability Audit

**Date:** 2026-11-16  
**Scope:** Read-only checks in Windows workspace environment. No software installed/downloaded; no global config modified.

## System
- Python: 3.12.10 (tags/v3.12.10, MSC v.1943 64 bit)
- Platform: Windows-11-10.0.26300-SP0
- GPU: `torch 2.14.1+cu126` installed, `cuda_available=True` (hardware constraint noted: GTX 1080 8GB VRAM; do not assume large/modern vision models run efficiently)

## Python packages
| Capability | Status | Version/Notes |
|---|---|---|
| Pillow (PIL) | Installed and working (import/render verified in-session) | 13.0.0 |
| OpenCV (cv2) | Installed and working (import/read/write ops available) | 5.0.0 |
| NumPy | Installed and working | 2.5.4 |
| PyMuPDF (`fitz`/pymupdf) | Installed and working (inspect/render verified; FutureWarning: prefer `pymupdf` import) | fitz bindings 2.1 / MuPDF lib reported in runtime |
| pdfplumber | Installed but unverified in full workflow | 0.11.10 |
| pypdf | Installed but unverified in full workflow | 7.1.0 |
| pytesseract | Installed but **not usable for OCR** (Python wrapper present; tesseract binary missing) | 0.3.13 |
| easyocr | Missing | not installed |
| paddleocr | Missing | not installed |

## External binaries / tools
| Tool | Status | Notes |
|---|---|---|
| tesseract | Missing | required for pytesseract OCR execution; manual install + language packs needed (approval required) |
| ocrmypdf | Missing | optional searchable-PDF OCR pipeline |
| exiftool | Missing | optional metadata extraction |
| poppler (pdftoppm/pdfinfo) | Missing | optional PDF utilities |
| qpdf | Missing | optional PDF repair/encryption inspection |
| ImageMagick (magick) | Missing | optional image processing |
| ollama | Missing | optional local model/vision adapter host |

## OpenCode/MCP integrations
- Existing visual-evidence MCP/tool integration in installed OpenCode: **not detected/verified** in this session (read-only workspace inspection). Phase 16A implements a local Python tool bridge (`tools/visual_evidence/visual_evidence/tool_bridge.py`) returning structured JSON/Markdown-interpretable results for text-only agents.

## Existing pipelines/artifacts relevant
- Phase 14 S017 rendered derivatives exist: `data/phase14/s017_rendered/` (27 files) — preserved, not modified.
- S017 extracted page images exist: `sources/extracted_text/S017_page_images/` (57 files) — preserved.
- S017 originals present and hash-verified in-session (3 PDFs, 57 pages).

## Suitability / constraints
- **Image-only scanned PDFs (S017):** can be inventoried and rendered via PyMuPDF; embedded text extraction returns none expected; OCR **blocked** without tesseract binary/EasyOCR/PaddleOCR.
- **Handwriting recognition:** no verified handwriting OCR/HTR engine installed; subsystem must produce uncertainty-bounded heuristic observations only, require human review.
- **Vision model adapter:** no local Ollama/vision model configured; external APIs not configured and must not require keys or be activated without approval. Text-only agents receive OCR/metadata/region/uncertainty outputs, not native vision.
- **GPU:** CUDA available but GTX 1080 8GB limits modern multimodal models; prefer CPU/local classical tools.

## Classification summary
- **Installed and working:** Python 3.12.10, Pillow, OpenCV, NumPy, PyMuPDF rendering/inspection, torch+CUDA runtime present.
- **Installed but unverified/partially usable:** pdfplumber, pypdf (import ok), pytesseract (wrapper only).
- **Missing:** tesseract binary/language packs, EasyOCR, PaddleOCR, ocrmypdf, exiftool, poppler, qpdf, ImageMagick, ollama, verified HTR/vision models.
- **Requires external model/API or manual installation (approval required):** any OCR binary/engine install, HTR/vision models, external vision APIs.
- **Not suitable without care:** large vision models on 8GB GTX 1080.
