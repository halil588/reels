# Reels otomasyonu

- `isler/<yayın>-<ad>.json`: her video için bir iş dosyası (metin, başlık, açıklama, yayın saati, Europe/Berlin).
- `durum`: `taslak` → `onaylandi` → `paylasildi`. Videosu yalnızca `onaylandi` ve `test` işlerin üretilir.
- `kontrol: "tamam"`: üretilen video izlenip dinlenerek kontrol edildi. Bu yoksa paylaşılmaz.
- Türkü hikâyeleri: 25.12.2026-10.01.2027 arası her gün 17.00. Çarko (28.12) Halil İbrahim istediği için türküsüz paylaşılır.
- 15.00 Osmanlı kıssaları, 21.00 Asr-ı saadet: 29.12.2026 akşamına kadar dolu.
- Ses: bütün videolarda "Halil ibrahim Alsancak" klonu, sonic-3.6, hız 0,8, ses düzeyi 1,2. Yeni işlerde `hiz` 0.8 yazılır.
- Üretim: `isler/` değişince GitHub Actions sesi (Cartesia, klon ses) ve videoyu üretir, `videolar` dalına koyar.
- Paylaşım: zamanlanmış görev 08.00, 12.00 ve 19.00'da saati gelen işi Instagram'a koyar ve dosyaya işler.
- TikTok: yeni videolar Instagram ile aynı çalışmada orada da paylaşılır (`tiktok` alanı). Eskilerin sırası `diger-platformlar.json` dosyasındadır. YouTube videolarını Halil İbrahim telefondan kendisi yükler; otomatik yükleme yapılmaz.
- Şarkılar (`tur: "sarki"`): Halil İbrahim'in kendi şarkılarının klipleri, her gün 10.00 ve 14.00. Video `sarkilar` dalında `<id>.mp4` olarak hazır durur, GitHub Actions üretmez.
- Ayet yazımı (Halil İbrahim, 25.12.2026): "95:1" gibi iki noktalı yazım KULLANILMAZ. Videoda, kaynakta ve açıklamada hep "Tîn Suresi, 1. ayet" ya da "Tîn Suresi, 1-8. ayetler" yazılır.
- Çizim kuralı (Halil İbrahim, 26.12.2026): Peygamber Efendimiz yalnızca `nur()`, insan şekli yok. Dört halife ve bütün sahabeler insan bedeniyle, yüzü nur çizilir (`sahabi()`). Yeni sahabe videolarında el, kol, ayak ve kıyafet de görünsün. Diğer insanların yüzü normal görünür.
