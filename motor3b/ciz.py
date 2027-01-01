"""python ciz.py <film> onizle t1,t2,.. EN BOY ORNEK  |  python ciz.py <film> parca i n EN BOY ORNEK"""
import sys,os,pathlib
DUNYA={'kara_tren':('dunya.py','insan.py'),**{f'yunus{i}':('temel.py','col.py','insan.py','arap.py','anadolu.py') for i in range(1,8)},**{f'masal{i}':('temel.py','col.py','insan.py','arap.py','anadolu.py') for i in range(0,8)}}  # filmin kullandığı dünya dosyaları
KOK=pathlib.Path(__file__).resolve().parent
for d in(*DUNYA.get(sys.argv[1],('temel.py','col.py','insan.py','arap.py')),f'filmler/{sys.argv[1]}.py'):exec(compile((KOK/d).read_text(encoding='utf8'),d,'exec'))
en,boy,orn=map(int,sys.argv[-3:]);rset(en,boy,orn);S.render.threads_mode='AUTO';FPS=30;C_=pathlib.Path(os.environ.get('CIKTI3B') or KOK.parent/'cikti3b');C_.mkdir(exist_ok=True)
def ciz(t,yol):
    i=max(k for k,(b,_) in enumerate(CEKIM) if b<=t+1e-6);b=CEKIM[i][0];s=CEKIM[i+1][0] if i+1<len(CEKIM) else SURE
    sifirla(CEKIM[i][1].__name__)
    CEKIM[i][1]((t-b)/(s-b),t-b,t);bitir(t) if 'bitir' in globals() else None;S.render.filepath=str(yol);k=time.time();bpy.ops.render.render(write_still=True);print('SURE',round(t,2),CEKIM[i][1].__name__,round(time.time()-k,1),flush=True)
if sys.argv[2]=='onizle':
    for t in map(float,sys.argv[3].split(',')):ciz(t,C_/f'o_{t:06.2f}.png')
else:
    import numpy as np,cv2,subprocess;sys.path.insert(0,str(KOK));YT=en>boy
    if YT:import kur_yatay as kur
    else:import kur
    i,n=int(sys.argv[3]),int(sys.argv[4]);N=round(SURE*FPS);a,b=N*i//n,N*(i+1)//n;o=C_/f'p_{i:03d}.mp4';film=kur.Film(sys.argv[1],SURE)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080' if YT else '1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p',str(o)],stdin=subprocess.PIPE)
    for k in range(a,b):
        y=C_/f'g{i}.png';ciz(k/FPS,y);p.stdin.write(film.kare(cv2.imread(str(y)),k/FPS).tobytes())
    p.stdin.close();assert p.wait()==0;y.unlink();print('BITTI',a,b)
