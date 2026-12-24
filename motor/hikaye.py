"""Hikâye ve bilgi videoları: sahneler motor/sahne/*.js içinde çizilir, Chrome kare kare çeker."""
import json, base64, subprocess, pathlib
from playwright.sync_api import sync_playwright
import meal
K = pathlib.Path(__file__).parent / "sahne"
def _sayfa(p, x, S, D):
    ep = {"sahne": x["sahne"], "kanca": x["kanca"], "ust": x["ust"], "bitis": x["bitis"], "kaynak": x.get("kaynak", ""), "turku": x.get("turku", 0), "alt": x.get("alt", ""), "simge": x.get("simge", ""), "s": S, "D": D,
          "cap": [[c.get("yazi") or c["oku"], c.get("ayet", "")] for c in x["cumleler"]]}
    h = "".join(f.read_text(encoding="utf8") for f in sorted(K.glob("*.js"))).replace("/*EP*/", json.dumps(ep, ensure_ascii=False)).replace("<style>", "<style>" + meal.FONT, 1)
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--disable-background-networking"]); pg = b.new_page(viewport={"width": 1080, "height": 1920}); hata = []
    pg.on("pageerror", lambda e: hata.append(str(e))); pg.set_content(h); pg.evaluate("Promise.all(['600 60px CT','60px Q'].map(f=>document.fonts.load(f,'aمر')))")
    if hata: raise SystemExit("Sahne hatası: " + hata[0])
    return b, pg
kare = lambda pg, t: base64.b64decode(pg.evaluate("t=>{draw(t);return c.toDataURL('image/jpeg',.93)}", t).split(",")[1])
def video(x, S, D, cikti):
    with sync_playwright() as p:
        b, pg = _sayfa(p, x, S, D)
        f = subprocess.Popen(f"ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=in_range=full:out_range=tv,format=yuv420p -c:v libx264 -crf 19 -preset veryfast {cikti}".split(), stdin=subprocess.PIPE)
        for i in range(int(D * 30)): f.stdin.write(kare(pg, i / 30))
        f.stdin.close(); b.close()
        if f.wait(): raise SystemExit("ffmpeg hatası")
def onizleme(x, S, D, yol):
    """her sahneden bir kare: çizimleri kontrol etmek için"""
    import cv2, numpy as np
    with sync_playwright() as p:
        b, pg = _sayfa(p, x, S, D); ts = [a + d * .72 for a, d in pg.evaluate("C.slice(0,-1).map((c,i)=>[c,Math.min(D-2.6,C[i+1])-c])")] + [D - .5]
        o = [cv2.resize(cv2.imdecode(np.frombuffer(kare(pg, t), np.uint8), 1), (360, 640), interpolation=cv2.INTER_AREA) for t in ts]; b.close()
    cv2.imwrite(str(yol), np.hstack(o))
