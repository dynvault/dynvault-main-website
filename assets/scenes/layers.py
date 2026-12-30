import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
a=sys.argv[sys.argv.index('--')+1:];which,out,scale,samp=a[0],a[1],float(a[2]),int(a[3])
reset();world('#dbe9f8',.62);bpy.context.scene.view_settings.view_transform='Standard';bpy.context.scene.view_settings.look='None';bpy.context.scene.view_settings.exposure=-.12;S=1.9
plate=[(-S,-S,.12),(-S,S,.12),(S,S,.12),(S,-S,1.25)]
pl=rpath(plate)
def inside(x,y,p=.12):
    if abs(x)>S-p or abs(y)>S-p:return False
    cx,cy=S-1.25,-S+1.25
    return not(x>cx and y<cy and (x-cx)**2+(y-cy)**2>(1.25-p)**2)
R=random.Random(4)
if which=='world':
    clay=mat('clay','#f3f7fb',.7);tree=mat('tree','#9fcdf5',.75);tr2=mat('t2','#78b9f2',.75);roof=mat('roof','#1b2b42',.55);road=mat('road','#c7d9ea',.8)
    extr('p',pl,-.16,0,clay,.03,px=False)
    # stepped contour hills
    for (hx,hy,hr,hn) in((-.9,.85,.84,7),(.3,1.3,.42,4)):
        for l in range(hn):
            r=hr*(1-l/hn)**.75;p=[(hx+(r*(1+.09*math.sin(3*t+hx+l*.25)+.05*math.sin(5*t+l*.3)))*math.cos(t),hy+(r*(1+.09*math.sin(3*t+hx+l*.25)+.05*math.sin(5*t+l*.3)))*math.sin(t)) for t in [k/64*2*math.pi for k in range(64)]]
            p=[(max(-S+.06,min(S-.06,x)),max(-S+.06,min(S-.06,y))) for x,y in p];extr('h',p,l*.085,(l+1)*.085,clay,.012,px=False)
    for x,y,w,l,h in((.75,.25,.42,.3,.34),(1.2,.45,.3,.3,.6),(1.3,-.05,.34,.24,.26),(1.2,1.3,.5,.34,.3)):
        box(x,y,0,w,l,h,clay,.015);box(x,y,h,w*.8,l*.8,.03,roof,.008)
    wire([(-1.75,-.5,.004),(-.6,-.35,.004),(.2,-.35,.004),(.55,-.1,.004),(.62,.7,.004),(1.75,.85,.004)],.045,road)
    for i in range(400):
        x,y=R.uniform(-1.7,1.6),R.uniform(-1.7,-.6)
        if inside(x,y,.2) and i<400:
            pass
    for i in range(9):
        for j in range(5):
            x,y=-1.6+i*.3,-1.62+j*.23
            if inside(x,y,.16):
                h=.13+R.random()*.06;ball(x,y,h+.05,.085,tree if (i+j)%3 else tr2,1.25);cyl(x,y,0,.014,h,roof,10)
if which=='hardware':
    M=boardmats(ts=1.6,sub='#0b1322');extr('p',pl,-.16,0,M['board'],.025,px=False)
    circuit(-S,-S,S,S,0,M,seed=11,chip=.95,center=(-.15,.15),dens=1.0,tw=.013,keep=inside)
    lf=mat('lf','#4e8cf5',.3,emit='#4e8cf5',es=1.2)
    c=[(p.x,p.y) for p in leafpts(0)];xs=[-(.15)+(x-288)/100*.42 for x,y in c];ys=[.15-(y-202)/100*.42 for x,y in c];extr('l',list(zip(xs,ys)),.05,.058,lf,.002,px=False)
    for x,y in((-1.35,-1.25),(-1.1,-1.25),(1.4,1.35),(1.4,1.1)):cyl(x,y,0,.1,.2,M['metal'],40,.01)
    box(-1.62,.9,0,.3,.7,.14,M['metal'],.015);box(-1.62,-.1,0,.26,.4,.12,mat('cn','#e8edf2',.5),.015)
