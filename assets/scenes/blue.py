# Turns the green solder mask in the SHASTRA cutaway blue, like the boards in the other pictures. Only green pixels change.
# python3 blue.py in.webp out.webp
import sys
import numpy as np
from PIL import Image,ImageFilter
m=Image.open(sys.argv[1]).convert('RGBA');a=np.asarray(m).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
k=np.clip((g-np.maximum(r,b)-1)/5,0,1);h,w=k.shape;y,x=np.mgrid[0:h,0:w];k*=(x>w*.36)&(x<w*.66)&(y>h*.2)&(y<h*.56)
k=np.asarray(Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)/255
lo=np.minimum(r,b);e=np.maximum(g-lo,0) # how green a pixel is, over its grey part
n=np.dstack([lo*.8+e*.14,lo+e*.85,lo+e*2.7]);a[...,:3]=a[...,:3]*(1-k[...,None])+np.clip(n,0,255)*k[...,None]
Image.fromarray((a+.5).clip(0,255).astype('uint8'),'RGBA').save(sys.argv[2],quality=93,method=6,exact=True)
