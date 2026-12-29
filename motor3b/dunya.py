"""3B dünya: gece, kar, istasyon, buharlı tren (Blender, tamamı kodla)."""
import bpy,math,random,sys,os,time
from mathutils import Vector,noise
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;C=S.collection
FOG=(0.030,0.048,0.085)
def nm(m):
    m.use_nodes=True;n=m.node_tree;n.nodes.clear();return n
def fog(n,sh,dens=.013):
    o=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeMixShader');e=n.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value=(*FOG,1)
    cd=n.nodes.new('ShaderNodeCameraData');a=n.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=-dens
    b=n.nodes.new('ShaderNodeMath');b.operation='EXPONENT';c=n.nodes.new('ShaderNodeMath');c.operation='SUBTRACT';c.inputs[0].default_value=1
    lp=n.nodes.new('ShaderNodeLightPath');d=n.nodes.new('ShaderNodeMath');d.operation='MULTIPLY'
    L=n.links.new;L(cd.outputs['View Distance'],a.inputs[0]);L(a.outputs[0],b.inputs[0]);L(b.outputs[0],c.inputs[1]);L(c.outputs[0],d.inputs[0]);L(lp.outputs['Is Camera Ray'],d.inputs[1])
    L(d.outputs[0],mx.inputs[0]);L(sh,mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
def mat(name,col,rough=.6,metal=0,var=.25,vs=6,bump=0,bs=20,snow=0,emit=0,stretch=(1,1,1)):
    m=bpy.data.materials.new(name);n=nm(m);N=n.nodes.new;L=n.links.new
    p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;L(tc.outputs['Object'],mp.inputs[0])
    t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=vs;t.inputs['Detail'].default_value=4;L(mp.outputs[0],t.inputs['Vector'])
    r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
    r.color_ramp.elements[0].color=(*[c*(1-var) for c in col],1);r.color_ramp.elements[1].color=(*[min(1,c*(1+var)) for c in col],1)
    L(t.outputs[0],r.inputs[0]);c=r.outputs[0]
    if snow:
        g=N('ShaderNodeNewGeometry');s=N('ShaderNodeSeparateXYZ');L(g.outputs['Normal'],s.inputs[0])
        a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';L(t.outputs[0],a.inputs[0]);a.inputs[1].default_value=.9;L(s.outputs[2],a.inputs[2])
        k=N('ShaderNodeMapRange');k.inputs[1].default_value=1.6-snow;k.inputs[2].default_value=1.68-snow;L(a.outputs[0],k.inputs[0])
        q=N('ShaderNodeMix');q.data_type='RGBA';L(k.outputs[0],q.inputs[0]);L(c,q.inputs[6]);q.inputs[7].default_value=(.75,.8,.88,1);c=q.outputs[2]
        rr=N('ShaderNodeMix');L(k.outputs[0],rr.inputs[0]);rr.inputs[2].default_value=rough;rr.inputs[3].default_value=.75;L(rr.outputs[0],p.inputs['Roughness'])
        mm=N('ShaderNodeMix');L(k.outputs[0],mm.inputs[0]);mm.inputs[2].default_value=metal;mm.inputs[3].default_value=0;L(mm.outputs[0],p.inputs['Metallic'])
    L(c,p.inputs['Base Color'])
    if bump:
        t2=N('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=bs;t2.inputs['Detail'].default_value=5;L(mp.outputs[0],t2.inputs['Vector'])
        b=N('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.05;L(t2.outputs[0],b.inputs['Height']);L(b.outputs[0],p.inputs['Normal'])
    fog(n,p.outputs[0]);return m
def emi(name,col,s):
    m=bpy.data.materials.new(name);n=nm(m);e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=s;fog(n,e.outputs[0],.006);return m
SNOW=mat('snow',(.72,.77,.86),.8,var=.08,vs=.6,bump=.6,bs=2.2)
STONE=mat('stone',(.13,.12,.115),.32,var=.4,vs=1.2,bump=.35,bs=9,snow=.42)
WALL=mat('wall',(.42,.30,.19),.85,var=.25,vs=2,bump=.4,bs=12)
TRIM=mat('trim',(.55,.50,.42),.8,bump=.2)
ROOF=mat('roof',(.25,.07,.04),.8,snow=.75)
WOOD=mat('wood',(.10,.055,.03),.6,var=.4,vs=3,bump=.3,snow=.25,stretch=(1,1,6))
IRON=mat('iron',(.018,.019,.022),.33,.7,var=.4,vs=3,bump=.12,bs=8,snow=.12)
IRON2=mat('iron2',(.03,.03,.033),.45,.6,snow=.05)
STEEL=mat('steel',(.5,.52,.55),.25,1,snow=.0)
RED=mat('red',(.32,.018,.012),.4,.1,snow=.05)
BRASS=mat('brass',(.75,.48,.15),.25,1)
WAG=mat('wagon',(.13,.03,.022),.45,var=.3,vs=3,bump=.1,snow=.12)
PINE=mat('pine',(.012,.035,.022),.9,snow=.52)
HILL=mat('hill',(.30,.35,.45),.9,var=.35,vs=.06)
SKIN=mat('skin',(.42,.24,.16),.6);BLACK=mat('black',(.01,.01,.012),.7);PATH=mat('path',(.35,.37,.42),.7,bump=.8,bs=3)
WARM=(1,.50,.17)
BULB=emi('bulb',(1,.66,.32),14);WIN=emi('win',(1,.50,.17),2.6);HEAD=emi('head',(1,.86,.62),60);TAIL=emi('tail',(1,.03,.01),5)
def add(o,m,par=None,sm=False):
    if m:o.data.materials.append(m)
    if par:o.parent=par
    if sm:
        for p in o.data.polygons:p.use_smooth=True
    return o
def mesh(v,f,m,par=None,sm=False,loc=(0,0,0)):
    d=bpy.data.meshes.new('m');d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new('o',d);C.objects.link(o);o.location=loc;return add(o,m,par,sm)
def box(c,s,m,par=None,bev=.02,rot=(0,0,0)):
    x,y,z=[a/2 for a in s];v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    o=mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,par,loc=c);o.rotation_euler=rot
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=min(bev,min(s)*.3);b.segments=2
    return o
def cyl(c,r,h,m,ax='z',par=None,r2=None,n=40,cap=True):
    r2=r if r2 is None else r2;v=[];f=[]
    for k,(rr,z) in enumerate(((r,-h/2),(r2,h/2))):
        for i in range(n):
            a=2*math.pi*i/n;p=(rr*math.cos(a),rr*math.sin(a),z);v.append({'z':p,'y':(p[0],p[2],-p[1]),'x':(p[2],p[1],-p[0])}[ax])
    for i in range(n):f.append((i,(i+1)%n,n+(i+1)%n,n+i))
    if cap:f+=[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=mesh(v,f,m,par,loc=c)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def lathe(prof,m,par=None,n=64,fold=None,loc=(0,0,0),sq=(1,1)):
    v=[];f=[]
    for k,(r,z,*w) in enumerate(prof):
        for i in range(n):
            a=2*math.pi*i/n;q=r*(1+(fold(a,z,k/(len(prof)-1)) if fold else 0));v.append((q*math.cos(a)*sq[0],q*math.sin(a)*sq[1]+(w[0] if w else 0),z))
    for k in range(len(prof)-1):
        for i in range(n):f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    o=mesh(v,f,m,par,True,loc);s=o.modifiers.new('s','SUBSURF');s.levels=1;s.render_levels=1;return o
def sph(c,r,m,par=None,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=r,location=c);o=bpy.context.object;o.scale=sc;return add(o,m,par,True)
def tor(c,R,r,m,ax='z',par=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=48,minor_segments=10,location=c);o=bpy.context.object
    if ax=='y':o.rotation_euler=(math.pi/2,0,0)
    if ax=='x':o.rotation_euler=(0,math.pi/2,0)
    return add(o,m,par,True)
def light(t,loc,e,col,size=.1,par=None):
    d=bpy.data.lights.new('l',t);d.energy=e;d.color=col
    if t=='POINT':d.shadow_soft_size=size
    o=bpy.data.objects.new('l',d);C.objects.link(o);o.location=loc
    if par:o.parent=par
    return o
def dup(o,loc,rz=0,s=1):
    k=bpy.data.objects.new('d',o.data);C.objects.link(k);k.location=loc;k.rotation_euler=(0,0,rz);k.scale=(s,s,s);return k
# ---- zemin
def grid(x0,x1,y0,y1,nx,ny,fn,m):
    v=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for j in range(ny+1) for i in range(nx+1)];v=[(x,y,fn(x,y)) for x,y in v]
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];return mesh(v,f,m,sm=True)
def gz(x,y):
    a=max(0,abs(x)-2.2);return min(1,a/2)*(.35*noise.noise((x*.25,y*.25,0))+.12*noise.noise((x,y,3)))+(.18*min(a,6)/6) -.02+.03*noise.noise((x*2,y*2,1))
grid(-2.1,45,-40,200,120,420,gz,SNOW);grid(-60,-8,-40,200,60,160,lambda x,y:.5,SNOW)
grid(-8.6,-2.05,-40,200,12,160,lambda x,y:.03+.42*min(1,max(0,(-x-2.4)/5.5)),SNOW)
def hz(x,y):
    return -2+26*max(0,(y-150)/130)**.8*(.62+.5*noise.noise((x*.012,y*.009,5)))+3*noise.noise((x*.05,y*.05,2))
grid(-220,220,150,330,120,50,hz,HILL)
grid(40,160,-20,200,40,60,lambda x,y:max(0,x-45)*.25*(.8+.5*noise.noise((x*.03,y*.03,7)))-.3,HILL)
# ray
for s in(-1,1):
    box((s*.75,80,.23),(.07,240,.09),STEEL,bev=.01);box((s*.75,80,.13),(.13,240,.03),IRON2,bev=0)
sl=box((0,-100,.07),(2.5,.24,.14),WOOD,bev=.015)
for i in range(300):
    k=dup(sl,(random.uniform(-.03,.03),-39+i*.65,.075));k.modifiers.new('b','BEVEL').width=.015
for _o in S.objects:
    if 'g' not in _o:_o['g']='G'
# peron
PZ=.62
box((-5,60,PZ/2),(5.8,200,PZ),STONE,bev=.04)
box((-2.25,60,PZ+.02),(.5,200,.06),TRIM,bev=.02)
# istasyon
SX=-8.1
box((SX-3,15,3.1),(6,22,5.2),WALL)
def roof(cx,cy,w,l,z,h,ov):
    a=w/2+ov;b=l/2+ov;v=[(cx-a,cy-b,z),(cx+a,cy-b,z),(cx+a,cy+b,z),(cx-a,cy+b,z),(cx,cy-b+a*.8,z+h),(cx,cy+b-a*.8,z+h)]
    mesh(v+[(x,y,q-.18) for x,y,q in v[:4]],[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5),(0,6,7,1),(1,7,8,2),(2,8,9,3),(3,9,6,0),(6,9,8,7)],ROOF)
