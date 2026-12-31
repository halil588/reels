"""Gerçekçi kişi üretir: python3 kisi_yap.py <ad> [yalniz-durus]"""
import sys;exec(open('/home/claude/w/mh/insan2.py').read())
import time;from mathutils import kdtree;from mathutils.bvhtree import BVHTree
pi=math.pi;AD=sys.argv[1];HIZLI=len(sys.argv)>2;t0=time.time()
exec(open('/home/claude/w/mh/kisiler.py').read());K=KISI[AD]
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context;S=C.scene;S.render.fps=30
P=insan(K['yas'],K['yuz']);A=iskelet(P)
# --- ileri kinematik (sayısal)
BO=[];_b=A.data.bones
def _sira(b):
    BO.append(b.name);[_sira(c) for c in b.children]
[_sira(b) for b in _b if b.parent is None]
REST={b:_b[b].matrix_local.copy() for b in BO};EB={b:(_b[b].parent.name if _b[b].parent else None) for b in BO}
class Poz:
    def __init__(k):k.don={}
    def ekle(k,b,f):k.don.setdefault(b,[]).append(f)
    def coz(k):
        M={}
        for b in BO:
            e=EB[b];m=(M[e]@REST[e].inverted()@REST[b]) if e else REST[b].copy()
            for tur,d in k.don.get(b,[]):
                h=m.translation.copy()
                if tur=='yon':q=(m.to_3x3()@Vector((0,1,0))).rotation_difference(Vector(d)).to_matrix().to_4x4()
                elif tur=='don':q=Matrix.Rotation(d[2],4,'Z')@Matrix.Rotation(d[0],4,'X')@Matrix.Rotation(d[1],4,'Y')
                elif tur=='bur':m=m@Matrix.Rotation(d,4,'Y');continue
                else:m=m@Matrix.Rotation(d,4,'X');continue
                m=Matrix.Translation(h)@q@Matrix.Translation(-h)@m
            M[b]=m
        return M
vb_,fb_,ixb=alt(P,['body']);bi={int(a):i for i,a in enumerate(ixb)};WB=np.zeros((len(vb_),len(BO)),'f4')
for j,b in enumerate(BO):
    for i,w in WG.get(b,[]):
        if i in bi:WB[bi[i],j]=w
WB/=np.maximum(WB.sum(1,keepdims=True),1e-6)
def lbs(M,v,W):
    T=np.array([np.array(M[b]@REST[b].inverted()) for b in BO]);h=np.c_[v,np.ones(len(v))];return np.einsum('ij,jkl,il->ik',W,T,h)[:,:3]
def egri(v):
    v=np.array(v[:-1],float);n=len(v);c=np.fft.rfft(v)/n
    return lambda f:float((c[0]+sum(2*(c[k]*np.exp(2j*pi*k*f)) if k<n/2 else c[k]*np.exp(2j*pi*k*f) for k in range(1,len(c)))).real)*pi/180
KAL=egri([26,23,15,5,-5,-11,-4,12,24,29,26]);DIZ=egri([4,13,12,7,5,11,34,56,45,15,4]);BIL=egri([0,-5,3,8,10,3,-15,-7,0,1,0])
NORM=dict(eg=.015,ey=0.,be=.02,by=0.,bk=0.,kl=(.17,-.02,-1),al=(.07,-.20,-1),hl=(.02,-.22,-1),kr=(.17,-.02,-1),ar=(.07,-.20,-1),hr=(.02,-.22,-1),pl=.30,pr=.30,ot=0.,fz=0.,yu=0.,bl=0.,br=0.)
def vek(d):return np.concatenate([np.atleast_1d(np.array(d[k],float)) for k in NORM])
def coz_(v):
    r={};i=0
    for k,a in NORM.items():n=len(np.atleast_1d(a));r[k]=v[i:i+n] if n>1 else v[i];i+=n
    return r
