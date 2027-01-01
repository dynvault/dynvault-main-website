# A realistic blue circuit board: solder mask over routed copper, tinned joints, silkscreen and real part types.
# The layout (parts, tracks, vias) is worked out first and drawn second, so the digital twin can draw the same board as lines.
import heapq,os
from lib import *
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G=.02 # routing grid; chip pins sit on every second line
DIRS=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]

def pcbmats():
    """Board materials. `mask` covers the copper plane, `gap` bare laminate around tracks, `track` copper under mask."""
    def grainy(m,scale,st,dist=.002):
        t=m.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;tc=t.nodes.new('ShaderNodeTexCoord');b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist
        t.links.new(tc.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs['Fac'],b.inputs['Height']);t.links.new(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal']);return m
    return dict(
        mask=grainy(mat('mask','#04318f',.3,coat=.6),90,.1),gap=grainy(mat('gap','#021747',.36,coat=.6),90,.1),track=grainy(mat('track','#0d50c6',.27,coat=.6),90,.08),
        fr4=grainy(mat('fr4','#cdb983',.75),140,.5),gold=mat('gold','#eec373',.24,1),tin=grainy(mat('tin','#d3d7dc',.24,1),60,.35,.004),
        silk=mat('silk','#f3f6f8',.6),hole=mat('hole','#05080c',.7),
        epoxy=grainy(mat('epoxy','#17181b',.5),420,.5,.0015),laser=mat('laser','#aab0b7',.6),
        mlcc=mat('mlcc','#b08d62',.45),ceramic=mat('ceramic','#e9e8e2',.5),res=mat('res','#16171a',.32),
        can=grainy(mat('can','#d2d6da',.3,1),30,.1),ferrite=grainy(mat('ferrite','#3a3c40',.7),200,.5),tant=mat('tant','#d99a2b',.42),
        plastic=mat('plastic','#ece7da',.45),led=mat('led','#dff0ff',.3,emit='#6fbcff',es=2.5))

class Geo:
    """Collects simple shapes into one mesh per material."""
    def __init__(s,M):s.M=M;s.d={}
    def loft(s,m,rings,cap=True,smooth=False):
        v,f,sm=s.d.setdefault(m,([],[],[]));k=len(v);n=len(rings[0])
        for r in rings:v.extend(r)
        for i in range(len(rings)-1):
            for j in range(n):f.append((k+i*n+j,k+i*n+(j+1)%n,k+(i+1)*n+(j+1)%n,k+(i+1)*n+j));sm.append(smooth)
        if cap:f.append(tuple(k+(len(rings)-1)*n+j for j in range(n)));sm.append(False)
    @staticmethod
    def rr(x,y,z,w,l,r,n=3):
        r=max(1e-4,min(r,w/2*.98,l/2*.98));o=[]
        for cx,cy,a in((w/2-r,l/2-r,0),(-w/2+r,l/2-r,1),(-w/2+r,-l/2+r,2),(w/2-r,-l/2+r,3)):
            for j in range(n+1):t=(a+j/n)*math.pi/2;o.append((x+cx+r*math.cos(t),y+cy+r*math.sin(t),z))
        return o
    def box(s,m,x,y,z,w,l,h,b=.005,r=.005):s.loft(m,[s.rr(x,y,z,w,l,r),s.rr(x,y,z+h-b,w,l,r),s.rr(x,y,z+h-b*.3,w-b*.6,l-b*.6,r),s.rr(x,y,z+h,w-2*b,l-2*b,r)])
    def disc(s,m,x,y,z,r,h,b=.001,n=28):
        c=lambda q,zz:[(x+q*math.cos(i/n*2*math.pi),y+q*math.sin(i/n*2*math.pi),zz) for i in range(n)]
        s.loft(m,[c(r,z),c(r,z+h-b),c(r-b,z+h)],smooth=False)
    def ribbon(s,m,p,w,z0,z1):
        L=[];Rr=[];n=len(p)
        for i in range(n):
            a=Vector(p[max(i-1,0)]);b=Vector(p[i]);c=Vector(p[min(i+1,n-1)]);d0=(b-a).normalized() if i else (c-b).normalized();d1=(c-b).normalized() if i<n-1 else d0
            t=(d0+d1).normalized();nn=Vector((-t.y,t.x));k=w/2/max(.5,nn.dot(Vector((-d0.y,d0.x))));L.append(b+nn*k);Rr.append(b-nn*k)
        v,f,sm=s.d.setdefault(m,([],[],[]));k=len(v)
        for l,r in zip(L,Rr):v.extend([(l.x,l.y,z0),(l.x,l.y,z1),(r.x,r.y,z1),(r.x,r.y,z0)])
        for i in range(n-1):
            for j in range(3):q=k+i*4+j;f.append((q,q+1,q+5,q+4));sm.append(False)
    def lead(s,m,x,y,dx,dy,w,path,t=.007):
        px,py=-dy,dx;R=[]
        for u,z in path:R.append([(x+dx*u+px*w/2*a,y+dy*u+py*w/2*a,z+b) for a,b in((-1,0),(1,0),(1,t),(-1,t))])
        s.loft(m,R)
    def done(s):
        out=[]
        for m,(v,f,sm) in s.d.items():
            me=bpy.data.meshes.new('pcb_'+m);me.from_pydata(v,[],f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(me);bm.free()
            for p,q in zip(me.polygons,sm):p.use_smooth=q
            me.materials.append(s.M[m]);o=bpy.data.objects.new('pcb_'+m,me);bpy.context.collection.objects.link(o);out.append(o)
        return out

def label(t,x,y,z,size,m,rot=0,sp=1.1):
    f=bpy.data.curves.new('t','FONT');f.body=t;f.size=size;f.space_character=sp;f.align_x='CENTER';f.align_y='CENTER';f.extrude=.0006
    if os.path.exists(FONT):f.font=bpy.data.fonts.load(FONT,check_existing=True)
    o=bpy.data.objects.new('t',f);o.location=(x,y,z);o.rotation_euler.z=rot;bpy.context.collection.objects.link(o);f.materials.append(m);return o

# name: width, length, height, kind (length runs between the two terminals)
PASSIVE=[('C',.036,.068,.034,'mlcc'),('R',.036,.068,.02,'res'),('C',.052,.1,.05,'mlcc'),('R',.052,.1,.026,'res'),('C',.078,.125,.062,'mlcc')]

class Board:
    def __init__(s,x0,y0,x1,y1,keep,seed=1):
        """keep(x,y,margin): is this point on the board, at least `margin` from its edge and holes?"""
        s.b=(x0,y0,x1,y1);s.keep=keep;s.R=random.Random(seed);s.parts=[];s.rects=[];s.pads=[];s.tracks=[];s.vias=[];s.text=[];s.own={};s.net=0;s.cnt={}
    def cell(s,x,y):return(round(x/G),round(y/G))
    def ref(s,k):s.cnt[k]=s.cnt.get(k,0)+1;return f'{k}{s.cnt[k]}'
    def claim(s,x,y,w,l,o,m=.0):
        a=s.cell(x-w/2-m,y-l/2-m);b=s.cell(x+w/2+m,y+l/2+m)
        for i in range(a[0],b[0]+1):
            for j in range(a[1],b[1]+1):
                if o<0 or s.own.get((i,j)) is None:s.own[i,j]=o
    def free(s,x,y,w,l,m=.02,edge=.05):
        if not all(s.keep(x+i*w/2,y+j*l/2,edge) for i in(-1,0,1) for j in(-1,0,1)):return False
        return all(abs(x-a)>=(w+c)/2+m or abs(y-b)>=(l+d)/2+m for a,b,c,d in s.rects)
    def body(s,kind,x,y,w,l,h,**k):s.parts.append(dict(kind=kind,x=x,y=y,w=w,l=l,h=h,**k));s.claim(x,y,w,l,-1)
    def ic(s,x,y,n,h=.05,mark=None,sides=(0,1,2,3),ref='U',size=None):
        """A chip with gull-wing leads, n per side, on the routing grid."""
        x,y=round(x/G)*G,round(y/G)*G;w=n*.04+.03;l=w if len(sides)==4 else n*.04+.03
        if len(sides)==2:w=size or .2;w=round(w/2/G)*2*G+.01
        if n%2==0:ox=G
        else:ox=0
        L=.06;s.body('ic',x,y,w,l,h,n=n,sides=sides,mark=mark,L=L,ref=s.ref(ref));s.rects.append((x,y,w+2*L+.03,l+2*L+.03 if len(sides)==4 else l+.03))
        for sd in sides:
            dx,dy=DIRS[sd*2];hw=(w if dx else l)/2
            for i in range(n):
                t=(i-(n-1)/2)*.04;e=hw+L*.72;px,py=x+dx*e-dy*t,y+dy*e+dx*t;s.net+=1
                c=s.cell(px,py);
                for q in(-1,0,1):s.own[c[0]+dx*q,c[1]+dy*q]=s.net
                s.pads.append(dict(x=px,y=py,w=.056 if dx else .021,l=.021 if dx else .056,d=(dx,dy),net=s.net,pin=True,used=False))
    def block(s,kind,x,y,w,l,h,ref=None,m=.02,**k):
        """A part without routed pins: shield, crystal, connector, inductor."""
        s.body(kind,x,y,w,l,h,ref=s.ref(ref) if ref else None,**k);s.rects.append((x,y,w+2*m,l+2*m))
    def passive(s,x,y,t,v):
        """v: terminals above each other; otherwise side by side."""
        k,w,l,h,kind=PASSIVE[t];a,b=(w,l) if v else(l,w);s.body(kind,x,y,a,b,h,v=v,ref=s.ref(k));s.rects.append((x,y,a+.045*(not v)+.012,b+.045*v+.012))
        for q in(-1,1):
            dx,dy=(0,q) if v else(q,0);e=l/2;s.net+=1;px,py=x+dx*e,y+dy*e;pw,pl=(w+.01,.05) if v else(.05,w+.01);s.claim(px,py,pw-.012,pl-.012,0);c=s.cell(px,py)
            for i in range(-2,3):
                for j in range(-2,3):
                    if s.own.get((c[0]+i,c[1]+j))==0 or(i,j)==(0,0):s.own[c[0]+i,c[1]+j]=s.net
            s.pads.append(dict(x=px,y=py,w=pw,l=pl,d=(dx,dy),net=s.net,pin=False,used=False))
    def fill(s,want,tries=6000):
        """Passives in tidy rows, the way a pick-and-place board is laid out."""
        x0,y0,x1,y1=s.b;done=0
        while done<want and tries:
            tries-=1;R=s.R;t=R.choices(range(5),(6,5,4,3,2))[0];k,w,l,h,_=PASSIVE[t];v=R.random()<.5;n=R.choice((1,2,2,3,3,4,5));st=math.ceil((w+.034)/G)*G
            x=round(R.uniform(x0,x1)/G)*G;y=round(R.uniform(y0,y1)/G)*G;P_=[(x+i*st,y) if v else(x,y+i*st) for i in range(n)]
            a,b=(w+.012,l+.06) if v else(l+.06,w+.012)
            if all(s.free(px,py,a,b,.012,.06) for px,py in P_):
                # A little air around the row keeps room for tracks.
                cx=sum(p[0] for p in P_)/n;cy=sum(p[1] for p in P_)/n
                if not s.free(cx,cy,a+(n-1)*st*v,b+(n-1)*st*(not v),.03,.06):continue
                for p in P_:s.passive(*p,t,v)
                done+=n
    def find(s,a,b,net,cap=9000):
        """Shortest track on the grid with 45 degree corners only."""
        h=lambda c:max(abs(c[0]-b[0]),abs(c[1]-b[1]))+.414*min(abs(c[0]-b[0]),abs(c[1]-b[1]));Q=[(h(a),0,a,-1,None)];seen={};i=0
        while Q and cap:
            f,g,c,d,pr=heapq.heappop(Q)
            if (c,d) in seen:continue
            seen[c,d]=pr;cap-=1
            if c==b:
                o=[];k=(c,d)
                while k:o.append(k[0]);k=seen[k]
                return o[::-1]
            for e,(dx,dy) in enumerate(DIRS):
                tn=0 if d<0 else min((e-d)%8,(d-e)%8)
                if tn>1:continue
                q=(c[0]+dx,c[1]+dy)
                if (q,e) in seen:continue
                w=s.own.get(q)
                if w is not None and w!=net:continue
                if w is None and not s.keep(q[0]*G,q[1]*G,.055):continue
                if dx and dy and s.own.get((c[0]+dx,c[1]),net)not in(net,) and s.own.get((c[0],c[1]+dy),net)not in(net,):continue
                n=g+(1.414 if dx and dy else 1)+tn*1.6;heapq.heappush(Q,(n+h(q)*1.001,n,q,e,(c,d)))
        return None
    def lay(s,p,net,w):
        o=[p[0]]
        for i in range(1,len(p)-1):
            if (p[i][0]-p[i-1][0],p[i][1]-p[i-1][1])!=(p[i+1][0]-p[i][0],p[i+1][1]-p[i][1]):o.append(p[i])
        o.append(p[-1]);s.tracks.append(([(x*G,y*G) for x,y in o],w))
        for x,y in p:
            for i in(-1,0,1):
                for j in(-1,0,1):
                    if s.own.get((x+i,y+j)) is None:s.own[x+i,y+j]=net
    def via(s,c,net,r=.019):
        s.vias.append((c[0]*G,c[1]*G,r))
        for i in range(-2,3):
            for j in range(-2,3):
                if s.own.get((c[0]+i,c[1]+j)) is None:s.own[c[0]+i,c[1]+j]=net
    def room(s,c,n=2):return s.keep(c[0]*G,c[1]*G,.075) and all(s.own.get((c[0]+i,c[1]+j)) is None for i in range(-n,n+1) for j in range(-n,n+1))
    def route(s,far=1.5,skip=.08):
        """Chip pins go to passives or vias; what is left over gets a short stub to a via."""
        R=s.R;pins=[p for p in s.pads if p['pin']];R.shuffle(pins);loose=[p for p in s.pads if not p['pin']]
        for p in pins:
            if R.random()<skip:continue
            a=s.cell(p['x'],p['y']);done=False
            C=sorted((q for q in loose if not q['used'] and (q['x']-p['x'])*p['d'][0]+(q['y']-p['y'])*p['d'][1]>.06),key=lambda q:math.hypot(q['x']-p['x'],q['y']-p['y']))[:5]
            if R.random()<.55:
                for q in C[:3]:
                    if math.hypot(q['x']-p['x'],q['y']-p['y'])>far:break
                    b=s.cell(q['x'],q['y']);old=[k for k,v in s.own.items() if v==q['net']]
                    for k in old:s.own[k]=p['net']
                    t=s.find(a,b,p['net'])
                    if t:s.lay(t,p['net'],.0125);q['used']=p['used']=True;done=True;break
                    for k in old:s.own[k]=q['net']
            tries=0
            while not done and tries<14:
                tries+=1;d=R.uniform(.12,far*(.45 if tries>7 else 1));z=R.uniform(-.55,.55)*d;b=s.cell(p['x']+p['d'][0]*d-p['d'][1]*z,p['y']+p['d'][1]*d+p['d'][0]*z)
                if not s.room(b,1):continue
                t=s.find(a,b,p['net'])
                if t:s.lay(t,p['net'],.0125);s.via(b,p['net']);done=True
        for q in loose:
            if q['used']:continue
            a=s.cell(q['x'],q['y'])
            for _ in range(10):
                d=R.uniform(.07,.34);z=R.uniform(-.7,.7)*d;b=s.cell(q['x']+q['d'][0]*d-q['d'][1]*z,q['y']+q['d'][1]*d+q['d'][0]*z)
                if not s.room(b,1):continue
                t=s.find(a,b,q['net'],1500)
                if t:s.lay(t,q['net'],.02);s.via(b,q['net']);break
    def wires(s,n,far=1.1):
        """Tracks that only pass through: via to via, several side by side."""
        R=s.R;x0,y0,x1,y1=s.b;tries=n*12
        while n>0 and tries:
            tries-=1;a=s.cell(R.uniform(x0,x1),R.uniform(y0,y1));d=R.uniform(.35,far);t=R.randrange(8)*math.pi/4+R.uniform(-.3,.3);b=(a[0]+round(d*math.cos(t)/G),a[1]+round(d*math.sin(t)/G));o=R.choice(((3,0),(0,3)))
            for k in range(R.choice((1,2,3,3))):
                p,q=(a[0]+o[0]*k,a[1]+o[1]*k),(b[0]+o[0]*k,b[1]+o[1]*k)
                if not(s.room(p,1) and s.room(q,1)):break
                s.net+=1;r=s.find(p,q,s.net,3000)
                if not r or len(r)>1.5*d/G:break
                s.lay(r,s.net,.0125);s.via(p,s.net,.017);s.via(q,s.net,.017);n-=1
    def stitch(s,step=.1):
        """Ground vias over whatever copper plane is still empty."""
        x0,y0,x1,y1=s.b;k=round(step/G)
        for i in range(round(x0/G),round(x1/G),k):
            for j in range(round(y0/G),round(y1/G),k):
                if s.room((i,j),2):s.via((i,j),0,.013)
    def draw(s,z,M=None,refs=True):
        M=M or pcbmats();g=Geo(M);O=[];T=lambda *a,**k:O.append(label(*a,**k))
        for p,w in s.tracks:g.ribbon('gap',p,w+.021,z,z+.0006)
        for x,y,r in s.vias:g.disc('gap',x,y,z,r+.011,.0007,.0001)
        for p,w in s.tracks:g.ribbon('track',p,w,z,z+.0036)
        for x,y,r in s.vias:
            if r>.015:g.disc('gold',x,y,z,r,.004,.0012);g.disc('hole',x,y,z+.0015,r*.48,.003,.0004,16)
            else:g.disc('track',x,y,z,r,.0036,.001);g.disc('gap',x,y,z+.0015,r*.5,.0026,.0004,16)
        for p in s.pads:
            g.box('gap',p['x'],p['y'],z,p['w']+.016,p['l']+.016,.0009,.0001,.004);g.box('tin',p['x'],p['y'],z,p['w'],p['l'],.006,.003,.005)
        line=lambda a,b,w=.006:g.ribbon('silk',[a,b],w,z,z+.0046)
        for q in s.parts:
            k,x,y,w,l,h=(q[i] for i in('kind','x','y','w','l','h'))
            if k=='ic':
                n,L=q['n'],q['L'];g.box('epoxy',x,y,z+.006,w,l,h,.007,.006)
                for sd in q['sides']:
                    dx,dy=DIRS[sd*2];hw=(w if dx else l)/2
                    for i in range(n):t=(i-(n-1)/2)*.04;g.lead('tin',x+dx*(hw-.004)-dy*t,y+dy*(hw-.004)+dx*t,dx,dy,.016,[(0,z+h*.55),(L*.28,z+h*.55),(L*.42,z+h*.45),(L*.6,z+.012),(L*.7,z+.0065),(L*1.05,z+.0065)])
                e=.03 if len(q['sides'])==4 else .0;c=min(w,l)*.16
                g.disc('laser',x-w/2+.04,y+l/2-.04,z+h+.0058,.0095,.0008,.0001)
                a,b=w/2+.018,l/2+.018
                if len(q['sides'])==4:
                    for i,j in((1,1),(1,-1),(-1,-1),(-1,1)):line((x+i*a,y+j*(b-.035)),(x+i*a,y+j*b));line((x+i*(a+.003),y+j*b),(x+i*(a-.035),y+j*b))
                else:
                    for j in(-1,1):line((x-w/2,y+j*b),(x+w/2,y+j*b))
                g.disc('silk',x-w/2-L-.03 if len(q['sides'])==2 else x-a-.022,y+b+(.022 if len(q['sides'])==4 else -.03),z,.011,.0046,.0002)
                if q['mark']:
                    sz=min(.07,w*.16);T(q['mark'],x,y+sz*.35,z+h+.0062,sz,M['laser'],sp=1.2);T(q['ref']+'  2701',x,y-sz*.9,z+h+.0062,sz*.55,M['laser'])
            elif k in('mlcc','res'):
                v=q['v'];a,b=(w,l) if v else(l,w);e=l*.24 if v else w*.24
                if k=='mlcc':g.box('mlcc',x,y,z+.006,w*.97,l*.97,h,.006,.006)
                else:
                    g.box('ceramic',x,y,z+.006,w*.97,l*.97,h*.8,.002,.002);ww,ll=(w*.94,l*.62) if v else(w*.62,l*.94);g.box('res',x,y,z+.006+h*.5,ww,ll,h*.5,.002,.003)
                for i in(-1,1):
                    tx,ty=(x,y+i*(l-e)/2) if v else(x+i*(w-e)/2,y);tw,tl=(w*1.01,e) if v else(e,l*1.01);g.box('tin',tx,ty,z+.005,tw,tl,h+.002,.006,.006)
                    px,py=(x,y+i*l/2) if v else(x+i*w/2,y);pw,pl=(w+.008,.048) if v else(.048,l+.008);R_=[]
                    for j in range(7):
                        u=j/6;f=(1-u)**2;zz=z+.005+h*.62*u;R_.append(g.rr(tx+(px-tx)*f,ty+(py-ty)*f,zz,tw+.002+(pw-tw)*f,tl+.002+(pl-tl)*f,.005))
                    g.loft('tin',R_,smooth=True)
                if k=='res' and max(w,l)>.09:T(s.R.choice(('103','472','220','01C','511')),x,y,z+.0066+h,.026,M['silk'],rot=math.pi/2 if v else 0,sp=1)
            elif k=='shield':
                g.box('tin',x,y,z,w+.02,l+.02,.008,.003,.02);g.box('can',x,y,z+.004,w,l,h,.008,.022)
                for i in range(int(w/.07)):
                    for j in range(int(l/.07)):
                        px,py=x+(i-(int(w/.07)-1)/2)*.06,y+(j-(int(l/.07)-1)/2)*.06
                        if (i+j)%2==0 and not abs(py-y)<.05:g.disc('hole',px,py,z+h+.0036,.008,.0008,.0001,16)
                if q.get('mark'):T(q['mark'],x,y,z+h+.0045,min(.05,w*.13),M['epoxy'],sp=1.15)
            elif k=='xtal':
                for i in(-1,1):g.box('tin',x+i*w*.38,y,z,w*.3,l+.02,.008,.003,.005)
                g.box('can',x,y,z+.006,w,l,h*.35,.003,.03);g.box('can',x,y,z+.006,w*.88,l*.82,h,.01,.03);T('32.000',x,y,z+h+.0064,.026,M['epoxy'])
            elif k=='coil':
                for i in(-1,1):g.box('tin',x+i*w*.42,y,z,w*.24,l*.8,.01,.003,.005)
                g.box('ferrite',x,y,z+.006,w,l,h,.012,.03);T('4R7',x,y,z+h+.0064,w*.26,M['laser'])
            elif k=='tant':
                for i in(-1,1):g.box('tin',x+i*w*.5,y,z,w*.26,l*.72,.014,.005,.006)
                g.box('tant',x,y,z+.008,w,l,h,.01,.008);g.box('res',x-w*.36,y,z+.0083,w*.14,l*.97,h,.008,.003);T('107',x+w*.07,y,z+h+.0086,.034,M['epoxy'])
            elif k=='elko':
                g.box('epoxy',x,y,z,w,l,.03,.006,.03);r=w*.45;c=lambda q_,zz:[(x+q_*math.cos(i/48*2*math.pi),y+q_*math.sin(i/48*2*math.pi),zz) for i in range(48)]
                g.loft('can',[c(r,z+.025),c(r,z+.045),c(r*.95,z+.05),c(r*.95,z+.056),c(r,z+.062),c(r,z+h-.01),c(r*.97,z+h-.003),c(r*.92,z+h)],smooth=True);g.loft('epoxy',[[(x-r*.9*math.sin(t),y+r*.9*math.cos(t),z+h+.0006) for t in[math.pi*(.18+.64*i/20) for i in range(21)]]])
                T('47',x+r*.25,y+r*.2,z+h+.0004,.05,M['epoxy']);T('16V',x+r*.25,y-r*.35,z+h+.0004,.036,M['epoxy'])
            elif k=='conn':
                n=q['n'];v=l>w
                g.box('plastic',x,y,z,w,l,h,.006,.008);(g.box('hole',x,y,z+h-.004,w*.34,l*.86,.0045,.0004,.004) if v else g.box('hole',x,y,z+h-.004,w*.86,l*.34,.0045,.0004,.004))
                for i in range(n):
                    t=(i-(n-1)/2)*.04
                    for j in(-1,1):
                        px,py=(x+j*(w/2+.018),y+t) if v else(x+t,y+j*(l/2+.018));g.box('tin',px,py,z,.05 if v else .018,.018 if v else .05,.011,.004,.004)
                    px,py=(x,y+t) if v else(x+t,y);g.box('gold',px,py,z+h-.002,w*.26 if v else .014,.014 if v else l*.26,.004,.001,.002)
            elif k=='led':
                for i in(-1,1):g.box('tin',x,y+i*l*.45,z,w,l*.4,.01,.004,.005)
                g.box('ceramic',x,y,z+.006,w*.95,l*.9,h*.55,.003,.004);g.box('led',x,y,z+.008,w*.8,l*.5,h,.008,.01)
            if refs and q.get('ref'):
                sz=.034 if k in('mlcc','res') else .042;tw=sz*.75*len(q['ref'])
                V=[(0,l/2+sz*.8+(.03 if k in('mlcc','res') and q.get('v') else .0),0),(0,-l/2-sz*.8-(.03 if k in('mlcc','res') and q.get('v') else .0),0),(w/2+sz*.8+(.03 if k in('mlcc','res') and not q.get('v') else 0),0,1),(-w/2-sz*.8-(.03 if k in('mlcc','res') and not q.get('v') else 0),0,1)]
                if k=='ic':e=q['L']+.03;V=[(0,l/2+e+sz*.3,0),(0,-l/2-e-sz*.3,0),(w/2+e+sz*.3,0,1),(-w/2-e-sz*.3,0,1)]
                for dx,dy,r in V:
                    a,b=(sz,tw) if r else(tw,sz)
                    if s.free(x+dx,y+dy,a,b,-.004,.04) and all(abs(x+dx-c)>a/2+e_ or abs(y+dy-d_)>b/2+e_ for c,d_,e_ in s.vias):T(q['ref'],x+dx,y+dy,z+.0042,sz,M['silk'],rot=math.pi/2 if r else 0,sp=1.02);s.rects.append((x+dx,y+dy,a,b));break
        return O+g.done()
    def boxes(s,z):
        """Outline of every part, for the digital twin: (is a chip, corners)."""
        for q in s.parts:
            x,y,w,l,h=(q[i] for i in('x','y','w','l','h'));yield q['kind'] not in('mlcc','res','led'),[(x+i*w/2,y+j*l/2,zz) for zz in(z,z+h) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]

def slab(pts,z0,z1,M,px=True):
    """Fibreglass core between two thin layers of solder mask."""
    e=(z1-z0)*.13;return[extr('fr4',pts,z0+e*.6,z1-e*.6,M['fr4'],.001,px),extr('maskb',pts,z0,z0+e,M['mask'],.002,px,offset=.001),extr('maskt',pts,z1-e,z1,M['mask'],.002,px,offset=.001)]
def mounts(pts,z,M,r=.064,h=.037):
    """Plated screw holes with a ring of small vias."""
    g=Geo(M)
    for x,y in pts:
        g.disc('gap',x,y,z,r+.012,.0008,.0001,48);g.disc('gold',x,y,z,r,.005,.0015,48);g.disc('hole',x,y,z+.002,h,.0036,.0004,40)
        for i in range(8):t=i/8*2*math.pi;g.disc('hole',x+(r+h)/2*math.cos(t),y+(r+h)/2*math.sin(t),z+.002,.006,.0036,.0003,12)
    return g.done()
