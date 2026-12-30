"""Gerçekçi insanlar (MakeHuman CC0 modeli). kisi/<ad>.blend + kisi/<ad>_<klip>.npz; anadolu.py'den sonra yüklenir."""
from mathutils import Matrix
class Gercek:
    def __init__(k,ad,yol):
        k.R=emp(None,(0,0,0));k.P=[];k.K=[];k.hep=[];k.klip={}
        with bpy.data.libraries.load(f'{yol}/{ad}.blend') as (a,b):b.objects=a.objects
        for o in b.objects:
            C.objects.link(o);o.parent=k.R;o['g']='DIS';k.hep.append(o)
            (k.K if 'kemik' in o else k.P).append(o)
        k.yol,k.ad=yol,ad;d=np.load(f'{yol}/{ad}_ek.npz');k.goz=(d['ix'],d['d']);k.gizle()
    def al(k,a):
        if a not in k.klip:d=np.load(f'{k.yol}/{k.ad}_{a}.npz');k.klip[a]={n:d[n] for n in d.files}
        return k.klip[a]
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h
    def oyna(k,klip,f,x,y,rz,z=0.,t=0.,kirp=True):
        """f: döngü sayısı (kesirli)."""
        c=k.al(klip);k.gizle(False);k.R.location=(x,y,z);k.R.rotation_euler=(0,0,rz+pi)
        n=len(c['v_govde']);q=(f%1)*n;i=int(q)%n;j=(i+1)%n;w=q-int(q);KM={a[2:]:Matrix((v[i]*(1-w)+v[j]*w).tolist()) for a,v in c.items() if a[:2]=='k_'}
        for o in k.P:
            if 'v_'+o['ad'] not in c:o.hide_render=True;continue
            v=c['v_'+o['ad']];p=(v[i]*(1-w)+v[j]*w)/15000.
            if o['ad']=='govde' and kirp:
                g=max(0,1-abs(((t+1.1)%3.3)-.09)/.085)
                if g>0:p=p.astype('f4');p[k.goz[0]]+=g**.6*k.goz[1]@np.array(KM['head'])[:3,:3].T
            o.data.vertices.foreach_set('co',p.astype('f4').ravel());o.data.update()
        for o in k.K:o.matrix_basis=KM[o['kemik']]
    def yuru(k,x0,y0,rz,d,z=None,t=0.,**a):
        """başlangıçtan d metre yürümüş; adım yolla eşleşir."""
        x,y=x0-math.sin(rz)*d,y0+math.cos(rz)*d;k.oyna('yuru',d/float(k.al('yuru')['HIZ']),x,y,rz,zb(x,y) if z is None else z,t,**a);return x,y
