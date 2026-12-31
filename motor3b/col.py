"""Çöl dünyası: kum tepeleri, vaha, panayır, eski Mekke, Kâbe, avlu. Yerler hep merkezde; YER ile biri açılır."""
PZ=0.;BOLUM=[]
def etiket(g):
    for o in S.objects:
        if 'g' not in o:o['g']=g
def zem(x,y):
    r=math.hypot(x,y);k=min(1,max(0,(r-34)/50));k=k*k*(3-2*k)
    d=(1-abs(noise.noise((x*.013+3,y*.009,1))))**3*11+noise.noise((x*.05,y*.04,4))*1.3
    return k*d+.05*noise.noise((x*.4,y*.4,2))-.02
def zg(x,y):
    """Kum ağının gerçek yüksekliği (tepelerde ağ, zem'den biraz alçak kalır)."""
    d=460/330;i,j=math.floor((x+230)/d),math.floor((y+230)/d);a,b=(x+230)/d-i,(y+230)/d-j;f=lambda p,q:zem(-230+p*d,-230+q*d)
    return (f(i,j)*(1-a)+f(i+1,j)*a)*(1-b)+(f(i,j+1)*(1-a)+f(i+1,j+1)*a)*b
KUM=mat('kum',(.60,.385,.205),.95,var=.10,vs=.5,bump=.35,bs=7,stretch=(1,2.6,1))
KAYA=mat('kaya',(.27,.175,.115),.95,var=.4,vs=.25,bump=1,bs=1.6)
TOPRAK=mat('toprak',(.46,.31,.18),.95,var=.18,vs=.8,bump=.5,bs=6)
KERPIC=[mat('kerpic',c,.95,var=.14,vs=1.1,bump=.5,bs=7) for c in((.52,.36,.215),(.60,.44,.28),(.45,.30,.18))]
AHSAP=mat('ahsap',(.17,.09,.045),.7,var=.4,vs=3,bump=.4,stretch=(1,1,5));KARANLIK=mat('karanlik',(.02,.013,.01),1)
YAPRAK=mat('yaprak',(.085,.15,.035),.7,var=.35,vs=2);GOVDE=mat('govde',(.20,.12,.065),.95,bump=1,bs=9,stretch=(1,1,3))
KECI=mat('keci',(.035,.026,.022),.95,var=.4,vs=4,bump=.4,stretch=(1,8,1));CUVAL=mat('cuval',(.42,.30,.16),.95,bump=.6,bs=40);COMLEK=mat('comlek',(.36,.15,.07),.7,var=.2)
def seritli(ad,a,b,s=5,yon='X'):
    m=bpy.data.materials.new(ad);n=nm(m);N=n.nodes.new;L=n.links.new;p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.9
    tc=N('ShaderNodeTexCoord');w=N('ShaderNodeTexWave');w.inputs['Scale'].default_value=s;w.bands_direction=yon;w.inputs['Distortion'].default_value=.4;L(tc.outputs['Object'],w.inputs[0]);r=N('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT'
    r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);r.color_ramp.elements[1].position=.5;L(w.outputs[0],r.inputs[0]);L(r.outputs[0],p.inputs['Base Color']);fog(n,p.outputs[0]);return m
TENTE=[seritli('t1',(.42,.045,.03),(.62,.50,.34),1.0),seritli('t2',(.06,.13,.20),(.60,.50,.36),1.2),seritli('t3',(.50,.25,.05),(.58,.47,.32),.9),seritli('t4',(.13,.17,.07),(.60,.50,.35),1.1)]
HALI=[seritli('h1',(.30,.02,.02),(.10,.02,.05),3.5),seritli('h2',(.04,.07,.16),(.42,.28,.12),4)]
_v=grid(-230,230,-230,230,330,330,zem,KUM);etiket('H')
# uzak kaya dağlar (Mekke)
def dag(x,y):
    r=math.hypot(x,y);k=min(1,max(0,(r-62)/45));return -3+k*(13+15*(1-abs(noise.noise((x*.021,y*.021,9))))**2+5*noise.noise((x*.07,y*.07,3))+2*noise.noise((x*.2,y*.2,3)))
