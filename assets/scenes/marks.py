# The Dynvault mark in different materials.
# blender -b -P marks.py -- hero|solid|data|board|pins|glass|wood|plate wide|tall out.png scale samples
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from lib import _obj
from pcb import *
from functools import lru_cache
a=sys.argv[sys.argv.index('--')+1:];kind,shape,out,scale,samp=a[0],a[1],a[2],float(a[3]),int(a[4]);wide=shape=='wide'
s=reset();s.cycles.max_bounces=12;s.cycles.adaptive_threshold=.01;R=random.Random(4)
def noise(m,sc,st,dist=.01,scale=3):
    t=m.node_tree;n=t.nodes.new('ShaderNodeTexNoise');mp=t.nodes.new('ShaderNodeMapping');tc=t.nodes.new('ShaderNodeTexCoord');mp.inputs['Scale'].default_value=sc;n.inputs['Scale'].default_value=scale;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist
    t.links.new(tc.outputs['Object'],mp.inputs['Vector']);t.links.new(mp.outputs['Vector'],n.inputs['Vector']);t.links.new(n.outputs['Fac'],b.inputs['Height']);t.links.new(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal']);return n
def inside(poly,x,y):
    c=False;n=len(poly);j=n-1
    for i in range(n):
        a,b=poly[i],poly[j]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:c=not c
        j=i
    return c
def dist(poly,x,y):
    d=9
    for i in range(len(poly)):
        a,b=poly[i-1],poly[i];vx,vy=b[0]-a[0],b[1]-a[1];L=vx*vx+vy*vy or 1e-9;k=max(0,min(1,((x-a[0])*vx+(y-a[1])*vy)/L));d=min(d,math.hypot(x-a[0]-k*vx,y-a[1]-k*vy))
    return d
BP=[P(*p) for p in rpath(BODY)];LP=[P(*p) for p in leafpts(3)]
def hero_board(x0,y0,x1,y1):
    b=Board(x0,y0,x1,y1,lambda x,y,m:x0+m<x<x1-m and y0+m<y<y1-m,5)
    b.ic(-.04,-.34,10,.055,'DYNVAULT');b.ic(-.36,.34,4,.045,'DV',(0,2),size=.18);b.block('xtal',-.47,-.02,.2,.1,.05,'Y')
    b.block('coil',-.42,.78,.24,.24,.1,'L');b.block('elko',-.1,.84,.24,.24,.24,'C');b.block('tant',.44,-.96,.2,.12,.075,'C');b.ic(.34,.56,7,.05,'DV');b.block('led',-.57,-.95,.045,.08,.035,'D')
    b.fill(60);b.route();b.wires(26);b.stitch();return b
CHOLES=((158,112),(158,398),(360,398),(360,283),(230,112))
def craft_board():
    H_=[P(*q) for q in CHOLES]
    @lru_cache(None)
    def keep(x,y,m):return inside(BP,x,y) and dist(BP,x,y)>m and all(math.hypot(x-a,y-b)>.1+m*.4 for a,b in H_)
    b=Board(-1.33,-1.77,1.33,1.77,keep,9)
    b.ic(-.98,-.46,7,.055,'DYNVAULT');b.ic(.98,-.9,6,.05,'DV');b.ic(-.1,-1.42,5,.045,'DV',(0,2),size=.2);b.block('shield',-.98,.56,.34,.42,.07,mark='DYNVAULT');b.block('conn',-.66,1.5,.38,.12,.08,'J',n=8)
    b.block('coil',-.56,-1.42,.24,.24,.1,'L');b.block('elko',.36,-1.42,.24,.24,.22,'C');b.block('xtal',-.98,.08,.2,.1,.05,'Y');b.block('tant',.98,-.55,.2,.12,.075,'C');b.block('led',-.05,1.25,.045,.08,.035,'D')
    b.fill(110,12000);b.route(1.1);b.wires(50);b.stitch();return b
def full(lit=1.5,shell='#e6ebf1',rough=.27):
    metal=mat('shell',shell,rough,1);noise(metal,(4,420,4),.05);polish=mat('polish','#f4f8fc',.07,1);dark=mat('dark','#0a0f18',.3,.7);core=mat('core','#7fa6fa',.4,emit='#4e8af7',es=5*lit);glass=mat('leaf','#7fa6fa',.01,trans=1,ior=1.47)
    O=[extr('back',rpath(BODY),-.38,-.03,metal,.03,seg=6),extr('front',rpath(BODY),.03,.36,metal,.02,seg=6),extr('face',rpath(BODY),.3,.385,polish,.022,seg=6),extr('inlay',rpath(BODY),.34,.392,metal,.004,offset=.03),extr('core',rpath(BODY),-.05,.05,core,.004,offset=.03),extr('tray',rpath([(186,142,16),(326,142,14),(326,369,18),(186,369,18)]),-.32,-.22,dark,.01)]
    M=pcbmats()
    for k,col in(('mask','#09307c'),('gap','#051843'),('track','#1950ae')): # less gloss down in the window, where the board would only mirror the bright shell
        I=M[k].node_tree.nodes['Principled BSDF'].inputs;I['Base Color'].default_value=hexc(col);I['Coat Weight'].default_value=.08;I['Specular IOR Level'].default_value=.22;I['Roughness'].default_value=.45
    x0,y1=P(191,147);x1,y0=P(321,364);z=-.17
    O+=slab([(256+100*X,254-100*Y) for X,Y in((x0-.025,y1+.025),(x1+.025,y1+.025),(x1+.025,y0-.025),(x0-.025,y0-.025))],z-.06,z,M);O+=hero_board(x0,y0,x1,y1).draw(z,M)
    for x,y in((170,116),(354,386),(158,386),(354,281)):q=P(x,y);O+=[cyl(*q,.386,.05,.012,polish,48,.003),cyl(*q,.399,.026,.002,dark,6)]
    O.append(extr('leaf',leafpts(),-.1,.4,glass,.04,seg=8));O.append(extr('lg',leafpts(6),-.165,-.15,mat('gl','#2f7bf5',.5,emit='#2e7cf6',es=1.2*lit),.002));return O
def floor(col,rough,z=0,coat=0):
    m=mat('floor',col,rough,coat=coat);bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,z));bpy.context.object.data.materials.append(m);return bpy.context.object
