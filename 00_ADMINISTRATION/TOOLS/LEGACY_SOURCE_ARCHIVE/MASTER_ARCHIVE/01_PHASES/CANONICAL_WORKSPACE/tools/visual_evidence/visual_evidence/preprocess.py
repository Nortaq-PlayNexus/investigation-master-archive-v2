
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
