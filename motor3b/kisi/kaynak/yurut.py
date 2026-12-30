exec(open('/home/claude/w/mh/insan2.py').read())
import time;pi=math.pi
N=32;TUR=4;ON=18  # döngü karesi, tur, A duruştan geçiş
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context;S=C.scene;S.frame_start=1;S.frame_end=ON+N*TUR+2;S.render.fps=30
P=insan(.40,[('nose/nose-hump-incr',.45),('nose/nose-scale-vert-incr',.25),('cheek/*-cheek-bones-incr',.4),('cheek/*-cheek-volume-decr',.40),('eyebrows/eyebrows-trans-down',.25),('head/head-oval',.4),('eyes/*-eye-bag-incr',.4)])
exec(open('/home/claude/w/mh/giydir.py').read())
# --- yürüyüş açıları (derece, %0 topuk teması)
def egri(v):
    v=np.array(v[:-1],float);n=len(v);c=np.fft.rfft(v)/n
    return lambda f:float((c[0]+sum(2*(c[k]*np.exp(2j*pi*k*f)) if k<n/2 else c[k]*np.exp(2j*pi*k*f) for k in range(1,len(c)))).real)*pi/180
KAL=egri([28,24,15,5,-5,-11,-3,13,26,31,28]);DIZ=egri([5,16,14,8,5,11,36,60,48,16,5]);BIL=egri([0,-5,3,8,10,3,-16,-8,0,1,0])
def durus(f,k,w=1.):
    """f yürüyüş fazı 0-1; k kare."""
    S.frame_set(k)
    for b in A.pose.bones:b.rotation_quaternion=(1,0,0,0);b.location=(0,0,0)
    C.view_layer.update();A.location=(0,0,0);A.rotation_euler=(0,0,0)
    def ek(b,ex,rz):
        p=A.pose.bones[b];C.view_layer.update();M=p.matrix.copy();h=M.translation.copy();q=Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ex,4,'X');p.matrix=Matrix.Translation(h)@q@Matrix.Translation(-h)@M
    yw=.09*math.cos(2*pi*f)*w;ek('pelvis',.03,yw);ek('spine_01',.02,-yw*.7);ek('spine_03',.03,-yw*.9);ek('head',-.06,yw*.6)
    for L,s,fz in(('l',1,f),('r',-1,f+.5)):
        fz%=1;h=KAL(fz)*w;d=DIZ(fz)*w;a=BIL(fz)*w;yon(A,'thigh_'+L,(s*.035,-math.sin(h),-math.cos(h)));t=h-d;yon(A,'calf_'+L,(s*.02,-math.sin(t),-math.cos(t)));e=t+a;yon(A,'foot_'+L,(s*.10,-math.cos(e),math.sin(e)-.42*0-.45))
        u=-.42*math.cos(2*pi*(fz+.02))*w+.02;yon(A,'upperarm_'+L,(s*.17,-math.sin(u),-math.cos(u)));g=u+.26+.16*max(0,math.sin(u));yon(A,'lowerarm_'+L,(s*.0+.0,-math.sin(g),-math.cos(g)));yon(A,'hand_'+L,(-s*.05,-math.sin(g+.12),-math.cos(g+.12)))
        for p in('index','middle','ring','pinky'):
            for j in(1,2,3):A.pose.bones[f'{p}_0{j}_{L}'].rotation_quaternion=Matrix.Rotation(.30,3,'X').to_quaternion()
    C.view_layer.update();dg=C.evaluated_depsgraph_get()
    z=[]
    for L in 'lr':
        for b,o in(('foot_'+L,-.0),('ball_'+L,0)):
            z.append(A.pose.bones[b])
    return z
ayakix=[i for i,a in enumerate(ix_b) if vb[i][2]<.07]
def alcak():
    dg=C.evaluated_depsgraph_get();e=hafif.evaluated_get(dg);v=np.empty(len(hafif.data.vertices)*3,'f4');e.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);return v
hafif=mesh('hafif',vb,[f for f in fb if vb[f][:,2].max()<.12],None);agirlik(hafif,ix_b,A);hafif.hide_render=True
t0=time.time();AY=[]
for b in A.pose.bones:b.rotation_mode='QUATERNION'
def anahtar(k):
    for b in A.pose.bones:b.keyframe_insert('rotation_quaternion',frame=k);b.keyframe_insert('location',frame=k)
    A.keyframe_insert('location',frame=k)
for o_ in S.objects:
    for m_ in o_.modifiers:
        if m_.type=="CLOTH":m_.show_viewport=False
anahtar(1);dz=[]
for i in range(N):
    durus(i/N,ON+i);v=alcak()[ayakix];x=vb[ayakix][:,0];sol=v[x>0];m=v[:,2].min();dz.append(m);AY.append((sol[:,1].mean(),sol[:,2].min()-m))
    A.location.z=-m+.008;anahtar(ON+i)
    for t in range(1,TUR+1):
        if ON+i+N*t<=S.frame_end:anahtar(ON+i+N*t)
