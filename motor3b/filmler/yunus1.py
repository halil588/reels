"""Yunus Emre, 1. bölüm: Buğday mı, nefes mi?"""
YN=Koylu(seed=3);OK=Okuz();HB=Derv((.58,.53,.43),(.66,.61,.50),(.08,.15,.07),(.17,.10,.055),(.72,.70,.66),seed=5,h=.27)
KD=Derv((.20,.05,.035),(.68,.64,.55),(.68,.64,.55),(.045,.05,.075),(.16,.14,.12),seed=8,h=.02)
for _z,_r in((.21,.125),(.25,.128),(.29,.115)):_o=tor((0,-.01,_z),_r,.042,KD.H.children[-1].data.materials[0],'z',KD.H);_o.rotation_euler=(.1*math.sin(_z*50),.12*math.cos(_z*60),0);KD.hep.append(_o)
DR=[Derv(c,(.50,.43,.32),s,a,b,seed=20+i,boy=.97+.02*(i%3)) for i,(c,s,a,b) in enumerate((((.44,.37,.27),None,(.16,.12,.08),(.05,.035,.025)),((.30,.26,.20),(.30,.25,.17),None,(.20,.18,.16)),((.48,.42,.32),None,(.10,.12,.10),(.03,.02,.015)),((.36,.27,.17),None,None,(.09,.05,.03)),((.40,.36,.30),(.09,.14,.08),(.14,.09,.06),(.40,.38,.35))))]
KY=[Koylu((.33,.30,.25),(.10,.11,.09),(.13,.12,.10),(.45,.40,.32),(.10,.13,.17),(.10,.09,.08),31),Koylu((.42,.30,.18),(.17,.12,.07),(.12,.09,.07),(.25,.15,.09),(.32,.24,.12),(.02,.015,.01),32,1.2)]
KN=Kadin((.33,.20,.12),(.15,.10,.07),1,4);HEP=[YN,HB,KD,KN]+DR+KY+[OK]
def sifirla(ad):
    OK.goster=None
    for p in HEP:p.gizle()
    for p in [HB,KD]+DR:p.oturur=False
    for o in TOZ+[IPO]:o.hide_render=True
    kapi(0)
def yr(k,x,y,d,rz,t,boy=1.15,w=1.,**a):
    X,Y=x-math.sin(rz)*d,y+math.cos(rz)*d;k.git(X,Y,rz,adim(d,boy),w,z=zb(X,Y),t=t,**a) if isinstance(k,Erkek) else k.dur(X,Y,rz,t,z=zb(X,Y),faz=adim(d,boy),w=w,**a)
def ok(x,y,d,rz,w=1.):X,Y=x-math.sin(rz)*d,y+math.cos(rz)*d;OK.git(X,Y,rz,adim(d,1.5),w,z=zb(X,Y)-.02)
def ic(e=.75):S.view_settings.exposure=e
def c1(u,tau,t):  # dizideki kadı (temsilî)
    hava('gun');yer('ODA');ic();kam(lerp((.9,-1.6,1.5),(.5,-.9,1.4),ez(u)),(-.05,4.2,1.65),32,t);KD.otur(0,4.35,pi+.10*math.sin(.8*t),t,.06);KD.uzat(.55+.25*math.sin(2.2*t),-1,1.2,.9,-.4)
def c2(u,tau,t):  # eski kitap
    hava('gece');yer('ODA','KITAP');ODAI2.hide_render=True;ODAI.hide_render=True;ic(1.3);KTP.location=(0,2.2,.62);kam(lerp((.34,1.50,1.22),(.06,1.60,1.16),ez(u)),(.0,2.22,.70),38,t,.72,5.);cevir(ez((tau-.8)/2.0));mum(t,(-.36,2.34,.56),1.5);MUMI.data.shadow_soft_size=.05
def c3(u,tau,t):  # çuval peşinde fakir çiftçi, yolda
    hava('sabah');yer('BOZ','OT','OT1');gunes(66,-38);d=.95*tau;kam((-.95,-3.2+d*.75,1.35),(.35,8+d,2.05),31,t);yr(YN,.60,2.8,d,0,t);ok(-.55,1.5,d,0);ip(YN.el(-1),agiz(OK));YN.bas(.10)
