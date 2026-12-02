# Visual Evidence Analysis Subsystem Architecture (Phase 16A)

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
