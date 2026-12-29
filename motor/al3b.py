"""tur "3b" işlerin bitmiş videosunu videolar-3b dalından videolar dalına kopyalar: python motor/al3b.py <videolar klasörü>"""
import glob, json, pathlib, subprocess, sys
hedef = pathlib.Path(sys.argv[1])
isler = [x for x in (json.load(open(f, encoding="utf8")) for f in sorted(glob.glob("isler/*.json"))) if isinstance(x, dict) and x.get("tur") == "3b" and x.get("durum") in ("onaylandi", "test")]
if isler and subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", "videolar-3b:refs/uc-boyut", "-f"]).returncode == 0:
    for x in isler:
        r = subprocess.run(["git", "show", f"refs/uc-boyut:{x['id']}.mp4"], capture_output=True); y = hedef / f"{x['id']}.mp4"
        if r.returncode == 0 and (not y.exists() or y.read_bytes() != r.stdout): y.write_bytes(r.stdout); print("3B alındı:", x["id"])
