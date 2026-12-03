from PIL import Image, ImageEnhance
import numpy as np, sys
ang=float(sys.argv[1]); H=float(sys.argv[2]); right=float(sys.argv[3]); top=float(sys.argv[4]); out=sys.argv[5]
a=Image.open(sys.argv[6] if len(sys.argv)>6 else 'u42.png').convert('RGB')
a=ImageEnhance.Contrast(a).enhance(1.05); a=ImageEnhance.Color(a).enhance(1.05)
A=np.asarray(a).astype(np.float32); bg=np.median(A[:200,:200].reshape(-1,3),0); A=np.clip(A/bg*255,0,255).astype(np.uint8)
r=Image.fromarray(A).rotate(ang,resample=Image.BICUBIC,expand=True,fillcolor=(255,255,255))
R=np.asarray(r); m=(255-R.min(2))>14; ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
print('bbox',x0,y0,x1,y1,'size',x1-x0,y1-y0)
s=H/(y1-y0); r=r.resize((int(r.width*s),int(r.height*s)),Image.LANCZOS)
ox=int(right-x1*s); oy=int(top-y0*s); print('content x from',ox+x0*s,'to',right,'y',top,'to',top+H)
q=np.asarray(r).astype(np.float32)/255.
cream=np.array([243,240,234],np.float32)/255.; C=np.ones((2000,2000,3),np.float32)*cream
h,w=q.shape[:2]; xa,ya=max(ox,0),max(oy,0); xb,yb=min(ox+w,2000),min(oy+h,2000)
C[ya:yb,xa:xb]*=q[ya-oy:yb-oy,xa-ox:xb-ox]
Image.fromarray((C*255+.5).astype(np.uint8)).save(out,quality=95)
