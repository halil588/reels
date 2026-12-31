"""Anadolu bozkırı (13. yy): yol, ot, köy, kuru tarla, alıç ağacı, dergâh, oda, kitap; öküz, derviş, çuval. arap.py'den sonra yüklenir."""
for _o in S.objects:
    if 'g' not in _o:_o['g']='DIS'
HAVA['ikindi']=((.58,.40,.26),(.34,.31,.33),(.09,.16,.30),1.05,(1,.67,.40),4.7,70,-50)
def yolx(y):return 1.1*math.sin(y*.045)*min(1,max(0,(y-6)/20))
def zb(x,y):
    r=math.hypot(x,y-20);k=min(1,max(0,(r-42)/70));k=k*k*(3-2*k)
    return k*(7*(.5+noise.noise((x*.012+7,y*.012,2)))+2.2*noise.noise((x*.04,y*.04,5)))+.10*noise.noise((x*.25,y*.25,2))*(1-math.exp(-((x-yolx(y))/1.6)**2))
def zemin_mat():
    m=bpy.data.materials.new('bozkir');n=nm(m);N=n.nodes.new;L=n.links.new;p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.95;tc=N('ShaderNodeTexCoord')
    def t(s,d=5):
        q=N('ShaderNodeTexNoise');q.inputs['Scale'].default_value=s;q.inputs['Detail'].default_value=d;L(tc.outputs['Object'],q.inputs['Vector']);return q.outputs[0]
    def ramp(f,a,b,c0,c1):
        r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=a;e[1].position=b;e[0].color=(*c0,1);e[1].color=(*c1,1);L(f,r.inputs[0]);return r.outputs[0]
    ot=ramp(t(.35),.35,.65,(.30,.215,.085),(.42,.31,.135));yol=ramp(t(3),.3,.7,(.33,.225,.135),(.46,.335,.21))
    at=N('ShaderNodeAttribute');at.attribute_name='yol';mx=N('ShaderNodeMix');mx.data_type='RGBA';ad=N('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.use_clamp=True;ad.inputs[1].default_value=1.5
    L(at.outputs['Fac'],ad.inputs[0]);sb=N('ShaderNodeMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=.72;L(t(2.2),sb.inputs[0]);L(sb.outputs[0],ad.inputs[2]);L(ad.outputs[0],mx.inputs[0]);L(ot,mx.inputs[6]);L(yol,mx.inputs[7]);L(mx.outputs[2],p.inputs['Base Color'])
    b=N('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=.06;L(t(9,7),b.inputs['Height']);L(b.outputs[0],p.inputs['Normal']);fog(n,p.outputs[0]);return m
BOZ=zemin_mat()
def _yol(o):
    a=o.data.attributes.new('yol','FLOAT','POINT')
    for i,v in enumerate(o.data.vertices):a.data[i].value=math.exp(-((v.co.x-yolx(v.co.y))/1.25)**4)
_yol(grid(-32,32,-14,74,160,220,zb,BOZ));_yol(grid(-230,230,-120,300,230,210,lambda x,y:zb(x,y)-(.5 if -31<x<31 and -13<y<73 else .02),BOZ))
DAGM=mat('dagb',(.20,.17,.15),.95,var=.35,vs=.05,bump=1,bs=.4)
def dagb(x,y):
    k=min(1,max(0,(y-190)/90));return -4+k*(16+30*(1-abs(noise.noise((x*.011+2,y*.011,4))))**3+7*noise.noise((x*.04,y*.04,1))+2.5*noise.noise((x*.13,y*.13,1)))
grid(-330,330,180,380,260,90,dagb,DAGM);etiket('BOZ')
def otlar(n,sec,sd,ad,h=(.16,.46),alan=(-24,24,-8,58)):
    R=np.random.default_rng(sd);V=[];K=0
    x=R.uniform(alan[0],alan[1],n);y=R.uniform(alan[2],alan[3],n)
    for X,Y in zip(x,y):
        d=abs(X-yolx(Y))
        if d<1.25 or (d<1.9 and R.random()<.6) or not sec(X,Y) or noise.noise((X*.3,Y*.3,8))<-.18:continue
        m=int(R.integers(9,17));z=zb(X,Y)-.02;a=R.uniform(0,6.28,m);b=R.uniform(.02,.12,m);H_=R.uniform(*h,m);eg=R.uniform(.05,.28,m)*H_*1.6;w=.0065+.006*R.random(m)
        c,s=np.cos(a),np.sin(a);bx,by=X+b*c,Y+b*s
        P0=np.stack([bx-s*w,by+c*w,np.full(m,z)],1);P1=np.stack([bx+s*w,by-c*w,np.full(m,z)],1);P2=np.stack([bx+c*eg*.35+s*w*.8,by+s*eg*.35-c*w*.8,z+H_*.6],1);P3=np.stack([bx+c*eg*.35-s*w*.8,by+s*eg*.35+c*w*.8,z+H_*.6],1);P4=np.stack([bx+c*eg,by+s*eg,z+H_],1)
        V.append(np.stack([P0,P1,P2,P3,P4],1).reshape(-1,3))
    V=np.concatenate(V);q=np.arange(0,len(V),5);F=[(i,i+1,i+2,i+3) for i in q.tolist()]+[(i+3,i+2,i+4) for i in q.tolist()];o=mesh(V.tolist(),F,OTM);etiket(ad);return o
OTM=mat('ot',(.44,.32,.12),.8,var=.35,vs=1.3)
_ic=lambda x,y:-11<x<11 and 12.5<y<40
otlar(5200,lambda x,y:not _ic(x,y),1,'OT');otlar(1500,_ic,2,'OT1',alan=(-11,11,12.5,40))
# --- ağaç
GOV=mat('govde2',(.13,.085,.055),.95,var=.4,vs=5,bump=1,bs=14,stretch=(1,1,.3));KAVAKM=mat('kavak',(.17,.17,.045),.7,var=.45,vs=.9);ALICM=mat('alicy',(.12,.15,.04),.65,var=.45,vs=1.6);ALICK=mat('alick',(.50,.035,.015),.35,var=.3,vs=4)
def dal(a,b,r0,r1,m=None):
    a,b=Vector(a),Vector(b);o=cyl((0,0,0),r0,(b-a).length*1.03,m or GOV,r2=r1,n=9);o.location=(a+b)/2;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o
def yaprakli(P,m,sd,boy=(.05,.10)):
    R=np.random.default_rng(sd);P=np.asarray(P,'f4');n=len(P);u=R.normal(size=(n,3));u/=np.linalg.norm(u,axis=1)[:,None];v=np.cross(u,R.normal(size=(n,3)));v/=np.linalg.norm(v,axis=1)[:,None];s=R.uniform(*boy,n)[:,None]
    V=np.stack([P-u*s,P-v*s*.55,P+u*s,P+v*s*.55],1).reshape(-1,3);return mesh(V.tolist(),[(i,i+1,i+2,i+3) for i in range(0,4*n,4)],m)
def kavak(x,y,h,sd):
    R=np.random.default_rng(sd);z=zb(x,y);dal((x,y,z-.1),(x,y,z+h*.95),.14,.03);t=R.uniform(.14,1,int(h*520))**.9;r=.75*np.sin(np.pi*np.clip(t*.86+.12,0,1))**.7*(h/9)*R.uniform(.35,1,len(t))**.5;a=R.uniform(0,6.28,len(t));yaprakli(np.stack([x+r*np.cos(a),y+r*np.sin(a),z+h*t],1),KAVAKM,sd,(.07,.14))
# --- köy evi (kerpiç, toprak dam)
KP=[mat('kerpic2',c,.95,var=.16,vs=1.0,bump=.7,bs=6) for c in((.40,.285,.175),(.47,.35,.225),(.34,.235,.14))];TASD=mat('tasd',(.33,.27,.205),.9,var=.35,vs=1.6,bump=1,bs=2.6);DAM=mat('dam',(.29,.205,.125),.95,var=.2,bump=.6)
def koyevi(x,y,w,l,h,k,rz=0):
    c,s=math.cos(rz),math.sin(rz);z=zb(x,y)-.15;p=lambda a,b,q:(x+a*c-b*s,y+a*s+b*c,z+q);R=random.Random(k)
    box(p(0,0,h/2),(w,l,h),KP[k%3],None,.10,(0,0,rz));box(p(0,0,.35),(w+.14,l+.14,.8),TASD,None,.08,(0,0,rz));box(p(0,0,h+.12),(w+.5,l+.5,.26),DAM,None,.1,(0,0,rz))
    for i in range(int(w/.6)):o=cyl(p(-w/2+.35+i*.6,-l/2-.12,h-.12),.06,.5,AHSAP,'y',n=8);o.rotation_euler=(0,0,rz)
    d=R.choice((-.22,.18))*w;box(p(d,-l/2-.02,1.0),(.95,.12,2.0),AHSAP,None,.02,(0,0,rz));box(p(d,-l/2-.04,2.08),(1.3,.2,.14),AHSAP,None,.02,(0,0,rz))
    box(p(-d*1.3,-l/2-.01,1.6),(.55,.08,.6),KARANLIK,None,0,(0,0,rz))
for i,(x,y,w,l,h,rz) in enumerate(((-6.6,30,5.4,4.4,2.7,.25),(7.0,33,5.8,4.6,2.8,-.2),(-8.6,40,5,4.6,2.6,.1),(5.6,43,5.2,4.4,3.0,-.1),(-4.8,50,6,4.6,2.8,.05),(10.5,50,5,4.4,2.6,-.3),(3.6,57,5.6,4.4,2.9,0),(-12,53,5,4.4,2.6,.3))):koyevi(x,y,w,l,h,i,rz)
for i,(x,y,h) in enumerate(((-11.5,34,9.5),(-12.6,36,11),(12.6,38,10),(13.6,40.5,11.5),(-1.8,62,11),(-3.4,64,12.5),(9,63,11),(-9.4,60,10))):kavak(x,y,h,50+i)
for i in range(46):
    x,y=(-3.6-.02*i,22+i*.36) if i<23 else (3.9,24+(i-23)*.36);R=random.Random(i);sph((x+R.uniform(-.1,.1),y,zb(x,y)+.2),R.uniform(.22,.33),TASD,None,(1,1.1,.85))
etiket('KOY')
# --- kuru tarla
def catlak():
    m=bpy.data.materials.new('catlak');n=nm(m);N=n.nodes.new;L=n.links.new;p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.95;tc=N('ShaderNodeTexCoord');w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.;ma=N('ShaderNodeMixRGB');ma.inputs[0].default_value=.12;L(tc.outputs['Object'],w.inputs['Vector']);L(tc.outputs['Object'],ma.inputs[1]);L(w.outputs[1],ma.inputs[2])
    v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=2.3;L(ma.outputs[0],v.inputs['Vector']);r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[1].position=.055;e[0].color=(.035,.022,.014,1);e[1].color=(.42,.30,.19,1);L(v.outputs[0],r.inputs[0]);L(r.outputs[0],p.inputs['Base Color'])
    q=N('ShaderNodeValToRGB');q.color_ramp.elements[1].position=.09;L(v.outputs[0],q.inputs[0]);b=N('ShaderNodeBump');b.inputs['Strength'].default_value=1;b.inputs['Distance'].default_value=.07;L(q.outputs[0],b.inputs['Height']);L(b.outputs[0],p.inputs['Normal']);fog(n,p.outputs[0]);return m
grid(-16,16,-6,34,80,100,lambda x,y:zb(x,y)+.05,catlak());R_=np.random.default_rng(6);_v=[];_f=[]
for i in range(1500):
    x=round(R_.uniform(-14,14)/.8)*.8+R_.normal(0,.06);y=R_.uniform(-3,32)
    if abs(x)<.9 and y<10:continue
    h=R_.uniform(.15,.42);a=R_.uniform(0,6.28);e=R_.uniform(.02,.22);z=zb(x,y)+.03;b=len(_v);w=.012;_v+=[(x-w,y,z),(x+w,y,z),(x+math.cos(a)*e*.5+w*.7,y+math.sin(a)*e*.5,z+h*.6),(x+math.cos(a)*e*.5-w*.7,y+math.sin(a)*e*.5,z+h*.6),(x+math.cos(a)*e*1.4,y+math.sin(a)*e*1.4,z+h*.8)];_f+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)]
mesh(_v,_f,OTM);etiket('TARLA')
# --- alıç ağacı (yamaçta)
AX,AY=1.35,8.;_z=zb(AX,AY);dal((AX,AY,_z-.1),(AX-.12,AY,_z+1.15),.17,.12);_u=[];R=random.Random(3)
for i in range(9):
    a=i*.7+R.random()*.4;b=(AX-.12+math.cos(a)*R.uniform(.7,1.35),AY+math.sin(a)*R.uniform(.7,1.3),_z+R.uniform(1.75,2.9));dal((AX-.12,AY,_z+R.uniform(.9,1.15)),b,.065,.028);_u.append(b)
    for j in range(3):c=tuple(q+R.uniform(-.5,.5) for q in b);dal(b,c,.026,.008);_u.append(c)
R_=np.random.default_rng(4);_p=np.asarray(_u)[R_.integers(0,len(_u),15000)]+R_.normal(0,.21,(15000,3));yaprakli(_p,ALICM,5,(.022,.044));_p=np.asarray(_u)[R_.integers(0,len(_u),420)]+R_.normal(0,.25,(420,3))
_s=sph((0,0,-90),.034,ALICK);_sv=np.array([v.co for v in _s.data.vertices],'f4');_sf=[tuple(p.vertices) for p in _s.data.polygons]
def taneler(P,ol,m,sc=(1,1,1),sd=0):
    """aynı tanecikten çok sayıda (tek parça)."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1,location=(0,0,-90));k=bpy.context.object;v=np.array([a.co for a in k.data.vertices])*np.array(sc)*ol;f=[tuple(p.vertices) for p in k.data.polygons];bpy.data.objects.remove(k);R=np.random.default_rng(sd);V=[];F=[]
    for i,p in enumerate(P):
        q=Vector(R.normal(size=3)).normalized().to_track_quat('Z','Y').to_matrix();V+=(v@np.array(q).T+np.asarray(p)).tolist();b=i*len(v);F+=[(a+b,c+b,d+b) for a,c,d in f]
    return mesh(V,F,m,sm=True)
bpy.data.objects.remove(_s);taneler(_p,.027,ALICK,sd=1);etiket('ALIC')
# --- dergâh: taş yapı, kemerli kapı, kubbe, avlu duvarı
KESME=mat('kesme',(.50,.41,.30),.88,var=.22,vs=1.1,bump=.5,bs=5)
def tasduvar():
    m=bpy.data.materials.new('tasduvar');n=nm(m);N=n.nodes.new;L=n.links.new;p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.9;tc=N('ShaderNodeTexCoord');sx=N('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sx.inputs[0]);ad=N('ShaderNodeMath');L(sx.outputs[0],ad.inputs[0]);L(sx.outputs[1],ad.inputs[1]);cx=N('ShaderNodeCombineXYZ');L(ad.outputs[0],cx.inputs[0]);L(sx.outputs[2],cx.inputs[1])
    k=N('ShaderNodeTexBrick');k.inputs['Scale'].default_value=1.;k.inputs['Brick Width'].default_value=.46;k.inputs['Row Height'].default_value=.21;k.inputs['Mortar Size'].default_value=.008;k.inputs['Color1'].default_value=(.47,.375,.265,1);k.inputs['Color2'].default_value=(.36,.28,.195,1);k.inputs['Mortar'].default_value=(.16,.12,.085,1);L(cx.outputs[0],k.inputs['Vector'])
    t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.4;t.inputs['Detail'].default_value=7;L(tc.outputs['Object'],t.inputs['Vector']);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='OVERLAY';mx.inputs[0].default_value=.6;L(k.outputs[0],mx.inputs[6]);L(t.outputs[0],mx.inputs[7]);L(mx.outputs[2],p.inputs['Base Color'])
    b=N('ShaderNodeBump');b.invert=True;b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=.03;L(k.outputs[1],b.inputs['Height']);t2=N('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=12;L(tc.outputs['Object'],t2.inputs['Vector']);b2=N('ShaderNodeBump');b2.inputs['Strength'].default_value=.4;b2.inputs['Distance'].default_value=.03;L(t2.outputs[0],b2.inputs['Height']);L(b.outputs[0],b2.inputs['Normal']);L(b2.outputs[0],p.inputs['Normal']);fog(n,p.outputs[0]);return m
TD=tasduvar();KURSUN=mat('kursun',(.20,.21,.215),.6,.2,var=.25,vs=2,bump=.2)
def kemer(x,y,w,h,m,d=.1,z=0,al=.5):
    """sivri kemerli levha, -Y'ye bakar."""
    n=12;p=[(-w/2,0),(w/2,0)]
    for i in range(n+1):a=i/n;p.append((w/2*(1-a**1.7),h-w*al*(1-a)**1.0*1.0 if 0 else h-w*al*(1-math.sin(a*pi/2))))
    p+=[(-q[0],q[1]) for q in p[2:-1][::-1]];k=len(p);return mesh([(x+a,y,z+b) for a,b in p]+[(x+a,y+d,z+b) for a,b in p],[tuple(range(k))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)],m)