def poz(d):
    p=Poz();w=d['yu'];f=d['fz'];o=d['ot'];yw=.055*math.cos(2*pi*f)*w
    p.ekle('pelvis',('don',(-.10*o,0,yw)));p.ekle('spine_01',('don',(d['eg']*.4+.10*o,0,-yw+d['ey']*.3)));p.ekle('spine_02',('don',(d['eg']*.3,0,d['ey']*.3)));p.ekle('spine_03',('don',(d['eg']*.3,0,-yw*.8+d['ey']*.4)))
    p.ekle('neck_01',('don',(d['be']*.45,0,yw*.4+d['by']*.45)));p.ekle('head',('don',(d['be']*.55,d['bk'],yw*.4+d['by']*.55)))
    for L,s,fz in(('l',1,f),('r',-1,f+.5)):
        h=KAL(fz)*w;t=h-DIZ(fz)*w;e=t+BIL(fz)*w;n=lambda a,b:tuple(x*(1-o)+y*o for x,y in zip(a,b))
        p.ekle('thigh_'+L,('yon',n((s*.045,-math.sin(h),-math.cos(h)),(s*.80,-.66,.02))));p.ekle('calf_'+L,('yon',n((-s*.005,-math.sin(t),-math.cos(t)),(-s*.88,-.10-.22*(s>0),-.20))));p.ekle('foot_'+L,('yon',n((s*.10,-math.cos(e),math.sin(e)-.45),(-s*.55,-.55,-.35))))
        u=-.33*math.cos(2*pi*(fz+.02))*w;g=u*1.0+(.10+.12*max(0,math.sin(u)))*w;R=lambda v,a:(s*v[0],v[1]*math.cos(a)+v[2]*math.sin(a),v[2]*math.cos(a)-v[1]*math.sin(a))
        p.ekle('upperarm_'+L,('yon',R(d['k'+L],u)));p.ekle('lowerarm_'+L,('yon',R(d['a'+L],g)));p.ekle('lowerarm_'+L,('bur',-s*.45*d['b'+L]));p.ekle('hand_'+L,('yon',R(d['h'+L],g)));p.ekle('hand_'+L,('bur',-s*.55*d['b'+L]))
        for q in('index','middle','ring','pinky'):
            for j in(1,2,3):p.ekle(f'{q}_0{j}_{L}',('kivir',d['p'+L]))
    M=p.coz();v=lbs(M,vb_[ALT],WB[ALT]);z=v[:,2].min()
    T=Matrix.Translation((0,0,-z+.010));return {b:T@m for b,m in M.items()}
ALT=np.where((vb_[:,2]<.09)|((vb_[:,2]<1.02)&(vb_[:,2]>.80)&(abs(vb_[:,0])<.2)))[0]
# --- zaman çizgisi: klipler peş peşe
sm=lambda t:t*t*(3-2*t);KA=[];KLIP={};son=dict(NORM)
def gec(a,b,n):
    va,vb2=vek(a),vek(b);return [coz_(va+(vb2-va)*sm((i+1)/n)) for i in range(n)]
for ad,q in K['klip'].items():
    if q=='yuru':
        N=32;ilk={**NORM,**K.get('yuruek',{}),'yu':1.};KA+=gec(son,{**ilk,'fz':0.},16);d=[{**ilk,'fz':i/N} for i in range(N)];KA+=d+d;b=len(KA);KA+=d;KLIP[ad]=(b,len(KA),1);son={**ilk,'fz':0.};KA+=gec(son,{**NORM,'fz':0.},14);son=dict(NORM);continue
    kr=[(t,{**NORM,**K.get('temel',{}),**dd}) for t,dd in q['kare']];KA+=gec(son,kr[0][1],K.get('gecis',20));KA+=[kr[0][1]]*q.get('bekle',8);b=len(KA);top=kr[-1][0];n=round(top*30)
    for i in range(n+(0 if q.get('dongu') else 1)):
        t=i/30;j=max(k for k,(a,_) in enumerate(kr) if a<=t+1e-6);j=min(j,len(kr)-2);a,e=kr[j],kr[j+1];x=dict(coz_(vek(a[1])+(vek(e[1])-vek(a[1]))*sm(min(1,(t-a[0])/(e[0]-a[0])))))
        ne=2*pi*t/(top if q.get('dongu') else 3.6)*(max(1,round(top/3.6)) if q.get('dongu') else 1);x['eg']+=.012*math.sin(ne);x['be']+=-.010*math.sin(ne);x['by']+=.022*math.sin(ne+1)*q.get('canli',1);KA.append(x)
    KLIP[ad]=(b,len(KA),1 if q.get('dongu') else 0);son={**kr[-1][1]}
