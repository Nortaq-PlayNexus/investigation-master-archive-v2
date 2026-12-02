import os, json, datetime
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
r16=os.path.join(base,'reports','phase16a')
def w(name,content):
    with open(os.path.join(r16,name),'w',encoding='utf-8') as f: f.write(content)

w('S017_VISUAL_PROCESSING_REPORT.md', r'''# S017 Visual Processing Report (Phase 16A)

**Date:** 2026-11-16  
**Dataset:** S017 PROV VPRS 10084/P0002 9BF05092 (3 PDFs, 57 pages total)

## 1. Source verification (completed)
| File | Pages | Expected SHA-256 | Actual | Match | Size |
|---|---:|---|---|---|---:|
| `PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf` | 25 | `27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830` | same | **MATCH** | 8,786,316 |
| `PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf` | 25 | `85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB` | same | **MATCH** | 9,631,353 |
| `PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf` | 7 | `70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9` | same | **MATCH** | 2,783,598 |

All originals present and unchanged. Page counts verified via PyMuPDF inspection.

## 2. Inventory and existing derivatives (preserved)
- Preserved extracted page images: `sources/extracted_text/S017_page_images/` — **57 JPGs** (G01_P1_p01 … G57_P3_p07), hashed in `PAGE_BY_PAGE_INSPECTION_REGISTER.csv`.
- Phase 14 renders: `data/phase14/s017_rendered/` — **27 PNGs** (subset), preserved/not modified.
- Phase 16A artifacts created (partial/interrupted initial runner): `data/phase16a/s017/renders/PROV...part00001_p001_dpi200.png`, `data/phase16a/s017/ocr/PROV...part00001_p001_ocr.json` (engine-unavailable results), `data/phase16a/db/visual_evidence.sqlite`, `data/phase16a/_test_render.png`.

## 3. Processing performed
- **Completed:** hash verification, page-count/document inventory, per-page register generation for all 57 pages from preserved derivatives, uncertainty register, provenance records for originals/known derivatives, subsystem code and tool bridge implementation.
- **Partially completed:** automated render/OCR/region/contact-sheet pipeline run started but **interrupted (timeout/manual stop)** after 1 page; not re-run to completion in-session.
- **Not completed:** full 57-page Phase 16A renders/contact sheets, OCR execution (no executable engine), heuristic region/handwriting detection passes over all pages, human visual inspection.

## 4. OCR / handwriting / regions
- OCR status: **not executed** (tesseract binary missing; EasyOCR/PaddleOCR not installed). `pytesseract` wrapper present but unusable. No machine-extracted transcription produced.
- Handwriting/signature/stamp/table regions: **not systematically detected in this pass**; candidates unknown pending processing or human review. No HTR engine available; no authorship/signature conclusions possible.

## 5. Visual verification status
- **NOT VISUALLY VERIFIED.** No human reviewed the 57 pages in-session. Rendering/OCR-processing (even if completed) would not constitute human visual verification.
- All 57 pages flagged `human_review_required=True`, `visually_inspected_by_human=False`.

## 6. Outputs
- `reports/phase16a/PAGE_BY_PAGE_INSPECTION_REGISTER.csv` (57 pages)
- `reports/phase16a/VISUAL_UNCERTAINTY_REGISTER.csv` (114 flags)
- `data/phase16a/s017/s017_hash_verification.json`, `s017_validation_summary.json`
- Partial run artifacts under `data/phase16a/s017/` and `data/phase16a/db/`

## 7. Required follow-up
- Complete full 57-page render/contact-sheet/region pass (can run locally via `tools/visual_evidence/run_s017.ps1` after resolving performance/runtime expectations).
- Install/configure OCR engine(s) with approval for text extraction comparison.
- Perform human visual review of priority pages (handwriting, stamps, signatures, dates, dispatch/receipt clues, anomalies) and record in `human_verifications`.
''')

w('INSTALLATION_AND_USAGE.md', r'''# Installation and Usage (Phase 16A)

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
''')

w('EXECUTIVE_SUMMARY.md', r'''# Phase 16A Executive Summary — Visual Evidence Analysis Subsystem

**Date:** 2026-11-16  
**Workspace:** `C:\Users\PlayNexus\investigations\lake-eildon-the-family\`  
**Status:** **Substantially implemented (core subsystem and tool bridge working) with documented limitations; S017 validation partially completed, not visually verified.**

## Delivered
- **Environment audit:** read-only capability assessment (`ENVIRONMENT_CAPABILITY_AUDIT.md`). Core libs available (PyMuPDF, OpenCV, Pillow, NumPy, pdfplumber, pypdf, pytesseract wrapper, torch+CUDA) but **no executable OCR engine** (tesseract binary/EasyOCR/PaddleOCR missing) and no vision/HTR model.
- **Subsystem code:** `tools/visual_evidence/visual_evidence/` — provenance/hashing, SQLite schema+DB, PDF inspect/render/text extraction, OpenCV preprocessing derivatives, OCR adapter framework (tesseract/easyocr/paddle) with unavailable-safe responses, heuristic region detection, image comparison, contact sheets, **agent tool bridge/dispatcher**, CLI, S017 runner, UI scaffold (PySide6 optional), schema/requirements/README/PowerShell scripts.
- **Tool bridge:** structured JSON tools for text-only agents (`inspect_pdf`, `render_pdf_page`, `extract_page_text`, `run_ocr`, `compare_ocr_engines`, `enhance_document_image`, `detect_document_regions`, `extract_tables`, `inspect_handwriting`, `compare_document_images`, `generate_contact_sheet`, `get_page_metadata`, `get_evidence_provenance`, `export_visual_analysis_report`). Responses include provenance/uncertainty/warnings; no native vision claimed.
- **S017 validation:** originals **hash-verified MATCH** (3 PDFs, 57 pages). Complete 57-page inspection/uncertainty registers generated from preserved derivatives (`PAGE_BY_PAGE_INSPECTION_REGISTER.csv`, `VISUAL_UNCERTAINTY_REGISTER.csv`). Initial automated runner pass interrupted after 1 render + 1 OCR-attempt JSON; **no human visual inspection performed**; pages remain **NOT_VISUALLY_VERIFIED**.
- **Reports/data:** architecture, OCR comparison, handwriting assessment, S017 processing, provenance audit, tool bridge docs, installation/usage, test results, DB/schema/exports scaffolding under `reports/phase16a/` and `data/phase16a/`.

## Key limitations (exact)
- OCR not executable in-session; handwriting/HTR unavailable; region detection heuristic only.
- Full 57-page Phase 16A render/OCR/region/contact-sheet pass not completed (interrupted). Existing preserved page images/renders used for coverage.
- No native/external vision model integrated; no MCP server beyond local Python tool bridge detected/configured.
- No claims of visual verification, verified transcription, authenticity, or authorship.

## Outcome
Text-only agents can now request document/image analysis through implemented tools and receive traceable, evidence-bounded structured results (where processing is possible), with explicit uncertainty and provenance. Human verification remains required for visual conclusions.
''')

print('reports 3 written')
