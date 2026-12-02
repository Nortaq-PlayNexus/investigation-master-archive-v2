# Visual Evidence Analysis Subsystem (Phase 16A)

Local, tool-based visual/document processing for text-only agents. Provides structured, evidence-bounded results (metadata, rendered pages, OCR attempts, heuristic regions, provenance, uncertainty). **Does not make a text-only model visually capable.**

## Key rules
- Originals are never modified; derivatives recorded with hashes/provenance.
- OCR/heuristics are machine observations, not verified transcription or proof.
- `NOT_HUMAN_VISUALLY_VERIFIED` unless a human records verification separately.

## CLI
```powershell
python -m visual_evidence.cli inspect-pdf "<path.pdf>"
python -m visual_evidence.cli render-page "<path.pdf>" 1 "<out_dir>" --dpi 200
python -m visual_evidence.cli run-ocr "<image.png>" --lang eng
python -m visual_evidence.cli compare-ocr "<image.png>"
python -m visual_evidence.cli run-s017 "C:\Users\PlayNexus\investigations\lake-eildon-the-family"
```
(Use with `PYTHONPATH` pointing to this folder or install in editable mode only if approved.)

## Components
- `visual_evidence/pipeline.py` ingestion/render/OCR/regions/compare/contact sheets
- `visual_evidence/tool_bridge.py` structured tool dispatch for agents
- `visual_evidence/db.py` SQLite schema + CSV export
- `visual_evidence/s017_runner.py` S017 validation workflow
