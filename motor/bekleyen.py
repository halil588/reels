"""Videosu henüz olmayan, onaylı (ya da test) işleri listeler. Metin değişirse yeniden üretir."""
import json, glob, subprocess, hashlib
for f in sorted(glob.glob("isler/*.json")):
    x = json.load(open(f, encoding="utf8"))
    if x.get("durum") not in ("onaylandi", "test"): continue
    if x.get("tur") in ("sarki", "3b"): continue  # şarkı klipleri ve 3B videolar burada üretilmez, "sarkilar" dalına hazır konur
    r = subprocess.run(["git", "show", f"videolar:{x['id']}.json"], capture_output=True)
    p = [x.get("giris_oku")] + [a.get("oku") or a["meal"] for a in x["ayetler"]] if x["tur"] == "meal" else [a["oku"] for a in x["cumleler"]]
    if r.returncode == 0 and (p is None or json.loads(r.stdout)["metin"] == p): continue
    print(f)
