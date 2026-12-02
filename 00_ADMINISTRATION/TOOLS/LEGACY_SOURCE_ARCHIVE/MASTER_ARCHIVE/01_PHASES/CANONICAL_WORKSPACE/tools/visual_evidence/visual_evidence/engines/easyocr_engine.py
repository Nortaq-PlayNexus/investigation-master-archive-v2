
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
