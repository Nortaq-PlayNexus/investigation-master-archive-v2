import os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence"

def w(path,content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w',encoding='utf-8') as f: f.write(content)

w(os.path.join(base,'visual_evidence','cli.py'), r'''
from __future__ import annotations
import argparse, json, os, sys
from . import tool_bridge
from .s017_runner import run as run_s017

def main(argv=None):
    ap=argparse.ArgumentParser(description='Visual Evidence Analysis CLI (Phase 16A)')
    sub=ap.add_subparsers(dest='cmd', required=True)
    s=sub.add_parser('inspect-pdf'); s.add_argument('pdf_path')
    s=sub.add_parser('render-page'); s.add_argument('pdf_path'); s.add_argument('page_number', type=int); s.add_argument('out_dir'); s.add_argument('--dpi', type=int, default=200)
    s=sub.add_parser('extract-text'); s.add_argument('pdf_path'); s.add_argument('page_number', type=int)
    s=sub.add_parser('run-ocr'); s.add_argument('image_path'); s.add_argument('--engine'); s.add_argument('--lang', default='eng')
    s=sub.add_parser('compare-ocr'); s.add_argument('image_path'); s.add_argument('--lang', default='eng')
    s=sub.add_parser('regions'); s.add_argument('image_path')
    s=sub.add_parser('handwriting'); s.add_argument('image_path')
    s=sub.add_parser('contact-sheet'); s.add_argument('out_path'); s.add_argument('images', nargs='+')
    s=sub.add_parser('provenance'); s.add_argument('path')
    s=sub.add_parser('dispatch'); s.add_argument('tool'); s.add_argument('args_json', help='JSON object of args')
    s=sub.add_parser('run-s017'); s.add_argument('workspace')
    args=ap.parse_args(argv)
    if args.cmd=='inspect-pdf': res=tool_bridge.inspect_pdf(args.pdf_path)
    elif args.cmd=='render-page': res=tool_bridge.render_pdf_page(args.pdf_path,args.page_number,args.out_dir,dpi=args.dpi)
    elif args.cmd=='extract-text': res=tool_bridge.extract_page_text(args.pdf_path,args.page_number)
    elif args.cmd=='run-ocr': res=tool_bridge.run_ocr(args.image_path, engine_name=args.engine, lang=args.lang)
    elif args.cmd=='compare-ocr': res=tool_bridge.compare_ocr_engines(args.image_path, lang=args.lang)
    elif args.cmd=='regions': res=tool_bridge.detect_document_regions(args.image_path)
    elif args.cmd=='handwriting': res=tool_bridge.inspect_handwriting(args.image_path)
    elif args.cmd=='contact-sheet': res=tool_bridge.generate_contact_sheet(args.images,args.out_path)
    elif args.cmd=='provenance': res=tool_bridge.get_evidence_provenance(args.path)
    elif args.cmd=='dispatch': res=tool_bridge.dispatch(args.tool, json.loads(args.args_json))
    elif args.cmd=='run-s017': res=run_s017(args.workspace)
    else: raise SystemExit(2)
    print(json.dumps(res, indent=2, ensure_ascii=False))

if __name__=='__main__':
    main()
''')

w(os.path.join(base,'visual_evidence','schema.sql'), r'''
-- Evidence and provenance schema (Phase 16A)
PRAGMA foreign_keys = ON;
-- Tables created by visual_evidence.db.EvidenceDB: sources, documents, pages, image_derivatives,
-- OCR_runs, OCR_results, visual_regions, handwriting_transcriptions, visual_observations,
-- document_comparisons, processing_events, human_verifications, uncertainty_flags,
-- agent_requests, tool_execution_logs
''')

w(os.path.join(base,'requirements.txt'), '''# Visual Evidence Analysis subsystem (Phase 16A)
# Core (present in audited env): Pillow, opencv-python, numpy, pymupdf/fitz, pdfplumber, pypdf, pytesseract
Pillow>=10.0
opencv-python>=4.8
numpy>=1.26
pymupdf>=1.23
pdfplumber>=0.10
pypdf>=4.0
pytesseract>=0.3.10
# Optional OCR engines (not installed in audited env): easyocr, paddleocr
# Optional UI (do not install without approval): PySide6
# Optional external binaries (manual install, approval required): tesseract-ocr, ocrmypdf, poppler
''')

w(os.path.join(base,'README.md'), r'''# Visual Evidence Analysis Subsystem (Phase 16A)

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
''')

w(os.path.join(base,'run_visual_cli.ps1'), r'''param(
  [Parameter(ValueFromRemainingArguments=$true)][string[]]$Args
)
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$env:PYTHONPATH = $here + ';' + $env:PYTHONPATH
python -m visual_evidence.cli @Args
''')

w(os.path.join(base,'run_s017.ps1'), r'''$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$ws = Split-Path -Parent (Split-Path -Parent $here)
$env:PYTHONPATH = $here + ';' + $env:PYTHONPATH
python -m visual_evidence.cli run-s017 $ws
''')

w(os.path.join(base,'visual_evidence','ui.py'), r'''
"""Optional PySide6 UI placeholder (Phase 16A).
Do not use Tkinter/PyQt5. This module only runs if PySide6 is installed.
It must display original and derivative side-by-side with provenance/uncertainty panels when implemented.
"""
from __future__ import annotations

def launch():
    try:
        from PySide6 import QtWidgets, QtCore
    except Exception as e:
        raise RuntimeError('PySide6 not installed; UI unavailable. Install only with explicit approval.') from e
    app = QtWidgets.QApplication([])
    w = QtWidgets.QMainWindow(); w.setWindowTitle('Visual Evidence Workstation (Phase 16A)')
    label = QtWidgets.QLabel('PySide6 UI scaffold. Implement side-by-side viewer, OCR panel, provenance, and human verification controls.')
    label.setAlignment(QtCore.Qt.AlignCenter); w.setCentralWidget(label); w.resize(1000,700); w.show(); app.exec()
''')

print('cli/docs/ui scaffold written')
