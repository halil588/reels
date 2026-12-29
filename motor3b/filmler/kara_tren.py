"""Kara Tren - çekimler. Her çekim: (başlangıç sn, fonksiyon). c(u,tau,t): u 0-1, tau çekim içi saniye."""
SAL=[(.16,.022,.028),(.36,.32,.26),(.03,.06,.12),(.10,.085,.075),(.22,.12,.05),(.05,.09,.06),(.13,.10,.14),(.28,.24,.18),(.07,.03,.05),(.18,.16,.17)]
ETK=[(.05,.03,.09),(.12,.03,.04),(.07,.05,.035),(.03,.035,.06),(.05,.02,.03),(.09,.07,.04),(.04,.04,.05),(.05,.03,.06),(.08,.06,.05),(.03,.05,.05)]
KD=[Kadin(SAL[i],ETK[i],1+.03*math.sin(i*2.3),i+1) for i in range(10)]
CO=Erkek('cocuk',1);AS=[Erkek('asker',i) for i in range(8)];PO=Erkek('postaci',3);YA=Erkek('yasli',5)
TUF=mat('tufek',(.07,.035,.015),.5)
for a in AS[:6]:
    o=box((.13,-.10,.55),(.03,.05,.95),TUF,None,.01,(.12,0,0));o2=box((.13,-.165,1.05),(.012,.012,.3),IRON2,None,0,(.12,0,0));a.ekle(a.G,o,o2)
# yaralı: kol askıda, koltuk değneği
YR=AS[7];BZ=mat('sargi',(.6,.56,.5),.9,bump=.3);_o=[box((-.02,.15,.27),(.30,.05,.10),BZ,None,.02,(0,.25,0)),box((-.06,.09,.42),(.045,.04,.34),BZ,None,.01,(.25,.5,0)),tor((0,0,.20),.107,.022,BZ)]
YR.ekle(YR.G,*_o[:2]);YR.ekle(YR.H,_o[2])
DG=emp(YR.G,(.24,.02,.33));YR.ekle(DG,box((0,0,-.42),(.03,.03,.88),WOOD,None,.01),box((0,0,.03),(.05,.2,.035),WOOD,None,.01))
# mektup
ZR=mat('zarf',(.62,.52,.36),.8,var=.08,bump=.15,bs=30);MH=mat('muhur',(.45,.015,.01),.35);CZ=mat('cizgi',(.30,.23,.14),.9)
ZF=emp(None,(0,0,0));_z=[box((0,0,0),(.24,.155,.006),ZR,ZF,.002),cyl((0,-.005,.006),.02,.008,MH,par=ZF),box((-.057,.036,.004),(.137,.0025,.002),CZ,ZF,0,(0,0,-.57)),box((.057,.036,.004),(.137,.0025,.002),CZ,ZF,0,(0,0,.57))]
def zarf(loc,rot=(0,0,0)):
    ZF.location=loc;ZF.rotation_euler=rot
    for o in _z:o.hide_render=False
FS=[(m.node_tree,[n for n in m.node_tree.nodes if n.type=='EMISSION' and tuple(round(c,4) for c in n.inputs[0].default_value[:3])==tuple(round(c,4) for c in FOG)]) for m in bpy.data.materials if m.use_nodes]
_hava=[None]
def hava(h):
    if _hava[0]==h:return
    _hava[0]=h;f,a,b,g,sc,se={'gece':(FOG,(.013,.022,.048),(.004,.007,.018),1.15,(.50,.66,1),.55),'safak':((.105,.066,.070),(.050,.048,.085),(.014,.024,.062),1.2,(1,.50,.30),1.5)}[h]
    for _,l in FS:
        for n in l:n.inputs[0].default_value=(*f,1)
    e=cr.elements;e[0].color=(*f,1);e[1].color=(*a,1);e[2].color=(*b,1);W.node_tree.nodes['Background'].inputs[1].default_value=g
    su.data.color=sc;su.data.energy=se;su.rotation_euler=(math.radians(48),0,math.radians(-140)) if h=='gece' else (math.radians(74),0,math.radians(-70))
