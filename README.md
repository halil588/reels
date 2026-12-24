# Reels otomasyonu

- `isler/<yayın>-<ad>.json`: her video için bir iş dosyası (metin, başlık, açıklama, yayın saati, Europe/Berlin).
- `durum`: `taslak` → `onaylandi` → `paylasildi`. Videosu yalnızca `onaylandi` ve `test` işlerin üretilir.
- `kontrol: "tamam"`: üretilen video izlenip dinlenerek kontrol edildi. Bu yoksa paylaşılmaz.
- Ses: bütün videolarda "Halil ibrahim Alsancak" klonu, sonic-3.6, hız 0,8, ses düzeyi 1,2. Yeni işlerde `hiz` 0.8 yazılır.
- Üretim: `isler/` değişince GitHub Actions sesi (Cartesia, klon ses) ve videoyu üretir, `videolar` dalına koyar.
- Paylaşım: zamanlanmış görev 08.00, 12.00 ve 19.00'da saati gelen işi Instagram'a koyar ve dosyaya işler.
- TikTok ve YouTube: yeni videolar Instagram'la aynı çalışmada oralarda da paylaşılır (iş dosyasına `youtube_url`, `tiktok` yazılır). Eskilerin sırası `diger-platformlar.json` dosyasındadır, günde 3 tane (09.43, 13.43, 16.43).
