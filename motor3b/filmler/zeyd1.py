"""Zeyd bin Hârise, 1. bölüm. Zeyd ve Hz. Hatice'nin yüzü nur; Peygamber Efendimiz yalnızca nur."""
AN=Kadin((.34,.06,.045),(.12,.06,.035),1,1);HT=Kadin((.66,.62,.54),(.30,.24,.18),1,2);nur_yuz(HT)
ZC=Arap((.62,.55,.42),(.66,.60,.50),nur=True,boy=.66,cocuk=True,seed=2)
ZG=Arap((.60,.53,.40),(.60,.54,.44),nur=True,boy=.86,seed=4);ZA=Arap((.62,.56,.44),(.66,.62,.54),(.20,.22,.16),nur=True,boy=1,seed=5)
BA=Arap((.42,.29,.17),(.66,.60,.50),(.075,.045,.03),(.13,.12,.11),boy=1.02,seed=6);AM=Arap((.30,.31,.24),(.42,.16,.08),(.16,.11,.07),(.03,.02,.015),boy=.99,seed=7)
HL=[Arap(c,s,a,seed=10+i,boy=.95+.03*(i*7%4)) for i,(c,s,a) in enumerate((((.52,.44,.32),(.62,.55,.45),(.10,.12,.17)),((.34,.20,.11),(.66,.60,.50),None),((.60,.54,.42),(.40,.10,.06),(.22,.14,.08)),((.22,.25,.22),(.60,.55,.45),None),((.50,.36,.20),(.20,.24,.30),(.055,.05,.05)),((.58,.50,.38),(.62,.50,.30),None),((.30,.16,.12),(.64,.58,.48),(.28,.22,.14)),((.45,.42,.36),(.50,.30,.12),None)))]
EK=[Arap((.10,.065,.05),(.035,.03,.03),pece=True,seed=30+i,boy=1) for i in range(4)]
AT=[Hayvan('at',c,i) for i,c in enumerate(((.10,.04,.02),(.03,.02,.017),(.22,.11,.05),(.30,.25,.20)))];DV=[Hayvan('deve',c,i,s) for i,(c,s) in enumerate((((.40,.25,.13),(.40,.03,.02)),((.46,.31,.18),(.05,.10,.18)),((.34,.20,.10),(.45,.22,.04)),((.42,.27,.15),(.15,.03,.05))))]
NR=Nur();HEP=[AN,HT,ZC,ZG,ZA,BA,AM,NR]+HL+EK+AT+DV
ASA=cyl((0,.02,-.05),.017,1.55,AHSAP,n=10);ASA.parent=BA.kol[1][1];ASA.location=(0,.04,-.22);TESTI=emp(None,(0,0,0));_t=lathe([(.04,0),(.13,.05),(.17,.18),(.14,.31),(.06,.39),(.08,.44)],COMLEK,TESTI,24);bpy.context.view_layer.update()
def sifirla(ad):
    for p in HEP:p.gizle()
    for o in TOZ+[ASA,_t]:o.hide_render=True
    ZC.E.scale=(ZC.h,)*3
def bitir(t):halolar()
def yuru(k,x,y,d,rz,t,boy=1.05,w=1.,**a):k.dur(x-math.sin(rz)*d,y+math.cos(rz)*d,rz,t,z=zem(x-math.sin(rz)*d,y+math.cos(rz)*d),faz=adim(d,boy),w=w,**a)

def c1(u,tau,t):  # annesiyle yolda
    hava('sabah');yer('H','VAHA');d=.95*tau;y=-3.6+d;kam((-.35,y-5.6+.5*u,1.5),(.35,y+9,2.3),30,t)
    yuru(AN,.30,-3.6,d,0,t);yuru(ZC,-.36,-3.6,d,.02,t,.72)
    for a,e,s in AN.kol:
        if s<0:a.rotation_euler=(.05,.42,0);e.rotation_euler=(.1,.1,0)
    for a,e,s in ZC.kol:
        if s>0:a.rotation_euler=(.05,-1.15,0);e.rotation_euler=(0,-.55,0)
    DV[0].git(3.1,9.5,2.2,.4,.0,z=0)
