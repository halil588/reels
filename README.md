# Reels otomasyonu

- `isler/<yayın>-<ad>.json`: her video için bir iş dosyası (metin, başlık, açıklama, yayın saati, Europe/Berlin).
- `durum`: `taslak` → `onaylandi` → `paylasildi`. Videosu yalnızca `onaylandi` ve `test` işlerin üretilir.
- `kontrol: "tamam"`: üretilen video izlenip dinlenerek kontrol edildi. Bu yoksa paylaşılmaz.
- GÜNLÜK PLAN (Halil İbrahim, 27.12.2026; eski saatlerin yerine): günde 5 video. 08.00 Osmanlı hikâyesi, 12.00 türkü hikâyesi, 16.00 asr-ı saadet, 18.00 Çanakkale hikâyesi (ilk metinler onaylanınca başlar), 20.00 şehit hikâyesi (günün son videosu). Şarkı, meal, dini bilgi ve peygamberler serisi paylaşılmaz.
- HİKÂYE UZUNLUĞU (Halil İbrahim, 27.12.2026): BÜTÜN yeni hikâyeler 3 veya 4 bölüm, her bölüm 110-120 saniye (0,8 hızda yaklaşık 140-150 kelime), art arda günlerde aynı saatte. Merakla başlar, sır son bölüme saklanır. Kaynakta olmayan olay uydurularak uzatılmaz; kaynak yetmezse Halil İbrahim'e söylenir. Bu tarihten önce üretilen videolar olduğu gibi kalır.
- TAKVİM (Halil İbrahim 27.12.2026'da 7 metni onayladı, "ilk bölümler bugünden başlasın" dedi): Hızır ve Padişah 1. bölüm 27.12 18.00, 2-4. bölümler 28, 29, 30.12 08.00. Neşe Öğretmen 1-3. bölümler 27, 28, 29.12 20.00. Memiş Arıbaş 30.12 20.00, Yahya Çavuş 28.12 18.00 (Çanakkale kuşağı), çamurlu kaftan 31.12 08.00, Sinan ve nargile 01.01 08.00. Metinler: https://claude.ai/artifact/M63LVqtfGyTPLohBghgo1J
- SIRADAKİ METİNLER (Halil İbrahim'in istediği hikâyeler; eski görev metinlerindeki "kısa metin" ve 08/12/15/17/19/21 saatlerinin yerine bu geçerli). Metinler onayına sunulmadan üretilmez:
  - 20.00, 31.12'den: şehit hikâyeleri, önce eski şehitler; yalnız kaynaklı bilgi.
  - 18.00, 30.12'den: Çanakkale'den hikâyeler serisi, yalnız kaynaklı bilgi.
  - 08.00, 02.01'den: Somuncu Baba, "Neme lazım be Sultanım", Aziz Mahmud Hüdayi, Osman Gazi'nin rüyası, Tıkandı Baba, Güneşe yazı yazılmaz, Nalıncı Baba, Yavuz'un Sina Çölü'nü geçişi, Yavuz'un vefatı; sonra 15 bölümlük Behlül Dânâ ile Harun Reşid.
  - 16.00, 30.12'den: Hz. Ömer ve ahde vefa; sonra sahabe hayatları.
  - Türküler yalnız 12.00'de; yeni türküler 10.01.2027'den itibaren.
- `durum: "beklemede"`: bu plan yüzünden ertelenen hazır videolar (`eski_yayin` eski saati). Halil İbrahim istemeden paylaşılmaz.
- Çarko, Halil İbrahim istediği için türküsüz paylaşılır.
- Dolu günler: Osmanlı ve asr-ı saadet 29.12.2026'ya, türküler 24.01.2027'ye kadar.
- Ses: 1 Ocak 2027'den sonra üretilen BÜTÜN videolarda (kısa ve uzun) kullanıcının yeni kalın sesi; kimliği `motor/ses.py` içinde `SES`. sonic-3.6, hız 0,8, ses düzeyi 1,2, kalınlaştırma yok. Önceki videolar eski sesle kalır.
- Uzun YouTube anlatıları (yatay, ~10 dk, büyüklere): 1. metin Hz. Âdem kullanıcı tarafından 1 Ocak 2027'de onaylandı; metin https://claude.ai/artifact/6Uy69kR9mouzsT8DhsvKHK. Video kota yenilenip kullanıcı "başla" deyince.
- Üretim: `isler/` değişince GitHub Actions sesi (Cartesia, klon ses) ve videoyu üretir, `videolar` dalına koyar.
- Paylaşım: zamanlanmış görev 08.00, 12.00, 16.00, 18.00 ve 20.00'de saati gelen işi Instagram ve TikTok'a koyar ve dosyaya işler.
- TikTok: yeni videolar Instagram ile aynı çalışmada orada da paylaşılır (`tiktok` alanı). Eskilerin sırası `diger-platformlar.json` dosyasındadır. 
- Şarkılar (`tur: "sarki"`): Halil İbrahim'in kendi şarkılarının klipleri. 27.12.2026'dan itibaren paylaşılmıyor. Video `sarkilar` dalında `<id>.mp4` olarak hazır durur, GitHub Actions üretmez.
- Ayet yazımı (Halil İbrahim, 25.12.2026): "95:1" gibi iki noktalı yazım KULLANILMAZ. Videoda, kaynakta ve açıklamada hep "Tîn Suresi, 1. ayet" ya da "Tîn Suresi, 1-8. ayetler" yazılır.
- Çizim kuralı (Halil İbrahim, 26.12.2026): Peygamber Efendimiz yalnızca `nur()`, insan şekli yok. Dört halife ve bütün sahabeler insan bedeniyle, yüzü nur çizilir (`sahabi()`). Yeni sahabe videolarında el, kol, ayak ve kıyafet de görünsün. Diğer insanların yüzü normal görünür.
- Şehitlerimiz serisi: 1 Süleyman Aydın, 2 Memiş Arıbaş (27.12), 3 Yahya Çavuş (28.12; metinleri 26.12'de onaylandı). Halil İbrahim önce eski şehitleri ve ardından Çanakkale serisini istiyor; Ömer Halisdemir daha sonra. Sahneler `motor/sahne/8d_sehit.js`.
- İmza (Halil İbrahim, 26.12.2026): her videoda üstte "Alsancak Halil İbrahim", ortada soluk "@alsancakhalilibrahim", sonda "Takip et" yazısı bulunur (`9_oynat.js`). Bu tarihten önce üretilenlere sonradan basıldı.
- Türkü 2. dizi (Halil İbrahim, 27.12.2026): 23-42 numaralı 20 türkü TEK bölüm, yaklaşık 2 dakika anlatım ve sonda 20 saniye müzik boşluğu. 20 metnin hepsi onaylandı: https://claude.ai/artifact/RXXXut9n3uJx5tXq7saNmA . Sahneler `8h`-`8k`. İşler `test` durur; Halil İbrahim müziği ekleyip videoyu geri gönderince `onaylandi` yapılır, 10.01.2027'den itibaren her gün 12.00. Müziksiz paylaşılmaz.
  - 30.12.2026: 23-37 türkülü hâliyle (`<id>-turkulu.mp4`) 10-24.01.2027 12.00'ye kondu. 38-42 (Mihriban, İzmir'in Kavakları, Ordu'nun Dereleri, Gesi Bağları, Arda Boyları) ayrıca kondu (Ormancı, Çayda Çıra ve Kiziroğlu 2-3 Ocak'a alındığı için öne çekildi). 31.12.2026: Halil İbrahim (23) ve Mihriban (38) telif yüzünden `beklemede`; yerlerine 10.01 Gesi Bağları, 22.01 Ordu'nun Dereleri. 23.01 İzmir'in Kavakları, 24.01 Arda Boyları.
- YouTube (Halil İbrahim, 28.12.2026): `youtube-sira.json` içinde `durum: "yukle"` olan videoları "YouTube yukle" iş akışı (`motor/youtube.py`) kanala herkese açık yükler. Durumlar: `bekliyor` (yüklenmez, kararı bekler) → `yukle` → `yukleniyor` → `yuklendi` ya da `hata`. `zaman` (Europe/Berlin) varsa video o saat gelince yüklenir; iş akışı 10 dakikada bir bakar.
  - YouTube programı (28.12.2026, kullanıcı kararı): günde 6 video: 08 ayet (meal), 11 hadis, 15 peygamber, 18 sahabe, 20 şehit, 22 Osmanlı. Türkü ve şarkı yok. Instagram/TikTok saatlerinden bağımsızdır; günlük paylaşım görevi bu sıraya video eklemez.
  - Hadis videoları (`hadis-*`) 40-50 sn (en çok 60), yalnızca YouTube içindir; işte `durum: test` kalır, Instagram/TikTok'ta paylaşılmaz. Metni ve kaynağı kullanıcı onaylar.
  - Anahtarlar secret'ta: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.

## 3B format (29.12.2026, kullanıcı kararı)

- Bundan sonra yapılan BÜTÜN yeni videolar 3B olur (örnek: Kara Tren, `motor3b/filmler/kara_tren.py`). `motor/sahne/*.js` ile yeni çizgi film sahnesi yapılmaz.
- Daha önce yapılmış çizgi filmler kalır, zamanla boş saatlere konur. Şarkılar paylaşılmaz.
- `motor3b/dunya.py` dünya (gece, kar, istasyon, tren), `insan.py` hareketli insanlar, `kur.py` ışık/kar/yazı, `ses3b.py` ses efekti.
- Deneme: `python motor3b/ciz.py <film> onizle 3,9,16 432 768 8`. Üretim: `isler3b/<id>.json` değişince 16 bilgisayarda çizilir (~1,5 saat), sonuç `videolar-3b` dalında `<id>.mp4`.
- Çizim kuralları aynıdır: Peygamber Efendimiz yalnızca nur; sahabelerin yüzü nur.
- Yayın: 3B videonun iş dosyası `isler/<id>.json` içinde `tur: "3b"` olur (metin alanı gerekmez). "Video uret" çalışınca `motor/al3b.py` videoyu `videolar-3b` dalından `videolar` dalına alır; günlük paylaşım oradan paylaşır. Anlatım sesi için ayrı `<id>-ses` işi (`tur: "ses"`, `durum: "test"`).
- Çöl dünyası: `col.py` (vaha, panayır, Mekke, Kâbe, avlu, ateş), `arap.py` (insanlar, deve, at, `Nur`). Örnek film: `filmler/zeyd1.py`.
- Anadolu dünyası (Yunus Emre, 30.12.2026): `anadolu.py` (bozkır, Sarıköy, kuru tarla, alıç ağacı, dergâh, oda, kitap, `Okuz`, `Derv`, `Koylu`, parmaklı eller). `yunus1`-`yunus6` filmleri bu dünyayı otomatik kullanır.
- Yunus Emre serisi (Halil İbrahim, 30.12.2026): 6 bölüm, dik kısa video; ileride bölümler birleştirilip YouTube uzun videosu yapılacak. Sıra: 1 Buğday mı, nefes mi; 2 Kilit Tapduk'ta; 3 Kırk yıl odun; 4 Dergâhtan kaçış; 5 Bizim Yunus mu; 6 "Söyle Yunus", Molla Kasım, vefatı. Yunus çiftçidir (kadılık TRT dizisinden, kaynakta yok). Metinler onayına sunulur.
- Gerçekçi insanlar (Halil İbrahim'in kararı, 30.12.2026): yeni 3B videolarda oyuncak gibi insanlar yerine `gercek.py` + `kisi/<ad>.blend` kullanılır (MakeHuman/MPFB CC0 modeli, tel tel sakal, kumaş benzetimi, göz kırpma). Kişi üretimi: `kisi/kaynak/` (model: github.com/makehumancommunity/mpfb2). `yunus7` hareket denemesidir, yayınlanmaz. Yunus Emre 1. bölüm bu insanlarla yeniden yapılacak; eski hâli yayınlanmaz.
- Kişi üretimi güncel (31.12.2026): `kisi/kaynak/kisi_yap.py <ad>` (tanımlar `kisiler.py`, kıyafet `giy2.py`, hızlı bakış `sahne.py`). Hazır kişiler: `yunus`, `dervis`, `pir`, `hacibektas`, `kadi`. Klipler `Gercek.oyna(klip,saniye,x,y,rz)`, yürüyüş `Gercek.yuru(...)`, geçiş `karis=`. Gerçekçi öküz: `okuz2.py` (`Okuz2`). Halil İbrahim dik/düz yürüyüş istedi (`NORM`, `poz`).
- Yatay uzun video: `isler3b/<id>.json` içine `"yatay": true`; görüntü `motor3b/kur_yatay.py`, sobalı oda ve boş yeryüzü `motor3b/filmler/masal0.py` (deneme, yayınlanmaz).
- Uzun anlatılarda ses her zaman önde: rüzgâr yok denecek kadar az (`taban` 0, esinti en çok 0,002), soba çıtırtısı en çok 0,010. Kullanıcı ilk denemede rüzgârı fazla buldu (1 Ocak 2027).
- Anlatan dede peygamber sanılmasın: dedenin göründüğü karede üstüne tek başına peygamber adı yazılmaz; "Dede anlatıyor" yazılır.