roof(SX-3,15,6,22,5.7,2.6,.7)
box((SX+.02,15,.95),(.12,22.1,.7),TRIM);box((SX+.03,15,5.45),(.2,22.3,.25),TRIM)
def arch(y,w,z0,h,m,x,d=.05):
    n=14;p=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(math.pi*i/n),h-w/2+w/2*math.sin(math.pi*i/n)) for i in range(n+1)]
    v=[(x,y+a,z0+b) for a,b in p]+[(x-d,y+a,z0+b) for a,b in p];k=len(p);return mesh(v,[tuple(range(k))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)],m)
for i,y in enumerate([6.2,9.4,12.6,17.4,20.6,23.8]):
    arch(y,1.55,1.55,2.6,TRIM,SX+.06);arch(y,1.25,1.7,2.3,WIN,SX+.09)
    box((SX+.11,y,2.8),(.05,.06,2.2),WOOD,bev=0);
    for z in(2.4,3.2):box((SX+.11,y,z),(.05,1.25,.05),WOOD,bev=0)
arch(15,2.1,.62,3.6,TRIM,SX+.06);arch(15,1.7,.62,3.35,WOOD,SX+.1)
for y in(6.2,12.6,20.6):
    l=light('AREA',(SX+.3,y,2.8),45,WARM);l.data.size=1.4;l.rotation_euler=(0,-math.pi/2,0)
