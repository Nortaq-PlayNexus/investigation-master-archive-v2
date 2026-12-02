
from __future__ import annotations
import hashlib, json, os, platform, sys, datetime
from dataclasses import dataclass, asdict
from typing import Any, Dict, Optional

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest().upper()

def utc_now() -> str:
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'

def env_info() -> Dict[str, Any]:
    info = {"python": sys.version, "platform": platform.platform()}
    try:
        import PIL; info["Pillow"] = PIL.__version__
    except Exception as e: info["Pillow_error"] = str(e)
    try:
        import cv2; info["opencv"] = cv2.__version__
    except Exception as e: info["opencv_error"] = str(e)
    try:
        import numpy; info["numpy"] = numpy.__version__
    except Exception as e: info["numpy_error"] = str(e)
    try:
        import fitz; info["pymupdf_fitz"] = getattr(fitz,'VersionBind','unknown')
    except Exception: pass
    try:
        import pymupdf; info["pymupdf"] = getattr(pymupdf,'__doc__','')
    except Exception: pass
    try:
        import pypdf; info["pypdf"] = pypdf.__version__
    except Exception: pass
    try:
        import pdfplumber; info["pdfplumber"] = pdfplumber.__version__
    except Exception: pass
    try:
        import pytesseract; info["pytesseract"] = pytesseract.__version__
    except Exception: pass
    return info

def write_json(path: str, obj: Any) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)

def read_json(path: str) -> Any:
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)
