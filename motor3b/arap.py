"""Arap kıyafetli insanlar, deve, at ve nur. Yüzler +Y'ye bakar. nur=True: yüz seçilmez, nur olur."""
NURM=emi('nurm',(1,.84,.56),5)
def halom(ad,guc,us=2.2):
    m=bpy.data.materials.new('halo');n=nm(m);N=n.nodes.new;K=n.links.new;o=N('ShaderNodeOutputMaterial');ad_=N('ShaderNodeAddShader');tr=N('ShaderNodeBsdfTransparent');e=N('ShaderNodeEmission');e.inputs[0].default_value=(1,.80,.48,1)
    tc=N('ShaderNodeTexCoord');ln=N('ShaderNodeVectorMath');ln.operation='LENGTH';K(tc.outputs['Object'],ln.inputs[0]);iv=N('ShaderNodeMapRange');iv.inputs[1].default_value=0;iv.inputs[2].default_value=1;iv.inputs[3].default_value=1;iv.inputs[4].default_value=0;K(ln.outputs['Value'],iv.inputs[0])
    p=N('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=us;K(iv.outputs[0],p.inputs[0]);q=N('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=guc;K(p.outputs[0],q.inputs[0]);K(q.outputs[0],e.inputs[1]);K(tr.outputs[0],ad_.inputs[0]);K(e.outputs[0],ad_.inputs[1]);K(ad_.outputs[0],o.inputs[0]);return m
HALO=halom('h',1.3);BNUR=halom('n',5,2.4);BNUR2=halom('n2',.75,1.7);HALOLAR=[]
def isik_levha(m,r):
    o=mesh([(math.cos(i*pi/32),math.sin(i*pi/32),0) for i in range(64)],[tuple(range(64))],m);o.scale=(r,r,r);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;return o
def yuz(H,sakal,nur,hep):
    if nur:
        sph((0,.012,.13),.112,NURM,H,(.92,1,1.12));h=isik_levha(HALO,.42);HALOLAR.append((h,H));hep.append(h);return
    sph((0,0,.13),.105,SKIN,H,(.92,1,1.1));sph((0,.105,.125),.02,SKIN,H,(.8,1,1.4))
    S_=mat('sk',sakal or (.02,.014,.01),.95)
    for s in(-1,1):sph((s*.036,.094,.15),.011,BLACK,H);box((s*.036,.101,.172),(.04,.012,.009),S_,H,0)
    if sakal:sph((0,.045,.052),.088,S_,H,(.95,.82,1.0));box((0,.105,.09),(.07,.02,.016),S_,H,.005)
class Arap(Kadin):
    def __init__(k,renk=(.55,.45,.32),sarik=(.68,.62,.52),aba=None,sakal=(.02,.014,.01),nur=False,boy=1.,seed=0,cocuk=False,pece=False):
        E=k.E=bpy.data.objects.new('a',None);C.objects.link(E);k.h=boy;E.scale=(boy,)*3;k.s=seed;ek=[]
        mr=mat('skirt',renk,.95,var=.18,vs=6,bump=.18,bs=28);ms=mat('sarik',sarik,.95,var=.15,vs=9,bump=.5,bs=30);mk=mat('kusak',[c*.45 for c in renk],.9,bump=.4);R=random.Random(seed);p1,p2=R.random()*6,R.random()*6
        lathe([(.31,.03),(.30,.12),(.275,.4),(.235,.72),(.195,.94),(.19,1.05),(.21,1.18),(.20,1.30),(.13,1.40),(.06,1.45)],mr,E,72,lambda a,z,t:max(0,1-t*1.5)*(.07*math.sin(11*a+p1)+.05*math.sin(6*a+p2)),sq=(1,.74))
        lathe([(.20,.93),(.212,.96),(.212,1.02),(.20,1.05)],mk,E,40,sq=(1,.76))
        k.ayak=[]
        for s in(-1,1):k.ayak.append(sph((s*.09,.03,.03),.065,mat('sandal',(.12,.06,.03),.7),E,(.8,1.6,.7)))
        if aba:
            ma=mat('shawl',aba,.95,var=.3,vs=7,bump=.25,bs=28);v=[];f=[];M=18
            for j in range(M+1):
                t=j/M;w=.215+.15*t;z=1.415-1.20*t
                for i in range(17):
                    u=i/8-1;a=u*(1.75-.35*t);rr=(.115+.125*min(1,t/.13)**.5+.12*t);v.append((math.sin(a)*rr*1.02,-math.cos(a)*rr*.80,z-.06*abs(u)*(1-t)+.10*t*u*u))
            for j in range(M):
                for i in range(16):f.append((j*17+i,j*17+i+1,j*17+18+i,j*17+17+i))
            o=mesh(v,f,ma,E,True);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.018
        H=k.H=emp(E,(0,0,1.44));hs=.98 if not cocuk else 1.25;H.scale=(hs,)*3;cyl((0,0,.02),.045,.1,SKIN if not nur else NURM,par=H);yuz(H,None if cocuk or pece else sakal,nur,ek)
        if cocuk and nur:sph((0,-.01,.215),.10,ms,H,(1,1,.62))
        elif cocuk:sph((0,-.02,.165),.108,mat('sac',(.018,.012,.009),.8),H,(.97,1,1));sph((0,-.005,.225),.092,ms,H,(1,1,.55))
        else:
            sph((0,-.012,.20),.112,ms,H,(1,1.05,.80));tor((0,-.005,.205),.103,.036,ms,'z',H).rotation_euler=(.12,.10,0);tor((0,-.005,.235),.092,.033,ms,'z',H).rotation_euler=(-.06,-.14,0);sph((0,-.115,.02),.085,ms,H,(1.05,.42,1.9))
        if pece:sph((0,.02,.09),.113,ms,H,(1,1.02,.72))
        k.kol=[]
        for s in(-1,1):
            a=emp(E,(s*.195,0,1.29));limb(a,.066,.068,.27,mr);e=emp(a,(0,0,-.27));limb(e,.078,.058,.23,mr);sph((0,0,-.27),.042,SKIN if not nur else SKIN,e,(.85,.5,1.25));k.kol.append((a,e,s))
        bpy.context.view_layer.update();k.kum=[]
        for o in list(E.children):
            if o.type!='MESH':continue
            bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
            if o.modifiers:bpy.ops.object.convert(target='MESH')
            ad=o.data.materials[0].name.split('.')[0]
            if ad in('skirt','shawl'):
                n=len(o.data.vertices);c=np.empty(n*3,'f4');o.data.vertices.foreach_get('co',c);k.kum.append((o,c.reshape(-1,3),'e' if ad=='skirt' else 'c'))
        k.hep=alt(E)+ek;k.gizle()
    def ac(k,g):
        for a,e,s in k.kol:a.rotation_euler=(.35*g,-s*(.06+1.15*g),0);e.rotation_euler=(.25,0,s*.3*g)
    def bas(k,x=0,z=0):k.H.rotation_euler=(x,0,z)
def nur_yuz(kd):
    """Hz. Hatice gibi saygı duyulan hanımlar: yüz nur."""
    for o in kd.E.children:
        if o.type=='MESH' and o.data.materials[0].name.startswith('skin'):o.data=o.data.copy();o.data.materials[0]=NURM
    for o in list(kd.hep):
        if o.type=='MESH' and o.data.materials[0].name.startswith('black') and o.location.z>1.4:kd.hep.remove(o);o.hide_render=True
    h=isik_levha(HALO,.40);HALOLAR.append((h,kd));kd.hep.append(h)
def halolar():
    bpy.context.view_layer.update()
    for h,H in HALOLAR:
        if h.hide_render:continue
        w=(H.E.matrix_world@Vector((0,.03,1.58))) if isinstance(H,Kadin) else (H.matrix_world@Vector((0,0,.13)));d=(cam.location-w).normalized();h.location=w+d*.16;h.rotation_euler=cam.rotation_euler
class Nur:
    """Peygamber Efendimiz: yalnızca nur, insan şekli YOK (yuvarlak ışık)."""
    def __init__(k):k.a=isik_levha(BNUR,1.0);k.b=isik_levha(BNUR2,2.6);k.l=light('POINT',(0,0,0),0,(1,.80,.50),.5);k.hep=[k.a,k.b,k.l];k.gizle()
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
    def dur(k,x,y,z,t,g=1.):
        k.gizle(False);p=1+.05*math.sin(1.7*t)+.03*math.sin(2.9*t);z+=.04*math.sin(.8*t)
        for o,r in((k.a,.95),(k.b,2.6)):o.location=(x,y,z);o.rotation_euler=cam.rotation_euler;o.scale=(r*p*g,)*3
        k.b.location=Vector((x,y,z))+(Vector((x,y,z))-cam.location).normalized()*.06  # iki levha aynı düzlemde olursa biri kaybolur
        k.l.location=(x,y,z);k.l.data.energy=420*g*p
class Hayvan:
    """tur: deve | at"""
    def __init__(k,tur='deve',renk=None,seed=0,semer=None):
        k.tur=tur;R=k.R=emp(None,(0,0,0));k.s=seed;d=tur=='deve';renk=renk or ((.40,.25,.13) if d else (.13,.055,.025));m=mat('post',renk,.9,var=.2,vs=3,bump=.4,bs=30);G=k.G=emp(R,(0,0,0));t=[]
        def e(c,r):t.append(sph(c,1,m,None,r))
        if d:
            e((0,0,1.55),(.36,.88,.43));e((0,-.05,1.93),(.24,.40,.40));e((0,.55,1.55),(.30,.42,.42));e((0,-.6,1.5),(.31,.4,.38))
            for i,(y,z,r) in enumerate(((.85,1.60,.24),(1.03,1.56,.20),(1.20,1.60,.17),(1.33,1.74,.145),(1.42,1.92,.13),(1.48,2.10,.12))):e((0,y,z),(r*.8,r*1.1,r*1.15))
            e((0,1.60,2.24),(.105,.19,.115));e((0,1.78,2.19),(.075,.15,.082));bz=1.45;L1,L2=.72,.70;hx,hf,hb=.19,.60,-.58;r1,r2,r3=.13,.075,.052
        else:
            e((0,0,1.16),(.26,.70,.31));e((0,.48,1.18),(.25,.33,.33));e((0,-.5,1.20),(.27,.33,.32))
            for y,z,r in((.72,1.32,.23),(.86,1.48,.19),(.97,1.63,.155),(1.05,1.75,.135)):e((0,y,z),(r*.62,r*1.05,r*1.1))
            e((0,1.17,1.77),(.095,.20,.12));e((0,1.35,1.66),(.068,.17,.082));bz=1.05;L1,L2=.52,.50;hx,hf,hb=.14,.46,-.50;r1,r2,r3=.105,.055,.036
        bpy.ops.object.select_all(action='DESELECT')
        for o in t:o.select_set(True)
        bpy.context.view_layer.objects.active=t[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();b=bpy.context.object
        q=b.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.045;q.use_smooth_shade=True;q=b.modifiers.new('s','SMOOTH');q.iterations=7;q.factor=.6;bpy.ops.object.convert(target='MESH');b.parent=G
        for p in b.data.polygons:p.use_smooth=True
        hx_=(1.55,2.33) if d else (1.12,1.90)
        for s in(-1,1):sph((s*(.07 if d else .055),hx_[0],hx_[1]),.035,m,G,(.6,.6,1.6));sph((s*(.092 if d else .082),hx_[0]+.10,hx_[1]-.08),.018,BLACK,G)
        ky=mat('kuyruk',[c*.45 for c in renk],.95,bump=.6,bs=30);k.kuy=emp(G,(0,-.9 if d else -.8,1.6 if d else 1.36))
        if d:cyl((0,-.03,-.35),.035,.7,m,par=k.kuy,r2=.05);sph((0,-.03,-.72),.07,ky,k.kuy,(1,1,1.7))
        else:
            for i in range(5):sph((0,-.06*i-.04,-.13*i),.085-.008*i,ky,k.kuy,(.8,1,1.5))
            for i in range(9):sph((0,.62+.052*i,1.52+.053*i),.075,ky,G,(.45,1.1,1.5))
        if semer:
            mh=seritli('sm',semer,(.55,.42,.22),3,'Z')
            if d:sph((0,-.05,1.80),1,mh,G,(.40,.52,.36));cyl((0,-.05,2.22),.24,.12,AHSAP,par=G,r2=.20)
            else:sph((0,-.05,1.28),1,mh,G,(.30,.36,.26))
        k.B=[]
        for i,(s,y) in enumerate(((-1,hf),(1,hf),(-1,hb),(1,hb))):
            h=emp(G,(s*hx,y,bz));limb(h,r2,r1,L1,m);z=emp(h,(0,0,-L1));limb(z,r3,r2*.95,L2,m)
            if d:sph((0,.03,-L2),.10,m,z,(1,1.25,.5))
            else:cyl((0,.01,-L2-.02),.062,.09,BLACK,par=z,r2=.05)
            k.B.append((h,z,s,i<2))
        k.hep=alt(R);k.gizle();k.sirt=(1.98 if d else 1.33);k.by=L1+L2-bz
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
    def git(k,x,y,rz,faz,w,kos=0.,z=0.,egim=0.):
        k.gizle(False);d=k.tur=='deve';yay=(.025+.10*kos)*w*math.sin(faz*(2 if not kos else 1)+.6);k.R.location=(x,y,z+yay+.02);k.R.rotation_euler=(egim+.07*kos*w*math.sin(faz+1.6),0,rz);k.yay=yay
        for i,(h,b,s,on) in enumerate(k.B):
            if kos>.5 and not d:q=faz+(0 if on else pi*.95)+(.45 if s>0 else 0);A,D=.72,1.35
            elif d:q=faz+(0 if s>0 else pi)+(0 if on else .35);A,D=.34+.18*kos,.65+.3*kos
            else:q=faz+(0 if s>0 else pi)+(0 if on else pi*.5);A,D=.36,.7
            h.rotation_euler=(w*(A*math.sin(q)+(.05 if on else -.02)),0,0);b.rotation_euler=(-w*(.06+D*max(0,math.cos(q))),0,0)
        k.kuy.rotation_euler=(-.25-.9*kos*w+.1*math.sin(faz),.15*math.sin(faz*.5),0)
    def bin(k,p,t,ruzgar=1.,yon=0.):
        """p kişisini sırtına oturtur."""
        x,y,z=k.R.location;rz=k.R.rotation_euler.z;o=-.05;p.dur(x-math.sin(rz)*o,y+math.cos(rz)*o,rz+yon,t,z=z+k.sirt-.90*p.h,ruzgar=ruzgar);p.uzat(1,None,.75,.75,.15)
        for a in p.ayak:a.hide_render=True
