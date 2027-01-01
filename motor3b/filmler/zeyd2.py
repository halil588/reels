"""Zeyd bin Hârise, 2. bölüm. Zeyd, Cafer ve bütün sahabelerin yüzü nur; Peygamber Efendimiz yalnızca nur."""
import json
ZA=Arap((.62,.56,.44),(.66,.62,.54),(.20,.22,.16),nur=True,boy=1,seed=5);CF=Arap((.50,.42,.30),(.70,.66,.58),(.11,.13,.19),nur=True,boy=1.02,seed=8)
BA=Arap((.42,.29,.17),(.66,.60,.50),(.075,.045,.03),(.13,.12,.11),boy=1.02,seed=6);AM=Arap((.30,.31,.24),(.42,.16,.08),(.16,.11,.07),(.03,.02,.015),boy=.99,seed=7)
HL=[Arap(c,s,a,seed=10+i,boy=.95+.03*(i*7%4)) for i,(c,s,a) in enumerate((((.52,.44,.32),(.62,.55,.45),(.10,.12,.17)),((.34,.20,.11),(.66,.60,.50),None),((.60,.54,.42),(.40,.10,.06),(.22,.14,.08)),((.22,.25,.22),(.60,.55,.45),None),((.50,.36,.20),(.20,.24,.30),(.055,.05,.05)),((.58,.50,.38),(.62,.50,.30),None),((.30,.16,.12),(.64,.58,.48),(.28,.22,.14))))]
AS=[Arap(c,(.66,.61,.52),a,nur=True,seed=40+i,boy=.97+.02*(i%4)) for i,(c,a) in enumerate((((.55,.47,.34),(.16,.10,.06)),((.34,.30,.22),None),((.62,.56,.46),(.09,.11,.13)),((.44,.30,.18),None),((.52,.48,.40),(.20,.17,.10)),((.38,.26,.17),(.12,.13,.10))))]
AT=[Hayvan('at',c,i) for i,c in enumerate(((.10,.04,.02),(.30,.25,.20),(.22,.11,.05),(.05,.03,.025)))];DV=[Hayvan('deve',c,i,s) for i,(c,s) in enumerate((((.40,.25,.13),(.40,.03,.02)),((.46,.31,.18),(.05,.10,.18)),((.34,.20,.10),(.45,.22,.04))))]
NR=Nur();HEP=[ZA,CF,BA,AM,NR]+HL+AS+AT+DV
TS=[sph((0,0,0),.05+.018*(i%3),KAYA,None,(1,.8,.9)) for i in range(18)]
DIREK=cyl((0,0,0),.02,2.9,AHSAP,n=12);NX,NZ=22,12;BEZ=mesh([(0,0,0)]*((NX+1)*(NZ+1)),[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NZ) for i in range(NX)],mat('sancak',(.74,.70,.60),.9,var=.06,vs=4),sm=True)
# açık kitap ve rahle
KT=[];_k=lambda o:(KT.append(o),o)[1]
SAYFA=mat('sayfa',(.74,.64,.45),.85,var=.08,vs=3);YALDIZ=mat('yaldiz',(.55,.34,.09),.4,.4);CILT=mat('cilt',(.16,.035,.025),.6)
for s in(-1,1):
    v=[];f=[];P=14;Q=10
    for j in range(Q+1):
        for i in range(P+1):
            a=i/P;v.append((s*(.01+.50*a),-.36+.72*j/Q,.055*math.sin(min(1,a*1.25)*pi)*(1-.35*a)+.10*a))
    for j in range(Q):
        for i in range(P):f.append((j*(P+1)+i,j*(P+1)+i+1,(j+1)*(P+1)+i+1,(j+1)*(P+1)+i))
    yz=lambda a:.055*math.sin(min(1,a*1.25)*pi)*(1-.35*a)+.10*a
    _k(mesh(v,f,SAYFA,sm=True));_k(box((s*.27,0,.018),(.55,.78,.02),CILT,None,.005,(0,-s*.19,0)))
    for a,b in((.10,.92),):
        for y in(-.31,.31):
            w=[];h=[]
            for i in range(13):
                q=a+(b-a)*i/12
                for d in(-.008,.008):w.append((s*(.01+.5*q),y+d,yz(q)+.004))
            for i in range(12):h.append((2*i,2*i+1,2*i+3,2*i+2))
            _k(mesh(w,h,YALDIZ))
        for q in(a,b):_k(box((s*(.01+.5*q),0,yz(q)+.004),(.014,.63,.002),YALDIZ,None,0))
