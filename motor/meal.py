"""Kur'an meali videosu: Arapça yazı + Türkçe meal, geceden sabaha manzara."""
import sys,subprocess,math,base64,pathlib,numpy as np,cv2
from playwright.sync_api import sync_playwright
W,H=1080,1920;FPS=30;OFF=0
K0=pathlib.Path(__file__).resolve().parent.parent
_f=lambda n:base64.b64encode((K0/'fontlar'/n).read_bytes()).decode()
FONT="".join(f"@font-face{{font-family:{a};font-weight:{w};font-style:{st};src:url(data:font/{t};base64,{_f(n)})}}" for a,w,st,t,n in(("Q",400,"normal","woff2","AmiriQuran.woff2"),("CT",400,"normal","ttf","CrimsonText-Regular.ttf"),("CT",400,"italic","ttf","CrimsonText-Italic.ttf"),("CT",600,"normal","ttf","CrimsonText-SemiBold.ttf")))
BESMELE="بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ"
D=0;L=[];foot=None
def hazirla(isx,S,sure):
    """yazı katmanlarını çizer"""
    global D,L,foot
    D=sure;st=[a-.25 for a,_ in S[1:]];en=st[1:]+[D-.5];A=isx['ayetler'];assert len(A)==len(st)
    items=[(-.6,st[0]-.3,BESMELE,isx['baslik'],'',isx.get('altbaslik',''))]+[(a,b-.3,x['arapca'],x['meal'],x.get('aciklama',''),f"{isx['baslik']}, {x['no']}. ayet") for a,b,x in zip(st,en,A)]
    L=[]
    dec=lambda pg:cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']);pg=b.new_page(viewport={'width':W,'height':1100})
        for a,e,x,y,z,n in items:
            pg.set_content(f"""<style>{FONT}body{{margin:0;text-align:center;color:#fff;text-shadow:0 2px 22px rgba(8,12,30,.75)}}.a{{font:104px/1.95 Q;direction:rtl;padding:0 90px;text-wrap:balance}}.t{{font:600 58px/1.3 CT;padding:0 110px;margin-top:26px;text-wrap:balance}}.g{{font:italic 400 40px/1.3 CT;margin-top:22px;color:#ffe3b0}}.k{{font:600 92px/1.12 CT;color:#ffd98a;padding:0 80px;margin-bottom:10px;text-wrap:balance}}.n{{font:600 38px CT;color:#ffe3b0;margin-top:18px}}</style><div id=w>{'<div class=k>'+isx['kanca']+'</div>' if x is BESMELE and isx.get('kanca') else ''}<div class=a>{x}</div><div class=t>{y}</div><div class=g>{z}</div><div class=n>{n}</div></div>""")
            pg.evaluate("document.fonts.ready");px=104
            while pg.evaluate("w.offsetHeight")>880 and px>54: px-=6;pg.evaluate("p=>{document.querySelector('.a').style.fontSize=p+'px'}",px)
            assert pg.evaluate("document.fonts.check('104px Q')");im=dec(pg);ys=np.where(im[...,3].max(1)>0)[0];im=im[ys[0]:ys[-1]+1]
            L.append((a,e,im[...,:3]*(im[...,3:]/255),1-im[...,3:]/255,max(230,int(730-im.shape[0]/2))))
        pg.set_content(f"<style>{FONT}body{{margin:0;text-align:center;color:#e9e4da;font:400 34px CT;text-shadow:0 1px 12px #000}}</style>{isx.get('kaynak','Meal: Elmalılı M. Hamdi Yazır')}");pg.evaluate("document.fonts.ready");pg.wait_for_timeout(100)
        im=dec(pg)[:60];foot=(im[...,:3]*(im[...,3:]/255),1-im[...,3:]/255);b.close()
rng=np.random.default_rng(5);xs=np.arange(W)
def ridge(base,amp,seed,rough):
    r=np.random.default_rng(seed);y=np.zeros(W)
    for k in range(1,9): y+=np.sin(xs/W*2*np.pi*k*.55+r.uniform(0,7))*amp/k**rough
    return base+y
