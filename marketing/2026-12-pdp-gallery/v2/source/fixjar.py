# Rebuild the jar base corner the original photo cropped (mirror of the visible lower corner across the jar axis,
# label continued along the axis), then tone the jar to match the hero packshot label.
from PIL import Image, ImageFilter; import numpy as np, sys
from scipy import ndimage as nd
A=np.asarray(Image.open('u42.png').convert('RGB')).astype(np.float32)
bg=np.median(A[:200,:200].reshape(-1,3),0); A=np.clip(A/bg*255,0,255)
lab=np.load('lab.npy')
H,W=A.shape[:2]; EXT=400; W2=W+EXT
B=np.full((H,W2,3),255,np.float32); B[:,:W]=A
k=0.628; c_mid=1462.6           # jar axis line y = k x + c_mid
ax=np.array([1,k])/np.hypot(1,k)
X0=4290.
y0,y1=3150,3900
yy,xx=np.mgrid[y0:y1,X0-40:W2].astype(np.float32)
face=4226-1.554*(xx-4020)
fn=np.array([1.554,1.])/np.hypot(1.554,1)
u=((face-yy)*1.0)*fn[1]          # inward distance from face line, measured along its normal (approx)
# mirror across the axis line
d=(yy-(k*xx+c_mid))/np.hypot(1,k); nrm=np.array([-k,1])/np.hypot(1,k)
mx=xx-2*d*nrm[0]; my=yy-2*d*nrm[1]
# along-axis back to the X0 column
t=(xx-X0)/ax[0]; sx=np.where(xx>X0,xx-t*ax[0],xx); sy=np.where(xx>X0,yy-t*ax[1],yy)
def samp(px,py): return np.stack([nd.map_coordinates(A[...,i],[py,np.clip(px,0,W-1)],order=1,cval=255) for i in range(3)],-1)
fd=np.array([1,-1.554])/np.hypot(1,1.554); SH=330.
M=samp(xx-SH*fd[0],yy-SH*fd[1]); S_=samp(sx,sy)
# geometric silhouette: upper wall, base face, rounded corner
up=2696+0.628*(xx-3300)
dup=(yy-up)/np.hypot(1,0.628); dfc=(face-yy)/np.hypot(1,1.554)*1.554*0+ (4226-1.554*(xx-4020)-yy)/np.hypot(1,1.554)*1.0
r=55.
Mx=np.array([[-0.628,1],[1.554,1]]); rhs=np.array([2696-0.628*3300 + r*np.hypot(1,0.628), 4226+1.554*4020 - r*np.hypot(1,1.554)])
cc=np.linalg.solve(Mx,rhs)
t1=(xx-cc[0])+(yy-cc[1])*0.628; t2=(xx-cc[0])-(yy-cc[1])*1.554
cor=(t1>0)&(t2>0)
al=np.clip(np.minimum(dup,dfc)/1.5+0.5,0,1)
al=np.where(cor,np.clip((r-np.hypot(xx-cc[0],yy-cc[1]))/1.5+0.5,0,1),al)[...,None]
# subtle rim on the new silhouette edges, like clear plastic
edge=np.where(cor,r-np.hypot(xx-cc[0],yy-cc[1]),np.minimum(dup,dfc))
rim=(np.clip(1-np.abs(edge-5)/5,0,1)*0.10)[...,None]
wl=np.clip((u-195)/20,0,1)[...,None]      # 0 in plastic band, 1 in label
N=M*(1-wl)+S_*wl
N=N*(1-rim)
N=N*al+255*(1-al)
seam=np.clip((xx-(X0-30))/30,0,1)[...,None]
orig=B[y0:y1,int(X0-40):W2]
B[y0:y1,int(X0-40):W2]=orig*(1-seam)+N*seam
Image.fromarray((B[2800:4900,3300:4720]+.5).astype(np.uint8)).resize((710,1050)).save('fixcheck.jpg')
# jar mask for toning: label 6 + rebuilt area, feathered
jm=np.zeros((H,W2),bool); jm[:,:W]=lab==6
reb=np.zeros((H,W2),bool); reb[y0:y1,int(X0-40):W2]=(N.min(-1)<245)&(seam[...,0]>0); jm|=reb
jm=nd.binary_closing(jm,iterations=8); jm=nd.binary_dilation(jm,iterations=6)
jf=np.asarray(Image.fromarray((jm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32)[...,None]/255
lo=np.array([45,51,50.]); hi=np.array([247,241,226.]); tlo=np.array([15,27,25.]); thi=np.array([244,240,232.])
f=np.clip((B-lo)/(hi-lo),0,None); f=np.where(f<1,f**0.75,f)
T=np.clip(f*(thi-tlo)+tlo,0,255)
# local contrast for a crisper, studio look
Ti=Image.fromarray(T.astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=18,percent=35,threshold=2)); T=np.asarray(Ti).astype(np.float32)
# take the yellow cast out of the clear plastic (bright pixels), keep the cream label boxes
L=T.mean(-1,keepdims=True); wy=np.clip((L-150)/40,0,1)*0.45
T=T*(1-wy)+L*wy
T=np.where(B>=250,B,T)
O=B*(1-jf)+T*jf
Image.fromarray((O+.5).astype(np.uint8)).save('u42f.png')
Image.fromarray((O[2800:4900,3300:4720]+.5).astype(np.uint8)).resize((710,1050)).save('fixcheck2.jpg')