# saat (perona dik asili)
clk=bpy.data.objects.new('clk',None);C.objects.link(clk);clk.location=(-6.6,10.9,4.15)
IBRE=[]
CF=emi('cf',(1,.82,.55),1.5)
cyl((0,0,0),.5,.2,IRON,'y',clk);cyl((0,-.11,0),.43,.02,CF,'y',clk)
box((-.75,0,.35),(1.6,.07,.07),IRON,clk)
for i in range(12):
    a=i*math.pi/6;box((.36*math.sin(a),-.125,.36*math.cos(a)),(.03,.01,.08),BLACK,clk,0,(0,a,0))
for a,l,w in((math.radians(-52),.22,.04),(math.radians(90),.32,.028)):
    _p=bpy.data.objects.new('ibre',None);C.objects.link(_p);_p.parent=clk;_p.location=(0,-.13,0);_p.rotation_euler=(0,a,0);box((0,0,l/2),(w,.01,l),BLACK,_p,0);IBRE.append(_p)
# lambalar
def lamp(x,y,z=PZ,e=170):
    cyl((x,y,z+.25),.13,.5,IRON,r2=.08);cyl((x,y,z+1.75),.05,3.1,IRON,r2=.035);tor((x,y,z+.55),.08,.03,IRON);tor((x,y,z+2.9),.06,.025,IRON)
    cyl((x,y,z+3.5),.13,.42,BULB,r2=.2,n=6);cyl((x,y,z+3.82),.29,.22,IRON,r2=.05,n=6);cyl((x,y,z+3.27),.15,.05,IRON,n=6);sph((x,y,z+3.97),.05,IRON)
    for i in range(6):
        a=i*math.pi/3;box((x+.17*math.cos(a),y+.17*math.sin(a),z+3.5),(.018,.018,.44),IRON,bev=0)
    light('POINT',(x,y,z+3.1),e,WARM,.18)
