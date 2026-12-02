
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
