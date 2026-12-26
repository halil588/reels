# Reels otomasyonu

- `isler/<yayın>-<ad>.json`: her video için bir iş dosyası (metin, başlık, açıklama, yayın saati, Europe/Berlin).
- `durum`: `taslak` → `onaylandi` → `paylasildi`. Videosu yalnızca `onaylandi` ve `test` işlerin üretilir.
- `kontrol: "tamam"`: üretilen video izlenip dinlenerek kontrol edildi. Bu yoksa paylaşılmaz.
- GÜNLÜK PLAN (Halil İbrahim, 26.12.2026; 27.12.2026'dan itibaren geçerli, eski saatlerin yerine): günde 4 video. 08.00 Osmanlı hikâyesi, 12.00 türkü hikâyesi, 16.00 asr-ı saadet, 20.00 şehit hikâyesi (günün son videosu). Şarkı, meal, dini bilgi ve peygamberler serisi paylaşılmaz.
- `durum: "beklemede"`: bu plan yüzünden ertelenen hazır videolar (`eski_yayin` eski saati). Halil İbrahim istemeden paylaşılmaz.
- Çarko, Halil İbrahim istediği için türküsüz paylaşılır.
- Dolu günler: Osmanlı ve asr-ı saadet 29.12.2026'ya, türküler 09.01.2027'ye kadar.
- Ses: bütün videolarda "Halil ibrahim Alsancak" klonu, sonic-3.6, hız 0,8, ses düzeyi 1,2. Yeni işlerde `hiz` 0.8 yazılır.
- Üretim: `isler/` değişince GitHub Actions sesi (Cartesia, klon ses) ve videoyu üretir, `videolar` dalına koyar.
- Paylaşım: zamanlanmış görev 08.00, 12.00, 16.00 ve 20.00'de saati gelen işi Instagram ve TikTok'a koyar ve dosyaya işler.
- TikTok: yeni videolar Instagram ile aynı çalışmada orada da paylaşılır (`tiktok` alanı). Eskilerin sırası `diger-platformlar.json` dosyasındadır. YouTube videolarını Halil İbrahim telefondan kendisi yükler; otomatik yükleme yapılmaz.
- Şarkılar (`tur: "sarki"`): Halil İbrahim'in kendi şarkılarının klipleri. 27.12.2026'dan itibaren paylaşılmıyor. Video `sarkilar` dalında `<id>.mp4` olarak hazır durur, GitHub Actions üretmez.
- Ayet yazımı (Halil İbrahim, 25.12.2026): "95:1" gibi iki noktalı yazım KULLANILMAZ. Videoda, kaynakta ve açıklamada hep "Tîn Suresi, 1. ayet" ya da "Tîn Suresi, 1-8. ayetler" yazılır.
- Çizim kuralı (Halil İbrahim, 26.12.2026): Peygamber Efendimiz yalnızca `nur()`, insan şekli yok. Dört halife ve bütün sahabeler insan bedeniyle, yüzü nur çizilir (`sahabi()`). Yeni sahabe videolarında el, kol, ayak ve kıyafet de görünsün. Diğer insanların yüzü normal görünür.
- Şehitlerimiz serisi: 1 Süleyman Aydın, 2 Memiş Arıbaş (27.12), 3 Yahya Çavuş (28.12; metinleri 26.12'de onaylandı). Halil İbrahim önce eski şehitleri ve ardından Çanakkale serisini istiyor; Ömer Halisdemir daha sonra. Sahneler `motor/sahne/8d_sehit.js`.
- İmza (Halil İbrahim, 26.12.2026): her videoda üstte "Alsancak Halil İbrahim", ortada soluk "@alsancakhalilibrahim", sonda "Takip et" yazısı bulunur (`9_oynat.js`). Bu tarihten önce üretilenlere sonradan basıldı.