R=[ridge(1330,70,2,1.0),ridge(1440,60,8,1.1),ridge(1570,60,4,1.3),ridge(1735,45,11,1.5)]
yy=np.arange(H)[:,None].astype(np.float32)
M=[np.clip(yy-r[None]+.5,0,1).astype(np.float32) for r in R]
sky=1-M[0]
noise=rng.normal(0,1.6,(H,W,1)).astype(np.float32)
def hexc(s): return np.array([int(s[i:i+2],16) for i in(4,2,0)],np.float32)
def key(stops,hills,mist):
    ps=[a for a,_ in stops];cs=[hexc(c) for _,c in stops]
    im=np.stack([np.interp(yy[:,0],ps,[c[k] for c in cs]) for k in range(3)],-1)[:,None].astype(np.float32).repeat(W,1)
    for m,r,h,(ms,a) in zip(M,R,hills,mist):
        d=np.clip((yy-r[None])/230,0,1)[...,None]
        c=hexc(h)*(1-d*a)+hexc(ms)*d*a
        im=im*(1-m[...,None])+c*m[...,None]
    return np.clip(im+noise,0,255).astype(np.uint8)
K=[key([(0,'050814'),(800,'0b1430'),(1400,'1c2c50')],['14213f','0f1a33','0a1226','050a16'],[('1e2f55',.6)]*4),
   key([(0,'101a3c'),(700,'2b3566'),(1100,'6a527c'),(1400,'c77f76')],['4b4168','352f55','221f3e','110f22'],[('8a6684',.6)]*4),
   key([(0,'24457a'),(600,'4a6a9c'),(1000,'b08a94'),(1250,'f0b07a'),(1400,'ffd9a0')],['8d6a78','65506a','3d3650','1d1a2c'],[('d9a183',.65)]*4)]
SS=[]
for _ in range(230): SS.append((rng.integers(0,W),int(1150*rng.random()**1.3),rng.uniform(.6,2.1),rng.uniform(0,7),rng.uniform(.8,2.2)))
qy,qx=np.mgrid[0:H//4,0:W//4].astype(np.float32);sq=cv2.resize(sky,(W//4,H//4))
E=lambda a,b,t:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
def frame(t):
    a=t-OFF;tl=t*46.5/D;u=E(8,25,tl);v=E(23,40,tl)
    im=cv2.addWeighted(K[0],1-u,K[1],u,0) if v==0 else cv2.addWeighted(K[1],1-v,K[2],v,0) if u==1 else cv2.addWeighted(cv2.addWeighted(K[0],1-u,K[1],u,0),1-v,K[2],v,0)
    s=1-E(10,27,tl)
    if s>0:
        for x,y,r,p,w in SS:
            c=s*(.55+.45*math.sin(p+w*t))*min(1,r);yq=y;k=int(210*c)
            if k>4 and sky[yq,x]>0: cv2.circle(im,(int(x*16),int(yq*16)),int(r*16),tuple(min(255,int(q)+k) for q in im[yq,x]),-1,cv2.LINE_AA,4)
    g=E(22,42,tl)
    if g>0:
        sy=(1390-200*g)/4;sx=700/4;d=np.sqrt((qx-sx)**2+(qy-sy)**2)
        disc=np.clip((17-d)/1.5,0,1);gl_=(np.exp(-d/22)*.75+np.exp(-d/75)*.4)*g+disc*.9*g*sq
        ad=np.clip(gl_*(sq*.9+.1)*255,0,255);ad=np.stack([ad*.55,ad*.8,ad],-1).astype(np.uint8)
        big=cv2.resize(ad,(W,H),interpolation=cv2.INTER_CUBIC);im=cv2.add(im,big)
        m=M[0]
        if g>0: pass
    z=1.06-.05*t/D;im=cv2.warpAffine(im,np.float32([[z,0,540*(1-z)],[0,z,1920*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    for A,B,rgb,inv,y in L:
        if A<=a<B+.3:
            al=E(A,A+.4,a)*(1-E(B-.05,B+.3,a)) if A>0 else 1-E(B-.05,B+.3,a)
            r=im[y:y+rgb.shape[0]].astype(np.float32);im[y:y+rgb.shape[0]]=np.clip(r*(1-al)+(r*inv+rgb)*al,0,255).astype(np.uint8)
    r=im[1500:1560].astype(np.float32);im[1500:1560]=np.clip(r*foot[1]+foot[0],0,255).astype(np.uint8)
    f=1-E(D-.8,D,t);return im if f==1 else cv2.convertScaleAbs(im,alpha=f)

def video(cikti):
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf format=yuv420p -c:v libx264 -crf 19 -preset veryfast {cikti}'.split(),stdin=subprocess.PIPE)
    for i in range(int(D*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg hatası')