def look(dx,el,dist_,lens,at=(0,0,0),**k):
    e=math.radians(el);z=math.radians(dx);cam((at[0]+dist_*math.cos(e)*math.sin(z),at[1]-dist_*math.cos(e)*math.cos(z),at[2]+dist_*math.sin(e)),at,lens=lens,**k)
W,H=(3840,2160) if wide else (1600,2600)
if kind=='hero':
    s.view_settings.exposure=.3;s.view_settings.look='AgX - Punchy';world('#b9ceff',.75);floor('#86adfa',.42)
    g=group(full(1.7,'#e3e9f0',.2));g.location=(0,0,.4);g.rotation_euler.z=math.radians(-24)
    area((-7,5.5,4.2),(0,0,.3),1.0,'#ffffff',1700,5);area((6.5,2,3.4),(0,0,.3),.8,'#ffffff',900,6);area((-3,-8,8),(0,0,0),5,'#ffffff',900);area((0,16,14),(0,4,0),14,'#ffffff',3800,8)
    # dark cards the metal can reflect; the camera never sees them
    for x,y,z,w,h,rx in((-2.4,11,1.2,3.6,9,0),(3.6,12,1.5,2.2,9,0),(-6,-7,.2,5,2.2,0),(5,-7,.2,3,1.6,0)):
        o=box(x,y,z,w,.02,h,mat('flag','#0a1a30',1),0)
        o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False;o.visible_transmission=False
    if wide:look(0,51,13.5,62,(-.02,0,.3),shift=(-.262,.022))
    else:look(0,38,15,74,(-.02,0,.3),shift=(-.035,.32))