def c4(u,tau,t):  # Sarıköy
    hava('sabah');yer('BOZ','OT','OT1','KOY');gunes(60,-62);kam(lerp((-2.4,2,3.4),(-1.4,6.5,2.8),ez(u)),(.4,40,3.9),30,t);d=1.0*tau;yr(YN,.5,17,d,0,t);yr(KN,3.4,27,.6*tau,1.9,t,1.0);KY[0].dur(-2.6,25,-.9,t)
def c5(u,tau,t):  # kuru tarla
    hava('gun');yer('BOZ','OT','TARLA');gunes(42,-70);kam(lerp((-1.6,-2.6,1.15),(-1.2,-1.6,1.25),u),(.35,9,2.1),30,t);YN.dur(.02,3.6,.25,t,z=.06);k=sm(.6,1.8,tau);YN.bas(-.38*k,.12*math.sin(t));YN.uzat(k,None,.55,.25)
    toz(lambda i,ag:(random.Random(i).uniform(-9,9)+1.4*ag,13+i*.8,0),t,3.4,boy=1.3)
def c6(u,tau,t):  # boş ambar
    hava('aksam');yer('BOZ','OT','KOY','AMBAR');ic(.25);gunes(70,-40);kam(lerp((.25,.3,2.75),(.1,.8,2.65),ez(u)),(0,4.75,1.12),31,t);YN.dur(-.1,4.95,pi,t,z=.02);YN.bas(-.45,.10*math.sin(1.1*t));YN.uzat(1,None,.35,.5,.2)
def c7(u,tau,t):  # Hacı Bektaş dergâhı
    hava('aksam');yer('BOZ','OT','DERGAH');gunes(62,-28);kapi(1);kam(lerp((-1.7,6.5,2.0),(-.6,10.5,2.1),ez(u)),(0,27,3.9),30,t);d=.95*tau
    yr(KY[0],.9,16,d,0,t);yr(KN,1.9,14.6,d,.02,t,1.0);yr(KY[1],-1.3,23.5,d,pi,t);KY[1].uzat(.7,None,.9,1.2);DR[0].dur(-1.9,24.6,pi-.5,t,z=.03);DR[1].dur(2.3,24.9,pi+.4,t,z=.03);DR[0].uzat(.8,1,.7,1.3,-.5)
def c8(u,tau,t):  # alıç toplar
    hava('gun');yer('BOZ','OT','OT1','ALIC');gunes(50,-48);kam(lerp((-1.9,3.6,1.45),(-1.5,4.3,1.5),ez(u)),(.75,8.2,2.05),32,t);OK.goster='alic';ok(3.1,10.4,0,1.3,0);YN.git(.25,7.15,-.75,0,0,z=zb(.25,7.15),t=t);g=.5+.5*math.sin(2.1*t)
    YN.uzat(1,1,2.3+.22*g,.15);YN.uzat(1,-1,1.0,.9,-.3);YN.bas(.28,.0)
def c9(u,tau,t):  # yola düşer (karşıdan)
    hava('sabah');yer('BOZ','OT','OT1');gunes(58,120);d=1.0*tau;y0=11.5-d;kam((-1.5,y0-6.6+.4*u,1.15),(.35,y0+1,1.95),33,t);OK.goster='alic';yr(YN,.75,11.5,d,pi,t);ok(-.45,12.6,d,pi);ip(YN.el(1),agiz(OK));YN.bas(.05,.25*math.sin(.9*tau))
def c10(u,tau,t):  # dergâhta karşılama
    hava('sabah');yer('BOZ','OT','DERGAH');gunes(52,-30);kapi(1);kam(lerp((-.9,12.9,1.75),(-.45,13.7,1.7),ez(u)),(.15,24,2.75),31,t);YN.dur(.42,19.0,.25,t,z=.03);YN.uzat(.5+.5*sm(.3,1,tau)-.0,1,.55,1.7,-.7);YN.bas(-.22*sm(.3,1.2,tau));OK.goster='alic';OK.git(1.45,20.0,.25,0,0,z=.03)
    DR[0].dur(-.42,20.9,pi+.45,t,z=.03);DR[0].uzat(sm(.4,1.3,tau),None,1.05,.35,-.15);DR[2].dur(-1.35,22.6,pi-.2,t,z=.03);DR[4].dur(.45,23.4,pi+.1,t,z=.03);DR[2].uzat(.7,1,.6,1.7,-.7);DR[4].uzat(.7,1,.6,1.7,-.7)