if which=='network':
    sky=mat('sky','#8cc6f6',.5);wh=mat('wh','#ffffff',.45);ink=mat('ink','#0c1424',.4);gl=mat('gl','#ffffff',.4,emit='#ffffff',es=1.6);rg=mat('rg','#cfe6fb',.5)
    extr('p',pl,-.16,0,sky,.03,px=False)
    N=[(-1.3,1.25,.32),(1.2,1.2,.32),(-.05,.15,.85),(-1.25,-.55,.32),(-.35,-1.35,.32),(1.3,.1,.32),(.55,-.95,.32)]
    for x,y,h in N:
        big=h>.5;r=.3 if big else .17
        for k in range(1,4 if big else 3):
            q=r+k*(.16 if big else .1);wire([(x+q*math.cos(t),y+q*math.sin(t),.004) for t in [i/60*2*math.pi for i in range(60)] if inside(x+q*math.cos(t),y+q*math.sin(t),.05)],.008,rg)
        extr('d',rpath([(x-r,y-r,r*.2),(x-r,y+r,r*.2),(x+r,y+r,r*.2),(x+r,y-r,r*1.1)]),0,.12 if big else .09,wh,.015,px=False);cyl(x-r*.3,y+r*.3,.09,.018,h,ink,20);cyl(x-r*.3,y+r*.3,.09+h,.035,.07,gl,24,.01)
    X,Y,Z=N[2][0]-.09,N[2][1]+.09,.97
    for i,(x,y,h) in enumerate(N):
        if i==2:continue
        s=(x-.05,y+.05,.45);p=[]
        for k in range(41):
            t=k/40;p.append((s[0]+(X-s[0])*t,s[1]+(Y-s[1])*t,s[2]+(Z-s[2])*t+.55*math.sin(math.pi*t)))
        for q in p[1:-1:2]:
            ball(*q,.02,gl,1,10)
if which=='software':
    w=mat('w','#f7fafd',.4);pn=mat('pn','#ffffff',.35);ink=mat('ink','#0c1424',.4);az=mat('az','#3f82f2',.4);sk=mat('sk','#8cc6f6',.45);gy=mat('gy','#d3e0ed',.5)
    extr('p',pl,-.16,0,w,.03,px=False)
    rr=lambda x,y,W,H,r,z0,z1,m,b=.008:extr('r',rpath([(x,y,r),(x,y+H,r),(x+W,y+H,r),(x+W,y,r)]),z0,z1,m,b,px=False)
    rr(-1.7,-1.7,.62,3.4,.07,0,.06,ink)
    for i in range(6):rr(-1.55,1.25-i*.3,.32 if i else .18,.09,.04,.06,.075,sk if i==1 else mat(f'k{i}','#3a4b66',.5),.004)
    rr(-.92,.5,1.72,1.2,.07,0,.09,pn);rr(.95,.5,.75,1.2,.07,0,.09,az)
    pts=[(-.8+i*.075,.75+.28*(.5+.5*math.sin(i*.45))+i*.018+.05*math.sin(i*1.7),.115) for i in range(21)];wire(pts,.022,az)
    for i in(5,12,20):cyl(pts[i][0],pts[i][1],.09,.05,.06,ink,28,.008)
    rr(1.1,1.1,.45,.45,.22,.09,.15,pn);rr(1.08,.68,.46,.08,.04,.09,.105,pn,.004);rr(1.08,.84,.3,.08,.04,.09,.105,sk,.004)
    rr(-.92,-.75,1.25,1.08,.07,0,.09,pn)
    for i,h in enumerate((.35,.55,.42,.78,.62,.9)):rr(-.8+i*.18,-.65,.11,h,.03,.09,.13+h*.12,az if i in(3,5) else sk)
    rr(.48,-.75,1.0,1.08,.07,0,.09,pn)
    for i in range(3):
        rr(.6,.05-i*.29,.38,.08,.04,.09,.105,gy,.004);rr(1.08,.03-i*.29,.26,.13,.065,.09,.115,az if i!=1 else gy,.004);cyl(1.27 if i!=1 else 1.145,.095-i*.29,.115,.05,.025,pn,28,.006)
    rr(-.92,-1.68,1.55,.76,.07,0,.09,pn)
    for i,(ww,m) in enumerate(((.9,ink),(1.25,gy),(.7,sk))):rr(-.8,-1.12-i*.19,ww,.08,.04,.09,.105,m,.004)
area((-5,-3,7),(0,0,0),3,'#ffffff',620);area((5,-5,4),(0,0,0),3,'#cfe5fb',160);area((3,6,3),(0,0,0),2,'#78b9f2',200)
d=Vector((1,-1,.86)).normalized()*20
cam(tuple(d),(0,0,.1),ortho=6.1)
render(out,int(1800*scale),int(1500*scale),samp,True)
