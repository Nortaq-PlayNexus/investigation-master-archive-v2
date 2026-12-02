
from __future__ import annotations
from typing import Dict, Any

class OCREngine:
    name = 'base'
    def available(self) -> bool: return False
    def version(self) -> str: return 'unknown'
    def run(self, image_path: str, lang: str='eng', params: Dict[str,Any]|None=None) -> Dict[str,Any]:
        raise NotImplementedError
