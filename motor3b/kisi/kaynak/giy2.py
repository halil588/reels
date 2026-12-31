g=lambda a:P[np.unique(sum(GR[a],[]))];ge=g('helper-l-eye');gr=g('helper-r-eye');zg=ge[:,2].mean();dis=(g('helper-lower-teeth').mean(0)+g('helper-upper-teeth').mean(0))/2;zm=dis[2]
BV=P[np.unique(sum(GR['body'],[]))];on=BV[(abs(BV[:,0])<.01)&(abs(BV[:,2]-zm)<.03)][:,1].min();print('agiz',dis,'on',on)
T=ten(K.get('ten',(.50,.27,.165)));v,f,ix=alt(P,['body']);vb,fb,ix_b=v,[np.array(q) for q in f],ix;b=mesh('govde',v,f,T);agirlik(b,ix,A)
k=b.data.attributes.new('kizil','FLOAT','POINT')
for i,a in enumerate(v):
    d=math.exp(-((a[0]/.026)**2+((a[2]-zm)/.0085)**2))*(a[1]<on+.03);bn=.55*math.exp(-((a[0]/.022)**2+((a[2]-zm-.034)/.018)**2+((a[1]-on+.01)/.03)**2));y=.35*sum(math.exp(-(((a[0]-s*.045)/.025)**2+((a[2]-zm-.045)/.02)**2)) for s in(-1,1))*(a[1]<-.07);el=.45*(abs(a[0])>.62);k.data[i].value=min(1,d+bn+y+el)
for a,c in(('helper-l-eye',ge),('helper-r-eye',gr)):r=(c.max(0)-c.min(0)).max()/2;o,i=goz(P,a,gozmat(K.get('goz',(.10,.045,.016)),tuple(c.mean(0)),r));o['kemik']='head';o.modifiers.new('s','SUBSURF').render_levels=2
q=b.modifiers.new('s','SUBSURF');q.levels=1;q.render_levels=2
# giysi
zbel=P[np.unique(sum(GR['joint-pelvis'],[]))].mean(0)[2]+.06;zom=P[np.unique(sum(GR['joint-l-shoulder'],[]))].mean(0)[2];zbo=P[np.unique(sum(GR['joint-neck'],[]))].mean(0)[2];elx=abs(P[np.unique(sum(GR['joint-l-hand'],[]))].mean(0)[0]);print('bel',zbel,'omuz',zom,'boyun',zbo,'el',elx)
def giysi(ad,sec,kal,m,gr=('helper-tights',),sub=2):
    v,f,ix=alt(P,gr,sec);o=mesh(ad,v,f,m);o.data.update();n=np.array([a.normal for a in o.data.vertices])
    for i,a in enumerate(o.data.vertices):a.co=Vector(v[i]+n[i]*kal(v[i]))
    ke={}
    for e in o.data.edges:ke[tuple(sorted(e.vertices))]=0
    for p in o.data.polygons:
        for e in p.edge_keys:ke[e]+=1
    ko={}
    for (a,c),n_ in ke.items():
        if n_==1:ko.setdefault(a,[]).append(c);ko.setdefault(c,[]).append(a)
    X={a:np.array(o.data.vertices[a].co) for a in ko}
    for _ in range(14):X={a:X[a]*.4+.6*sum(X[c] for c in ko[a])/len(ko[a]) for a in ko}
    for a in ko:o.data.vertices[a].co=X[a]
    agirlik(o,ix,A);return o