def c2(u,tau,t):  # atlılar
    hava('gun');yer('H');gunes(58,150);kam((.3,-1.2,.9),(.1,20,3.3),46,t);v=9.;xs=(-1.7,.35,2.3,-3.4);ys=(37,33,38.5,42)
    for i in range(4):
        y=ys[i]-v*tau;AT[i].git(xs[i],y,pi,adim(v*tau,3.3)+i*1.7,1,1,z=zem(xs[i],y));AT[i].bin(EK[i],t,2.)
    toz(lambda i,ag:(xs[i%4],ys[i%4]-v*tau+v*ag+.6,0),t,2.0,boy=1.15)
    if tau>.2:EK[1].salla(t,1,1,7)
def c3(u,tau,t):  # çocuğu annesinden koparırlar
    hava('gun');yer('H');gunes(58,150);kam(lerp((-1.0,-4.5,1.35),(-.9,-3.7,1.35),u),(.45,12,2.0),31,t);v=7.5;y=3.2+v*tau;x=.95+.05*y;AT[0].git(x,y,-.05,adim(v*tau,3.3),1,1,z=zem(x,y));AT[0].bin(EK[0],t,2.)
    ZC.dur(x-.30,y+.02,-1.2,t,z=AT[0].R.location.z+.92,ruzgar=1.8);ZC.uzat(1,None,1.5+.15*math.sin(9*t),.15,.2)
    for i in(1,2):
        yy=9+i*3+v*tau;AT[i].git(-1.6+i*2.2,yy,0,adim(v*tau,3.3)+i,1,1,z=zem(-1.6+i*2.2,yy));AT[i].bin(EK[i],t,2.)
    d=1.5*integ(lambda q:1-sm(2.0,2.9,q),tau);yuru(AN,-1.15,-.6,d,-.16,t,1.2,1-sm(2.0,2.9,tau),ruzgar=1.4,egil=.10);AN.uzat(sm(0,.4,tau),None,1.95,.10,-.45)
    toz(lambda i,ag:(x+(i%3-1)*.9,y-v*ag-.6,0),t,2.2)
def c4(u,tau,t):  # kervan
    hava('aksam');yer('H');gunes(84,176);kam(lerp((-.6,-1,.75),(.4,-1,.8),u),(-.3 if 0 else 0,24,4.6),29,t);d=1.15*tau
    for i in range(4):
        x=-6.6+i*3.7+d;DV[i].git(x,24+.4*math.sin(i*2),-pi/2,adim(d,2.6)+i*1.3,1,z=zem(x,24))
        if i==1:DV[i].bin(ZC,t)
        elif i==3:DV[i].bin(EK[0],t)
    x=-6.6+4*3.7+d-.6;EK[1].dur(x,24,-pi/2,t,faz=adim(d,1.2),w=1);EK[2].dur(x-6.0,23.3,-pi/2,t,faz=adim(d,1.2)+1,w=1)
def c5(u,tau,t):  # panayırda
    hava('gun');yer('H','PANAYIR');kam(lerp((0,.6,2.6),(0,3.9,2.35),ez(u)),lerp((0,13.5,2.75),(0,13.5,2.4),u),31,t);ZC.dur(.05,13.1,pi+.05*math.sin(t),t,z=.56);ZC.bas(-.28)
    HL[0].dur(-.95,13.2,pi-.4,t,z=.56);HL[0].uzat(1,1,1.2+.2*math.sin(5*t),.4,-.3)
    for i,(x,y,rz) in enumerate(((-1.35,10.4,-.1),(1.25,10.8,.12),(-2.2,9.2,-.25),(2.1,9.4,.2),(-1.2,8.4,.0),(1.55,8.0,.1),(2.75,11.2,.6))):
        HL[i+1].dur(x,y,rz+.08*math.sin(.8*t+i),t,ruzgar=.6)
        if i in(1,2):HL[i+1].uzat(max(0,math.sin(1.7*t+i*2)),1,2.3,.3)
    DV[2].git(-2.5,19.5,-1.2,.3,0)