for i in range(11):lamp(-3.35,-3+i*11)
# bank
def bench(x,y):
    for i in range(3):box((x+i*.16,y,PZ+.46),(.13,1.9,.05),WOOD)
    for i in range(3):box((x-.12-.03*i,y,PZ+.62+i*.16),(.04,1.9,.12),WOOD)
    for s in(-.8,.8):box((x+.12,y+s,PZ+.23),(.42,.07,.46),IRON);box((x-.14,y+s,PZ+.7),(.05,.07,.6),IRON)
bench(-6.9,3.2);bench(-6.9,27.5)
for _o in S.objects:
    if 'g' not in _o:_o['g']='S'
# agaclar, telgraf
def pine():
    v=[];f=[];n=18
    for k in range(7):
        z=.6+k*.75;r=1.55*(1-k/7.6);b=len(v);v.append((0,0,z+1.25))
        for i in range(n):
            a=2*math.pi*i/n;q=r*(1+.16*(-1)**i+.12*random.random());v.append((q*math.cos(a),q*math.sin(a),z-.12*(i%2)))
        f+=[(b,b+1+i,b+1+(i+1)%n) for i in range(n)]
    return mesh(v,f,PINE,loc=(0,-300,0))
P=[pine() for _ in range(3)]
for i in range(150):
    y=random.uniform(0,170);x=random.uniform(9,40);dup(random.choice(P),(x,y,gz(x,y)-.2),random.random()*6,random.uniform(.8,1.7))
for i in range(40):dup(random.choice(P),(random.uniform(-40,-17),random.uniform(20,170),.3),random.random()*6,random.uniform(.9,1.7))
for i in range(9):
    y=6+i*20;cyl((5.2,y,3.6),.1,7.4,WOOD,r2=.075)
    for z in(6.9,6.3):box((5.2,y,z),(1.7,.09,.1),WOOD)
    for j in range(4):
        x=5.2+(-.75+j*.5);v=[];f=[];K=16
        for k in range(K+1):
            t=k/K;yy=y+20*t;zz=7.0-2.2*t*(1-t)
            v+=[(x-.012,yy,zz),(x+.012,yy,zz),(x,yy,zz+.02)]
        for k in range(K):
            for q in range(3):f.append((k*3+q,k*3+(q+1)%3,k*3+3+(q+1)%3,k*3+3+q))
        mesh(v,f,BLACK)
for _o in S.objects:
    if 'g' not in _o:_o['g']='G'
# ---- TREN (yon -Y, on tampon y=0)
T=bpy.data.objects.new('T',None);C.objects.link(T)
cyl((0,4.6,2.55),.92,6.6,IRON,'y',T,n=64)
cyl((0,1.15,2.55),.97,.9,IRON2,'y',T,n=64)
cyl((0,.66,2.55),.86,.1,IRON,'y',T,n=64,r2=.8);tor((0,.7,2.55),.88,.035,IRON2,'y',T);cyl((0,.58,2.55),.09,.14,STEEL,'y',T)
box((0,.55,2.55),(.5,.05,.05),STEEL,T,rot=(0,.6,0))
for i in range(16):
    a=i*math.pi/8;sph((.92*math.cos(a),.68,2.55+.92*math.sin(a)),.03,IRON2,T)