r_=K['renk'];TIP=K['tip'];en=kumas('entari',r_['entari']);ye=kumas('yelek',r_['yelek'],420,.9,.55);ku=kumas('kusak',r_['kusak'],500);KUM=[]
g1=giysi('entari',lambda c:c[2]>zbel-.05 and c[2]<zbo+.004 and abs(c[0])<elx-.03,lambda a:.024+K.get('bol',.022)*max(0,min(1,(abs(a[0])-.25)/.25))+.02*(a[2]<zbel),en);KUM.append(g1)
def ycek(c):return zbel-.02<c[2]<zbo-.03 and abs(c[0])<.162 and not(c[1]<.02 and abs(c[0])<.036+.12*max(0,(c[2]-zom+.12)))
if r_['yelek']:g2=giysi('yelek',ycek,lambda a:.031,ye);KUM.append(g2)
if TIP=='uzun':g3=giysi('etek',lambda c:.13<c[2]<zbel+.03,lambda a:.010+.03*max(0,(zbel-a[2])/zbel),en,('helper-skirt',));KUM.append(g3)
sa=kumas('salvar',r_['salvar'],700)
g4=giysi('salvar',lambda c:.10<c[2]<zbel-.02 and abs(c[0])<.40,lambda a:.012+K.get('salbol',.030)*max(0,min(1,(a[2]-.10)/.25)),sa);KUM.append(g4)
v,f,ix=alt(P,['body'],lambda c:c[2]<.13);o=mesh('carik',v,f,kumas('carik',(.10,.05,.026),300,.6))
for a in o.data.vertices:a.co+=a.normal*.010
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);C.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.fill_holes(sides=0);bpy.ops.object.mode_set(mode='OBJECT')
q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.009;q=o.modifiers.new('sm','SMOOTH');q.iterations=22;q.factor=.6;q=o.modifiers.new('d','DISPLACE');q.strength=.006;q.mid_level=0;bpy.ops.object.convert(target='MESH');o=C.object
from mathutils import kdtree
kd=kdtree.KDTree(len(vb));[kd.insert(Vector(a),i) for i,a in enumerate(vb)];kd.balance();yk=[kd.find(a.co)[1] for a in o.data.vertices];VC=np.array([a.co for a in o.data.vertices]);WC=WB[yk];tw={}
bi={int(a):i for i,a in enumerate(ix_b)}
for bn,l in WG.items():
    d={bi[i]:w for i,w in l if i in bi};g_=None
    for a,k_ in enumerate(yk):
        if k_ in d:g_=g_ or o.vertex_groups.new(name=bn);g_.add([a],d[k_],'REPLACE')
for p in o.data.polygons:p.use_smooth=True
q=o.modifiers.new('arm','ARMATURE');q.object=A;o.parent=A
for o in KUM:
    q=o.modifiers.new('sub','SUBSURF');q.levels=1;q.render_levels=1;c=o.modifiers.new('kum','CLOTH');s=c.settings;s.quality=6;s.mass=.28;s.tension_stiffness=18;s.compression_stiffness=8;s.shear_stiffness=5;s.bending_stiffness=.35;s.shrink_min=-.10;c.collision_settings.distance_min={'etek':.008,'yelek':.020}.get(o.name,.004);c.collision_settings.use_self_collision=False;c.point_cache.frame_end=S.frame_end
    vg=o.vertex_groups.new(name='tut')
    for a in o.data.vertices:
        w=1 if a.co.z>zbo-.05 else (.9 if o.name=='yelek' and a.co.z>zom else 0)
        if abs(a.co.z-zbel)<.02 and abs(a.co.x)<.25:w=.9
        if o.name=='salvar' and a.co.z<.15:w=1
        if o.name in('etek','salvar') and a.co.z>zbel-.05:w=1
        if w:vg.add([a.index],w,'REPLACE')
    s.vertex_group_mass='tut'
b_carp=mesh('carp',vb,[f for f in fb],None);agirlik(b_carp,ix_b,A);b_carp.modifiers.new('c','COLLISION');b_carp.collision.thickness_outer=.006;b_carp.collision.damping=.6
yr_=mesh('yer',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[(0,1,2,3)]);yr_.modifiers.new('c','COLLISION');yr_.collision.thickness_outer=.004;yr_.collision.cloth_friction=30
S.frame_set(1)
# kıl (baş dik duruyor)
KIZ=kilmat(K['kil']);UZ=K.get('uzunsakal',1.);U=ucgen(b,lambda c:c[2]>zm-.09 and abs(c[0])<.12)
Y=lambda c:c[1]-on
def sakalmi(c):
    x,y,z=c;ax=abs(x);yy=y-on
    if yy>.125 or z<zm-.075 or z>zg:return 0
    if (x/.029)**2+((z-zm+.001)/.0095)**2<1 and yy<.03:return 0
    ust=zm+.004+max(0,yy-.018)*.62
    if ax<.033 and zm+.006<z<zm+.024 and yy<.022:return 1.
    if z>ust+.010:return 0
    k=1 if z<ust else (ust+.010-z)/.010
    if z<zm-.052:k*=max(0,1-(zm-.052-z)/.022)
    return k*(.8+.2*(yy<.05))