for s in(-1,1):_k(box((0,0,-.34),(.95,.62,.03),AHSAP,None,.008,(0,s*.72,0)))
KE=emp(None,(0,0,0))
for o in KT:o.parent=KE
KI=light('POINT',(0,0,0),0,(1,.78,.45),.3);bpy.context.view_layer.update()
def sifirla(ad):
    for p in HEP:p.gizle()
    for o in TOZ+TS+KT+[DIREK,BEZ,KI]:o.hide_render=True
def bitir(t):halolar()
def yuru(k,x,y,d,rz,t,boy=1.05,w=1.,z=None,**a):
    X,Y=x-math.sin(rz)*d,y+math.cos(rz)*d;k.dur(X,Y,rz,t,z=zem(X,Y) if z is None else z,faz=adim(d,boy),w=w,**a)
def sancak(x,y,z,t,yon=1.,derin=.25):
    """Yazısız beyaz sancak; x,y,z direğin ortası."""
    DIREK.hide_render=BEZ.hide_render=False;DIREK.location=(x,y,z);v=[]
    for j in range(NZ+1):
        for i in range(NX+1):
            a,b=i/NX,j/NZ;g=a**.8*.10*math.sin(7.5*a-6*t+1.5*b);v.append((x+yon*(.02+1.0*a),y+derin*a+g,z+1.40-.70*b-.10*a*a+.02*math.sin(5*a-4*t)))
    BEZ.data.vertices.foreach_set('co',np.array(v,'f4').ravel());BEZ.data.update()
def tut(k,t,taraf=1,**a):
    """k kişisi sancağı tutar."""
    for p,e,s in k.kol:
        if s==taraf:p.rotation_euler=(.95,s*-.15,0);e.rotation_euler=(1.05,0,0)
    bpy.context.view_layer.update();e=[e for p,e,s in k.kol if s==taraf][0];h=e.matrix_world@Vector((0,0,-.28));sancak(h.x,h.y,h.z+.30,t,**a)
def tas(i,t0,a,b,t,sure=.75,yay=1.0,sek=(0,0)):
    """i. taş t0'da a'dan kalkar, b'ye düşer, yere iner."""
    q=(t-t0)/sure
    if q<0:return
    o=TS[i];o.hide_render=False
    if q<=1:o.location=lerp(a,b,q);o.location.z+=4*yay*q*(1-q)
    else:
        g=min(1,(q-1)*1.9);o.location=(b[0]+sek[0]*g,b[1]+sek[1]*g,max(.05,b[2]*(1-g*g)+.05))
    o.rotation_euler=(9*min(q,1.5),5*min(q,1.5),i)
def at_(k,t,t0,taraf=1):
    """taş atma hareketi"""
    q=t-t0;g=sm(-.55,-.1,q)*(1-sm(0,.28,q));b=sm(-.05,.15,q)*(1-sm(.3,.9,q))
    for a,e,s in k.kol:
        if s==taraf:a.rotation_euler=(.3+2.5*g+1.5*b,-s*.25,0);e.rotation_euler=(.3+1.2*g,0,0)

