"""Hareketli insanlar: yürüme, koşma, el sallama, sarılma, rüzgârda kumaş. Yüzleri +Y yönüne bakar."""
import numpy as np
pi=math.pi
def emp(par,loc):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.parent=par;e.location=loc;return e
def limb(par,r1,r2,L,m):
    cyl((0,0,-L/2),r1,L,m,par=par,r2=r2);sph((0,0,0),max(r1,r2),m,par)
def alt(E):
    o=[]
    for c in E.children:o.append(c);o+=alt(c)
    return o
class Kadin:
    def __init__(k,sal,etek,h=1,seed=0):
        E=k.E=woman(0,0,0,sal,etek,h,0,seed);k.h=h;k.s=seed
        k.ayak=[c for c in E.children if c.data.materials[0].name.startswith('black')]
        sph((0,.05,1.565),.088,SKIN,E,(.9,.95,1.25));[sph((q*.034,.128,1.585),.010,BLACK,E) for q in(-1,1)] if 'YERLER' in globals() else 0;sph((0,.135,1.555),.018,SKIN,E,(.9,1.2,1.5))
        m=mat('kol',[c*.92 for c in sal],.9,var=.3,vs=7,bump=.5,bs=35);k.kol=[]
        for s in(-1,1):
            a=emp(E,(s*.19,0,1.24));limb(a,.062,.075,.27,m);e=emp(a,(0,0,-.27));limb(e,.045,.058,.23,m);sph((0,0,-.275),.043,SKIN,e,(.85,.45,1.3));k.kol.append((a,e,s))
        bpy.context.view_layer.update();k.kum=[]
        for o in list(E.children):
            if o.type!='MESH' or o.data.materials[0].name.split('.')[0] not in('shawl','skirt'):continue
            bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
            if o.modifiers:bpy.ops.object.convert(target='MESH')
            n=len(o.data.vertices);c=np.empty(n*3,'f4');o.data.vertices.foreach_get('co',c);c=c.reshape(-1,3)
            k.kum.append((o,c,'e' if o.data.materials[0].name.startswith('skirt') else 'u' if c[:,2].max()<1.1 else 's'))
        k.hep=alt(E);k.gizle()
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
    def dur(k,x,y,rz,t,z=PZ,ruzgar=1.,faz=None,w=0.,egil=0.):
        """w: yürüme gücü 0-1, faz: adım açısı"""
        k.gizle(False);E=k.E;faz=faz or 0
        E.location=(x,y,z+.018*w*abs(math.sin(faz)));E.rotation_euler=(-.05*w-egil,0,rz+.03*w*math.sin(faz))
        for i,f in enumerate(k.ayak):
            q=faz+i*pi;f.location.y=.03+.16*w*math.sin(q);f.location.z=.03+.06*w*max(0,math.cos(q))
        for a,e,s in k.kol:a.rotation_euler=(.28*w*math.sin(faz+(pi if s>0 else 0)),-s*.06,0);e.rotation_euler=(.25,0,0)
        i=k.s
        for o,c,tur in k.kum:
            X,Y,Z=c.T
            if tur=='e':q=np.clip((.95-Z)/.95,0,1)**1.5;ax,ay=.05*q,.07*q
            elif tur=='u':q=np.clip((.98-Z)/.46,0,1);ax,ay=.09*q,.13*q
            elif tur=='c':q=np.clip((1.36-Z)/1.15,0,1)**1.4;ax,ay=.045*q,.17*q  # aba
            else:q=np.clip((1.15-Z)/.45,0,1);ax,ay=.018*q,.03*q
            ax=ax*ruzgar;ay=ay*ruzgar;ph=6.5*t+i*2-7*Z+3*X
            on=np.where((Y<0)|((tur=='u')|(tur=='c')),1,.35)
            n=np.stack([X+ax*np.sin(ph)-ax*.5+.02*math.sin(1.1*t+i*1.7)*np.clip(Z-.3,0,2),Y-ay*(.75+.6*np.sin(ph*.93+1.1+X*6))*on,Z],1)
            if w and tur=='e':  # adım atarken etek öne-arkaya açılır
                h=np.clip((.9-Z)/.9,0,1)**1.3;n[:,1]+=w*.13*h*np.sin(faz+np.where(X>0,pi,0))*np.clip(np.abs(X)*6,0,1);n[:,2]+=w*.02*h
            o.data.vertices.foreach_set('co',n.astype('f4').ravel());o.data.update()
    def salla(k,t,g=1,taraf=1,hiz=5.6):
        for a,e,s in k.kol:
            if s==taraf:a.rotation_euler=(.25*g,s*(-.25-g*2.0-.06*math.sin(hiz*t)),0);e.rotation_euler=(0,-s*g*(.45+.42*math.sin(hiz*t)),0)
    def uzat(k,g,taraf=None,yuk=1.35,dirsek=.35,ic=0.):
        for a,e,s in k.kol:
            if taraf in(None,s):a.rotation_euler=(yuk*g,0,s*ic*g);e.rotation_euler=(dirsek*g,0,s*ic*1.6*g)
