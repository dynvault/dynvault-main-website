import bpy,math,random,sys
from mathutils import Vector
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.transmission_bounces=8;c.sample_clamp_indirect=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.02
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';return s
def hexc(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in v)+(1,)
def mat(n,col='#ffffff',rough=.5,metal=0,emit=None,es=0,trans=0,coat=0,ior=1.45,sss=0,alpha=1):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=hexc(col);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Transmission Weight'].default_value=trans;I['Coat Weight'].default_value=coat;I['IOR'].default_value=ior;I['Alpha'].default_value=alpha
    if emit:I['Emission Color'].default_value=hexc(emit);I['Emission Strength'].default_value=es
    return m
def grain(m,scale=260,strength=.04):
    t=m.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=.02
    t.links.new(n.outputs['Fac'],b.inputs['Height']);t.links.new(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal'])
def P(x,y):return((x-256)/100,(254-y)/100)
def rpath(pts):
    """pts: (x,y,r) px, rounded polygon -> 2D points"""
    out=[];n=len(pts)
    for i,(x,y,r) in enumerate(pts):
        p=Vector((x,y));a=Vector(pts[i-1][:2]);b=Vector(pts[(i+1)%n][:2])
        if r<=0:out.append(p);continue
        u=(a-p).normalized();v=(b-p).normalized();c=p+u*r+v*r;s0=p+u*r;k=max(6,int(r/2.2)) if r>2 else 28
        for j in range(k+1):
            t=j/k*math.pi/2;out.append(c-v*r*math.cos(t)-u*r*math.sin(t))
    return out
BODY=[(125,80,86),(256,80,16),(256,147,0),(191,147,16),(191,364,18),(321,364,18),(321,256,0),(387,256,18),(387,429,88),(125,429,88)]
WINDOW=[(191,147,16),(321,147,14),(321,364,18),(191,364,18)]
def leafpts(g=1.6):
    x0,y0,x1,y1=256+g,147+g,321-g,256-g;o=[Vector((x0,y0))]
    for j in range(9):t=j/8*math.pi/2;o.append(Vector((x1-14+14*math.sin(t),y0+14-14*math.cos(t))))
    for j in range(33):t=j/32*math.pi/2;o.append(Vector((x1-(x1-x0)*math.sin(t),y1-56+56*math.cos(t))))
    return o
def extr(name,pts,z0,z1,m,bevel=.03,px=True,seg=4,offset=0):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';s=c.splines.new('POLY');q=[P(*p) if px else tuple(p) for p in pts];s.points.add(len(q)-1)
    for i,p in enumerate(q):s.points[i].co=(p[0],p[1],0,1)
    s.use_cyclic_u=True;c.extrude=(z1-z0)/2-bevel;c.bevel_depth=bevel;c.bevel_resolution=seg;c.offset=-bevel-offset
    o=bpy.data.objects.new(name,c);o.location.z=(z0+z1)/2;bpy.context.collection.objects.link(o);c.materials.append(m);return o
import bmesh
def _obj(bm,x,y,z,m,rot=0):
    me=bpy.data.meshes.new('m');bm.to_mesh(me);bm.free();me.materials.append(m)
    for p in me.polygons:p.use_smooth=False
    o=bpy.data.objects.new('m',me);o.location=(x,y,z);o.rotation_euler.z=rot;bpy.context.collection.objects.link(o);return o
def box(x,y,z,sx,sy,sz,m,bevel=.01,rot=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=(v.co.x*sx,v.co.y*sy,(v.co.z+.5)*sz)
    if bevel:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bevel,sz*.4),segments=2,affect='EDGES',profile=.5)
    return _obj(bm,x,y,z,m,rot)
def cyl(x,y,z,r,h,m,v=48,bevel=0):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=r,radius2=r,depth=h)
    if bevel:bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6],offset=bevel,segments=2,affect='EDGES',profile=.5)
    o=_obj(bm,x,y,z+h/2,m)
    for p in o.data.polygons:p.use_smooth=abs(p.normal.z)<.5
    return o
def ball(x,y,z,r,m,sz=1,seg=20):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2+2,radius=r);o=_obj(bm,x,y,z,m);o.scale.z=sz
    for p in o.data.polygons:p.use_smooth=True
    return o