def c1(u,tau,t):  # baba kollarını açmış bekler
    hava('aksam');yer('KABE','DAG');kam(lerp((.30,.9,1.78),(.24,1.9,1.74),u),(.16,8,2.1),32,t);gunes(68,-12);ZA.dur(.86,4.9,.22,t,ruzgar=.7);BA.dur(-.55,8.3,pi+.03,t,ruzgar=1.2);BA.ac(1);BA.bas(.03);AM.dur(-1.75,10.4,pi+.1,t)
def c2(u,tau,t):  # Zeyd nurun yanında kalır
    hava('aksam');yer('KABE','DAG');a=.10-.20*ez(u);kam((9.2*math.sin(a),8.8-9.2*math.cos(a),1.75),(.10,9.2,2.35),32,t);BA.dur(-1.85,8.7,-pi/2-.1,t);AM.dur(-2.05,10.1,-pi/2-.2,t);BA.ac(.8*(1-sm(1.9,3.4,tau)));NR.dur(1.45,9.2,1.5,t,.95)
    f=lambda q:.62*sm(.9,1.4,q)*(1-sm(1.9,2.5,q));d=integ(f,tau);q=pi/2-pi*sm(.1,.9,tau)-.9*sm(2.7,3.7,tau);ZA.dur(-.55+d,8.6,q,t,faz=adim(d,1.05),w=f(tau)/.62)
def c3(u,tau,t):  # Kâbe'ye yürürler
    hava('aksam');yer('KABE','DAG');d=.95*tau;gunes(70,-40);kam((-.1+.3*u,1.6+.7*d,1.75),(.15,16,3.2),30,t);yuru(ZA,-.62,8.2,d,0,t,z=0,ruzgar=.8);NR.dur(.85,8.9+d,1.5,t,.9)
def c4(u,tau,t):  # oradakilere seslenir
    hava('aksam');yer('KABE','DAG');gunes(66,-35);kam(lerp((0,2.2,2.0),(0,4.2,1.95),ez(u)),(0,16,3.0),30,t);ZA.dur(-.62,15.6,pi,t,ruzgar=.7);NR.dur(.75,15.9,1.5,t,1.05)
    for i,(x,y) in enumerate(((-2.05,13.0),(-1.25,11.2),(1.3,11.0),(2.15,12.9),(-2.5,14.9),(2.5,15.0))):HL[i].dur(x,y,math.atan2(x,16-y)*1.0+.05*math.sin(.8*t+i),t,ruzgar=.6);HL[i].bas(-.03,.10*math.sin(.9*t+i*2))
def c5(u,tau,t):  # baba-oğul gibi
    hava('aksam');yer('KABE','DAG');gunes(66,-35);kam(lerp((-.9,9.6,1.7),(-.2,10.4,1.68),ez(u)),(.05,15.8,2.0),33,t);NR.dur(.72,15.8,1.5,t,1.0+.12*ez(u));ZA.dur(-.60,15.5,pi+.9*sm(.4,1.5,tau),t,ruzgar=.6);ZA.uzat(.9*sm(1.2,2.4,tau),-1,1.35,1.5,-.45)
def c6(u,tau,t):  # artık hür
    hava('sabah');yer('H','VAHA');gunes(60,-35);d=.95*tau;y=14-d;kam((-1.0-.3*u,y-5.6-.5*u,1.35),(-1.45,y,1.95),30,t);yuru(ZA,-1.45,14,d,pi,t,ruzgar=1.5);ZA.bas(-.16*sm(.5,1.6,tau));a=sm(1.2,2.6,tau)
    for k_,e,q in ZA.kol:k_.rotation_euler.y-=q*.55*a
def c7(u,tau,t):  # ilk iman edenlerden
    hava('gece');yer('KABE','DAG','YILDIZ');kam(lerp((-.5,3.4,1.45),(-.3,4.3,1.45),ez(u)),(.1,12,2.7),29,t);NR.dur(.95,11.0,1.75,t,1.05);ZA.dur(-.72,10.0,-.95,t,ruzgar=.5);ZA.uzat(sm(.5,1.6,tau),None,.85,1.15,.15);ZA.bas(-.05)
