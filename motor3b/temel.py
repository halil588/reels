"""3B temel araçlar (malzeme, şekil, ışık). Yeni filmler bunu kullanır; FOG ve KAR film dünyasında değişebilir."""
import bpy,math,random,sys,os,time
from mathutils import Vector,noise
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;C=S.collection
FOG=(.46,.335,.225)
def nm(m):
    m.use_nodes=True;n=m.node_tree;n.nodes.clear();return n
def fog(n,sh,dens=.013):
    o=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeMixShader');e=n.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value=(*FOG,1)
    cd=n.nodes.new('ShaderNodeCameraData');a=n.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=-dens;a.label='sis'
    b=n.nodes.new('ShaderNodeMath');b.operation='EXPONENT';c=n.nodes.new('ShaderNodeMath');c.operation='SUBTRACT';c.inputs[0].default_value=1
    lp=n.nodes.new('ShaderNodeLightPath');d=n.nodes.new('ShaderNodeMath');d.operation='MULTIPLY'
    L=n.links.new;L(cd.outputs['View Distance'],a.inputs[0]);L(a.outputs[0],b.inputs[0]);L(b.outputs[0],c.inputs[1]);L(c.outputs[0],d.inputs[0]);mxr=n.nodes.new('ShaderNodeMath');mxr.operation='MAXIMUM';L(lp.outputs['Is Diffuse Ray'],mxr.inputs[0]);L(lp.outputs['Is Glossy Ray'],mxr.inputs[1]);nt=n.nodes.new('ShaderNodeMath');nt.operation='SUBTRACT';nt.inputs[0].default_value=1;L(mxr.outputs[0],nt.inputs[1]);L(nt.outputs[0],d.inputs[1])
    L(d.outputs[0],mx.inputs[0]);L(sh,mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
KAR=0
def mat(name,col,rough=.6,metal=0,var=.25,vs=6,bump=0,bs=20,snow=0,emit=0,stretch=(1,1,1)):
    snow=snow*KAR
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
def grid(x0,x1,y0,y1,nx,ny,fn,m):
    v=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for j in range(ny+1) for i in range(nx+1)];v=[(x,y,fn(x,y)) for x,y in v]
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];return mesh(v,f,m,sm=True)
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
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('c'));C.objects.link(cam);S.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24
def lerp(a,b,t):return tuple(p+(q-p)*t for p,q in zip(a,b))
def ez(t):t=min(1,max(0,t));return t*t*(3-2*t)
def sm(a,b,x):return ez((x-a)/(b-a))
def rset(w,h,spp):
    r=S.render;r.engine='CYCLES';r.resolution_x=w;r.resolution_y=h;r.use_persistent_data=True;r.image_settings.file_format='PNG';r.image_settings.compression=30
    c=S.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=40;c.sample_clamp_indirect=3;c.sample_clamp_direct=20;c.caustics_reflective=False;c.use_light_tree=True
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=1.0
