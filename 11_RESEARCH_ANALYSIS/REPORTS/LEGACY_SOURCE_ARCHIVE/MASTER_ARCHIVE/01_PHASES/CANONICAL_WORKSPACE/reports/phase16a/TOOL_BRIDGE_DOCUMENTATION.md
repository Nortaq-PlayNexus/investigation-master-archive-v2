# Tool Bridge Documentation (Phase 16A)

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
