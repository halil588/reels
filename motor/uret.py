"""isler/*.json -> cikti/<id>.mp4. Kullanım: python motor/uret.py [--sessiz] is.json ..."""
import sys, json, subprocess, pathlib, soundfile as sf, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import ses
SESSIZ = "--sessiz" in sys.argv
if SESSIZ:  # anahtarsız deneme: konuşma yerine süre kadar düşük ses
    ses.ses_bul = lambda: "x"; ses.oku = lambda m, s, h=.9: np.random.default_rng(1).normal(size=int(len(m) * .075 * ses.SR)) * .01
kok = pathlib.Path(__file__).resolve().parent.parent; (kok / "cikti").mkdir(exist_ok=True)
for yol in [a for a in sys.argv[1:] if not a.startswith("--")]:
    x = json.load(open(yol, encoding="utf8")); ad = x["id"]; c = kok / "cikti"
    if x["tur"] == "meal":
        import meal
        P = [(x["giris_oku"], 1.3)] + [(a.get("oku") or a["meal"], 1.35) for a in x["ayetler"]]
        o, S, D = ses.diz(P, hiz=x.get("hiz", .8)); meal.hazirla(x, S, D); meal.video(c / "v.mp4")
    elif x["tur"] in ("hikaye", "bilgi"):
        import hikaye
        P = [(a["oku"], a.get("ara", .8)) for a in x["cumleler"]]
        o, S, D = ses.diz(P, bas=.6, son=x.get("turku", 0) + 3.2, hiz=x.get("hiz", .8))
        if "--onizle" in sys.argv: hikaye.onizleme(x, S, D, c / f"{ad}.jpg"); continue
        hikaye.video(x, S, D, c / "v.mp4")
    elif x["tur"] == "ses":  # 3B filmler için yalnız anlatım: görüntü küçük siyah kare
        o, S, D = ses.diz(P := [(a["oku"], a.get("ara", .8)) for a in x["cumleler"]], bas=.6, son=x.get("turku", 0) + 3.6, hiz=x.get("hiz", .8))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=black:s=108x192:r=5:d={D}", "-c:v", "libx264", "-pix_fmt", "yuv420p", c / "v.mp4"], check=True)
    else: raise SystemExit("Bilinmeyen tür: " + x["tur"])
    sf.write(c / "ses.wav", o, ses.SR); w, r = ses.ruzgar(S[-1][1] + 1.5 if x.get("turku") else D); sf.write(c / "ruzgar.wav", w, r)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", c / "v.mp4", "-i", c / "ses.wav", "-i", c / "ruzgar.wav", "-filter_complex",
        "[1:a]aresample=48000,highpass=f=70,equalizer=f=170:t=q:w=1:g=1.5,acompressor=threshold=0.12:ratio=2.5:attack=8:release=120,pan=stereo|c0=c0|c1=c0[v];[2:a]aresample=48000[w];[v][w]amix=2:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5,aresample=48000" + (f",afade=t=out:st={S[-1][1] + .5}:d=1,apad" if x.get("turku") else "") + "[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(D), "-movflags", "+faststart", c / f"{ad}.mp4"], check=True)
    json.dump({"id": ad, "sure": D, "zaman": S, "metin": [p[0] for p in P]}, open(c / f"{ad}.json", "w"), ensure_ascii=False)
    for g in ("v.mp4", "ses.wav", "ruzgar.wav"): (c / g).unlink()
    print("Hazır:", ad, D, "saniye")