DY=27.;box((0,DY+4,2.1),(13,8,4.2),TD,None,.06);box((0,DY-.2,2.7),(4.0,.9,5.4),TD,None,.05);box((0,DY+4,4.28),(13.4,8.4,.22),KESME,None,.05);box((0,DY-.2,5.48),(4.3,1.15,.2),KESME,None,.04)
kemer(0,DY-.70,2.7,4.0,KESME,.1);kemer(0,DY-.74,2.15,3.55,KARANLIK,.06);KAPI=[]
for s in(-1,1):
    e=emp(None,(s*.98,DY-.80,0));KAPI.append((e,s));box((-s*.49,0,1.35),(.97,.09,2.7),AHSAP,e,.02)
    for z in(.35,1.35,2.35):box((-s*.49,-.055,z),(.93,.03,.09),IRON,e,0)
    for i in range(3):box((-s*(.2+i*.3),-.05,1.35),(.02,.02,2.6),KARANLIK,e,0)
    sph((-s*.86,-.08,1.3),.05,IRON,e)
kemer(0,DY-.78,2.0,.85,AHSAP,.04,2.68,.35)
cyl((0,DY+4.5,4.9),2.7,1.3,TD,n=8);lathe([(2.75,0),(2.7,.5),(2.45,1.15),(1.95,1.8),(1.2,2.3),(.5,2.52),(0,2.58)],KURSUN,None,48,loc=(0,DY+4.5,5.5));cyl((0,DY+4.5,8.35),.04,.7,BRASS,n=10)
for x in(-4.5,4.5):kemer(x,DY-.06,1.0,1.7,KESME,.05,1.5);kemer(x,DY-.1,.72,1.42,KARANLIK,.04,1.6)
for s in(-1,1):
    box((s*8.6,DY-6.0,1.1),(.55,17,2.2),TASD,None,.12);box((s*8.6,DY-6.0,2.28),(.75,17.1,.16),KESME,None,.04)
