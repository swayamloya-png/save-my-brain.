from PIL import Image, ImageEnhance, ImageFilter
import numpy as np, sys, json
from scipy import ndimage
a=Image.open('u42.png').convert('RGB')
a=ImageEnhance.Contrast(a).enhance(1.05); a=ImageEnhance.Color(a).enhance(1.05)
A=np.asarray(a).astype(np.float32)/255.
bgv=np.median(A[:200,:200].reshape(-1,3),0); A=np.clip(A/bgv,0,1)
lab=np.load('lab.npy'); objs=ndimage.find_objects(lab)
cream=np.array([243,240,234],np.float32)/255.
C=np.ones((2000,2000,3),np.float32)*cream
def piece(i,pad=40):
    sl=objs[i-1]; y0,y1=max(sl[0].start-pad,0),min(sl[0].stop+pad,A.shape[0]); x0,x1=max(sl[1].start-pad,0),min(sl[1].stop+pad,A.shape[1])
    m=(lab[y0:y1,x0:x1]==i); m=ndimage.binary_dilation(m,iterations=10).astype(np.float32); m=ndimage.gaussian_filter(m,4)
    p=1-m[...,None]*(1-A[y0:y1,x0:x1]); return p
def place(p,scale,cx,cy,rot=0):
    im=Image.fromarray((p*255).astype(np.uint8)); w,h=im.size
    im=im.resize((max(1,int(w*scale)),max(1,int(h*scale))),Image.LANCZOS)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True,fillcolor=(255,255,255))
    q=np.asarray(im).astype(np.float32)/255.; h,w=q.shape[:2]; x0,y0=int(cx-w/2),int(cy-h/2)
    xa,ya=max(x0,0),max(y0,0); xb,yb=min(x0+w,2000),min(y0+h,2000)
    C[ya:yb,xa:xb]*=q[ya-y0:yb-y0,xa-x0:xb-x0]
cfg=json.load(open(sys.argv[1]))
js=cfg['jar']; place(piece(6),js['s'],js['cx'],js['cy'],js.get('r',0))
for c in cfg['caps']: place(piece(c['i']),c['s'],c['cx'],c['cy'],c.get('r',0))
Image.fromarray((np.clip(C,0,1)*255+.5).astype(np.uint8)).save(sys.argv[2],quality=95)
