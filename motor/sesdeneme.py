"""Yeni bir klon sesi kısa bir metinle dener (yayınlanmaz). python motor/sesdeneme.py sesdeneme/x.json cikti"""
import sys, json, os, numpy as np, soundfile as sf
import ses
d = json.load(open(sys.argv[1])); cik = sys.argv[2]; os.makedirs(cik, exist_ok=True)
v = json.loads(ses._istek("/voices/" + d["ses"]))
print("Ses:", v.get("name"), "| dil:", v.get("language"), "| sahibi biz:", v.get("is_owner"), "|", v.get("created_at"))
def yaz(ad, sid, hiz):
    o = [np.zeros(int(.4 * ses.SR))]
    for m, b in d["parcalar"]: o += [ses.oku(m, sid, hiz), np.zeros(int(b * ses.SR))]
    y = np.clip(np.concatenate(o), -1, 1); sf.write(f"{cik}/{ad}.wav", y, ses.SR, subtype="PCM_16"); print(ad, round(len(y) / ses.SR, 1), "sn")
n = os.path.splitext(os.path.basename(sys.argv[1]))[0]
for h in d["hizlar"]: yaz(f"{n}-hiz{int(h * 100)}", d["ses"], h)
for x in json.loads(ses._istek("/voices?is_owner=true&limit=100"))["data"]: print("-", x["name"], x["id"][:8], x.get("created_at"))
for on in d.get("digerleri", []):
    x = next(x for x in json.loads(ses._istek("/voices?is_owner=true&limit=100"))["data"] if x["id"].startswith(on)); yaz(f"{n}-diger-{on}", x["id"], .8)
if d.get("eski_ses"): yaz(f"{n}-eski", ses.ses_bul(), .8)
