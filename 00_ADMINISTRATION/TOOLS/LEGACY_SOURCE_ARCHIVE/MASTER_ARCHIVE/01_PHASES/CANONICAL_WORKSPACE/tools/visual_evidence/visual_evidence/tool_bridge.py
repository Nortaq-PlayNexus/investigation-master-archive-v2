
from __future__ import annotations
import os, json, traceback
from typing import Any, Dict, List, Optional
from . import pipeline
from .provenance import sha256_file, utc_now, env_info

# Tool interface for text-only agents. Returns structured dicts (JSON-serializable).
# Does NOT provide native vision; provides external processing results with provenance/uncertainty.

def _wrap(tool:str, fn, **kwargs):
    try:
        res = fn(**kwargs)
        if isinstance(res, dict):
            res.setdefault('tool', tool)
            res.setdefault('processing_timestamp', utc_now())
        return {'ok': True, 'tool': tool, 'result': res, 'warnings': (res.get('warnings') if isinstance(res,dict) else None)}
    except Exception as e:
        return {'ok': False, 'tool': tool, 'error': str(e), 'traceback': traceback.format_exc(limit=5), 'processing_timestamp': utc_now()}

def inspect_pdf(pdf_path:str): return _wrap('inspect_pdf', pipeline.inspect_pdf, pdf_path=pdf_path)

def render_pdf_page(pdf_path:str, page_number:int, out_dir:str, dpi:int=200):
    return _wrap('render_pdf_page', pipeline.render_pdf_page, pdf_path=pdf_path, page_number=page_number, out_dir=out_dir, dpi=dpi)

def extract_page_text(pdf_path:str, page_number:int):
    return _wrap('extract_page_text', pipeline.extract_page_text, pdf_path=pdf_path, page_number=page_number)

def run_ocr(image_path:str, engine_name:Optional[str]=None, lang:str='eng'):
    return _wrap('run_ocr', pipeline.run_ocr, image_path=image_path, engine_name=engine_name, lang=lang)

def compare_ocr_engines(image_path:str, lang:str='eng'):
    return _wrap('compare_ocr_engines', pipeline.compare_ocr_engines, image_path=image_path, lang=lang)

def enhance_document_image(in_path:str, out_dir:str, operations:List[str], params:Optional[Dict[str,Any]]=None):
    from .preprocess import enhance_image as _enh
    return _wrap('enhance_document_image', _enh, in_path=in_path, out_dir=out_dir, operations=operations, params=params)

def detect_document_regions(image_path:str):
    return _wrap('detect_document_regions', pipeline.detect_document_regions, image_path=image_path)

def extract_tables(image_path:str):
    # Heuristic wrapper: returns table_like regions; no guaranteed table extraction.
    def _f(image_path):
        det = pipeline.detect_document_regions(image_path)
        tables=[r for r in det.get('regions',[]) if r.get('region_type')=='table_like_region']
        return {'source_image': os.path.abspath(image_path),'operation':'extract_tables','tables_detected':tables,'count':len(tables),'warnings':['Heuristic detection only; table structure/content not reliably extracted. Human review required.'],'created_at':utc_now()}
    return _wrap('extract_tables', _f, image_path=image_path)

def inspect_handwriting(image_path:str):
    # No handwriting recognition engine installed/verified in default env; provide uncertainty-bounded observation scaffold.
    def _f(image_path):
        det = pipeline.detect_document_regions(image_path)
        candidates=[r for r in det.get('regions',[]) if 'handwritten' in r.get('region_type','') or 'signature' in r.get('region_type','')]
        return {
            'source_image': os.path.abspath(image_path),
            'operation':'inspect_handwriting',
            'printed_vs_handwritten': 'UNKNOWN_HEURISTIC_ONLY',
            'tentative_transcription': None,
            'uncertain_characters': [],
            'alternative_readings': [],
            'illegible_sections': [],
            'regions_of_interest': candidates,
            'warnings':['No verified handwriting recognition engine available. Output is not a transcription and not author identification. Original image must be reviewed by human.'],
            'created_at': utc_now(),
        }
    return _wrap('inspect_handwriting', _f, image_path=image_path)

def compare_document_images(left_path:str, right_path:str):
    return _wrap('compare_document_images', pipeline.compare_document_images, left_path=left_path, right_path=right_path)

def generate_contact_sheet(image_paths:List[str], out_path:str, cols:int=5, thumb_w:int=400):
    return _wrap('generate_contact_sheet', pipeline.generate_contact_sheet, image_paths=image_paths, out_path=out_path, cols=cols, thumb_w=thumb_w)

def get_page_metadata(pdf_path:str, page_number:int):
    def _f(pdf_path,page_number):
        info=pipeline.inspect_pdf(pdf_path)
        for p in info.get('pages',[]):
            if p['page_number']==page_number:
                return {'source_identifier':info['source_identifier'],'page_number':page_number,'page_metadata':p,'document_hash':info['original_file_hash']}
        raise IndexError('page not found')
    return _wrap('get_page_metadata', _f, pdf_path=pdf_path, page_number=page_number)

def get_evidence_provenance(path:str):
    def _f(path):
        if not os.path.exists(path): raise FileNotFoundError(path)
        return {'path':os.path.abspath(path),'sha256':sha256_file(path),'size':os.path.getsize(path),'exists':True,'timestamp':utc_now()}
    return _wrap('get_evidence_provenance', _f, path=path)

def export_visual_analysis_report(report:Dict[str,Any], out_path:str):
    def _f(report,out_path):
        os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
        with open(out_path,'w',encoding='utf-8') as f:
            json.dump(report,f,indent=2,ensure_ascii=False)
        return {'out_path':os.path.abspath(out_path),'sha256':sha256_file(out_path)}
    return _wrap('export_visual_analysis_report', _f, report=report, out_path=out_path)

TOOLS = {
 'inspect_pdf': inspect_pdf,
 'render_pdf_page': render_pdf_page,
 'extract_page_text': extract_page_text,
 'run_ocr': run_ocr,
 'compare_ocr_engines': compare_ocr_engines,
 'enhance_document_image': enhance_document_image,
 'detect_document_regions': detect_document_regions,
 'extract_tables': extract_tables,
 'inspect_handwriting': inspect_handwriting,
 'compare_document_images': compare_document_images,
 'generate_contact_sheet': generate_contact_sheet,
 'get_page_metadata': get_page_metadata,
 'get_evidence_provenance': get_evidence_provenance,
 'export_visual_analysis_report': export_visual_analysis_report,
}

def dispatch(tool_name:str, args:Dict[str,Any])->Dict[str,Any]:
    fn=TOOLS.get(tool_name)
    if not fn:
        return {'ok':False,'error':f'unknown tool {tool_name}','available_tools':sorted(TOOLS.keys())}
    return fn(**(args or {}))
