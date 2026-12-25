import cairocffi as C,numpy as np,cv2,math,random,subprocess,sys
W,H,CW,CH=1080,1920,1200,2100
import glob,cfg
K=cfg.C[sys.argv[1]];T0,T1=K['t'];FPS=30
SRC=glob.glob('/mnt/user-data/uploads/'+K['src']+'*')[0]
cv2.setNumThreads(1)
def hexc(h,a=1): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
def cv(w=CW,h=CH):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);return s,C.Context(s)
def arr(s): s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4).copy()
def layer(fn,w=CW,h=CH):
    s,c=cv(w,h);fn(c);return arr(s)
def grad(stops,w=CW,h=CH):
    def f(c):
        g=C.LinearGradient(0,0,0,h)
        for p,k in stops:g.add_color_stop_rgba(p,*hexc(k))
        c.set_source(g);c.paint()
    a=layer(f,w,h)[:,:,:3].astype(np.float32); a+=np.random.default_rng(1).normal(0,1.1,a.shape[:2])[...,None]
    return np.clip(a,0,255).astype(np.uint8)
def over(bg,fg,al=1.0):
    if al<=0:return bg
    if al<1: fg=cv2.convertScaleAbs(fg,alpha=al)
    ia=cv2.cvtColor(255-fg[:,:,3],cv2.COLOR_GRAY2BGR)
    return cv2.add(cv2.multiply(bg,ia,scale=1/255),fg[:,:,:3])
