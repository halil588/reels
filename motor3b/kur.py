"""Ham 3B kareye ışık parlaması, kar, yazı ekler (1080x1920)."""
import cv2,json,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
KOK=pathlib.Path(__file__).resolve().parent.parent;W,H=1080,1920
FN=str(KOK/'fontlar/CrimsonText-SemiBold.ttf');FR=str(KOK/'fontlar/CrimsonText-Regular.ttf');G=(255,221,150);BY=(255,255,255)
def txt(items):
    im=Image.new('RGBA',(W,H),(0,0,0,0));sh=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);q=ImageDraw.Draw(sh)
    for s,y,sz,c,f in items:
        F=ImageFont.truetype(f,sz);q.text((W/2,y+3),s,font=F,fill=255,anchor='mm',stroke_width=4);d.text((W/2,y),s,font=F,fill=c,anchor='mm')
    a=np.asarray(im).astype('f4');s=cv2.GaussianBlur(np.asarray(sh).astype('f4')/255,(0,0),9)*.75;al=a[...,3]/255
    r=np.where((al>0).any(1)|(s>.01).any(1))[0];y=slice(r[0],r[-1]+1);return y,a[y][...,[2,1,0]],al[y],(np.clip(s,0,1)*(1-al))[y]
def bol(s,sz,en=900):
    """Satırları mümkün olduğunca eşit böler."""
    F=ImageFont.truetype(FN,sz);k=s.split();g=F.getlength
    for n in range(1,6):
        iyi=None
        def dene(i,n,l):
            nonlocal iyi
            if n==1:
                l=l+[' '.join(k[i:])];m=max(map(g,l))
                if m<=en and (iyi is None or m<iyi[0]):iyi=(m,l)
                return
            for j in range(i+1,len(k)-n+2):
                p=' '.join(k[i:j])
                if g(p)<=en:dene(j,n-1,l+[p])
        dene(0,n,[])
        if iyi:return iyi[1]
R=np.random.default_rng(3);N=900;sx,sy,sz=R.random(N),R.random(N),R.uniform(1,9,N);ph=R.random(N)*6.28
def kar(t,toz=False):
    m=np.zeros((H//2,W//2),'f4');bk=m.copy()
    for i in range(N):
        if toz and i%5:continue
        z=sz[i];v=.30/z;dy,dx=(.10*np.sin(ph[i]),.45) if toz else (1.1,-.35)
        y=((sy[i]+t*v*dy)%1.1-.05)*H/2;x=((sx[i]+t*v*dx+.012*np.sin(t*1.4+ph[i]))%1.1-.05)*W/2
        r=max(.55,3.6/z);cv2.circle(m if z>1.4 else bk,(int(x*16),int(y*16)),int((r if z>1.4 else 7)*16),float((.75 if z>1.4 else .26)*(1 if r>.7 else .55)),-1,cv2.LINE_AA,4)
    return cv2.resize(cv2.GaussianBlur(m,(0,0),.8)+cv2.GaussianBlur(bk,(0,0),3),(W,H))
yy,xx=np.mgrid[:H,:W].astype('f4');VIG=(1-.38*np.clip((((xx/W-.5)/.75)**2+((yy/H-.52)/.8)**2),0,1))[...,None]*(1-.30*np.clip(1-yy/(H*.42),0,1))[...,None]
gn=[R.normal(0,1.5,(H//2,W//2)).astype('f4') for _ in range(6)]
class Film:
    def __init__(f,ad,sure):
        x=json.load(open(KOK/f'motor3b/filmler/{ad}.json',encoding='utf8'));f.sure=sure;Z=x['zaman'];n=len(Z);f.toz=x.get('hava') in('toz','yok');f.tane=x.get('hava')!='yok';f.us=x.get('ust_karart',0);f.ad=txt([('Alsancak Halil İbrahim',262,36,(235,235,235),FR)]);f.Y=[]
        for i,(m,(a,b)) in enumerate(zip(x['metin'],Z)):
            bit=min(b+.6,Z[i+1][0]-.1 if i+1<n else 1e9)
            if i==0:l=bol(x['kanca'],92,960);it=[(s,360+98*j,92,G,FN) for j,s in enumerate(l)]+[(x.get('altsatir') or x['alt']+' türküsünün hikâyesi',345+98*len(l),44,BY,FR)];a=.35
            else:it=[(s,345+72*j,60,G if i==n-1 else BY,FN) for j,s in enumerate(bol(m,60))]
            if i==n-1:it.append((x['kaynak'],1800,32,(225,225,225),FR))
            f.Y.append((a-.05,bit,txt(it)))
        f.Y.append((x['kapanis'],sure+1,txt([(x.get('kapak') or x['alt'],400,x.get('kapak_boy',150),G,FN),(x['bitis'][0],515,52,BY,FR),(x['bitis'][1],590,44,BY,FR)])))
    def yaz(f,x,T,a):
        y,c,al,s=T;x[y]=x[y]*(1-(s*a)[...,None]);k=(al*a)[...,None];x[y]=x[y]*(1-k)+c*k
    def kare(f,im,t):
        x=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4');x+=.45*(x-cv2.GaussianBlur(x,(0,0),1.4))
        s=cv2.resize(x,(270,480),interpolation=3);e=235 if f.toz else 190;h=s*np.clip((s[...,2:3]-e)/(20 if f.toz else 60),0,1)*np.array([.55,.78,1.],'f4')
        b=.40*cv2.GaussianBlur(h,(0,0),4)+.55*cv2.GaussianBlur(h,(0,0),14)+.75*cv2.GaussianBlur(h,(0,0),42)
        b=cv2.resize(b,(W,H))*(1+.03*np.sin(t*9)+.02*np.sin(t*23));x=255-(255-np.clip(x,0,255))*(1-np.clip(b,0,255)/255)
        x=255*(np.clip(x,0,255)/255)**.90*(VIG**.55 if f.toz else VIG)
        if f.toz:g=x.mean(2,keepdims=True);x=g+(x-g)*1.16
        x*=1-f.us*np.clip(1-np.abs(yy[...,None]/H-.21)/.24,0,1)
        q=kar(t,f.toz)[...,None]*(.42 if f.toz else .8)*f.tane;x=x*(1-q)+np.array([190,222,245] if f.toz else [245,238,230],'f4')*q+cv2.resize(gn[int(t*30)%6],(W,H))[...,None]
        f.yaz(x,f.ad,.9)
        for a,b,T in f.Y:
            if a<=t<=b:f.yaz(x,T,min(1,(t-a)/.35,(b-t)/.3))
        x*=min(1,max(0,t/.5+.25),max(0,(f.sure-t)/.8));return np.clip(x,0,255).astype('u1')