def tren(ty,v,ters=False,t=0,asker=True,far=True):
    T.location=(0,ty,0);T.rotation_euler=(0,0,pi if ters else 0);sg=-1 if ters else 1;q=cam.rotation_euler.copy()
    if ty>400:return
    for i,p in enumerate(PS):
        L=6.5;g=((t+20)/L+i/len(PS))%1;ag=g*L;R=random.Random(i);s=.38+.42*ag;p.scale=(s,)*3
        p.location=(R.uniform(-.3,.3)*(1+ag*.6)+.35*ag,ty+1.2*sg+v*ag*.9+R.uniform(-.3,.3)*ag+.25*ag,4.4+1.75*ag**.8+R.uniform(-.2,.2)*ag)
        p.rotation_euler=q;p.rotation_euler.rotate_axis('Z',R.random()*6+.12*ag*(1 if i%2 else -1));p.color=(1,1,1,min(1,g*9)*(1-g)**1.2);p.hide_render=False
    for i,p in enumerate(PB):
        L=3.2;g=((t+20)/L+i/len(PB))%1;ag=g*L;R=random.Random(i+99);sd=-1 if i%4 else 1;s=.2+.42*ag;p.scale=(s,)*3
        p.location=(sd*(1.2+.55*ag),ty+1.4*sg+R.uniform(-.6,1.5)*(.4+ag*.6)+v*ag*.8,.8+.35*ag)
        p.rotation_euler=q;p.rotation_euler.rotate_axis('Z',R.random()*6);p.color=(1,1,1,min(1,g*6)*(1-g)**1.3);p.hide_render=False
    beam.hide_render=not far
    for o in ASKERLER:o.hide_render=not asker
def kam(loc,tg,f,t,odak=None,fs=2.):
    cam.location=loc;cam.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.data.lens=f
    cam.rotation_euler.x+=.002*math.sin(t*1.3);cam.rotation_euler.z+=.002*math.sin(t*.9+1)
    d=cam.data.dof;d.use_dof=odak is not None
    if odak:d.focus_distance=odak;d.aperture_fstop=fs
def ist(g=True):
    for o in ISTASYON:o.hide_render=not g
def adim(d,boy=1.35):return 2*pi*d/boy
def integ(f,t,n=80):return sum(f(t*(i+.5)/n) for i in range(n))*t/n

def c1(u,tau,t):  # düdük: istasyon ayağa kalkar, herkes kenara yürür
    kam(lerp((-4.95,-6.6,1.78),(-4.9,-5.3,1.78),u),lerp((-3.85,8,2.95),(-3.8,8,2.9),u),30,t);tren(74-3.6*tau,3.6,t=t)
    for i,(x,y,rz,g) in enumerate(((-3.85,-.2,.10,.5),(-4.95,.25,-.06,.8),(-5.85,.9,-.15,.65),(-5.3,4.6,-.1,1.0),(-4.3,5.9,.1,.9))):
        f=lambda q:1.0*sm(g,g+.5,q)*(1-sm(g+1.6,g+2.2,q));d=integ(f,tau);KD[i].dur(x,y-1.65+d,rz,t,faz=adim(d,1.0),w=f(tau))
    f=lambda q:1.5*sm(.35,.8,q)*(1-sm(1.6,2.1,q));d=integ(f,tau);CO.git(-4.36,-2.2+d,0,adim(d,1.2),min(1,f(tau)/1.3),.3,t=t)
    if tau>2.4:CO.uzat(sm(2.4,2.9,tau),1,1.55,.05)
