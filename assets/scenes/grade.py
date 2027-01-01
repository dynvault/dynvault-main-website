# The colour finish of the finished pictures: saturation, then contrast and brightness.
# python3 grade.py in.png out.webp saturation contrast brightness      hero: 1.58 1.05 -4
import sys
import numpy as np
from PIL import Image
i,o=sys.argv[1:3];s,c,g=map(float,sys.argv[3:6]);m=Image.open(i);a=np.asarray(m).astype(float);r=a[...,:3]
L=(r@np.array([.299,.587,.114]))[...,None];r=np.clip((L+s*(r-L)-128)*c+128+g,0,255)
a=np.dstack([r,a[...,3:]]) if a.shape[2]==4 else r
Image.fromarray((a+.5).clip(0,255).astype('uint8'),m.mode).save(o,**({'quality':93,'method':6,'exact':True} if o.endswith('.webp') else {}))
