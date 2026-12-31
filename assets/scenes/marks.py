# The Dynvault mark in different materials.
# blender -b -P marks.py -- hero|solid|data|board|pins|glass|wood wide|tall out.png scale samples
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from lib import _obj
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
def full(lit=1.5,shell='#e6ebf1',rough=.27):
    metal=mat('shell',shell,rough,1);noise(metal,(4,420,4),.05);polish=mat('polish','#f4f8fc',.07,1);dark=mat('dark','#0a0f18',.3,.7);core=mat('core','#78b9f2',.4,emit='#5fb0f5',es=5*lit);glass=mat('leaf','#7fb4ff',.01,trans=1,ior=1.47)
    O=[extr('back',rpath(BODY),-.38,-.03,metal,.03,seg=6),extr('front',rpath(BODY),.03,.36,metal,.02,seg=6),extr('face',rpath(BODY),.3,.385,polish,.022,seg=6),extr('inlay',rpath(BODY),.34,.392,metal,.004,offset=.03),extr('core',rpath(BODY),-.05,.05,core,.004,offset=.03),extr('tray',rpath([(186,142,16),(326,142,14),(326,369,18),(186,369,18)]),-.32,-.22,dark,.01)]
    M=boardmats(ts=1.5*lit,tr='#6db6f7',sub='#07101d');x0,y1=P(191,147);x1,y0=P(321,364);c=((x0+x1)/2-.05,(y0+y1)/2-.32)
    O.append(box((x0+x1)/2,(y0+y1)/2,-.22,x1-x0+.05,y1-y0+.05,.05,M['board'],.005));O+=circuit(x0,y0,x1,y1,-.17,M,seed=5,chip=.44,center=c,dens=1.9,tw=.0062)
    f=bpy.data.curves.new('t','FONT');f.body='DYNVAULT';f.size=.062;f.space_character=1.25;f.align_x='CENTER';f.extrude=.002;fp='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    if os.path.exists(fp):f.font=bpy.data.fonts.load(fp)
    tx=bpy.data.objects.new('t',f);tx.location=(c[0],c[1]-.02,-.119);bpy.context.collection.objects.link(tx);f.materials.append(mat('ct','#a9c6e4',.5));O.append(tx)
    for x,y in((170,116),(354,386),(158,386),(354,281)):q=P(x,y);O+=[cyl(*q,.386,.05,.012,polish,48,.003),cyl(*q,.399,.026,.002,dark,6)]
    O.append(extr('leaf',leafpts(),-.1,.4,glass,.04,seg=8));O.append(extr('lg',leafpts(6),-.165,-.15,mat('gl','#2f7bf5',.5,emit='#2e7cf6',es=1.2*lit),.002));return O
def floor(col,rough,z=0,coat=0):
    m=mat('floor',col,rough,coat=coat);bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,z));bpy.context.object.data.materials.append(m);return bpy.context.object
def look(dx,el,dist_,lens,at=(0,0,0),**k):
    e=math.radians(el);z=math.radians(dx);cam((at[0]+dist_*math.cos(e)*math.sin(z),at[1]-dist_*math.cos(e)*math.cos(z),at[2]+dist_*math.sin(e)),at,lens=lens,**k)