class Erkek:
    """tur: cocuk | asker | postaci | yasli"""
    def __init__(k,tur='asker',seed=0,olcek=None):
        ck,pn,sk={'cocuk':((.10,.065,.035),(.035,.035,.045),(.05,.045,.04)),'asker':((.115,.105,.06),(.10,.09,.055),(.12,.11,.07)),
                  'postaci':((.035,.05,.10),(.03,.035,.05),(.03,.04,.08)),'yasli':((.09,.085,.08),(.05,.045,.04),(.10,.02,.02))}[tur]
        J=mat('ck',ck,.95,var=.3,vs=8,bump=.5,bs=40);Pn=mat('pn',pn,.9);K=mat('sp',sk,.95,bump=.4,snow=.2 if tur!='asker' else 0)
        B=k.B=emp(None,(0,0,0));sc=k.sc=olcek or {'cocuk':.92,'yasli':1.18}.get(tur,1.24);B.scale=(sc,)*3;G=k.G=emp(B,(0,0,.56));k.s=seed
        etek=-.07 if tur=='cocuk' else -.16
        lathe([(.18,etek),(.178,.04),(.165,.24),(.17,.39),(.15,.48),(.08,.53),(.05,.56)],J,G,48,lambda a,z,t:.03*(1-t)*math.sin(6*a),sq=(1,.7))
        hs=1 if tur=='cocuk' else .86
        H=k.H=emp(G,(0,0,.56));H.scale=(hs,)*3;SA=BLACK if tur!='yasli' else mat('ak',(.5,.5,.5),.9)
        cyl((0,0,.01),.045,.1,SKIN,par=H);sph((0,0,.13),.105,SKIN,H,(.92,1,1.1));sph((0,-.018,.15),.106,SA,H,(.95,1,1))
        sph((0,.105,.125),.02,SKIN,H,(.8,1,1.4))
        for s in(-1,1):sph((s*.036,.094,.15),.011,BLACK,H);box((s*.036,.101,.172),(.04,.012,.009),SA,H,0)
        if tur!='cocuk':box((0,.105,.088),(.075,.022,.018),SA,H,.006)
        if tur=='yasli':sph((0,.06,.045),.065,SA,H,(1,.8,1.2))
        if tur=='asker':
            sph((0,0,.215),.118,K,H,(1,1.1,.62));tor((0,0,.195),.112,.018,K,'z',H);box((0,-.15,.27),(.2,.12,.3),J,G,.03);box((0,.0,.05),(.36,.255,.045),mat('kemer',(.06,.03,.015),.5),G,.01)
        elif tur=='yasli':cyl((0,0,.235),.095,.1,K,par=H,r2=.08)
        else:sph((0,0,.225),.14,K,H,(1,1.05,.45));box((0,.13,.2),(.17,.1,.015),K,H,rot=(-.2,0,0))
        k.LG=[];k.AR=[]
        for s in(-1,1):
            h=emp(G,(s*.075,0,0));limb(h,.062,.078,.27,Pn);d=emp(h,(0,0,-.27));limb(d,.05,.06,.25,Pn);sph((0,.04,-.265),.062,BLACK,d,(.85,1.6,.8));k.LG.append((h,d,s))
            a=emp(G,(s*.17,0,.44));limb(a,.046,.056,.22,J);e=emp(a,(0,0,-.22));limb(e,.038,.046,.19,J);sph((0,0,-.22),.04,SKIN,e);k.AR.append((a,e,s))
        k.hep=alt(B);k.gizle()
    def ekle(k,par,*o):
        for x in o:x.parent=par;k.hep.append(x)
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
    def git(k,x,y,rz,faz,w,kos=0.,z=PZ,t=0.):
        """w: güç 0-1, kos: 0 yürüyüş 1 koşu"""
        k.gizle(False);A=.46+.32*kos;D=.75+.6*kos;c=k.sc
        k.B.location=(x,y,z+c*(.022+.027*kos)*w*abs(math.sin(faz))-.02*w*kos);k.B.rotation_euler=(-(.03+.17*kos)*w,0,rz)
        for h,d,s in k.LG:
            q=faz+(0 if s>0 else pi);h.rotation_euler=(w*(A*math.sin(q)+.1),0,0);d.rotation_euler=(-w*(.1+D*max(0,math.cos(q))),0,0)
        for a,e,s in k.AR:
            q=faz+(pi if s>0 else 0);a.rotation_euler=(w*(.42+.33*kos)*math.sin(q),-s*.13,0);e.rotation_euler=(w*(.35+1.1*kos)+.12,0,0)
        k.G.rotation_euler=(0,0,.02*math.sin(1.3*t+k.s));k.H.rotation_euler=(.03*math.sin(.9*t+k.s*2),0,.10*math.sin(.6*t+k.s*1.3)*(1-w))
    def salla(k,t,g=1,taraf=1,hiz=9.):
        for a,e,s in k.AR:
            if s==taraf:a.rotation_euler=(0,s*(-.13-g*2.35),0);e.rotation_euler=(0,-s*g*(.35+.45*math.sin(hiz*t)),0)
    def uzat(k,g,taraf=None,yuk=1.35,dirsek=.35,ic=0.):
        for a,e,s in k.AR:
            if taraf in(None,s):a.rotation_euler=(yuk*g,-s*.1*(1-g),s*ic*g);e.rotation_euler=(dirsek*g+.12*(1-g),0,s*ic*1.6*g)
