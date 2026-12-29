"""youtube-sira.json içindeki `durum: "yukle"` videoları YouTube'a yükler.

Anahtarlar GitHub secret olarak gelir; hiçbir zaman ekrana yazılmaz.
Her yüklemeden sonra dosya hemen kaydedilir, böylece aynı video iki kez çıkmaz.
"""
import datetime, json, os, re, subprocess, sys, tempfile, time, zoneinfo
import urllib.error, urllib.parse, urllib.request

DOSYA = "youtube-sira.json"
EN_COK = int(os.environ.get("EN_COK") or 3)
DEPO = "https://raw.githubusercontent.com/halil588/reels/"


def gizli(ad):
    v = os.environ.get(ad, "").strip().strip('"')
    if v.startswith("{"):  # Google'ın indirdiği JSON'un tamamı yapıştırılmış
        d = json.loads(v)
        d = d.get("web") or d.get("installed") or d
        v = d["client_secret" if ad == "YT_CLIENT_SECRET" else "client_id"]
    if not v:
        sys.exit(f"{ad} secret bulunamadı")
    print(f"::add-mask::{v}")
    return v


def istek(url, veri=None, basliklar=None, yontem=None, sure=600):
    r = urllib.request.Request(url, data=veri, headers=basliklar or {}, method=yontem)
    return urllib.request.urlopen(r, timeout=sure)


def hata_nedeni(e):
    try:
        d = json.loads(e.read())
    except Exception:
        return str(e.code), ""
    h = d.get("error")
    if isinstance(h, dict):
        return (h.get("errors") or [{}])[0].get("reason", str(e.code)), h.get("message", "")
    return str(h), d.get("error_description", "")


def yenileme():
    """Refresh token'ı ayıklar; değeri değil, yalnızca biçimini bildirir."""
    v = os.environ.get("YT_REFRESH_TOKEN", "").strip()
    if not v:
        sys.exit("YT_REFRESH_TOKEN secret bulunamadı")
    m = re.search(r"1//[A-Za-z0-9_-]+", v)
    tur = ("access token" if v.startswith("ya29") else "tek kullanımlık kod" if v.startswith("4/")
           else "istemci gizli kodu" if v.startswith("GOCSPX") else "refresh token" if m else "tanınmayan yazı")
    print(f"YT_REFRESH_TOKEN biçimi: {tur}, uzunluk {len(v)}, ayıklanan {len(m[0]) if m else 0}, "
          f"boşluk {'var' if re.search(chr(92) + 's', v) else 'yok'}, 1// ile başlıyor: {v.startswith('1//')}")
    v = m[0] if m else v
    print(f"::add-mask::{v}")
    return v


def erisim():
    veri = urllib.parse.urlencode({
        "client_id": gizli("YT_CLIENT_ID"), "client_secret": gizli("YT_CLIENT_SECRET"),
        "refresh_token": yenileme(), "grant_type": "refresh_token"}).encode()
    try:
        t = json.load(istek("https://oauth2.googleapis.com/token", veri))["access_token"]
    except urllib.error.HTTPError as e:
        sys.exit("Google girişi olmadı: %s %s" % hata_nedeni(e))
    print(f"::add-mask::{t}")
    return t


