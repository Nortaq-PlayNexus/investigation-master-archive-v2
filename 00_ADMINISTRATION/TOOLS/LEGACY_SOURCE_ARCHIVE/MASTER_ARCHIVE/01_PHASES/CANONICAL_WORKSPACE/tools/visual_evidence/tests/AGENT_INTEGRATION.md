# Visual Evidence Agent Integration (Phase 16A)

## Goal
Allow text-only OpenCode agents to request analysis of scanned/historical documents via tools and receive traceable, evidence-bounded structured results.

## Integration methods
1. **Local Python tool bridge (implemented):** import/dispatch `visual_evidence.tool_bridge` or call CLI (`python -m visual_evidence.cli dispatch <tool> '<json>'`). Returns JSON envelopes.
2. **OpenCode/MCP:** no existing MCP visual-evidence server detected in-session. If OpenCode/MCP tool registration is available, wrap `tool_bridge.dispatch` as MCP tool handlers with identical names/schemas.

## Specialized agents (roles; must not modify source/shared historical registers)
- **Agent 01 Document Ingestion:** `inspect_pdf`, `get_page_metadata`, `get_evidence_provenance`; inventory/hash/metadata.
- **Agent 02 OCR Researcher:** `render_pdf_page`, `run_ocr`, `compare_ocr_engines`, `extract_page_text`; preserve raw outputs/conflicts.
- **Agent 03 Handwriting Researcher:** `inspect_handwriting`, `detect_document_regions`; tentative/uncertain only, flag illegible, require human review.
- **Agent 04 Image Forensics Researcher:** `enhance_document_image`, `compare_document_images`, `generate_contact_sheet`; observations not fraud proof.
- **Agent 05 Historical Document Analyst:** region/layout/stamp/table observations via tool results; interpretations labeled and evidence-bounded.
- **Agent 06 Provenance Auditor:** verify hashes, source-derivative chains, DB/exports consistency.
- **Agent 07 Visual Evidence Red Team:** challenge OCR/region conclusions, highlight uncertainty and engine disagreement.
- **Agent 08 Human Verification Coordinator:** produce queues from `VISUAL_UNCERTAINTY_REGISTER.csv`/DB `uncertainty_flags`; record decisions only in `human_verifications` (separate from machine output).

## Rules for agents
- Treat tool output as machine-generated observation unless human-verified or corroborated by primary records.
- Never claim native vision. Never invent text, dates, names, signatures, or confidence.
- Cite `source_identifier`, `page_number`, region bbox, hashes/paths in findings.
