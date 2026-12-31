"""Yunus Emre, 1. bölüm: Buğday mı, nefes mi? (gerçekçi insanlar)"""
for _f in('gercek.py','okuz2.py'):exec(open(KOK/_f).read())
_y=str(KOK/'kisi');YN=Gercek('yunus',_y);OK=Okuz2();HB=Gercek('hacibektas',_y,faz=.7);KD=Gercek('kadi',_y,faz=.3)
DV=Gercek('dervis',_y,faz=1.3);PR=Gercek('pir',_y,faz=2.1);D3=Gercek('dervis',_y,{'entari':(.62,.66,.74),'yelek':(1.7,1.5,1.3)},.97,faz=.4);P2=Gercek('pir',_y,{'entari':(1.6,1.6,1.65),'yelek':(.8,.7,.8)},1.02,faz=1.7)
K1=Gercek('yunus',_y,{'entari':(.75,.62,.5),'yelek':(.45,.75,1.3),'kusak':(.35,1.6,2.2),'salvar':(1.4,1.3,1.2),'sarik':(.55,.5,.5)},.985,faz=.9);HEP=[YN,HB,KD,DV,PR,D3,P2,K1,OK]
ELM=taneler([(0,0,0),(.022,.006,.004),(-.020,.010,.002),(.004,.026,.006),(-.004,-.020,.004),(.012,.012,.020)],.0135,ALICK,sd=4);ELM['g']='DIS'
def sifirla(ad):
    OK.goster=None
    for p in HEP:p.gizle()
    OD_.hide_render=True
    for o in TOZ+[IPO,ELM]:o.hide_render=True
    KAPII.hide_render=True;kapi(0)
def yr(k,x,y,d,rz,**a):return k.yuru(x,y,rz,d,**a)
def ok(x,y,d,rz,t,w=1.,**a):X,Y=x-math.sin(rz)*d,y+math.cos(rz)*d;OK.git(X,Y,rz,d/OK.TUR*2*pi,w,z=zb(X,Y),t=t,**a)
def net(k,z=1.5,fs=2.2):
    """kişinin yüzüne odakla."""
    p=k.R.location if hasattr(k,'R') else Vector(k);d=cam.data.dof;d.use_dof=True;d.focus_distance=(Vector((p[0],p[1],p[2]+z))-cam.location).length-.10;d.aperture_fstop=fs
def ic(e=.75):S.view_settings.exposure=e
def c1(u,tau,t):  # dizideki kadı (temsilî)
    hava('gun');yer('ODA');ic(.85);kam(lerp((.75,.75,1.25),(.45,1.25,1.15),ez(u)),(-.02,4.3,1.10),33,t);KD.oyna('anlat',tau+.4,0,4.35,pi,z=.10);net(KD,.85,2.8)
def c2(u,tau,t):  # eski kitap
    hava('gece');yer('ODA','KITAP');ODAI2.hide_render=True;ODAI.hide_render=True;ic(1.3);KTP.location=(0,2.2,.62);kam(lerp((.34,1.50,1.22),(.06,1.60,1.16),ez(u)),(.0,2.22,.70),38,t,.72,5.);cevir(ez((tau-.8)/2.0));mum(t,(-.36,2.34,.56),1.5);MUMI.data.shadow_soft_size=.05
def c3(u,tau,t):  # çuval peşinde fakir çiftçi, yolda
    hava('sabah');yer('BOZ','OT','OT1');gunes(60,-46);d=.95*tau;y0=13.5-d;kam((-1.25,y0-5.6,1.25),(.10,y0+.5,1.42),34,t);yr(YN,.45,13.5,d,pi);net(YN,1.5,2.8);ok(-.62,15.1,d,pi,t);ip(YN.el(1),OK.agz())
