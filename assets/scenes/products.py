# Scenes built from the official SHASTRA model and stills.
# blender -b -P products.py -- trunk|table|bench|phone wide|tall out.png scale samples
# Expects the sibling folders `shastra` and `productWebsite` next to this project.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils import Matrix
a=sys.argv[sys.argv.index('--')+1:];kind,shape,out,scale,samp=a[0],a[1],a[2],float(a[3]),int(a[4]);wide=shape=='wide'
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/';TX=R+'productWebsite/assets-src/tree/source/';S=os.path.dirname(os.path.abspath(__file__))+'/'
s=reset();s.cycles.adaptive_threshold=.012;s.cycles.transparent_max_bounces=16
def tracker():
    """Official model, split into its real parts, each around its own centre line."""
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=R+'shastra/tracker.glb');bpy.context.view_layer.update()
    G={k:[] for k in('cap','house','board','battery','antenna','seal')}
    for o in [o for o in bpy.data.objects if o not in before and o.type=='MESH']:
        m=[x.name for x in o.data.materials if x];b=[o.matrix_world@Vector(c) for c in o.bound_box];z0=min(v.z for v in b);z1=max(v.z for v in b);n=m[0] if m else ''
        if 'Cut_Face' in n:continue
        if 'Wire' in n:continue
        k='cap' if 'Bark_Cap' in n else 'house' if 'Housing' in n else 'seal' if 'Tire' in n else 'antenna' if z0>1.8 else 'battery' if ('Battery' in n or 'Insulator' in n or ('Nickel' in n and z0<-.2)) else 'board'
        mw=o.matrix_world.copy();o.parent=None;o.matrix_world=Matrix.Translation((0,-62.938,0))@mw;G[k].append(o)
    for o in set(bpy.data.objects)-before:
        if o.type!='MESH':continue
        if not any(o in v for v in G.values()):bpy.data.objects.remove(o)
    for o in sum(G.values(),[]):
        for sl in o.material_slots:
            n=sl.material.name if sl.material else ''
            if 'Bark_Cap' in n:sl.material=CAPM()
            elif 'Antenna_Flex' in n:sl.material=FX()
            elif 'Antenna_Copper' in n:sl.material=CU()
    return G
_c={}
def CAPM():
    if 'cap' in _c:return _c['cap']
    m=mat('capm','#ffffff',.8);t=m.node_tree;b=t.nodes['Principled BSDF'];tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.6)
    def T(p,nc):i=t.nodes.new('ShaderNodeTexImage');i.image=img(p,nc);i.projection='BOX';i.projection_blend=.35;i.interpolation='Cubic';t.links.new(mp.outputs['Vector'],i.inputs['Vector']);return i
    t.links.new(tc.outputs['Generated'],mp.inputs['Vector']);c=T(R+'productWebsite/public/assets/models/bark-cap.webp',0);d=T(R+'productWebsite/public/assets/models/bark-cap.webp',1);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.06
    t.links.new(c.outputs['Color'],b.inputs['Base Color']);t.links.new(d.outputs['Color'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],b.inputs['Normal']);_c['cap']=m;return m
def FX():
    if 'fx' not in _c:_c['fx']=mat('fx','#c4651a',.35,coat=.3)
    return _c['fx']
def CU():
    if 'cu' not in _c:_c['cu']=mat('cu','#e08a3c',.28,1)
    return _c['cu']
def copy(objs):
    n=[]
    for o in objs:c=o.copy();bpy.context.collection.objects.link(c);n.append(c)
    return n
def hold(objs,centre=(0,0,0)):
    e=bpy.data.objects.new('h',None);bpy.context.collection.objects.link(e)
    for o in objs:mw=o.matrix_world.copy();o.parent=e;o.matrix_world=Matrix.Translation((-centre[0],-centre[1],-centre[2]))@mw
    return e
def img(p,nc=False):
    i=bpy.data.images.load(p)
    if nc:i.colorspace_settings.name='Non-Color'
    return i
