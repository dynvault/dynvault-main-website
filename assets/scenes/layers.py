# The Dynvault device, part by part, and its digital twin. Every part is rendered on its own, on a transparent
# background, from one orthographic camera, so the page can slide parts along the assembly axis and stay correct.
# blender -b -P layers.py -- shell|glass|board|case|d-shell|d-glass|d-board|d-case out.png scale samples
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from lib import _obj
from mathutils import Matrix,geometry
from bpy_extras.object_utils import world_to_camera_view
a=sys.argv[sys.argv.index('--')+1:];kind,out,scale,samp=a[0],a[1],float(a[2]),int(a[3])
s=reset();s.cycles.max_bounces=14;s.cycles.transmission_bounces=14;s.cycles.adaptive_threshold=.008;s.cycles.film_transparent_glass=True;R=random.Random(7);O=[]
digital=kind.startswith('d-')
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def inside(poly,x,y):
    c=False;j=len(poly)-1
    for i in range(len(poly)):
        a,b=poly[i],poly[j]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:c=not c
        j=i
    return c
def dist(poly,x,y):
    d=9
    for i in range(len(poly)):
        a,b=poly[i-1],poly[i];vx,vy=b[0]-a[0],b[1]-a[1];L=vx*vx+vy*vy or 1e-9;k=max(0,min(1,((x-a[0])*vx+(y-a[1])*vy)/L));d=min(d,math.hypot(x-a[0]-k*vx,y-a[1]-k*vy))
    return d
def even(poly,step):
    q=[Vector(p) for p in poly];q.append(q[0]);L=[0]
    for i in range(1,len(q)):L.append(L[-1]+(q[i]-q[i-1]).length)
    n=int(L[-1]/step);o=[];k=0
    for i in range(n):
        t=i/n*L[-1]
        while L[k+1]<t:k+=1
        o.append(q[k].lerp(q[k+1],(t-L[k])/((L[k+1]-L[k]) or 1)))
    return o
def inset(poly,d):
    q=[Vector(p) for p in poly];o=[];n=len(q)
    for i in range(n):
        t=(q[(i+1)%n]-q[i-1]).normalized();nn=Vector((-t.y,t.x));c=q[i]+nn*d
        if not inside(poly,*c):c=q[i]-nn*d
        if dist(poly,*c)>d*.93:o.append(c)
    return o
def segs(lines,r,m,cyc=False):
    c=bpy.data.curves.new('segs','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=1
    for l in lines:
        sp=c.splines.new('POLY');sp.points.add(len(l)-1)
        for i,p in enumerate(l):sp.points[i].co=(*p,1)
        sp.use_cyclic_u=cyc
    o=bpy.data.objects.new('segs',c);bpy.context.collection.objects.link(o);c.materials.append(m);O.append(o);return o
def dots(pts,r,m):
    B=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)];F=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)];v=[];f=[]
    for p in pts:
        k=len(v);rr=r*R.choice((.7,1,1,1.5));v+=[(p[0]+b[0]*rr,p[1]+b[1]*rr,p[2]+b[2]*rr) for b in B];f+=[tuple(k+i for i in t) for t in F]
    me=bpy.data.meshes.new('dots');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('dots',me);bpy.context.collection.objects.link(o);O.append(o)
def tomesh(o):
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');return bpy.context.object
def cut(o,c):
    o=tomesh(o);c=tomesh(c);m=o.modifiers.new('b','BOOLEAN');m.operation='DIFFERENCE';m.object=c;m.solver='EXACT';bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.modifier_apply(modifier='b');bpy.data.objects.remove(c);return o
def text(t,x,y,z,size,m,rot=0,align='CENTER',sp=1.25):
    f=bpy.data.curves.new('t','FONT');f.body=t;f.size=size;f.space_character=sp;f.align_x=align;f.align_y='CENTER';f.extrude=.002
    if os.path.exists(FONT):f.font=bpy.data.fonts.load(FONT,check_existing=True)
    o=bpy.data.objects.new('t',f);o.location=(x,y,z);o.rotation_euler.z=rot;bpy.context.collection.objects.link(o);f.materials.append(m);O.append(o);return o
