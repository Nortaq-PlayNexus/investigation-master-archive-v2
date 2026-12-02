import os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence\visual_evidence"

def w(path,content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w',encoding='utf-8') as f: f.write(content)

w(os.path.join(base,'pipeline.py'), r'''
from __future__ import annotations
import os, json, uuid, csv, math, datetime
from typing import Any, Dict, List, Optional, Tuple
from .provenance import sha256_file, utc_now, env_info, write_json
from .db import EvidenceDB
from .preprocess import enhance_image
from .engines.tesseract_engine import TesseractEngine
from .engines.easyocr_engine import EasyOCREngine
from .engines.paddle_engine import PaddleOCREngine

ENGINES = [TesseractEngine(), EasyOCREngine(), PaddleOCREngine()]

def _id(prefix:str)->str:
    return f"{prefix}_{uuid.uuid4().hex[:12]}"

def _safe_mkdir(p:str): os.makedirs(p, exist_ok=True)

def inspect_pdf(pdf_path:str)->Dict[str,Any]:
    import fitz
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(pdf_path)
    h=sha256_file(pdf_path)
    st=os.stat(pdf_path)
    doc=fitz.open(pdf_path)
    pages=[]
    embedded_text=False; embedded_images=False
    for i in range(len(doc)):
        page=doc[i]
        text=(page.get_text() or '').strip()
        imgs=page.get_images(full=True) or []
        if text: embedded_text=True
        if imgs: embedded_images=True
        rect=page.rect
        pages.append({
            'page_number': i+1,
            'width': rect.width,
            'height': rect.height,
            'rotation': page.rotation,
            'embedded_text_available': bool(text),
            'embedded_text_len': len(text),
            'embedded_image_count': len(imgs),
        })
    meta=doc.metadata or {}
    is_encrypted=getattr(doc,'is_encrypted',False)
    return {
        'source_identifier': os.path.basename(pdf_path),
        'original_filename': os.path.basename(pdf_path),
        'original_path': os.path.abspath(pdf_path),
        'original_file_hash': h,
        'file_size': st.st_size,
        'page_count': len(doc),
        'page_dimensions': [{'page':p['page_number'],'width':p['width'],'height':p['height'],'rotation':p['rotation']} for p in pages],
        'embedded_text_availability': embedded_text,
        'embedded_image_availability': embedded_images,
        'encryption_or_access_restrictions': bool(is_encrypted),
        'pdf_metadata': {k:v for k,v in meta.items() if v},
        'pages': pages,
        'processing_timestamp': utc_now(),
        'processing_tool_versions': {'pymupdf_fitz': getattr(fitz,'VersionBind',getattr(fitz,'version', 'unknown'))},
    }

def render_pdf_page(pdf_path:str, page_number:int, out_dir:str, dpi:int=200)->Dict[str,Any]:
    import fitz
    if page_number < 1: raise ValueError('page_number must be >=1')
    _safe_mkdir(out_dir)
    doc=fitz.open(pdf_path)
    if page_number > len(doc): raise IndexError(f'page_number {page_number} out of range (1..{len(doc)})')
    page=doc[page_number-1]
    pix=page.get_pixmap(dpi=dpi)
    base=os.path.splitext(os.path.basename(pdf_path))[0]
    out_path=os.path.join(out_dir, f"{base}_p{page_number:03d}_dpi{dpi}.png")
    pix.save(out_path)
    return {
        'source_identifier': os.path.basename(pdf_path),
        'page_number': page_number,
        'operation': 'render_pdf_page',
        'parameters': {'dpi': dpi},
        'derivative_path': os.path.abspath(out_path),
        'derivative_hash': sha256_file(out_path),
        'parent_path': os.path.abspath(pdf_path),
        'parent_hash': sha256_file(pdf_path),
        'width': pix.width,
        'height': pix.height,
        'created_at': utc_now(),
    }

def extract_page_text(pdf_path:str, page_number:int)->Dict[str,Any]:
    import fitz
    doc=fitz.open(pdf_path)
    if page_number < 1 or page_number > len(doc): raise IndexError('page out of range')
    page=doc[page_number-1]
    text=page.get_text() or ''
    blocks=page.get_text('blocks') or []
    return {
        'source_identifier': os.path.basename(pdf_path),
        'page_number': page_number,
        'operation': 'extract_page_text',
        'embedded_text': text,
        'embedded_text_available': bool(text.strip()),
        'blocks_count': len(blocks),
        'created_at': utc_now(),
    }

def detect_document_regions(image_path:str)->Dict[str,Any]:
    # Heuristic, non-authoritative region detection for tables/stamps/signature-like/handwriting-like areas
    import cv2, numpy as np
    if not os.path.exists(image_path): raise FileNotFoundError(image_path)
    img=cv2.imread(image_path)
    if img is None: raise ValueError('cannot read image')
    gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h,w=gray.shape[:2]
    regions=[]
    # table-like: detect long horizontal/vertical lines
    bw=cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,15,10)
    horiz_k=cv2.getStructuringElement(cv2.MORPH_RECT,(max(10,w//30),1))
    vert_k=cv2.getStructuringElement(cv2.MORPH_RECT,(1,max(10,h//30)))
    horiz=cv2.morphologyEx(bw,cv2.MORPH_OPEN,horiz_k)
    vert=cv2.morphologyEx(bw,cv2.MORPH_OPEN,vert_k)
    table_mask=cv2.add(horiz,vert)
    contours,_=cv2.findContours(table_mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    for c in contours:
        x,y,ww,hh=cv2.boundingRect(c)
        if ww*hh > 0.03*w*h and ww>50 and hh>50:
            regions.append({'region_type':'table_like_region','bbox':[int(x),int(y),int(ww),int(hh)],'confidence':0.35,'notes':'Heuristic line-grid detection; not confirmed table.'})
    # stamp-like: dense circular/rect blobs (very rough)
    blur=cv2.GaussianBlur(gray,(5,5),0)
    circles=cv2.HoughCircles(blur,cv2.HOUGH_GRADIENT,dp=1.2,minDist=80,param1=100,param2=30,minRadius=20,maxRadius=min(w,h)//4)
    if circles is not None:
        for x,y,r in circles[0,:][:10]:
            regions.append({'region_type':'stamp_like_region','bbox':[int(max(0,x-r)),int(max(0,y-r)),int(min(w,2*r)),int(min(h,2*r))],'confidence':0.25,'notes':'Heuristic circle detection; may be seal/stamp/artifact; unconfirmed.'})
    # signature/handwriting-like: irregular contours in lower bands and small components
    edges=cv2.Canny(blur,50,150)
    contours,_=cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    for c in contours:
        x,y,ww,hh=cv2.boundingRect(c)
        area=ww*hh
        if area < 0.0005*w*h or area > 0.2*w*h: continue
        aspect=ww/(hh+1e-6)
        if y > 0.55*h and 2.0 < aspect < 15.0 and hh < 0.2*h:
            regions.append({'region_type':'signature_like_region','bbox':[int(x),int(y),int(ww),int(hh)],'confidence':0.2,'notes':'Heuristic lower-page elongated mark; could be signature/handwriting/line; unconfirmed, not author identification.'})
    # handwriting-like dense small strokes anywhere (very uncertain)
    small=0
    for c in contours:
        x,y,ww,hh=cv2.boundingRect(c)
        if 5<ww<120 and 5<hh<80:
            small+=1
    if small>200:
        regions.append({'region_type':'possible_handwritten_or_annotated_marks','bbox':[0,0,w,h],'confidence':0.2,'notes':f'High count of small edge components ({small}); may indicate handwriting/annotations/noise; requires human review.'})
    # de-duplicate rough overlaps by type+coarse box
    uniq=[]; seen=set()
    for r in regions:
        key=(r['region_type'], r['bbox'][0]//20, r['bbox'][1]//20, r['bbox'][2]//20, r['bbox'][3]//20)
        if key in seen: continue
        seen.add(key); uniq.append(r)
    return {'image_path': os.path.abspath(image_path), 'operation':'detect_document_regions', 'regions': uniq, 'warnings':['Heuristic detection only; regions are observations/candidates requiring human verification.'], 'created_at': utc_now()}

def run_ocr(image_path:str, engine_name:Optional[str]=None, lang:str='eng')->Dict[str,Any]:
    engines=[e for e in ENGINES if (engine_name is None or e.name==engine_name)]
    runs=[]
    for e in engines:
        runs.append(e.run(image_path, lang=lang))
    return {'image_path': os.path.abspath(image_path), 'operation':'run_ocr', 'runs': runs, 'created_at': utc_now()}

def compare_ocr_engines(image_path:str, lang:str='eng')->Dict[str,Any]:
    res=run_ocr(image_path, engine_name=None, lang=lang)
    # simple disagreement summary
    texts=[(r['engine'], (r.get('raw_text') or '').strip()) for r in res['runs']]
    available=[r for r in res['runs'] if r.get('available') and r.get('status')=='ok']
    disagreement=None
    if len(available)>=2:
        uniq=set(t for _,t in texts if t)
        disagreement={'distinct_nonempty_outputs': len(uniq), 'note':'Different OCR outputs may indicate uncertainty; no automatic merge performed.'}
    else:
        disagreement={'distinct_nonempty_outputs': None, 'note':'Insufficient successful OCR engines for comparison.'}
    res['operation']='compare_ocr_engines'; res['comparison']=disagreement
    return res

def generate_contact_sheet(image_paths:List[str], out_path:str, cols:int=5, thumb_w:int=400)->Dict[str,Any]:
    from PIL import Image, ImageDraw, ImageFont
    if not image_paths: raise ValueError('no images')
    imgs=[]
    for p in image_paths:
        im=Image.open(p).convert('RGB')
        w,h=im.size
        nh=max(1,int(h*(thumb_w/float(w))))
        im=im.resize((thumb_w,nh))
        imgs.append((p,im))
    rows=math.ceil(len(imgs)/cols)
    pad=20; label_h=28
    max_h=max(im.size[1] for _,im in imgs)
    sheet_w=cols*thumb_w + (cols+1)*pad
    sheet_h=rows*(max_h+label_h) + (rows+1)*pad
    sheet=Image.new('RGB',(sheet_w,sheet_h),(20,20,24))
    draw=ImageDraw.Draw(sheet)
    try:
        font=ImageFont.load_default()
    except Exception:
        font=None
    for idx,(p,im) in enumerate(imgs):
        r=idx//cols; c=idx%cols
        x=pad + c*(thumb_w+pad); y=pad + r*(max_h+label_h+pad)
        sheet.paste(im,(x,y))
        label=os.path.basename(p)
        draw.text((x,y+im.size[1]+4), label[:60], fill=(0,255,255), font=font)
    _safe_mkdir(os.path.dirname(out_path) or '.')
    sheet.save(out_path)
    return {'operation':'generate_contact_sheet','contact_sheet_path':os.path.abspath(out_path),'contact_sheet_hash':sha256_file(out_path),'image_count':len(image_paths),'created_at':utc_now()}

def compare_document_images(left_path:str, right_path:str)->Dict[str,Any]:
    import cv2, numpy as np
    if not os.path.exists(left_path) or not os.path.exists(right_path):
        raise FileNotFoundError('one or both images missing')
    a=cv2.imread(left_path); b=cv2.imread(right_path)
    if a is None or b is None: raise ValueError('cannot read images')
    # resize b to a for simple diff
    b2=cv2.resize(b,(a.shape[1],a.shape[0]))
    g1=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); g2=cv2.cvtColor(b2,cv2.COLOR_BGR2GRAY)
    diff=cv2.absdiff(g1,g2)
    mean_diff=float(diff.mean())
    # perceptual-ish hash
    def ahash(img, size=16):
        im=cv2.resize(img,(size,size)); _,th=cv2.threshold(im,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU); return (th>0).astype('uint8')
    h1=ahash(g1); h2=ahash(g2)
    ham=int((h1!=h2).sum())
    return {
        'operation':'compare_document_images',
        'left_path': os.path.abspath(left_path), 'right_path': os.path.abspath(right_path),
        'left_hash': sha256_file(left_path), 'right_hash': sha256_file(right_path),
        'identical_files': sha256_file(left_path)==sha256_file(right_path),
        'mean_absdiff_gray': mean_diff,
        'ahash_hamming_distance': ham,
        'observation': 'Visual/digest differences are observations only, not proof of alteration or fraud.',
        'created_at': utc_now(),
    }
''')
print('pipeline core written')