def taif(t):hava('gun');yer('MEKKE','DAG');gunes(52,-30)
ATAN=((-.88,6.2,-.12),(.95,6.5,.10),(-1.5,8.3,-.2),(1.6,8.6,.2))
def c8(u,tau,t):  # Tâif: taş atarlar
    taif(t);kam(lerp((.2,1.4,1.95),(.1,2.1,1.85),u),(0,14,2.4),30,t);d=.55*min(tau,3.2);NR.dur(.55,15.2-d,1.5,t,1.0);ZA.dur(-.75,14.7-d,pi,t,faz=adim(d,1.0),w=1-sm(2.9,3.3,tau),ruzgar=.9)
    for i,(x,y,rz) in enumerate(ATAN):HL[i].dur(x,y,rz,t,ruzgar=.9)
    for j in range(8):
        i=j%4;t0=2.3+j*.42;x,y,_=ATAN[i]
        if -.6<tau-t0<1:at_(HL[i],tau,t0,1)
        tas(j,t0,(x+.1,y+.3,2.0),((-1.5,1.7,-1.9,1.9,-1.2,1.6,-1.7,2.0)[j],12.3+.25*(j%3),.05),tau,.8,.5)
def c9(u,tau,t):  # siper olur
    taif(t);kam(lerp((.25,5.2,1.6),(.1,6.1,1.5),ez(u)),(.1,12.5,2.1),31,t);NR.dur(.95,13.9,1.55,t,1.0);f=lambda q:1.7*(1-sm(.9,1.35,q));d=integ(f,tau);D=1.75;k=min(1,d/D);w=f(tau)/1.7
    ZA.dur(lerp((-1.6,0),(-.12,0),k)[0],lerp((13.2,0),(12.1,0),k)[0],-pi/2-.7+(-pi/2+.7)*sm(.8,1.5,tau),t,faz=adim(d,1.1),w=w,ruzgar=1.2);ZA.ac(sm(.9,1.7,tau))
    for j in range(5):tas(j,1.6+j*.5,((-2.2,2.2)[j%2],5.5,2.1),((-1.0,1.2,-.9,1.35,-1.1)[j],11.2+.2*(j%2),.05),tau,.7,.45)
def c10(u,tau,t):  # taşlar Zeyd'e gelir, çekilmez
    taif(t);kam(lerp((-.75,7.6,1.35),(-.45,8.3,1.35),u),(.1,12.1,1.75),31,t);NR.dur(.98,13.9,1.55,t,1.0);H=((.9,(.06,11.86,1.15),(.5,-.9)),(1.9,(-.29,11.86,.95),(-.6,-.8)),(3.0,(.04,11.86,1.28),(.4,-1.1)),(4.0,(-.22,11.86,.80),(-.3,-.9)));s=sum(math.exp(-(tau-a)*3.2)*(1-math.exp(-(tau-a)*25)) for a,_,_ in H if tau>a)
    ZA.dur(-.12+.04*s,12.1,pi,t,ruzgar=1.1,egil=.17*min(1,s)+.05*sm(1,4,tau));ZA.ac(1-.22*min(1,s));ZA.bas(-.22*min(1,s)-.05)
    for j,(a,b,sk) in enumerate(H):tas(j,a-.6,((-2.0,2.0)[j%2],6.0,2.1),b,tau,.6,.35,sk)
def c11(u,tau,t):  # adı Kur'an'da
    hava('gece');yer('H','YILDIZ');z=zem(0,8);KE.location=(0,8,z+1.02);KE.rotation_euler=(.42,0,0);KI.hide_render=False;KI.location=(0,7.55,z+1.9);KI.data.energy=16+16*ez(u)
    for o in KT:o.hide_render=False
    kam(lerp((-.25,4.6,z+2.0),(.12,4.95,z+2.05),ez(u)),(0,8.2,z+1.42),34,t)
