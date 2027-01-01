"""Metni Cartesia'daki klon sesle okutur, cümleleri zaman çizgisine dizer."""
import os, io, time, json, urllib.request, urllib.parse, urllib.error
import numpy as np, soundfile as sf
API = "https://api.cartesia.ai"; SR = 44100
AD = os.environ.get("CARTESIA_SES_ADI", "Halil ibrahim Alsancak")  # 24 Aralık 2026'da seçilen klon ses (kısa videolar)
MASAL = "18bb61bb-1bae-4f37-9d8b-aadf3be8678c"  # 1 Ocak 2027 masal sesi: aynı adı taşır, yalnız uzun anlatılarda kimliğiyle kullanılır

def _istek(yol, govde=None):
    h = {"Authorization": "Bearer " + os.environ["CARTESIA_API_KEY"].strip(), "Cartesia-Version": "2026-08-14",
         "Content-Type": "application/json", "User-Agent": "reels-otomasyon/1.0"}
    for deneme in range(4):
        try:
            r = urllib.request.Request(API + yol, headers=h, data=json.dumps(govde).encode() if govde else None)
            with urllib.request.urlopen(r, timeout=120) as c: return c.read()
        except urllib.error.HTTPError as e:
            ayrinti = e.read()[:300].decode("utf8", "replace")
            if e.code in (429, 500, 502, 503) and deneme < 3: time.sleep(4 * (deneme + 1)); continue
            raise SystemExit(f"Cartesia hatası {e.code}: {ayrinti}")

def ses_bul():
    v = json.loads(_istek("/voices?is_owner=true&limit=100"))["data"]
    v = [x for x in v if (x.get("created_at") or "")[:10] < "2027-01-01"]  # 1 Ocak 2027 ve sonrası masal sesleri; kısa videolar 24 Aralık sesinde kalır
    if not v: raise SystemExit("Bu Cartesia hesabında klon ses bulunamadı.")
    sade = lambda a: "".join(c for c in a.lower().replace("i̇", "i").replace("ı", "i") if c.isalnum())
    u = [x for x in v if sade(AD) in sade(x["name"])]; u.sort(key=lambda x: x.get("created_at") or "", reverse=True)  # aynı adda en yenisi
    if not u: u = [x for x in v if "alsancak" in sade(x["name"])]  # yeni ad bulunamazsa yayın aksamasın
    if not u and len(v) > 1: raise SystemExit(f"Adında '{AD}' geçen klon ses yok; hesapta {len(v)} ses var.")
    print("Klon ses bulundu:", (u or v)[0]["name"], (u or v)[0]["id"][:8]); return (u or v)[0]["id"]

def oku(metin, sesid, hiz=0.8):
    b = _istek("/tts/bytes", {"model_id": "sonic-3.6", "transcript": metin, "voice": {"id": sesid}, "language": "tr",
        "output_format": {"container": "wav", "encoding": "pcm_s16le", "sample_rate": SR}, "generation_config": {"speed": hiz, "volume": 1.2}})
    # akışla gelen WAV başlığında uzunluk yanlış olabilir: ham veriyi oku
    i = b.find(b"data"); y = np.frombuffer(b[i + 8:][: (len(b) - i - 8) // 2 * 2], "<i2").astype(np.float64) / 32768
    e = np.convolve(np.abs(y), np.ones(882) / 882, "same"); k = np.where(e > 0.006)[0]
    if len(k) < SR // 5: raise SystemExit("Boş ses döndü: " + metin[:40])
    y = y[max(0, k[0] - int(.06 * SR)): k[-1] + int(.14 * SR)].copy(); f = int(.012 * SR)
    y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y / np.sqrt((y[np.abs(y) > .02] ** 2).mean()) * .11

def diz(parcalar, bas=.9, son=2.0, hiz=.8):
    """parcalar: [(metin, sonraki_bosluk)] -> (dalga, [[bas, bit]], sure)"""
    sid = ses_bul(); t = bas; P = []; S = []
    for m, b in parcalar:
        y = oku(m, sid, hiz); P.append((t, y)); S.append([round(t, 3), round(t + len(y) / SR, 3)]); t += len(y) / SR + b
    D = round(S[-1][1] + son, 1); o = np.zeros(int(D * SR) + 1)
    for a, y in P: i = int(a * SR); o[i:i + len(y)] += y[: len(o) - i]
    return np.clip(o, -1, 1), S, D

def ruzgar(D, guc=.018):
    n = int(D * 22050); f = np.fft.rfftfreq(n, 1 / 22050); t = np.arange(n) / 22050; k = []
    for s in (1, 2):
        z = np.fft.irfft(np.fft.rfft(np.random.default_rng(s).normal(size=n)) * np.where(f > 40, 1 / (1 + (f / 260) ** 1.7), 0), n)
        k.append(z / z.std() * (.6 + .25 * np.sin(.5 * t + s) + .15 * np.sin(1.3 * t)))
    e = np.clip(t / 2, 0, 1) * np.clip((D - t) / 2, 0, 1)
    return np.stack(k, 1) * guc * e[:, None], 22050
