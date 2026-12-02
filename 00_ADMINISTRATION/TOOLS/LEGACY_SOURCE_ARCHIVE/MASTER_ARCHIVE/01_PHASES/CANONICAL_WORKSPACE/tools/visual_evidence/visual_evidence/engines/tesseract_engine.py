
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