for y in(2.2,3.8,5.4,7):tor((0,y,2.55),.925,.02,IRON2 if y!=5.4 else BRASS,'y',T)
cyl((0,1.2,3.95),.24,1.0,IRON,par=T,r2=.29);tor((0,1.2,4.45),.29,.05,IRON2,par=T)
sph((0,3.2,3.45),.42,IRON,T,(1,1,.9));cyl((0,5.2,3.5),.33,.5,IRON,par=T);sph((0,5.2,3.75),.33,BRASS,T,(1,1,.6))
cyl((.25,6.6,3.6),.07,.4,BRASS,par=T)
def hl(x,z,r):
    cyl((x,.42,z),r*1.15,.3,IRON,'y',T);cyl((x,.26,z),r,.02,HEAD,'y',T);tor((x,.27,z),r*1.08,.025,BRASS,'y',T)
hl(0,3.68,.2);hl(-.85,1.42,.13);hl(.85,1.42,.13)
box((0,.35,1.0),(2.7,.16,.45),RED,T);box((0,1,1.28),(2.6,1.4,.05),IRON,T)
for s in(-1,1):
    cyl((s*.88,.05,1.0),.1,.5,IRON2,'y',T);cyl((s*.88,-.2,1.0),.24,.06,STEEL,'y',T)
    box((s*1.18,4.8,1.72),(.5,7.2,.05),IRON,T);box((s*1.42,4.8,1.66),(.04,7.2,.14),RED,T)
    cyl((s*1.12,1.5,.95),.33,1.1,IRON,'y',T);cyl((s*1.12,1.5,.95),.35,.1,BRASS,'y',T)
    cyl((s*.98,4.8,3.0),.03,6.6,BRASS,'y',T)
    for y,r in((1.4,.42),(3.3,.75),(4.95,.75),(6.6,.75)):
        x=s*.76;z=.28+r;tor((x,y,z),r-.05,.055,STEEL,'x',T);tor((x,y,z),r-.1,.05,RED,'x',T);cyl((x,y,z),.14,.16,RED,'x',T)
        for i in range(12):
            a=i*math.pi/6;box((x,y+math.cos(a)*r*.45,z+math.sin(a)*r*.45),(.05,.05,r*.85),RED,T,.01,(a-math.pi/2 if 0 else math.pi/2-a,0,0))
        if r>.7:cyl((s*.9,y,z-.32),.08,.16,STEEL,'x',T)
    box((s*.93,4.95,.71),(.05,3.5,.13),STEEL,T);box((s*1.02,3.2,.83),(.05,3.4,.1),STEEL,T,rot=(-.07,0,0))
box((0,4.6,1.15),(1.1,8,.5),IRON2,T)
# kabin
for s in(-1,1):
    box((s*1.35,8.7,2.05),(.06,1.9,1.1),IRON,T);box((s*1.35,8.7,3.5),(.06,1.9,.35),IRON,T);box((s*1.35,7.85,2.95),(.06,.22,.9),IRON,T);box((s*1.35,9.55,2.95),(.06,.22,.9),IRON,T)
    box((s*1.3,8.7,2.95),(.02,1.5,.8),WIN,T,0)
box((0,7.75,2.6),(2.7,.08,2.2),IRON,T);cyl((0,8.75,3.05),1.5,2.3,IRON,'y',T).scale=(1,1,.55)
box((0,8.8,1.35),(2.7,2.2,.3),IRON,T)
box((0,11.8,2.0),(2.6,3.6,1.5),IRON,T);box((0,11.8,2.85),(2.3,3.3,.35),BLACK,T,.15);box((0,11.8,1.1),(2.2,3.6,.3),RED,T)
def bogie(y):
    for s in(-1,1):
        box((s*.95,y,.75),(.12,2.2,.3),IRON2,T)
        for q in(-.75,.75):cyl((s*.76,y+q,.72),.44,.13,IRON2,'x',T);tor((s*.83,y+q,.72),.4,.03,STEEL,'x',T)
