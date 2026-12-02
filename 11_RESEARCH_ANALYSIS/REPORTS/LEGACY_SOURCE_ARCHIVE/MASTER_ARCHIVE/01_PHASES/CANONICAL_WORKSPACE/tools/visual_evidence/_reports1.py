import os, json, datetime
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
r16=os.path.join(base,'reports','phase16a')
d16=os.path.join(base,'data','phase16a')
os.makedirs(r16, exist_ok=True); os.makedirs(d16, exist_ok=True)

def w(name,content):
    with open(os.path.join(r16,name),'w',encoding='utf-8') as f: f.write(content)

w('ENVIRONMENT_CAPABILITY_AUDIT.md', r'''# Phase 16A Environment Capability Audit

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
''')

w('VISUAL_SUBSYSTEM_ARCHITECTURE.md', r'''# Visual Evidence Analysis Subsystem Architecture (Phase 16A)

## Design principle
Separate AI reasoning/orchestration from external visual processing. A text-only agent requests tool operations and receives structured, provenance-tracked, uncertainty-bounded results. **This does not make the model visually capable.**

## Modules (`tools/visual_evidence/visual_evidence/`)
- `provenance.py`: SHA-256 hashing, timestamps, environment capture, JSON IO.
- `db.py`: SQLite schema and CSV exports (`sources, documents, pages, image_derivatives, OCR_runs, OCR_results, visual_regions, handwriting_transcriptions, visual_observations, document_comparisons, processing_events, human_verifications, uncertainty_flags, agent_requests, tool_execution_logs`).
- `preprocess.py`: OpenCV/Pillow derivatives (grayscale/contrast/denoise/threshold/upscale/deskew) with parent/operation/params/hash records; originals untouched.
- `pipeline.py`: PDF inspection, page rendering (PyMuPDF), embedded text extraction, heuristic region detection, OCR dispatch/comparison, contact sheets, image comparison (absdiff + aHash distance).
- `engines/`: adapter interface + `tesseract_engine.py` (requires binary), `easyocr_engine.py`, `paddle_engine.py` (optional deps). Engines return structured status/confidence/word coords/warnings; unavailable engines do not fabricate output.
- `tool_bridge.py`: stable tool API returning JSON envelopes for agents (`inspect_pdf`, `render_pdf_page`, `extract_page_text`, `run_ocr`, `compare_ocr_engines`, `enhance_document_image`, `detect_document_regions`, `extract_tables`, `inspect_handwriting`, `compare_document_images`, `generate_contact_sheet`, `get_page_metadata`, `get_evidence_provenance`, `export_visual_analysis_report`, `dispatch`).
- `s017_runner.py`: S017 hash verification, inventory, render, OCR-attempt, heuristic region/uncertainty register, contact sheets, DB/CSV exports.
- `cli.py`: CLI for tool calls and S017 run.

## Data flow
1. **Ingest:** verify original hash/path/metadata; never modify original.
2. **Render/derive:** create page/derivative images with provenance (parent hash, op, params, tool version).
3. **Analyze:** extract embedded text, run available OCR engines independently, detect heuristic regions, compare images when requested.
4. **Record:** store observations/results/uncertainty in SQLite and CSV/JSON reports; flag human review.
5. **Return:** structured response to agent with source/page refs, confidence/uncertainty, warnings, original/derivative refs.

## Vision adapter strategy
- Native model vision: not assumed.
- External local vision model (Ollama): **not available**; adapter hook possible but no model configured/downloaded.
- External API vision: **not configured**, no keys, not activated.
- Fallback (current): OCR-derived text (if available), metadata, rendered derivatives, heuristic regions, and explicit uncertainty.

## Evidence boundaries
- OCR output ≠ verified transcription.
- Heuristic region labels (stamp/signature/table/handwriting-like) ≠ confirmed document features or authorship.
- Image diff/hash distance ≠ proof of alteration/fraud.
- Rendered/OCR-processed ≠ visually inspected/verified by human.
''')

print('wrote core reports part')