elif kind in('solid','data'):
    s.view_settings.exposure=.25;world('#0a1526',.22)
    if kind=='solid':O=full(1.3)
    else:
        src=[o for o in full(1) if o.type in('MESH','CURVE','FONT')];dg=bpy.context.evaluated_depsgraph_get();import numpy as np
        rng=np.random.default_rng(3);tri=[];wt=[];hot=[]
        for o in src:
            e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();mw=o.matrix_world;v=[mw@q.co for q in me.vertices];n=o.data.materials[0].name if o.data.materials else ''
            k={'shell':.42,'polish':.7,'leaf':3.2,'trace':22,'chip':5,'part':6,'metal':4,'ct':120,'core':0,'gl':0,'dark':.1,'board':.4}.get(n.split('.')[0],1)
            for t in me.loop_triangles:
                A=t.area*k
                if A>0:tri.append([list(v[i]) for i in t.vertices]);wt.append(A);hot.append(1 if n.split('.')[0] in('leaf','trace','ct') else 0)
            e.to_mesh_clear()
        tri=np.array(tri);wt=np.array(wt);hot=np.array(hot);N=90000;i=rng.choice(len(tri),N,p=wt/wt.sum());u,v=rng.random((2,N));f=u+v>1;u[f],v[f]=1-u[f],1-v[f];T=tri[i];p=T[:,0]+(T[:,1]-T[:,0])*u[:,None]+(T[:,2]-T[:,0])*v[:,None]
        # edges of the shape drawn denser, stray points lifting off the back
        E=[]
        for poly in(BP,LP):
            q=np.array(poly);d=np.roll(q,-1,0)-q;L=np.hypot(d[:,0],d[:,1]);j=rng.choice(len(q),16000,p=L/L.sum());pp=q[j]+d[j]*rng.random((16000,1))
            for z in(-.38,.385) if poly is BP else(-.1,.4):E.append(np.c_[pp,np.full(16000,z)])
        E=np.concatenate(E);h2=np.concatenate([hot[i],np.r_[np.zeros(32000),np.ones(32000)]]);p=np.concatenate([p,E])
        for O_ in src:bpy.data.objects.remove(O_)
        base=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
        F=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]);O=[]
        for hh,col,es in((0,'#a9d4ff',1.25),(1,'#3f8ff8',3.4)):
            q=p[h2==hh];r=rng.choice([.003,.0042,.0075],len(q),p=[.6,.32,.08]);vv=(q[:,None,:]+base[None]*r[:,None,None]).reshape(-1,3);ff=(F[None]+6*np.arange(len(q))[:,None,None]).reshape(-1,3)
            me=bpy.data.meshes.new('pts');me.from_pydata(vv.tolist(),[],ff.tolist());me.materials.append(mat('pt',col,.5,emit=col,es=es));o=bpy.data.objects.new('pts',me);bpy.context.collection.objects.link(o);O.append(o)
    g=group(O);g.rotation_euler=(math.pi/2,0,math.radians(24));g.location=(0,0,1.755);FLR=floor('#04070d',.16)
    w=mat('sky','#000000',1);t=w.node_tree;em=t.nodes.new('ShaderNodeEmission');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');gr=t.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';cr=t.nodes.new('ShaderNodeValToRGB');mp.inputs['Scale'].default_value=(.07,1,.13) if wide else (.13,1,.1);E=cr.color_ramp.elements;E[0].color=hexc('#03060c');E[1].color=hexc('#24507f');x=E.new(.5);x.color=hexc('#091a30')
    for A,B in((tc.outputs['Object'],mp.inputs['Vector']),(mp.outputs['Vector'],gr.inputs['Vector']),(gr.outputs['Color'],cr.inputs['Fac']),(cr.outputs['Color'],em.inputs['Color']),(em.outputs[0],t.nodes['Material Output'].inputs['Surface'])):t.links.new(A,B)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,12,1));b=bpy.context.object;b.data.materials.append(w)
    for v in b.data.vertices:v.co=(v.co.x*90,0,v.co.y*70)
    if kind=='solid':
        at=(0,0,1.8);area((5.2,-5.5,6.5),at,3.2,'#f2f7ff',520,3.2);area((6.5,-1.2,2.4),at,.5,'#ffffff',330,6);area((-5.2,1.6,3),at,.9,'#9ccffc',620,6);area((3.8,3.4,3.4),at,.8,'#78b9f2',380,5);area((-3.2,-9,3.2),at,5,'#eaf3ff',420,4)
    if kind=='solid':
        rc=bpy.data.collections.new('lit');bpy.context.scene.collection.children.link(rc)
        for o in list(bpy.context.scene.objects):
            if o.type in('MESH','CURVE','FONT') and o is not FLR:rc.objects.link(o)
        for o in bpy.context.scene.objects:
            if o.type=='LIGHT':o.light_linking.receiver_collection=rc
    if wide:cam((0,-14.2,2.6),(0,0,1.72),lens=66)
    else:cam((0,-14.2,2.6),(0,0,1.72),lens=72,shift=(0,.0))