grid(-190,190,-190,190,190,190,dag,KAYA);etiket('DAG')
def palmiye(x,y,h=5.5,s=0,z=None):
    R=random.Random(s);z=zem(x,y) if z is None else z;ex,ey=R.uniform(-.7,.7),R.uniform(-.7,.7);v=[];f=[];n=10;K=12
    for k in range(K+1):
        t=k/K;r=(.20-.08*t)*(1+.12*(k%2))
        for i in range(n):
            a=2*math.pi*i/n;v.append((x+ex*t*t+r*math.cos(a),y+ey*t*t+r*math.sin(a),z-.1+h*t))
    for k in range(K):
        for i in range(n):f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    mesh(v,f,GOVDE,sm=True);v=[];f=[];cx,cy,cz=x+ex,y+ey,z+h-.1
    for d in range(17):
        a=d*2.4+R.random()*.4;L=R.uniform(2.0,2.7);yk=R.uniform(.1,1.1)*(1 if d%3 else -.2);ca,sa=math.cos(a),math.sin(a);M=13
        def p(t):return (cx+ca*L*t,cy+sa*L*t,cz+yk*math.sin(t*2.2)*.9-1.5*t*t)
        for m in range(M):
            t=(m+.6)/M;o=p(t);w=.50*math.sin(math.pi*min(1,t*.9+.12))+.06;q=p(min(1.05,t+.16))
            for sg in(-1,1):
                b=len(v);nx,ny=-sa*sg,ca*sg;v+=[o,(o[0]+(p(min(1,t+.055))[0]-o[0]),o[1]+(p(min(1,t+.055))[1]-o[1]),p(min(1,t+.055))[2]),(q[0]+nx*w,q[1]+ny*w,q[2]-.16)];f.append((b,b+1,b+2))
    mesh(v,f,YAPRAK)
    for i in range(3):sph((cx+.2*math.cos(i*2),cy+.2*math.sin(i*2),cz-.25),.13,mat('hurma',(.22,.07,.02),.6),None,(1,1,1.6))
def bez(x,y,z,w,l,m,sark=.35,rz=0,egim=0):
    n=14;v=[];f=[];c,s=math.cos(rz),math.sin(rz)
    for j in range(n+1):
        for i in range(n+1):
            a,b=i/n-.5,j/n-.5;X,Y=a*w,b*l;v.append((x+X*c-Y*s,y+X*s+Y*c,z-sark*(1-4*a*a)*(1-4*b*b)*.9+egim*a+.03*math.sin(9*a+3*b)))
    for j in range(n):
        for i in range(n):f.append((j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i))
    o=mesh(v,f,m,sm=True);return o
def cadir(x,y,rz,w=6,l=4,h=2.2,m=None):
    n=24;v=[];f=[];c,s=math.cos(rz),math.sin(rz);z=zem(x,y)
    for j in range(n+1):
        for i in range(n+1):
            a,b=i/n*2-1,j/n*2-1;tepe=max(math.exp(-((a-q)*3.2)**2) for q in(-.55,0,.55));H=.55+(h-.55)*(1-abs(b))**.8*(.72+.28*tepe)*(1-.35*abs(a)**4);X,Y=a*w/2,b*l/2;v.append((x+X*c-Y*s,y+X*s+Y*c,z+H))
    for j in range(n):
        for i in range(n):f.append((j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i))
    mesh(v,f,m or KECI,sm=True)
    def d(X,Y,r=.04,H=h):cyl((x+X*c-Y*s,y+X*s+Y*c,z+H/2),r,H,AHSAP,n=8)
    for X in(-.55,0,.55):d(X*w/2,0,.045,h-.05)
    for X in(-.95,-.5,0,.5,.95):
        for Y in(-.97,.97):d(X*w/2,Y*l/2,.03,.62)
    box((x+l*.45*-s*1,y+l*.45*c,z+.32),(w*.92,.05,.6),m or KECI,None,0,(0,0,rz))
# --- vaha
for i,(x,y,h) in enumerate(((-5.2,6,5.8),(-6.6,8,6.6),(5.8,11,6.2),(7.2,9.2,5.2),(-4.2,17,6.4),(4.4,20,5.6),(9,17,6.8),(-9,14,5.4),(0.5,27,6.1),(-7,24,6.6),(8,26,6))):palmiye(x,y,h,i)
cadir(-3.4,22.5,.25,6.5,4);cadir(4.6,24.5,-.3,6,4);cadir(-10,20,.6,6,4);cadir(1,33,.1,7,4)
_su=mat('su',(.03,.09,.09),.06,.0);cyl((2.6,15.5,.02),2.6,.05,_su,n=48).scale=(1.2,.8,1)
for i in range(26):
    a=i*.2417;sph((2.6+3.25*math.cos(a*1.04),15.5+2.2*math.sin(a*1.04),.03),.13+.09*(i*7%5)/5,KAYA,None,(1.2,1,.7))