if HIZLI:KLIP={k:v for k,v in KLIP.items() if k in sys.argv[2].split(',')} if sys.argv[2]!='hepsi' else KLIP
BAS=19;TK=BAS+len(KA);S.frame_start=1;S.frame_end=TK;PZ=[poz(d) for d in KA];print('poz',len(PZ),round(time.time()-t0));print({k:v for k,v in KLIP.items()})
for b in A.pose.bones:b.rotation_mode='QUATERNION';b.keyframe_insert('rotation_quaternion',frame=1);b.keyframe_insert('location',frame=1)
for i,M in enumerate(PZ):
    for b in BO:
        e=EB[b];r=(M[e]@REST[e].inverted()@REST[b]) if e else REST[b];q=r.inverted()@M[b];pb=A.pose.bones[b];pb.rotation_quaternion=q.to_quaternion();pb.keyframe_insert('rotation_quaternion',frame=BAS+i)
        if e is None:pb.location=q.translation;pb.keyframe_insert('location',frame=BAS+i)
print('anahtar',round(time.time()-t0))
# --- beden, giysi, kıl
exec(open('/home/claude/w/mh/giy2.py').read());print('giysi',round(time.time()-t0),{o.name:len(o.data.vertices) for o in KUM})
KEM=np.array([[np.array(M[b]@REST[b].inverted()) for b in BO] for M in PZ],'f4')
kare={o.name:np.zeros((len(KA),0,3),'f4') for o in KUM}
for o in S.objects:
    if o not in KUM and o.type in('MESH','CURVES') and o!=b_carp and o.name!='yer':o.hide_viewport=True
def oku(o):
    e=o.evaluated_get(C.evaluated_depsgraph_get());v=np.empty(len(e.data.vertices)*3,'f4');e.data.vertices.foreach_get('co',v);return v.reshape(-1,3)
for k in range(1,TK):
    S.frame_set(k)
    if k>=BAS:
        for o in KUM:
            v=oku(o)
            if kare[o.name].shape[1]==0:kare[o.name]=np.zeros((len(KA),len(v),3),'f4')
            kare[o.name][k-BAS]=v
    if k%100==0:print('kare',k,'/',TK,round(time.time()-t0),flush=True)
print('benzetim',round(time.time()-t0),flush=True)
TOPO={}
for o in KUM:
    me=o.evaluated_get(C.evaluated_depsgraph_get()).data;ed=np.array([tuple(e.vertices) for e in me.edges]);ke={}
    for p in me.polygons:
        for e in p.edge_keys:ke[e]=ke.get(e,0)+1
    TOPO[o.name]=([tuple(p.vertices) for p in me.polygons],ed,np.array([e for e,c in ke.items() if c==1]))
def komsu(v,ed,n):t=np.zeros_like(v);np.add.at(t,ed[:,0],v[ed[:,1]]);np.add.at(t,ed[:,1],v[ed[:,0]]);return t/np.maximum(np.bincount(ed.ravel(),minlength=n),1)[:,None]
def yumus(v,ad,it):
    pol,ed,kn=TOPO[ad];n=len(v);kv=np.unique(kn)
    for _ in range(it):y=v+.5*(komsu(v,ed,n)-v);y[kv]=(v+.55*(komsu(v,kn,n)-v))[kv];v=y
    return v