def c6(u,tau,t):  # baba yollarda
    hava('gun');yer('H');gunes(62,115);d=1.0*tau;kam(lerp((-1.5,.6,1.25),(-1.7,1.6,1.35),u),(.75,17,2.7),30,t);ASA.hide_render=False;yuru(BA,.25,6.2,d,-.05,t,1.25,ruzgar=1.7)
    a,e,_=BA.kol[1];a.rotation_euler=(.55+.2*math.sin(adim(d,1.25)),-.1,0);e.rotation_euler=(.35,0,0);ASA.rotation_euler=(-.85,0,0);toz(lambda i,ag:(random.Random(i).uniform(-7,7)+1.6*ag,12+i*.9,0),t,3.5,boy=1.4)
def c7(u,tau,t):  # gece ateş başında oğluna şiir söyler
    hava('gece');yer('H','ATES','YILDIZ');kam(lerp((-2.0,-4.4,1.15),(-1.5,-3.9,1.15),u),(.25,3,2.05),30,t);ates(t,(-.45,1.3,0));BA.dur(.95,2.3,2.35,t,ruzgar=.8);BA.bas(.18*sm(.3,1.4,tau));BA.uzat(sm(.4,1.5,tau),-1,1.55+.12*math.sin(1.6*t),.45,.1);BA.uzat(.55,1,.6,1.6,-.6);DV[0].git(3.6,7.5,1.0,.3,0)
def _tepe():
    en=(-9,)
    for i in range(-30,31):
        for j in range(24,70):
            x,y=i*2.,j*1.5;z=zem(x,y);cz=zem(x-1,y-15)+1.0
            if zem(x,y+14)>z+.4 or z-cz<1.0:continue
            if any(zem(x-(1-q),y-15*(1-q))>cz+(z+.2-cz)*q for q in(.15,.3,.45,.6,.75,.88)):continue
            en=max(en,(min(z-cz,4)-.5*max(0,zem(x,y+45)-z),x,y,z,cz))
    return en
_tp=_tepe()
def c8(u,tau,t):  # tepede ufka bakar
    hava('aksam');yer('H');gunes(80,168);_,x,y,z,cz=_tp;z=zg(x,y);d=1.5*ez(u);kam((x-1,y-15+1.5-d,cz+.1+.1*d),(x+.3,y,z+2.2),36,t);BA.dur(x,y,.12,t,z=z-.03,ruzgar=2.0);ASA.hide_render=False;a,e,_=BA.kol[1];a.rotation_euler=(.55,-.15,0);e.rotation_euler=(.35,0,0);ASA.rotation_euler=(-.85,0,0);BA.bas(0,.5*math.sin(.9*tau))
def c9(u,tau,t):  # Hz. Hatice'nin evi
    hava('sabah');yer('MEKKE','DAG');gunes(56,-22);kam(lerp((1.35,-2.0,1.75),(1.0,-1.1,1.72),u),(-1.75,7,2.05),30,t);f=lambda q:1.1*(1-sm(3.2,3.9,q));d=integ(f,tau);w=f(tau)/1.1;rz=.42
    yuru(HL[5],.75,1.3,d,rz,t,1.2,w);yuru(ZC,.10,1.5,d,rz,t,.78,w);k=sm(2.6,3.8,tau);HT.dur(-2.65,6.45,-pi/2-.75,t,ruzgar=.6,egil=.10*k);HT.uzat(k,None,.85,.55,.1)
def c10(u,tau,t):  # nurun yanında büyür
    hava('aksam');yer('AVLU','DAG');gunes(74,-70);kam(lerp((-.7,1.7,1.65),(.1,2.3,1.6),ez(u)),(.12,9,1.95),30,t);ZC.dur(.72,8.2,1.35,t,ruzgar=.5);ZC.E.scale=(ZC.h+.20*ez(u),)*3;NR.dur(-1.05,8.7,1.45,t,.95)