etiket('VAHA')
# --- panayir
def tezgah(x,y,k,yon):
    w,l=3.0,3.3
    for X in(-1,1):
        for Y in(-1,1):cyl((x+X*w/2,y+Y*l/2,1.35+(.12 if X*yon>0 else -.12)),.04,2.7+(.24 if X*yon>0 else -.24),AHSAP,n=8)
    bez(x,y,2.72,w+.3,l+.3,TENTE[k%4],.38,0,.24*yon);box((x,y,.38),(1.5,2.7,.76),AHSAP,None,.02);R=random.Random(k*7+3)
    if k%3==0:
        for i in range(5):lathe([(.05,0),(.13,.05),(.17,.16),(.15,.28),(.07,.36),(.08,.42)],COMLEK,None,20,loc=(x+R.uniform(-.5,.5),y-1.1+i*.52,.76))
    elif k%3==1:
        for i in range(4):cyl((x+R.uniform(-.2,.2),y-1+i*.6,.90),.13,1.2,HALI[i%2],'x',n=18)
    else:
        for i in range(4):sph((x+R.uniform(-.35,.35),y-1+i*.65,.93),.26,CUVAL,None,(1,1,.85));sph((x+R.uniform(-.35,.35),y-1+i*.65,1.10),.17,mat('bahar',((.55,.22,.02),(.38,.05,.02),(.42,.36,.06),(.16,.09,.03))[i],.9),None,(1,1,.4))
    for i in range(2):sph((x-yon*1.25,y-.8+i*1.4,.27),.33,CUVAL,None,(1,1,.95))
for i in range(6):tezgah(-4.7,1.5+i*4.4,i,1);tezgah(4.7,2.6+i*4.4,i+2,-1)
box((0,13.6,.28),(3.0,2.2,.56),AHSAP,None,.03);cadir(0,31,0,8,5,2.8,TENTE[0]);cadir(-9,34,.2);cadir(9.5,33,-.2)
for i,(x,y) in enumerate(((-10,12),(10.5,16),(-11,25),(12,28))):palmiye(x,y,6+i*.3,40+i)
etiket('PANAYIR')
# --- Mekke evleri
def ev(x,y,w,l,h,k,yon):
    m=KERPIC[k%3];box((x,y,h/2),(w,l,h),m,None,.12);R=random.Random(k)
    for a,b,p,q in((0,-l/2+.1,w,.22),(0,l/2-.1,w,.22),(-w/2+.1,0,.22,l),(w/2-.1,0,.22,l)):box((x+a,y+b,h+.22),(p,q,.5),m,None,.07)
    fx=x+yon*w/2
    for i in range(int(l/.7)):cyl((fx+yon*.12,y-l/2+.45+i*.7,h-.35),.055,.45,AHSAP,'x',n=8)
    box((fx,y-l*.2,1.05),(.10,1.15,2.1),AHSAP,None,.02);box((fx,y-l*.2,2.2),(.24,1.5,.16),AHSAP,None,.02)
    for Y,Z in((l*.18,1.9),(l*.34,1.9),(-l*.2,3.2),(l*.2,3.4)):
        if Z<h-.7:box((fx+yon*.01,y+Y,Z),(.06,.45,.62),KARANLIK,None,0);box((fx+yon*.04,y+Y,Z-.36),(.14,.62,.08),m,None,.02)
yy_=0
for i in range(8):
    R=random.Random(i);ev(-5.6-R.random()*.7,1.5+i*6.1,5,5.7,R.choice((3.6,4.6,5.4)),i,1);ev(5.6+R.random()*.7,3.2+i*6.1,5,5.7,R.choice((3.4,4.4,5.6)),i+3,-1)
