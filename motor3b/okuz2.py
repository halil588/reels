"""Gerçekçi öküz: tek parça deri, iskelet ağırlıkları, tel tel kısa tüy, örtü ve yük. gercek.py'den sonra yüklenir."""
class Okuz2:
    BAC=[(-1,.52,True,.25),(1,.52,True,.75),(-1,-.60,False,0.),(1,-.60,False,.5)]
    def __init__(k,tuy=70000):
        k.R=emp(None,(0,0,0));k.goster=None;t=[];M0=mat('okgecici',(.3,.2,.1),.9)
        def e(c,r,don=0.):o=sph(c,1,M0,None,r);o.rotation_euler=(don,0,0);t.append(o)
        def zin(P,R_,yas=1.):
            for (a,ra),(b,rb) in zip(zip(P,R_),zip(P[1:],R_[1:])):
                a,b=Vector(a),Vector(b);n=max(2,int((b-a).length/(min(ra,rb)*.45)))
                for i in range(n+1):q=i/n;r=ra+(rb-ra)*q;p=a.lerp(b,q);t.append(sph(p,1,M0,None,(r*yas,r,r)))
        # gövde
        e((0,.30,1.00),(.285,.46,.385));e((0,-.05,.965),(.325,.52,.375));e((0,-.42,1.02),(.295,.42,.345));e((0,.50,1.16),(.155,.34,.26));e((0,.60,.96),(.225,.24,.33));e((0,-.68,1.13),(.235,.26,.255));e((0,-.05,1.24),(.17,.62,.135));e((0,-.84,1.18),(.13,.12,.15))
        for s in(-1,1):
            e((s*.17,.50,.98),(.115,.21,.33),-.12);e((s*.185,-.62,.98),(.135,.25,.33),.10);e((s*.205,-.44,1.24),(.055,.075,.055));e((s*.10,-.86,1.17),(.045,.055,.05))
        # boyun, gerdan, baş
        zin([(0,.66,1.12),(0,.92,1.20),(0,1.14,1.27)],[.225,.180,.140],.68)
        zin([(0,.70,.86),(0,.88,.90),(0,1.06,1.03)],[.085,.075,.05],.45);e((0,.66,.78),(.045,.16,.13))
        e((0,1.24,1.315),(.118,.125,.115),-.5);e((0,1.33,1.225),(.108,.135,.115),-.6);zin([(0,1.36,1.18),(0,1.47,1.06),(0,1.545,.965)],[.092,.080,.078],1.0);e((0,1.36,1.10),(.062,.14,.085),-.85);e((0,1.575,.945),(.083,.052,.062),-.3)
        for s in(-1,1):e((s*.085,1.315,1.262),(.038,.045,.035));e((s*.075,1.33,1.12),(.035,.09,.075),-.8)
        for s,y,on,_ in k.BAC:
            x=s*.165
            if on:zin([(x,y+.02,.86),(x,y+.0,.62),(x,y+.02,.455),(x,y+.005,.40),(x,y,.22),(x,y+.005,.135),(x,y+.035,.075)],[.108,.074,.062,.052,.041,.050,.052])
            else:zin([(x,y+.05,.88),(x,y+.06,.70),(x,y-.075,.50),(x,y-.085,.44),(x,y-.03,.22),(x,y-.02,.135),(x,y+.015,.075)],[.135,.095,.066,.054,.043,.051,.052])
        bpy.ops.object.select_all(action='DESELECT')
        for o in t:o.select_set(True)
        bpy.context.view_layer.objects.active=t[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();b=bpy.context.object;q=b.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.020;q=b.modifiers.new('s','SMOOTH');q.iterations=9;q.factor=.55;bpy.ops.object.convert(target='MESH');b=bpy.context.object;b.data.materials.clear()
        V=np.array([a.co for a in b.data.vertices],'f4')
        for i,(x,y,z) in enumerate(V):  # kas ve kaburga izleri
            g=max(0,1-((y+.02)/.42)**2)*max(0,1-((z-1.0)/.30)**2);V[i,0]+=np.sign(x)*(.0055*math.sin(y*46)*g+.010*noise.noise((x*5,y*5,z*5)));V[i,2]+=.008*noise.noise((x*6,y*6,z*6+4))
        zm_=V[:,2].min()
        for i,(x,y,z) in enumerate(V):  # tırnak: düz taban, yayvan
            if z<.115:
                s,yy=min(((s,yy) for s,yy,_,_ in k.BAC),key=lambda a:abs(a[1]-y)+(a[0]*x<0));q=1-(z-zm_)/(.115-zm_);cx,cy=s*.165,yy+.03;f_=1+.30*q;V[i]=(cx+(x-cx)*f_,cy+(y-cy)*f_+.012*q,.115*(1-q)**1.25)
        b.data.vertices.foreach_set('co',V.ravel());b.data.update()
        for p in b.data.polygons:p.use_smooth=True
        # renk: gri-kahve, koyu ön, açık burun ve karın
        def renk(p):
            x,y,z=p;n_=.5+.5*noise.noise((x*2.2,y*2.2,z*2.2));c=np.array((.215,.125,.066))*(.72+.5*n_);ko=max(0,min(1,(y-.35)/.4))*max(0,min(1,(1.45-z)/.5))*.55+max(0,min(1,(.55-z)/.3))*.45;c=c*(1-ko)+np.array((.045,.028,.02))*ko
            if z<.95 and abs(y)<.5 and z>.55:c=c*.7+np.array((.34,.25,.16))*.3
            d=math.exp(-((y-1.53)/.055)**2) if y>1.40 else 0;c=c*(1-d)+np.array((.42,.35,.27))*d
            if y>1.575:c=np.array((.03,.022,.02))
            if z<.095:c=np.array((.05,.038,.028))
            return c
        k.V=np.c_[V,np.ones(len(V))];a=b.data.color_attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array([(*renk(p),1) for p in V],'f4').ravel())
        m=bpy.data.materials.new('okderi');n=nm(m);N=n.nodes.new;L=n.links.new;p=N('ShaderNodeBsdfPrincipled');at=N('ShaderNodeAttribute');at.attribute_name='renk';L(at.outputs['Color'],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.62;tc=N('ShaderNodeTexCoord');tx=N('ShaderNodeTexNoise');tx.inputs['Scale'].default_value=55;tx.inputs['Detail'].default_value=6;L(tc.outputs['Object'],tx.inputs['Vector']);bu=N('ShaderNodeBump');bu.inputs['Strength'].default_value=.4;bu.inputs['Distance'].default_value=.006;L(tx.outputs[0],bu.inputs['Height']);L(bu.outputs[0],p.inputs['Normal']);fog(n,p.outputs[0]);b.data.materials.append(m)
        b.parent=k.R;k.b=b;k.W=k.agir(V)
        # tüy
        me=b.data;me.calc_loop_triangles();T=np.array([tuple(q.vertices) for q in me.loop_triangles]);nn=np.array([q.normal for q in me.loop_triangles],'f4');R=np.random.default_rng(3);A_=V[T];al=np.linalg.norm(np.cross(A_[:,1]-A_[:,0],A_[:,2]-A_[:,0]),axis=1);o_=A_.mean(1);al*=(o_[:,2]>.10)*(o_[:,1]<1.565)*(1+1.5*(o_[:,1]>1.0));i=R.choice(len(T),tuy,p=al/al.sum());u=np.sqrt(R.random(tuy))[:,None];w=R.random(tuy)[:,None];K=A_[i,0]*(1-u)+A_[i,1]*u*(1-w)+A_[i,2]*u*w;N_=nn[i]
        ak=np.tile(np.array((0,-1,-.45),'f4'),(tuy,1));bk=K[:,1]>1.18;ak[bk]=(0,-.45,.9);bc=K[:,2]<.75;ak[bc]=(0,-.15,-1);ak+=R.normal(0,.22,(tuy,3));uz=R.uniform(.012,.021,tuy)[:,None]*np.where(K[:,1]>1.0,.75,1)[:,None]*(1+1.6*((K[:,1]>1.12)&(K[:,2]>1.36)))[:,None]
        P=np.zeros((tuy,4,3),'f4');P[:,0]=K-N_*.001
        for j in(1,2,3):d=N_*(.75-.2*j)+ak*(.35+.22*j);d/=np.linalg.norm(d,axis=1)[:,None];P[:,j]=P[:,j-1]+d*uz/3
        cu=bpy.data.hair_curves.new('oktuy');cu.add_curves([4]*tuy);ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([.00045,.0004,.0003,.0001],'f4'),tuy));ca=cu.attributes.new('renk','FLOAT_COLOR','CURVE');RK=np.array([renk(p) for p in K],'f4')*R.uniform(.75,1.3,(tuy,1));ca.data.foreach_set('color',np.c_[RK,np.ones(tuy)].astype('f4').ravel())
        hm=bpy.data.materials.new('oktuy');n=nm(hm);p=n.nodes.new('ShaderNodeBsdfPrincipled');at=n.nodes.new('ShaderNodeAttribute');at.attribute_name='renk';n.links.new(at.outputs['Color'],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.45;fog(n,p.outputs[0]);cu.materials.append(hm);h=bpy.data.objects.new('oktuy',cu);C.objects.link(h);h.parent=k.R;k.h=h;k.HP=np.c_[P.reshape(-1,3),np.ones(tuy*4)];k.HW=np.repeat(k.agir(K),4,0)
        # baş ekleri
        k.BA=emp(k.R,(0,0,0));bo=mat('boynuz2',(.36,.29,.19),.38,var=.5,vs=5,bump=.5,bs=60,stretch=(1,1,3));bu_=mat('burun2',(.028,.02,.018),.22,bump=.4,bs=90);gz=mat('okgoz',(.012,.007,.005),.04);kp=mat('okkapak',(.13,.078,.045),.7)
        for s in(-1,1):
            Q=[(s*.085,1.215,1.375),(s*.17,1.21,1.405),(s*.255,1.225,1.455),(s*.315,1.255,1.535),(s*.335,1.285,1.625),(s*.315,1.30,1.705)];r_=[.036,.034,.029,.022,.014,.004];v=[];f=[];n1=16
            cr=[Vector(q) for q in Q];L_=[]
            for a in range(len(cr)-1):
                p0,p1,p2,p3=cr[max(a-1,0)],cr[a],cr[a+1],cr[min(a+2,len(cr)-1)]
                for q in range(6):u_=q/6;L_.append((.5*((2*p1)+(p2-p0)*u_+(2*p0-5*p1+4*p2-p3)*u_*u_+(3*p1-p0-3*p2+p3)*u_**3),r_[a]+(r_[a+1]-r_[a])*u_))
            for a,(c_,rr) in enumerate(L_):
                d=(L_[min(a+1,len(L_)-1)][0]-L_[max(a-1,0)][0]).normalized();X=d.cross(Vector((0,1,0))).normalized();Y=d.cross(X);rr*=1+.05*math.sin(a*2.6)*(a<14)
                for q in range(n1):g=2*pi*q/n1;v.append(tuple(c_+X*rr*math.cos(g)+Y*rr*math.sin(g)))
            for a in range(len(L_)-1):
                for q in range(n1):f.append((a*n1+q,a*n1+(q+1)%n1,(a+1)*n1+(q+1)%n1,(a+1)*n1+q))
            mesh(v,f,bo,k.BA,True)
            v=[];f=[]  # kulak
            for a in range(9):
                q=a/8;w=.055*math.sin(pi*min(1,.14+q*.86))**.8
                for c_ in range(7):g=(c_/6-.5)*2;v.append((s*(.10+.175*q),1.185-.02*q+.028*(g*g)-.03*q*q,1.305-.055*q+w*g))
            for a in range(8):
                for c_ in range(6):f.append((a*7+c_,a*7+c_+1,a*7+c_+8,a*7+c_+7))
            o=mesh(v,f,mat('okkulak',(.12,.072,.045),.8,var=.3,vs=8),k.BA,True);q=o.modifiers.new('k','SOLIDIFY');q.thickness=.008
            sph((s*.0985,1.335,1.248),.0235,gz,k.BA,(.62,1.08,.88));o=tor((s*.1055,1.335,1.252),.0215,.0055,kp,'x',k.BA);o.scale=(1,1.12,.80);o=sph((s*.103,1.335,1.262),1,kp,k.BA,(.014,.027,.0095))
            o=sph((s*.041,1.612,.958),.012,BLACK,k.BA,(1.2,.55,.75))
        sph((0,1.592,.948),1,bu_,k.BA,(.074,.034,.047))
        for y,z,r in((1.45,1.075,.094),):o=tor((0,y,z),r,.008,IPM,'y',k.BA);o.rotation_euler[0]+=-.85
        k.KY=emp(k.R,(0,-.945,1.23));dm=mat('okkuy',(.13,.08,.05),.8,var=.3);cyl((0,-.02,-.33),.017,.68,dm,par=k.KY,r2=.032);R=np.random.default_rng(5);kp_=[]
        for q in range(900):
            g=R.uniform(0,6.28);r=.016*math.sqrt(R.random());x0,y0=r*math.cos(g),-.02+r*math.sin(g);z0=-.60+R.uniform(-.03,.06);l_=R.uniform(.16,.30);kp_+=[(x0,y0,z0),(x0*2.2,(y0+.02)*2.2-.02,z0-l_*.5),(x0*1.8+R.normal(0,.008),(y0+.02)*1.8-.02,z0-l_)]
        cu=bpy.data.hair_curves.new('okpus');cu.add_curves([3]*900);cu.attributes['position'].data.foreach_set('vector',np.array(kp_,'f4').ravel());ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([.0009,.0009,.0002],'f4'),900));cu.materials.append(mat('okpus',(.03,.02,.015),.6));o=bpy.data.objects.new('okpus',cu);C.objects.link(o);o.parent=k.KY
        # örtü: sırtın kendi biçiminden
        F=[tuple(q.vertices) for q in me.polygons];s_=[q for q in F if -.52<V[list(q)].mean(0)[1]<.30 and V[list(q)].mean(0)[2]>.98];ix=sorted({a for q in s_ for a in q});y_={a:i for i,a in enumerate(ix)};nv=np.array([me.vertices[a].normal for a in ix]);v=V[ix]+nv*.022
        for i,(x,y,z) in enumerate(v):v[i]+=nv[i]*.007*math.sin(y*30+x*4)*max(0,min(1,(1.30-z)/.2))
        o=mesh(v.tolist(),[tuple(y_[a] for a in q) for q in s_],seritli('ortu',(.23,.035,.025),(.32,.23,.12),3.,'Y'),k.R,True);q=o.modifiers.new('s','SMOOTH');q.iterations=6;q=o.modifiers.new('k','SOLIDIFY');q.thickness=.012;k.ortu=o
        k.YK=emp(k.R,(0,0,0));k.yuk={'alic':[],'bugday':[]};sp=mat('sepet2',(.25,.155,.075),.9,var=.4,vs=18,bump=1,bs=34,stretch=(1,1,3))
        for s in(-1,1):
            c=cuval(k.YK,(s*.50,-.10,.80),1.06,(0,s*.10,0));k.yuk['bugday']+=alt(c);e_=emp(k.YK,(s*.49,-.08,.86));lathe([(.0,0),(.17,.0),(.215,.18),(.235,.33),(.215,.335),(.19,.2),(.0,.18)],sp,e_,64,lambda a,z,t:.02*math.sin(20*a)+.012*math.sin(z*150),sq=(.85,1.15));R=np.random.default_rng(3+s);a=R.uniform(0,6.28,300);r=.20*np.sqrt(R.random(300));tn=taneler(np.stack([.85*r*np.cos(a),1.15*r*np.sin(a),.30+.09*(1-r/.2)+R.uniform(0,.02,300)],1),.019,ALICK,sd=5);tn.parent=e_;k.yuk['alic']+=alt(e_)
        for y in(-.24,.06):  # yük ipleri
            P_=[(s*.50*math.sin(g) if 0 else .50*math.sin(g),y,.98+.46*math.cos(g)) for g in np.linspace(-1.35,1.35,15) for s in(1,)]
            for a,c in zip(P_,P_[1:]):o=dal(a,c,.009,.009,IPM);o.parent=k.YK;k.yuk['bugday'].append(o);k.yuk['alic'].append(o)
        k.hep=alt(k.R);k.gizle()
        for o in k.hep:o['g']='DIS'
    HIP=[(-.165,.52,.92),(.165,.52,.92),(-.165,-.58,.94),(.165,-.58,.94)];DIZ=[.43,.43,.47,.47];BIL=[.13]*4
    def agir(k,V):
        """kemikler: 0 gövde, 1 boyun, 2 baş, 3.. her bacak için üst/alt/tırnak."""
        x,y,z=V[:,0],V[:,1],V[:,2];ss=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1));W=np.zeros((len(V),15),'f4');b=ss(.72,1.0,y)*(z>.6);h=ss(1.08,1.22,y);W[:,1]=b*(1-h);W[:,2]=b*h;kalan=1-b
        for i,(s,yy,on,_) in enumerate(k.BAC):
            l=ss(1.06,.70,-(-z)) if 0 else 1-ss(.70,1.06,z);l=l*ss(-.06,.09,x*s)*(1-ss(.24,.40,np.abs(y-yy)));l=np.where(z<.62,(x*s>0)*(np.abs(y-yy)<.4),l)*kalan;d=1-ss(k.DIZ[i]-.05,k.DIZ[i]+.05,z);t=1-ss(k.BIL[i]-.025,k.BIL[i]+.025,z);W[:,3+i*3]=l*(1-d);W[:,4+i*3]=l*d*(1-t);W[:,5+i*3]=l*d*t
        W[:,0]=np.maximum(0,1-W[:,1:].sum(1));return W/W.sum(1,keepdims=True)
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
        for a,l in k.yuk.items():
            for o in l:o.hide_render=True
        if k.goster:
            for o in k.yuk[k.goster]:o.hide_render=h
        k.ortu.hide_render=h
    def git(k,x,y,rz,faz,w=1.,z=0.,t=0.,bas=0.):
        """faz: adım döngüsü (radyan, 2pi = 1 tur); w 0 durur."""
        k.gizle(False);k.R.location=(x,y,z);k.R.rotation_euler=(0,0,rz);f=faz/(2*pi);don=lambda p,a:Matrix.Translation(p)@Matrix.Rotation(a,4,'X')@Matrix.Translation(-Vector(p));B=[None]*15;zg=.012*w*math.cos(4*pi*f)-.008*w;G=Matrix.Translation((.012*w*math.sin(2*pi*f),0,zg))@Matrix.Scale(1+.006*math.sin(1.7*t),4,(1,0,0));B[0]=G
        n=.05*w*math.sin(4*pi*f+.6)+.02*math.sin(.9*t)+bas;B[1]=G@don((0,.78,1.12),-n*.8);B[2]=B[1]@don((0,1.12,1.25),-n*.6)
        for i,(s,yy,on,fz) in enumerate(k.BAC):
            q=(f+fz)%1;du=.62
            if q<du:a=.30-.60*q/du;d=.05*math.sin(pi*q/du);c=0
            else:g=(q-du)/(1-du);a=-.30+.60*(g*g*(3-2*g));d=(.80 if on else .62)*math.sin(pi*g)**1.2;c=.55*math.sin(pi*min(1,g*1.25))
            a*=w;d*=w;c*=w;H=k.HIP[i];sg=-1
            U=G@don(H,a);D=U@don((H[0],yy+(.0 if on else -.08),k.DIZ[i]),-d if on else -d*.9);
            if not on:U=G@don(H,a+d*.45);D=U@don((H[0],yy-.08,k.DIZ[i]),-d*1.1)
            B[3+3*i]=U;B[4+3*i]=D;B[5+3*i]=D@don((H[0],yy,k.BIL[i]),-c-a*.6*(q<du))
        T=np.array([np.array(m) for m in B]);al_=np.where(k.V[:,2]<.03)[0];dz=np.einsum('ij,jkl,il->ik',k.W[al_],T,k.V[al_])[:,2].min();k.R.location.z=z-dz;p=np.einsum('ij,jkl,il->ik',k.W,T,k.V)[:,:3];o=k.b.data;o.vertices.foreach_set('co',p.astype('f4').ravel());o.update();h=np.einsum('ij,jkl,il->ik',k.HW,T,k.HP)[:,:3];k.h.data.attributes['position'].data.foreach_set('vector',h.astype('f4').ravel());k.h.data.update_tag()
        k.BA.matrix_basis=B[2];k.YK.matrix_basis=G@Matrix.Rotation(.02*w*math.sin(2*pi*f),4,'Y');k.ortu.matrix_basis=G;k.KY.matrix_basis=G@Matrix.Translation((0,-.945,1.23))@Matrix.Rotation(.10*math.sin(1.3*t),4,'Y')@Matrix.Rotation(-.06,4,'X');k.Bs=B[2]
    def agz(k):bpy.context.view_layer.update();return k.R.matrix_world@k.Bs@Vector((0,1.46,.97))
    TUR=1.02  # bir döngüde alınan yol (m)
