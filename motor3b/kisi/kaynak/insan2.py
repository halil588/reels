import bpy,math,random,gzip,os,sys,json
import numpy as np
from mathutils import Vector,noise,Matrix
D='/home/claude/w/mh/tam/src/mpfb/data/'
def obj_oku():
    V=[];F={};UV=[];FU={};g=None
    for l in open(D+'3dobjs/base.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(q) for q in a[1:4]])
        elif a[0]=='vt':UV.append((float(a[1]),float(a[2])))
        elif a[0]=='g':g=a[1]
        elif a[0]=='f':q=[p.split('/') for p in a[1:]];F.setdefault(g,[]).append([int(p[0])-1 for p in q])
    return np.array(V),F
V0,GR=obj_oku()
def hedef(ad,k):
    global V
    p=D+'targets/'+ad+'.target.gz'
    for l in gzip.open(p,'rt'):
        a=l.split()
        if len(a)==4 and a[0][0]!='#':V[int(a[0])]+=k*np.array([float(q) for q in a[1:]])
def insan(yas=.35,ek=()):
    """yas 0 genç - 1 yaşlı"""
    global V
    V=V0.copy()
    for a,k in(('young',1-yas),('old',yas)):
        if k:hedef(f'macrodetails/caucasian-male-{a}',k);hedef(f'macrodetails/universal-male-{a}-averagemuscle-averageweight',k)
    for a,k in ek:
        if '/' in a and '*' in a:
            for s in'lr':hedef(a.replace('*',s),k)
        else:hedef(a,k)
    P=np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1;P[:,2]-=P[np.unique(sum(GR['body'],[])),2].min();return P
RIG=json.load(open(D+'rigs/standard/rig.game_engine.json'));WG=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']
C=bpy.context
def mesh(ad,V,F,m=None,kol=None):
    me=bpy.data.meshes.new(ad);me.from_pydata([tuple(v) for v in V],[],F);me.validate();o=bpy.data.objects.new(ad,me);C.scene.collection.objects.link(o)
    if m:me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    return o
def alt(P,gr,sec=None):
    """gruplardan ayrı mesh; (V,F,eski index)"""
    F=[f for g in gr for f in GR[g] if sec is None or sec(P[f].mean(0))];ix=np.unique([i for f in F for i in f]);y={a:i for i,a in enumerate(ix)};return P[ix],[[y[i] for i in f] for f in F],ix
def agirlik(o,ix,arm):
    y={int(a):i for i,a in enumerate(ix)}
    for b,l in WG.items():
        g=o.vertex_groups.new(name=b)
        for i,w in l:
            if i in y:g.add([y[i]],w,'REPLACE')
    q=o.modifiers.new('arm','ARMATURE');q.object=arm;o.parent=arm
def iskelet(P):
    a=bpy.data.armatures.new('isk');A=bpy.data.objects.new('isk',a);C.scene.collection.objects.link(A);C.view_layer.objects.active=A;bpy.ops.object.mode_set(mode='EDIT')
    def yer(q):
        if q['strategy']=='CUBE':return P[np.unique(sum(GR[q['cube_name']],[]))].mean(0)
        if q['strategy']=='VERTEX':return P[q['vertex_index']]
        return P[q['vertex_indices']].mean(0)
    for b,q in RIG.items():
        e=a.edit_bones.new(b);e.head=yer(q['head']);e.tail=yer(q['tail'])
        if (e.tail-e.head).length<.005:e.tail=e.head+Vector((0,0,.05))
        e.roll=q['roll']
    for b,q in RIG.items():
        if q['parent']:a.edit_bones[b].parent=a.edit_bones[q['parent']]
    bpy.ops.object.mode_set(mode='OBJECT');return A
def yon(A,b,d,kare=None):
    """kemiği dünya yönüne çevirir."""
    C.view_layer.update();p=A.pose.bones[b];M=A.matrix_world@p.matrix;q=(M.to_3x3()@Vector((0,1,0))).rotation_difference(Vector(d)).to_matrix().to_4x4();h=M.translation.copy();p.matrix=A.matrix_world.inverted()@(Matrix.Translation(h)@q@Matrix.Translation(-h)@M)
    if kare is not None:p.keyframe_insert('rotation_quaternion',frame=kare)
def nodmat(ad):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];return m,n,p
def ten(yanik=(.50,.27,.165)):
    m,n,p=nodmat('ten');N=n.nodes.new;L=n.links.new;tc=N('ShaderNodeTexCoord')
    def t(s,d,tur='ShaderNodeTexNoise'):q=N(tur);q.inputs['Scale'].default_value=s;(tur=='ShaderNodeTexNoise') and setattr(q.inputs['Detail'],'default_value',d);L(tc.outputs['Object'],q.inputs['Vector']);return q.outputs[0]
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[1].position=.7;e[0].color=(yanik[0]*.70,yanik[1]*.56,yanik[2]*.5,1);e[1].color=(*yanik,1);mx=N('ShaderNodeMath');mx.operation='MULTIPLY_ADD';mx.inputs[1].default_value=.35;L(t(70,6),mx.inputs[0]);a=N('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=.65;L(t(14,5),a.inputs[0]);L(a.outputs[0],mx.inputs[2]);L(mx.outputs[0],r.inputs[0])
    at=N('ShaderNodeAttribute');at.attribute_name='kizil';k=N('ShaderNodeMix');k.data_type='RGBA';k.blend_type='MULTIPLY';L(at.outputs['Fac'],k.inputs[0]);L(r.outputs[0],k.inputs[6]);k.inputs[7].default_value=(1.0,.60,.55,1);L(k.outputs[2],p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value=.22;p.inputs['Subsurface Radius'].default_value=(1,.28,.14);p.inputs['Subsurface Scale'].default_value=.008;rr=N('ShaderNodeMapRange');rr.inputs[3].default_value=.38;rr.inputs[4].default_value=.62;L(t(40,3),rr.inputs[0]);L(rr.outputs[0],p.inputs['Roughness'])
    b1=N('ShaderNodeBump');b1.inputs['Strength'].default_value=.35;b1.inputs['Distance'].default_value=.0009;L(t(900,0,'ShaderNodeTexVoronoi'),b1.inputs['Height']);b2=N('ShaderNodeBump');b2.inputs['Strength'].default_value=.45;b2.inputs['Distance'].default_value=.0028;L(t(130,8),b2.inputs['Height']);L(b1.outputs[0],b2.inputs['Normal']);L(b2.outputs[0],p.inputs['Normal']);return m
def kumas(ad,c,olcek=900,pur=.95,kir=.35):
    m,n,p=nodmat(ad);N=n.nodes.new;L=n.links.new;tc=N('ShaderNodeTexCoord');q=N('ShaderNodeTexNoise');q.inputs['Scale'].default_value=9;q.inputs['Detail'].default_value=9;q.inputs['Roughness'].default_value=.7;L(tc.outputs['Object'],q.inputs['Vector']);r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=(*[x*(1-kir) for x in c],1);r.color_ramp.elements[1].color=(*c,1);L(q.outputs[0],r.inputs[0]);L(r.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=pur;p.inputs['Sheen Weight'].default_value=.35;p.inputs['Sheen Roughness'].default_value=.5
    h=None
    for yn in('X','Z'):
        w=N('ShaderNodeTexWave');w.bands_direction=yn;w.inputs['Scale'].default_value=olcek/6.28;w.inputs['Distortion'].default_value=1.2;w.inputs['Detail Scale'].default_value=40;L(tc.outputs['Object'],w.inputs['Vector'])
        if h:a=N('ShaderNodeMath');a.operation='MAXIMUM';L(h,a.inputs[0]);L(w.outputs[1],a.inputs[1]);h=a.outputs[0]
        else:h=w.outputs[1]
    b=N('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.0012;L(h,b.inputs['Height']);b2=N('ShaderNodeBump');b2.inputs['Strength'].default_value=.4;b2.inputs['Distance'].default_value=.004;q2=N('ShaderNodeTexNoise');q2.inputs['Scale'].default_value=60;q2.inputs['Detail'].default_value=6;L(tc.outputs['Object'],q2.inputs['Vector']);L(q2.outputs[0],b2.inputs['Height']);L(b.outputs[0],b2.inputs['Normal']);L(b2.outputs[0],p.inputs['Normal']);return m
def goz(P,g,m_):
    v,f,ix=alt(P,[g]);return mesh(g,v,f,m_),ix
def gozmat(c,merkez,r):
    """iris/bebek: dış normale göre."""
    m,n,p=nodmat('goz');N=n.nodes.new;L=n.links.new;tc=N('ShaderNodeTexCoord');s=N('ShaderNodeVectorMath');s.operation='SUBTRACT';s.inputs[1].default_value=merkez;L(tc.outputs['Object'],s.inputs[0]);x=N('ShaderNodeSeparateXYZ');L(s.outputs[0],x.inputs[0]);l=N('ShaderNodeCombineXYZ');L(x.outputs[0],l.inputs[0]);L(x.outputs[2],l.inputs[1]);u=N('ShaderNodeVectorMath');u.operation='LENGTH';L(l.outputs[0],u.inputs[0]);d=N('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=r;L(u.outputs[1],d.inputs[0])
    k=N('ShaderNodeValToRGB');k.color_ramp.elements[0].position=0;k.color_ramp.elements[0].color=(.004,.003,.003,1);k.color_ramp.elements[1].position=1;k.color_ramp.elements[1].color=(.55,.40,.34,1)
    for q,cc in((.175,(.004,.003,.003)),(.20,tuple(a*1.5 for a in c)),(.38,c),(.445,(.012,.008,.006)),(.50,(.68,.62,.57)),(.8,(.62,.52,.47))):e=k.color_ramp.elements.new(q);e.color=(*cc,1)
    L(d.outputs[0],k.inputs[0]);L(k.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.28;p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=.02;return m
def kilmat(c,rough=.42):
    m=bpy.data.materials.new('kil');m.use_nodes=True;n=m.node_tree;n.nodes.clear();h=n.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='COLOR';h.inputs['Color'].default_value=(*c,1);h.inputs['Roughness'].default_value=rough;h.inputs['Radial Roughness'].default_value=.5;o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(h.outputs[0],o.inputs[0]);return m
def killar(ad,yuz,sayi,uzun,yonf,m,sd=1,kal=.00007,kivir=.25,n=7,agirf=None):
    """tel tel kıl: yuz=[(üçgen köşeleri,normal)] üzerinde; Curves nesnesi."""
    R=np.random.default_rng(sd);T=np.array([y[0] for y in yuz]);NR=np.array([y[1] for y in yuz]);al=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)
    w=al*(np.array([agirf(t.mean(0)) for t in T]) if agirf else 1);i=R.choice(len(T),sayi,p=w/w.sum());a=np.sqrt(R.random(sayi))[:,None];b=R.random(sayi)[:,None];K=T[i,0]*(1-a)+T[i,1]*a*(1-b)+T[i,2]*a*b;nn=NR[i];PT=np.zeros((sayi,n,3),'f4');PT[:,0]=K-nn*.0008
    fz=R.uniform(0,6.28,sayi);
    for s in range(sayi):
        L=uzun(K[s])*R.uniform(.65,1.15);d0=np.array(yonf(K[s],nn[s]));p=PT[s,0].copy();c=Vector(K[s]*38);kn=np.array(noise.noise_vector(c))*.45+R.normal(0,.10,3)
        for j in range(1,n):
            t=j/(n-1);d=nn[s]*(1-t)**2*.9+d0*(.35+t)+kn*(.3+t)+kivir*np.array([math.sin(fz[s]+t*7),0,math.cos(fz[s]+t*7)])*t;d/=np.linalg.norm(d);p=p+d*L/(n-1);PT[s,j]=p
    cu=bpy.data.hair_curves.new(ad);cu.add_curves([n]*sayi);cu.attributes['position'].data.foreach_set('vector',PT.reshape(-1));r=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');r.data.foreach_set('value',np.tile(kal*np.linspace(1,.25,n),sayi).astype('f4'));cu.materials.append(m);o=bpy.data.objects.new(ad,cu);C.scene.collection.objects.link(o);return o
def ucgen(o,sec):
    dg=C.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();M=e.matrix_world;v=np.array([M@a.co for a in me.vertices]);r=[]
    for t in me.loop_triangles:
        q=v[list(t.vertices)]
        if sec(q.mean(0)):nn=np.cross(q[1]-q[0],q[2]-q[0]);r.append((q,nn/(np.linalg.norm(nn)+1e-12)))
    e.to_mesh_clear();return r