palmiye(-2.4,17,6,60,0);palmiye(2.3,33,6.5,61,0);box((0,24,-.03),(6.6,60,.06),TOPRAK,None,0)
for i in range(3):lathe([(.05,0),(.19,.08),(.25,.26),(.20,.46),(.09,.58),(.11,.66)],COMLEK,None,24,loc=(-2.75,4.6+i*.62,0))
etiket('MEKKE')
# --- Kâbe meydanı (dönemindeki gibi alçak, kumaş örtülü)
ORTU=mat('ortu',(.055,.032,.022),.95,var=.45,vs=2.2,bump=.6,bs=5,stretch=(4,4,.25));TAS=mat('tas',(.38,.29,.20),.9,var=.25,vs=1.5,bump=.8,bs=3)
def ortulu(x,y,w,l,h):
    v=[];f=[];n=160;M=16
    def cev(u):
        P=2*(w+l);d=u*P
        for a,b,c,e,L in((-w/2,-l/2,1,0,w),(w/2,-l/2,0,1,l),(w/2,l/2,-1,0,w),(-w/2,l/2,0,-1,l)):
            if d<=L+1e-6:return a+c*d,b+e*d,e,-c
            d-=L
        return -w/2,-l/2,0,-1
    for k in range(M+1):
        z=h-(h-.5)*k/M
        for i in range(n):
            X,Y,nx,ny=cev(i/n);d=(.03+.09*k/M)*math.sin(i*1.25+.6*math.sin(i*.23));v.append((x+X+nx*d,y+Y+ny*d,z+(.12*math.sin(i*.6) if k==M else 0)))
    for k in range(M):
        for i in range(n):f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    f.append(tuple(range(n)));mesh(v,f,ORTU,sm=False);box((x,y,.3),(w+.25,l+.25,.6),TAS,None,.05)
ortulu(0,24,7.2,8.2,6.6);box((1.9,19.8,3.0),(1.4,.12,2.2),mat('kapi',(.25,.15,.06),.6),None,.03);box((0,16,-.03),(60,70,.06),TOPRAK,None,0)
for i in range(15):
    a=math.radians(-12+i*14.5);r=25+(i%3)*2.2;x,y=r*math.cos(a),20+r*math.sin(a)*.9;R=random.Random(i+20)
    if y>4:
        h=R.choice((3.4,4.4,5.4));box((x,y,h/2),(5.6,5.2,h),KERPIC[i%3],None,.12,(0,0,a));box((x-2.9*math.cos(a),y-2.9*math.sin(a),1.0),(.3,1.1,2.0),KARANLIK,None,0,(0,0,a));box((x-2.9*math.cos(a)+1.3*math.sin(a),y-2.9*math.sin(a)-1.3*math.cos(a),h-1.2),(.3,.5,.6),KARANLIK,None,0,(0,0,a))
etiket('KABE')
# --- avlu
for a,b,p,q,h in((-5,8,.5,17,3.2),(5,8,.5,17,3.2),(0,15.6,10.4,.5,3.4)):box((a,b,h/2),(p,q,h),KERPIC[1],None,.1)
box((0,8,-.02),(10,18,.06),TOPRAK,None,0);ev(-2.7,17.8,4.6,4.5,4.6,1,-1);box((1.8,15.3,1.1),(1.4,.12,2.2),AHSAP,None,.03);palmiye(3.4,11.6,5.6,71,0);palmiye(-3.9,13.2,4.8,72,0)
box((-.2,8.2,.02),(3.4,2.4,.03),HALI[0],None,0)
for x,y,s in((-3.9,8.6,1),(-3.6,9.3,.8),(3.9,8.8,.9)):lathe([(.05*s,0),(.19*s,.08),(.25*s,.26*s),(.20*s,.46*s),(.09*s,.58*s),(.11*s,.66*s)],COMLEK,None,24,loc=(x,y,0))
for x in(-2.4,.2,2.8):box((x,15.28,2.5),(.5,.1,.6),KARANLIK,None,0)
etiket('AVLU')
# --- ateş
ATS=[emi('ates1',(1,.26,.03),1.6),emi('ates2',(1,.46,.08),2.8)];ALEV=[]
for i in range(6):
    a=i*1.05;box((.3*math.cos(a),.3*math.sin(a),.07),(.55,.09,.09),AHSAP,None,.02,(0,.35,a))