def c12(u,tau,t):  # sancağı verir
    hava('sabah');yer('H','VAHA');kam(lerp((.5,1.3,1.6),(.1,2.1,1.55),ez(u)),(.0,8.6,2.25),31,t);NR.dur(-.98,9.0,1.5,t,1.0);q=sm(1.3,2.7,tau);ZA.dur(.78,8.3,pi/2+.45*sm(2.9,3.8,tau),t,z=zem(1,8.3),ruzgar=.9)
    for i,(x,y) in enumerate(((2.5,11.2),(-2.5,11.6),(3.0,12.6),(-3.1,13.2))):AS[i].dur(x,y,pi+(.3 if x<0 else -.3)*-1,t,z=zem(x,y),ruzgar=.8)
    if q<1:
        tut(ZA,t);h=DIREK.location.copy();ZA.uzat(.4+.6*q,1,1.1,.5);sancak(-.45+(h.x+.45)*q,8.5+(h.y-8.5)*q,h.z,t,derin=.5)
    else:tut(ZA,t,derin=.5)
def c13(u,tau,t):  # ordu hazır; Cafer yanında
    hava('sabah');yer('H','VAHA');kam(lerp((-.3,2.2,1.45),(.1,1.0,1.75),ez(u)),(.05,8.6,2.3),31,t);ZA.dur(.45,8.0,pi,t,z=zem(.45,8),ruzgar=1.);tut(ZA,t,derin=.4);CF.dur(-1.0,8.6,pi+.35*(1-sm(2,3,tau)),t,z=zem(-1,8.6),ruzgar=1.);CF.bas(0,-.35*sm(.8,1.7,tau)*(1-sm(3.2,4,tau)))
    for i,(x,y) in enumerate(((-2.2,10.6),(2.0,10.3),(-.35,11.2),(1.0,12.2),(-1.5,12.6),(3.0,12.2))):AS[i].dur(x,y,pi,t,z=zem(x,y),ruzgar=.9)
    AT[1].git(-3.5,14.0,pi-.5,.3,0,z=zem(-3.5,14));DV[0].git(4.2,15.5,pi+.6,.4,0,z=0)
def c14(u,tau,t):  # sefere çıkarlar
    hava('aksam');yer('H');gunes(83,176);v=1.35;d=v*tau;kam(lerp((-.2,-2.2,1.35),(.1,-1.2,1.75),u),(.15,17,3.3),30,t)
    for i,(x,y,p) in enumerate(((.15,7.2,ZA),(-1.7,8.6,CF),(2.1,9.4,AS[0]),(-3.0,12.6,AS[1]))):Y=y+d;AT[i].git(x,Y,0,adim(d,1.7)+i*1.4,1,z=zem(x,Y));AT[i].bin(p,t,1.4)
    for i,(x,y) in enumerate(((3.9,15.5),(-.4,16.5),(-5.0,18.5))):Y=y+d;DV[i].git(x,Y,0,adim(d,2.6)+i*1.7,1,z=zem(x,Y));DV[i].bin(AS[2+i],t,1.4)
    tut(ZA,t,derin=-.35);toz(lambda i,ag:(((.15,-1.7,2.1,-3.0)[i%4]),(7.2,8.6,9.4,12.6)[i%4]+d-v*ag-.4,0),t,2.4,boy=.75)
_Z=json.load(open(KOK/'filmler/zeyd2.json',encoding='utf8'));_b=lambda i:max(0,round(_Z['zaman'][i][0]-.35,2))
_z13=_Z['zaman'][12];_ay=round(_z13[0]+(_z13[1]-_z13[0])*.60,2)
CEKIM=[(0,c1)]+[(_b(i),f) for i,f in enumerate((c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13),1)]+[(_ay,c14)]
SURE=_Z['sure']
