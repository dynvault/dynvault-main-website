import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
a=sys.argv[sys.argv.index('--')+1:];kind,lit,out,scale,samp=a[0],a[1]=='1',a[2],float(a[3]),int(a[4]);wide=kind=='wide'
s=reset();s.view_settings.exposure=.3;world('#0a1526',.25);s.cycles.max_bounces=12;s.cycles.adaptive_threshold=.01
metal=mat('shell','#e6ebf1',.27,1);t=metal.node_tree
# fine brushed grain, so the metal reads as metal at 4K
n=t.nodes.new('ShaderNodeTexNoise');mp=t.nodes.new('ShaderNodeMapping');tc=t.nodes.new('ShaderNodeTexCoord');mp.inputs['Scale'].default_value=(4,420,4);n.inputs['Scale'].default_value=3;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.05;b.inputs['Distance'].default_value=.01
t.links.new(tc.outputs['Object'],mp.inputs['Vector']);t.links.new(mp.outputs['Vector'],n.inputs['Vector']);t.links.new(n.outputs['Fac'],b.inputs['Height']);t.links.new(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal'])
polish=mat('polish','#f4f8fc',.07,1);dark=mat('dark','#0a0f18',.3,.7)
core=mat('core','#78b9f2',.4,emit='#5fb0f5',es=7 if lit else .1)
glass=mat('leaf','#7fb4ff',.01,trans=1,ior=1.47,coat=0)
O=[]
O.append(extr('back',rpath(BODY),-.38,-.03,metal,.03,seg=6));O.append(extr('front',rpath(BODY),.03,.36,metal,.02,seg=6));O.append(extr('face',rpath(BODY),.3,.385,polish,.022,seg=6,offset=.0));O.append(extr('inlay',rpath(BODY),.34,.392,metal,.004,offset=.03))
O.append(extr('core',rpath(BODY),-.05,.05,core,.004,offset=.03))
O.append(extr('tray',rpath([(186,142,16),(326,142,14),(326,369,18),(186,369,18)]),-.32,-.22,dark,.01))
M=boardmats(ts=1.5 if lit else .06,tr='#6db6f7',sub='#07101d');x0,y1=P(191,147);x1,y0=P(321,364)
O.append(box((x0+x1)/2,(y0+y1)/2,-.22,x1-x0+.05,y1-y0+.05,.05,M['board'],.005))
O+=circuit(x0,y0,x1,y1,-.17,M,seed=5,chip=.44,center=((x0+x1)/2-.05,(y0+y1)/2-.32),dens=1.9,tw=.0062)
f=bpy.data.curves.new('t','FONT');f.body='DYNVAULT';f.size=.062;f.space_character=1.25;f.align_x='CENTER';f.extrude=.002;fp='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
if os.path.exists(fp):f.font=bpy.data.fonts.load(fp)
c=((x0+x1)/2-.05,(y0+y1)/2-.32);tx=bpy.data.objects.new('t',f);tx.location=(c[0],c[1]-.02,-.119);bpy.context.collection.objects.link(tx);f.materials.append(mat('ct','#a9c6e4',.5));O.append(tx)
for x,y in((170,116),(354,386),(158,386),(354,281)):
    q=P(x,y);O.append(cyl(*q,.386,.05,.012,polish,48,.003));O.append(cyl(*q,.399,.026,.002,dark,6))
O.append(extr('leaf',leafpts(),-.1,.4,glass,.04,seg=8))
# light source hidden behind the key, seen through it
gl=mat('gl','#2f7bf5',.5,emit='#2e7cf6',es=1.5 if lit else .05);O.append(extr('lg',leafpts(6),-.165,-.15,gl,.002))
g=group(O);g.rotation_euler=(math.pi/2,0,math.radians(-27));g.location=(0,0,1.755)
fl=mat('floor','#04070d',.14,0,coat=.2);t=fl.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.1;n.inputs['Detail'].default_value=10;r=t.nodes.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=.08;r.inputs['To Max'].default_value=.24;t.links.new(n.outputs['Fac'],r.inputs['Value']);t.links.new(r.outputs['Result'],t.nodes['Principled BSDF'].inputs['Roughness'])
bpy.ops.mesh.primitive_plane_add(size=90);FL=bpy.context.object;FL.data.materials.append(fl)
# circuit running from the mark across the floor
R=random.Random(12);ft=mat('ft','#5fb0f5',.4,emit='#4a9df0',es=1.1 if lit else .02);fd=mat('fd','#cfe6fb',.4,emit='#bfe0ff',es=2.5 if lit else .03)
for side in(-1,1):
    for i in range(9):
        k=i-4;y=k*.13;x=side*(1.0+abs(k)*.05);p=[(side*.2,y),(x,y)]
        x+=side*(.25+abs(k)*.22);p.append((x,y));dy=k*.34;x+=side*abs(dy);y+=dy;p.append((x,y));x+=side*(1.0+R.random()*4.6);p.append((x,y))
        if i%2:
            dy=(1 if k>0 else -1)*(.25+R.random()*.35);x+=side*abs(dy);y+=dy;p.append((x,y));x+=side*(.8+R.random()*3);p.append((x,y))
        wire([(u,v,.003) for u,v in p],.0065,ft);cyl(x,y,0,.045,.01,fd,32)
w=mat('sky','#000000',1);t=w.node_tree;em=t.nodes.new('ShaderNodeEmission');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');gr=t.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';cr=t.nodes.new('ShaderNodeValToRGB')
mp.inputs['Scale'].default_value=(.062,1,.12) if wide else (.1,1,.1);mp.inputs['Location'].default_value=(0,0,-.1)
E=cr.color_ramp.elements;E[0].position=0;E[0].color=hexc('#02050a');E[1].position=1;E[1].color=hexc('#4a9be4')
for ps,cl in((.3,'#040b17'),(.55,'#0a2140'),(.8,'#1a4f88')):e=E.new(ps);e.color=hexc(cl)
for A,B in((tc.outputs['Object'],mp.inputs['Vector']),(mp.outputs['Vector'],gr.inputs['Vector']),(gr.outputs['Color'],cr.inputs['Fac']),(cr.outputs['Color'],em.inputs['Color']),(em.outputs['Emission'],t.nodes['Material Output'].inputs['Surface'])):t.links.new(A,B)
em.inputs['Strength'].default_value=.85 if lit else .2
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,10,0));b=bpy.context.object;b.data.materials.append(w)
for v in b.data.vertices:v.co=(v.co.x*70,0,v.co.y*70)
at=(0,0,1.8)
area((-5.2,-5.5,6.5),at,3.2,'#f2f7ff',520,3.2);area((-6.5,-1.2,2.4),at,.5,'#ffffff',330,6);area((5.2,1.6,3.0),at,.9,'#7cc0fa',620,6);area((-3.8,3.4,3.4),at,.8,'#4e8cf5',380,5);area((2.5,-7,5.5),at,2,'#cfe4fb',110,1);area((0,.5,7.5),at,3,'#dcecff',160,.6)
area((3.2,-9,3.2),at,5,'#eaf3ff',420,4)
rc=bpy.data.collections.new('lit');bpy.context.scene.collection.children.link(rc)
for o in list(bpy.context.scene.objects):
    if o.type in('MESH','CURVE','FONT') and o is not FL:rc.objects.link(o)
for o in bpy.context.scene.objects:
    if o.type=='LIGHT':o.light_linking.receiver_collection=rc
if kind=='chip':
    from mathutils import Matrix
    M4=Matrix.Translation(g.location)@g.rotation_euler.to_matrix().to_4x4();T=M4@Vector((c[0],c[1]+.05,-.12));C=M4@Vector((c[0]-.95,c[1]-1.25,2.35))
    area(tuple(M4@Vector((c[0]+1.6,c[1]+2.2,2.2))),tuple(T),.8,'#cfe6ff',26,1.6)
    cam(tuple(C),tuple(T),lens=62,f=.9,focus=tuple(T),shift=(-.06,.02));W,H=2400,1800
elif wide:cam((0,-14.2,3.5),(0,0,1.5),lens=48,shift=(.0,-.035));W,H=3840,2160
else:cam((0,-14.2,3.5),(0,0,1.5),lens=52,shift=(0,-.165));W,H=1600,2600
render(out,int(W*scale),int(H*scale),samp)