for i in range(5):
    o=lathe([(.09,0),(.15,.10),(.14,.22),(.09,.38),(.04,.52),(.0,.60)],ATS[i%2],None,16);o.location=(.13*math.cos(i*1.3),.13*math.sin(i*1.3),.08);ALEV.append(o)
ALEV_I=light('POINT',(0,0,.7),260,(1,.45,.12),.25);etiket('ATES')
YILDIZ=emi('yildiz',(.8,.88,1),6);v=[];f=[];R=random.Random(5)
for i in range(1500):
    a,b=R.uniform(0,6.283),math.asin(R.uniform(.06,1));r=210;x,y,z=r*math.cos(b)*math.cos(a),r*math.cos(b)*math.sin(a),r*math.sin(b);s=R.uniform(.05,.26);b0=len(v)
    u=Vector((x,y,z)).normalized();p=u.orthogonal()*s;q=u.cross(p);v+=[tuple(Vector((x,y,z))+w) for w in(p,q,-p,-q)];f.append((b0,b0+1,b0+2,b0+3))
mesh(v,f,YILDIZ);etiket('YILDIZ')
# --- toz bulutu
def tozm(s):
    m=bpy.data.materials.new('toz');n=nm(m);N=n.nodes.new;K=n.links.new;o=N('ShaderNodeOutputMaterial');mx=N('ShaderNodeMixShader');tr=N('ShaderNodeBsdfTransparent');e=N('ShaderNodeEmission');e.inputs[0].default_value=(.52,.36,.22,1);TOZE.append(e)
    tc=N('ShaderNodeTexCoord');ln=N('ShaderNodeVectorMath');ln.operation='LENGTH';K(tc.outputs['Object'],ln.inputs[0]);t=N('ShaderNodeTexNoise');t.noise_dimensions='4D';t.inputs['W'].default_value=s*5.1;t.inputs['Scale'].default_value=1.6;t.inputs['Detail'].default_value=5;K(tc.outputs['Object'],t.inputs['Vector'])
    a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=1.3;K(t.outputs[0],a.inputs[0]);K(ln.outputs['Value'],a.inputs[2]);r=N('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP'
    for i,q in((1,.75),(2,1.5),(3,.42),(4,0)):r.inputs[i].default_value=q
    K(a.outputs[0],r.inputs[0]);oi=N('ShaderNodeObjectInfo');q=N('ShaderNodeMath');q.operation='MULTIPLY';K(r.outputs[0],q.inputs[0]);K(oi.outputs['Alpha'],q.inputs[1]);K(q.outputs[0],mx.inputs[0]);K(tr.outputs[0],mx.inputs[1]);K(e.outputs[0],mx.inputs[2]);K(mx.outputs[0],o.inputs[0]);return m
TOZE=[];TM=[tozm(i) for i in range(4)];TOZ=[]
for i in range(26):
    o=mesh([(-1.4,-1.4,0),(1.4,-1.4,0),(1.4,1.4,0),(-1.4,1.4,0)],[(0,1,2,3)],TM[i%4]);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;TOZ.append(o)
etiket('TOZ')
bpy.context.view_layer.update();join(None,[o for o in S.objects if o.type=='MESH' and o.get('g') in('VAHA','PANAYIR','MEKKE','KABE','AVLU') and o.data.materials[0].name.split('.')[0] in('ahsap','kaya','karanlik','comlek','cuval','yaprak','govde','keci','kerpic','hurma')])
for o in list(S.objects):
    if o.type=='MESH' and o.modifiers:
        bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH')
YERLER={}
for o in S.objects:YERLER.setdefault(o.get('g'),[]).append(o)
def yer(*a):
    for g,l in YERLER.items():
        if g in(None,'TOZ'):continue
        for o in l:o.hide_render=g not in a
# --- gök ve güneş
su=light('SUN',(0,0,50),4,(1,.8,.55));su.data.angle=.012
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;n=W.node_tree;n.nodes.clear();N=n.nodes.new;K=n.links.new
o=N('ShaderNodeOutputWorld');b=N('ShaderNodeBackground');tc=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');K(tc.outputs['Generated'],s.inputs[0]);t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.0;t.inputs['Detail'].default_value=6;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,4);K(tc.outputs['Generated'],mp.inputs[0]);K(mp.outputs[0],t.inputs['Vector'])
a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.16;K(t.outputs[0],a.inputs[0]);K(s.outputs[2],a.inputs[2]);r=N('ShaderNodeValToRGB');cr=r.color_ramp;cr.elements[0].position=.07;cr.elements[1].position=.8;cr.elements.new(.34);K(a.outputs[0],r.inputs[0]);K(r.outputs[0],b.inputs[0]);K(b.outputs[0],o.inputs[0])
_hava=[None]
HAVA={'sabah':((.60,.40,.23),(.30,.33,.38),(.07,.15,.30),1.15,(1,.70,.40),5.0,64,-50),'gun':((.56,.45,.32),(.21,.35,.52),(.035,.13,.36),1.35,(1,.86,.64),5.6,48,-60),
 'aksam':((.62,.27,.10),(.34,.17,.16),(.07,.08,.19),.8,(1,.50,.20),3.8,78,-55),'gece':((.018,.028,.055),(.010,.017,.040),(.003,.006,.017),1.0,(.45,.60,1),.35,45,-140)}
def gunes(ze,az):su.rotation_euler=(math.radians(ze),0,math.radians(az))
def hava(h):
    f,a,b_,g,sc,se,ze,az=HAVA[h];gunes(ze,az)
    if _hava[0]==h:return
    if _hava[0] is None:
        for m in bpy.data.materials:m.cycles.emission_sampling='NONE'  # sis ışıması ışık kaynağı sayılmasın
    _hava[0]=h
    for m in bpy.data.materials:
        if m.use_nodes and m.name.split('.')[0] not in('toz','halo'):
            for x in m.node_tree.nodes:
                if x.type=='MIX_SHADER':
                    for l in x.inputs[2].links:
                        if l.from_node.type=='EMISSION':l.from_node.inputs[0].default_value=(*f,1)
    for x in TOZE:x.inputs[0].default_value=(*[c*.85 for c in f],1)
    S.view_settings.exposure={'sabah':-.15,'gun':-.1,'aksam':0.,'gece':1.}.get(h,-.05);D={'sabah':.0075,'gun':.0055,'aksam':.009,'gece':.010}.get(h,.0065)
    for m in bpy.data.materials:
        if m.use_nodes:
            for x in m.node_tree.nodes:
                if x.label=='sis':x.inputs[1].default_value=-D
    e=cr.elements;e[0].color=(*f,1);e[1].color=(*a,1);e[2].color=(*b_,1);W.node_tree.nodes['Background'].inputs[1].default_value=g
    su.data.color=sc;su.data.energy=se
def kam(loc,tg,f,t,odak=None,fs=2.):
    cam.location=loc;cam.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.data.lens=f
    cam.rotation_euler.x+=.002*math.sin(t*1.3);cam.rotation_euler.z+=.002*math.sin(t*.9+1);d=cam.data.dof;d.use_dof=odak is not None
    if odak:d.focus_distance=odak;d.aperture_fstop=fs
def toz(kaynak,t,omur=2.2,vy=0,boy=1.):
    """kaynak: [(x,y,z)] noktalarından kalkan toz."""
    q=cam.rotation_euler.copy()
    for i,p in enumerate(TOZ):
        g=((t+20)/omur+i/len(TOZ))%1;ag=g*omur;R=random.Random(i);x,y,z=kaynak(i,ag);s=(.30+.55*ag)*boy;p.scale=(s,)*3
        p.location=(x+R.uniform(-.4,.4)*(1+ag),y+R.uniform(-.4,.4)*(1+ag),z+.25+.35*ag);p.rotation_euler=q;p.rotation_euler.rotate_axis('Z',R.random()*6+.2*ag);p.color=(1,1,1,min(1,g*7)*(1-g)**1.2);p.hide_render=False
def ates(t,loc):
    for o in YERLER['ATES']:o.hide_render=False;o.delta_location=loc
    for i,o in enumerate(ALEV):o.scale=(1,1,.62+.22*math.sin(t*(9+i*1.7)+i*2)+.12*math.sin(t*17+i));o.rotation_euler=(.12*math.sin(t*7+i),.12*math.sin(t*8+i*2),0)
    ALEV_I.data.energy=250*(1+.12*math.sin(t*11)+.08*math.sin(t*23))
def adim(d,boy=1.35):return 2*math.pi*d/boy
def integ(f,t,n=80):return sum(f(t*(i+.5)/n) for i in range(n))*t/n