box((0,DY-6.5,-.02),(16.6,12,.10),mat('avlutas',(.40,.32,.23),.9,var=.25,vs=1.2,bump=.9,bs=3.2),None,.02)
# dut ağacı ve su
dal((-5.4,DY-5.,0),(-5.3,DY-5.,1.9),.24,.17);_u=[];R=random.Random(8)
for i in range(10):
    a=i*.63;b=(-5.3+math.cos(a)*R.uniform(1,2.0),DY-5+math.sin(a)*R.uniform(1,1.9),R.uniform(2.9,4.5));dal((-5.3,DY-5.,1.8),b,.10,.04);_u.append(b);_u+=[tuple(q+R.uniform(-.7,.7) for q in b) for _ in range(3)]
R_=np.random.default_rng(9);yaprakli(np.asarray(_u)[R_.integers(0,len(_u),16000)]+R_.normal(0,.36,(16000,3)),ALICM,10,(.04,.08))
box((5.9,DY-3.8,.35),(1.9,1.1,.7),KESME,None,.05);box((5.9,DY-3.8,.68),(1.6,.8,.06),mat('su2',(.03,.07,.07),.05),None,0);box((5.9,DY-3.1,1.0),(1.9,.35,2.0),TD,None,.04);kemer(5.9,DY-3.3,1.0,1.4,KARANLIK,.04,.5)
for i,(x,y,h) in enumerate(((-11,30,11),(-12.5,33,12.5),(11.2,31,12),(12.8,34,11),(11.6,37,13))):kavak(x,y,h,80+i)
etiket('DERGAH')
# --- oda (içeri)
KILIM=[seritli('k1',(.16,.022,.018),(.05,.025,.03),1.3,'Y'),seritli('k2',(.30,.13,.03),(.12,.02,.02),3.2,'Y')]
OY=0.;box((0,6.2,2.2),(9,.4,4.4),TD,None,.02)
for s in(-1,1):box((s*3.9,1.8,2.2),(.4,9.2,4.4),TD,None,.02)
box((0,1.8,-.05),(8.4,9.4,.1),mat('odat',(.25,.18,.12),.9,bump=.5),None,0);box((0,1.8,4.3),(8.4,9.4,.2),AHSAP,None,0)
for i in range(8):box((0,-2.4+i*1.15,4.1),(8,.18,.24),AHSAP,None,.02)
kemer(-1.95,5.97,1.15,2.3,KESME,.05,1.15);kemer(1.95,5.97,1.15,2.3,KESME,.05,1.15);PENC=emi('pencere',(1,.72,.40),5.);kemer(1.95,5.93,.85,2.0,PENC,.03,1.3);kemer(-1.95,5.93,.85,2.0,KARANLIK,.03,1.3)
for x in(1.95,):
    for i in(-1,0,1):box((x+i*.21,5.90,2.1),(.03,.03,1.7),AHSAP,None,0)
    for z in(1.75,2.2,2.65):box((x,5.90,z),(.85,.03,.03),AHSAP,None,0)
