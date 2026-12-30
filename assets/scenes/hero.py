import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
a=sys.argv[sys.argv.index('--')+1:];kind,lit,out,scale,samp=a[0],a[1]=='1',a[2],float(a[3]),int(a[4])
reset();bpy.context.scene.view_settings.exposure=.35;world('#05080f',.35)
white=mat('shell','#e9eef4',.34,0,coat=.25);grain(white,420,.05)
core=mat('core','#78b9f2',.4,emit='#78b9f2',es=5 if lit else .12)
glass=mat('leaf','#1f6cf0',.08,trans=.6,ior=1.36,emit='#2f7bf5',es=.65 if lit else .06,coat=1)
dark=mat('dark','#0c1018',.35,.6)
O=[]
O.append(extr('back',rpath(BODY),-.36,-.03,white,.035));O.append(extr('front',rpath(BODY),.03,.36,white,.035));O.append(extr('core',rpath(BODY),-.05,.05,core,.004,offset=.035))
O.append(extr('tray',rpath([(x,y,r+4) for x,y,r in [(185,141,16),(327,141,14),(327,370,18),(185,370,18)]]),-.30,-.2,dark,.01))
M=boardmats(ts=3.2 if lit else .08);x0,y1=P(191,147);x1,y0=P(321,364)
O.append(box((x0+x1)/2,(y0+y1)/2,-.2,x1-x0+.05,y1-y0+.05,.05,M['board'],.005))
O+=circuit(x0,y0,x1,y1,-.15,M,seed=5,chip=.44,center=((x0+x1)/2-.05,(y0+y1)/2-.32),dens=1.3)
O.append(extr('leaf',leafpts(),-.12,.36,glass,.045,seg=6))
g=group(O);g.rotation_euler=(math.pi/2,0,math.radians(-31));g.location=(0,0,1.755)
fl=mat('floor','#070b13',.2,0,coat=.3);t=fl.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=8;r=t.nodes.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=.12;r.inputs['To Max'].default_value=.36;t.links.new(n.outputs['Fac'],r.inputs['Value']);t.links.new(r.outputs['Result'],t.nodes['Principled BSDF'].inputs['Roughness'])
bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(fl)
# horizon glow
w=mat('sky','#000000',1);t=w.node_tree;em=t.nodes.new('ShaderNodeEmission');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');gr=t.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';cr=t.nodes.new('ShaderNodeValToRGB')
mp.inputs['Scale'].default_value=(.075,1,.13);mp.inputs['Location'].default_value=(-.03,0,-.12)
E=cr.color_ramp.elements;E[0].position=0;E[0].color=hexc('#02050a');E[1].position=1;E[1].color=hexc('#5fb0f0');e=E.new(.3);e.color=hexc('#050d1a');e=E.new(.55);e.color=hexc('#0c2646');e=E.new(.8);e.color=hexc('#205a98')
for A,B in((tc.outputs['Object'],mp.inputs['Vector']),(mp.outputs['Vector'],gr.inputs['Vector']),(gr.outputs['Color'],cr.inputs['Fac']),(cr.outputs['Color'],em.inputs['Color']),(em.outputs['Emission'],t.nodes['Material Output'].inputs['Surface'])):t.links.new(A,B)
em.inputs['Strength'].default_value=.8 if lit else .22
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,9,0),rotation=(math.pi/2,0,0));b=bpy.context.object;b.data.materials.append(w)
me=b.data
for v in me.vertices:v.co*=60
b.rotation_euler=(0,0,0)
for v in me.vertices:v.co=(v.co.x,0,v.co.y)
k=area((-4.2,-2.6,6.2),(-.6,0,2.4),1.4,'#eef5ff',560,3);k.visible_glossy=False;area((4.6,2.2,3.4),(0,0,1.8),1.6,'#78b9f2',700,5).visible_glossy=False;z=area((-3.6,2.6,2.6),(0,0,1.6),1.2,'#4e8cf5',420,4);z.visible_glossy=False;area((1.5,-6,.9),(0,0,1.6),3,'#ffffff',50)
if kind=='wide':cam((-1.75,-11.6,1.35),(-1.75,0,1.98),lens=52,f=2.2,focus=(-.1,-.4,1.8));W,H=2560,1440
else:cam((0,-11,1.3),(0,0,1.15),lens=58,f=2.6,focus=(0,-.4,1.8));W,H=1200,1800
render(out,int(W*scale),int(H*scale),samp)
