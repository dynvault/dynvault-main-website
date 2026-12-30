import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
a=sys.argv[sys.argv.index('--')+1:];which,out,scale,samp=a[0],a[1],float(a[2]),int(a[3])
s=reset();R=random.Random(8)
def bg(c1,c2):
    w=mat('bg','#000000',1);t=w.node_tree;em=t.nodes.new('ShaderNodeEmission');tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=hexc(c1);cr.color_ramp.elements[1].color=hexc(c2)
    t.links.new(tc.outputs['Window'],sp.inputs[0]);t.links.new(sp.outputs['Y'],cr.inputs[0]);t.links.new(cr.outputs[0],em.inputs[0]);t.links.new(em.outputs[0],t.nodes['Material Output'].inputs['Surface']);return w
if which=='hardware':
    world('#0a1424',.5);s.view_settings.exposure=.3;M=boardmats(ts=1.15,sub='#0a1322');box(0,0,-.16,9,9,.16,M['board'],.02)
    circuit(-3.2,-3.2,3.2,3.2,0,M,seed=21,chip=1.15,dens=1.0,tw=.0095)
    lf=mat('lf','#4e8cf5',.25,emit='#2f7bf5',es=1.1);c=[(p.x,p.y) for p in leafpts(0)];extr('l',[((x-288)/100*.5,-(y-202)/100*.5) for x,y in c],.05,.06,lf,.002,px=False)
    area((-3,2.5,2.4),(0,0,0),1.2,'#cfe5ff',150,4);area((3,3,1.2),(0,0,0),.8,'#4e8cf5',150,4);area((0,-3,3),(0,0,0),2,'#ffffff',30)
    cam((-1.35,-3.0,1.75),(.02,.02,.02),lens=58,f=.9,focus=(0,-.15,.05))
