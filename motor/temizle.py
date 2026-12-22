"""Paylaşılıp 21 günü geçen videoları siler (iş dosyaları kalır)."""
import sys, glob, os, json, time, datetime as d
for f in glob.glob(sys.argv[1] + "/*.mp4"):
    i = os.path.join(os.environ.get("GITHUB_WORKSPACE", "."), "isler", os.path.basename(f)[:-4] + ".json")
    if os.path.exists(i):
        t = json.load(open(i, encoding="utf8")).get("paylasildi")
        if t and d.date.fromisoformat(t[:10]) < d.date.today() - d.timedelta(days=21): os.remove(f)