def brushed(n,col,rough,sc=(4,420,4)):
    m=mat(n,col,rough,1);t=m.node_tree;nz=t.nodes.new('ShaderNodeTexNoise');mp=t.nodes.new('ShaderNodeMapping');tc=t.nodes.new('ShaderNodeTexCoord');mp.inputs['Scale'].default_value=sc;nz.inputs['Scale'].default_value=3;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.06;b.inputs['Distance'].default_value=.01
    for A,B in((tc.outputs['Object'],mp.inputs['Vector']),(mp.outputs['Vector'],nz.inputs['Vector']),(nz.outputs['Fac'],b.inputs['Height']),(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal'])):t.links.new(A,B)
    return m
HULL=[(131,86,80),(250,86,14),(250,153,0),(315,153,12),(315,262,0),(381,262,14),(381,423,82),(131,423,82)]
BP=[P(*p) for p in rpath(BODY)];LP=[P(*p) for p in leafpts(3)];HP=[P(*p) for p in rpath(HULL)]
SCREWS=[(158,112),(236,103),(158,398),(354,395),(364,279)]
BATT=(*P(160,262),.40,1.72);COIL=P(292,366)
x0,y1=P(191,147);x1,y0=P(321,364);CHIP=((x0+x1)/2-.02,(y0+y1)/2-.28)
def board_parts(M,z):
    keep=lambda x,y:inside(HP,x,y) and dist(HP,x,y)>.09 and all(math.hypot(x-P(*q)[0],y-P(*q)[1])>.13 for q in SCREWS)
    o=circuit(-1.25,-1.69,1.25,1.69,z,M,seed=11,chip=.5,center=CHIP,dens=1.7,tw=.0066,keep=keep)
    for cx,cy,ch,sd in((*P(158,190),.27,3),(*P(340,330),.24,5),(*P(220,398),.2,8)):
        o+=circuit(cx-.6,cy-.6,cx+.6,cy+.6,z,M,seed=sd,chip=ch,center=(cx,cy),dens=0,tw=.0058,keep=lambda x,y:keep(x,y) and max(abs(x-CHIP[0]),abs(y-CHIP[1]))>.36)
    return o
def coil(n=9):return [[(COIL[0]+(.1+.024*k)*1.5*math.copysign(abs(math.cos(t))**.55,math.cos(t)),COIL[1]+(.1+.024*k)*math.copysign(abs(math.sin(t))**.55,math.sin(t))) for t in(j/90*2*math.pi for j in range(90))] for k in range(n)]

if kind=='shell':
    metal=brushed('shell','#dfe5ec',.26);polish=mat('polish','#f5f9fd',.06,1);dark=mat('dark','#0a0f18',.35,.7);engr=mat('engr','#1a2636',.5,.5)
    O+=[extr('front',rpath(BODY),.03,.36,metal,.02,seg=6),extr('face',rpath(BODY),.3,.385,polish,.026,seg=8),extr('inlay',rpath(BODY),.34,.392,metal,.004,offset=.036)]
    O.append(extr('groove',rpath(BODY),.15,.165,dark,.002,offset=-.0015))
    for q in SCREWS:q=P(*q);O+=[cyl(*q,.386,.062,.008,dark,48),cyl(*q,.388,.054,.012,polish,48,.004),cyl(*q,.4005,.027,.002,dark,6)]
    text('DYNVAULT',*P(256,397),.3925,.1,engr,sp=1.5);O.append(cyl(*P(158,150),.392,.016,.003,mat('led','#5fb4ff',.3,emit='#5fb4ff',es=6),24))
    for i in range(3):
        for j in range(12):O.append(cyl(P(150,0)[0]+i*.085,P(0,340)[1]+j*.075-.45,.392,.014,.0015,dark,16))
elif kind=='glass':
    ac=mat('ac','#c4e2ff',.08,trans=1,ior=1.35);ring=mat('ring','#64b1f7',.35,emit='#5fb0f5',es=1.6);glass=mat('leaf','#5f9dff',.01,trans=1,ior=1.47)
    p=extr('plate',rpath(BODY),-.02,.05,ac,.012,seg=6);O.append(p);segs([[(v.x,v.y,.055) for v in inset(even(BP,.012),.05)]],.017,ring,True)
    O.append(extr('leaf',leafpts(),-.06,.42,glass,.04,seg=10));O.append(extr('lg',leafpts(7),-.075,-.062,mat('gl','#2f7bf5',.5,emit='#2e7cf6',es=1.1),.002))
elif kind=='board':
    gold=mat('gold','#eabf78',.2,1);sm=mat('sm','#0c2745',.32,coat=.6);M=dict(board=sm,chip=mat('chip','#0c0e13',.28,coat=.4),metal=mat('metal','#dfe3e8',.2,1),trace=mat('tr','#d8a95c',.24,1),part=mat('part','#596777',.4),pad=gold)
    O+=[extr('edge',rpath(HULL),0,.055,gold,.004,offset=.006),extr('b',rpath(HULL),.006,.06,sm,.004)];z=.06;O+=board_parts(M,z)
    segs([[(v.x,v.y,z+.002) for v in inset(even(HP,.012),d)] for d in(.035,.055)],.0052,gold,True)
    for q in SCREWS:q=P(*q);O+=[cyl(*q,z-.002,.078,.006,gold,48),cyl(*q,z+.003,.046,.004,mat('h','#04070c',.7),40)]
    text('DYNVAULT',CHIP[0],CHIP[1]+.03,z+.051,.07,mat('ct','#c6dcf2',.5))
    can=brushed('can','#d5dbe2',.3,(200,4,4));q=P(222,120);O.append(box(*q,z,.42,.34,.07,can,.012));q=P(300,190);O.append(box(*q,z,.2,.16,.09,M['metal'],.01))
    for i in range(8):O.append(box(P(322,0)[0]+(i-3.5)*.045,P(0,402)[1],z,.026,.1,.03,gold,.002))
elif kind=='case':
    metal=brushed('shell','#cfd7e0',.3);inn=mat('inn','#1c2735',.4,.8);cop=mat('cop','#e3935c',.22,1)
    c=cut(extr('case',rpath(HULL),-.44,-.1,metal,.03,seg=6,offset=-.05),extr('hole',rpath(HULL),-.37,.2,metal,.004,offset=.015));O.append(c)
    O.append(extr('floor',rpath(HULL),-.375,-.362,inn,.002,offset=.005));z=-.362
    b=mat('bat','#eef3f8',.35);O+=[box(BATT[0],BATT[1],z,BATT[2],BATT[3],.16,b,.03),box(BATT[0],BATT[1]+BATT[3]/2-.12,z+.001,BATT[2]+.004,.16,.162,mat('tab','#2f7fe6',.4),.03)];text('DYNVAULT',BATT[0],BATT[1]-.1,z+.161,.11,mat('bt','#203349',.5),rot=math.pi/2)
    O.append(extr('pad',[(238,322),(346,322),(346,410),(238,410)],z,z+.02,mat('fer','#0b1017',.6),.004));segs([[(x,y,z+.03) for x,y in l] for l in coil()],.0085,cop,True)
    for q in SCREWS:q=P(*q);O+=[cyl(*q,z,.075,.2,metal,40,.004),cyl(*q,z+.2,.035,.002,inn,32)]
    for i in range(7):O.append(box(P(225+i*13,0)[0],P(0,205)[1],z,.03,.7,.05,mat('rib','#2a3849',.4,.8),.006))
    segs([[(BATT[0]+dx,BATT[1]-BATT[3]/2+.02,z+.09),(BATT[0]+dx,BATT[1]-BATT[3]/2-.12,z+.09),(COIL[0]-.45+dx,COIL[1]-.12-dx,z+.05),(COIL[0]-.2,COIL[1]-.1-dx,z+.04)] for dx in(-.05,.05)],.012,mat('wr','#2f7fe6',.4))
else:
    e=lambda n,c,v:mat(n,'#000000',1,emit=c,es=v)
    W_=e('w','#eaf5ff',1);S_=e('s','#8ec8fb',.95);B_=e('b','#3f8bf5',1);D_=e('d','#2a5c9e',.9)
    ring=lambda poly,z:[(v[0],v[1],z) for v in poly]
    if kind=='d-shell':
        ev=even(BP,.012);zs=[.03,.1,.17,.24,.31,.385]
        segs([ring(ev,z) for z in(zs[0],zs[-1])],.0075,W_,True);segs([ring(ev,z) for z in zs[1:-1]],.0032,S_,True)
        segs([ring(inset(ev,d),.385) for d in(.04,.08,.12,.16,.2,.24,.28)],.0032,S_,True)
        tk=even(BP,.11);segs([[(p.x,p.y,.03),(p.x,p.y,.385)] for p in tk],.0028,B_);dots([(p.x,p.y,z) for p in tk for z in zs],.0085,W_)
        for q in SCREWS:q=P(*q);segs([[(q[0]+r*math.cos(t/40*2*math.pi),q[1]+r*math.sin(t/40*2*math.pi),.39) for t in range(40)] for r in(.03,.058)],.004,W_,True)
    elif kind=='d-glass':
        st=.055;g=[((i+(j%2)*.5)*st,j*st*.866,.02) for i in range(-28,29) for j in range(-42,43)];dots([p for p in g if inside(BP,p[0],p[1]) and dist(BP,p[0],p[1])>.03],.0105,S_)
        segs([ring(even(BP,.012),.02)],.0055,W_,True)
        for i in range(8):segs([ring(even([P(*p) for p in leafpts(1.6)],.012),-.06+i*.48/7)],.0065 if i in(0,7) else .0036,W_ if i in(0,7) else B_,True)
        k=[]
        while len(k)<2600:
            x,y=R.uniform(.0,.66),R.uniform(-.05,1.1)
            if inside(LP,x,y):k.append((x,y,R.uniform(-.05,.41)))
        dots(k,.0062,B_);
    elif kind=='d-board':
        M=dict(board=D_,chip=mat('chip'),metal=mat('metal'),trace=S_,part=mat('part'),pad=W_);pr=board_parts(M,.06);L=[];L2=[]
        for o in pr:
            n=o.data.materials[0].name
            if n in('s','w'):O.append(o);continue
            if n.startswith('metal'):bpy.data.objects.remove(o);continue
            v=[Vector(c) for c in o.bound_box];mw=Matrix.Translation(o.location)@Matrix.Rotation(o.rotation_euler.z,4,'Z');v=[mw@c for c in v]
            for i,j in((0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)):(L2 if n.startswith('chip') else L).append([tuple(v[i]),tuple(v[j])])
            bpy.data.objects.remove(o)
        segs(L,.0032,B_);segs(L2,.0052,W_);segs([ring(even(HP,.012),z) for z in(0,.06)],.006,W_,True);segs([ring(inset(even(HP,.012),.05),.06)],.003,B_,True)
        text('DYNVAULT',CHIP[0],CHIP[1]+.03,.112,.07,W_)
        for q in SCREWS:q=P(*q);segs([[(q[0]+r*math.cos(t/40*2*math.pi),q[1]+r*math.sin(t/40*2*math.pi),.06) for t in range(40)] for r in(.046,.078)],.004,S_,True)
        g=[(i*.06,j*.06,.03) for i in range(-24,25) for j in range(-30,31)];dots([p for p in g if inside(HP,p[0],p[1]) and dist(HP,p[0],p[1])>.03],.0045,D_)
    elif kind=='d-case':
        OP=[P(*p) for p in rpath(HULL)];ev=even(OP,.012);segs([ring(ev,z) for z in(-.44,-.1)],.0075,W_,True);segs([ring(ev,z) for z in(-.355,-.27,-.185)],.003,S_,True)
        tk=even(OP,.11);segs([[(p.x,p.y,-.44),(p.x,p.y,-.1)] for p in tk],.0028,B_)
        pts=[Vector((p.x,p.y)) for p in even(OP,.17)];t=0
        while t<9000:
            t+=1;c=Vector((R.uniform(-1.3,1.3),R.uniform(-1.75,1.75)))
            if inside(OP,*c) and dist(OP,*c)>.08 and all((c-p).length>.155 for p in pts):pts.append(c)
        v,ed,f,*_=geometry.delaunay_2d_cdt(pts,[],[],0,1e-5);E=set()
        for q in f:
            c=sum((v[i] for i in q),Vector((0,0)))/len(q)
            if inside(OP,*c):
                for i in range(len(q)):E.add(tuple(sorted((q[i],q[(i+1)%len(q)]))))
        segs([[(*v[i],-.44),(*v[j],-.44)] for i,j in E],.0036,B_);dots([(*p,-.44) for p in v],.013,W_)
        segs([[(x,y,-.33) for x,y in l] for l in coil()],.0042,W_,True)
        bx,by,bw,bh=BATT
        for z in(-.36,-.2):segs([[(bx-bw/2,by-bh/2,z),(bx+bw/2,by-bh/2,z),(bx+bw/2,by+bh/2,z),(bx-bw/2,by+bh/2,z)]],.0055,W_,True)
        segs([[(bx-bw/2,by-bh/2+bh*i/24,-.2),(bx+bw/2,by-bh/2+bh*i/24,-.2)] for i in range(1,24)],.003,S_)
g=group(O);g.rotation_euler=(math.pi/2,0,math.radians(-50))
EL=math.radians(19);D=20;cam((0,-D*math.cos(EL),D*math.sin(EL)),(0,0,0),ortho=4.6);W,H=1500,1700
if digital:s.view_settings.view_transform='Standard';s.view_settings.look='None';world('#000000',0)
else:
    s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.55;world('#e4eef8',1.0);at=(0,0,0)
    area((-8,1.6,2.6),at,4.5,'#ffffff',900,4.5);area((-6,-5,3),at,1.4,'#ffffff',480,7);area((-1.5,-7,6),at,4,'#ffffff',420);area((5,-5,1),at,1.2,'#8fc6fb',380,6);area((-3,6,6),at,3,'#ffffff',500)
    for x,y,z,w,h,rz in((-9,.4,-3.6,3.5,2.6,85),(-4.4,-8.5,-1.6,2.4,3.2,20),(-9.5,-3.6,.5,.9,9,68)):
        o=box(x,y,z-h/2,w,.02,h,mat('flag','#22364d',1),0,math.radians(rz));o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False;o.visible_transmission=False
s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=100
bpy.context.view_layer.update();cm=s.camera
if kind=='shell':
    q=lambda x,y,z:world_to_camera_view(s,cm,g.matrix_world@Vector((x,y,z)));o0=q(0,0,0);z1=q(0,0,1);print('AXIS',(z1.x-o0.x),-(z1.y-o0.y),'aspect',W,H)
    for p in SCREWS:c=q(*P(*p),0);print('SCREW',round(c.x,4),round(1-c.y,4))
render(out,int(W*scale),int(H*scale),samp,True)
