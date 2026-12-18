from rapidocr_onnxruntime import RapidOCR
import pymupdf, numpy as np, json, re, gc, os
# 記憶體守則 (2026-12-17 OOM 事故)：整頁高 dpi OCR 會衝到數 GB。
# 一律用 ocr_safe.sh 跑，逐頁釋放，dpi 用環境變數可調。
DPI = int(os.environ.get("OCR_DPI", "200"))
ocr=RapidOCR()
d=pymupdf.open("tsai.pdf")
out={}
for pno in range(1, d.page_count+1):
    pg=d[pno-1]; r=pg.rect
    clip=pymupdf.Rect(r.x0+0.65*r.width, r.y0+0.0*r.height, r.x0+0.99*r.width, r.y0+0.09*r.height)
    pix=pg.get_pixmap(dpi=DPI, clip=clip)
    img=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n)
    res,_=ocr(img, box_thresh=0.2, unclip_ratio=2.0, text_score=0.2)
    txts=[t[1] for t in res] if res else []
    out[pno]=txts
    del pix, img
    gc.collect()
    if pno%40==0: print("...",pno, flush=True)
json.dump(out, open("folios.json","w"))
print("done", len(out))
