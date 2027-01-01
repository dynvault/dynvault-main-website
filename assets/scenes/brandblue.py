# Brings every blue in a finished picture to the brand's Cornflower hue (#4E8AF7). Other colours stay as they are.
# python3 brandblue.py in out.webp      Run once per picture: assets/images/crafts, technology and shastra are done.
import sys
import numpy as np
from PIL import Image
BRAND=219;KEEP=.25 # how much of a blue's own difference in hue remains, so materials keep their depth
i,o=sys.argv[1:3];m=Image.open(i);a=np.asarray(m).astype(float);r=a[...,:3]/255
V=r.max(2);C=V-r.min(2);c=np.where(C==0,1,C);R,G,B=r[...,0],r[...,1],r[...,2]
h=60*np.where(V==R,((G-B)/c)%6,np.where(V==G,(B-R)/c+2,(R-G)/c+4))
# full effect between 195 and 245 degrees, none below 170 and above 265
w=np.clip(np.minimum((h-170)/25,(265-h)/20),0,1)*(C>0);h=h+w*(BRAND+(h-BRAND)*KEEP-h)
k=lambda n:(n+h/60)%6;f=lambda n:V-C*np.clip(np.minimum(k(n),4-k(n)),0,1)
L0=r@np.array([.2126,.7152,.0722]);r=np.dstack([f(5),f(3),f(1)]);L1=r@np.array([.2126,.7152,.0722])
r=np.clip(r+(L0-L1)[...,None]*.6,0,1)*255 # the brand blue is darker than sky: give most of the lightness back
if a.shape[2]==4:r=np.dstack([r,a[...,3:]])
Image.fromarray((r+.5).astype('uint8'),m.mode).save(o,quality=93,method=6,exact=True)
