# İlk hüküm (yalnız PDF okundu, kaynak dosyalar henüz açılmadı)

Tarih: 2026-12-25. Kısa ad: minimax-m4. Aşama: 1 (PDF baştan sona okundu, 32 sayfa).

## Genel izlenim

Makale, CNN-ViT aktarım asimetrisini "hedef zafiyeti + simetrik benzerlik + yönlü artık"
ayrıştırmasıyla çözüyor ve bunu ön kayıtlı sınamalarla destekliyor. Yöntem ciddi, sayılar
tutarlı görünüyor, sınırlar açıkça yazılmış. Ancak 32 sayfa boyunca 19 şekil, 15 tablo,
çok sayıda keşifsel analiz ve süreç anlatısı var; metin bir dergi makalesinden çok bir
denetim raporuna benziyor. Okurken ana iddiayı izlemek zor.

## İlk hükmüm

Büyük revizyon (major revision), ret değil. Gerekçe: (1) başlık ve özet, "zayıf kaynak
değil, farklı kaynak" okumasını öne çıkarıyor; oysa makalenin kendi kayıtlı analizi
(blok G) benzerlik farkının büyük ölçüde gürbüzlük düzeyiyle açıklandığını söylüyor ve
blok A, ViT'in transformatör paneline de daha uzak olduğunu gösteriyor. (2) Yönlü terimin
"sıfıra denk" oluşu yalnızca hedef-dogru protokol + log ölçeği + CNN paneli + CIFAR-10
+ eps 8/255 koşullarında geçerli; logit ölçeğinde işaret değiştiriyor, CIFAR-100'de
çürütülüyor. (3) İkiye-iki tasarımda hücre başına iki koşu var; Welch aralıkları çok geniş.
(4) 32 sayfa, IEEE Access ölçeğine göre fazla; yarıya indirilebilir.

## Güçlü yanlar (ilk izlenim)

- Sabit dış panel + çarpımsal ayrıştırma: iki modelli tasarımın neyi ayırt edemediği
  açıkça gösteriliyor (Önerme 1). Sayfa 6-7.
- Ön kayıt zinciri ve sapmalar açıkça belgelenmiş (Şekil 6, Bölüm III-J). Nadir bir dürüstlük.
- Protokol katmanı (Bölüm IV-J, Şekil 15-17): aynı modellerde asimetri dört protokolde
  +4,36'dan +19,37'ye çıkıyor; bu, alan için gerçek bir uyarı.
- Duyarlılıklar (ölçek ailesi, panel jackknife, hiyerarşik bootstrap, Welch) çoğu sonucu
  ayakta tutuyor; tutmayanlar da yazılmış.
- Kısıtlar bölümü (V-D) eksiksiz ve kendi kendini çürütmeye hazır.

## Zayıf yanlar (ilk izlenim)

- Okunabilirlik: Özet 20'den fazla sayı taşıyor; giriş dört katkıyı sayılarla sıralıyor.
  Aynı "yalnızca hedef-dogru + log + CNN paneli + CIFAR-10 + 8/255" cümlesi özet, giriş,
  IV-H, V-A ve sonuçta tekrarlanıyor.
- Sınırların ağırlığı: asıl bulgu, blok G'nin "büyük ölçüde açıklandı" hükmü ve yönlü
  terimin koşula bağlılığı sonrası oldukça ince kalıyor. 32 sayfalık bir çaba için
  "koşullu ve kısmen olumsuz" bir sonuç var.
- Blok G'nin dayandığı ortak eğim varsayımı: sigma, tanımı gereği -omega/2 içeriyor;
  ViT içi eğim -2,096, ResNet içi -0,626. Ortak eğim -2,073. Yalnız ResNet doğrusuna göre
  ViT'ler -0,182 sapıyor. Yani "gürbüzlük açıklıyor" hükmü eğim seçimine duyarlı.
- Önerme 1 ve 2 cebirsel olarak basit; "ilk katkı" olarak sunulması iddialı.
- "2017-Ekim 2026 taramasında bulamadık" biçimindeki yenilik iddiası belgelenmemiş.
- Ek A'daki davranışsal ölçümler koşu düzeyinde anlamlı değil (Holm p = 0,108); "doğrudan
  ölçümde tutmuyor" denmesi doğru ama kanıt zayıf.
- TGR uyarlaması yayımlanmış kazancına karşı doğrulanmamış; "en iyi izinli saldırı" ifadesi
  özette saldırı uzayını olduğundan geniş gösteriyor.
- 19 şekil + 15 tablo: Şekil 12 ve 14, Tablo 6 ve 11'in tekrarı; Şekil 5 kayıt belgelerinin
  kopyası; Tablo 3 kayıt öncesi masa analizi.

## Sayfa haritası (ilk okuma)

1-3 Giriş + II. İlgili çalışma | 4-10 III. Yöntem (Şekil 1-6) | 10-23 IV. Deneyler
(Tablo 1-11, Şekil 7-14) | 23-24 IV-K hesaplama | 24-27 V. Tartışma | 27-28 VI. Sonuç |
28-29 Ek A-D | 29-30 Veri/kod, teşekkür | 30-32 Kaynakça (80 kaynak).

## İkinci adımda sınanacaklar

- En az 10 sayının % FOY yorumundan föye kadar izi.
- Başlık/özet iddialarının kanıtla uyumu.
- Şekil altyazılarının şekille uyumu.
- Kaynakça: [18] önceki sürüm, [30], [34], [50] doğrulanmalı.