def wire(pts,r,m,cyc=False):
    c=bpy.data.curves.new('w','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts):s.points[i].co=(*p,1)
    s.use_cyclic_u=cyc;o=bpy.data.objects.new('w',c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def area(loc,at,size,col,power,sy=None,vis=False):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=hexc(col)[:3];l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);o.visible_camera=vis;return o
def cam(loc,at,lens=60,ortho=None,f=None,focus=None,shift=(0,0)):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.shift_x,c.shift_y=shift
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(focus or at)-Vector(loc)).length
    bpy.context.collection.objects.link(o);bpy.context.scene.camera=o;return o
def world(col,s=1):
    w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=hexc(col);w.node_tree.nodes['Background'].inputs[1].default_value=s;bpy.context.scene.world=w
def group(objs,name='g'):
    e=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(e)
    for o in objs:
        if o.parent is None:o.parent=e
    return e
def circuit(x0,y0,x1,y1,z,M,seed=1,chip=.42,center=None,dens=1.0,tw=.008,keep=None):
    """Board detail inside a rectangle: chip, fan-out traces, parts. M: dict chip,metal,trace,part,pad"""
    R=random.Random(seed);objs=[];cx,cy=center or((x0+x1)/2,(y0+y1)/2);occ=[]
    ok=lambda x,y,p=.03:x0+p<x<x1-p and y0+p<y<y1-p and(keep is None or keep(x,y))
    objs.append(box(cx,cy,z,chip,chip,.05,M['chip'],.008));n=max(6,int(chip/.045));h=chip/2
    for side in range(4):
        for i in range(n):
            t=-h+chip*(i+.5)/n;dx,dy=[(1,0),(0,1),(-1,0),(0,-1)][side];px,py=(cx+dx*h+(-dy)*t,cy+dy*h+dx*t)
            objs.append(box(px+dx*.02,py+dy*.02,z,.045 if dx else .018,.045 if dy else .018,.012,M['metal'],0))
            if i%2==0 or R.random()<.35:
                p=[(px+dx*.03,py+dy*.03)];L=.08+.05*abs(i-n/2)*.6+R.random()*.25;sg=1 if t>0 else -1
                for (ax,ay,l) in[(dx,dy,L),((dx-dy*sg),(dy+dx*sg),.05+abs(t)*.7*R.random()+.04),(dx,dy,.15+R.random()*1.6)]:
                    x,y=p[-1];k=max(2,int(l/.03))
                    for j in range(1,k+1):
                        q=(x+ax*l*j/k,y+ay*l*j/k)
                        if not ok(*q):break
                        p.append(q)
                    else:continue
                    break
                if len(p)>3:
                    objs.append(wire([(a,b,z+.004) for a,b in p],tw,M['trace']));ex,ey=p[-1];objs.append(cyl(ex,ey,z,.019,.008,M['pad'],20));occ+=p[::3]
    tries=0;placed=0;want=int((x1-x0)*(y1-y0)*22*dens)
    while placed<want and tries<4000:
        tries+=1;x,y=R.uniform(x0,x1),R.uniform(y0,y1);w,l,hh=R.choice([(.035,.07,.025),(.05,.09,.035),(.07,.12,.04),(.13,.13,.04),(.03,.055,.02)]);r=max(w,l)*.75
        if not(ok(x-r,y,0)and ok(x+r,y,0)and ok(x,y-r,0)and ok(x,y+r,0)):continue
        if abs(x-cx)<h+.09+r and abs(y-cy)<h+.09+r:continue
        if any((x-a)**2+(y-b)**2<(r+.02)**2 for a,b in occ):continue
        if R.random()<.5:w,l=l,w
        big=max(w,l)>.12;objs.append(box(x,y,z,w,l,hh,M['chip'] if big else M['part'],.004))
        if not big:
            for s in(-1,1):
                if l>w:objs.append(box(x,y+s*l*.42,z,w*1.04,l*.22,hh*1.04,M['metal'],.003))
                else:objs.append(box(x+s*w*.42,y,z,w*.22,l*1.04,hh*1.04,M['metal'],.003))
        occ+=[(x,y),(x+w/2,y),(x-w/2,y),(x,y+l/2),(x,y-l/2)];placed+=1
    return objs
def boardmats(tr='#78b9f2',ts=5,sub='#0a1220'):
    return dict(board=mat('board',sub,.38,coat=.4),chip=mat('chip','#0b0d12',.32,coat=.3),metal=mat('metal','#d9dde2',.22,1),trace=mat('trace',tr,.4,emit=tr,es=ts),part=mat('part','#33404f',.45),pad=mat('pad','#e9c79b',.25,1))
def render(path,w,h,samples,transparent=False):
    s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.cycles.samples=samples;s.render.film_transparent=transparent;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB';s.render.filepath=path;bpy.ops.render.render(write_still=True)
