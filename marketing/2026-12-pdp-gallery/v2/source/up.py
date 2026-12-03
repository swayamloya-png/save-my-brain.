import ncnn, numpy as np, sys, time
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
net=ncnn.Net(); net.opt.use_vulkan_compute=False; net.opt.num_threads=4
net.load_param('z/models/realesrgan-x4plus.param'); net.load_model('z/models/realesrgan-x4plus.bin')
im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255.
H,W,_=im.shape; T=192; P=12; out=np.zeros((H*4,W*4,3),np.float32); t0=time.time()
for y in range(0,H,T):
  for x in range(0,W,T):
    y0,x0=max(y-P,0),max(x-P,0); y1,x1=min(y+T+P,H),min(x+T+P,W)
    tile=np.ascontiguousarray(im[y0:y1,x0:x1].transpose(2,0,1))
    ex=net.create_extractor(); ex.input('data',ncnn.Mat(tile))
    _,o=ex.extract('output'); o=np.array(o).transpose(1,2,0)
    oy,ox=(y-y0)*4,(x-x0)*4; th,tw=min(T,H-y)*4,min(T,W-x)*4
    out[y*4:y*4+th,x*4:x*4+tw]=o[oy:oy+th,ox:ox+tw]
  print('row',y,round(time.time()-t0),flush=True)
Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8)).save(dst)