W,H=(3840,2160) if wide else (1600,2600)
if kind=='hero':
    s.view_settings.exposure=.3;s.view_settings.look='AgX - Punchy';world('#a9d3fa',.75);floor('#7dbbf4',.42)
    g=group(full(1.7,'#e3e9f0',.2));g.location=(0,0,.4);g.rotation_euler.z=math.radians(-24)
    area((-7,5.5,4.2),(0,0,.3),1.0,'#ffffff',1700,5);area((6.5,2,3.4),(0,0,.3),.8,'#ffffff',900,6);area((-3,-8,8),(0,0,0),5,'#ffffff',900);area((0,16,14),(0,4,0),14,'#ffffff',3800,8)
    # dark cards the metal can reflect; the camera never sees them
    for x,y,z,w,h,rx in((-2.4,11,1.2,3.6,9,0),(3.6,12,1.5,2.2,9,0),(-6,-7,.2,5,2.2,0),(5,-7,.2,3,1.6,0)):
        o=box(x,y,z,w,.02,h,mat('flag','#0a1a30',1),0)
        o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False;o.visible_transmission=False
    if wide:look(0,51,13.5,75,(-.02,0,.3),shift=(-.245,.022))
    else:look(0,38,15,90,(-.02,0,.3),shift=(-.03,.33))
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
    W,H=2400,2000;at=(0,0,.2)
    if kind=='board':
        s.view_settings.exposure=.7;world('#2a3a50',.7);floor('#10161f',.55)
        sm=mat('sm','#0b2036',.34,coat=.5);gold=mat('gold','#e9bd74',.22,1);M=dict(board=sm,chip=mat('chip','#0b0d12',.3,coat=.3),metal=mat('metal','#d9dde2',.22,1),trace=gold,part=mat('part','#46525f',.45),pad=gold)
        O=[extr('b',rpath(BODY),0,.05,gold,.004),extr('b',rpath(BODY),.05,.16,sm,.006,offset=.004)]
        keep=lambda x,y:inside(BP,x,y) and dist(BP,x,y)>.13
        O+=circuit(-1.33,-1.77,1.33,1.77,.16,M,seed=9,chip=.36,center=P(160,300),dens=1.25,tw=.0075,keep=keep);O+=circuit(.2,-1.77,1.33,.0,.16,M,seed=12,chip=.3,center=P(354,372),dens=1.3,tw=.0075,keep=lambda x,y:keep(x,y) and x>.35)
        nrm=[]
        for d in(.05,.075,.1):
            q=[];n=len(BP)
            for i in range(n):
                p0,p1,p2=Vector(BP[i-1]),Vector(BP[i]),Vector(BP[(i+1)%n]);t_=(p2-p0).normalized();nn=Vector((-t_.y,t_.x));c=p1+nn*d
                if not inside(BP,*c):c=p1-nn*d
                q.append((c.x,c.y,.163))
            O.append(wire(q,.0062,gold,True))
        for x,y in((158,112),(158,398),(360,398),(360,283),(230,112)):q=P(x,y);O+=[cyl(*q,.158,.075,.008,gold,48),cyl(*q,.163,.045,.006,mat('h','#05080c',.6),40)]
        O+=[extr('k',leafpts(3),0,.05,gold,.004),extr('k',leafpts(3),.05,.16,mat('kb','#2f7fe6',.3,coat=.6),.006)]
        area((-6,4,5),at,1.2,'#ffffff',1300,5);area((6,2,3),at,1,'#8fc6fb',700,6);area((0,-6,7),at,4,'#ffffff',260)
    elif kind=='pins':
        s.view_settings.exposure=.3;world('#0a1b33',.5);floor('#071425',.5,-.02);lo=mat('lo','#16385f',.42);hi=mat('hi','#dfe8f2',.2,1);tb=mat('tb','#a9d6ff',.4,emit='#8cc8ff',es=3.2);tk=mat('tk','#2f7bf5',.4,emit='#2f7bf5',es=5);tl=mat('tl','#2b5f98',.4)
        proto={};pr=.036
        def pin(x,y,h,m,cap):
            for key,zz,hh,mm in((('b',m.name),0,1,m),(('c',cap.name),h,.018,cap)):
                if key not in proto:o=cyl(0,0,-50,pr,1,mm,20,0);proto[key]=o.data
                o=bpy.data.objects.new('p',proto[key]);bpy.context.collection.objects.link(o);o.scale=(1,1,h if key[0]=='b' else .018);o.location=(x,y,(h if key[0]=='b' else 2*h+.018)/2)
        st=.094;ny=int(13/st/.866)
        for j in range(-ny//2,ny//2):
            for i in range(-70,71):
                x=(i+(j%2)*.5)*st;y=j*st*.866
                if abs(x)>6.4:continue
                b_=inside(BP,x,y);l_=inside(LP,x,y);wave=.10+.05*math.sin(x*1.5+y*.8)+.04*math.sin(y*2.3-x)+R.random()*.015
                if l_:pin(x,y,.62,hi,tk)
                elif b_:pin(x,y,.62,hi,tb)
                else:pin(x,y,max(.03,wave),lo,tl)
        O=[];area((-6,4,4),at,1,'#bfe0ff',700,6);area((6,1,4),at,1,'#5f9ff5',600,6);area((0,-6,7),at,4,'#dceaff',160)
    elif kind=='glass':
        s.view_settings.exposure=.25;s.view_settings.look='AgX - Punchy';world('#b9dcfb',.75);floor('#8cc4f6',.35)
        sheet=mat('ac','#cfe8ff',.02,trans=1,ior=1.45);inkm=mat('ink','#08111f',.4);wh=mat('wh','#ffffff',.4,emit='#ffffff',es=.7);az=mat('az','#2f74ee',.35,emit='#2f74ee',es=.35);kg=mat('kg','#3f86f6',.02,trans=1,ior=1.45);O=[]
        for k in range(4):
            z=.05+k*.24;O.append(extr('s',rpath(BODY),z,z+.075,sheet,.012,seg=4));O.append(extr('k',leafpts(3),z,z+.075,kg,.012,seg=4))
            y=1.62-.02*k
            while y>-1.72:
                x=-1.22+R.choice((0,.1,.2))
                while x<1.25:
                    w=R.choice((.08,.14,.22,.3));ok=all(inside(BP,x+w*q,y) and dist(BP,x+w*q,y)>.055 for q in(0,.5,1))
                    if ok and R.random()<.86:O.append(box(x+w/2,y,z+.077,w,.034,.006,(inkm if k==3 else wh) if R.random()<.8 else az,.002))
                    x+=w+.045
                y-=.088 if k==3 else .13
        area((-6,5,6),at,1.4,'#ffffff',1100,5);area((6,3,3),at,1,'#ffffff',700,6);area((0,-7,6),at,4,'#eaf5ff',260)
    else:
        s.view_settings.exposure=.2;world('#f3ece2',.55);floor('#e9e1d5',.7);O=[]
        def wood(n,c1,c2,ax):
            m=mat(n,c1,.55);t=m.node_tree;nz=noise(m,(1.2,26,26) if ax else (26,1.2,26),.12,.012,2.2);nz.inputs['Detail'].default_value=8;cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.34;cr.color_ramp.elements[0].color=hexc(c2);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[1].color=hexc(c1);t.links.new(nz.outputs['Fac'],cr.inputs['Fac']);t.links.new(cr.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color']);return m
        A=wood('a','#e6c79a','#c99a62',0);B=wood('b','#a8713f','#7c4d28',1)
        for k in range(9):O.append(extr('w',rpath(BODY),k*.08,(k+1)*.08,A if k%2==0 else B,.004,offset=R.random()*.004))
        O.append(extr('k',leafpts(2),0,.72,mat('kg','#6aa8ff',.01,trans=1,ior=1.47),.04,seg=8))
        yl=mat('py','#2f74ee',.35,coat=.4);pt=mat('pw','#e2bd8c',.6);p=[cyl(0,0,0,.075,2.6,yl,6)];bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=24,radius1=.072,radius2=.012,depth=.24);p.append(_obj(bm,0,0,2.72,pt));bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=16,radius1=.02,radius2=.002,depth=.05);p.append(_obj(bm,0,0,2.845,mat('gr','#20242a',.5)));q=group(p);q.rotation_euler=(math.radians(90),0,math.radians(-52));q.location=(1.15,-1.9,.075)
        for i in range(26):
            r_=.05+R.random()*.07;n=int(20+R.random()*26);th=R.random()*6;x,y=R.uniform(-2.7,-1.5) if i%2 else R.uniform(-.7,.7),R.uniform(-2.3,-1.7) if i%2==0 else R.uniform(-1.9,.6);wire([(x+(r_-j*.0009)*math.cos(th+j*.28),y+j*.0045,.05+r_*.6+(r_-j*.0009)*math.sin(th+j*.28)) for j in range(n)],.012,A)
        area((-6,5,5),at,1.0,'#fff0d8',1100,4);area((6,3,5),at,3,'#dbeafc',260,5);area((0,-7,7),at,5,'#ffffff',150)
    if O:g=group(O);g.rotation_euler.z=math.radians(-20)
    elif kind=='pins':
        g=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(g)
        for o in bpy.data.objects:
            if o.name.startswith('p') and o.type=='MESH' and o.location.z>-10:o.parent=g
        g.rotation_euler.z=math.radians(-20)
    look(0,48,14,86,(-.05,.05,.2),shift=(-.07,.07))
render(out,int(W*scale),int(H*scale),samp)