def picmat(n,path,rough=.5,emit=0,alpha=True,coat=0):
    m=mat(n,'#ffffff',rough,coat=coat);t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=img(path);i.interpolation='Cubic'
    t.links.new(i.outputs['Color'],b.inputs['Base Color'])
    if alpha:t.links.new(i.outputs['Alpha'],b.inputs['Alpha'])
    if emit:t.links.new(i.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def sheet(x,y,z,w,h,m,rot=0,sub=0):
    bm=bmesh.new();v=[bm.verts.new((u*w,q*h,0)) for u,q in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))];f=bm.faces.new(v);uv=bm.loops.layers.uv.new()
    for l,c in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=c
    return _obj2(bm,x,y,z,m,rot)
def _obj2(bm,x,y,z,m,rot):
    me=bpy.data.meshes.new('m');bm.to_mesh(me);bm.free();me.materials.append(m);o=bpy.data.objects.new('m',me);o.location=(x,y,z);o.rotation_euler.z=rot;bpy.context.collection.objects.link(o);return o
def rr(w,h,r,n=14):
    o=[]
    for cx,cy,t0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for j in range(n+1):t=math.radians(t0+90*j/n);o.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return o
def phone(screen,emit):
    """7.2 x 15.0 cm, lying in the XY plane, screen up."""
    frame=mat('pf','#23272d',.28,1);black=mat('pb','#030405',.12,coat=.4)
    O=[extr('pf',rr(7.2,15.0,1.1),-.4,.4,frame,.13,px=False,seg=8),extr('pb',rr(6.98,14.78,1.0),.3,.415,black,.02,px=False,seg=4)]
    w,h=6.62,14.42;bm=bmesh.new();q=rr(w,h,.84);f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in q]);uv=bm.loops.layers.uv.new()
    asp=712/1512;vis=(h*asp)
    for l in f.loops:x,y,_=l.vert.co;l[uv].uv=(.5+x/w,.5+y/h*(w/asp/h)**-1 if False else .5+y/h)
    sm=picmat('ps',R+'productWebsite/public/assets/images/'+screen,.09,emit,False,coat=.0);O.append(_obj2(bm,0,0,.4165,sm,0))
    O+= [box(3.62,2.2,0,.06,1.7,.22,frame,.02),box(-3.62,3.0,0,.06,1.0,.22,frame,.02),box(-3.62,1.6,0,.06,1.0,.22,frame,.02)]
    return O
def bark(name,scale):
    m=mat(name,'#ffffff',.9);t=m.node_tree;b=t.nodes['Principled BSDF'];mp=t.nodes.new('ShaderNodeMapping');uv=t.nodes.new('ShaderNodeUVMap');mp.inputs['Scale'].default_value=(*scale,1);t.links.new(uv.outputs['UV'],mp.inputs['Vector'])
    def T(f,nc):i=t.nodes.new('ShaderNodeTexImage');i.image=img(TX+f,nc);i.interpolation='Cubic';t.links.new(mp.outputs['Vector'],i.inputs['Vector']);return i
    c=T('bark01_diff.jpg',0);n=T('bark01_nor_gl.jpg',1);nm=t.nodes.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=1.0;d=T('bark01_disp.jpg',1);ds=t.nodes.new('ShaderNodeDisplacement');ds.inputs['Scale'].default_value=.95;ds.inputs['Midlevel'].default_value=.6
    h=t.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=.78;h.inputs['Value'].default_value=1.25
    t.links.new(c.outputs['Color'],h.inputs['Color']);t.links.new(h.outputs['Color'],b.inputs['Base Color']);t.links.new(n.outputs['Color'],nm.inputs['Color']);t.links.new(nm.outputs['Normal'],b.inputs['Normal']);t.links.new(d.outputs['Color'],ds.inputs['Height']);t.links.new(ds.outputs['Displacement'],t.nodes['Material Output'].inputs['Displacement']);m.displacement_method='BOTH';return m
