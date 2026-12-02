import os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence\visual_evidence"

def w(path,content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w',encoding='utf-8') as f: f.write(content)

w(os.path.join(base,'preprocess.py'), r'''
from __future__ import annotations
import os
from typing import Dict, Any, Optional
from .provenance import sha256_file, utc_now

def enhance_image(in_path: str, out_dir: str, operations: list[str], params: Optional[Dict[str,Any]]=None) -> Dict[str,Any]:
    import cv2, numpy as np
    params = params or {}
    os.makedirs(out_dir, exist_ok=True)
    img = cv2.imread(in_path, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f'Unable to read image: {in_path}')
    applied=[]
    cur=img.copy()
    for op in operations:
        if op=='grayscale':
            cur=cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY); applied.append(op)
        elif op=='contrast':
            alpha=float(params.get('alpha',1.5)); beta=float(params.get('beta',0))
            cur=cv2.convertScaleAbs(cur, alpha=alpha, beta=beta); applied.append(f'contrast(alpha={alpha},beta={beta})')
        elif op=='denoise':
            if len(cur.shape)==2:
                cur=cv2.fastNlMeansDenoising(cur,None,10,7,21)
            else:
                cur=cv2.fastNlMeansDenoisingColored(cur,None,10,10,7,21)
            applied.append('denoise')
        elif op=='threshold':
            if len(cur.shape)==3:
                g=cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY)
            else:
                g=cur
            cur=cv2.adaptiveThreshold(g,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,31,10)
            applied.append('adaptive_threshold')
        elif op=='upscale':
            scale=float(params.get('scale',2.0))
            cur=cv2.resize(cur, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
            applied.append(f'upscale(scale={scale})')
        elif op=='deskew':
            # simple deskew on binary/gray
            gray = cur if len(cur.shape)==2 else cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY)
            bw = cv2.threshold(gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)[1]
            coords = np.column_stack(np.where(bw==0))
            angle=0.0
            if coords.size>0:
                rect=cv2.minAreaRect(coords); angle=rect[-1]
                if angle < -45: angle = -(90+angle)
                else: angle = -angle
            (h,w)=gray.shape[:2]
            M=cv2.getRotationMatrix2D((w//2,h//2), angle, 1.0)
            cur=cv2.warpAffine(cur,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            applied.append(f'deskew(angle={angle:.3f})')
        else:
            applied.append(f'unsupported:{op}')
    base=os.path.splitext(os.path.basename(in_path))[0]
    name=f"{base}__{'-'.join([a.split('(')[0] for a in applied]) or 'noop'}.png"
    out_path=os.path.join(out_dir,name)
    cv2.imwrite(out_path, cur)
    return {
        'parent_path': in_path,
        'parent_hash': sha256_file(in_path),
        'derivative_path': out_path,
        'derivative_hash': sha256_file(out_path),
        'operation': '; '.join(applied),
        'parameters': params,
        'tool': 'opencv/pillow',
        'tool_version': {'cv2': cv2.__version__},
        'created_at': utc_now(),
    }
''')

w(os.path.join(base,'engines','base.py'), r'''
from __future__ import annotations
from typing import Dict, Any

class OCREngine:
    name = 'base'
    def available(self) -> bool: return False
    def version(self) -> str: return 'unknown'
    def run(self, image_path: str, lang: str='eng', params: Dict[str,Any]|None=None) -> Dict[str,Any]:
        raise NotImplementedError
''')

w(os.path.join(base,'engines','tesseract_engine.py'), r'''
from __future__ import annotations
import shutil
from typing import Dict, Any
from .base import OCREngine

class TesseractEngine(OCREngine):
    name='tesseract'
    def available(self) -> bool:
        try:
            import pytesseract  # noqa
        except Exception:
            return False
        return shutil.which('tesseract') is not None
    def version(self) -> str:
        try:
            import pytesseract
            return str(pytesseract.get_tesseract_version())
        except Exception:
            try:
                import pytesseract
                return 'pytesseract '+getattr(pytesseract,'__version__','unknown')+' (binary missing)'
            except Exception:
                return 'unavailable'
    def run(self, image_path: str, lang: str='eng', params: Dict[str,Any]|None=None) -> Dict[str,Any]:
        if not self.available():
            return {'engine':self.name,'available':False,'status':'unavailable','error':'tesseract binary not found','raw_text':'','mean_confidence':None,'word_count':0,'words':[],'warnings':['tesseract binary missing; OCR not executed']}
        import pytesseract
        from PIL import Image
        params=params or {}
        img=Image.open(image_path)
        data=pytesseract.image_to_data(img, lang=lang, output_type=pytesseract.Output.DICT)
        words=[]; confs=[]; texts=[]
        n=len(data.get('text',[]))
        for i in range(n):
            txt=(data['text'][i] or '').strip()
            try: conf=float(data['conf'][i])
            except Exception: conf=-1.0
            if txt:
                texts.append(txt)
                if conf>=0: confs.append(conf)
                words.append({'text':txt,'conf':conf,'left':data['left'][i],'top':data['top'][i],'width':data['width'][i],'height':data['height'][i],'block_num':data.get('block_num',[None]*n)[i],'line_num':data.get('line_num',[None]*n)[i],'word_num':data.get('word_num',[None]*n)[i]})
        raw=' '.join(texts)
        mean=sum(confs)/len(confs) if confs else None
        return {'engine':self.name,'available':True,'status':'ok','raw_text':raw,'mean_confidence':mean,'word_count':len(words),'words':words,'warnings':[]}
''')

w(os.path.join(base,'engines','easyocr_engine.py'), r'''
from __future__ import annotations
from typing import Dict, Any
from .base import OCREngine
class EasyOCREngine(OCREngine):
    name='easyocr'
    def available(self)->bool:
        try:
            import easyocr  # noqa
            return True
        except Exception:
            return False
    def version(self)->str:
        try:
            import easyocr
            return getattr(easyocr,'__version__','installed')
        except Exception:
            return 'unavailable'
    def run(self, image_path: str, lang: str='en', params: Dict[str,Any]|None=None) -> Dict[str,Any]:
        if not self.available():
            return {'engine':self.name,'available':False,'status':'unavailable','error':'easyocr not installed','raw_text':'','mean_confidence':None,'word_count':0,'words':[],'warnings':['easyocr not installed']}
        import easyocr
        reader=easyocr.Reader(['en'], gpu=False)
        res=reader.readtext(image_path, detail=1)
        words=[]; texts=[]; confs=[]
        for bbox,text,conf in res:
            xs=[p[0] for p in bbox]; ys=[p[1] for p in bbox]
            left=min(xs); top=min(ys); w=max(xs)-min(xs); h=max(ys)-min(ys)
            words.append({'text':text,'conf':float(conf),'left':left,'top':top,'width':w,'height':h})
            texts.append(text); confs.append(float(conf))
        return {'engine':self.name,'available':True,'status':'ok','raw_text':' '.join(texts),'mean_confidence':(sum(confs)/len(confs) if confs else None),'word_count':len(words),'words':words,'warnings':[]}
''')

w(os.path.join(base,'engines','paddle_engine.py'), r'''
from __future__ import annotations
from typing import Dict, Any
from .base import OCREngine
class PaddleOCREngine(OCREngine):
    name='paddleocr'
    def available(self)->bool:
        try:
            import paddleocr  # noqa
            return True
        except Exception:
            return False
    def version(self)->str:
        try:
            import paddleocr
            return getattr(paddleocr,'__version__','installed')
        except Exception:
            return 'unavailable'
    def run(self, image_path: str, lang: str='en', params: Dict[str,Any]|None=None) -> Dict[str,Any]:
        if not self.available():
            return {'engine':self.name,'available':False,'status':'unavailable','error':'paddleocr not installed','raw_text':'','mean_confidence':None,'word_count':0,'words':[],'warnings':['paddleocr not installed']}
        from paddleocr import PaddleOCR
        ocr=PaddleOCR(use_angle_cls=True, lang='en', show_log=False)
        res=ocr.ocr(image_path, cls=True)
        words=[]; texts=[]; confs=[]
        for page in (res or []):
            for line in (page or []):
                bbox,(text,conf)=line
                xs=[p[0] for p in bbox]; ys=[p[1] for p in bbox]
                left=min(xs); top=min(ys); w=max(xs)-min(xs); h=max(ys)-min(ys)
                words.append({'text':text,'conf':float(conf),'left':left,'top':top,'width':w,'height':h})
                texts.append(text); confs.append(float(conf))
        return {'engine':self.name,'available':True,'status':'ok','raw_text':' '.join(texts),'mean_confidence':(sum(confs)/len(confs) if confs else None),'word_count':len(words),'words':words,'warnings':[]}
''')

print('ocr/preprocess modules written')
