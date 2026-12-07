# Esnaf web sitesi tanıtım videosu: kaynak (1080x1920, 41,2 sn)

Yazı tipi Argentum Sans (ZSDD). Tüm sahneler `video.html` içinde, tek zaman çizelgesiyle (`window.seek(t)`).

Yeniden üretim:
1. `mkdir frames st && node render.js` (playwright gerekir) → `frames/f0000.jpg …`
2. `python3 music2.py` → `music.wav`
3. `ffmpeg -framerate 30 -i frames/f%04d.jpg -i music.wav -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ../esnaf-site-tanitim.mp4`

Süre değişirse `video.html` başındaki `D`/`E`, `render.js` içindeki kare sayısı ve `music2.py` içindeki `DUR` birlikte güncellenir.
Sahneler: 0–7,6 Google sorusu ve rakip; 7,6–14,2 ÇÖZÜM (sıfırdan inşa, anahtar teslim yayın); sonra harita, telefon, sipariş, üç işletme, fiyat, çağrı; 36,6–41,2 logolu iletişim sayfası.
`zsdd-logo.png`: sipariş tanıtım videosunun kapanışından kırpıldı (230 px); orijinal 3541 px dosya bulunursa değiştirilmeli.

## 16:9 sürüm (1920x1080)
Aynı zaman çizelgesi ve aynı müzik; yalnızca yerleşim yatay (`video169.html`, sonundaki "16:9 yerleşim" CSS bloğu).
`node render169.js` → `frames169/`, sonra ffmpeg komutunda `frames169/f%04d.jpg` ve çıktı `../esnaf-site-tanitim-16x9.mp4` kullanılır.