def c4(u,tau,t):  # Sarıköy
    hava('sabah');yer('BOZ','OT','OT1','KOY');gunes(60,-62);kam(lerp((-2.4,2,3.4),(-1.4,6.5,2.8),ez(u)),(.4,40,3.9),30,t);yr(YN,.5,16,1.0*tau,0);yr(K1,2.2,30,.9*tau,pi-.2)
def c5(u,tau,t):  # kuru tarla
    hava('gun');yer('BOZ','OT','TARLA');gunes(46,-50);kam(lerp((-1.15,-1.5,1.35),(-.75,-.7,1.38),ez(u)),(.12,3.9,1.32),33,t);S.view_settings.exposure=-.35;YN.oyna('bak',tau+.5,.10,3.6,pi-.30,z=.05);net(YN,1.5)
    toz(lambda i,ag:(random.Random(i).uniform(-9,9)+1.4*ag,13+i*.8,0),t,3.4,boy=1.3)
def c6(u,tau,t):  # boş ambar
    hava('ikindi');yer('BOZ','OT','KOY','AMBAR');ic(.25);gunes(64,-44);kam(lerp((.30,.2,2.45),(.15,.7,2.35),ez(u)),(0,4.8,1.18),32,t);YN.oyna('bak',tau+1.7,-.05,5.02,pi,z=.02)
def c7(u,tau,t):  # Hacı Bektaş dergâhı
    hava('ikindi');yer('BOZ','OT','DERGAH');gunes(62,-28);kapi(1);kam(lerp((-1.7,6.5,2.0),(-.6,10.5,2.1),ez(u)),(0,27,3.9),30,t);yr(K1,.8,16,.95*tau,0);yr(PR,-1.0,24.2,.7*tau,pi,z=.03);DV.oyna('buyur',max(0,tau-2.0),1.9,23.6,pi+.7,z=.03);D3.oyna('dur',t,-2.2,24.8,pi-.4,z=.03)
def c8(u,tau,t):  # alıç toplar
    hava('gun');yer('BOZ','OT','OT1','ALIC');gunes(50,-40);kam(lerp((-1.15,3.3,1.45),(-.85,3.9,1.5),ez(u)),(.42,7.6,1.72),36,t);OK.goster='alic';ok(-1.0,12.6,0,-1.1,t,0);YN.oyna('topla',tau,-.02,7.0,-1.02,z=zb(-.02,7.0));net(YN,1.6,2.8)
def c9(u,tau,t):  # yola düşer (karşıdan)
    hava('sabah');yer('BOZ','OT','OT1');gunes(56,-44);d=1.0*tau;y0=11.5-d;kam((1.15,y0-5.2+.4*u,1.2),(-.05,y0+.6,1.42),34,t);OK.goster='alic';yr(YN,-.48,11.5,d,pi);net(YN,1.5,2.8);ok(.62,13.0,d,pi,t);ip(YN.el(-1),OK.agz())
def c10(u,tau,t):  # dergâhta karşılama
    hava('sabah');yer('BOZ','OT','DERGAH');gunes(52,-30);kapi(1);kam(lerp((-.75,13.6,1.62),(-.35,14.4,1.6),ez(u)),(.12,24,2.55),32,t);YN.oyna('selam',tau+.3,.55,19.2,.95,z=.03);OK.goster='alic';OK.git(1.55,20.6,.25,0,0,z=.03,t=t)
    DV.oyna('buyur',tau+.2,-.45,20.5,pi+.75,z=.03);PR.oyna('dur',t,-1.35,22.6,pi+.2,z=.03);P2.oyna('dur',t,.40,23.4,pi-.1,z=.03)