def trunk(x,y,r,h,m,nu=700,nv=700):
    bm=bmesh.new();uv=bm.loops.layers.uv.new();V=[[bm.verts.new((x+(r+.35*math.sin(3*u/nu*math.tau+1)+.2*math.sin(5*u/nu*math.tau))*math.cos(u/nu*math.tau),y+(r+.35*math.sin(3*u/nu*math.tau+1))*math.sin(u/nu*math.tau),-h/2+h*v/nv)) for u in range(nu)] for v in range(nv+1)]
    for v in range(nv):
        for u in range(nu):
            f=bm.faces.new((V[v][u],V[v][(u+1)%nu],V[v+1][(u+1)%nu],V[v+1][u]));f.smooth=True
            for l,(a_,b_) in zip(f.loops,((u,v),(u+1,v),(u+1,v+1),(u,v+1))):l[uv].uv=(a_/nu,b_/nv)
    return _obj2(bm,0,0,0,m,0)
if kind=='trunk':
    s.view_settings.exposure=.25;world('#223a55',.35)
    # trunk 22 cm across, tracker driven most of the way in, pointing left towards the light
    trunk(0,0,11,64,bark('b',(2,1.8)),900,800)
    G=tracker();e=hold(sum(G.values(),[]))
    ang=math.radians(-132);d=Vector((math.cos(ang),math.sin(ang),0));e.rotation_euler=d.to_track_quat('Z','Y').to_euler();e.location=d*(11.2+1.15)
    bm=mat('bg','#000000');t=bm.node_tree;em=t.nodes.new('ShaderNodeEmission');tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');cr=t.nodes.new('ShaderNodeValToRGB');E=cr.color_ramp.elements;E[0].position=.36;E[0].color=hexc('#0b1712');E[1].position=.66;E[1].color=hexc('#6f97b8')
    for p,c in((.46,'#1c3327'),(.53,'#5d6f63')):x=E.new(p);x.color=hexc(c)
    ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1;ns.inputs['Detail'].default_value=1.5;mq=t.nodes.new('ShaderNodeMapping');mq.inputs['Scale'].default_value=(26,1,1.6);t.links.new(tc.outputs['Generated'],mq.inputs['Vector']);ad=t.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.42;t.links.new(mq.outputs['Vector'],ns.inputs['Vector']);t.links.new(tc.outputs['Generated'],sp.inputs[0]);t.links.new(ns.outputs['Fac'],ad.inputs[0]);sb=t.nodes.new('ShaderNodeMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=.21;t.links.new(sp.outputs['Z'],sb.inputs[0]);t.links.new(sb.outputs[0],ad.inputs[2]);t.links.new(ad.outputs[0],cr.inputs['Fac']);t.links.new(cr.outputs['Color'],em.inputs['Color']);t.links.new(em.outputs[0],t.nodes['Material Output'].inputs['Surface']);em.inputs['Strength'].default_value=1.0
    box(0,260,-210,900,1,420,bm,0)
    at=(-6,-8,0)
    area((-48,-30,26),at,10,'#ffe0c0',27000,18);area((30,-50,20),at,30,'#a9cbef',9000);area((-30,42,12),at,8,'#9cc7f5',26000,30)
    if wide:cam((-11.5,-58,4),(-11.5,0,.4),lens=82,f=1.1,focus=tuple(d*12.4));W,H=3840,2160
    else:cam((-7,-58,4),(-7,0,-3.2),lens=66,f=1.1,focus=tuple(d*12.4));W,H=1600,2600
elif kind=='phone':
    s.view_settings.exposure=.2;world('#1b3350',.25);e=group(phone('app-farm-map.webp',.95));e.rotation_euler=(math.radians(84),math.radians(0),math.radians(-24));e.location=(0,0,0)
    fl=mat('f','#0a121d',.22);box(0,0,-7.66,300,300,.1,fl,0)
    bg=mat('w','#000000',1);t=bg.node_tree;em=t.nodes.new('ShaderNodeEmission');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');gr=t.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';cr=t.nodes.new('ShaderNodeValToRGB');mp.inputs['Scale'].default_value=(.011,1,.018);E=cr.color_ramp.elements;E[0].color=hexc('#050b14');E[1].color=hexc('#2f74b4')
    x=E.new(.5);x.color=hexc('#0d2440')
    for A,B in((tc.outputs['Object'],mp.inputs['Vector']),(mp.outputs['Vector'],gr.inputs['Vector']),(gr.outputs['Color'],cr.inputs['Fac']),(cr.outputs['Color'],em.inputs['Color']),(em.outputs[0],t.nodes['Material Output'].inputs['Surface'])):t.links.new(A,B)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,90,0));b=bpy.context.object;b.data.materials.append(bg)
    for v in b.data.vertices:v.co=(v.co.x*600,0,v.co.y*400)
    area((-30,-10,22),(0,0,0),4,'#ffffff',6500,24);area((28,8,14),(0,0,0),5,'#8cc6fb',9000,26);area((0,-60,30),(0,0,0),30,'#dbeafa',5000)
    if wide:cam((0,-78,2.5),(-9.6,0,.55),lens=84,f=2.8,focus=(0,0,0));W,H=3840,2160
    else:cam((0,-78,2.5),(0,0,-5.2),lens=72,f=2.8,focus=(0,0,0));W,H=1600,2600
