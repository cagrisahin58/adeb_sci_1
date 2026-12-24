# MAKALE1 · Bağımsız hakem raporu · codex-gpt-6

**Kararım büyük revizyon.** Sabit bir dış panelde iki yönlü aktarımı ölçmek, asimetriyi tek bir model çiftinden yorumlamaya göre önemli bir kazanım sağlıyor. Ancak simetrik pay, kaynağın kendine özgü zayıflığına üst sınır koymuyor ve kırılganlığa göre düzeltilmiş fark mimarinin etkisini ayırmıyor. Protokol özdeşliğinin kapsamı, önceden görülen veriler ve ana yorumu belirleyen ek analizlerin erişilebilirliği düzeltilirse çalışma Q1–Q2 düzeyinde değerlendirilebilecek bir ölçüm makalesi olur. PDF sonrasındaki ilk kararım değişmedi, fakat föy ve kayıtlar dış karşılaştırma ile ön kayıt kapsamı hakkındaki çekincelerimi somutlaştırdı.

**Okuma ve yer gösterimi.** Önce `paper/manuscript/main.pdf` metni ve sayfa görünümleri s. 1–32 sırasıyla incelendi. İlk not `raporlar/konsey_dis_2026-12-25/calisma/codex-gpt-6/ilk_hukum.md` dosyasındadır. Sonra belirtilen kaynaklar açıldı. Aşağıda s. numaraları bu PDF'ye, satırlar boş satırlar dahil birden başlayan kaynak satırlarına aittir. `main.tex` ve `references.bib` için kök `paper/manuscript/`, bölüm kısaltmaları için `paper/manuscript/sections/` kullanıldı. Giriş = `01_introduction.tex`, İlgili = `02_related_work.tex`, Yöntem = `03_methodology.tex`, Deney = `04_experiments.tex`, Hesap = `04z_computational.tex`, Tartışma = `05_discussion.tex`, Sonuç = `06_conclusion.tex`, Ek = `07_appendix.tex`.

F = `results/C1_REFERANS_FOYU.md`. ÖK, E1, E2 ve S2 sırasıyla `raporlar/konsey_2026-10-29/` altındaki `ON_KAYIT_2026-10-29.md`, `ON_KAYIT_EK_B8_B10_2026-10-30.md`, `ON_KAYIT_EK_CURUTME_2026-11-08.md` ve `ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md` dosyalarıdır. S1 = `results/q1_research/ONKAYIT_SAPMALAR.md`. Gönderim dosyalarının kökü `paper/submission/`. Önem etiketleri gerekli düzeltmenin ağırlığını belirtir. Olumlu gözlemlerde **minor** mevcut içeriği koruma veya küçük bir sunum önerisi anlamındadır.

## 1. Hakem kararı ve yayın niteliği

