# İlk Hüküm Notları (Yalnızca Derlenmiş PDF Okuması, Karar Listesi Öncesi)

- Oturum kısa adı: `antigravity-gemini-4-neon`
- İncelenen dosya: `paper/manuscript/main.pdf` (26 sayfa, 16 şekil, 14 tablo, 92 kaynak; ana metin 22. sayfada biter)
- Tarih: 2026-12-25

## İlk Hakem Hükmü
**Küçük revizyon (Minor Revision)** — Q1–Q2 (IEEE Access) düzeyinde güçlü bir metodolojik-ampirik makale niteliğinde; kabul sınırına yakın.

## Güçlü Yönler (PDF gözlemi)
1. **Metodolojik ve kuramsal netlik:** Proposition 1 (tanımlanabilirlik), Denklem (1)–(5) (hedef kırılganlığı $w_j$, simetrik benzerlik $\bar{\tau}_{ij}$, yönsel artık $r_{ij}$), Proposition 2 ($h$-ölçeğinde protokol ayar/gauge dönüşümü) ve Denklem (6)–(7) (koşulsuz–hedef-doğru oran bağıntısı ve ölçülen $p$) tutarlı, sade ve alana somut metodolojik katkı sunuyor.
2. **Olağandışı bilimsel dürüstlük ve ön kayıt disiplini:** Üç dondurma tarihi ve commit hash'i, kayıt öncesi görülen verilerin tam dökümü, sapmaların (S1–S3 ve 3 Aralık B bloğu tekrarı) açık bildirimi, çürütülen öngörülerin (CIFAR-100 K-b, Blok A $\sigma_T$, Blok C1/C2, Blok G'nin ana başlığı sınırlaması, logit ölçeğinde yön tersine dönmesi, $\epsilon=16/255$'te $\rho=+0.150$) saklanmadan öne çıkarılması çok yüksek güvenilirlik yaratıyor.
3. **Görsel ve dizgi kalitesi:** 16 şeklin tamamı okunaklı, tutarlı renk/işaret kodlamasına sahip ve IEEE Access çift sütun düzenine temiz oturmuş. Tablo ve metin yoğunluğu yüksek ama yapılandırılmış.
4. **Kapsam:** CIFAR-10, CIFAR-100 (bağlayıcı yineleme), ImageNetV2 (betimsel), SVHN (protokol katmanı), $2\times 2$ mimari×başlatma tasarımı, saldırı yönü ve gradyan hizalaması (Spearman 0.893–0.944) ile çok katmanlı doğrulama.

## PDF Okumasında Göze Çarpan Başlıca Noktalar / Riskler
1. **Veri ve Kod Erişimi boşluğu (orta/önemli):** Sayfa 24'te (*Data and Code Availability*) ikinci ekin (8 Kasım 2026) kayıt metni, kayıtları, betikleri ve ağırlık noktaları ile 7 Kasım 2026 keşifsel analizlerinin kamusal GitHub sürümünde yer almadığı yazıyor. Oysa Blok G makalenin başlık iddiasını sınırlayan en kritik sonuç, Bölüm IV-H ise ölçek/protokol duyarlılığının çekirdeği. SWSL ağırlıklarının lisans nedeniyle paylaşılamaması anlaşılır, ancak analiz betiklerinin ve kayıtların kamusal depoda olmaması hakemlerin mutlaka sorgulayacağı bir eksiklik.
2. **Ana ampirik iddianın çok daralan kapsamı:** Blok G ($-0.021$), Blok B'nin iki denemede de eşleşememesi, CIFAR-100 K-b çürütmesi, logit ölçeği tersine dönmesi ve $\epsilon=16/255$ sonucu sonrasında "zayıf kaynak olmaktan çok farklı kaynak" ifadesi oldukça dar sınırlar içinde kalıyor (hedef-doğru, log ölçeği, CNN paneli, CIFAR-10, $\epsilon=8/255$). Yazarlar bunu Özet'te ve Bölüm V-A'da açıkça kabul ediyor; yine de bazı hakemler başlıkla Blok G bulgusu arasındaki gerilimi tartışabilir.
3. **Küçük model ölçeği ve düşük tekrar sayısı ($n=2$–$3$):** Mimari karşılaştırmaları 224 piksele büyütülmüş CIFAR üzerinde tek bir küçük çift (ResNet-18 vs ViT-Tiny) ve standart dışı karma-kayıplı fine-tuning reçetesine dayanıyor; yeni hücrelerde $n=2$ olduğundan Welch aralıkları çok geniş.
4. **Küçük metin/sunum pürüzleri:**
   - Sayfa 22 (Limitations son cümle): "our check of whether selecting checkpoints on images already seen in clean pre-training changes the result answers a weaker question..." ifadesi, ana metinde yalnızca Bölüm III-C'de tek cümleyle anılan eski çifte bağlanıyor; okur için biraz havada kalıyor (kısaltmada bağlamı zayıflamış olabilir).
   - Sayfa 22, Tablo 10'da `ViT (native)` sütunu Appendix A metninde hiç anılmadan tabloda duruyor (küçük nokta).
   - Sayfa 20 Şekil 13 (`Target-correct: 7,353, 8,579`) ile Tablo 1 (`85.78±0.36`) arasında 0.01 puanlık yuvarlama farkı var (kaynaktan doğrulanmalı).
   - Sayfa 26 yazar biyografilerinde ikinci yazarın biyografisi çok kısa (derece/geçmiş yok; IEEE Access gönderim biçimi açısından küçük not).
   - Sayfa 19 (`PyTorch 2.14.1`, `torchvision 0.29.1`) ve 2026 tarihli kayıtlar/kaynaklar (`[88] arXiv:2612.15845`) kaynaklarla birlikte 2. adımda kontrol edilmeli.
