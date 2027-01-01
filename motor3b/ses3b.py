"""python ses3b.py <film> <anlatım.wav> <çıkış.wav>: anlatımın altına düdük, buhar, rüzgâr. Müzik boşluğu sessiz kalır."""
import sys,json,pathlib,numpy as np,scipy.io.wavfile as w
from scipy.signal import butter,sosfilt,fftconvolve
x=json.load(open(pathlib.Path(__file__).parent/f'filmler/{sys.argv[1]}.json',encoding='utf8'));r,a=w.read(sys.argv[2]);a=a/32768;n=len(a);t=np.arange(n)/r;R=np.random.default_rng(1);fx=np.zeros((n,2))
def bp(x,l,h):return sosfilt(butter(2,[l,h],'band',fs=r,output='sos'),x,axis=0)
z=bp(R.normal(size=(n,2)),90,600);fx+=z/z.std()*(x.get('taban',.008)*(1+.5*np.sin(.7*t)+.3*np.sin(1.9*t+1)))[:,None]
def koy(y,p,g,pan=.3):
    i=int(p*r);y=y[:max(0,n-i)];fx[i:i+len(y),0]+=y*g*(1-pan*.5);fx[i:i+len(y),1]+=y*g*(1+pan*.5)
def duduk(p,d,g,uzak=.6):
    m=int(d*r);q=np.arange(m)/r;y=np.zeros(m)
    for f,k in((311,1),(370,.9),(466,.8),(554,.55)):
        h=2*np.pi*np.cumsum(f*(1-.05*np.exp(-q/.12)-.03*np.clip((q-d+.5)/.5,0,1)+.002*np.sin(2*np.pi*5.2*q)))/r;y+=k*(np.sin(h)+.35*np.sin(2*h)+.14*np.sin(3*h))
    y=(y/3+.16*bp(R.normal(size=m),800,4000))*np.clip(q/.18,0,1)*np.clip((d-q)/.5,0,1)
    ir=R.normal(size=int(2.6*r))*np.exp(-np.arange(int(2.6*r))/r/.55);ir=bp(ir,200,2500);ir/=np.sqrt((ir**2).sum())
    k=fftconvolve(y,ir)*uzak;k[:m]+=y*(1-uzak);koy(k,p,g)
def cuf(p0,p1,d0,d1,g0,g1):
    p=p0
    while p<p1:
        k=(p-p0)/(p1-p0);m=int(.32*r);q=np.arange(m)/r;koy(bp(R.normal(size=m),110,1500)*np.clip(q/.015,0,1)*np.exp(-q/.085),p,g0+(g1-g0)*k);p+=d0+(d1-d0)*k
def tis(p,d,g):
    m=int(d*r);q=np.arange(m)/r;koy(bp(R.normal(size=m),2200,9000)*np.clip(q/.3,0,1)*np.clip((d-q)/1.2,0,1),p,g)
def at(p0,p1,g0,g1):  # dörtnal
    p=p0
    while p<p1:
        k=(p-p0)/(p1-p0);g=g0+(g1-g0)*k
        for d,a in((0,.8),(.09,.7),(.18,1.)):
            for h in range(3):
                m=int(.10*r);q=np.arange(m)/r;koy((np.sin(2*np.pi*(95-250*q)*q)+.35*bp(R.normal(size=m),200,1200))*np.exp(-q/.022),p+d+R.uniform(0,.12),g*a*.55,R.uniform(-.6,.6))
        p+=.42
def can(p0,p1,g,ara=1.1):  # deve çanı
    p=p0
    while p<p1:
        m=int(.9*r);q=np.arange(m)/r;f=R.choice((640,715));koy(sum(a*np.sin(2*np.pi*f*c*q)*np.exp(-q/d) for c,a,d in((1,1,.28),(2.41,.5,.14),(3.9,.3,.08)))*np.clip(q/.003,0,1),p,g*R.uniform(.6,1),R.uniform(-.5,.5));p+=ara*R.uniform(.8,1.2)
def kalabalik(p0,p1,g):  # uzaktan uğultu
    m=int((p1-p0)*r);q=np.arange(m)/r;y=np.zeros(m)
    for i in range(14):
        f=R.uniform(260,900);z=bp(R.normal(size=m),f*.8,f*1.25);y+=z/z.std()*np.clip(np.sin(2*np.pi*R.uniform(1.6,3.6)*q+R.uniform(0,6)),0,1)*np.clip(.5+np.sin(2*np.pi*R.uniform(.1,.3)*q+R.uniform(0,6)),0,1)
    koy(y/14*np.clip(q/.8,0,1)*np.clip((p1-p0-q)/.8,0,1),p0,g,0)
def ates(p0,p1,g):
    m=int((p1-p0)*r);q=np.arange(m)/r;z=bp(R.normal(size=m),120,700);y=z/z.std()*.3*(1+.4*np.sin(5*q))
    for i in range(int((p1-p0)*9)):
        j=int(R.uniform(0,m-2000));y[j:j+900]+=bp(R.normal(size=900),1500,7000)*np.exp(-np.arange(900)/140)*R.uniform(1,5)
    koy(y*np.clip(q/.4,0,1)*np.clip((p1-p0-q)/.5,0,1),p0,g,.1)
def esinti(p0,p1,g):
    m=int((p1-p0)*r);q=np.arange(m)/r;z=bp(R.normal(size=m),250,1100);koy(z/z.std()*(.6+.4*np.sin(1.3*q))*np.clip(q/1,0,1)*np.clip((p1-p0-q)/1,0,1),p0,g,0)
for e in x['efekt']:globals()[e[0]](*e[1:])
s=x['zaman'][-1][1];o=a+fx*np.clip((s+1.2-t)/1.2,0,1)[:,None];o*=min(1,.94/abs(o).max());w.write(sys.argv[3],r,(o*32767).astype('i2'))