def bun(c):return .030*UZ*(1-.5*min(1,abs(c[0])/.07)*(UZ>1.5)) if c[2]<zm-.012 else (.014 if Y(c)<.03 else .013)
def by(c,n):
    if c[2]>zm+.004 and Y(c)<.03:return Vector((np.sign(c[0])*.8,-.25,-.75))
    return Vector((-c[0]*3,-.18+.2*(Y(c)>.05),-1))
killar('sakal',U,K.get('sayi',62000),bun,by,KIZ,2,.000062*(62000/K.get('sayi',62000))**.5,.10,8 if UZ<1.5 else 11,sakalmi)
def kasmi(c):
    ax=abs(c[0]);t=(ax-.012)/.044
    if not 0<t<1 or Y(c)>.06:return 0
    m=zg+.0165+.0045*math.sin(min(1,t*1.25)*pi*.5)-.0045*max(0,t-.6)/.4;return math.exp(-((c[2]-m)/(.0042*(1.15-.6*t)))**2)
pi=math.pi;killar('kas',U,3000,lambda c:.0095,lambda c,n:Vector((np.sign(c[0])*1,-.05,.30-.9*max(0,(abs(c[0])-.035)/.02))),KIZ,3,.000045,.04,5,kasmi)
def sacmi(c):yy=Y(c);return 1. if (c[2]<zg+.05 and yy>.115 and c[2]>zm-.03-.0 and abs(c[0])<.1 and not(yy<.135 and abs(c[0])>.082)) else 0
killar('sac',U if 0 else ucgen(b,lambda c:c[2]>zm-.05 and abs(c[0])<.11),9000,lambda c:.028,lambda c,n:Vector((0,.15,-1)),KIZ,4,.00005,.12,7,sacmi)
KP=[]
for s,(c,) in((1,(ge,)),(-1,(gr,))):
    for a in np.linspace(-.92,.92,58):
        e=c.mean(0);r=(c.max(0)-c.min(0)).max()/2;x=e[0]+a*r*.95;z=e[2]+.0052*(1-a*a)-.0004;y=e[1]-math.sqrt(max(1e-6,(r*1.03)**2-(x-e[0])**2-(z-e[2])**2));KP.append([(x,y-.0003,z),(x+a*.0008,y-.0035,z+.0005),(x+a*.002,y-.0062,z+.0026)])
cu=bpy.data.hair_curves.new('kir');cu.add_curves([3]*len(KP));cu.attributes['position'].data.foreach_set('vector',np.array(KP,'f4').reshape(-1));cu.attributes.new('radius','FLOAT','POINT').data.foreach_set('value',np.tile([.00006,.00005,.00001],len(KP)).astype('f4')) if not cu.attributes.get('radius') else cu.attributes['radius'].data.foreach_set('value',np.tile([.00006,.00005,.00001],len(KP)).astype('f4'));cu.materials.append(KIZ);S.collection.objects.link(bpy.data.objects.new('kir',cu))
# sarık: kat kat dolanan bez
BM=kumas('sarik',r_['sarik'],800);hh=BV[BV[:,2]>zg+.03];hx=(hh[:,0].max()-hh[:,0].min())/2;hy=(hh[:,1].max()-hh[:,1].min())/2;cy=(hh[:,1].max()+hh[:,1].min())/2;zt=hh[:,2].max();print('bas',hx,hy,cy,zt)
BK,BR0,BR1,BKL,BDZ=K.get('sarikbicim',(9,.006,.013,.0135,.0062))
v=[];f=[];n1,n2=60,24
for j in range(n2+1):
    a=j/n2*pi/2;
    for i in range(n1):u=2*pi*i/n1;v.append(((hx+.010)*math.cos(a)*math.cos(u),cy+(hy+.010)*math.cos(a)*math.sin(u),zg+.055+(zt-zg-.055+.030)*math.sin(a)+.004*noise.noise((math.cos(u)*3,math.sin(u)*3,j*.4))))