else:
    # Four crafts: same shape, same height, same light and camera, on white. "plate" is the empty set, used to
    # divide the floor out so the background becomes exactly white.
    W,H=2400,2000;at=(0,0,.3);T=.72;O=[]
    s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.35;world('#eaf3fc',.8);floor('#e9eef4',.6)
    blue=mat('kb','#2f7fe6',.25,coat=.6)
    if kind=='board':
        case=mat('case','#1b2430',.32,.85);M=pcbmats();z=T-.02
        O=[extr('case',rpath(BODY),0,z-.085,case,.02,seg=5)]+slab(rpath(BODY),z-.085,z,M)
        O+=craft_board().draw(z,M)+mounts([P(*q) for q in CHOLES],z,M)
        O.append(extr('k',leafpts(3),0,T,blue,.03,seg=6))
    elif kind=='pins':
        base=mat('base','#c9d6e4',.3,.9);st_=mat('st','#e6edf5',.18,1);tb=mat('tb','#5aa9ee',.3,coat=.5);tk=mat('tk','#2265d8',.3,coat=.5)
        O=[extr('base',rpath(BODY),0,.1,base,.02,seg=5),extr('kbase',leafpts(3),0,.1,base,.02,seg=5)];st=.094;proto={}
        for j in range(-24,25):
            for i in range(-18,19):
                x=(i+(j%2)*.5)*st;y=j*st*.866;m=None
                if inside(LP,x,y) and dist(LP,x,y)>.03:m=tk
                elif inside(BP,x,y) and dist(BP,x,y)>.03:m=tb
                if not m:continue
                for key,z0,h,r_,mm in(('s',.09,T-.19,.026,st_),(m.name,T-.1,.1,.038,m)):
                    if key not in proto:o=cyl(0,0,-50,r_,h,mm,28,.008 if key!='s' else 0);proto[key]=o.data;o.location.z=-50;o.hide_render=True
                    o=bpy.data.objects.new('p',proto[key]);bpy.context.collection.objects.link(o);o.location=(x,y,z0+h/2);O.append(o)
    elif kind=='glass':
        sheet=mat('ac','#dcedff',.015,trans=1,ior=1.45);kg=mat('kg','#3f86f6',.015,trans=1,ior=1.45);inkm=mat('ink','#0a1424',.4);mid=mat('mid','#7db9f4',.4);az=mat('az','#2f74ee',.35)
        for k in range(4):
            z=.04+k*.2;O.append(extr('s',rpath(BODY),z,z+.08,sheet,.014,seg=5));O.append(extr('k',leafpts(3),z,z+.08,kg,.014,seg=5))
            y=1.6
            while y>-1.72:
                x=-1.22+R.choice((0,.12,.24))
                while x<1.25:
                    w=R.choice((.1,.18,.28,.4));ok=all(inside(BP,x+w*q,y) and dist(BP,x+w*q,y)>.07 for q in(0,.5,1))
                    if ok and R.random()<(.85 if k==3 else .4):O.append(box(x+w/2,y,z+.082,w,.036,.005,(inkm if R.random()<.7 else az) if k==3 else mid,.002))
                    x+=w+.055
                y-=.115
    elif kind=='wood':
        def wood(n,c1,c2,ax):
            m=mat(n,c1,.5);t=m.node_tree;nz=noise(m,(1.2,26,26) if ax else (26,1.2,26),.1,.01,2.2);nz.inputs['Detail'].default_value=8;cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.34;cr.color_ramp.elements[0].color=hexc(c2);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[1].color=hexc(c1);t.links.new(nz.outputs['Fac'],cr.inputs['Fac']);t.links.new(cr.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color']);return m
        A=wood('a','#e9cda3','#d0a56f',0);D=wood('b','#a8713f','#7c4d28',1)
        for k in range(9):O.append(extr('w',rpath(BODY),k*.08,(k+1)*.08,A if k%2==0 else D,.004,offset=R.random()*.003))
        O.append(extr('k',leafpts(3),0,T,mat('kg','#6aa8ff',.01,trans=1,ior=1.47),.04,seg=8))
    area((-6,4.5,6),at,2.2,'#ffffff',900,6);area((6,3,5),at,1.6,'#dcecff',420,6);area((0,-7,7),at,5,'#ffffff',260)
    if O:g=group(O);g.rotation_euler.z=math.radians(-20)
    look(0,50,14,104,at,shift=(-.042,.008))
render(out,int(W*scale),int(H*scale),samp)
