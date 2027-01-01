"""Yatay (1920x1080) uzun videolar: parlama, renk, hafif gren, sade başlık."""
import cv2,json,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
KOK=pathlib.Path(__file__).resolve().parent.parent;W,H=1920,1080
FN=str(KOK/'fontlar/CrimsonText-SemiBold.ttf');FR=str(KOK/'fontlar/CrimsonText-Regular.ttf')
def txt(items):
    """items: [yazı, x, y, boy, renk, kalın, hiza]"""
    im=Image.new('RGBA',(W,H),(0,0,0,0));sh=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);q=ImageDraw.Draw(sh)
    for s,x,y,b,c,k,h in items:F=ImageFont.truetype(FN if k else FR,b);q.text((x,y+3),s,font=F,fill=255,anchor=h,stroke_width=4);d.text((x,y),s,font=F,fill=tuple(c),anchor=h)
    a=np.asarray(im).astype('f4');s=cv2.GaussianBlur(np.asarray(sh).astype('f4')/255,(0,0),10)*.7;al=a[...,3]/255;return a[...,[2,1,0]],al,np.clip(s,0,1)*(1-al)
yy,xx=np.mgrid[:H,:W].astype('f4');VIG=(1-.34*np.clip(((xx/W-.5)/.62)**2*.7+((yy/H-.5)/.62)**2*.5,0,1))[...,None]
R=np.random.default_rng(3);gn=[R.normal(0,1.4,(H//2,W//2)).astype('f4') for _ in range(6)]
class Film:
    def __init__(f,ad,sure):
        x=json.load(open(KOK/f'motor3b/filmler/{ad}.json',encoding='utf8'));f.sure=sure;f.Y=[(a,b,txt(i)) for a,b,i in x['yazi']]
    def kare(f,im,t):
        x=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4');x+=.35*(x-cv2.GaussianBlur(x,(0,0),1.4))
        s=cv2.resize(x,(480,270),interpolation=3);h=s*np.clip((s[...,2:3]-200)/55,0,1)*np.array([.5,.76,1.],'f4')
        b=cv2.resize(.35*cv2.GaussianBlur(h,(0,0),4)+.45*cv2.GaussianBlur(h,(0,0),14)+.5*cv2.GaussianBlur(h,(0,0),40),(W,H))
        x=255-(255-np.clip(x,0,255))*(1-np.clip(b,0,255)/255);x=255*(np.clip(x,0,255)/255)**.94*VIG;g=x.mean(2,keepdims=True);x=g+(x-g)*1.08+cv2.resize(gn[int(t*30)%6],(W,H))[...,None]
        for a,b,(c,al,sh) in f.Y:
            if a<=t<=b:k=min(1,(t-a)/.7,(b-t)/.6);x*=1-(sh*k)[...,None];k=(al*k)[...,None];x=x*(1-k)+c*k
        x*=min(1,max(0,t/.9),max(0,(f.sure-t)/1.4));return np.clip(x,0,255).astype('u1')