def c11(u,tau,t):  # gece, aklı köyde
    hava('gece');yer('BOZ','OT','DERGAH','ATES','YILDIZ');ic(1.35);kapi(1);kam(lerp((-.6,13.6,1.5),(-.2,14.4,1.45),u),(.05,23,2.5),31,t);ates(t,(-.5,20.3,.03));ALEV_I.data.energy*=.28;YN.dur(.78,19.7,1.7-1.5*sm(1.2,2.6,tau),t,z=.03);YN.bas(.25*sm(1.5,2.8,tau))
    DR[1].otur(-1.5,21.0,-1.5,t,.05);DR[3].otur(-.75,22.1,pi+.3,t,.05);DR[2].otur(.25,22.2,pi-.3,t,.05);DR[3].uzat(.6,None,.9,.9,.2)
def c12(u,tau,t):  # Hacı Bektaş dervişe söyler
    hava('gun');yer('ODA');ic();kam(lerp((-.55,-1.9,1.55),(-.25,-1.2,1.45),ez(u)),(.05,4.1,1.75),31,t);HB.otur(-.42,4.35,pi+.25,t,.06);HB.uzat(sm(.6,1.3,tau)*(.8+.2*math.sin(2.4*t)),1,1.15,.55);HB.bas(-.04*math.sin(2*t),.10);DR[0].dur(.62,2.75,.55,t,z=.02,ruzgar=.2,egil=.10+.10*sm(4.6,5.6,tau));DR[0].uzat(1,None,.45,1.5,.12)
def c13(u,tau,t):  # nefes: dua
    hava('gun');yer('ODA','MUM');ic(.8);kam(lerp((-.75,1.0,1.35),(-.45,1.45,1.3),ez(u)),(0,4.35,1.28),34,t);HB.otur(0,4.35,pi+.12,t,.06);k=sm(.1,1.1,tau);HB.uzat(k,None,.50,1.80,.10);HB.bas(.10*k);mum(t,(.75,3.95,.05),2)
def c14(u,tau,t):  # bana buğday gerek
    hava('aksam');yer('BOZ','OT','DERGAH');gunes(58,-35);kam(lerp((-.7,14.7,1.6),(-.4,15.4,1.58),ez(u)),(.05,22,2.25),32,t);YN.dur(.52,20.0,1.25,t,z=.03);DR[0].dur(-.62,20.4,-1.3,t,z=.03);k=sm(.2,1.1,tau);g=sm(2.6,3.3,tau);YN.bas(-.38*k*(1-.6*g),.1*math.sin(3*t)*g);YN.uzat(g,None,1.0,.7,-.25);DR[0].uzat(.7,1,.6,1.7,-.7);OK.goster=None;OK.git(1.5,22.6,.9,0,0,z=.03)
def c15(u,tau,t):  # her alıç için bir nefes
    hava('gun');yer('ODA','KASE');ic(.8);KASE.location=(0,3.35,.05);kam(lerp((-.95,.7,1.75),(-.35,1.05,1.55),ez(u)),lerp((0,4.0,1.15),(0,3.8,.90),ez(u)),33,t);HB.otur(0,4.35,pi,t,.06);HB.uzat(sm(.5,1.6,tau),-1,.95,.35,.10);HB.bas(-.22)
def c16(u,tau,t):  # yine buğday
    hava('aksam');yer('BOZ','OT','DERGAH');gunes(60,-30);ic(.35);kam(lerp((-.95,17.7,1.62),(-.75,18.0,1.60),u),(.10,20.5,1.72),38,t);YN.dur(.12,20.2,pi-.35,t,z=.03);YN.bas(-.10,.30*math.sin(5.2*tau)*sm(.2,.5,tau)*(1-sm(2.0,2.6,tau)));YN.uzat(sm(.9,1.6,tau),1,1.1,.6);DR[2].dur(-1.6,24.0,pi,t,z=.03)
def c17(u,tau,t):  # çuvallar yüklenir, uğurlarlar
    hava('sabah');yer('BOZ','OT','DERGAH');gunes(54,-35);kapi(1);kam(lerp((-.9,12.5,1.55),(-.5,13.2,1.5),ez(u)),(.25,22.5,2.65),31,t);OK.goster='bugday';OK.git(.35,19.9,pi-.8,0,0,z=.03);YN.dur(.98,18.6,.7,t,z=.03);YN.uzat(1,1,1.1,.5,.3);DR[0].dur(-1.0,20.2,-1.7,t,z=.03);DR[0].uzat(1,None,1.05,.35)
    DR[4].dur(-1.7,22.8,pi-.3,t,z=.03);DR[2].dur(1.9,23.2,pi+.2,t,z=.03);DR[2].salla(t,sm(.6,1.2,tau),1) if 1 else 0