def c11(u,tau,t):  # hacılar tanır
    hava('gun');yer('KABE','DAG');kam(lerp((-.3,-1.6,1.8),(.2,-1.0,1.8),u),(0,16,3.7),29,t);d=.95*tau;x=-2.2+d;ZG.dur(x,6.4,-pi/2,t,faz=adim(d,1.0),w=1,ruzgar=.7);a,e,_=ZG.kol[1];a.rotation_euler=(2.5,-.25,0);e.rotation_euler=(.9,0,0);TESTI.location=(x+.02,6.4-.20,1.27);_t.hide_render=False
    for i,(q,y) in enumerate(((1.55,9.3),(.75,9.9),(2.25,10.2))):HL[i].dur(q,y,pi-.45+(.5 if 1 else 0)+.7*sm(1.2,2.0,tau)*(1-u)-.2*i,t,ruzgar=.6);HL[i].bas(-.05,.12*math.sin(2*t+i))
    HL[0].uzat(sm(1.7,2.3,tau),-1,1.4,.1);HL[1].uzat(sm(2.6,3.2,tau),1,.8,1.6,-.4)
    for i in range(4):
        A=1.2+i*1.1+.12*tau;r=6.6;HL[i+3].dur(r*math.cos(A),24+r*math.sin(A)*-1,-A+pi,t,faz=t*4+i,w=.8)
def c12(u,tau,t):  # Mekke'ye koşarlar
    hava('sabah');yer('H');gunes(60,150);v=6.;y0=14-v*tau;kam((-2.0+.6*u,y0-9.5,1.25),(.5,y0,2.75),36,t)
    for i,(k,x,o) in enumerate(((BA,-.55,0),(AM,1.75,2.6))):y=y0+o;DV[i].git(x,y,pi,adim(v*tau,3.4)+i*1.9,1,1,z=zem(x,y));DV[i].bin(k,t,2.2)
    toz(lambda i,ag:((-.55,1.75)[i%2],y0+(0,2.6)[i%2]+v*ag+.8,0),t,2.2,boy=1.2)
def c13(u,tau,t):  # yüz yüze
    hava('aksam');yer('KABE','DAG');kam(lerp((0,-.9,1.7),(0,.3,1.68),ez(u)),(0,10,2.35),31,t);f=lambda q:.75*sm(.3,.8,q)*(1-sm(1.7,2.3,q));d=integ(f,tau);BA.dur(-2.15+d,8,-pi/2,t,faz=adim(d,1.1),w=f(tau)/.75);AM.dur(-2.05,9.3,-pi/2-.1,t);ZA.dur(1.25,8,pi/2,t);BA.uzat(sm(2.4,3.6,tau),1,1.25,.25)
def c14(u,tau,t):  # karar Zeyd'in
    hava('aksam');yer('KABE','DAG');a=-.16+.32*ez(u);kam((9.0*math.sin(a),8.6-9.0*math.cos(a),1.75),(.05,9.2,2.3),32,t);BA.dur(-1.45,8.7,-pi/2-.1,t);AM.dur(-1.75,10.0,-pi/2-.2,t);NR.dur(1.35,9.3,1.5,t,.95)
    q=pi/2*(1-2*sm(2.6,3.6,tau))+1.7*sm(5.4,6.4,tau);ZA.dur(0,8.6,q,t);BA.uzat(.7*sm(5.0,6.0,tau),None,1.2,.3)
def c15(u,tau,t):  # baba kollarını açar
    hava('aksam');yer('KABE','DAG');kam(lerp((.30,.2,1.80),(.30,.9,1.78),u),(.20,8,2.1),32,t);gunes(68,-12);ZA.dur(.86,4.2,.22,t,ruzgar=.7);BA.dur(-.55,8.0,pi+.03,t,ruzgar=1.2);BA.ac(sm(.2,1.5,tau));BA.bas(.03);AM.dur(-1.75,10.4,pi+.1,t)
CEKIM=[(0,c1),(5.6,c2),(8.7,c3),(12.2,c4),(17.5,c5),(23.0,c6),(27.2,c7),(31.4,c8),(36.0,c9),(42.8,c10),(47.5,c11),(54.3,c12),(59.5,c13),(64.7,c14),(73.4,c15)]
SURE=81.9
