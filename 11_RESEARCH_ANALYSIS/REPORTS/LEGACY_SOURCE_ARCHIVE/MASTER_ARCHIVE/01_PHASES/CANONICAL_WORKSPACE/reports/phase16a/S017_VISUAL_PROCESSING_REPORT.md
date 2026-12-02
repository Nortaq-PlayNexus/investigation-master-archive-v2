# S017 Visual Processing Report (Phase 16A)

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
