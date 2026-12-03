from PIL import Image, ImageFilter, ImageDraw; import numpy as np, sys
ph=Image.open(sys.argv[1]).convert('RGB'); cov=Image.open('cover.png').convert('RGB')
BW=int(sys.argv[2]); ang=float(sys.argv[3]); cx=int(sys.argv[4]); top=int(sys.argv[5])
bh=int(BW*1414/1000); c=cov.resize((BW,bh),Image.LANCZOS)
C=np.asarray(c).astype(np.float32)
# paper: grain + soft light falloff from top-left (matches the photo's light)
rng=np.random.default_rng(3); C+=rng.normal(0,2.2,C.shape[:2])[...,None]
yy,xx=np.mgrid[0:bh,0:BW]/max(BW,bh); C*=(1.0-0.07*(xx+yy)/2)[...,None]
# match the photo's warm white balance a touch
C*=np.array([1.0,0.985,0.965])
c=Image.fromarray(np.clip(C,0,255).astype(np.uint8))
m=Image.new('L',(BW,bh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,BW-1,bh-1],radius=max(3,BW//220),fill=255)
pad=200; big=Image.new('RGBA',(BW+2*pad,bh+2*pad),(0,0,0,0)); cc=c.convert('RGBA'); cc.putalpha(m); big.paste(cc,(pad,pad),cc)
big=big.rotate(ang,resample=Image.BICUBIC,expand=False)
al=big.split()[3]
# shadow: tight contact + soft cast, toward bottom-right
W,H=ph.size; P=np.asarray(ph).astype(np.float32)/255
ox=cx-big.width//2; oy=top-pad
def shadow(off,blur,strength):
    s=Image.new('L',(W,H),0); s.paste(al,(ox+off[0],oy+off[1]),al); s=s.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(s).astype(np.float32)/255*strength
sh=1-(shadow((26,34),38,0.38)+shadow((6,8),7,0.22)); sh=np.clip(sh,0,1)
P*=sh[...,None]
out=Image.fromarray((P*255+.5).astype(np.uint8)); out.paste(big.convert('RGB'),(ox,oy),al)
x0,y0,x1,y1=[int(v) for v in sys.argv[6].split(',')]
out=out.crop((x0,y0,x1,y1)); out.save(sys.argv[7],quality=94); print(out.size)