bogie(11);bogie(12.8)
NW=4
SOL=mat('asker',(.05,.05,.035),.9)
for w in range(NW):
    y0=14.4+w*12.3;yc=y0+5.7;L=11.4
    box((0,yc,1.75),(2.8,L,1.15),WAG,T,.03);box((0,yc,3.35),(2.8,L,.3),WAG,T,.03);box((0,yc,1.05),(2.3,L-.6,.25),IRON2,T)
    r=cyl((0,yc,3.45),1.48,L+.2,IRON,'y',T);r.scale=(1,1,.42)
    for s in(-1,1):box((s*1.41,yc,2.3),(.03,L,.05),BRASS,T,0)
    n=8;st=L/n
    for i in range(n+1):
        for s in(-1,1):box((s*1.36,y0+i*st,2.78),(.08,.42,.95),WAG,T,.02)
    box((0,yc,2.75),(1.2,L-.3,.9),WIN,T,0)
    box((0,y0+.05,2.7),(2.75,.08,1.2),WAG,T);box((0,y0+L-.05,2.7),(2.75,.08,1.2),WAG,T)
    for i in range(n):
        if random.random()<.8 or i in(3,4):
          q=y0+(i+.5)*st+random.uniform(-.1,.1)
          for x in(-1.12,1.12):
            sph((x,q,2.83),.115,SOL,T,(1,.9,1.15));cyl((x,q,2.93),.135,.1,SOL,par=T,r2=.11);sph((x,q,2.41),.32,SOL,T,(.55,.95,1))
    bogie(y0+1.8);bogie(y0+L-1.8)
    for q in(yc-3,yc+3):light('POINT',(-1.9,q,2.7),22,WARM,.5,T)