if which=='network':
    world('#0c1d36',.7);s.view_settings.exposure=.35
    g=mat('ground','#1b4270',.62,0,coat=.15);n=220;L=26;bm=bmesh.new()
    from mathutils import noise
    H=lambda x,y:(noise.noise(Vector((x*.16,y*.16,3.1)))*1.9+noise.noise(Vector((x*.4,y*.4,7)))*.42)*min(1,.35+abs(y+9)/11)
    st=lambda h:(lambda q:(math.floor(q)+min(1,(q%1)*5))*.16)(h/.16)
    V=[[bm.verts.new((x,y,st(H(x,y)))) for y in [-10+L*j/n for j in range(n+1)]] for x in [-L/2+L*i/n for i in range(n+1)]]
    for i in range(n):
        for j in range(n):bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    _obj=globals()['_obj'] if '_obj' in globals() else None
    import lib;lib._obj(bm,0,0,0,g)
    wh=mat('wh','#ffffff',.4);gl=mat('gl','#bfe0ff',.4,emit='#9ed0ff',es=14);dt=mat('dt','#bfe0ff',.4,emit='#8cc6f6',es=6)
    N=[];
    for i in range(400):
        x,y=R.uniform(-7,7),R.uniform(-7,11)
        if all((x-p)**2+(y-q)**2>5.2 for p,q,_ in N) and len(N)<24:N.append((x,y,H(x,y)))
    for x,y,z in N:
        z=st(z);cyl(x,y,z-.05,.05,.75,wh,20);ball(x,y,z+.78,.11,gl)
        for k in(1,2):
            q=.32*k;wire([(x+q*math.cos(t),y+q*math.sin(t),H(x+q*math.cos(t),y+q*math.sin(t))+.13) for t in [i/50*2*math.pi for i in range(50)]],.012,dt,True)
    E=set()
    for i,p in enumerate(N):
        for j in sorted(range(len(N)),key=lambda j:(N[j][0]-p[0])**2+(N[j][1]-p[1])**2)[1:3]:E.add((min(i,j),max(i,j)))
    for i,j in E:
        A=Vector((N[i][0],N[i][1],st(N[i][2])+.78));B=Vector((N[j][0],N[j][1],st(N[j][2])+.78));l=(B-A).length;k=int(l/.14)
        for q in range(1,k):t=q/k;p=A.lerp(B,t);p.z+=l*.22*math.sin(math.pi*t)*1.1;ball(*p,.026,dt,1,8)
    bpy.ops.mesh.primitive_plane_add(size=90,location=(0,17,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(bg('#6fb6f2','#0b1a30'))
    area((-9,8,7),(0,0,0),5,'#8cc6f6',2600);area((6,-6,8),(0,0,0),5,'#4e8cf5',700)
    cam((0,-11.5,5.4),(0,1.5,.9),lens=42,f=1.4,focus=(0,-2,.8))
if which=='software':
    s.view_settings.view_transform='Standard';s.view_settings.look='None';world('#e6f2fd',.75)
    def panel(z,seed,m,rows,ac):
        O=[extr('p',rpath([(-1.5,-1.9,.08),(-1.5,1.9,.08),(1.5,1.9,.08),(1.5,-1.9,.7)]),-.03,.03,m,.012,px=False)];r=random.Random(seed);y=1.55
        O.append(extr('t',rpath([(-1.25,y-.02,.05),(-1.25,y+.12,.05),(-.35,y+.12,.05),(-.35,y-.02,.05)]),.03,.045,ac[0],.003,px=False));y-=.42
        for i in range(rows):
            x=-1.25+.22*r.choice([0,1,1,2,2,3])
            for k in range(r.choice([1,2,2,3])):
                w=r.choice([.25,.4,.6,.85]);w=min(w,1.15-x)
                if w<.12:break
                O.append(extr('b',rpath([(x,y,.045),(x,y+.1,.045),(x+w,y+.1,.045),(x+w,y,.045)]),.03,.045,r.choice(ac),.003,px=False));x+=w+.1
            y-=.235
        e=group(O);e.location=z;e.rotation_euler=(math.radians(82),math.radians(0),math.radians(-34));return e
    w=mat('w','#ffffff',.3,coat=.3);ink=mat('ink','#0b1322',.25,coat=.6);sk=mat('sk','#7dbdf5',.25,coat=.5);az=mat('az','#3f82f2',.35,emit='#3f82f2',es=.35);b2=mat('b2','#8cc6f6',.4,emit='#8cc6f6',es=.4);gy=mat('gy','#40526e',.5);wt=mat('wt','#ffffff',.4,emit='#ffffff',es=.5);lg=mat('lg','#d5e3f0',.5)
    panel((-1.35,1.9,.35),1,sk,12,[wt,wt,mat('s2','#b9dcfa',.4)]);panel((-.1,0,0),2,ink,13,[az,b2,gy,wt,gy]);panel((1.25,-1.75,-.45),3,w,9,[ink,lg,az,lg])
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,14,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(bg('#f6fafe','#a9d3f8'))
    area((-6,-7,7),(0,0,0),3,'#ffffff',900);area((6,1,3),(0,0,0),2,'#78b9f2',260)
    cam((.35,-12.6,1.0),(.35,0,-.1),lens=55,f=2.2,focus=(0,-.4,0))
if which=='product':
    s.view_settings.view_transform='Standard';s.view_settings.look='None';world('#eaf3fc',.5);s.view_settings.exposure=-.15
    fl=mat('fl','#eef4fa',.42);bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object
    o.data.materials.append(fl);o.scale=(60,60,1)
    bpy.ops.mesh.primitive_plane_add(size=90,location=(0,16,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(bg('#f3f8fd','#b5d9f9'))
    ink=mat('ink','#0b1322',.35);clay=mat('clay','#c3d2e2',.95);grain(clay,40,.5);foam=mat('foam','#78b9f2',.8);wh=mat('wh','#ffffff',.3,coat=.3);gl=mat('gl','#2f78f3',.08,trans=.5,ior=1.35,emit='#2f7bf5',es=.35,coat=1);cr=mat('cr','#78b9f2',.4,emit='#78b9f2',es=2.5)
    for i,x in enumerate((-3.3,-1.15,1.1,3.45)):
        O=[]
        if i==0:
            for z in(-.3,0,.3):
                O.append(wire([(*P(*p),z) for p in rpath(BODY)],.018,ink,True));O.append(wire([(*P(*p),z) for p in leafpts()],.018,cr,True))
            pts=rpath(BODY)
            for p in pts[::9]:O.append(wire([(*P(*p),-.3),(*P(*p),.3)],.012,ink))
        elif i==1:
            for k in range(9):O.append(extr('s',rpath(BODY),-.36+k*.08,-.36+k*.08+.072,clay,.006,offset=.02*(k%2)))
        elif i==2:O.append(extr('b',rpath(BODY),-.36,.36,foam,.05))
        else:
            O+=[extr('b',rpath(BODY),-.36,-.03,wh,.035),extr('f',rpath(BODY),.03,.36,wh,.035),extr('c',rpath(BODY),-.05,.05,cr,.004,offset=.035),extr('l',leafpts(),-.3,.34,gl,.045,seg=6)]
        e=group(O);e.rotation_euler=(math.pi/2,0,math.radians(-34));e.location=(x,(i-1.5)*-.75,1.755)
    area((-6,-6,8),(0,0,1),2.5,'#ffffff',900);area((7,2,4),(0,0,1),2,'#78b9f2',260)
    cam((.25,-15.5,3.2),(.25,0,1.7),lens=46,f=3.5,focus=(2.5,-1,1.7))
render(out,int(1800*scale),int(1350*scale),samp)
