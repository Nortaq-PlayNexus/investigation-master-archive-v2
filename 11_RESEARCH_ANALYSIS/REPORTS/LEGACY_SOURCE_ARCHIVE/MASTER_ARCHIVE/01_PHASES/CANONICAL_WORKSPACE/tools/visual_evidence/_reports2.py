import os, json, textwrap
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
r16=os.path.join(base,'reports','phase16a')

def w(name,content):
    with open(os.path.join(r16,name),'w',encoding='utf-8') as f: f.write(content)

w('OCR_ENGINE_COMPARISON.md', r'''# OCR Engine Comparison (Phase 16A)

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
''')

w('HANDWRITING_CAPABILITY_ASSESSMENT.md', r'''# Handwriting Capability Assessment (Phase 16A)

**Date:** 2026-11-16

## Current capability
- **Verified HTR/handwriting OCR engines:** none installed (EasyOCR/PaddleOCR missing; Tesseract binary missing). No dedicated handwriting model configured.
- **Implemented behavior:** `inspect_handwriting` and heuristic region detection (`detect_document_regions`) provide **uncertainty-bounded observations only** (candidate regions for handwriting/signature/annotation/stamp/table-like marks). They do **not** produce verified transcriptions and do **not** identify authors.
- **Distinctions enforced in design:** printed vs handwritten vs typed annotations vs stamps vs signatures vs unknown marks must be treated as uncertain without verified detection/transcription and human review.

## S017 (57 pages)
- Pages not visually inspected by human in-session. Some pages may contain handwriting/annotations/signatures/stamps, but this is **unknown/unverified** in current pass.
- Registers flag all pages as requiring human review; OCR/HTR not executed.

## Limitations
- Historical handwriting, degraded scans, overlapping marks, and signatures are high-uncertainty cases.
- Automated region detection is heuristic (OpenCV contours/lines/circles) and may produce false positives/negatives.
- A transcription cannot establish who wrote something; signature-like marks cannot be authenticated by this subsystem.

## Required for improvement (approval/manual steps)
- Evaluate/install suitable HTR/OCR models (e.g. TrOCR/ Kraken/Calamari or other local options) considering GTX 1080 8GB constraints.
- Capture per-region tentative text, uncertain characters, alternative readings, illegible spans, and coordinates.
- Mandatory human verification workflow for any handwriting/signature interpretation.
''')

w('TOOL_BRIDGE_DOCUMENTATION.md', r'''# Tool Bridge Documentation (Phase 16A)

**Location:** `tools/visual_evidence/visual_evidence/tool_bridge.py`  
**CLI:** `tools/visual_evidence/visual_evidence/cli.py` (`python -m visual_evidence.cli ...` with PYTHONPATH)

## Purpose
Expose visual/document processing operations to text-only agents as structured, JSON-serializable tool responses with provenance and uncertainty. This is external processing access, **not native model vision**.

## Response envelope
Most tools return:
```json
{
  "ok": true|false,
  "tool": "<name>",
  "result": { ... operation-specific fields ... },
  "warnings": [...],
  "processing_timestamp": "UTC ISO8601"
}
```
Errors include `error` and limited traceback; missing files/invalid pages return `ok:false`.

## Tools
| Tool | Key args | Returns (summary) |
|---|---|---|
| `inspect_pdf` | `pdf_path` | filename/hash/size/page count/dimensions/embedded text+image availability/encryption/metadata, per-page info, tool versions |
| `render_pdf_page` | `pdf_path,page_number,out_dir,dpi` | derivative path/hash, parent path/hash, dimensions, params |
| `extract_page_text` | `pdf_path,page_number` | embedded text, availability, block count |
| `run_ocr` | `image_path,engine_name?,lang` | per-engine runs: status, raw text, mean confidence, word count, word boxes/conf when available, warnings |
| `compare_ocr_engines` | `image_path,lang` | runs for all engines + disagreement summary (no silent merge) |
| `enhance_document_image` | `in_path,out_dir,operations[],params` | derivative hash/path, operations, params, tool versions (original untouched) |
| `detect_document_regions` | `image_path` | heuristic candidate regions (table/stamp/signature/handwriting-like), bboxes, low confidence, warnings |
| `extract_tables` | `image_path` | table_like candidates only; heuristic, not reliable extraction |
| `inspect_handwriting` | `image_path` | uncertainty scaffold: no verified HTR, tentative/alternatives/illegible empty, candidate regions, strong warnings |
| `compare_document_images` | `left_path,right_path` | hashes, identical flag, mean absdiff, aHash Hamming distance; observation ≠ proof of alteration/fraud |
| `generate_contact_sheet` | `image_paths,out_path,cols,thumb_w` | contact sheet path/hash/count |
| `get_page_metadata` | `pdf_path,page_number` | single page metadata + document hash |
| `get_evidence_provenance` | `path` | path, sha256, size, timestamp |
| `export_visual_analysis_report` | `report,out_path` | writes JSON report, returns path/hash |
| `dispatch` | `tool,args` | generic dispatcher |

## Provenance and uncertainty rules
- Every derivative/result should be traceable to source path/hash and page/region where applicable.
- Unavailable engines return `status: unavailable` with warnings, never invented text/confidence.
- Heuristic regions and image comparisons are observations requiring human verification.
- Human verification must be recorded separately (DB `human_verifications`).

## Agent integration
- Agents (Document Ingestion, OCR Researcher, Handwriting Researcher, Image Forensics, Historical Document Analyst, Provenance Auditor, Visual Evidence Red Team, Human Verification Coordinator) should call tools via `dispatch`/CLI and must not modify source files or shared historical evidence registers.
''')

