# Divides the empty set out of each picture, then fades the outer edge to pure white.
import sys,os
import numpy as np
from PIL import Image,ImageFilter
D=sys.argv[1]
def L(n):return np.asarray(Image.open(D+n+'.png').convert('RGB')).astype(float)/255
p=L('plate');p=np.asarray(Image.fromarray((p*255).astype('uint8')).filter(ImageFilter.GaussianBlur(p.shape[1]//40))).astype(float)/255
h,w=p.shape[:2];y,x=np.mgrid[0:h,0:w];e=np.minimum.reduce([x/w,1-x/w,y/h,1-y/h]);f=np.clip(e/.09,0,1)[...,None];f=f*f*(3-2*f)
for n in('board','pins','glass','wood'):
    if not os.path.exists(D+n+'.png'):continue
    q=np.clip(L(n)/p,0,1);q=np.clip(q*1.012,0,1);q=1-(1-q)*f
    Image.fromarray((q*255+.5).astype('uint8')).save(D+n+'-c.png')