box((0,3.4,.02),(4.6,3.0,.03),KILIM[0],None,0);box((0,.6,.02),(3.0,2.0,.03),KILIM[1],None,0);lathe([(.95,0),(.92,.05),(.7,.075),(0,.08)],mat('post2',(.62,.55,.44),1,var=.2,vs=9,bump=1,bs=40),None,40,lambda a,z,t:.09*math.sin(5*a)+.05*math.sin(9*a),loc=(0,4.4,.04),sq=(1,.8))
for x in(-3.2,3.2):box((x,3.4,.18),(.75,3.6,.36),KILIM[1],None,.08)
ODAI=light('AREA',(1.95,5.6,2.4),170,(1,.70,.40));ODAI.data.size=1.4;ODAI.rotation_euler=(math.radians(-62),0,0);ODAI2=light('AREA',(-1.5,-1.4,3.7),75,(1,.80,.60));ODAI2.data.size=2.5;ODAI2.rotation_euler=(math.radians(35),0,math.radians(-15));etiket('ODA')
# --- mum
MUMM=mat('mumm',(.72,.62,.44),.5);ALEVM=emi('alevm',(1,.58,.18),16);MUM=emp(None,(0,0,0));cyl((0,0,.09),.024,.18,MUMM,par=MUM);cyl((0,0,.0),.075,.02,BRASS,par=MUM,r2=.06);MUMA=lathe([(.0,0),(.010,.012),(.012,.03),(.006,.052),(0,.07)],ALEVM,MUM,12,loc=(0,0,.185));MUMI=light('POINT',(0,0,.26),9,(1,.58,.24),.03,MUM);etiket('MUM')
def mum(t,loc,g=1.):
    for o in YERLER['MUM']:o.hide_render=False
    MUM.location=loc;MUMA.scale=(1,1,1+.14*math.sin(9*t)+.08*math.sin(17*t));MUMA.rotation_euler=(.07*math.sin(5*t),.08*math.sin(6.3*t),0);MUMI.data.energy=9*g*(1+.10*math.sin(11*t)+.06*math.sin(23*t))