else:
    s.view_settings.exposure=.75;world('#e6edf5',.45);s.view_settings.look='AgX - Base Contrast'
    top=mat('top','#d9dde1',.62);grain(top,60,.05);box(0,0,-1,120,120,1,top,0)
    G=tracker()
    def lay(objs,centre,x,y,z,k,face,spin=0):
        """Stand a part on the table: face = model direction that should look up."""
        e=hold(objs,centre);up={'+y':Matrix.Rotation(math.pi/2,4,'X'),'-y':Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Rotation(math.pi,4,'Z') if False else Matrix.Rotation(-math.pi/2,4,'X'),'+z':Matrix.Identity(4)}[face]
        e.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(spin,4,'Z')@up@Matrix.Scale(k,4)
        bpy.context.view_layer.update();low=min((o.matrix_world@Vector(c)).z for o in objs for c in o.bound_box);e.location.z+=.02-low;return e
    whole=copy(sum(G.values(),[]))
    for o in G['house']:bpy.data.objects.remove(o)
    # 1. Connected hardware
    lay(G['board'],(0,0,.6),-22.6,2.6,2.3,6.0,'+y',0)
    lay(G['battery'],(0,0,-.85),-16.3,-3.4,2.45,5.0,'+y',math.radians(7))
    lay(G['antenna'],(0,0,1.86),-16.6,6.6,.3,2.7,'+z');lay(G['seal'],(0,0,1.1),-18.6,-9.1,.15,1.9,'+z')
    lay(G['cap'],(0,0,1.02),-23.4,-6.8,.05,2.2,'+z')
    im=img(R+'shastra/S4_SubGateway_Front_Elevation_4K.png');m=picmat('sg',R+'shastra/S4_SubGateway_Front_Elevation_4K.png',.6);sheet(-6.2,0,1.5,33,33*im.size[1]/im.size[0],m)
    # 3. Software
    e=group(phone('app-home.webp',.5));e.location=(7.0,0,.5);e.scale=(1.16,)*3;e.rotation_euler.z=math.radians(-4)
    # 4. Product innovation: drawing underneath, finished tracker on top
    pm=picmat('paper',S+'drawing.png',.85,0,False)
    for q in (pm,):pass
    sheet(20.0,.2,.03,12.2,17.2,pm,math.radians(5))
    lay(whole,(0,0,0),22.2,-1.6,2.95,2.35,'+y',math.radians(-24))
    pen=mat('pen','#14181d',.35);pt=mat('pt','#c9ced3',.25,1);p=[cyl(0,0,0,.36,10.5,pen,40,.05),cyl(0,0,5.6,.3,.9,pt,40,.05)];bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=.3,radius2=.05,depth=.9);p.append(_obj2(bm,0,0,6.45,pt,0));g=group(p);g.rotation_euler=(math.radians(90),0,math.radians(28));g.location=(16.4,-5.6,.42)
    area((-34,30,46),(0,0,0),16,'#fff3e2',46000,16);area((40,10,50),(0,0,0),40,'#dcebfb',9000)
    cam((0,-.01,190),(0,0,0),lens=125);bpy.context.scene.camera.rotation_euler=(0,0,0);W,H=3840,1500
    if kind=='bench':
        s.view_settings.exposure=.35;cam((-33,-30,19),(-19.6,-.2,1.6),lens=62,f=.55,focus=(-22,.6,3));W,H=2000,2500
render(out,int(W*scale),int(H*scale),samp)