def yukle(t, v):
    if not v["video_url"].startswith(DEPO):
        raise ValueError("video_url bu depodan olmalı")
    if not 0 < len(v["baslik"]) <= 100:
        raise ValueError("başlık 1-100 karakter olmalı")
    with tempfile.NamedTemporaryFile(suffix=".mp4") as f:
        with istek(v["video_url"]) as g:
            f.write(g.read())
        f.flush()
        boy = os.path.getsize(f.name)
        bilgi = {
            "snippet": {"title": v["baslik"], "description": v["aciklama"], "categoryId": "27",
                        "defaultLanguage": "tr", "defaultAudioLanguage": "tr"},
            "status": {"privacyStatus": v.get("gizlilik", "public"), "selfDeclaredMadeForKids": False,
                       "containsSyntheticMedia": True}}
        with istek("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                   json.dumps(bilgi).encode(),
                   {"Authorization": "Bearer " + t, "Content-Type": "application/json; charset=UTF-8",
                    "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(boy)}) as g:
            yer = g.headers["Location"]
        f.seek(0)
        with istek(yer, f.read(), {"Authorization": "Bearer " + t, "Content-Type": "video/mp4"}, "PUT") as g:
            return json.load(g)


def kaydet(sira, mesaj):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(sira, f, ensure_ascii=False, indent=1)
        f.write("\n")
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return
    subprocess.run(["git", "commit", "-qm", mesaj, DOSYA], check=True)
    for _ in range(5):
        if subprocess.run(["git", "push", "-q", "origin", "HEAD:main"]).returncode == 0:
            return
        subprocess.run(["git", "pull", "-q", "--rebase", "origin", "main"], check=True)
        time.sleep(2)
    sys.exit("Kayıt gönderilemedi, yükleme durduruldu")


def tur():
    """Zamanı gelenleri yükler; 0 = sorun yok, 1 = en az bir hata."""
    sira = json.load(open(DOSYA, encoding="utf-8"))
    simdi = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%dT%H:%M")
    # "zaman" varsa (Europe/Berlin) saati gelmeden yüklenmez
    bekleyen = [v for v in sira["videolar"] if v["durum"] == "yukle" and v.get("zaman", "") <= simdi][:EN_COK]
    if not bekleyen:
        print("Bekleyen video yok")
        return 0
    t, kotu = erisim(), 0
    for v in bekleyen:
        # Yükleme yarıda kesilirse video kendiliğinden yeniden denenmez (çift çıkmasın)
        v["durum"] = "yukleniyor"
        kaydet(sira, f"YouTube: {v['id']} yükleniyor")
        try:
            c = yukle(t, v)
        except urllib.error.HTTPError as e:
            neden, mesaj = hata_nedeni(e)
            sinir = neden in ("uploadLimitExceeded", "quotaExceeded", "rateLimitExceeded")
            v["durum"] = "yukle" if sinir else "hata"
            v["hata"] = f"{neden}: {mesaj}"[:300]
            kaydet(sira, f"YouTube: {v['id']} yüklenemedi ({neden})")
            print(v["id"], v["hata"])
            kotu = 1
            if sinir:
                break
            continue
        except ValueError as e:
            v["durum"], v["hata"], kotu = "hata", str(e), 1
            kaydet(sira, f"YouTube: {v['id']} yüklenemedi")
            continue
        v.pop("hata", None)
        v["durum"] = "yuklendi"
        v["youtube_url"] = "https://www.youtube.com/watch?v=" + c["id"]
        v["yuklendi"] = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%dT%H:%M")
        v["kanal"] = c["snippet"].get("channelTitle", "")
        v["gorunurluk"] = c["status"]["privacyStatus"]
        kaydet(sira, f"YouTube: {v['id']} yüklendi")
        print(v["id"], v["youtube_url"], v["kanal"], v["gorunurluk"])
    return kotu


def siradaki_dk():
    """Sıradaki zamanlı videoya kaç dakika var (yoksa None)."""
    b = zoneinfo.ZoneInfo("Europe/Berlin")
    simdi = datetime.datetime.now(b)
    z = [datetime.datetime.fromisoformat(v["zaman"]).replace(tzinfo=b)
         for v in json.load(open(DOSYA, encoding="utf-8"))["videolar"] if v["durum"] == "yukle" and v.get("zaman")]
    return min(((t - simdi).total_seconds() / 60 for t in z), default=None)


def main():
    """GitHub'ın saatli çalıştırması güvenilir değil: sıradaki videonun saati yakınsa
    kapanmayıp bekler, böylece video saatinde çıkar. BEKLE = en çok kaç dakika."""
    bitis = time.time() + 60 * float(os.environ.get("BEKLE") or 0)
    kotu = 0
    while True:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            subprocess.run(["git", "pull", "-q", "--rebase", "origin", "main"], check=True)
        if tur():
            kotu = 1
            break  # hata/sınır: hemen yeniden deneme, sonraki çalışma bakar
        dk = siradaki_dk()
        if dk is None or time.time() + 60 * dk > bitis:
            print("Yakında video yok, kapanıyor")
            break
        time.sleep(max(20, min(300, 60 * dk + 5)))
    sys.exit(kotu)


if __name__ == "__main__":
    main()