yE=14.4+NW*12.3-.9
for s in(-1,1):cyl((s*1.05,yE+.05,1.75),.1,.1,TAIL,'y',T);cyl((s*1.05,yE-.02,1.75),.14,.14,IRON,'y',T)
light('POINT',(0,yE+.8,1.7),25,(1,.05,.02),.3,T)
sp=light('SPOT',(0,.1,3.68),9000,(1,.84,.6),par=T);sp.data.spot_size=math.radians(38);sp.data.spot_blend=.8;sp.rotation_euler=(math.radians(84),0,math.pi);sp.data.shadow_soft_size=.15
# far huzmesi
bm=bpy.data.materials.new('beam');n=nm(bm);N=n.nodes.new;K=n.links.new
o=N('ShaderNodeOutputMaterial');ad=N('ShaderNodeAddShader');tr=N('ShaderNodeBsdfTransparent');e=N('ShaderNodeEmission');e.inputs[0].default_value=(1,.8,.5,1)
tc=N('ShaderNodeTexCoord');sx=N('ShaderNodeSeparateXYZ');K(tc.outputs['Object'],sx.inputs[0]);mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=-26;mr.inputs[2].default_value=0;K(sx.outputs[1],mr.inputs[0])
pw=N('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.6;K(mr.outputs[0],pw.inputs[0])
lw=N('ShaderNodeLayerWeight');iv=N('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;K(lw.outputs['Facing'],iv.inputs[1]);p2=N('ShaderNodeMath');p2.operation='POWER';p2.inputs[1].default_value=2.5;K(iv.outputs[0],p2.inputs[0])
mu=N('ShaderNodeMath');mu.operation='MULTIPLY';K(pw.outputs[0],mu.inputs[0]);K(p2.outputs[0],mu.inputs[1]);m2=N('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=.6;K(mu.outputs[0],m2.inputs[0]);K(m2.outputs[0],e.inputs[1])
K(tr.outputs[0],ad.inputs[0]);K(e.outputs[0],ad.inputs[1]);K(ad.outputs[0],o.inputs[0])
beam=cyl((0,0,0),.2,26,bm,'y',T,cap=False)
for v in beam.data.vertices:
    far=v.co.y<0;v.co.y=-26 if far else 0
    a=math.atan2(v.co.z,v.co.x);R=3.6 if far else .2;v.co.x=R*math.cos(a);v.co.z=R*math.sin(a)-(1.6 if far else 0)
beam.location=(0,.2,3.68);beam.visible_shadow=False;beam.visible_diffuse=False;beam.visible_glossy=False
# duman
def smat(seed,col,al):
    m=bpy.data.materials.new('sm');n=nm(m);N=n.nodes.new;K=n.links.new
    o=N('ShaderNodeOutputMaterial');mx=N('ShaderNodeMixShader');tr=N('ShaderNodeBsdfTransparent');e=N('ShaderNodeEmission');e.inputs[0].default_value=(*col,1)
    tc=N('ShaderNodeTexCoord');ln=N('ShaderNodeVectorMath');ln.operation='LENGTH';K(tc.outputs['Object'],ln.inputs[0])
    t=N('ShaderNodeTexNoise');t.noise_dimensions='4D';t.inputs['W'].default_value=seed*7.3;t.inputs['Scale'].default_value=1.7;t.inputs['Detail'].default_value=5;K(tc.outputs['Object'],t.inputs['Vector'])
    a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=1.3;K(t.outputs[0],a.inputs[0]);K(ln.outputs['Value'],a.inputs[2])
    r=N('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs[1].default_value=.75;r.inputs[2].default_value=1.5;r.inputs[3].default_value=al;r.inputs[4].default_value=0;K(a.outputs[0],r.inputs[0])
    oi=N('ShaderNodeObjectInfo');q=N('ShaderNodeMath');q.operation='MULTIPLY';K(r.outputs[0],q.inputs[0]);K(oi.outputs['Alpha'],q.inputs[1])
    K(q.outputs[0],mx.inputs[0]);K(tr.outputs[0],mx.inputs[1]);K(e.outputs[0],mx.inputs[2]);K(mx.outputs[0],o.inputs[0]);return m
SMK=[smat(i,(.050,.052,.062),.62) for i in range(5)];STM=[smat(i+9,(.17,.14,.12),.30) for i in range(4)]
def puff(m):
    o=mesh([(-1.4,-1.4,0),(1.4,-1.4,0),(1.4,1.4,0),(-1.4,1.4,0)],[(0,1,2,3)],m)
    for a in('visible_shadow','visible_diffuse','visible_glossy'):setattr(o,a,False)
    return o
PS=[puff(SMK[i%5]) for i in range(34)];PB=[puff(STM[i%4]) for i in range(16)]
for _o in S.objects:
    if 'g' not in _o:_o['g']='T'
# ---- insanlar (yuz +Y)
def woman(x,y,z,col,sk,h=1.0,rz=0,seed=0):
    E=bpy.data.objects.new('w',None);C.objects.link(E);E.location=(x,y,z);E.rotation_euler=(0,0,rz);E.scale=(h,h,h)
    ms=mat('shawl',col,.95,var=.3,vs=9,bump=.7,bs=45,snow=.13);mk=mat('skirt',sk,.9,var=.35,vs=5,bump=.5,bs=35)
    R=random.Random(seed);p1,p2=R.random()*6,R.random()*6
    lathe([(.37,.02),(.36,.1),(.33,.35),(.27,.65),(.21,.92),(.17,1.02)],mk,E,96,lambda a,z,t:(1-t)*(.09*math.sin(13*a+p1)+.05*math.sin(7*a+p2)),sq=(1,.85))
    # sal: bas+omuz
    lathe([(.335,.70),(.33,.78),(.315,.95),(.285,1.12),(.245,1.27),(.185,1.36),(.13,1.415),(.122,1.46),(.135,1.53),(.135,1.60),(.115,1.665),(.07,1.705),(.0,1.715)],ms,E,96,lambda a,z,t:max(0,1-t*1.5)*(.07*math.sin(9*a+p2)+.05*math.sin(5*a+p1)+.10*math.cos(a+1.57)*0),sq=(1,.72))
    # arkada ucgen sarkan uc
    v=[];f=[];N=14
    for j in range(N+1):
        t=j/N;w=.27*(1-t**1.3)+.004
        for i in range(13):
            u=i/6-1;v.append((u*w,-.15-.105*min(1,t*4.5)-.02*math.sin(t*3)+.10*(u*w/.33)**2+.012*math.sin(9*u+p1+3*t),.98-.46*t))
    for j in range(N):
        for i in range(12):f.append((j*13+i,j*13+i+1,j*13+14+i,j*13+13+i))
    o=mesh(v,f,ms,E,True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02
    for s in(-1,1):sph((s*.09,.03,.03),.07,BLACK,E,(.8,1.5,.7))
    return E
def boy(x,y,z,h=1.0,rz=0):
    E=bpy.data.objects.new('b',None);C.objects.link(E);E.location=(x,y,z);E.rotation_euler=(0,0,rz);E.scale=(h,h,h)
    c=mat('ceket',(.10,.065,.035),.95,var=.3,vs=8,bump=.5,bs=40,snow=.1);p=mat('pant',(.035,.035,.045),.9);k=mat('kasket',(.05,.045,.04),.95,bump=.4,snow=.2)
    for s in(-1,1):cyl((s*.075,0,.3),.06,.55,p,par=E,r2=.075);sph((s*.075,.04,.04),.065,BLACK,E,(.85,1.6,.8))
    lathe([(.18,.48),(.178,.6),(.165,.8),(.17,.95),(.15,1.04),(.08,1.09),(.05,1.12)],c,E,48,lambda a,z,t:.03*(1-t)*math.sin(6*a),sq=(1,.7))
    cyl((0,0,1.13),.045,.1,SKIN,par=E);sph((0,0,1.25),.105,SKIN,E,(.92,1,1.1));sph((0,-.012,1.27),.108,BLACK,E,(.94,1,1.0));sph((0,.0,1.345),.14,k,E,(1,1.05,.45));box((0,.13,1.32),(.17,.1,.015),k,E,rot=(-.2,0,0))
    for s in(-1,1):
        a=cyl((s*.2,0,.79),.042,.46,c,par=E,r2=.055);a.rotation_euler=(0,-s*.13,0);sph((s*.23,0,.54),.042,SKIN,E)
    return E
# isik
light('POINT',(-5.9,-24.5,4.2),150,WARM,.3)
lamp(-3.35,-14)
for _o in S.objects:
    if 'g' not in _o:_o['g']='S'
su=light('SUN',(0,0,50),.55,(.50,.66,1));su.data.angle=.05;su.rotation_euler=(math.radians(48),0,math.radians(-140))
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;n=W.node_tree;n.nodes.clear();N=n.nodes.new;K=n.links.new
o=N('ShaderNodeOutputWorld');b=N('ShaderNodeBackground');tc=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');K(tc.outputs['Generated'],s.inputs[0])
t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=6;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3);K(tc.outputs['Generated'],mp.inputs[0]);K(mp.outputs[0],t.inputs['Vector'])
a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.28;K(t.outputs[0],a.inputs[0]);K(s.outputs[2],a.inputs[2])
r=N('ShaderNodeValToRGB');cr=r.color_ramp;cr.elements[0].position=.1;cr.elements[0].color=(*FOG,1);cr.elements[1].position=.85;cr.elements[1].color=(.004,.007,.018,1);q=cr.elements.new(.4);q.color=(.013,.022,.048,1)
K(a.outputs[0],r.inputs[0]);K(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=1.15;K(b.outputs[0],o.inputs[0])
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('c'));C.objects.link(cam);S.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24
bpy.context.view_layer.update()
def join(par,sel):
    bpy.ops.object.select_all(action='DESELECT')
    ob=[o for o in sel if o.type=='MESH']
    if len(ob)<2:return
    by={}
    for o in ob:by.setdefault((o.get('g'),o.data.materials[0].name),[]).append(o)
    for k,l in by.items():
        if len(l)<2:continue
        bpy.ops.object.select_all(action='DESELECT')
        for o in l:o.select_set(True)
        bpy.context.view_layer.objects.active=l[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join()
JOIN=os.environ.get('NOJOIN') is None
if JOIN:
    keep=set(PS+PB+[beam])|{q for q in P}
    pd={q.data for q in P}
    st=[o for o in S.objects if o.type=='MESH' and o.parent is None and o not in keep and o.data not in pd]
    # nesne koordinatli dokular icin sadece kucuk parcalar
    join(None,[o for o in st if max(o.dimensions)<30 and o.data.materials[0].name in('wood','iron','bulb','black','stone')])
    bpy.context.view_layer.update()
    join(T,[o for o in T.children if o.type=='MESH' and o is not beam])
    for o in list(S.objects):
        if o.type=='MESH' and o.modifiers:
            bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH')
ASKERLER=[o for o in T.children if o.type=='MESH' and o.data.materials[0].name=='asker']
ISTASYON=[o for o in S.objects if o.get('g')=='S' and o.type in('MESH','LIGHT')]
def lerp(a,b,t):return tuple(p+(q-p)*t for p,q in zip(a,b))
def ez(t):t=min(1,max(0,t));return t*t*(3-2*t)
def sm(a,b,x):return ez((x-a)/(b-a))
def rset(w,h,spp):
    r=S.render;r.engine='CYCLES';r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;r.image_settings.file_format='PNG';r.image_settings.compression=30
    c=S.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=40;c.sample_clamp_indirect=3;c.sample_clamp_direct=20;c.caustics_reflective=False;c.use_light_tree=True
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=1.0