BP=[tuple(q) for q in fb_]
def disari(v,ad,av,ap,pay):
    pol,ed,kn=TOPO[ad];bv=BVHTree.FromPolygons([tuple(a) for a in av],ap)
    for tur in range(2):
        d=np.zeros_like(v)
        for a in range(len(v)):
            h=bv.find_nearest(Vector(v[a]),.10)
            if h[0] is None:continue
            s_=(Vector(v[a])-h[0]).dot(h[1])
            if s_<pay:d[a]=np.array(h[1])*(pay-s_)
        if tur==0:
            for _ in range(3):q=komsu(d,ed,len(d));y=np.linalg.norm(q,axis=1)>np.linalg.norm(d,axis=1);d[y]=q[y]
        v=v+d
    return v
IT={'yelek':5,'entari':2,'salvar':1,'etek':1}
gerek=sorted({i for a,b_,_ in KLIP.values() for i in range(a,b_)}|{i for a,b_,l in KLIP.values() if l for i in range(max(0,a-6),a)})
for i in gerek:
    bd=lbs(PZ[i],vb_,WB);kat=(bd,BP)
    for ad in('salvar','etek','entari','yelek'):
        if ad not in kare:continue
        v=yumus(kare[ad][i],ad,IT[ad]);v=disari(v,ad,*kat,.007 if kat[0] is bd else .010);kare[ad][i]=v;alt_=(v,TOPO[ad][0])
        if ad=='salvar' and 'etek' in kare:kat=alt_
        elif ad=='entari':kat=alt_
        else:kat=(bd,BP)
print('sira',round(time.time()-t0),flush=True)
for ad,(a,e,l) in KLIP.items():
    ck={'HIZ':0.}
    if ad=='yuru':
        ay=np.where((vb_[:,2]<.07)&(vb_[:,0]>0))[0];y=[lbs(PZ[a+i],vb_[ay],WB[ay])[:,1].mean() for i in(4,13)];ck['HIZ']=(y[1]-y[0])/(9/32);print('hiz',ck['HIZ'])
    m=KEM[a:e].copy()
    for n_,v in kare.items():
        if n_=='etek' and ad=='otur':continue
        d=v[a:e].copy()
        if l:
            for j in range(6):w=(j+1)/7;d[-6+j]=d[-6+j]*(1-w)+v[a-6+j]*w
            d=(np.roll(d,1,0)+2*d+np.roll(d,-1,0))/4
        else:d[1:-1]=(d[:-2]+2*d[1:-1]+d[2:])/4
        ck['v_'+n_]=np.round(d[::2]*15000).astype('i2')
    ck['kem']=m;ck['dongu']=l;np.savez_compressed(f'/home/claude/w/mh/cikti/{AD}_{ad}.npz',**ck)
yeni=[]
for o in list(S.objects):
    if o.type not in('MESH','CURVES') or o==b_carp or o.name=='yer':continue
    if o in KUM:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()));n=bpy.data.objects.new('Y_'+o.name,me);n['ad']=o.name;n.modifiers.new('s','SUBSURF').render_levels=1;q=n.modifiers.new('k','SOLIDIFY');q.thickness=.006 if o.name=='yelek' else .0025;q.offset=1 if o.name=='yelek' else -1
    else:
        d=o.data.copy();n=bpy.data.objects.new('Y_'+o.name,d)
        if 'kemik' in o:n['kemik']=o['kemik']
        else:n['lbs']=o.name
        for m in o.modifiers:
            if m.type=='SUBSURF':n.modifiers.new('s','SUBSURF').render_levels=2
    if n.type=='MESH':
        for p in n.data.polygons:p.use_smooth=True
    yeni.append(n)
bpy.data.libraries.write(f'/home/claude/w/mh/cikti/{AD}.blend',set(yeni),fake_user=True,compress=True)
G=np.load('/home/claude/w/mh/yunus_ek.npz');np.savez_compressed(f'/home/claude/w/mh/cikti/{AD}_ek.npz',ix=G['ix'],d=G['d'],kemikler=np.array(BO),W_govde=np.round(WB*60000).astype('u2'),V_govde=vb_.astype('f4'),W_carik=np.round(WC*60000).astype('u2'),V_carik=VC.astype('f4'));print('bitti',round(time.time()-t0))