def c11(u,tau,t):  # gece, aklı köyde
    hava('gece');yer('BOZ','OT','DERGAH','ATES','YILDIZ');ic(1.35);kapi(1);kam(lerp((-.62,14.6,1.52),(-.35,15.2,1.56),ez(u)),(.20,21,1.80),36,t);ates(t,(-.62,20.6,.03));ALEV_I.data.energy*=.28;[setattr(o,'scale',(o.scale[0]*.8,o.scale[1]*.8,o.scale[2]*.8)) for o in ALEV];OD_.hide_render=False;OD_.location=(-1.3,16.3,1.1);YN.oyna('dur',t,.20,18.1,pi-.55+.25*sm(1.5,3,tau),z=.03)
    DV.oyna('otur',t,-1.35,21.2,-2.2,z=.03);PR.oyna('otur',t,-.55,22.1,pi,z=.03);D3.oyna('otur',t,.75,22.0,2.5,z=.03);net(YN,1.6,1.6)
def c12(u,tau,t):  # Hacı Bektaş dervişe söyler
    hava('gun');yer('ODA');ic(.8);kam(lerp((-.60,.1,1.40),(-.35,.6,1.30),ez(u)),(.0,4.2,1.06),32,t);HB.oyna('anlat',tau,-.40,4.35,pi+.22,z=.10);DV.oyna('dinle',tau,.40,3.35,.72,z=.02);net(HB,.85,2.8)
def c13(u,tau,t):  # nefes: dua
    hava('gun');yer('ODA','MUM');ic(.85);kam(lerp((-.62,1.55,1.12),(-.32,2.1,1.06),ez(u)),(0,4.35,.98),36,t);HB.oyna('dua',tau,0,4.35,pi+.12,z=.10);net(HB,.85,2.8);mum(t,(.72,3.95,.05),2)
def c14(u,tau,t):  # bana buğday gerek
    hava('ikindi');yer('BOZ','OT','DERGAH');gunes(58,-35);kam(lerp((-.62,15.2,1.55),(-.30,15.9,1.55),ez(u)),(.06,22,1.95),33,t);YN.oyna('boyun',tau+.2,.48,19.7,2.05,z=.03);net(YN,1.5);DV.oyna('dur',t,-.55,20.4,-2.2,z=.03);OK.goster=None;OK.git(1.6,23.2,.9,0,0,z=.03,t=t)
def c15(u,tau,t):  # her alıç için bir nefes
    hava('gun');yer('ODA','KASE');ic(.85);HB.oyna('uzan',2.0,0,4.35,pi,z=.10);p=HB.el(1);KASE.location=(p.x,p.y-.03,.05);kam(lerp((-.62,1.35,1.42),(-.42,1.75,1.22),ez(u)),lerp((-.02,4.0,.86),(-.05,3.95,.88),ez(u)),36,t);HB.oyna('uzan',tau+.3,0,4.35,pi,z=.10);net(HB,.85,2.8)
    if tau+.3>2.3:ELM.hide_render=False;ELM.location=HB.el(1)+Vector((0,-.025,.035))
def c16(u,tau,t):  # yine buğday
    hava('ikindi');yer('BOZ','OT','DERGAH');gunes(60,-30);ic(.2);kam(lerp((-.62,17.55,1.62),(-.45,17.85,1.60),u),(.10,20.5,1.58),40,t);YN.oyna('hayir',tau+.1,.05,20.0,pi-.20,z=.03);net(YN,1.5);PR.oyna('dur',t,-1.3,24.0,pi,z=.03)
def c17(u,tau,t):  # çuvallar yüklenir, uğurlarlar
    hava('sabah');yer('BOZ','OT','DERGAH');gunes(54,-35);kapi(1);kam(lerp((-.95,12.9,1.5),(-.55,13.6,1.5),ez(u)),(.22,22.5,2.35),32,t);OK.goster='bugday';OK.git(.62,20.2,pi-.75,0,0,z=.03,t=t);YN.oyna('selam',tau+.4,-.30,18.5,.75,z=.03);DV.oyna('selam' if 0 else 'buyur',tau+1.6,-1.05,20.6,pi+.55,z=.03);PR.oyna('dur',t,-.55,22.9,pi+.1,z=.03);D3.oyna('sallar',t,1.75,23.2,pi-.15,z=.03)