# --- eski kitap, rahle
def sayfa():
    m=bpy.data.materials.new('sayfa');n=nm(m);N=n.nodes.new;L=n.links.new;p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.9;tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(130,26,1);L(tc.outputs['Object'],mp.inputs[0]);t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.;t.inputs['Detail'].default_value=3;t.inputs['Distortion'].default_value=1.2;L(mp.outputs[0],t.inputs['Vector']);sx=N('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sx.inputs[0])
    w=N('ShaderNodeMath');w.operation='SINE';mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=330;L(sx.outputs[1],mu.inputs[0]);L(mu.outputs[0],w.inputs[0]);a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.16;L(w.outputs[0],a.inputs[0]);L(t.outputs[0],a.inputs[2])
    k=N('ShaderNodeMapRange');k.inputs[1].default_value=.60;k.inputs[2].default_value=.64;L(a.outputs[0],k.inputs[0]);ab=N('ShaderNodeMath');ab.operation='ABSOLUTE';L(sx.outputs[0],ab.inputs[0]);s1=N('ShaderNodeMath');s1.operation='GREATER_THAN';s1.inputs[1].default_value=.028;L(ab.outputs[0],s1.inputs[0]);s2=N('ShaderNodeMath');s2.operation='LESS_THAN';s2.inputs[1].default_value=.178;L(ab.outputs[0],s2.inputs[0]);ay=N('ShaderNodeMath');ay.operation='ABSOLUTE';L(sx.outputs[1],ay.inputs[0]);s3=N('ShaderNodeMath');s3.operation='LESS_THAN';s3.inputs[1].default_value=.125;L(ay.outputs[0],s3.inputs[0]);f=k.outputs[0]
    for s in(s1,s2,s3):q=N('ShaderNodeMath');q.operation='MULTIPLY';L(f,q.inputs[0]);L(s.outputs[0],q.inputs[1]);f=q.outputs[0]
    t2=N('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=9;L(tc.outputs['Object'],t2.inputs['Vector']);r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.42,.29,.15,1);r.color_ramp.elements[1].color=(.66,.53,.34,1);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.62;L(t2.outputs[0],r.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(f,mx.inputs[0]);L(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.045,.025,.015,1);L(mx.outputs[2],p.inputs['Base Color']);fog(n,p.outputs[0]);return m
KTP=emp(None,(0,0,0));SAY=sayfa();_v=[];_f=[]
for j in(0,1):
    for i in range(41):
        x=-.205+.41*i/40;a=abs(x)/.205;_v.append((x,-.145+.29*j,.045*(math.sin(min(1,a*1.6)*pi/2)*(1-.45*a))+.012))
for i in range(40):_f.append((i,i+1,42+i,41+i))
mesh(_v,_f,SAY,KTP,True)
for s in(-1,1):box((s*.105,0,.006),(.21,.30,.03),mat('kenar',(.50,.37,.20),.9,var=.4,vs=60,stretch=(.01,.01,1)),KTP,.004);box((s*.112,0,-.014),(.226,.318,.012),mat('cilt',(.10,.03,.015),.5,bump=.4),KTP,.004)
for s in(-1,1):box((0,s*.02,-.17),(.34,.03,.40),AHSAP,KTP,.01,(s*.42+pi/2*0,0,0))
_v=[];_f=[];SY=mesh([(.205*i/12,-.143+.286*j,0) for j in(0,1) for i in range(13)],[(i,i+1,14+i,13+i) for i in range(12)],SAY,KTP,True);etiket('KITAP')
def cevir(g):
    """tek yaprağı sağdan sola çevirir (g 0-1)."""
    for j in(0,1):
        for i in range(13):
            r=.203*i/12;a=.12+(pi-.24)*g+.7*math.sin(pi*g)*(i/12)*(1 if g<.5 else -.3);SY.data.vertices[j*13+i].co=(r*math.cos(a),-.143+.286*j,.05+max(0,r*math.sin(a)))
    SY.data.update()
# --- buğday: çuval, dökülen taneler
BUG=mat('bugday',(.52,.31,.09),.45,var=.3,vs=40);CVM=mat('cuval2',(.36,.27,.16),.95,var=.2,vs=5,bump=.35,bs=90);IPM=mat('ip',(.22,.15,.08),.95)
def cuval(par,loc,s=1.,rot=(0,0,0),dolu=1.):
    e=emp(par,loc);e.rotation_euler=rot;e.scale=(s,s,s);lathe([(.0,-.02),(.17,0),(.235,.08),(.255,.22),(.235*dolu+.02,.40),(.17*dolu+.03,.52),(.07,.59),(.055,.62),(.10,.68),(.08,.70),(0,.68)],CVM,e,48,lambda a,z,t:.035*math.sin(5*a+z*7)+(.10*math.sin(11*a) if t>.55 else 0));tor((0,0,.615),.062,.014,IPM,'z',e);return e
BY_=emp(None,(0,0,0));cuval(BY_,(0,.34,.02),1.15);cuval(BY_,(-.62,.55,.0),1.0);R_=np.random.default_rng(12);_a=R_.uniform(0,6.28,2600);_r=.40*np.sqrt(R_.random(2600));_p=np.stack([_r*np.cos(_a),-.28+_r*np.sin(_a)*.85,.20*(1-(_r/.40))**1.15+R_.uniform(0,.012,2600)],1);_y=taneler(_p,.0115,BUG,(.55,.55,1.05),3);_y.parent=BY_;_c=lathe([(.41,-.01),(.2,.095),(0,.19)],BUG,BY_,32);_c.location=(0,-.28,0);DOK=[]
_t1=taneler([(0,0,0)],.0115,BUG,(.55,.55,1.05),1);_t1.parent=BY_;DOK.append(_t1)
for i in range(89):k=bpy.data.objects.new('d',_t1.data);C.objects.link(k);k.parent=BY_;DOK.append(k)
etiket('BUGDAY')
def dokul(t,loc):
    for o in YERLER['BUGDAY']:o.hide_render=False
    BY_.location=loc
    for i,o in enumerate(DOK):
        g=(t/.42+i/len(DOK))%1;T=g*.42;R=random.Random(i*7);o.location=(R.uniform(-.014,.014)*(1+2*g),.075-.85*T+R.uniform(-.012,.012),.60-.35*T-4.9*T*T*.42+R.uniform(-.02,.02));o.location.z=max(.19,o.location.z);o.rotation_euler=(t*9+i,i,t*7)
# --- boş ambar sandığı ve kâse
for a,b,p,q in((0,-.42,1.7,.07),(0,.42,1.7,.07),(-.82,0,.07,.8),(.82,0,.07,.8)):box((a,4+b,.42),(p,q,.80),AHSAP,None,.01)
box((0,4,.06),(1.62,.80,.06),AHSAP,None,0);R_=np.random.default_rng(2);taneler(np.stack([R_.normal(.35,.16,46),4+R_.normal(-.1,.12,46),np.full(46,.102)],1),.012,BUG,(.55,.55,1.05),2)
for x,z,b in((-1.5,.0,0),(1.62,.0,0)):lathe([(.05,0),(.2,.05),(.30,.3),(.27,.55),(.15,.72),(.18,.80)],COMLEK,None,32,loc=(x,4.2,z))
etiket('AMBAR');KASE=emp(None,(0,0,0));lathe([(.0,0),(.07,.0),(.13,.045),(.175,.11),(.165,.115),(.12,.055),(0,.02)],AHSAP,KASE,40);_a=R_.uniform(0,6.28,170);_r=.145*np.sqrt(R_.random(170));_o=taneler(np.stack([_r*np.cos(_a),_r*np.sin(_a),.085+.07*(1-_r/.145)+R_.uniform(0,.015,170)],1),.019,ALICK,sd=9);_o.parent=KASE;etiket('KASE')
for o in S.objects:
    if 'g' not in o:o['g']='DIS'
for g in('BOZ','OT','OT1','KOY','TARLA','ALIC','DERGAH','ODA','MUM','KITAP','BUGDAY','AMBAR','KASE'):
    l=[o for o in S.objects if o.get('g')==g and o.type=='MESH' and o.modifiers and o.parent is None]
    for o in l:bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH')
bpy.context.view_layer.update();join(None,[o for o in S.objects if o.type=='MESH' and o.parent is None and o.get('g') in('KOY','ALIC','DERGAH','ODA') and o.data.materials and o.data.materials[0].name.split('.')[0] in('ahsap','tasd','govde2','kerpic2','dam','karanlik','kavak')])
for o in S.objects:
    g=o.get('g')
    if g in('BOZ','OT','OT1','KOY','TARLA','ALIC','DERGAH','ODA','MUM','KITAP','BUGDAY','AMBAR','KASE') and o not in YERLER.get(g,[]):YERLER.setdefault(g,[]).append(o)
YERLER.pop('DIS',None)
# --- öküz
class Okuz(Hayvan):
    def __init__(k,renk=(.30,.17,.085),seed=0):
        k.tur='okuz';R=k.R=emp(None,(0,0,0));k.s=seed;m=mat('okuzp',renk,.85,var=.28,vs=2.2,bump=.35,bs=45);G=k.G=emp(R,(0,0,0));t=[]
        def e(c,r):t.append(sph(c,1,m,None,r))
        e((0,-.02,1.02),(.34,.78,.37));e((0,.52,1.10),(.29,.36,.40));e((0,-.58,1.08),(.31,.32,.34));e((0,.42,1.36),(.13,.30,.15));e((0,-.05,.86),(.30,.55,.30))
        for y,z,r in((.80,1.16,.27),(.98,1.20,.22),(1.12,1.23,.19)):e((0,y,z),(r*.70,r*1.0,r*1.15))
        e((0,.86,.90),(.07,.30,.24));e((0,1.27,1.23),(.145,.17,.165));e((0,1.43,1.12),(.105,.17,.12));e((0,1.55,1.05),(.098,.09,.085))
        bpy.ops.object.select_all(action='DESELECT')
        for o in t:o.select_set(True)
        bpy.context.view_layer.objects.active=t[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();b=bpy.context.object;q=b.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.035;q.use_smooth_shade=True;q=b.modifiers.new('s','SMOOTH');q.iterations=8;q.factor=.6;bpy.ops.object.convert(target='MESH');b.parent=G
        for p in b.data.polygons:p.use_smooth=True
        bo=mat('boynuz',(.42,.35,.24),.4,var=.4,vs=3);bu=mat('burun',(.06,.035,.03),.35)
        sph((0,1.60,1.055),.075,bu,G,(1.05,.55,.8))
        for s in(-1,1):
            P=[(s*.09,1.22,1.36),(s*.21,1.22,1.42),(s*.31,1.26,1.50),(s*.35,1.31,1.61),(s*.33,1.34,1.71)]
            for i in range(4):dal(P[i],P[i+1],.038-.008*i,.030-.008*i,bo).parent=G;sph(P[i],.038-.008*i,bo,G)
            o=sph((s*.23,1.17,1.27),.07,m,G,(1.7,.5,.75));o.rotation_euler=(0,s*.35,0);sph((s*.127,1.36,1.24),.022,BLACK,G);sph((s*.05,1.645,1.07),.015,BLACK,G)
        k.kuy=emp(G,(0,-.86,1.28));cyl((0,-.03,-.36),.022,.74,m,par=k.kuy,r2=.035);sph((0,-.03,-.80),.055,bu,k.kuy,(1,1,2.2));k.B=[];L1,L2=.46,.46
        for s,y in((-1,.50),(1,.50),(-1,-.56),(1,-.56)):
            h=emp(G,(s*.17,y,.94));limb(h,.072,.125,L1,m);z=emp(h,(0,0,-L1));limb(z,.052,.066,L2,m);cyl((0,.015,-L2-.0),.082,.10,bu,par=z,r2=.062);k.B.append((h,z,s,y>0))
        k.palan=[];k.yuk={'alic':[],'bugday':[]};mh=seritli('palan',(.30,.05,.03),(.40,.30,.16),4,'Y');o=sph((0,-.08,1.13),1,mh,G,(.375,.42,.30));k.palan.append(o)
        for s in(-1,1):
            c=cuval(G,(s*.47,-.10,.88),1.02,(0,s*.10,0));k.yuk['bugday']+=alt(c);e_=emp(G,(s*.47,-.08,.92));sp=mat('sepet',(.24,.145,.07),.9,var=.4,vs=18,bump=1,bs=30,stretch=(1,1,3));lathe([(.0,0),(.17,.0),(.215,.18),(.235,.33),(.215,.335),(.19,.2),(.0,.18)],sp,e_,40,lambda a,z,t:.02*math.sin(20*a))
            R_=np.random.default_rng(3+s);a=R_.uniform(0,6.28,230);r=.20*np.sqrt(R_.random(230));tn=taneler(np.stack([r*np.cos(a),r*np.sin(a),.30+.09*(1-r/.2)+R_.uniform(0,.02,230)],1),.021,ALICK,sd=5);tn.parent=e_;k.yuk['alic']+=alt(e_)
        k.goster='alic';k.hep=alt(R);k.gizle()
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
        for a,l in k.yuk.items():
            for o in l:o.hide_render=h or a!=k.goster
# --- Anadolu insanı
def parmakli(k,kollar,o=1.):
    """yuvarlak eli avuç ve parmaklarla değiştirir."""
    for a,e,s in kollar:
        for c in [c for c in e.children if c.type=='MESH' and c.data.materials[0].name.startswith('skin')]:
            if c in k.hep:k.hep.remove(c)
            z=c.location.z;bpy.data.objects.remove(c);n=[sph((0,0,z-.012*o),.040*o,SKIN,e,(.95,.48,1.15))]
            for i in range(4):
                x=(i-1.5)*.0185*o;L=(.052,.062,.058,.045)[i if s>0 else 3-i]*o;P=[(x,.0,z-.040*o),(x*1.08,.008*o,z-.040*o-L*.6),(x*1.05,.024*o,z-.040*o-L*1.08)]
                for q in(0,1):d=dal(P[q],P[q+1],.0098*o,.0088*o,SKIN);d.parent=e;n.append(d)
                n+=[sph(P[1],.0096*o,SKIN,e),sph(P[2],.0090*o,SKIN,e)]
            d=dal((-s*.030*o,.005,z-.005*o),(-s*.050*o,.026*o,z-.050*o),.0115*o,.0095*o,SKIN);d.parent=e;n.append(d);n.append(sph((-s*.050*o,.026*o,z-.050*o),.0098*o,SKIN,e));k.hep+=n
def sakalli(k,renk,uzun=1.):
    """kutu bıyık yerine iki yana inen bıyık, uzun sakal, göz kapağı."""
    H=k.H;m=mat('sakal3',renk,.95,var=.10 if sum(renk)>1 else .35,vs=22,bump=.7,bs=55,stretch=(1,1,.35));n=[]
    for c in list(H.children):
        if c.type=='MESH' and c.data.materials[0].name.split('.')[0] in('sk','sakal') and c.location.z<.10 and len(c.data.vertices)<60:
            if c in k.hep:k.hep.remove(c)
            bpy.data.objects.remove(c)
    for s in(-1,1):
        o=sph((s*.024,.106,.090),1,m,H,(.030,.013,.0115));o.rotation_euler=(0,s*.42,0);n.append(o)
        n.append(sph((s*.036,.0945,.1575),.0145,SKIN,H,(1.15,.75,.55)))
    n+=[sph((0,.078,.030),1,m,H,(.062,.045,.062)),sph((0,.090,-.030*uzun),1,m,H,(.042,.034,.070*uzun))];k.hep+=n
class Derv(Arap):
    """keçe külahlı derviş; otur() ile yere oturur."""
    def __init__(k,renk=(.42,.36,.27),kulah=(.50,.43,.32),sar=None,aba=None,sakal=(.05,.035,.025),boy=1.,seed=0,h=.24):
        Arap.__init__(k,renk,(.6,.5,.4),aba,sakal,boy=boy,seed=seed);km=mat('kulah',kulah,.95,var=.12,vs=8,bump=.3,bs=30)
        for o in [c for c in k.H.children if c.type=='MESH' and c.data.materials[0].name.startswith('sarik')]:
            if o in k.hep:k.hep.remove(o)
            bpy.data.objects.remove(o)
        ek=[lathe([(.118,.165),(.120,.21),(.112,.24+h*.3),(.092,.24+h*.7),(.05,.24+h),(0,.25+h)],km,k.H,40,loc=(0,-.012,0))]
        ek.append(sph((0,-.045,.12),.098,mat('sac2',sakal,.95),k.H,(1,.8,1.1)))
        if sar:
            sm_=mat('sar',sar,.95,var=.15,vs=9,bump=.5,bs=30);ek+=[tor((0,-.012,z),.113,.026,sm_,'z',k.H) for z in(.195,.23)]
        k.hep+=ek
        k.diz(renk);parmakli(k,k.kol,1.05);sakalli(k,sakal,1.25 if sum(sakal)>1 else .8);k.gizle()
    def diz(k,renk):
        m=mat('dizm',renk,.95,var=.18,vs=6,bump=.4,bs=22);k.dz=[sph((s*.20,.17,.61),1,m,k.E,(.24,.21,.11)) for s in(-1,1)]+[sph((0,.05,.60),1,m,k.E,(.30,.30,.12))];k.oturur=False
        for s,o in zip((-1,1),k.dz):o.rotation_euler=(0,0,-s*.5)
    def gizle(k,h=True):
        Arap.gizle(k,h)
        if hasattr(k,'dz'):[setattr(o,'hide_render',h or not k.oturur) for o in k.dz]
    def otur(k,x,y,rz,t,z=0.,**a):k.oturur=True;k.dur(x,y,rz,t,z=z-.50*k.h,ruzgar=0,**a)
class Koylu(Erkek):
    """Anadolu köylüsü: diz boyu entari, yelek, kuşak, şalvar, çarık, sarılı başlık. git() ile yürür."""
    def __init__(k,entari=(.40,.33,.23),yelek=(.13,.065,.035),salvar=(.16,.125,.09),bas=(.36,.28,.18),kusak=(.27,.045,.03),sakal=(.05,.028,.016),seed=0,olcek=1.24):
        Erkek.__init__(k,'postaci',seed,olcek);en=mat('entari',entari,.95,var=.2,vs=6,bump=.45,bs=36);sa=mat('salvar',salvar,.95,var=.2,vs=6,bump=.4,bs=30);ye=mat('yelek',yelek,.9,var=.3,vs=5,bump=.5,bs=30);ku=mat('kusak2',kusak,.9,var=.3,vs=8,bump=.5,bs=25);ba=mat('bas',bas,.95,var=.18,vs=9,bump=.5,bs=30);ck=mat('carik',(.10,.055,.03),.8,bump=.4);sk=mat('sakal',sakal,.95,var=.3,vs=30,bump=.6,bs=60)
        for o in list(k.hep):
            if o.type!='MESH':continue
            ad=o.data.materials[0].name.split('.')[0]
            if o.parent==k.H and ad!='skin':k.hep.remove(o);bpy.data.objects.remove(o);continue
            if ad in('ck','pn','black'):o.data.materials[0]={'ck':en,'pn':sa,'black':ck}[ad]
        H=k.H;N_=[];R=random.Random(seed);p1=R.random()*6
        N_.append(lathe([(.205,-.31),(.207,-.24),(.195,-.10),(.178,.03),(.168,.13)],en,k.G,72,lambda a,z,t:(1-t)*(.06*math.sin(9*a+p1)+.03*math.sin(5*a)),sq=(1,.80)))
        N_.append(lathe([(.172,.09),(.186,.11),(.186,.19),(.170,.21)],ku,k.G,40,lambda a,z,t:.02*math.sin(3*a+z*60),sq=(1,.74)))
        v=[];f=[]
        for j in range(9):
            t=j/8;z=.50-.36*t;rr=(.098+.09*min(1,t*5))
            for i in range(25):u=i/24*2-1;a=u*(pi-.42-.10*t);v.append((math.sin(a)*rr*1.03,-math.cos(a)*rr*.79,z))
        for j in range(8):
            for i in range(24):f.append((j*25+i,j*25+i+1,j*25+26+i,j*25+25+i))
        o=mesh(v,f,ye,k.G,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.016;q.offset=1;N_.append(o)
        for s in(-1,1):N_+=[sph((s*.036,.094,.15),.0115,BLACK,H),sph((s*.103,.0,.13),.026,SKIN,H,(.45,.8,1.2))];o=box((s*.037,.101,.174),(.044,.014,.011),sk,H,.003);o.rotation_euler=(0,s*.12,0);N_.append(o)
        N_+=[sph((0,.040,.062),.084,sk,H,(.98,.86,.92)),sph((0,.072,.022),.050,sk,H,(1,.8,1.1)),box((0,.108,.094),(.074,.022,.017),sk,H,.006),sph((0,-.025,.14),.106,sk,H,(.99,.94,.95))]
        N_+=[sph((0,-.008,.205),.108,ba,H,(1,1.05,.72)),tor((0,-.004,.200),.098,.027,ba,'z',H),tor((0,-.004,.225),.090,.025,ba,'z',H)];N_[-2].rotation_euler=(.10,.12,0);N_[-1].rotation_euler=(-.05,-.14,0)
        k.hep+=N_;k.gizle();k.h=1
        for o in N_:
            if o.modifiers:bpy.ops.object.select_all(action='DESELECT');o.hide_render=False;o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH')
        parmakli(k,k.AR,.90);sakalli(k,sakal,.45);k.gizle()
    def dur(k,x,y,rz,t,z=0.,**a):k.git(x,y,rz,0,0,z=z,t=t)
    def bas(k,x=0,z=0):k.H.rotation_euler=(x,0,z)
    def el(k,s=1):
        bpy.context.view_layer.update();e=[e for a,e,q in k.AR if q==s][0];return e.matrix_world@Vector((0,0,-.23))
IPO=mesh([(0,0,0)]*(13*4),[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(12) for j in range(4)],IPM);IPO['g']='DIS'
def ip(a,b,sark=.12):
    """iki nokta arasında sarkan ip."""
    IPO.hide_render=False;a,b=Vector(a),Vector(b)
    for i in range(13):
        q=i/12;p=a.lerp(b,q)-Vector((0,0,sark*4*q*(1-q)))
        for j,(u,w) in enumerate(((.009,0),(0,.009),(-.009,0),(0,-.009))):IPO.data.vertices[i*4+j].co=(p.x+u,p.y+u,p.z+w)
    IPO.data.update()
def agiz(o):bpy.context.view_layer.update();return o.G.matrix_world@Vector((0,1.52,1.02))
def kapi(g):
    for e,s in KAPI:e.rotation_euler=(0,0,s*1.45*g if 0 else -s*-1.45*g*1)