def c2(u,tau,t):  # delikanlılar trene yürür
    kam(lerp((-5.75,4.2,1.95),(-5.55,5.6,1.9),u),(-3.3,18,2.35),28,t);tren(2.5,0,t=t)
    for i in range(6):
        d=1.05*tau;y=8.0+(i//2)*1.75+d;a=AS[i];a.git((-4.55,-3.85)[i%2],y,0,adim(d,1.5)+(i//2)*.12,1,t=t)
    KD[6].dur(-6.35,12.2,-1.35,t,ruzgar=.7);KD[6].salla(t,sm(.6,1.2,tau),1,4.8);KD[3].dur(-6.5,14.6,-1.3,t,ruzgar=.7)
def c3(u,tau,t):  # veda: çocuk trenin peşinden koşar
    kam(lerp((-4.6,-5.2,1.5),(-4.6,-4.6,1.5),u),(-2.55,8,2.7),30,t);tren(58.5+1.8*tau+.62*tau*tau,-4,True,t,far=False)
    hz_=lambda q:2.5*sm(.25,1.0,q)*(1-sm(3.7,4.5,q));d=integ(hz_,tau,160);w=hz_(tau)/2.5
    CO.git(-4.45-.05*sm(0,2,d)+.25*sm(3,9,d),-.42+d,-.045*w,adim(d,1.55),w,1,t=t)
    if tau>4.4:CO.salla(t,sm(4.4,4.95,tau))
    KD[0].dur(-3.85,-.2,.12,t,ruzgar=1.15);KD[0].salla(t,sm(0,.7,tau))
    KD[1].dur(-4.75,8.5,.1,t);KD[1].salla(t+.4,sm(.2,.9,tau),1,4.6)
def c4(u,tau,t):  # kırda giden tren
    ist(False);kam(lerp((-9.5,36,2.3),(-9.3,37.2,2.3),u),(-1.4,74,4.0),30,t);tren(100-9.0*tau,9,t=t)
def c5(u,tau,t):  # mektup ve yaralı
    k=sm(1.0,2.2,tau);kam(lerp((-6.86,1.62,1.60),(-6.80,1.78,1.58),u),(-5.95,9,.35),30,t,1.32+k*5.2,1.6);tren(-30,0,t=t)
    zarf((-6.68,3.0,PZ+.492),(0,0,.35))
    d=.62*tau;f=adim(d,1.0);YR.git(-5.35,6.6+d,0,f,.75,t=t);YR.B.rotation_euler=(-.06,.07+.06*math.sin(f),0)
    a,e,s=YR.AR[1];a.rotation_euler=(.1,-.12,0);a,e,s=YR.AR[0];a.rotation_euler=(.55,.1,0);e.rotation_euler=(1.35,0,-.9)
    KD[2].dur(-4.6,12,3.0,t);KD[7].dur(-5.5,13,3.2,t)
def c6(u,tau,t):  # saat döner
    kam(lerp((-5.5,5.2,2.5),(-5.75,6.2,2.7),u),(-6.35,10.9,4.15),36,t);tren(600,0)
    IBRE[1].rotation_euler=(0,pi/2+tau*4.6,0);IBRE[0].rotation_euler=(0,math.radians(-52)+tau*4.6/12,0)
    for i,(x,y) in enumerate(((-4.9,12.5),(-5.9,13.6),(-6.9,12.9))):KD[i+2].dur(x,y,-.9,t)
def c7(u,tau,t):  # yalnız kadın bekler
    kam(lerp((-5.0,-25.6,1.9),(-4.9,-24.2,1.9),u),(-3.5,-8,2.75),32,t);tren(600,0);KD[0].dur(-3.95,-20,-.12,t,ruzgar=1.2)
def c8(u,tau,t):  # uzaktan duman
    kam(lerp((-.55,-9,.95),(-.55,-8.2,1.0),u),(-.9,20,4.2),38,t);tren(115-10.5*tau,10.5,t=t)
    for i,y in enumerate((2,5,9)):KD[i+1].dur(-2.65,y,-.9+.1*i,t)
def c9(u,tau,t):  # kavuşma
    kam(lerp((-7.0,.3,1.75),(-6.5,1.0,1.75),u),(-3.35,3.85,1.95),29,t);tren(-14,0,t=t,asker=False)
    f=lambda q:1.05*sm(.2,.7,q)*(1-sm(2.35,2.8,q));d=integ(f,tau);w=min(1,f(tau))
    s=sm(2.0,2.9,tau);AS[6].git(-3.95,5.55-d*.93+.02,pi,adim(d,1.4),w*.9,t=t);AS[6].uzat(s,None,1.25,.55,.45)
    m=sm(1.5,2.7,tau);KD[0].dur(-3.95,1.05+d*.93,0,t,faz=adim(d,1.0),w=w,ruzgar=.8,egil=.05*s);KD[0].uzat(m,None,1.75,.25,.30)
    for i in(0,1):
        q=.95*tau;AS[i].git(-5.2-i*.8,8.5+q+i*1.1,0,adim(q,1.5),1,t=t)
def c10(u,tau,t):  # boş vagona bakan analar
    kam(lerp((-6.7,-1.0,2.0),(-6.7,1.4,2.0),u),lerp((-2.7,6.2,2.05),(-2.7,8.6,2.05),u),27,t);tren(-20,0,t=t,asker=False)
    for i in range(10):KD[i].dur(-3.05-.12*(i%3),1.6+i*1.02,-pi/2+.12*math.sin(i*2.1),t,ruzgar=.8)
def c11(u,tau,t):  # mektup verilir
    kam(lerp((-4.15,-1.9,1.78),(-4.1,-1.4,1.76),u),(-4.0,2.4,1.72),36,t,4.1,2.2);tren(600,0)
    g=sm(.3,1.2,tau);al=sm(.7,1.6,tau);ver=1-sm(1.9,2.6,tau)
    PO.git(-4.60,2.3,-pi/2,0,0,t=t);PO.uzat(g*ver,1,1.35,.15)
    n=sm(2.3,3.3,tau);KD[0].dur(-3.40,2.3,pi/2,t,ruzgar=.6,egil=.10*n);KD[0].uzat(al*(1-.35*n),-1,1.35,.25);KD[0].uzat(n*.65,1,1.2,.9)
    p=lerp(lerp((-4.60+.62*g,2.09,PZ+.66+.53*g),(-3.99,2.09,PZ+1.20),sm(1.5,2.1,tau)),(-3.90,2.13,PZ+.98),n);zarf(p,(1.0-.3*n,0,0))
    for i,(x,y) in enumerate(((-5.3,8),(-4.4,9),(-3.3,8.4))):KD[i+2].dur(x,y,pi+.2*i,t)
def c12(u,tau,t):  # herkes gider, o kalır
    a=-1.95+.55*ez(u);r=5.3-.9*u;X,Y=-3.9,6
    kam((X+r*math.cos(a),Y+r*math.sin(a),1.85),(X+.45,Y+1.5,2.0),30,t);tren(600,0);KD[0].dur(X,Y,-.7,t,ruzgar=1.15)
    for i,(x,y) in enumerate(((-4.9,8.2),(-5.9,9.0),(-6.6,7.6))):
        d=.85*tau;KD[i+4].dur(x-.05*d,y+d,.04,t,faz=adim(d,1.0)+i,w=.9)
    d=.8*tau;YA.git(-5.4,10.8+d,0,adim(d,1.2),.8,t=t)
def c13(u,tau,t):  # ertesi gün, şafak
    hava('safak');kam(lerp((-5.9,-7.0,1.95),(-5.75,-6.0,1.95),u),(-3.7,9,2.65),30,t);tren(600,0)
    for i,(x,y) in enumerate(((-4.35,-2.6),(-5.3,-1.4),(-4.6,.6),(-5.6,1.9),(-4.2,3.4))):
        d=.9*tau;KD[i].dur(x+.04*d,y+d,-.05,t,faz=adim(d,1.0)+i*1.3,w=1)
    d=.95*tau;CO.git(-3.6,-1.7+d,0,adim(d,1.15),1,t=t)
def c14(u,tau,t):  # kara tren
    kam(lerp((-3.0,-7.6,1.05),(-3.1,-6.4,1.05),ez(u)),(-1.5,2,3.35),26,t);tren(.5,0,t=t);KD[0].dur(-3.05,-1.6,-.55,t,ruzgar=1.2)
def c15(u,tau,t):  # tren uzaklaşır
    kam(lerp((-.1,-7.6,1.3),(-.1,-6.8,1.35),u),(-2.0,12,3.3),28,t);tren(66+2.2*tau+.9*tau*tau,-6,True,t,far=False)
    KD[0].dur(-2.65,1.2,-.25,t,ruzgar=1.2);CO.git(-3.2,1.35,-.2,0,0,t=t);CO.salla(t,sm(.5,1.1,tau))
def m1(u,tau,t):
    ist(False);kam(lerp((-6.5,30,1.5),(-6.3,31,1.6),u),(.2,60,4.3),28,t);tren(84-8.5*tau,8.5,t=t)
def m2(u,tau,t):
    kam(lerp((-5.15,-2.9,2.05),(-5.0,-2.4,2.05),u),(-3.02,4,2.25),34,t,2.9,1.8);tren(600,0);KD[0].dur(-4.05,-.2,-.6,t,ruzgar=1.5);CO.git(-4.62,.35,-.4,0,0,t=t)
def m3(u,tau,t):
    ist(False);ty=60-7*tau;kam((-4.3,ty+17.5,2.75),(-1.2,ty+23.3+.6*u,2.85),30,t);tren(ty,7,t=t)
def m4(u,tau,t):
    kam(lerp((-6.86,1.62,1.62),(-6.86,1.2,1.9),ez(u)),lerp((-5.75,9,.35),(-4.25,9,2.0),ez(u)),30,t,1.35+4*sm(1.2,3.5,tau),1.8);tren(600,0);zarf((-6.68,3.0,PZ+.492),(0,0,.35))
def sifirla(ad):
    for p in KD+AS+[CO,PO,YA]:p.gizle()
    for o in _z+PS+PB:o.hide_render=True
    ist(True);IBRE[0].rotation_euler=(0,math.radians(-52),0);IBRE[1].rotation_euler=(0,pi/2,0)
    if ad!='c13':hava('gece')
CEKIM=[(0,c1),(6.4,c2),(13.45,c3),(19.4,c4),(25.6,c5),(30.0,c6),(34.0,c7),(38.9,c8),(45.4,c9),(51.75,c10),(56.2,c11),(61.45,c12),(70.95,c13),(76.75,c14),(83.9,c15),(89.0,m1),(94.6,m2),(100.0,m3),(105.2,m4)]
SURE=111.2
