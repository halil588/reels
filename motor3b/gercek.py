"""Gerçekçi insanlar (MakeHuman/MPFB CC0 modeli). kisi/<ad>.blend, <ad>_ek.npz, <ad>_<klip>.npz; anadolu.py'den sonra yüklenir."""
from mathutils import Matrix
import numpy as np
_KLIP={}
class Gercek:
    def __init__(k,ad,yol,renk=None,olcek=1.,faz=0.):
        """renk: {'entari':çarpan rgb,...} aynı kişiden farklı kıyafetli kopya."""
        k.R=emp(None,(0,0,0));k.R.scale=(olcek,)*3;k.B=[];k.K=[];k.U=[];k.hep=[];k.yol,k.ad,k.faz=yol,ad,faz;k.gizli=set()
        with bpy.data.libraries.load(f'{yol}/{ad}.blend') as (a,b):b.objects=a.objects
        for o in b.objects:
            C.objects.link(o);o.parent=k.R;o['g']='DIS';k.hep.append(o);(k.K if 'kemik' in o else k.B if 'lbs' in o else k.U).append(o)
        for n,c in (renk or {}).items():
            for m in {s.material for o in k.hep if o.type=='MESH' for s in o.material_slots if s.material.name.split('.')[0]==n}:
                for q in m.node_tree.nodes:
                    if q.type=='VALTORGB':
                        for e in q.color_ramp.elements:e.color=(*[min(1,x*y) for x,y in zip(e.color[:3],c)],1)
        d=np.load(f'{yol}/{ad}_ek.npz');k.goz=(d['ix'],d['d']);k.KE={b:i for i,b in enumerate(d['kemikler'].tolist())};k.LB={o['lbs']:(np.c_[d['V_'+o['lbs']],np.ones(len(d['V_'+o['lbs']]))],d['W_'+o['lbs']]/60000.) for o in k.B};k.M=None;k.gizle()
    def al(k,a):
        if (k.ad,a) not in _KLIP:d=np.load(f'{k.yol}/{k.ad}_{a}.npz');_KLIP[k.ad,a]={n:d[n] for n in d.files}
        return _KLIP[k.ad,a]
    def gizle(k,h=True):
        for o in k.hep:o.hide_render=h or o.name.split('.')[0][2:] in k.gizli
    def oyna(k,klip,t,x,y,rz,z=0.,kirp=True,egim=0.,karis=None):
        """t: klipte saniye (döngüler döner, tek seferlikler son karede kalır). karis=(klip,t,ağırlık): iki hareket arası geçiş."""
        def oku(klip,t):
            c=k.al(klip);n=len(c['kem']);q=(t*30)%n if c['dongu'] else min(max(0,t*30),n-1);i=int(q);j=(i+1)%n if c['dongu'] else min(i+1,n-1);w=q-i;U={}
            for o in k.U:
                a=o['ad']
                if 'v_'+a not in c:continue
                v=c['v_'+a];m=len(v);p=q/2;b=int(p);u=p-b;I=[(b+s)%m for s in(-1,0,1,2)] if c['dongu'] else [min(max(b+s,0),m-1) for s in(-1,0,1,2)]
                p0,p1,p2,p3=(v[s].astype('f4') for s in I);U[a]=(p1+.5*u*(p2-p0+u*(2*p0-5*p1+4*p2-p3+u*(3*(p1-p2)+p3-p0))))/15000.
            return c['kem'][i]*(1-w)+c['kem'][j]*w,U
        k.gizle(False);k.R.location=(x,y,z);k.R.rotation_euler=(egim,0,rz+pi);T,U=oku(klip,t)
        if karis and karis[2]>0:
            g=min(1,karis[2]);T2,U2=oku(karis[0],karis[1]);T=T*(1-g)+T2*g;U={a:U[a]*(1-g)+U2[a]*g for a in U if a in U2}
        k.T=T
        for o in k.B:
            V,W=k.LB[o['lbs']]
            if o['lbs']=='govde' and kirp:
                g=max(0,1-abs(((t+k.faz+1.1)%3.3)-.09)/.085)
                if g>0:V=V.copy();V[k.goz[0],:3]+=g**.6*k.goz[1]
            v=np.einsum('ij,jkl,il->ik',W,T,V)[:,:3];o.data.vertices.foreach_set('co',v.astype('f4').ravel());o.data.update()
        for o in k.U:
            if o['ad'] not in U:o.hide_render=True;continue
            o.data.vertices.foreach_set('co',U[o['ad']].astype('f4').ravel());o.data.update()
        for o in k.K:o.matrix_basis=Matrix(T[k.KE[o['kemik']]].tolist())
    def yuru(k,x0,y0,rz,d,z=None,**a):
        """başlangıçtan d metre yürümüş; adım yolla eşleşir."""
        x,y=x0-math.sin(rz)*d,y0+math.cos(rz)*d;c=k.al('yuru');k.oyna('yuru',d/k.R.scale[0]/float(c['HIZ'])*len(c['kem'])/30+k.faz,x,y,rz,zb(x,y) if z is None else z,**a);return x,y
    def el(k,s=1):
        """avuç içinin dünya yeri: s=1 kendi sağı."""
        b='hand_r' if s==1 else 'hand_l';w=k.LB['govde'];i=np.where(w[1][:,k.KE[b]]>.6)[0];v=np.einsum('ij,jkl,il->ik',w[1][i],k.T,w[0][i])[:,:3].mean(0);C_v=k.R;bpy.context.view_layer.update();return C_v.matrix_world@Vector(v.tolist())