AY=np.array(AY);a,b=int(N*.12),int(N*.42);HIZ=(AY[b,0]-AY[a,0])/((b-a)/N);print('adim boyu/döngü m',HIZ,'kök z',min(dz),max(dz),'süre',time.time()-t0)
hafif.hide_viewport=True
for o_ in S.objects:
    for m_ in o_.modifiers:
        if m_.type=="CLOTH":m_.show_viewport=True
KUM=[o for o in S.objects if any(m.type=='CLOTH' for m in o.modifiers)];RIJ=[o for o in S.objects if o.get('kemik')]
kare={};bas0=ON+N*(TUR-1);print({o.name:len(o.data.vertices) for o in KUM})
TAK=[o for o in S.objects if o.type=='MESH' and o!=hafif and not o.get('kemik')]
for o in TAK:
    for m in o.modifiers:
        if m.type=='SOLIDIFY' or (m.type=='SUBSURF' and o not in KUM):m.show_viewport=False
def oku(o):
    e=o.evaluated_get(C.evaluated_depsgraph_get());v=np.empty(len(e.data.vertices)*3,'f4');e.data.vertices.foreach_get('co',v);M=np.array(o.matrix_world);v=v.reshape(-1,3);return v@M[:3,:3].T+M[:3,3]
TOP={};KEM={b:[] for b in {o['kemik'] for o in RIJ}}
for k in range(1,S.frame_end+1):
    S.frame_set(k)
    if k>=bas0-6 and k<bas0+N:
        for o in TAK:kare.setdefault(o.name,[]).append(oku(o))
        for b in KEM:KEM[b].append(np.array(A.matrix_world@A.pose.bones[b].matrix@A.data.bones[b].matrix_local.inverted()))
print('benzetim',time.time()-t0)
from mathutils.bvhtree import BVHTree
def disari(ust,alt_,pay):
    """üst kumaşı alttakinin dışına iter."""
    pol=[tuple(p.vertices) for p in bpy.data.objects[alt_].evaluated_get(C.evaluated_depsgraph_get()).data.polygons];me=bpy.data.objects[ust].evaluated_get(C.evaluated_depsgraph_get()).data;ed=np.array([tuple(e.vertices) for e in me.edges]);n=len(me.vertices);say=np.bincount(ed.ravel(),minlength=n)[:,None]
    for k in range(len(kare[ust])):
        v=kare[ust][k].copy();bv=BVHTree.FromPolygons([tuple(a) for a in kare[alt_][k]],pol)
        for tur in range(3):
            d=np.zeros_like(v)
            for a in range(n):
                h=bv.find_nearest(Vector(v[a]),.12)
                if h[0] is None:continue
                s_=(Vector(v[a])-h[0]).dot(h[1])
                if s_<pay:d[a]=np.array(h[1])*(pay-s_)
            if tur<2:
                m=np.linalg.norm(d,axis=1)
                for _ in range(4):
                    t=np.zeros_like(d);np.add.at(t,ed[:,0],d[ed[:,1]]);np.add.at(t,ed[:,1],d[ed[:,0]]);q=t/say;y=np.linalg.norm(q,axis=1)>np.linalg.norm(d,axis=1);d[y]=q[y]
            v+=d
        kare[ust][k]=v
np.savez('/home/claude/w/mh/ham.npz',**{a:np.array(l) for a,l in kare.items()})
disari('salvar','govde',.006);disari('entari','govde',.006);disari('etek','salvar',.009);disari('yelek','entari',.010);print('sira duzeldi',time.time()-t0)
CL={}
for a,l in kare.items():
    l=np.array(l);d=l[6:].copy()
    for j in range(6):w=(j+1)/7;d[N-6+j]=d[N-6+j]*(1-w)+l[j]*w  # döngü dikişi
    CL[a]=np.round(d*15000).astype('i2');print(a,d.shape,abs(d).max())
# topoloji: benzetim çıktısı (alt bölümlenmiş) ile kaydet
yeni=[]
for o in TAK:
    e=o.evaluated_get(C.evaluated_depsgraph_get());me=bpy.data.meshes.new_from_object(e);n=bpy.data.objects.new('Y_'+o.name,me);n['ad']=o.name
    for p in me.polygons:p.use_smooth=True
    if o.name=='yelek':q=n.modifiers.new('k','SOLIDIFY');q.thickness=.006;q.offset=1
    elif o in KUM:q=n.modifiers.new('k','SOLIDIFY');q.thickness=.0025;q.offset=-1
    else:n.modifiers.new('s','SUBSURF').render_levels=2
    yeni.append(n)
for o in RIJ:
    if o.type=='MESH':
        S.frame_set(1);n=bpy.data.objects.new('Y_'+o.name,o.data.copy())
        for m in o.modifiers:
            if m.type=='SUBSURF':n.modifiers.new('s','SUBSURF').render_levels=2
    else:n=bpy.data.objects.new('Y_'+o.name,o.data)
    n['kemik']=o['kemik'];yeni.append(n)
bpy.data.libraries.write('/home/claude/w/mh/yunus.blend',set(yeni),fake_user=True,compress=True)
np.savez_compressed('/home/claude/w/mh/yunus_yuru.npz',HIZ=HIZ,**{'v_'+a:v for a,v in CL.items()},**{'k_'+b:np.array(v)[6:] for b,v in KEM.items()});print('bitti',time.time()-t0)