for j in range(n2):
    for i in range(n1):f.append((j*n1+i,j*n1+(i+1)%n1,j*n1+n1+(i+1)%n1,j*n1+n1+i))
mesh('takke',v,f,BM)['kemik']='head'
R=random.Random(4)
for k in range(BK):
    v=[];f=[];n1,n2=220,16;eg=R.uniform(-.20,.20);yo=R.uniform(0,6.28);z0=zg+.039+BDZ*k+R.uniform(-.004,.004);kal=BKL+R.uniform(-.002,.003);rr=BR0+BR1*math.sin(k/max(1,BK-1)*pi)**.7;ph=R.uniform(0,9)
    for i in range(n1):
        u=2*pi*i/n1;c,s=math.cos(u),math.sin(u);z=z0+.030*eg*math.cos(u-yo)*2+.004*noise.noise((c*2+k*3,s*2,ph));arka=.004*s
        for j in range(n2):
            a=2*pi*j/n2;kv=1+.16*math.sin(4*a+u*3+ph)+.35*noise.noise((c*4+ph,s*4,a*1.1));d=kal*kv;v.append(((hx+rr+d*math.cos(a)*.75)*c,cy+(hy+rr+d*math.cos(a)*.75)*s,z+arka+d*1.05*math.sin(a)))
    for i in range(n1):
        for j in range(n2):f.append((i*n2+j,((i+1)%n1)*n2+j,((i+1)%n1)*n2+(j+1)%n2,i*n2+(j+1)%n2))
    mesh('s',v,f,BM)['kemik']='head'

if K.get('kulah'):
    for o in [o for o in S.objects if o.name.startswith('takke')]:bpy.data.objects.remove(o)
    KM_=kumas('kece',r_['kulah'],150,1.,.22);H_=K['kulah'];pr=[(1.0,.030),(1.02,.060),(1.0,.10),(.94,.10+H_*.35),(.82,.10+H_*.7),(.62,.10+H_*.93),(.35,.10+H_),(.0,.10+H_*1.01)];v=[];f=[];n1=72
    for a,(q,z) in enumerate(pr):
        for i in range(n1):u=2*pi*i/n1;g_=q*(1-K.get('dilim',0)*(abs(math.sin(6*u))<.13)*(a>1));v.append(((hx+.012)*g_*math.cos(u),cy+(hy+.012)*g_*math.sin(u)+.0*z,zg+z+.0025*noise.noise((math.cos(u)*2,math.sin(u)*2,z*12))))
    for a in range(len(pr)-1):
        for i in range(n1):f.append((a*n1+i,a*n1+(i+1)%n1,(a+1)*n1+(i+1)%n1,(a+1)*n1+i))
    o=mesh('kulah',v,f,KM_);o['kemik']='head';q=o.modifiers.new('s','SUBSURF');q.render_levels=2;q.levels=0
# kuşak
dg=C.evaluated_depsgraph_get();GV=np.array([a.co for a in g1.data.vertices]);bl=GV[(abs(GV[:,2]-zbel)<.03)&(abs(GV[:,0])<.26)];wx=np.percentile(abs(bl[:,0]),93);wy0,wy1=np.percentile(bl[:,1],3),np.percentile(bl[:,1],97);print('bel olcu',wx,wy0,wy1)
for k in range(5):
    v=[];f=[];n1,n2=180,14;ph=k*2.3
    for i in range(n1):
        u=2*pi*i/n1;c,s=math.cos(u),math.sin(u)
        for j in range(n2):a=2*pi*j/n2;d=.0145*(1+.5*noise.noise((c*3+ph,s*3,a)));v.append(((wx+.012+d*.6*math.cos(a))*c,(wy0+wy1)/2+((wy1-wy0)/2+.012+d*.6*math.cos(a))*s,zbel-.028+.015*k+.007*noise.noise((c*1.5+ph,s*1.5,3))+d*math.sin(a)))
    for i in range(n1):
        for j in range(n2):f.append((i*n2+j,((i+1)%n1)*n2+j,((i+1)%n1)*n2+(j+1)%n2,i*n2+(j+1)%n2))
    mesh('k',v,f,ku)['kemik']='spine_01'

for o in S.objects:
    if o.type=='CURVES':o['kemik']='head'
