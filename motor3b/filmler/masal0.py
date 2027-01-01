"""Yatay deneme: sobalı oda, boş yeryüzü, toprak (Hz. Âdem anlatısının girişi)."""
exec(open(KOK/'gercek.py').read())
DD=Gercek('hacibektas',str(KOK/'kisi'),{'entari':(.55,.62,.75),'yelek':(.9,.55,.4)},faz=.5)
# --- soba
n0=set(S.objects);SX,SY=1.05,4.75;DEM=mat('dokum',(.035,.033,.032),.45,.7,var=.3,vs=8,bump=.15,bs=30);KOR=emi('kor',(1,.26,.04),3.2);CAY=mat('cayd',(.45,.17,.07),.28,.95,var=.2,vs=6)
for a in(.8,2.3,3.9,5.4):cyl((SX+.20*math.cos(a),SY+.20*math.sin(a),.12),.022,.24,DEM,n=8)
lathe([(0,.20),(.25,.20),(.28,.24),(.265,.30),(.265,.82),(.30,.86),(.30,.90),(0,.91)],DEM,None,40,loc=(SX,SY,0))
cyl((SX,SY+.12,2.55),.065,3.35,DEM,n=20);[tor((SX,SY+.12,z),.068,.010,DEM) for z in(1.5,2.4,3.3)]
box((SX-.03,SY-.262,.50),(.25,.03,.24),DEM,None,.01);[box((SX-.03,SY-.281,.43+i*.05),(.17,.012,.016),KOR,None,0) for i in range(4)];sph((SX+.07,SY-.29,.50),.014,BRASS)
lathe([(0,0),(.12,0),(.135,.05),(.11,.13),(.06,.165),(.065,.175),(.015,.19),(.018,.215),(0,.225)],CAY,None,32,loc=(SX-.06,SY-.05,.91));dal((SX-.17,SY-.05,.97),(SX-.28,SY-.07,1.08),.018,.010,CAY)
SOBAI=light('AREA',(SX-.05,SY-.36,.50),26,(1,.42,.12));SOBAI.data.size=.28;SOBAI.rotation_euler=(math.radians(-80),0,math.radians(-14))
SICAK=light('AREA',(.5,1.7,2.9),30,(1,.60,.32));SICAK.data.size=1.6;SICAK.rotation_euler=(math.radians(28),0,0)
for o in S.objects:
    if o not in n0:o['g']='SOBA'
YERLER['SOBA']=[o for o in S.objects if o not in n0]
import bmesh
for o in YERLER['YILDIZ']:  # dağın önüne düşen yıldızlar silinir
    b=bmesh.new();b.from_mesh(o.data);q=Vector((6.5,9,1.6));bmesh.ops.delete(b,geom=[v for v in b.verts if (lambda d:d.z/max(1e-6,math.hypot(d.x,d.y)))(o.matrix_world@v.co-q)<.33],context='VERTS');b.to_mesh(o.data);b.free()
YERLER['TARLA']=[o for o in YERLER['TARLA'] if not any(m.material==OTM for m in o.material_slots)]+[]
for o in S.objects:
    if o.get('g')=='TARLA' and o not in YERLER['TARLA']:o.hide_render=True
def ic(e):S.view_settings.exposure=e
def sifirla(ad):DD.gizle()
def oda(t,u,a,b,ta,tb,f,klip,kt,e=1.35):
    hava('gece');yer('ODA','SOBA','MUM');ODAI.hide_render=True;ODAI2.hide_render=True;ic(e);g=1+.13*math.sin(7*t)+.09*math.sin(15.3*t+1)+.05*math.sin(29*t);SOBAI.data.energy=22*g;SICAK.data.energy=22*(1+.25*(g-1))
    for q in PENC.node_tree.nodes:
        if 'Strength' in q.inputs:q.inputs['Strength'].default_value=.10
        if 'Color' in q.inputs and q.type=='EMISSION':q.inputs['Color'].default_value=(.16,.26,.55,1)
    mum(t,(1.05,3.55,.05),1.6);kam(lerp(a,b,ez(u)),lerp(ta,tb,ez(u)),f,t);DD.oyna(klip,kt,0,4.35,pi+.10,z=.10)
def m1(u,tau,t):oda(t,u,(-.9,-1.3,1.50),(-.45,.5,1.30),(.35,4.6,1.05),(.38,4.6,.95),40,'anlat',tau)
def m2(u,tau,t):oda(t,u,(-.55,1.75,1.18),(-.30,2.15,1.12),(.18,4.35,1.02),(.10,4.35,1.00),40,'anlat',tau+6.2)
def L(a,b,u):return a+(b-a)*u
def m3(u,tau,t):hava('gece');yer('BOZ','OT','OT1','YILDIZ');ic(1.5);kam(lerp((6,8,1.5),(7.2,10,1.9),u),lerp((22,46,11.5),(23,48,14),u),40,t)
def m4(u,tau,t):hava('sabah');yer('BOZ','OT','OT1');gunes(L(86,77,u),L(62,54,u));ic(L(-.75,-.05,u));kam(lerp((5.5,4,3.4),(8.5,6.5,2.6),u),lerp((26,44,3.4),(30,46,4.4),u),38,t)
def m5(u,tau,t):hava('sabah');yer('BOZ','TARLA');gunes(L(85,62,ez(u)),L(75,48,u));ic(L(-1.3,.15,ez(u)));kam(lerp((5.0,3.0,1.9),(5.6,4.6,.62),ez(u)),lerp((6.6,8.5,.1),(6.9,7.6,.12),ez(u)),44,t)
def m6(u,tau,t):oda(t,u,(.05,2.05,1.10),(-.85,-.2,1.42),(.12,4.35,1.0),(.38,4.6,1.02),40,'anlat',tau+2.5)
CEKIM=[(0,m1),(6.25,m2),(10.75,m3),(16.95,m4),(24.4,m5),(32.85,m6)];SURE=44.0