w('PROVENANCE_AUDIT.md', r'''# Provenance Audit (Phase 16A)

**Date:** 2026-11-16

## Original evidence integrity
| Item | Expected SHA-256 | Actual SHA-256 | Status |
|---|---|---:|---|
| S017 part00001.pdf (25p) | `27402E8CCCD34127A7E7EE8455FBB28050754FC9CD48A82763F40CB084C9A830` | same | MATCH |
| S017 part00002.pdf (25p) | `85193DC71C08377E2EA2042F5E9E615BB7F5518377D599E39657B0CCAF7BE6CB` | same | MATCH |
| S017 part00003.pdf (7p) | `70288D41AD09B249576F9CE7AA43A331B295B8B469963FBD3965003ADF5EAEC9` | same | MATCH |

Originals in `sources/originals/` were **not modified**.

## Derivatives and prior artifacts (preserved)
- `sources/extracted_text/S017_page_images/` — 57 preserved JPG page images (hashed in `PAGE_BY_PAGE_INSPECTION_REGISTER.csv`).
- `data/phase14/s017_rendered/` — 27 preserved renders; **not modified**.
- Phase 16A created `data/phase16a/_test_render.png`, `data/phase16a/s017/renders/*p001*dpi200.png`, `data/phase16a/s017/ocr/*p001_ocr.json`, and `data/phase16a/db/visual_evidence.sqlite` during partial/interrupted run. No originals replaced.

## Traceability controls implemented
- `provenance.sha256_file`, UTC timestamps, environment/tool version capture.
- Derivative records include parent path/hash, operation, parameters, tool/version, output hash/path.
- SQLite schema includes sources/documents/pages/image_derivatives/OCR_runs/OCR_results/regions/observations/comparisons/events/verifications/uncertainty/agent/tool logs with CSV export support.
- Tool bridge responses include source/page refs, warnings, provenance fields (where applicable).

## Gaps / limitations
- Full 57-page Phase 16A render+OCR provenance set not completed (initial runner interrupted; only page 1 artifacts created). Complete page coverage in reports is provided via preserved extracted page-image inventory/registers.
- OCR unavailable; no per-page OCR result provenance beyond unavailable/attempt records.
- Human visual verification: **none recorded** (`human_verifications` empty). All S017 pages remain NOT_VISUALLY_VERIFIED.

## Compliance
- No protected prior-phase files modified. No originals overwritten or replaced by enhanced images. No claims of visual inspection or authenticity proof made.
''')

print('reports 2 written')
