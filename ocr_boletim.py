import fitz, numpy as np, pytesseract, json, sys
from PIL import Image
from scipy import ndimage
pytesseract.pytesseract.tesseract_cmd=r'C:\Program Files\Tesseract-OCR\tesseract.exe'
sys.stdout.reconfigure(encoding='utf-8')
d=fitz.open('boletim13_2026.pdf')
out=[]
for i in range(1,len(d)):
    pix=d[i].get_pixmap(dpi=200)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    a=np.asarray(im).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    W,H=im.size
    # header: top-right region, light text on map -> invert-ish ocr
    hdr=im.crop((int(W*.35),0,W,int(H*.2)))
    ht=pytesseract.image_to_string(hdr.convert('L'),config='--psm 6').strip().replace('\n',' | ')
    # icons restricted to map area (above legend/footer), exclude legend box (bottom-left)
    green=(g>150)&(r<110)&(b<90)
    red=(r>190)&(g<60)&(b<60)
    pts=[]
    for name,mask in (('propria',green),('impropria',red)):
        mask=ndimage.binary_closing(mask,iterations=3)
        lab,n=ndimage.label(mask)
        for k,sl in enumerate(ndimage.find_objects(lab)):
            h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
            area=(lab[sl]==k+1).sum()
            if 40<=h<=110 and 40<=w<=110 and area>600:
                y=(sl[0].start+sl[0].stop)//2; x=sl[1].stop
                # skip legend (bottom-left)
                if x<W*.35 and y>H*.78: continue
                pts.append((name,x,y,sl[1].start,sl[0].start,h))
    res=[]
    for name,x,y,x0,y0,h in pts:
        crop=im.crop((x+5,y0-5,min(W,x+int(W*.45)),y0+h+5))
        t=pytesseract.image_to_string(crop.convert('L'),config='--psm 7').strip()
        res.append({'status':name,'label':t,'x':x0,'y':y0})
    out.append({'page':i+1,'header':ht,'points':res})
    print(i+1,ht[:80],[(p['status'][:3],p['label']) for p in res],flush=True)
json.dump(out,open('ocr_raw.json','w'),ensure_ascii=False,indent=1)