def c18(u,tau,t):  # sevinçle yola
    hava('gun');yer('BOZ','OT','OT1');gunes(48,-46);d=1.3*tau;y0=11-d;kam((1.35,y0-5.0,1.1),(-.12,y0+.6,1.38),34,t);OK.goster='bugday';yr(YN,-.62,11,d,pi);net(YN,1.5,2.8);ok(.60,12.5,d,pi,t);ip(YN.el(-1),OK.agz())
def c19(u,tau,t):  # köye yaklaşınca adımları ağırlaşır
    hava('ikindi');yer('BOZ','OT','OT1','KOY');gunes(70,-48);f=lambda q:1.0*(1-sm(2.0,4.0,q));d=integ(f,tau);w=f(tau);OK.goster='bugday';kam(lerp((-.95,5.4,1.5),(-.72,7.2,1.5),ez(u)),(.38,22,2.7),31,t);k=1-w
    yr(YN,.58,11.0,d,0,karis=('selam',max(0,tau-3.6),k));ok(-.68,9.8,d,0,t,w);ip(YN.el(-1),OK.agz())
def c20(u,tau,t):  # ben ne yaptım
    hava('ikindi');yer('BOZ','OT','OT1');gunes(62,-38);ic(.2);kam(lerp((-.62,8.95,1.58),(-.42,9.35,1.56),ez(u)),(.04,12,1.50),40,t);OK.goster='bugday';OK.git(1.45,14.2,pi-.5,0,0,z=zb(1.45,14.2),t=t);YN.oyna('yuz',tau+.25,0,11.5,pi-.22,z=zb(0,11.5));net(YN,1.5)
def c21(u,tau,t):  # buğday biter
    hava('ikindi');yer('BOZ','OT','OT1');gunes(62,-30);ic(.2);kam(lerp((-.95,2.2,1.05),(-.45,2.6,.75),ez(u)),(0,4.05,.38),40,t);dokul(t,(0,4,zb(0,4)+.02))
def c22(u,tau,t):  # öküzünü geri çevirir
    hava('ikindi');yer('BOZ','OT','OT1','KOY');gunes(68,-40);d=1.75*tau;y0=17.5-d;kam((-1.35,y0-5.6,1.1),(.10,y0+.8,1.45),34,t);OK.goster='bugday';yr(YN,.52,17.5,d,pi);net(YN,1.5,2.8);ok(-.66,19.0,d,pi,t);ip(YN.el(1),OK.agz(),.04);toz(lambda i,ag:((-.5,.5)[i%2],y0+.6+1.9*ag+(i%3)*.5,0),t,1.6,boy=.55)
def c23(u,tau,t):  # kapalı kapı
    hava('gece');yer('BOZ','OT','DERGAH','YILDIZ');ic(1.75);kam(lerp((-.75,13.9,1.55),(-.35,18.0,1.6),ez(u)),(0,27,2.7),31,t);f=lambda q:.9*(1-sm(1.6,2.6,q));d=integ(f,tau);yr(YN,.18,23.4,d,0,z=.03,karis=('kapi',max(0,tau-2.6),1-f(tau)/.9));KAPII.hide_render=False
OD_=light('AREA',(0,0,0),16,(1,.62,.34));OD_.data.size=.6;OD_.rotation_euler=(math.radians(80),0,math.radians(-50));OD_['g']='DIS'
KAPII=light('AREA',(0,DY-1.6,4.4),70,(1,.55,.22));KAPII.data.size=.5;KAPII.rotation_euler=(math.radians(-15),0,0)
CEKIM=[(0,c1),(4.1,c2),(7.8,c3),(13.8,c4),(18.9,c5),(23.0,c6),(26.0,c7),(33.3,c8),(37.2,c9),(40.9,c10),(44.7,c11),(50.3,c12),(57.3,c13),(62.3,c14),(68.3,c15),(74.7,c16),(78.6,c17),(82.6,c18),(86.3,c19),(93.0,c20),(96.6,c21),(100.2,c22),(103.2,c23)]
SURE=109.8