def c18(u,tau,t):  # sevinçle yola
    hava('gun');yer('BOZ','OT','OT1');gunes(48,130);d=1.35*tau;y0=11-d;kam((1.7,y0-6.2,1.0),(-.15,y0+1,1.9),33,t);OK.goster='bugday';yr(YN,-.75,11,d,pi,t);ok(.5,12.3,d,pi);ip(YN.el(-1),agiz(OK));YN.bas(.14,.12*math.sin(2*t));YN.salla(t,1-sm(1.8,2.4,tau),1)
def c19(u,tau,t):  # köye yaklaşınca adımları ağırlaşır
    hava('aksam');yer('BOZ','OT','OT1','KOY');gunes(70,-48);f=lambda q:1.0*(1-sm(2.2,4.4,q));d=integ(f,tau);w=f(tau);OK.goster='bugday';kam(lerp((-1.0,5.0,1.5),(-.8,6.6,1.5),u),(.4,22,2.9),30,t);yr(YN,.62,11.0,d,0,t,w=w);ok(-.6,9.9,d,0,w);ip(YN.el(-1),agiz(OK));k=sm(4.2,5.2,tau);YN.bas(-.40*k);YN.uzat(k,1,.75,1.75,-.75)
def c20(u,tau,t):  # ben ne yaptım
    hava('aksam');yer('BOZ','OT','OT1');gunes(62,-38);ic(.3);kam(lerp((-.85,8.7,1.5),(-.55,9.2,1.52),ez(u)),(.05,12,1.66),38,t);OK.goster='bugday';OK.git(1.35,13.6,pi-.5,0,0,z=zb(1.35,13.6));YN.dur(0,11.5,pi-.2,t,z=zb(0,11.5));k=sm(.1,.9,tau);YN.uzat(k,None,1.75,1.65,.38);YN.bas(-.30*k,.14*math.sin(1.7*t)*k)
def c21(u,tau,t):  # buğday biter
    hava('aksam');yer('BOZ','OT','OT1');gunes(62,-30);ic(.2);kam(lerp((-.95,2.2,1.05),(-.45,2.6,.75),ez(u)),(0,4.05,.38),40,t);dokul(t,(0,4,zb(0,4)+.02))
def c22(u,tau,t):  # öküzünü geri çevirir
    hava('aksam');yer('BOZ','OT','OT1','KOY');gunes(72,-35);d=1.9*tau;y0=17.5-d;kam((-1.7,y0-6.8,1.0),(.2,y0+1.5,2.0),33,t);OK.goster='bugday';yr(YN,.75,17.5,d,pi,t,1.3);ok(-.5,18.9,d,pi);ip(YN.el(1),agiz(OK),.04);YN.bas(.05);toz(lambda i,ag:((-.4,.6)[i%2],y0+.6+1.9*ag+(i%3)*.5,0),t,1.6,boy=.55)
def c23(u,tau,t):  # kapalı kapı
    hava('gece');yer('BOZ','OT','DERGAH','YILDIZ');ic(1.75);kam(lerp((-.75,13.6,1.55),(-.25,17.0,1.55),ez(u)),(0,27,3.0),30,t);f=lambda q:.9*(1-sm(1.8,2.6,q));d=integ(f,tau);yr(YN,.25,21.2,d,0,t,w=f(tau)/.9);KAPII.hide_render=False;k=sm(3.0,3.9,tau);YN.uzat(k,1,1.45,.25)
KAPII=light('AREA',(0,DY-1.6,4.4),70,(1,.55,.22));KAPII.data.size=.5;KAPII.rotation_euler=(math.radians(-15),0,0)
def bitir(t):
    if S.objects and not (CEKIM[-1][0]<=t):KAPII.hide_render=True
CEKIM=[(0,c1),(4.1,c2),(7.8,c3),(13.8,c4),(18.9,c5),(23.0,c6),(26.0,c7),(33.3,c8),(37.2,c9),(40.9,c10),(44.7,c11),(50.3,c12),(57.3,c13),(62.3,c14),(68.3,c15),(74.7,c16),(78.6,c17),(82.6,c18),(86.3,c19),(93.0,c20),(96.6,c21),(100.2,c22),(103.2,c23)]
SURE=109.8