Dört seçenekli değerlendirmede **büyük revizyon**, [IEEE Access hakem formunun](https://ieeeaccess.ieee.org/reviewers/reviewer-guidelines/) ikili sisteminde **yeniden gönderime açık ret** öneririm. Çeyreklik, derginin sınıflandırmasıdır. Buradaki nitelik değerlendirmem özgün soru, geçerli çıkarım, yeniden hesaplanabilirlik ve anlatım üzerinden yapılmıştır.

| Önem ve yer | Kanıt ve değerlendirme | Öneri |
|---|---|---|
| minor · s. 6–7, 11–14, Yöntem 132–180 | Aynı çiftteki yönlü artık +0.115 iken ViT'nin panele göre yönü +0.012. İlki bir çiftin, ikincisi farklı eşlerin ortalamasının özelliği. Bu fark makalenin temel sorusunu somutlaştırıyor. | Girişi bu örnekle kurun. Denklem (5)'teki ters indis sırasını koruyun. |
| minor · s. 13–15, 18, 23, 30, Deney 151–158, 236, 512, 644–646 | CIFAR-100'de K-b başarısızlığı, iki başlangıçta zıt basit etkiler, ortak-doğru sonuçları ve yüksek bütçedeki karşı örnek açık. Bunlar iddianın nerede bozulduğunu gösteriyor. | Ana sonuç tablosunda olumlu ve olumsuz sonuçları yan yana bırakın. |
| minor · s. 16–20, Deney 384–396, 444–454 | ImageNetV2'de kontrol noktaları sabit tutulmuş, görüntü belirsizliği ayrılmış. Aile içi permütasyonlar ve düşük kosinüslü örnek tek bir korelasyonun ötesine geçiyor. | Betimsel etiketi ve aykırı çifti tutun. |
| major · s. 1–2, 6–7, 25–28 | Aynı gözlenen aktarım matrisine farklı kaynak ve hedef açıklamaları uyabilir. Panel, ölçülen farkı tanımlar. Kaynağa içkin etkiyi ayrıca tanımlayan bir müdahale yok. | Başlığı ve katkıyı sabit panelde ölçülen simetri ve yönle sınırlayın. Aşağıdaki cebirsel ayrımı belirtin. |
| major · s. 5–6, 15, 20–22, 26–27 | V-scr farklı eğitim döneminden, hücreler küçük, başlangıç değişince normalizasyon ve temiz eğitim süresi de değişiyor. Eşleştirme deneyi tamamlanamadı. | Sonuçları bu eğitim paketleri ve koşular için verin. Nedensel mimari iddiası korunacaksa ortak kırılganlık aralığında tamamlanmış eşleştirme gerekir. Daraltılmış makale için yeni eğitim önkoşulu koymuyorum. |
| major · s. 9–11, 20–21, 30 | Ana açıklamayı değiştiren G'nin ön bilgi ve sapma geçmişi var. G'yi kapsayan ikinci ek yayımlanan paketin dışında. | Doğrulayıcı, önceden görülmüş, sonradan tanımlanmış ve tamamlanmamış analizleri ayırın. G'yi yeniden hesaplatacak veriyi sağlayın. |

## 2. İddia, kanıt ve sayı izleri

### 2.1. Yorumu değiştiren bulgular

**major · Başlık, özet ve kaynak etkisi.** `main.tex` 72–74, 137, Giriş 16, 23, 29, Yöntem 167–178, Deney 67, 147, Tartışma 24, 36, Sonuç 12, s. 1–2, 6–7, 25–27. Yöntemde “zayıf kaynak” üçüncü modellere düşük aktarım olarak tanımlandığında pozitif G zaten bu olguyu gösteriyor. Sonra aynı terim yalnız yönlü zayıflık için kullanılıyor. İki anlamı ayırın. Sabit w ve pozitif oranlarla, Denklem (2)–(5)'ten, aynı yarım örneklem hesabında

- $a_m=|P|^{-1}\sum_{c\in P}\log(T_{mc}/w_c)$ ve $b_m=|P|^{-1}\sum_{c\in P}\log(T_{cm}/w_m)$,
- $\sigma_m=(a_m+b_m)/2$, $\rho_m=b_m-a_m$, $G=a_R-a_V$,
- $q=1/2+(b_R-b_V)/(2G)$, $G\ne 0$.

Dolayısıyla q, giden farka karşılık gelen normalize edilmiş gelen farkı da ölçüyor. Saf kaynak modelinin q = ½ öngörüsü anlamlı bir kıyas. Fakat gözlenmeyen bir kaynak katkısı ile başka bir yönlü katkı birbirini dengeleyebilir. Önerme 1(d) kaynak teriminin yarısının zaten simetrik kısma girdiğini gösteriyor. ρ tek başına bu katkıyı sınırlamaz. Ayrıca serbest simetrik s içeren 1(a)'da αᵢ ve βᵢ'ye aynı uᵢ eklenip sᵢⱼ'den uᵢ+uⱼ çıkarılırsa bütün gözlemler aynı kalır. Dolayısıyla 1(b)'deki yükleme, s serbestken olası bir yeniden yazımdır. Zorunlu yükleme iddiası için s içermeyen kısıtlı uyumu ve referans kodlamasını belirtin. Önerilen başlık *Symmetry and Direction in Adversarial Transfer Between ViT-Tiny and ResNet Models Under Different Initializations*. “Which the directional term bounds here” çıkarılmalı.

**major · G'nin neyi düzelttiği.** `main.tex` 137, Giriş 34, Deney 599–607, Tartışma 19, Sonuç 12, s. 20–21, F 2791–2798, 3066–3068, E2 11, 123–130. H1'in −0.364 değeri yalnız sıfırdan eğitilmiş iki hücreyi karşılaştırıyor. G'nin ham −0.251 ve artık −0.0210 değerleri ise farklı başlangıçları ve kesilen koşuları da içeren 15 modele ait. **−0.021, H1'in düzeltilmiş tahmini değildir.** Üstelik yalnız σ'nın ω'ya göre artığını alıp aileler arasında karşılaştırmak, σ ~ ω + aile katsayısını vermez. Sabit terimli eşit ağırlıklı OLS'de aile göstergesi D ve ω'ya göre artık alma işleci M için ilk fark, ortak modeldeki aile katsayısı çarpı Var(MD)/Var(D)'dir. Aile üyeliği ω ile daha iyi öngörülebildikçe bu çarpan küçülür. Şekil 13'teki keşifsel −0.043 bu yüzden açıklayıcıdır. Dokuz ViT'nin yedisi ResNet aralığının dışındadır. Yalnız ResNet doğrusu kullanıldığında fark −0.182'dir ve bu da dışa kestirimdir (s. 20). σ'nın tanımında ayrıca −ω/2 vardır. F 3066–3068 H1'in ham simetrik bileşenini −0.300, normalizasyon katkısını −0.065 verir. Bu ayrımı ana metne alın. Kayıtlı G kararını aynen koruyun, yorumda yalnız toplu doğrusal uyumdan sonra farkın küçüldüğünü ve ortak desteğin sınırlı olduğunu söyleyin. Özetin köşeli parantezler açıklaması mevcut iki aralık için doğru. G'ye aralık eklenirse bunun yalnız görüntülere dayandığını belirtin.

**major · Protokol özdeşliğinin sınırı.** Giriş 40, Yöntem 221–240, Deney 667–685, Tartışma 21, 49, s. 8, 22–26. Denklem (6) genel, (7) p=1 özel durumudur. Deney 671 genel ifadeyi (7)'ye bağlıyor. 678 ortak-doğruyu kapsam dışı bırakırken 685 üç protokolü özdeşliğin kapsadığını söylüyor. F 1073'teki en büyük 1.09 ve ortalama 0.13 puan hata **60 noktanın ham ve hedef-doğru asimetri farkına** aittir. F 1075'te ortak-doğru arada kaldığı için bu farkın mutlak değeri 57/60 noktada üçlü açıklığa eşittir. Ayrı iki bulgu olarak yazın. Başarılı-kaynak eklendiğinde aralığın ne kadar genişleyeceği de yalnız başarılı-kaynak eksi ortak-doğru ile belirlenmez. h ölçeğinde g sıfır olmadıkça değişmezlik yaklaşık kalır. F 1764, 1768'de en büyük |g| 0.0044 ve kaynak değişimi 0.016 kaynak standart sapmasıdır. “Only” ve “do not depend” yerine hata terimini koruyun. F 1153–1162'deki p ≥ 0.989, incelenen 36 yön içindir. Daha geniş havuzdaki Engstrom ve Carmon için alt değerler 0.9846 ve 0.9884'tür (F 941–942, Tablo 3). Girişte evreni belirtin.

**major · Dış veri yeniden puanlanmış gibi anlatılıyor.** Tartışma 38–41, s. 26, F 634–650. Mahmood çiftinde −36.80 gözlenen ortak-doğru asimetrisidir. −0.59 puan, p=1 **ve** hedef-doğru oran = ortak-doğru oran varsayımlarıyla öngörülen değişimdir. Orijinal örnekler yeniden puanlanmamıştır. F 649'da aynı p senaryosunda değişim aralığı [−1.25, +2.15], öngörülen ham asimetri [−38.05, −34.65]. Yön bu senaryoda korunuyor. Bu aralıkları örnekleme güven aralığı gibi vermeyin. Çift başına en iyi saldırının seçilmesi ve eğitim farkları da karşılaştırmayı sınırlar. §5'te birincil kaynak denetimi yer alıyor.

**major · Kayıt öncesi görünürlük.** Giriş 19, Yöntem 28, 195, 302–314, s. 2, 4, 7, 9–12, ÖK 7–11, 19, E1 7–9, E2 9–13. “Birinci tohum görülmüştü” ifadesi tek başına eksik. Tek Gowal referansında üç ViT tohumunun ρ'su, üçüncü çiftin q'su ve ilk ViT'nin tüm panelle küçük örnekli matrisi görülmüş. CIFAR-100'de de eski üçlü matrisler biliniyordu. B5 deneme matrisleri karar ve aralık ayrıntılarından önce, A ve G pilotları dondurmadan önce görülmüş. Yeni tam matrislerle sınanma ile bütünüyle bağımsız örneklem iddiasını ayırın. “Before any ... runs” yerine ilgili tam koşuların ve analizlerin adını verin. Özgün K-b değişikliği ile sonradan tamamlanan duyarlılığın açıkça yazılmış olması korunmalı.

**major · H1, S1 ve H3.** Deney 223–245, s. 14–15, 30, ÖK 70–78, F 1526–1528, 1561–1563. “This bridge ... is what H1 tests” yanlış hipotezi tarif ediyor. Köprü R224-scr ile R32 arasındaki keşifsel S1'dir. H1 doğrudan V-scr ile R224-scr karşıtlığıdır. S1'in Welch aralığı [−0.120, +0.119] eşdeğerliği göstermeye yetmiyor. Bu, köprünün değiştiğini de göstermiyor. H3'ün +0.003 değeri zıt basit etkilerin (+0.070 ve −0.064) ortalamasıdır. Özette ortalama kaydı doğru, bunu zıt işaretlerle tamamlayın. “Moves only the ViT” yerine Tablo 14'teki ResNet tahmini ve belirsizliğini verin.

**minor · Gerçek sıfır ve eşik kararı.** Deney 151, 558–566, 615, Tartışma 41, Sonuç 12–14, ÖK 62, E2 89–107. CIFAR-100 K-b için %95 aralık [+0.082, +0.203] sıfırı dışlıyor ama +0.10'u içeriyor. %90 aralık [+0.101, +0.184] marjı az farkla geçiyor. “Refuted” kayıtlı kuralın adıdır. Başarısız TOST tek başına marj aşımını kanıtlamaz. C1'de +0.014 [+0.002, +0.026] görüntü aralığı sıfırı içermiyor. “No effect” yanına iki mutlak tahminin de kayıtlı 0.05 eşiğinin altında kaldığını yazın. C2'nin ara kararı kayıtla uyumlu. Daha büyük ön eğitim için genelleme yalnız denenen ağırlıklarla sınırlandırılmalı.


### 2.2. FOY zinciri

İlk sütunda yorum satırı → basılı değerin kaynak satırı gösteriliyor. F satırlarını doğrudan açtım. Örneğin depo kökünde PowerShell ile `(Get-Content -Encoding UTF8 -LiteralPath 'results/C1_REFERANS_FOYU.md')[1587-1]` ilk K-a satırını verir. Bu tablo bir aktarım denetimidir. Eşleşen satırlarda düzeltme gerekmiyor. Sayının anlamında sorun varsa son sütunda işaretledim.

| Makaledeki yer (% FOY → metin) | Nicelik | Makale | F satırı | Föy | Sonuç |
|---|---|---:|---:|---:|---|
| main.tex 110 → 137 | CIFAR-10 q ve %90 aralık | 0.936 [0.925, 0.948] | 1587 | 0.936 [0.925, 0.948] | Uyumlu |
| main.tex 110 → 137 | ρ(V-scr) | +0.012 | 1588 | +0.012 | Uyumlu |
| Deney 146 → 147 | Δseed | +0.566 | 1589 | +0.566 | Uyumlu |
| main.tex 111 → 137 | H1 | −0.364 [−0.415, −0.314] | 1526 | −0.364 [−0.415, −0.314] | Uyumlu |
| main.tex 111 → 137 | H2 | +0.260 | 1527 | +0.260 | Uyumlu |
| main.tex 111 → 137 | H3 | +0.003 | 1528 | +0.003 | Uyumlu |
| Deney 281 → 298 | H3 Holm p | 3.79 × 10⁻⁴ | 1528 | 3.79e−04 | Uyumlu |
| Deney 341 → 352 | PGD açığı | 0.3893 | 1620 | 0.3893 | Uyumlu |
| Deney 341 → 353 | Seçim sonrası açık | 0.3738 | 1622 | 0.3738 | Uyumlu |
| Deney 341 → 354–355 | Korunan oran | 0.960 [0.941, 0.976] | 1624–1625 | 0.960 [0.941, 0.976] | Uyumlu |
| main.tex 114 → 137 | CIFAR-100 q | 0.840 | 1838 | 0.840 | Uyumlu |
| main.tex 114 → 137 | CIFAR-100 ρ | +0.143 | 1839 | +0.143 | Uyumlu |
| Deney 149 → 151 | CIFAR-100 Δseed | +0.519 | 1840 | +0.519 | Uyumlu |
| Deney 386 → 387 | ImageNetV2 IN ortalaması | −0.142 [−0.197, −0.090] | 1938 | −0.142 [−0.197, −0.090] | Uyumlu |
| Deney 443 → 444 | Artık Spearman, CIFAR-10 | 0.944 | 1971 | +0.944 | Uyumlu |
| Deney 443 → 444 | Aynı, CIFAR-100 | 0.912 | 1973 | +0.912 | Uyumlu |
| Deney 443 → 444 | Aynı, ImageNetV2 | 0.893 | 1975 | +0.893 | Uyumlu |
| Deney 597 → 599 | G'deki ham fark | −0.251 | 2798 | −0.251 | Uyumlu |
| Deney 597 → 599 | G'deki artık farkı | −0.0210 [−0.0352, −0.0108] | 2791 | −0.0210 [−0.0352, −0.0108] | Uyumlu |
| Deney 597 → 599 | Temiz CKA kısmi r ve p | +0.231, 0.0058 | 2791 | +0.231, 0.0058 | Uyumlu |
| Deney 623 → 644 | 16/255, ρ | +0.150 | 2849 | +0.150 | Uyumlu |
| Deney 511 → 512 | Ortak-doğru CIFAR-10 ρ | +0.188 | 2911 | +0.188 | Uyumlu |
| Deney 511 → 512 | Ortak-doğru CIFAR-100 q | 0.495 | 2924 | 0.495 | Uyumlu |
| Deney 666 → 667 | Hedef-doğru asimetri | +4.36 ± 0.44 | 160 | +4.36 ± 0.44 | Uyumlu |
| Deney 666 → 667 | Başarılı-kaynak asimetri | +19.37 ± 1.27 | 162 | +19.37 ± 1.27 | Uyumlu |
| Deney 51 → 54 | ResNet AA | 37.93 ± 0.14 | 16 | 37.93 ± 0.14 | Uyumlu |
| Deney 51 → 54 | ViT AA | 29.14 ± 0.40 | 17 | 29.14 ± 0.40 | Uyumlu |
| Deney 65 → 67 | Kaynak, hedef (puan) | +5.13, −2.03 | 390 | +5.13, −2.03, artık +1.30 | minor · değerler doğru, artık eksik |
| Tartışma 38 → 41 | Mahmood değişimi | −0.59 | 649 | −0.59 | major · sayı doğru, senaryo ölçüm gibi sunuluyor |

**minor · Sayı eşleşse de eşitlik hatalı.** Deney 52–54, s. 11, F 28–31. Basılı çarpımlar 85.78 × 0.442 = 37.91476 ve 73.53 × 0.396 = 29.11788 verir. 37.93 ve 29.14 doğrudan ölçülen ortalamalardır. Özdeşlik her koşuda tamdır, yuvarlanmış ortalamaların çarpımı için garanti edilmez. Çarpımları kaldırın veya koşu bazında tam hassasiyetle hesaplandığını açıklayın. Deney 67'de +5.13 − 2.03 + 1.30 = 4.40, yuvarlanmış +4.41'e yakın. Artık terimini ekleyin. Bu hesaplar ve 0.3738/0.3893 ≈ 0.960 denetimi için aşağıdaki `sayim.py` kullanıldı.

## 3. Uzunluk ve somut kesinti planı

**major · s. 1–32, özellikle 5–10, 13–25, 28–30.** Hedefim kaynakça ve biyografiler dahil **19 sayfalık ana PDF** ile ayrı bir çevrim içi ek. [IEEE Access yazar kılavuzu, madde 17](https://ieeeaccess.ieee.org/authors/submission-guidelines/) 20 sayfanın altını kuvvetle öneriyor. Sabit üst sınır koymuyor ve daha uzun gönderilerin ilk editoryal incelemede kısaltma veya gerekçe için dönebileceğini belirtiyor. Deney sonuçları ile karar kuralları birçok kez anlatılıyor. Boyutu küçültmek için yazı puntosunu düşürmeyin.

**Hesap yöntemi.** Depo kökünden `python -B raporlar/konsey_dis_2026-12-25/calisma/codex-gpt-6/sayim.py`. Betik yorumları, başlıca LaTeX komutlarını ve sayısal hücreleri dışarıda bırakıp İngilizce sözcükleri yaklaşık sayar. Her satır grubu için sayımdan önerdiğim yeni sözcük bütçesini çıkarır. Aşağıdaki kazanç ana PDF içindir. Eke taşıma toplam bilimsel kayıt hacmini azaltmaz. Grafik içi etiketler hesaba dahil değildir. Satır grupları çakışmaz. Basılı alan ayrıca kazanılır.

| Önem ve kaynak satırları | Kesinti veya birleştirme | Yaklaşık sözcük kazancı | Bilimsel bedel ve korunacak bilgi |
|---|---|---:|---|
| minor · Giriş 19–49 | Deney envanteri ile dört katkı paragrafını soru, yöntem, sonuç ve sınır olarak sıkıştırın. 49'daki davranış özetini çıkarın. | 733 | Düşük. 51'deki önceki çalışma beyanı kalsın. |
| minor · İlgili 19–23 | Sıralama, BN ve genel mimari tarihçesini çıkarın. Eş eğitim tarifleri ve ön eğitim farkını tutun. | 208 | Düşük. Panel seçimi gerekçesi kalmalı. |
| minor · Yöntem 36–41, 151–156, 206–211, 280–285 | Şekil 1'i çıkarın, 3'ü denklemlere indirgeyin. Şekil 4 ve 5'i ekte kimlik ve karar tablolarına dönüştürün. | 246 | Orta. Şekil 2 ve yön işareti örneği okura yol göstermeli. |
| major · Yöntem 302–324 | Zaman çizelgesini ve ayrıntılı kayıt tarihçesini eke taşıyın. Ana metinde görülen veriler, değişen kurallar, eksikler ve sapmalar için kısa bir tablo bırakın. | 690 | Yüksek, yalnız eşzamanlı yayımlanan ekle yapılmalı. |
| minor · Deney 75, 108–131 | Eski havuz paragrafı ve Tablo 3'ü eke alın, önceden bilinen q'yu koruyun. | 205 | Pilot sonuç ile yeni testin ayrımı kaybolmamalı. |
| minor · Deney 141–158 | Tablo 4'ü cümle cümle okumayın. K-b ters bulgusu, K-c ve iki belirsizlik kaynağı kalsın. | 315 | Düşük. Tohum ayrıntıları Şekil 7'de. |
| minor · Deney 220–245, 251–279 | Tablo 5'in koşu dökümünü ve S3–S7 ayrıntılarını eke taşıyın. H1–H3'ü Tablo 6 ve Şekil 9 üzerinden anlatın. | 644 | Orta. Basit etkiler, S1 ve Welch duyarlılığı ana metinde kalmalı. |
| minor · Deney 369–374, 384–396, 401–435, 521–526 | Şekil 10'u eke alın, 12'yi çıkarın. Tablo 8 üst bloğunu eke alın, çift karşıtlıklarını ve örneklem uyarısını koruyun. | 504 | Orta. Saldırı seçimi Tablo 7'de, model kimlikleri ekte izlenebilmeli. |
| minor · Deney 536, 607–621, 624–649 | 536'daki hazırlık paragrafını kaldırın. Koşu hikâyesini kısaltın. Tablo 11'i Şekil 14'ün sayısal eki yapın. | 559 | Orta. B'nin başarısızlığı, ikinci makine, A'nın ters işareti ve C2 belirsizliği kalmalı. |
| minor · Deney 667–688, 692–697, 712–717 | Şekil 15 ve 17'yi eke taşıyıp 16'yı koruyun. SVHN karşı örneği ve özdeşliğin sınırı kalsın. | 454 | Orta. Veri kümeleri arası dağılım ekte aranır. |
| minor · Hesap 15–29 | Ortam ve donanım dökümünü eke taşıyın. Sürüm farkının tasarıma ve zaman aşımına etkisini tutun. | 193 | Düşük, ortam kaydı yayımlanırsa. |
| minor · Tartışma 19–36 | İlk sonuç özetini ve Önerme 1 tekrarını kaldırın. Kaynak açıklamasının sınırını ve rakip açıklamaları bırakın. | 678 | Düşük. Dış veri karşılaştırması ayrı kalsın. |
| minor · Tartışma 65–88 | Sınırlılıkları çıkarım birimi, ortak destek, protokol ve dış geçerlilik çevresinde birleştirin. Gelecek işi eşleştirme sorununa indirin. | 701 | Orta. Sonradan yapılan analizler ve çalışmayan kontroller silinmemeli. |
| minor · Sonuç 12–16 | Tek paragrafta ana tahmin, bir karşı örnek ve uygulama önerisi bırakın. | 327 | Düşük. İkinci deney kataloğu kalkar. |
| minor · Ek 23–96, 98–126, 128–187 | A–D'yi çevrim içi eke taşıyın. Tablolar 14–15'teki karar açısından önemli sonuçları ana metinde tutun. | 1.294 | Orta. Kayıtlı başarısız tahminler ulaşılabilir kalmalı. |

Betik bu plan için **yaklaşık 7.750 sözcük** veriyor. Sayfa bütçem başlık, giriş ve ilgili çalışmalara 3, yönteme 4, sonuçlara 7, tartışma ve sonuca 2, beyanlar, kaynakça ve özgeçmişlere 3 sayfa. Bunlar editoryal tahmindir. Son yerleşim derlenerek ölçülmedi.

**Çıkarılmaması gerekenler** · major · s. 6–9, 13–15, 18, 20–23, 26–27, 30. T ve w paydaları, G işareti, q'nun tanımsız kaldığı durum, kayıtlı karar eşikleri, örnekleme birimleri, CIFAR-100 K-b, ortak-doğru ve logit karşı örnekleri, H3 basit etkileri, Şekil 13'teki örtüşme sorunu, kesilmiş koşular, G'nin önceden görülmesi, kapsam ve erişim beyanları ana metinde kalmalı. Ek bağlantısı kurulmadan denetlenebilir ayrıntıları silmeyin.


## 4. Şekiller ve tablolar

`sayim.py` kaynakta 19 şekil ve 15 tablo buluyor. PDF'deki sırayı kullandım. `paper/figures_v3/` içindeki PNG'ler ile derlenmiş görünüm karşılaştırıldı. İlk 12 şeklin numarası dosyadakiyle aynı. 13 ve 14 sırasıyla `addendum_sigma_omega.png` ve `addendum_sensitivity.png`, 15–19 ise `fig13`–`fig17`. LaTeX bazı şekilleri PDF biçiminden alıyor (ör. Deney 655, 694, 704, 714). Görsel değerlendirme yayımlanacak makalenin görünümü içindir. İncelediğim sayfalarda tüm bir paneli örten taşma saptamadım. Baskıdaki en belirgin risk, dar sütunlarda birbirinin üzerine gelen işaretler ve uzun tablo satırlarıdır.

### Şekiller

| Şekil, PDF, kaynak | Önem | Kanıt ve öneri |
|---|---|---|
| 1 · s. 5 · Yöntem 36–41 | minor | Tasarımı anlatıyor, ancak “registered before measurement” pilotları, 20 modellik matris de ikinci ekteki genişlemeyi göstermiyor. (d) ikinci eki içerirken (a–c) esasen ilk evreyi gösteriyor. Evreyi etiketleyin veya 2, 3, 6, 8, 9 ile yinelenen bu özeti kaldırın. |
| 2 · s. 7 · Yöntem 102–107 | minor | Açık/dolu simgeler ve temiz epok çubukları doğru. R32'nin ayrı tarifi görülüyor. Ortak kutudaki V-scr istisnasını belirginleştirin. ÖK 36'daki kosinüs çizelgesinin T_max=100 olduğu, yeni koşuların 80'de kesilebildiği yazılmalı. Yöntem 85'teki “every run” ifadesini bu tasarımla sınırlayın. |
| 3 · s. 7 · Yöntem 151–156 | minor | r(c,m) ve −½ işareti doğru. Tek çift, panel ve toplam okunuyor. Son çubukta hangi R modeli kullanıldığı belli değil. R32 ve V-scr yazın, q'nun tohum oranlarının ortalaması olduğunu belirtin. Denklemler tutulursa çıkarılabilir. |
| 4 · s. 9 · Yöntem 206–211 | minor | Roller ve R18 noktaları takip edilebiliyor. Bazı ImageNet kimlikleri kısaltılmış. Liu için açık işaret ve “scratch” kanıtı kesin gösteriyor, Yöntem 203 dolaylı diyor. “Inferred scratch” etiketi ve tam kimlikli ek tablo kullanın. |
| 5 · s. 10 · Yöntem 280–285 | major | Şema sıkışık. H1/H2'nin destek testi ile öngörü büyüklüğü aynı izlenimi verebiliyor. B1-09/18'deki “same” ana ailenin Holm kararını değil ekin bölge kurallarını ifade etmeli (ÖK 70–74, E2 140–144, 156–161). H3 aralık koşulunu ve G'nin VE/VEYA bağlaçlarını ayrı sütunlarda verin. |
| 6 · s. 12 · Yöntem 319–324 | minor | Tarih sırası yararlı. Alt şeritte hiyerarşik bootstrap genellenmiş. Sonradan üretilen K-a/K-b'dir, K-c baştan vardır (S1 69–73). Aralık ayındaki bağımsız tekrarı çizelge dışında not edin. |
| 7 · s. 14 · Deney 197–202 | major | Negatif yön parçasını açık renkle göstermek yerinde. “Floor for q” eşiğin q'ya konduğunu düşündürüyor. Eşik G ≤ 0.10'dur. Liu G=0.0999 ve ham q=0.547 (F 1932). Şekilde bastırılmış oranın s. 16'daki 0.864 ortalamaya girdiğini belirtin veya o ortalamayı çıkarın (F 1945). |
| 8 · s. 15 · Deney 206–211 | minor | ViT tohum bloğu ve panelden farkı açık. Beş aralıklı renk ölçeği tekil çift okumaya elvermiyor. Aile şeritleri yanında “panel/secondary” rol gösteriyor. Altyazıya rolü ve ek matris sırasını ekleyin. |
| 9 · s. 17 · Deney 319–324 | minor | σ etkileşimi ve ρ'nın iki yönde hareketi iyi görünüyor. R32 yalnız ilk iki panelde. Birkaç tohum çakışıyor. Düşey kaydırma uygulayın. +0.270 ile +0.009'un basılı farkı +0.261, H2 +0.260 tam hassasiyetli hesaptır (Tablo 14, F 1527). Yuvarlama notu yeterli. |
| 10 · s. 18 · Deney 369–374 | minor | TGR'nin geride kaldığı açık. R32'de PGD ve momentum simgeleri halkaların altında ayırt edilemiyor. F 1635–1646'da iki yarının seçimleri aynı. Seçimi metin sütunu, farkı PGD'ye göre eksen yapın veya eke taşıyın. |
| 11 · s. 19 · Deney 489–494 | minor | Ham ve artık saçılımlar Tablo 9'a dağılım bilgisi katıyor. Artık eksenler farklı. Sağ üstte en soldaki Salman çiftini etiketleyin, açık gri artıların kontrastını artırın. Nokta sayıları bağımsız gözlem sayısı gibi kullanılmamalı. |
| 12 · s. 20 · Deney 521–526 | minor | Aralık kalınlıkları altyazıyla uyumlu. Gri ImageNetV2 satırlarına da taşan ±0.10 bandı o çiftlerde eşdeğerlik kararı varmış gibi okunabilir. Kayıtlı log satırlarına özgü bant kullanın veya Tablolar 4, 6, 8 lehine çıkarın. |
| 13 · s. 21 · Deney 590–595 | major | En önemli şekil. Kısıtlı örtüşme ve kesik koşular görünür. −0.021 ile −0.043 farklı tahminler. İlk aralığın görüntü bootstrap'ı olduğunu (a)'da açıkça yazın. Ortak ω aralığını gölgeleyin. (b)'de eşleşenlerin hiçbiri sıfırdan ViT içermiyor, altyazıya ekleyin. |
| 14 · s. 23 · Deney 653–658 | minor | H3 ile tek hücrenin ayrışmasını Tablo 11'den daha iyi gösteriyor. Üstte ana satır dahil aynı bölgeler gölgeli. Ana satırın Holm/TOST, ek satırların bölge kuralıyla okunduğunu yazın. Alt panelde kayıtlı ve keşifsel ayrımı doğru. |
| 15 · s. 24 · Deney 692–697 | minor | SVHN işaret değişimi seçiliyor. CIFAR-100'de sağdaki iki işaret yakın, renklerin gri baskıda ayrımı zor. F 159–163 ile konumlar uyumlu. L₂ satırında kullanılan adım sayısı için yöntem bilgisi ekleyin. CIFAR-10, Şekil 16 ile yineleniyor. |
| 16 · s. 24 · Deney 702–707 | major | N ve asimetriler F 53–56 ile uyumlu. “İlk adım Denklem (7) terimidir” tam eşitlik izlenimi veriyor. 9.21 puan ölçülen iki yönlü asimetri farkıdır. (7) her yön için p=1 yaklaşımıdır. (6)'ya atıf yapın. Ortak-doğru ve başarılı-kaynak maskelerini birikimli mantıksal koşullarla gösterin. |
| 17 · s. 25 · Deney 712–717 | major | Sol grafikte ham–hedef-doğru öngörüsü üçlü açıklıkla üst üste. F 1073–1075'teki istisnaları işaretleyin. Sağ grafik dört protokolün açıklığı değil, imzalı bir ikili fark. Deney 685'teki dört protokol eğimine görsel kanıt olarak kullanmayın. “No line is fitted” yerine çizginin gösterilmediğini söyleyin. |
| 18 · s. 28 · Ek 30–35 | minor | Uç değerler anlaşılır, WRN'nin tek model olduğu altyazıda belirtilmiş. Eşit aralıklı x konumları eşit ε artışı göstermiyor. Kategorik eksen olduğunu belirtin veya gerçek bütçe aralığıyla çizin. |
| 19 · s. 29 · Ek 87–92 | minor | Entropi, toplam değişim ve kosinüs ayrımı net. Üstte %90 aralık, diğerlerinde SD olduğu doğru belirtilmiş. Üçüncü panelde daraltılmış ekseni ve “patch mean” işleminin sırasını açıklayın. Ekte tutulabilir. |

### Tablolar

| Tablo, PDF, kaynak | Önem | Kanıt ve öneri |
|---|---|---|
| 1 · s. 12 · Deney 31–49 | minor | Dış WRN'nin AA değeri dipnotla ayrılmış. V-scr için w=55.53 (F 29), Tablo 5'te 55.63 (F 1496). İki kaynak farklı değerlendirme kayıtlarına dayanıyor. Aynı değerin tek ölçümü izlenimini gidermek için koşu/matris adını yazın. |
| 2 · s. 13 · Deney 80–102 | minor | +4.41 ile +4.36 farkının ayrı saldırı koşularından geldiği açıklanmış. Payın boş kaldığı “near zero” sınırı sayısal tanımlansın (F 1577–1578). Üst ve alt bloğun tahmin yöntemini ayrı etiketleyin. |
| 3 · s. 13 · Deney 108–131 | minor | Pilot kapsamı ve p minimumları yararlı. Dört ve yedi üyeli panellerin hangi üyeleri dışarıda bıraktığını tablo altında söyleyin. İlk tohum olduğu görünür olsun. |
| 4 · s. 14 · Deney 164–193 | major | Temel panel kanıtı güçlü. Tek “Decision” sütununda refütasyon kuralı ve Holm desteği farklı mantıklara dayanıyor. K-b kuralını, K-c yeniden çekim sayısını ve oran ölçeğinin yüzde puan kullandığını dipnotta verin. Duyarlılık dökümünü eke alın. |
| 5 · s. 17 · Deney 251–279 | minor | Tam test ve ilk 1.000 ayrımı doğru. V-scr boşlukları eksik veri sanılabilir. “Tam test AA için Tablo 1” notunu hücreye taşıyın. Eşik tam 10'da değil >10'da tetiklenir (ÖK 94, F 1673). |
| 6 · s. 18 · Deney 283–315 | minor | Birleşik varyans ve Welch aralıklarını birlikte tutun. H3'te t=+0.29 sıfıra göre istatistik, yanındaki p TOST'a ait. Bunların aynı test çifti olmadığını etiketleyin. Logit H3 keşifsel ve eşdeğerlik sonucu farklı (Deney 236). |
| 7 · s. 18 · Deney 342–365 | minor | Payda koruması, yeniden seçim ve aralıklar açık. İlk satırdaki G ile 2×2 satırlarındaki R224 farkını başlıkta da vurgulayın. F 1623'teki 0.0155 mutlak azalmayı oran yanına ekleyin. |
| 8 · s. 19 · Deney 401–435 | minor | Alt blok yeterli. Uzun kimlikler yaklaşık 6.97 punto (`sayim.py`). RobustBench sayıları ile ImageNetV2'nin aynı örneklemden gelmediğini tablonun içinde gösterin. Üst bloğu eke alın. |
| 9 · s. 20 · Deney 458–485 | minor | Ham, artık ve S10-3 ayrımı açık. S10-3 için Holm boşluğu yerinde. Alt bloktaki çift sayıları bağımsız örneklem büyüklüğü değildir. “Transf.” kısaltmasını “Transformer” olarak açın. |
| 10 · s. 21 · Deney 540–585 | major | G'de p değeri “90% interval” sütununda, gruplar arası VE/VEYA koşulları satırlara dağılmış. 6.97 punto örneği `sayim.py` ile ölçüldü. “Aralık veya p” başlığı, ayrı sapma sütunu ve koşu/görüntü ayrımı kullanın. † yalnız kesilmiş modelleri işaretliyor, tüm sapmaları kapsamıyor. |
| 11 · s. 23 · Deney 624–649 | minor | Şekil 14'ün tam sayısal karşılığı. Birinci satırdaki K-b ana koşulu kayıtlıdır. Altyazı “son iki satır kayıtlı değil” derken ilk sütunu hariç tutmalı. Sayısal eki koruyun. |
| 12 · s. 28 · Ek 43–60 | minor | Yerel çözünürlüklü tek eski kontrol ayrılmış. “Alignment”ın hangi iki gradyan arasında olduğu yazılmadığı için Denklem (8) ile karışıyor. Örnek çiftini ve mutlak değerin ortalamadan önce mi alındığını tanımlayın. |
| 13 · s. 28 · Ek 63–79 | minor | Birim ve Holm ailesi anlaşılır. Anlamsız farklar eşdeğerlik kanıtı sağlamaz. Alanların paydasını ve Moran komşuluğunu verin, yorumu saptanabilen farkla sınırlayın. |
| 14 · s. 30 · Ek 136–163 | minor | Zıt basit etkiler H3'ü anlamak için gerekli. ρ'nın iki mimari karşıtlığını Tablo 6'ya alın. Kalan satırlar çevrim içi ekte kalabilir. |
| 15 · s. 30 · Ek 166–187 | minor | Panel daraltma değerli. Parantez içindeki üç adın kalanlar olduğu ancak metinle anlaşılıyor. “Retained models” yazın. ÖK 19'daki beş üyelik asgari sınırın altında kalan keşifsel tekrar olduğunu dipnota taşıyın. |


## 5. Atıf bağlamı, kaynakça ve eksikler

**minor · Mekanik kapsam.** `references.bib` ve `main.tex` ile bölüm dosyalarındaki yorum dışı doğrudan `\cite` komutlarının karşılaştırılması (`sayim.py`) 94 kayıt, 80 benzersiz atıf anahtarı, eksik anahtar ve yinelenen anahtar sayısı sıfır veriyor. PDF s. 30–32 de [80]'de bitiyor. Kullanılmayan BibTeX girdileri basılı kaynakçayı uzatmıyor. Bu kontrol tüm künyelerin doğruluğunu kanıtlamaz.

| Önem ve yer | Birincil kaynaktaki kanıt | Öneri |
|---|---|---|
| major · [8], İlgili 39, 55, Tartışma 41, F 609, 634–649 | [Mahmood vd., ICCV makalesi, §3 ve Tablo 2](https://openaccess.thecvf.com/content/ICCV2021/papers/Mahmood_On_the_Robustness_of_Vision_Transformers_to_Adversarial_Examples_ICCV_2021_paper.pdf) her çiftin ortak doğru sınıfladığı 1.000 örnekten ve üç saldırının en yüksek aktarımından yararlanıyor. Kaynağın yönü tarif eden düz yazısı ile [Tablo 2 açıklaması ve hücreleri](https://arxiv.org/pdf/2104.02610#page=6) ters. Yazarların somut örneği BiT→ViT %5.7 ve ViT→BiT %42.5 veriyor. 5.7−42.5=−36.8, mevcut işaret doğru. CIFAR köşegeninde bağımsız kopya kullanıldığı da doğru. | Örneği ve tablo açıklamasını dayanak gösterin. −0.59'u kaynak makalenin ölçümü gibi aktarmayın. Saldırı seçimi farkına ayrıca değinin. |
| major · [16], İlgili 35, Yöntem 148, Tartışma 24 | [Demontis vd., özellikle §4'teki ölçüler](https://www.usenix.org/system/files/sec19-demontis.pdf) hedefin duyarlılığı, gradyan hizalanması ve vekil karmaşıklığını tartışıyor. Gradyan temelli değişkenler ile bu makalenin PGD oranı ve normalize edilmiş geometrik ortalaması aynı ölçümler değil. | İlgili çalışmalar bağlantısı yerinde. Tartışmadaki “separates ... alignment terms” ifadesini kavramsal benzerlik ve ayrıca ölçülen ilişki olarak yazın. Karmaşıklığın saf toplamsal kaynak etkisi olduğu ancak ek bir varsayımla söylenebilir. |
| minor · [14], Yöntem 250–258 | [Zhang vd., Tanım 2](https://arxiv.org/pdf/2307.07873#page=4) aynı girdideki kayıp gradyanlarının kosinüsünü ve beklenen değerini tanımlıyor. Denklem (8) ile uyumlu. | Atfı koruyun. Çiftler arası artık korelasyonun bu makalenin sınaması olduğunu ayırın. |
| minor · [51], İlgili 55, Yöntem 221 | [TREND, Denklem (1) ve izleyen açıklama](https://arxiv.org/pdf/2008.01524#page=3) iki modelin temiz doğru altkümesini ve kaynakta üretilen başarılı örnekleri payda olarak kullanıyor. | Düz ortak-doğru oranı ile başarıya da koşullanan oranı ayrı formülle verin. [51] ikinci oranın dayanağı olarak daha açık. |
| minor · [6], [24], Giriş 14, İlgili 21–23, Yöntem 98 | [Bai vd.](https://arxiv.org/abs/2111.05464) eğitim tarifleri uyumlu olduğunda CNN'lerin benzer dayanıklılığa ulaşabildiğini bildiriyor. [Mo vd.](https://proceedings.neurips.cc/paper_files/paper/2022/hash/760b5def8dcb1156aac454e9c0f5f406-Abstract-Conference.html) inceledikleri düzende ön eğitimle birlikte SGD'yi de vurguluyor. | İlk atıf uygun. İkincisini bütün ViT'ler için zorunluluk gibi sunmayın. Bu çalışmadaki AdamW ve temiz başlangıcın farkını yazın. |
| minor · [7], Giriş 14, İlgili 21, Tartışma 41 | [Benz vd., Tablo 4 ve önceki paragraf](https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/0255.pdf#page=6) CNN’den ViT’ye aktarımın ters yönden genellikle düşük olduğunu belirtiyor. Yön atfı uygun. | Eğilimi bütün çiftler için bir kural gibi okumayın. Kaynakta kullanılan I-FGSM ile buradaki PGD farkını ekleyin. |
| minor · [10], Giriş 14, İlgili 39, Tartışma 24, 74 | [Naseer vd.](https://arxiv.org/abs/2106.04169) klasik saldırıların düşük aktarımını, öz-topluluk ve token iyileştirmesini inceliyor. Burada bu iki yöntem denenmemiş. | Atıf uygun. Uyarlanmış TGR'nin düşük performansını [10]'un açıklamasını dışlayan bir sınama gibi kullanmayın. |
| minor · [34], [53], İlgili 35, 55 | [Awad vd., §3–4](https://arxiv.org/pdf/2512.02830) 36 modellik çalışmada ImageNet doğrulama örnekleri üzerinde saldırı sonrası hedef doğruluğunu ölçüyor. [Yu vd.](https://arxiv.org/abs/2306.08565) aynı mimari ağırlıklı sınamaların aktarımı fazla gösterebildiğini ve değerlendirme protokollerinin önemini destekliyor. | Çerçeve yerinde. [34]'teki hedef doğruluğunu hedef-doğru T veya ρ ile özdeşleştirmeyin. Dört mimari yönünün tamamı [34] §4.2 ve Şekil 3 ile uyumlu. Atıfta bu bölümü belirtin. |
| minor · [11], `references.bib` 233–238, PDF s. 30 | [Toronto teknik raporunun başlık sayfasında](https://www.cs.toronto.edu/~kriz/learning-features-2009-TR.pdf) yalnız Alex Krizhevsky yazıyor. BibTeX'te Geoffrey Hinton da yazar. | Rapor kaydını tek yazara düzeltin. Veri kümesine katkı ile rapor yazarlığını ayırın. |
| minor · [20]–[21], [30], İlgili 19, 23 | Skip bağlantısı ve BN cümlelerinden sonra bu değişkenler sınanmıyor. [30] için yalnız aynı dergide benzer karşılaştırma yapıldığı söyleniyor. | İlk ikisini kısaltın veya tasarım gerekçesine bağlayın. [30] için bu makalede değişen ölçüm ve kontrolü açıklayın. Aynı dergide yayımlanmış olması tek başına yeterli gerekçe değil. |

**minor · Güncel ekler, İlgili 35–39 ve Tartışma 24, 74.** Aşağıdaki iki başlık `references.bib` içinde bulunmuyor. Birincil yayın sayfalarından yıl ve başlığı doğruladım. Her ikisi de yakın bağlam sağlar. Aynı ayrıştırmayı daha önce yaptıklarına dair bir iddiam yok.

- [Transferability Bound Theory: Exploring Relationship between Adversarial Transferability and Flatness](https://papers.neurips.cc/paper_files/paper/2024/hash/49f80e4d2471ad4f2edf4f5f1ab62339-Abstract-Conference.html) (NeurIPS 2024). Düzlük ile aktarımın ilişkisini kuramsal olarak sınırlar. Tek bir vekil niteliğinden zorunlu aktarım sonucu çıkarmama gerekçesine uygundur.
- [Boosting Adversarial Transferability with Spatial Adversarial Alignment](https://papers.neurips.cc/paper_files/paper/2025/hash/26004a9463f8cd8bb2fc31d1737b15e5-Abstract-Conference.html) (NeurIPS 2025). Mimariler arası aktarım için vekil modelin hizalanmasını değiştiriyor. B5'in sabit kaynak ve sınırlı saldırı kümesiyle cevaplayamadığı soruyu örnekler.

**minor · Yenilik ve değişen dış kaynaklar.** İlgili 19, 39, s. 3. Liderlik sıralamasının tarihi ve arama kapsamı verilmemiş. Bir yöntemin aramada bulunmaması özgünlüğün ispatı olmaz. Sıralama cümlesini çıkarın ya da tarihli kayıtla destekleyin. Aramanın veri tabanlarını, anahtar sözcüklerini ve dahil etme ölçütlerini kısa bir ekte verin. Buna kadar yeniliği açıkça tarif edilen ölçüm ve sınama birleşimine dayandırın.

## 6. Dil ve anlatım

İngilizce teknik anlatım genel olarak izlenebiliyor. En etkili yerler küçük bir sayısal karşılaştırmadan belirli bir sınıra giden paragraflar (s. 15 ve 20). Bazı bölümler makaleden çok çalışma günlüğü gibi okunuyor. Aşağıdaki örüntüler üslup gözlemidir. Metinden araç veya yazar kimliği çıkarmıyorum.

| Önem ve yer | Kanıt | Öneri |
|---|---|---|
| minor · `main.tex` 72–74, 137, Giriş 16, Tartışma 19–24, Sonuç 12 | “Weak source”, “different”, “unlike” ve “dissimilarity” arasında ölçüt değişiyor. Başlıkta hangi mimari ve koşulun kastedildiği sonradan anlaşılıyor. | İlk kullanımda düşük giden aktarım ile pozitif ρ'yı ayrı tanımlayın. Genel ViT çoğulunu deneydeki ViT-Tiny ile sınırlayın. |
| minor · Giriş 23, 29, 34, 40, 45, 49 | Numaralı katkıların her biri sonuç ve sınır dökümüyle yeniden başlıyor. Ardından aynı sınırlar tek paragrafta tekrarlanıyor. | İki ana soru ve kısa cevapları yeterli. 49'daki “Three behavioral readings” cümlesi özgül hipotez vermiyor, çıkarın. |
| minor · Yöntem 275, Deney 536, 599, 611, 621 | “Headline”, “the title stands”, “the conditional wording ... was therefore not triggered” editoryal karar sürecini deney sonucu yerine koyuyor. | Önceden yazılan manşetleri kayıt ekine taşıyın. Deney 536'nın ilk cümlesini çıkarın. Her blokta ölçüt, sonuç ve belirsizliği doğrudan verin. |
| minor · Deney 144, 226, 517, 599, Tartışma 19, 36, Sonuç 12 | “Largely explained by the robustness level” G'nin aynı karar etiketini sonuçlar bilinmeden önceki bölümlere kadar taşıyor. | Etiketi G bölümünde tanımlayın. Diğer yerlerde hangi model kümesinde farkın ne kadar küçüldüğünü bir kez yazın. |
| minor · Deney 241, 454, 607, Tartışma 65, 74 | Tek paragrafa farklı tasarım soruları, istatistik ve uygulama geçmişi yüklenmiş. Deney 241 köprüden Hodge'a, oradan çiftlerin potansiyel payına geçiyor. | Her paragraf tek soruyu yanıtlasın. S1'i H1'in yanına, Hodge'u ayrı keşifsel eke, S4'ü Tablo 2'ye bağlayın. |
| minor · Deney 667, Tartışma 80, Ek 103, 111 | “Everything above uses one conditioning protocol” daha önceki ortak-doğru okumalarıyla çelişiyor. “Every model is trained ... 8/255” dış modelleri de kapsıyor gibi duruyor. Kullanılmayan oranlar iki kez savunuluyor. | “Primary CIFAR transfer estimates use target-correct rates” ve “Our CIFAR models were trained at …” gibi sınırlı ifadeler kullanın. Kullanılmayan oran savunmasını silin. |
| minor · Sonuç 12–16, s. 27–28 | Sonuçta deney dizisi, veri kümeleri ve kapsam uyarıları yeniden sıralanıyor. Son cümle tekrar tartışmaya gönderiyor. | Sonuç, ölçümün anlamı ve raporlanacak payda, referans paneli, ölçek, bütçe ile bitsin. |

## 7. Diğer hata ve riskler

**major · Önceki gönderinin statüsü.** Giriş 51, `references.bib` 625–631, `cover_letter.tex` 76, 85, `declarations.txt` 99–106. Konferans sürümü “under review” iken kaynakçada “Proc.” biçiminde. [IEEE Access yazar kılavuzu madde 9](https://ieeeaccess.ieee.org/authors/submission-guidelines/) eşzamanlı gönderimi yasaklıyor, [hakem kılavuzu](https://ieeeaccess.ieee.org/reviewers/reviewer-guidelines/) ise genişletilmiş konferans yayınlarına izin veriyor. Bu belgelerden iki metnin aynı gönderi sayıldığı veya ihlal olduğu sonucuna varılamaz. Güncel konferans statüsü, ortak sonuçlar, yeni malzeme ve varsa editoryal uygunluk teyidi gönderimden önce belgelenmeli. Kabul edilmemiş metin yayımlanmış bildiri gibi künyelenmemeli. Mektupta G'nin yorumu ile önceki sürüm hakkındaki düzeltme de makaledeki koşullarla sınırlandırılmalı.

**major · Yeniden üretim kapsamı.** `main.tex` 180, `cover_letter.tex` 85, `declarations.txt` 35–56, 75–95, E2 107, S2 54–69. İlk iki aşama ile ikinci ek ve 7 Kasım analizleri arasındaki erişim farkı açıkça beyan edilmiş. Ancak G, başlığı sınırlayan ortak-doğru sonucu, yeni bütçeler ve son kontrol noktası sonuçları için okur aynı doğrulamayı yapamıyor. Ağırlıkları dağıtmadan kayıt metni ve zaman damgası, izin verilen türetilmiş tablolar, model/koşu kimlikleri, analiz kodu, yeniden örnekleme tanımı, sapma listesi ve sürüm özeti sunulmalı. Lisansın izin vermediği kayıtların yerine hangi özetin hangi sonucu yeniden üretmeye yettiğini belirtin. G'nin görüntü aralıkları yalnız hücre ortalamalarından üretilemez.

**major · Tamamlanan ve eksik analizlerin envanteri.** Yöntem 302–314, Deney 512, 599, E1 68, 141, 151, 167, E2 123, S1 57–60, 69–73, 77–87. “Both-correct Mantel test” hiç üretilmedi deniyor. S1 60'a göre dondurulmuş çıktıda bulunmayan bu duyarlılığın keşifsel yeniden hesabı var. İki statüyü ayrı yazın. S9-4, E1 68'de CIFAR-100 içindir. Deney 512'nin “variant named in the registration” sözünü CIFAR-10'a taşımayın. E1 metni kod yoluna atıf yapıyor, iki w tanımını açıkça ayırmıyor. F 2907, 2928–2936'daki ortak ve hedef-doğru köşegenleri ayrı tanımlayın. E2 123'teki ikincil PGD-CKA sonucu da mevcut (F 2780–2782, kısmi r=+0.232, p=0.0043). Karara dahil etmeden eke koyun. Ekte her planlı satır için yapıldı, sonradan yapıldı veya yapılmadı durumunu ve karar etkisini gösterin.

**minor · K-c yeniden örneklemesi.** ÖK 64, E1 53, F 1595, 1850, Deney 147, 158, 166–193. Tek farklı tohum çıkan yeniden örnekler tekrar çekilmiş, aynı tohumun kendisiyle karşılaştırılması dışlanmış. Her iki veri kümesi için yeniden çekim sayısı 284 olarak kayıtlı. ÖK bunu raporlamayı istiyor. K-c'nin birincil bootstrap'ını K-a/K-b'nin sonradan tamamlanan duyarlılığından ayrı belirtin. Akademik iddia, aynı ViT-Tiny tarifinin tohumlarıyla sınırlı kalmalı.

**minor · Yüzde ve olasılık ölçeği.** Yöntem 132–180, 223–240, ÖK 17, 21, s. 6–8. Log T'de yüzdeler kullanılabiliyor. Logit ve −log(1−T) için olasılık gerekli. ÖK'deki yüzdeyi 100'e bölme ve logit kırpma sınırları [10⁻⁶, 1−10⁻⁶] metinde yok. T ve w'yi önce olasılık olarak tanımlayıp yalnız raporlama sütunlarında yüzdeye çevirin. log için sıfır hücre ve boş maske davranışını yazın. Tek model için p=1 ifadesi de yalnız temiz yanlışları otomatik kayıp sayan puanlama kuralıyla geçerlidir. Her üretilen pertürbasyon için kendiliğinden doğru değildir.

**minor · Bağımlı çiftler ve çıkarım birimi.** Yöntem 258, 270, Deney 231, 454, 599, 685, F 1069, 2791–2792, 3143–3145. Model etiketlerinin ortak permütasyonu çiftleri bağımsız saymaktan daha uygun. Ancak aynı eğitimin tohumları birbirinin yakın tekrarı olabilir. Aile içi permütasyon reçete düzeyindeki kümelenmeyi tamamen çözmez. Welch-Holm H2 p=0.0415 ile havuzlanmış 0.0009 (F 1527) aynı kararın farklı hassasiyetini gösteriyor. G'deki 15 modellik regresyonu ve 28 modellik CKA testini aynı örneklem gibi sunmayın. Aile, tarif ve tohum düzeylerini belirtin. Ana etki çıkarıldıktan sonra kalan korelasyonu evren geneline taşıyan bir p yorumu yapmayın.

**minor · Sayısal ve sözel tutarsızlıklar.**

- Deney 241, Ek 40–60, s. 15, 28. “No ViT at native resolution was trained” ifadesi eski yerel ViT kontrolüyle çelişiyor. “No native-resolution ViT entered the registered design” yazın. Benzer biçimde Yöntem 80–88'deki “all models” ve sabit bölme ifadelerini ilgili CIFAR-10 hücreleriyle sınırlayın. Yöntem 198 farklı CIFAR-100 seçimini kabul ediyor.
- Ek 120–122, F 1245–1247, 1280, s. 29. 0.22 ve 0.48 puan, [0.18, 1.83] aralığının **içinde**. İkisi de alt sınırdan büyük. “Below” yerine aralık içinde olduklarını söyleyin. AutoAttack kenar payını PGD seçilim değişkenliğine doğrudan eşitlemeyin. Ek B'deki metin bu aralığı vermediğinden doğru satıra yönlendirin.
- Ek 126, s. 29, Yöntem 228–233. e(1−r_cond) özdeşliği, r_cond değiştiğinde e'ye göre regresyon eğiminin mutlaka pozitif olmasını veya tek bir 1−r_cond değerini tahmin etmesini sağlamaz. “Cannot fail” çıkarılmalı. Eğim, gözlenen yönlerin betimsel OLS özeti olarak verilmeli.
- Deney 82–102, 241, F 1571–1578. İki ImageNet başlangıçlı çiftin potansiyel payı 0.037 ve 1.896 olarak hesaplanmış. Log oranlar −0.056 ve +0.036 olduğundan paylar sayısal olarak tanımlı, kırılgan. “Undefined” yerine raporlanmama ölçütünü yazın. Bu pay ile G'ye uygulanan K-a payda kuralını karıştırmayın.
- Deney 339, Tartışma 53, s. 12, 16, 26. WRN'nin %62.76 AA değeri dış kıyas (F 19). Kapasite, ek veri ve eğitim değiştiği için bunların ayrı etkileri veya mimari etkiden büyük oldukları ölçülmedi. Mutlak referans olarak tutun. Maskeleme eşiğinin geçilmediğini “maskeleme yok” biçimine çevirmeyin.
- Tartışma 80, s. 27, Yöntem 88. Son cümledeki “our leakage ablation” için makalede açık deney düzeni ve sonuç gösterilmiyor. Eski çiftin dışlandığı belirtilmiş. Çıkarın veya ilgili karşılaştırmayı tanımlayıp eski ve yeni koşuları açıkça ayırın.
- `main.tex` 53–59, s. 1, `highlights.txt` 39–52, `declarations.txt` 10–12. Sıfırlı DOI şablon alanıdır. Tanımlayıcı gibi kullanılmamalı. Dosya içi kaynak notlarını ve arşiv yollarını portala aktarılacak metinden ayırın. `highlights.txt` 15–19 ile `cover_letter.tex` 56, 68'de de H1 ve G'nin örneklemlerini ayırın.

## Emin olmadıklarım

- **DOGRULANAMADI** · `main.tex` 180 ve s. 30'daki dış deponun güncel içeriği, özetlerin özgün dosyalarla aynılığı ve gerçek dondurma zamanları. İnceleme listesindeki kayıtları karşılaştırdım. Depoyu, ham günlükleri ve bildirilmiş betikleri açmadım.
- **DOGRULANAMADI** · Ek 113–126'daki eski CIFAR-100 ve L₂ öngörülerinin zaman sırası. Föy sonuçları ve bantları veriyor. Burada izin verilen kayıtlar eski pilot belgelerinin tamamını içermiyor. Aynı durum Yöntem 305'teki B5 öngörüsünün deneme matrislerinden önce yazılıp yazılmadığı için de geçerli.
- **DOGRULANAMADI** · Tablo 1 ile 5 arasındaki w farkının teknik nedeni, Tablo 2'deki pay bastırma eşiği ve Şekil 15'in L₂ saldırısının tüm ayrıntıları. Kayıt farkı görülebiliyor, rastgele başlangıç gibi olası nedenleri doğrulayamıyorum.
- **DOGRULANAMADI** · ATEEC metninin güncel statüsü ve tam örtüşme düzeyi. Konferans metni inceleme kapsamında yok. Bir eşzamanlı gönderim ihlali hükmü vermiyorum.
- **Doğrulanmalı** · Kaynakların tamamı için tam metin, DOI ve sürüm bazında künye denetimi yapılmadı. Özellikle [9] için yönün hangi model çiftlerine genellendiği ve 2026 sonuna kadarki yenilik kapsamı ayrıca doğrulanmalı. [9] için OpenReview tam metin bağlantısı doğrulama ekranına yönlendi, bu yanıtı kanıt olarak kullanmadım.
- **Kanıtsız nedensel açıklamalar** · Eksiksiz eğitimle V-scr+'nın eşleşip eşleşmeyeceği, ortak destek sağlandığında H1'in ne kadar kalacağı ve diğer saldırılarda kaynak açığının nasıl değişeceği mevcut kayıtlardan belirlenemez.
- **Editoryal tahmin** · 19 sayfalık hedef ve sözcük kazancı yeni dizgiyle sınanmadı. Ana PDF yeniden derlenmedi. Sayı denetimi makale ile föy arasındadır, yeniden eğitim veya ham veriden bağımsız sonuç üretimi yapılmadı.