def cam(img,z,dx=0,dy=0):
    M=np.float32([[z,0,W/2-z*(CW/2+dx)],[0,z,H/2-z*(CH/2+dy)]])
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_g={}
def glow(img,x,y,r,col,a=1.0,p=2.0):
    """additive radial glow, col BGR"""
    r=int(r)
    if r<2 or a<=0:return
    k=(r if r<60 else r//8*8,p);r=k[0]
    if k not in _g:
        n=min(r,160);yy,xx=np.mgrid[-n:n+1,-n:n+1]/n;d=np.clip(1-np.sqrt(xx*xx+yy*yy),0,1)**p
        _g[k]=cv2.resize(d.astype(np.float32),(2*r+1,2*r+1),interpolation=cv2.INTER_LINEAR)
    s=_g[k];x=int(x);y=int(y);h,w=img.shape[:2]
    x0,x1,y0,y1=max(0,x-r),min(w,x+r+1),max(0,y-r),min(h,y+r+1)
    if x0>=x1 or y0>=y1:return
    m=s[y0-y+r:y1-y+r,x0-x+r:x1-x+r]*(255*a)
    add=cv2.merge([cv2.convertScaleAbs(m,alpha=c/255) for c in col])
    img[y0:y1,x0:x1]=cv2.add(img[y0:y1,x0:x1],add)
def sm(t,a,b):
    if a==b:return float(t>=a)
    x=min(1,max(0,(t-a)/(b-a)));return x*x*(3-2*x)
# audio envelope
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(T0),'-t',str(T1-T0),'-i',SRC,'-ac','1','-ar','6000','-f','f32le','-'],capture_output=True).stdout,np.float32)
_e=np.array([np.sqrt(np.mean(pcm[i*200:i*200+400]**2)+1e-9) for i in range(int((T1-T0)*FPS)+2)]);_e=np.convolve(_e,np.ones(4)/4,'same');_e/=np.percentile(_e,97)
def env(t): return float(np.clip(_e[min(len(_e)-1,max(0,int((t-T0)*FPS)))],0,1.1))
# textures
rng=np.random.default_rng(3)
def noise(w,h,scales):
    o=np.zeros((h,w),np.float32)
    for s,a in scales:
        n=rng.random((h//s+3,w//s+3)).astype(np.float32);n[:,-2:]=n[:,:2]
        o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
    o-=o.min();return o/o.max()
FOG=noise(2400,700,[(300,1),(150,.5),(70,.25)]);FOG=np.clip(FOG*1.7-.7,0,1)*np.sin(np.linspace(0,np.pi,700))[:,None]**1.3
FOG=np.concatenate([FOG,FOG[:,::-1]],1)
def fog(img,t,y,h,col,a,sp=14):
    x=(t*sp)%3600; M=np.float32([[1,0,-x],[0,h/700,0]])
    f=cv2.warpAffine(FOG.astype(np.float32),M,(W,h))*(255*a)
    y0=max(0,y);y1=min(H,y+h)
    f=f[y0-y:y1-y]
    img[y0:y1]=cv2.add(img[y0:y1],cv2.merge([cv2.convertScaleAbs(f,alpha=c/255) for c in col]))
gx,gy=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H))
VIG=cv2.merge([(255*np.clip(1.08-.42*(gx**2*.7+gy**2*.8),0,1)).astype(np.uint8)]*3)
# lyric zone darkening
gz=np.exp(-((np.arange(H)-1505)/190.)**2)*.42
LZ=(255*(1-np.repeat(gz[:,None],W,1))).astype(np.uint8);LZ=cv2.merge([LZ]*3)
GR=[(rng.normal(0,1,(H//2,W//2))*5) for _ in range(6)]
GRP=[cv2.merge([cv2.resize(np.clip(g,0,30).astype(np.uint8),(W,H))]*3) for g in GR]
GRN=[cv2.merge([cv2.resize(np.clip(-g,0,30).astype(np.uint8),(W,H))]*3) for g in GR]
# particles
P=[(random.Random(i).random(),random.Random(i+999).random(),random.Random(i+5555).random(),random.Random(i+8888).random()) for i in range(400)]
def snow(img,t,n=110,a=.75):
    for i in range(n):
        u,v,s,q=P[i];sp=60+130*s;y=(v*2000+t*sp)%2000-40;x=(u*1200+35*math.sin(t*(.4+q)+q*9)-t*18*s)%1200-60
        glow(img,x,y,3+7*s*s+(6 if s>.93 else 0),(255,245,235),a*(.35+.5*q),1.2)
def rain(img,t,n=170,a=.35,slant=-.12,y1=H):
    ov=np.zeros((H//1,W),np.uint8)
    for i in range(n):
        u,v,s,q=P[i];sp=1500+900*s;y=(v*2200+t*sp)%2200-150;L=40+70*s;x=(u*1400-100+slant*y)
        cv2.line(ov,(int(x),int(y)),(int(x+slant*L),int(y+L)),int(255*a*(.4+.6*s)),1+(s>.7),cv2.LINE_AA)
    return cv2.add(img,cv2.merge([ov,cv2.convertScaleAbs(ov,alpha=.9),cv2.convertScaleAbs(ov,alpha=.8)]))
def embers(img,t,n,x0,x1,y0,up=900,a=1.):
    for i in range(n):
        u,v,s,q=P[i];life=2.2+2.5*s;ph=(t/life+v)%1
        x=x0+(x1-x0)*u+50*math.sin(t*(1+q*2)+q*20)*ph+60*ph*(q-.5);y=y0-up*ph*(.6+.6*s)
        k=a*min(1,ph*8)*(1-ph)*(.6+.4*math.sin(t*9+i));r=4+6*q
        glow(img,x,y,r*2.4,(20,90,255),k*.7);glow(img,x,y,r*.8,(140,220,255),k,1)
# ---------- figures
def limb(c,pts,w):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.stroke()
def poly(c,pts):
    """smooth closed catmull-rom"""
    n=len(pts);c.move_to(*pts[0])
    for i in range(n):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    c.close_path();c.fill()
def ell(c,x,y,rx,ry,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();c.fill()
def fig(c,fn,x,y,s,dark,rim=None,rd=(3,-3),flip=1):
    if rim:
        c.save();c.translate(x+rd[0],y+rd[1]);c.scale(s*flip,s);c.set_source_rgba(*rim);fn(c);c.restore()
    c.save();c.translate(x,y);c.scale(s*flip,s);c.set_source_rgba(*dark);fn(c);c.restore()
def man_sit(c): # side, facing left, head in hand. origin = seat/hip
    limb(c,[(4,-8),(-82,-14)],36);limb(c,[(-82,-12),(-76,84)],27);limb(c,[(-78,90),(-104,93)],17)
    limb(c,[(6,-4),(-66,-6)],36);limb(c,[(-66,-4),(-54,84)],27);limb(c,[(-56,90),(-82,93)],17)
    poly(c,[(26,8),(-26,8),(-46,-50),(-66,-112),(-48,-140),(-12,-138),(18,-96),(32,-40)])
    limb(c,[(-36,-116),(-54,-58),(-74,-30)],25);limb(c,[(-74,-32),(-90,-128)],19)
    limb(c,[(-46,-132),(-60,-150)],24)
    ell(c,-74,-166,25,30,.42);ell(c,-63,-179,31,26,.25);poly(c,[(-96,-190),(-90,-207),(-68,-213),(-44,-203),(-33,-180),(-38,-158),(-50,-150),(-62,-172)]);ell(c,-97,-160,6,5,.4)
def man_back(c): # feet at 0, height ~ 400
    limb(c,[(-20,-170),(-24,-14)],36);limb(c,[(20,-170),(25,-14)],36);limb(c,[(-26,-8),(-32,-3)],22);limb(c,[(27,-8),(33,-3)],22)
    poly(c,[(-20,-322),(20,-322),(58,-304),(66,-250),(58,-190),(60,-130),(50,-118),(0,-114),(-50,-118),(-60,-130),(-58,-190),(-66,-250),(-58,-304)])
    limb(c,[(-56,-292),(-72,-220),(-62,-160)],27);limb(c,[(56,-292),(72,-220),(62,-160)],27)
    limb(c,[(0,-318),(0,-342)],27);ell(c,0,-366,26,32);ell(c,0,-376,30,28);poly(c,[(-30,-368),(-31,-390),(-17,-407),(6,-409),(26,-398),(32,-376),(28,-352),(14,-341),(0,-338),(-14,-341),(-28,-352)]);ell(c,-28,-362,5,8);ell(c,28,-362,5,8)
    poly(c,[(-34,-322),(0,-336),(34,-322),(30,-306),(0,-300),(-30,-306)])
def woman_back(ph,bag=True):
    def f(c):
        s=math.sin(ph);l1=max(0,s)*20;l2=max(0,-s)*20
        limb(c,[(-13,-140),(-14,-70-l1*.6),(-12+2*s,-10-l1)],17);limb(c,[(13,-140),(14,-70-l2*.6),(12+2*s,-10-l2)],17)
        ell(c,-12+2*s,-6-l1,9,8);ell(c,12+2*s,-6-l2,9,8)
        w=4*s
        poly(c,[(-16,-290),(16,-290),(42,-276),(38,-220),(30,-195),(50+w,-100),(52+w,-84),(0,-78),(-52+w,-84),(-50+w,-100),(-30,-195),(-38,-220),(-42,-276)])
        limb(c,[(-38,-266),(-50,-205),(-46-5*s,-150)],18);limb(c,[(38,-266),(50,-205),(48+5*s,-150)],18)
        ell(c,0,-326,23,28);poly(c,[(-26,-340),(0,-358),(26,-340),(32,-290),(28+w,-232),(0+w,-222),(-28+w,-232),(-32,-290)])
        if bag:
            limb(c,[(50+5*s,-146),(52+5*s,-120)],4);c.rectangle(24+5*s,-122,62,76);c.fill()
    return f
def woman_sit(c): # mirrored: facing left too, sits to the left; upright
    limb(c,[(2,-8),(-74,-12)],32);limb(c,[(-74,-10),(-70,82)],21);limb(c,[(-72,88),(-94,92)],13)
    poly(c,[(26,10),(-60,8),(-68,-14),(-26,-34),(-30,-90),(-28,-126),(-4,-138),(18,-122),(20,-70),(28,-20)])
    limb(c,[(-6,-116),(-14,-62),(-50,-28)],18);limb(c,[(-8,-130),(-11,-150)],16)
    ell(c,-16,-172,21,27,.1);poly(c,[(-26,-198),(-4,-204),(16,-186),(22,-140),(26,-84),(6,-78),(-2,-120),(-6,-160)]);ell(c,-37,-168,5,4)
# ---------- shared bits
def tree(c,x,y,L,ang,w,d,r):
    if d==0 or w<.7:return
    x2=x+L*math.cos(ang);y2=y+L*math.sin(ang);mx=(x+x2)/2+r.uniform(-.08,.08)*L;my=(y+y2)/2
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w);c.move_to(x,y);c.curve_to(mx,my,mx,my,x2,y2);c.stroke()
    for _ in range(2 if r.random()<.62 else 3): tree(c,x2,y2,L*r.uniform(.66,.86),ang+r.uniform(-.62,.62)-.02*(ang+1.57),w*.66,d-1,r)
def stars(c,n,ymax,a=.8):
    r=random.Random(4)
    for _ in range(n):
        c.set_source_rgba(1,1,1,a*r.random()**2);c.arc(r.random()*CW,r.random()*ymax,r.uniform(.6,2.1),0,7);c.fill()
def hill(c,y,amp,seed,col,col2=None):
    r=random.Random(seed);a,b,e=[r.random()*6 for _ in'abc']
    c.move_to(0,CH)
    for x in range(0,CW+10,10): c.line_to(x,y+amp*(math.sin(x/260+a)+.5*math.sin(x/120+b)+.12*math.sin(x/31+e)))
    c.line_to(CW,CH);c.close_path();g=C.LinearGradient(0,y-amp,0,y+500);g.add_color_stop_rgba(0,*hexc(col));g.add_color_stop_rgba(1,*hexc(col2 or col));c.set_source(g);c.fill()
def moon(c,x,y,r,k='f3ead2'):
    g=C.RadialGradient(x-r*.3,y-r*.3,r*.2,x,y,r);g.add_color_stop_rgba(0,*hexc(k));g.add_color_stop_rgba(.8,*hexc(k));g.add_color_stop_rgba(1,*hexc('c9bfa6'))
    c.set_source(g);c.arc(x,y,r,0,7);c.fill()
    for dx,dy,q in[(-.3,-.2,.24),(.25,.1,.18),(-.05,.42,.2),(.38,-.35,.12),(-.5,.25,.1)]:
        c.set_source_rgba(.55,.52,.47,.22);c.arc(x+dx*r,y+dy*r,q*r,0,7);c.fill()
class Hill:
    def __init__(s,warm):
        s.w=warm
        s.sky=grad([(0,'0a0713'),(.3,'2a1026'),(.5,'6d2230'),(.63,'c4502f'),(1,'2a0d12')] if warm else [(0,'050a18'),(.35,'0e2140'),(.62,'35587c'),(1,'0a1526')])
        def bk(c):
            stars(c,170,900,.5 if warm else .85); moon(c,760,620,150,'ffd9a8' if warm else 'f3ead2')
        s.bk=layer(bk)
        s.h1=layer(lambda c:hill(c,1130,34,2,'5a2030' if warm else '213b59','200a14' if warm else '0c1a2e'))
        s.h2=layer(lambda c:hill(c,1230,26,7,'2f0f1c' if warm else '12263e','12060c' if warm else '081322'))
        dk=hexc('0a0408' if warm else '040a14');rim=hexc('ff9a5a' if warm else 'a9c8ea')
        def fr(c):
            hill(c,1392,12,11,'12070b' if warm else '070f1c','060305' if warm else '03070e')
            r=random.Random(21);c.set_source_rgba(*dk);tree(c,250,1410,250,-1.5,46,10,r)
            c.set_source_rgba(*dk)
            for i in range(300):
                x=r.random()*CW;y=1386+r.random()*30;c.set_line_width(2);c.move_to(x,y+20);c.line_to(x+r.uniform(-9,9),y-r.uniform(4,26));c.stroke()
            for q,o in((rim,(2,-3)),(dk,(0,0))): # bench
                c.save();c.translate(*o);c.set_source_rgba(*q)
                for y,h in((1291,13),(1228,14),(1202,14)):c.rectangle(470,y,400,h);c.fill()
                for x in(498,830):c.rectangle(x,1200,11,190);c.fill()
                c.restore()
        s.fr=layer(fr)
        s.man=layer(lambda c:fig(c,man_sit,760,1284,1.12,dk,rim,(3,-3)))
        if warm:
            gh=layer(lambda c:fig(c,woman_sit,585,1284,1.08,(1,.86,.68,1)));s.gh=gh;s.ghb=cv2.GaussianBlur(cv2.resize(gh,None,fx=.25,fy=.25),(0,0),7);s.ghb=cv2.resize(s.ghb,(CW,CH))
    def draw(s,t,u): # t abs, u 0..1 through scene
        z=(1.0+.10*u) if not s.w else (1.13-.10*u)
        img=cam(s.sky,z*.98+.02); 
        img=over(img,cam(s.bk,1+(z-1)*.4,0,-14*u))
        mz=1+(z-1)*.4;mx=W/2+mz*(760-CW/2);my=H/2+mz*(620-CH/2+14*u)
        e=env(t);c=(150,200,255) if s.w else (255,225,190)
        glow(img,mx,my,520,c,.34+.10*e);glow(img,mx,my,240,c,.25)
        img=over(img,cam(s.h1,1+(z-1)*.6,10*u));fog(img,t,760,380,(120,90,190) if s.w else (200,170,140),.33)
        img=over(img,cam(s.h2,1+(z-1)*.8,20*u));fog(img,t+40,980,330,(80,90,220) if s.w else (190,160,130),.3,22)
        img=over(img,cam(s.fr,z,26*u))
        if s.w:
            A,B=s.ab;q0=A+(B-A)*.5;a=sm(t,A+.8,A+3.3)*(1-sm(t,q0,q0+2.7))
            if a>0:
                glow(img,W/2+z*(560-CW/2-26*u),H/2+z*(1190-CH/2),300,(90,150,255),.45*a)
                d=sm(t,q0,q0+2.7);img=cv2.add(img,cam(cv2.convertScaleAbs(s.ghb[:,:,:3],alpha=.75*a),z,26*u,14*d));img=over(img,cam(s.gh,z,26*u,14*d),a*.62)
            gxp=W/2+z*(560-CW/2-26*u);gyp=H/2+z*(1170-CH/2)
            k=sm(t,q0-.2,q0+.5)*(1-sm(t,q0+3.5,q0+5.5))
            if k>0:
                for i in range(120):
                    p,q,r,o=P[i+100];f=t-q0+.2-p*1.6
                    if f>0: glow(img,gxp+(q-.5)*120+f*(o-.35)*110,gyp+(r-.5)*230-f*f*22-f*40*o,6+7*o,(120,205,255),k*max(0,1-f/3.6),1.3)
        img=over(img,cam(s.man,z,26*u,-1.6*math.sin(t*1.5)))
        if s.w: embers(img,t,60,0,W,1500,1300,.55+.5*e)
        else: snow(img,t)
        return img
class Road:
    def __init__(s):
        s.sky=grad([(0,'070a17'),(.3,'15203c'),(.42,'37476a'),(.45,'1a2338'),(1,'0a0e18')])
        vx,vy=600,880
        def bg(c):
            r=random.Random(8);c.set_source_rgba(*hexc('0d1426'))
            x=0
            while x<CW:
                w=r.randint(50,120);d=abs(x+w/2-vx)/600;h=40+260*d*r.uniform(.6,1.2);c.set_source_rgba(*hexc('0d1426'));c.rectangle(x,vy-h,w+1,h+30);c.fill()
                for _ in range(int(h/22)):
                    if r.random()<.35:
                        c.set_source_rgba(1,.78,.45,r.uniform(.25,.7));c.rectangle(x+r.randint(8,w-14),vy-h+r.random()*h*.85+8,7,10);c.fill()
                x+=w
            g=C.LinearGradient(0,vy,0,CH);g.add_color_stop_rgba(0,*hexc('27324a'));g.add_color_stop_rgba(.35,*hexc('141b2b'));g.add_color_stop_rgba(1,*hexc('070a12'));c.set_source(g)
            c.move_to(vx-14,vy);c.line_to(vx+14,vy);c.line_to(1500,CH);c.line_to(-300,CH);c.fill()
            c.set_source_rgba(*hexc('0a0f1b'));c.move_to(0,vy);c.line_to(vx-14,vy);c.line_to(-300,CH);c.line_to(0,CH);c.fill();c.move_to(CW,vy);c.line_to(vx+14,vy);c.line_to(1500,CH);c.fill()
            for k in range(12):
                a=1/(1+k*.55);b=1/(1+(k+.4)*.55);y0=vy+1100*b*b;y1=vy+1100*a*a;w0,w1=9*b*b,9*a*a
                c.set_source_rgba(.75,.8,.9,.30);c.move_to(vx-w0,y0);c.line_to(vx+w0,y0);c.line_to(vx+w1,y1);c.line_to(vx-w1,y1);c.fill()
        s.bg=layer(bg);s.l=[]
        def lamps(c):
            for k in(5,4,3,2,1,0):
                q=1/(1+k*.75)
                for sd in(-1,1):
                    x=vx+sd*(520*q+10);y=vy+430*q;h=760*q
                    c.set_source_rgba(*hexc('05080f'));c.set_line_width(max(2,13*q));c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x,y);c.line_to(x,y-h);c.curve_to(x,y-h-50*q,x-sd*30*q,y-h-60*q,x-sd*90*q,y-h-50*q);c.stroke()
                    s.l.append((x-sd*92*q,y-h-42*q,q,y))
        s.lamps=layer(lamps)
        s.man=layer(lambda c:fig(c,man_back,430,1440,1.2,hexc('04060c'),hexc('ffc98a'),(4,-3)))
    def draw(s,t,u):
        z=1.02+.07*u;img=cam(s.sky,z);img=over(img,cam(s.bg,z));pr=lambda x,y:(W/2+z*(x-CW/2),H/2+z*(y-CH/2))
        for x,y,q,yb in s.l:
            fl=1-.25*(random.Random(int(t*15)+int(x)).random()<.08)
            X,Y=pr(x,y);glow(img,X,Y,330*q,(90,170,255),.42*fl);X2,Y2=pr(x,yb+60*q);glow(img,X2,Y2,230*q,(70,140,235),.20*fl)
        img=over(img,cam(s.lamps,z))
        for x,y,q,yb in s.l: X,Y=pr(x,y);glow(img,X,Y,34*q+4,(200,235,255),1,1.0)
        fog(img,t,700,360,(170,150,130),.28)
        d=1/(1+.55*(u*2.4));wy=880+390*d;sc=.92*d
        def w(c):
            c.set_source_rgba(0,0,0,.35);ell(c,660,wy,60*sc,8*sc);fig(c,woman_back(t*6.6),655-45*u,wy,sc,hexc('0a0c16'),hexc('ffbf80'),(3*d,-2*d))
        img=over(img,cam(layer(w),z))
        img=over(img,cam(s.man,z*1.0+.06*u,0,-1.5*math.sin(t*1.5)))
        return rain(img,t)
class Photo:
    def __init__(s,p=None):
        s.p=p
        s.bg=grad([(0,'0a0508'),(.55,'1d0b0c'),(1,'3a140a')])
        w,h=s.w,s.h=660,860
        def ph(c):
            c.set_source_rgba(*hexc('efe6d2'));c.rectangle(0,0,w,h);c.fill()
            c.save();c.rectangle(38,38,w-76,h-190);c.clip()
            g=C.LinearGradient(0,38,0,h-150)
            for p,k in((0,'6d4a5e'),(.45,'d9895c'),(.7,'f6cf8b'),(.71,'8a5a48'),(1,'50342f')):g.add_color_stop_rgba(p,*hexc(k))
            c.set_source(g);c.paint();c.set_source_rgba(1,.93,.75,.95);c.arc(330,440,64,0,7);c.fill()
            dk=hexc('2a1a1c')
            fig(c,man_back,270,712,1.12,dk,hexc('ffd9a0'),(2,-2));fig(c,woman_back(0,False),388,712,1.1,dk,hexc('ffd9a0'),(2,-2))
            c.set_source_rgba(*dk);limb(c,[(336,540),(348,552)],20)
            c.restore()
            c.set_source_rgba(.23,.16,.2,.9);c.select_font_face('Crimson Text',C.FONT_SLANT_ITALIC,C.FONT_WEIGHT_NORMAL);c.set_font_size(62);tx='sonsuza kadar…';e=c.text_extents(tx);c.move_to(w/2-e[2]/2,h-62);c.show_text(tx)
        s.ph=layer(ph,w,h)
        n=noise(w,h,[(120,1),(50,.6),(20,.35),(8,.15)])
        yy,xx=np.mgrid[0:h,0:w];s.f=((h-yy)/h*1.0+abs(xx-w*.62)/w*.35+n*.42).astype(np.float32);s.f-=s.f.min()
    def draw(s,t,u):
        if s.p=='geri':u=1-u*.98
        img=cam(s.bg,1);e=env(t)
        glow(img,540,1500,900,(20,70,230),.42+.15*e);k=-.05+1.12*u
        p=s.ph[:,:,:3].astype(np.float32);d=s.f-k
        al=np.clip(d*60,0,1);ch=np.clip(d/.16,0,1);p*=(ch**.8)[...,None]
        ed=np.exp(-np.abs(d-.012)*85);tint=np.exp(-np.clip(d,0,9)*14)
        p+=ed[...,None]*np.array([90,190,255],np.float32)+tint[...,None]*np.array([0,40,130],np.float32)
        a4=np.dstack([np.clip(p,0,255)*al[...,None],al*255]).astype(np.uint8)
        an=-4+2.2*math.sin(t*.7);z=1.12+.08*u;M=cv2.getRotationMatrix2D((s.w/2,s.h/2),an,z);M[0,2]+=540-s.w/2;M[1,2]+=790-s.h/2
        sh=cv2.warpAffine(a4,M,(W,H),flags=cv2.INTER_LINEAR)
        img=over(img,sh)
        # flames along burning edge
        ys,xs=np.where(np.abs(s.f[::6,::6]-k)<.018)
        if len(ys):
            idx=np.linspace(0,len(ys)-1,min(80,len(ys))).astype(int)
            for j,i in enumerate(idx):
                x,y=xs[i]*6,ys[i]*6;X=M[0,0]*x+M[0,1]*y+M[0,2];Y=M[1,0]*x+M[1,1]*y+M[1,2]
                for q in range(5):
                    o=(t*1.7+j*.37+q/5)%1;glow(img,X+14*math.sin(t*7+j+o*4)*o,Y-120*o*(.6+.5*math.sin(j*2.1)**2),40*(1-o)+5,(15,75,240) if o>.35 else (40,130,255),.26*(1-o))
        embers(img,t,130,100,980,1500,1300,1)
        return img
class Room:
    def __init__(s):
        def wall(c):
            g=C.LinearGradient(0,0,0,CH);g.add_color_stop_rgba(0,*hexc('0b0f1c'));g.add_color_stop_rgba(.6,*hexc('161b2c'));g.add_color_stop_rgba(1,*hexc('080a12'));c.set_source(g);c.paint()
            g=C.LinearGradient(0,330,0,1010)
            for p,k in((0,'16294a'),(1,'4a6f97')):g.add_color_stop_rgba(p,*hexc(k))
            c.set_source(g);c.rectangle(330,330,540,680);c.fill()
            c.set_source_rgba(*hexc('14253f'));c.move_to(330,1010)
            for x in range(330,871,10):c.line_to(x,900+22*math.sin(x/70)+9*math.sin(x/23))
            c.line_to(870,1010);c.fill()
        s.wall=layer(wall)[:,:,:3]
        def frame(c):
            c.set_source_rgba(*hexc('05070e'));c.set_line_width(26);c.rectangle(330,330,540,680);c.stroke();c.set_line_width(14);c.move_to(600,330);c.line_to(600,1010);c.move_to(330,620);c.line_to(870,620);c.stroke();c.rectangle(290,1010,620,28);c.fill()
            for sd in(-1,1): # curtains
                x=600+sd*300
                g=C.LinearGradient(x-90,0,x+90,0)
                for i in range(9):g.add_color_stop_rgba(i/8,*hexc('1c2136' if i%2 else '0d1120'))
                c.set_source(g);c.move_to(x-95,260);c.line_to(x+95,260);c.curve_to(x+90,700,x+70+sd*25,900,x+80+sd*30,1210);c.line_to(x-80+sd*30,1210);c.curve_to(x-70+sd*25,900,x-90,700,x-95,260);c.fill()
            c.set_source_rgba(*hexc('05070e'));c.rectangle(170,244,860,16);c.fill()
            c.set_source_rgba(*hexc('07080f'));c.rectangle(0,1500,CW,700);c.fill()
        s.frame=layer(frame)
        dk=hexc('04050b')
        def chair(c):
            for r in(-1,):
                pass
            limb(c,[(26,-250),(20,0)],13);limb(c,[(20,0),(26,150)],13);limb(c,[(20,0),(-86,0)],15);limb(c,[(-84,0),(-90,150)],13)
            for y in(-236,-180,-124):limb(c,[(14,y),(34,y)],10)
        def furn(c):
            fig(c,chair,215,1360,1.05,dk,hexc('e8955a'),(3,-2),-1) # empty chair left, facing right
            fig(c,chair,975,1360,1.05,dk,hexc('6f8fb8'),(2,-3))
            for q,o in((hexc('f0a060'),-4),(dk,0)):
                c.set_source_rgba(*q);c.rectangle(330,1236+o,520,24);c.fill()
            c.rectangle(372,1250,20,262);c.fill();c.rectangle(790,1250,20,262);c.fill()
        s.furn=layer(furn)
        def mn(c): # seated, elbows on table, head bowed, facing left
            limb(c,[(0,-8),(-96,-12)],36);limb(c,[(-96,-10),(-92,132)],27);limb(c,[(-94,140),(-124,143)],17)
            poly(c,[(28,10),(-26,8),(-44,-60),(-78,-132),(-58,-166),(-16,-160),(18,-110),(34,-40)])
            limb(c,[(-54,-138),(-92,-96),(-150,-112)],25);limb(c,[(-150,-114),(-118,-196)],19)
            limb(c,[(-58,-156),(-80,-172)],25);ell(c,-98,-186,25,30,.7);ell(c,-86,-200,31,26,.5);poly(c,[(-116,-212),(-104,-228),(-80,-228),(-60,-212),(-54,-188),(-62,-170),(-76,-176)])
        s.man=layer(lambda c:fig(c,mn,945,1360,1.1,dk,hexc('f0a060'),(-4,-2)))
        def cd(c):
            c.set_source_rgba(*hexc('d9c6a4'));c.rectangle(553,1156,34,80);c.fill();c.set_source_rgba(*hexc('5a4a40'));c.rectangle(530,1230,80,9);c.fill();c.set_source_rgba(*hexc('201510'));c.set_line_width(3);c.move_to(570,1156);c.line_to(570,1144);c.stroke()
        s.cd=layer(cd)
    def draw(s,t,u):
        z=1.02+.12*u;dx,dy=30*u,40*u;pr=lambda x,y:(W/2+z*(x-CW/2-dx),H/2+z*(y-CH/2-dy))
        off=s.ab[1]-2.4;lit=1-sm(t,off-.2,off+.4);fk=lit*(.86+.10*math.sin(t*11)+.07*math.sin(t*17.3+1)+.05*math.sin(t*29))
        img=cam(s.wall,z,dx,dy)
        x0,y0=pr(343,343);x1,y1=pr(857,997);x0,y0,x1,y1=map(int,(x0,y0,x1,y1));sub=img[y0:y1,x0:x1]
        ov=np.zeros(sub.shape[:2],np.uint8);h,w=ov.shape
        for i in range(70):
            a,b,q,r=P[i];y=(b*900+t*(700+600*q))%900-80;cv2.line(ov,(int(a*w),int(y)),(int(a*w-6),int(y+50)),70,1,cv2.LINE_AA)
        for i in range(60): # drops sliding on glass
            a,b,q,r=P[i+200];y=(b*h+(t*(12+60*q) if q>.5 else 0))%h;x=int(a*w+4*math.sin(y/25))
            if q>.5:cv2.line(ov,(x,int(y-40*q)),(x,int(y)),60,2,cv2.LINE_AA)
            cv2.circle(ov,(x,int(y)),2+int(3*r),170,-1,cv2.LINE_AA)
        img[y0:y1,x0:x1]=cv2.add(sub,cv2.merge([ov,cv2.convertScaleAbs(ov,alpha=.85),cv2.convertScaleAbs(ov,alpha=.7)]))
        img=over(img,cam(s.frame,z,dx,dy));cx,cy=pr(570,1118)
        glow(img,cx,cy,760,(40,110,215),.50*fk,1.7);glow(img,cx,cy,300,(60,150,250),.35*fk)
        img=over(img,cam(s.furn,z,dx,dy));img=over(img,cam(s.man,z,dx,dy-1.5*math.sin(t*1.4)));img=over(img,cam(s.cd,z,dx,dy))
        if lit>.02:
            sw=5*math.sin(t*6)+3*math.sin(t*13)
            for i in range(14):
                q=i/13;glow(img,cx+sw*q*q,cy+22-62*q*lit*z,(24*(1-q)**.7+4)*(.6+.8*math.sin(math.pi*min(1,q+.25))),(60,165,255),.5*lit,1.2)
            glow(img,cx,cy+14,14,(230,250,255),lit,1)
        else: pass
        k=sm(t,off,off+.5)
        if k>0:
            for i in range(26):
                f=(t-off)-i*.07
                if f>0:glow(img,cx+18*math.sin(f*3+i*.3)*f,cy+20-150*f,16+30*f,(170,160,150),.16*k*max(0,1-f/1.8))
        return img
class Train:
    def __init__(s):
        s.sky=grad([(0,'060a18'),(.35,'14294a'),(.6,'4b6c8f'),(.62,'0c1524'),(1,'060a13')])
        def bk(c):
            stars(c,140,800);moon(c,330,520,95);hill(c,1080,30,5,'1b3350','0c1a2e');hill(c,1150,16,9,'0f2036','0a1424')
            c.set_source_rgba(.55,.65,.8,.5)
            for y in(1296,1318):c.rectangle(0,y,CW,3);c.fill()
        s.bk=layer(bk);s.TW=3300
        s.wins=[]
        def tr(c):
            for car in range(3):
                x=car*1100
                g=C.LinearGradient(0,0,0,440);g.add_color_stop_rgba(0,*hexc('3a4a66'));g.add_color_stop_rgba(.12,*hexc('1f2b42'));g.add_color_stop_rgba(1,*hexc('0d1422'));c.set_source(g)
                r=40;c.new_path();c.arc(x+12+r,r,r,math.pi,4.712);c.arc(x+1088-r,r,r,4.712,6.283);c.line_to(x+1088,440);c.line_to(x+12,440);c.close_path();c.fill()
                c.set_source_rgba(*hexc('8f2f2f'));c.rectangle(x+12,322,1076,16);c.fill()
                c.set_source_rgba(*hexc('05070d'))
                for wx in(170,300,800,930):c.arc(x+wx,452,34,0,7);c.fill()
                c.rectangle(x+90,430,920,18);c.fill()
                for i in range(6):
                    a=x+70+i*166;g=C.LinearGradient(0,95,0,275);g.add_color_stop_rgba(0,*hexc('ffd890'));g.add_color_stop_rgba(1,*hexc('d98a3c'));c.set_source(g);c.rectangle(a,95,130,180);c.fill()
                    s.wins.append(a+65)
                    c.save();c.rectangle(a,95,130,180);c.clip()
                    if car==1 and i==2:
                        c.set_source_rgba(*hexc('2a1410'));poly(c,[(a+20,290),(a+26,238),(a+52,222),(a+84,222),(a+108,240),(a+114,290)]);limb(c,[(a+68,226),(a+68,206)],16);ell(c,a+66,184,21,27);poly(c,[(a+40,186),(a+48,160),(a+68,150),(a+88,160),(a+96,188),(a+100,235),(a+90,262),(a+66,266),(a+42,262),(a+34,235)])
                    elif random.Random(car*7+i).random()<.35:
                        c.set_source_rgba(*hexc('7a4a26'));ell(c,a+80,205,18,23);poly(c,[(a+44,290),(a+56,240),(a+80,230),(a+106,240),(a+116,290)])
                    c.restore();c.set_source_rgba(*hexc('0a0e18'));c.set_line_width(7);c.rectangle(a,95,130,180);c.stroke()
        s.tr=layer(tr,s.TW,500)
        def pf(c):
            g=C.LinearGradient(0,1360,0,CH);g.add_color_stop_rgba(0,*hexc('26324a'));g.add_color_stop_rgba(.12,*hexc('121929'));g.add_color_stop_rgba(1,*hexc('06090f'));c.set_source(g);c.rectangle(0,1360,CW,800);c.fill()
            c.set_source_rgba(*hexc('d9b45a',.8));c.rectangle(0,1384,CW,7);c.fill()
            c.set_source_rgba(*hexc('05080f'));c.rectangle(930,560,22,830);c.fill();c.rectangle(820,560,240,16);c.fill();c.arc(860,640,46,0,7);c.fill()
            c.set_source_rgba(*hexc('f5ecd2'));c.arc(860,640,38,0,7);c.fill();c.set_source_rgba(*hexc('111111'));c.set_line_width(5);c.move_to(860,640);c.line_to(860,612);c.move_to(860,640);c.line_to(842,650);c.stroke();c.set_source_rgba(*hexc('05080f'));c.rectangle(857,576,6,20);c.fill()
            fig(c,man_back,500,1450,1.08,hexc('04060c'),hexc('ffc27a'),(3,-4))
        s.pf=layer(pf)
    def draw(s,t,u):
        z=1.02+.08*u;img=over(cam(s.sky,z),cam(s.bk,z));pr=lambda x,y:(W/2+z*(x-CW/2),H/2+z*(y-CH/2))
        X,Y=pr(330,520);glow(img,X,Y,380,(255,225,190),.35)
        f=max(0,t-s.ab[0]-6.5);tx=-(1100+70+2*166+65)+610+  (26*f**2.35);v=26*2.35*f**1.35 if f else 0
        M=np.float32([[z,0,W/2+z*(tx-CW/2)],[0,z,H/2+z*(850-CH/2)]])
        tr=cv2.warpAffine(s.tr,M,(W,H),flags=cv2.INTER_LINEAR);
        b=int(v*z/FPS*.6)
        if b>2:tr=cv2.blur(tr,(b,1))
        img=over(img,tr)
        for wx in s.wins:
            X,Y=pr(tx+wx,1035)
            if -300<X<W+300:glow(img,X,Y,190,(50,130,230),.17);X,Y=pr(tx+wx,1420);glow(img,X,Y,150,(50,120,220),.16)
        fog(img,t,1080,330,(200,185,170),.35,40)
        img=over(img,cam(s.pf,z*1.0,0,-1.2*math.sin(t*1.5)));snow(img,t,130);return img
class Clock:
    def __init__(s,warm=0):
        s.w=warm
        s.sky=grad([(0,'0a0712'),(.35,'2b1530'),(.62,'8a4030'),(1,'1a0a10')] if warm else [(0,'05080f'),(.4,'12202c'),(.64,'3b5a62'),(1,'0a1216')])
        s.cx,s.cy,s.R=600,700,400
        def fc(c):
            x,y,R=s.cx,s.cy,s.R
            c.set_source_rgba(*hexc('0b0d12'));c.arc(x,y,R+34,0,7);c.fill()
            g=C.LinearGradient(x-R,y-R,x+R,y+R)
            for p,k in((0,'d8b26a'),(.5,'6b4a22'),(1,'c9974c')):g.add_color_stop_rgba(p,*hexc(k))
            c.set_source(g);c.set_line_width(22);c.arc(x,y,R+16,0,7);c.stroke()
            g=C.RadialGradient(x-90,y-120,40,x,y,R);g.add_color_stop_rgba(0,*hexc('f4e6c4'));g.add_color_stop_rgba(.75,*hexc('d9bf8c'));g.add_color_stop_rgba(1,*hexc('9a7a48'));c.set_source(g);c.arc(x,y,R,0,7);c.fill()
            c.set_source_rgba(*hexc('2a1c12'))
            for i in range(60):
                a=i*math.pi/30;q=30 if i%5==0 else 14;c.set_line_width(7 if i%5==0 else 3);c.move_to(x+(R-18)*math.sin(a),y-(R-18)*math.cos(a));c.line_to(x+(R-18-q)*math.sin(a),y-(R-18-q)*math.cos(a));c.stroke()
            c.select_font_face('Cardo',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(66)
            for i,n in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
                a=i*math.pi/6;e=c.text_extents(n);c.move_to(x+(R-96)*math.sin(a)-e[2]/2-e[0],y-(R-96)*math.cos(a)-e[3]/2-e[1]);c.show_text(n)
            c.set_source_rgba(.16,.1,.07,.55);c.set_line_width(3)
            for pts in([(-60,-180),(-20,-120),(-50,-60),(10,20),(-10,90),(60,170)],[(-20,-120),(60,-90),(120,-110)],[(10,20),(90,40),(150,120)]):
                c.move_to(x+pts[0][0],y+pts[0][1]);[c.line_to(x+a,y+b) for a,b in pts[1:]];c.stroke()
        s.fc=layer(fc)
        dk=hexc('05060a');rim=hexc('ffb070' if warm else 'bfe0e4')
        def fr(c):
            hill(c,1385,14,4,'0c0a10' if warm else '081014','040306');fig(c,man_back,600,1400,.62,dk,rim,(3,-4))
        s.fr=layer(fr)
    def draw(s,t,u):
        z=1.0+.10*u if not s.w else 1.12-.10*u
        img=cam(s.sky,z);e=env(t);X,Y=W/2+z*(s.cx-CW/2),H/2+z*(s.cy-CH/2)
        glow(img,X,Y,640,(110,170,240) if s.w else (200,210,170),.34+.12*e)
        img=over(img,cam(s.fc,z))
        sp=1 if not s.w else -1;T_=max(0,t-s.ab[0]);m=sp*(T_*.55+.10*T_**1.5);h=m/12+1.1;sec=math.floor(t*2)/2*math.pi/3+.06*math.exp(-((t*2)%1)*9)*math.sin(((t*2)%1)*40)
        def hands(c):
            c.translate(s.cx,s.cy)
            for a,L,w in((h,210,20),(m,300,13)):
                c.save();c.rotate(a);c.set_source_rgba(*hexc('1a110b'));poly(c,[(-w*.5,40),(w*.5,40),(w*.62,-L*.55),(0,-L),(-w*.62,-L*.55)]);c.restore()
            c.save();c.rotate(sec);c.set_source_rgba(*hexc('a02a20'));c.set_line_width(5);c.move_to(0,70);c.line_to(0,-320);c.stroke();c.restore()
            c.set_source_rgba(*hexc('1a110b'));c.arc(0,0,20,0,7);c.fill()
        img=over(img,cam(layer(hands),z))
        fog(img,t,980,380,(110,90,170) if s.w else (170,165,140),.4,26)
        img=over(img,cam(s.fr,z,0,-1.0*math.sin(t*1.5)))
        def pages(c): # ucusan takvim yapraklari
            for i in range(20):
                a,b,q,o=P[i+40];x=(a*1500+t*(110+150*q))%1500-150;y=300+b*1150+70*math.sin(t*(.7+q)+i)-x*.15;f=math.cos(t*(1.5+2*q)+i*2);sc=.45+.75*o
                c.save();c.translate(x,y);c.rotate(.5*math.sin(t*1.1+i));c.scale(sc*(abs(f)*.85+.15),sc);v=.62+.3*abs(f)
                c.set_source_rgba(.95*v,.90*v,.80*v,1);c.rectangle(-34,-42,68,84);c.fill();c.set_source_rgba(.62,.16,.13,1);c.rectangle(-34,-42,68,19);c.fill()
                if f>0:
                    c.set_source_rgba(.15,.1,.1,1);c.select_font_face('Cardo',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(44);n=str(1+(i*7)%30);e=c.text_extents(n);c.move_to(-e[2]/2-e[0],27);c.show_text(n)
                c.restore()
        return over(img,cam(layer(pages),1))
class Shore:
    def __init__(s,warm=0):
        s.w=warm;s.sky=grad([(0,'140a1e'),(.25,'46203c'),(.42,'c2603c'),(.5,'f0a860'),(.501,'5a2c34'),(1,'1a0c16')] if warm else [(0,'040814'),(.3,'10294a'),(.5,'4d7ba0'),(.501,'123050'),(1,'050d1a')])
        def bk(c):
            if not warm: stars(c,160,820,.9);moon(c,420,560,115)
            else:
                g=C.RadialGradient(420,985,10,420,985,120);g.add_color_stop_rgba(0,1,.96,.8,1);g.add_color_stop_rgba(1,1,.78,.45,1);c.save();c.rectangle(0,0,CW,1050);c.clip();c.set_source(g);c.arc(420,985,118,0,7);c.fill();c.restore()
        s.bk=layer(bk)
        dk=hexc('06070d');rim=hexc('ffb676' if warm else 'b4d4f2')
        def fr(c):
            r=random.Random(5)
            for q,o in((rim,-4),(dk,0)):
                c.set_source_rgba(*q);poly(c,[(520,1420+o),(640,1378+o),(800,1366+o),(960,1350+o),(1120,1330+o),(1300,1320+o),(1300,1700),(400,1700),(440,1470+o)])
            c.set_source_rgba(*dk);c.rectangle(0,1560,CW,600);c.fill();poly(c,[(-100,1530),(120,1500),(420,1512),(700,1540),(1300,1520),(1300,1700),(-100,1700)])
            fig(c,man_back,835,1382,.95,dk,rim,(-4,-3))
        s.fr=layer(fr)
        def bt(c): # yelkenli
            for q,o in((rim,(-3,-2)),(dk,(0,0))):
                c.save();c.translate(100+o[0],200+o[1]);c.set_source_rgba(*q);poly(c,[(-70,0),(70,0),(48,28),(-46,28)]);c.set_line_width(5);c.move_to(0,0);c.line_to(0,-150);c.stroke();c.move_to(6,-145);c.line_to(62,-14);c.line_to(6,-14);c.fill();c.move_to(-6,-125);c.line_to(-46,-14);c.line_to(-6,-14);c.fill();c.restore()
        s.bt=layer(bt,200,250)
    def draw(s,t,u):
        z=1.02+.08*u;img=over(cam(s.sky,z),cam(s.bk,z));e=env(t);X=W/2+z*(420-CW/2);hy=int(H/2+z*(1050-CH/2));Y=H/2+z*((985 if s.w else 560)-CH/2)
        glow(img,X,Y,560,(80,150,255) if s.w else (255,225,190),.38+.12*e)
        # su isiltilari
        ov=np.zeros((H,W),np.uint8)
        for i in range(230):
            a,b,q,o=P[i];d=b**1.6;y=hy+4+d*560;spread=40+260*d;x=X+(a-.5)*2*spread*(1 if i<150 else 3.2)+14*math.sin(t*(.8+q)+i);L=(10+70*d)*(.5+.5*math.sin(t*(1.2+2*q)+i*1.7))
            if L>4:cv2.line(ov,(int(x-L),int(y)),(int(x+L),int(y)),int((210 if i<150 else 80)*(1-.55*d)),1+int(3*d),cv2.LINE_AA)
        img=cv2.add(img,cv2.merge([cv2.convertScaleAbs(ov,alpha=k) for k in((.35,.65,1) if s.w else (.95,.85,.7))]))
        sc=.95/(1+1.6*u);bx=X-60-120*u;by=hy+30*sc+5*math.sin(t*1.2)
        M=np.float32([[sc,.03*math.sin(t),bx-100*sc],[0,sc,by-228*sc]]);b=cv2.warpAffine(s.bt,M,(W,H),flags=cv2.INTER_AREA if sc<.5 else cv2.INTER_LINEAR);img=over(img,b)
        fog(img,t,hy-190,330,(110,120,200) if s.w else (200,175,150),.25,18)
        img=over(img,cam(s.fr,z,0,-1.2*math.sin(t*1.5)))
        for k in range(3): # kiyi kopugu
            y0=1478+k*24+13*math.sin(t*.9+k*1.3);pts=np.array([[x,int(y0+7*math.sin(x/70+t*.8+k)+4*math.sin(x/27-t))] for x in range(0,int(470-k*40),12)],np.int32)
            o=img.copy() if 0 else None;cv2.polylines(img,[pts],False,(120,125,150) if s.w else (150,135,115),2,cv2.LINE_AA)
        return img
class Climb:
    def __init__(s,warm=1):
        s.sky=grad([(0,'150a18'),(.3,'4a1f34'),(.55,'c25a38'),(.72,'e9a25a'),(1,'2a1014')] if warm else [(0,'060a14'),(.35,'1a2c44'),(.65,'5f7f98'),(1,'0c1420')]);s.w=warm
        def m(c):
            hill(c,1120,70,8,'7a3434' if warm else '2c4660','2a1018' if warm else '0c1826')
        s.m=layer(m);s.m2=layer(lambda c:hill(c,1230,46,15,'4a1e28' if warm else '1a2e44','16080e' if warm else '08101c'))
        s.dk=hexc('07040a');s.rim=hexc('ffb070' if warm else 'b9d6ee')
        def gr(c):
            c.save();c.set_source_rgba(*s.rim);c.set_line_width(5);c.move_to(-50,1530);c.curve_to(300,1450,700,1330,1260,1130);c.stroke();c.set_source_rgba(*s.dk);c.move_to(-50,1532);c.curve_to(300,1452,700,1332,1260,1132);c.line_to(1260,2200);c.line_to(-50,2200);c.fill();c.restore()
        s.gr=layer(gr)
    def draw(s,t,u):
        z=1.03+.05*u;img=cam(s.sky,z);e=env(t);glow(img,760,1000,620,(70,140,255) if s.w else (230,210,180),.42+.12*e)
        img=over(img,cam(s.m,z,-14*u));fog(img,t,860,360,(90,110,220) if s.w else (200,180,160),.32);img=over(img,cam(s.m2,z,-24*u));img=over(img,cam(s.gr,z))
        q=.30+.30*u;B=lambda a,b,c,d:(1-q)**3*a+3*(1-q)**2*q*b+3*(1-q)*q*q*c+q**3*d
        x=B(-50,300,700,1260);y=B(1530,1450,1330,1130);ph=t*3.1;bob=abs(math.sin(ph))*6
        def f(c): # kambur, sirtinda kaya; saga dogru yurur
            S=math.sin(ph);Cc=math.cos(ph);k1=max(0,Cc)*22;k2=max(0,-Cc)*22
            for sg,k in((-1,k2),(1,k1)):
                fx=sg*S*42;limb(c,[(0,-120-bob),(26+fx*.45,-66-k*.5),(fx,-8-k)],28 if sg>0 else 25);limb(c,[(fx+2,-6-k),(fx+22,-5-k)],16)
            b=-bob
            poly(c,[(-22,-112+b),(20,-108+b),(34,-150+b),(78,-214+b),(86,-244+b),(52,-262+b),(10,-236+b),(-20,-176+b)])
            limb(c,[(62,-236+b),(96,-258+b)],34);ell(c,108,-262+b,28,24,.5);poly(c,[(84,-272+b),(96,-292+b),(120,-290+b),(134,-272+b),(122,-264+b),(100,-262+b)])
            limb(c,[(62,-228+b),(66,-268+b),(26,-318+b)],20)
            poly(c,[(-128,-250+b),(-140,-330+b),(-92,-404+b),(-10,-420+b),(56,-384+b),(72,-318+b),(44,-262+b),(-12,-226+b),(-80,-214+b)])
        def L(c):
            fig(c,f,x,y+4,.92,s.dk,s.rim,(4,-3));c.translate(x,y+4);c.scale(.92,.92);c.set_source_rgba(1,.8,.6,.16);c.set_line_width(4)
            for p in([(-90,-360),(-50,-320),(-60,-270)],[(-10,-400),(10,-350),(50,-330)],[(-50,-320),(0,-300)]):
                c.move_to(p[0][0],p[0][1]-bob);[c.line_to(a,b-bob) for a,b in p[1:]];c.stroke()
        img=over(img,cam(layer(L),z))
        for i in range(70):
            a,b,qq,o=P[i];xx=(a*1300-t*(160+260*qq))%1300-100;yy=700+b*900+30*math.sin(t+i);glow(img,xx,yy,3+5*o,(150,190,240) if s.w else (250,240,230),.5,1.2)
        return img
class Autumn:
    def __init__(s,p=0):
        s.sky=grad([(0,'1a1018'),(.35,'5a3226'),(.62,'c98a48'),(.66,'6a4024'),(1,'160c0a')])
        def bk(c):
            r=random.Random(3)
            for i in range(9):
                x=i*150+r.uniform(-30,30);c.set_source_rgba(.36,.2,.13,.75);tree(c,x,1200,150,-1.57,18,7,r)
            for i in range(420):
                x=r.random()*CW;y=r.gauss(760,130);c.set_source_rgba(*r.choice([(.75,.38,.14,.5),(.85,.52,.2,.5),(.6,.24,.12,.5)]));ell(c,x,y,r.uniform(8,26),r.uniform(6,16),r.random()*3)
        s.bk=layer(bk)
        dk=hexc('0c0707');s.dk=dk;s.rim=hexc('ffc27c')
        def fr(c):
            hill(c,1392,10,6,'1a0e0a','070404');r=random.Random(9)
            c.set_source_rgba(*dk);tree(c,1090,1420,270,-1.68,62,9,r)
            for i in range(520):
                a=r.random()*6.3;q=r.random()**.5;c.set_source_rgba(*r.choice([(.55,.25,.08,.95),(.75,.4,.12,.95),(.4,.15,.07,.95),(.85,.55,.2,.95)]));ell(c,930+q*430*math.cos(a),520+q*300*math.sin(a),r.uniform(7,17),r.uniform(5,10),r.random()*3)
            for i in range(300):
                c.set_source_rgba(*r.choice([(.45,.2,.08,.9),(.6,.3,.1,.9),(.3,.12,.06,.9)]));ell(c,r.random()*CW,1392+r.random()**2*120,r.uniform(6,14),r.uniform(2,5),r.uniform(-.4,.4))
            for q,o in((s.rim,(-3,-2)),(dk,(0,0))): # salincak iskeleti
                c.save();c.translate(*o);c.set_source_rgba(*q)
                limb(c,[(150,1400),(215,860),(280,1400)],15);limb(c,[(690,1400),(755,860),(820,1400)],15);limb(c,[(205,862),(765,862)],17);c.restore()
        s.fr=layer(fr)
    def draw(s,t,u):
        z=1.02+.09*u;img=cam(s.sky,z);e=env(t);glow(img,420,1060,680,(60,140,235),.42+.1*e);img=over(img,cam(s.bk,1+(z-1)*.5));fog(img,t,920,400,(90,140,210),.32)
        img=over(img,cam(s.fr,z))
        def sw(c):
            for px,A,ph,man in((370,.05,0,1),(610,.30*(1-.75*u),1.0,0)):
                a=A*math.sin(t*2.0+ph);c.save();c.translate(px,866);c.rotate(a)
                for q,o in((s.rim,-2),(s.dk,0)):
                    c.set_source_rgba(*q);c.set_line_width(4)
                    for d in(-44,44):c.move_to(d+o,0);c.line_to(d+o,392)
                    c.stroke();c.rectangle(-58+o,388+o,116,13);c.fill()
                if man:
                    def b(c):
                        limb(c,[(-16,-6),(-24,62),(-20,122)],27);limb(c,[(16,-6),(24,62),(20,122)],27);limb(c,[(-20,126),(-24,129)],20);limb(c,[(20,126),(24,129)],20)
                        poly(c,[(-40,6),(40,6),(46,-60),(50,-128),(24,-150),(-24,-150),(-50,-128),(-46,-60)])
                        limb(c,[(-44,-126),(-60,-76),(-46,-116)],20);limb(c,[(44,-126),(60,-76),(46,-116)],20)
                        limb(c,[(0,-146),(0,-160)],24);ell(c,0,-178,25,28);ell(c,0,-187,28,25)
                    fig(c,b,0,388,.95,s.dk,s.rim,(-3,-3))
                c.restore()
        img=over(img,cam(layer(sw),z))
        def lv(c):
            K=[(.8,.42,.13),(.9,.6,.22),(.6,.22,.1),(.7,.33,.1)]
            for i in range(46):
                a,b,q,o=P[i];y=(b*2100+t*(90+110*q))%2100-60;x=(a*1300+80*math.sin(t*(.7+q)+i)-t*40)%1300-60;f=abs(math.cos(t*(1.4+2*q)+i));k=K[i%4];v=.65+.35*f
                c.set_source_rgba(k[0]*v,k[1]*v,k[2]*v,1);S=8+13*o;c.save();c.translate(x,y);c.rotate(t*(q-.5)*3+i);c.scale(S,S*(.25+.75*f)*.62);c.move_to(-1.2,0);c.curve_to(-.4,-1.1,.6,-.9,1.3,0);c.curve_to(.6,.9,-.4,1.1,-1.2,0);c.fill();c.restore()
        return over(img,cam(layer(lv),1))
SC=[(a,b,globals()[k],p) for a,b,k,p in K['sc']]
XF=.35;_i={}
def scene(i,t):
    a,b,k,p=SC[i]
    if i not in _i:_i[i]=k() if p is None else k(p);_i[i].ab=(a,b)
    return _i[i].draw(t,min(1,max(0,(t-a+XF)/(b-a+2*XF))))
# ---------- lyrics
L=K['L']
def text(lines,size,yc,font='Crimson Text',it=C.FONT_SLANT_NORMAL,bold=1,col=(1,.97,.9),sp=0):
    _s,_c=cv(8,8);_c.select_font_face(font,it,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);_c.set_font_size(size);size*=min(1,900/max(_c.text_extents(l)[4] for l in lines))
    def f(c):
        c.select_font_face(font,it,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(size);lh=size*1.08
        for i,l in enumerate(lines):
            adv=[c.text_extents(ch)[4]+sp for ch in l] if sp else None
            w=sum(adv)-sp if sp else c.text_extents(l)[4]
            x=W/2-w/2;y=yc+(i-(len(lines)-1)/2)*lh+size*.32
            if sp:
                for ch,a in zip(l,adv):c.move_to(x,y);c.show_text(ch);x+=a
            else:c.move_to(x,y);c.show_text(l)
    s,c=cv(W,H);c.set_source_rgba(0,0,0,1);f(c);sh=arr(s);sh=cv2.resize(cv2.GaussianBlur(cv2.resize(sh,None,fx=.25,fy=.25),(0,0),3.2),(W,H));sh=cv2.convertScaleAbs(sh,alpha=1.5)
    s,c=cv(W,H);c.set_source_rgba(*col);f(c);tx=arr(s)
    bg=cv2.multiply(sh,cv2.merge([255-tx[:,:,3]]*4),scale=1/255);return cv2.add(bg,tx)
_t={}
def T(key,*a,**k):
    if key not in _t:_t[key]=text(*a,**k)
    return _t[key]
def put(img,tx,a,dy=0):
    if a<=.01:return img
    ys=np.where(tx[:,:,3].max(1)>0)[0];y0,y1=ys[0],ys[-1]+1;d=int(dy);img[y0+d:y1+d]=over(img[y0+d:y1+d],tx[y0:y1],a);return img
_x=np.arange(256)/255
GL=np.dstack([np.clip(255*(_x**p*g),0,255) for p,g in K.get('g') or [(1,1)]*3]).astype(np.uint8).reshape(1,256,3)
_q=1-.66*np.exp(-np.abs((np.arange(H)-400)/250.)**4);TZ=cv2.merge([(255*np.repeat(_q[:,None],W,1)).astype(np.uint8)]*3);WH=np.full((H,W,3),255,np.uint8)
def frame(n):
    t=T0+n/FPS
    i=next(j for j,s in enumerate(SC) if t<s[1] or j==len(SC)-1);img=scene(i,t)
    if i+1<len(SC) and t>SC[i][1]-XF: img=cv2.addWeighted(img,1-(q:=.5*(t-SC[i][1]+XF)/XF),scene(i+1,t),q,0)
    elif i and t<SC[i][0]+XF: img=cv2.addWeighted(img,1-(q:=.5*(SC[i][0]+XF-t)/XF),scene(i-1,t),q,0)
    img=cv2.multiply(img,VIG,scale=1/255)
    if t<L[-1][0]+.2: img=cv2.multiply(img,LZ,scale=1/255)
    for j,(a,l) in enumerate(L[:-1]):
        if l is None:continue
        b=L[j+1][0];al=sm(t,a-.18,a+.12)*(1-sm(t,b-.24,b-.06))
        if al>0: img=put(img,T('l'+l,l.split('|'),94,1505),al,14*(1-sm(t,a-.18,a+.25)))
    if K.get('g') is not None: img=cv2.LUT(img,GL)
    a=sm(t,T0+.05,T0+.45)*(1-sm(t,T0+4.2,T0+4.9))
    if a>0:
        img=cv2.multiply(img,cv2.convertScaleAbs(TZ,alpha=a*.62) if 0 else cv2.addWeighted(TZ,a,WH,1-a,0),scale=1/255)
        img=put(img,T('t1',K['title'],118,330),a);img=put(img,T('t2',['Halil İbrahim Alsancak'],58,330+64*len(K['title'])+48,it=C.FONT_SLANT_ITALIC,bold=0,col=(1,.85,.62)),a)
    a=sm(t,L[-1][0]+.1,L[-1][0]+1)
    if a>0:
        img=put(img,T('e1',[K['ad']],88,1470),a);img=put(img,T('e2',['Halil İbrahim Alsancak'],60,1580,it=C.FONT_SLANT_ITALIC,bold=0,col=(1,.85,.62)),a)
    g=n%6;img=cv2.subtract(cv2.add(img,GRP[g]),GRN[g])
    f=1-sm(t,T1-1,T1-.05)
    return cv2.convertScaleAbs(img,alpha=f) if f<1 else img
if __name__=='__main__':
    N=int((T1-T0)*FPS)
    if sys.argv[2]=='s':
        import time
        ims=[]
        for x in sys.argv[3:]:
            q=time.time();f=frame(int((float(x)-T0)*FPS));print(x,round(time.time()-q,2));q=time.time();frame(int((float(x)-T0)*FPS)+1);print('  2nd',round(time.time()-q,2));ims.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA))
        cv2.imwrite('w/s_'+sys.argv[1]+'.jpg',np.vstack([np.hstack(ims[i:i+4]+[ims[0]*0]*(4-len(ims[i:i+4]))) for i in range(0,len(ims),4)]))
    else:
        a,b=int(sys.argv[2]),min(N,int(sys.argv[3]));o=sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','22','-maxrate','3600k','-bufsize','7200k','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1','tmp_'+o],stdin=subprocess.PIPE,cwd='w')
        for n in range(a,b):p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();assert p.wait()==0
        import os;os.rename('w/tmp_'+o,'w/'+o)
