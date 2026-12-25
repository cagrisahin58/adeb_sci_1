# Bağımsız Makale Denetimi (MAKALE1G) — `antigravity-gemini-4-neon`

## Hüküm

Bu makale için kararım **Büyük Revizyon (Major Revision)** yönündedir. Tanımlanabilirlik sonucu (Önerme 1), çarpımsal/log ayrıştırma çerçevesi, koşullandırma protokollerinin $h$-ölçeği analizi (Önerme 2) ve ön kayıt/sapma şeffaflığı, çalışmayı Q1–Q2 (IEEE Access) düzeyinde değerli bir yöntemsel-ampirik katkı hâline getirmektedir; ancak çalışma mevcut hâliyle gönderime hazır değildir. Başlık ve ana çerçeve ile İkinci Ek'in sınırlayıcı bulguları (Blok G'nin gürbüzlük karışması hükmü, Blok B'nin zaman sınırında kesilip sonuçsuz kalması, Blok A'da dönüştürücü paneline karşı da negatif benzerlik farkı) arasındaki gerilim, 27 sayfalık araştırma günlüğü biçimindeki aşırı uzunluk ve makalenin ana hükmünü sınırlayan İkinci Ek materyallerinin kamuya açık depoda yer almaması kabul öncesinde giderilmelidir. İkinci aşamada kaynak dosyaların, föyün, ön kayıt belgelerinin ve PNG şekillerinin incelenmesi ilk PDF hükmümü (Büyük Revizyon) değiştirmemiştir; sayısal doğruluk ve şekil kalitesine güvenim artarken, kapak mektubu sayfa uyuşmazlığı, yerinden kopmuş Ek tabloları, eksik kalan ImageNetV2 normalizasyon açıklaması ve şekil-kural görselleştirme bulanıklıkları gibi ek somut bulgular ortaya çıkmıştır.

---

## 1. Hakem Değerlendirmesi, Karar ve Q1–Q2 Niteliği

**Karar:** **Büyük Revizyon (Major Revision)**.  
**İlk hükümle karşılaştırma:** Yalnızca derlenmiş PDF (`paper/manuscript/main.pdf`, 27 sayfa) okunarak `raporlar/konsey_dis_2026-12-25/calisma/antigravity-gemini-4-neon/ilk_hukum.md` dosyasına yazılan ilk hüküm de Büyük Revizyon idi. İkinci aşamada tüm sayıların `results/C1_REFERANS_FOYU.md` ile uyuştuğu ve Şekil 3'teki eksik karakter kuşkularının yalnızca PDF metin çıkarma katmanına ait olduğu görülünce veri bütünlüğüne güven arttı; buna karşılık İkinci Ek materyallerinin yayınlanmaması, V-scr+ deneyinin çözümsüzlüğü, 27 sayfalık dağınık yapı ve yeni tespit edilen metin/şekil/gönderim uyuşmazlıkları Büyük Revizyon kararını korudu.

**Q1–Q2 dergi makalesi niteliği:** Evet — **revizyon sonrası** IEEE Access (Q1/Q2) için açıkça yayımlanabilir, hatta metodolojik dürüstlük ve ölçüm hijyeni bakımından dergi ortalamasının belirgin biçimde üzerinde bir makale potansiyeline sahiptir. Çalışmanın asıl değeri yeni bir savunma/saldırı geliştirmek değil, çapraz mimari transfer ölçümlerinin nasıl yanlış okunabileceğini (tanımlanabilirlik eksikliği, koşullandırma protokolü seçimi, ölçek bağımlılığı ve sağlamlık-mimari karışması) matematiksel ve deneysel olarak ortaya koymasıdır. Mevcut sürümde bu güçlü yöntemsel çekirdek, kronolojik deney günlüğü anlatımı ve önceki konferans bildirisinden (ATEEC 2026) kalan kopuk davranışsal ekler altında gölgelenmektedir.

### Güçlü Yanlar

- **[Güçlü Yan 1]** **Net tanımlanabilirlik ve ayrıştırma katkısı** (`paper/manuscript/sections/03_methodology.tex:123-182`, `paper/manuscript/main.pdf` s. 5–6).  
  Kanıt: Önerme 1, iki modelle kaynak/hedef etkisinin ayrılamayacağını ve tek ViT + çok CNN havuzunda toplamsal modelin aile-içi benzerliği ViT'nin kaynak/hedef terimlerine $-\gamma$ ağırlığıyla yüklediğini açıkça gösterir; sabit dış panel ile $\log T_{ij} = \log w_j + \log\bar\tau_{ij} + \frac{1}{2}r_{ij}$ ayrışımı bu karışmayı şeffaf biçimde ayırır.
- **[Güçlü Yan 2]** **Koşullandırma protokolü ve $h$-ölçeği gauge sonucu** (`03_methodology.tex:215-242`, `04_experiments.tex:567-611`, PDF s. 7, 19–20).  
  Kanıt: Aynı modellerde protokol seçiminin asimetriyi $+4{,}36$ puandan $+19{,}37$ puana taşıması, $p \ge 0{,}989$ öncülünün 36 yönde ölçülmesi ve Önerme 2 ile $h = -\log(1-T)$ ölçeğinde yalnızca hedef potansiyelinin kayması ($|g| \le 0{,}0044$) doğrudan pratik raporlama standardı üretmektedir.
- **[Güçlü Yan 3]** **Sıra dışı bilimsel şeffaflık, ön kayıt ve çürütmelerin gizlenmemesi** (`03_methodology.tex:287-314`, `04_experiments.tex:111,419-566`, `05_discussion.tex:15-68`, PDF s. 8–10, 15–19, 20–22).  
  Kanıt: CIFAR-100'de K-b'nin çürütülmesi ($+0{,}143$), ölçek/protokol duyarlılıkları, Blok A'da $\sigma_T$ işaretinin hipotez aleyhine çıkması ($-0{,}034$), Blok C1/C2'nin olumsuz/ara çıkması ve Blok G'nin yazarların kendi manşetini sınırlandırması eksiksiz sunulmuştur.
- **[Güçlü Yan 4]** **Üç veri kümesinde saldırısız girdi-gradyan hizalanması tutarlılığı** (`04_experiments.tex:360-418`, Tablo 7, Şekil 10, PDF s. 14–16).  
  Kanıt: Ana etkiler çıkarıldıktan sonra $c_{ij}$ ile $\log\bar\tau_{ij}$ arasındaki Spearman korelasyonu CIFAR-10'da $0{,}944$, CIFAR-100'de $0{,}912$ ve ImageNetV2'de $0{,}893$ ($p = 10^{-4}$); aile göstergeli S10-3 ve yalnızca CNN çiftlerinde de yüksek kalmaktadır.

### Zayıf Yanlar (Bulgular)

1. **Şiddet:** `major`  
   **Yer:** `paper/manuscript/main.tex:66-68` (Başlık), `04_experiments.tex:486-548` (Blok G, B, A), `05_discussion.tex:19-22` (PDF s. 1, 16–18, 20–21).  
   **Kanıt:** Başlık *"Less a Weak Source than a Different One"* ifadesiyle "farklılık" vurgusunu öne çıkarmakta, ancak Blok G 224-piksellik 15 modelde $\sigma$'yı $\omega$ üzerine regresyonlayınca ViT–ResNet artık farkını yalnızca $-0{,}0210$ ($[-0{,}0352, -0{,}0108]$) bulmakta ve kayıtlı kuralla *"the dissimilarity is largely explained by the robustness level"* sonucunu vermektedir. Karışmayı çözmek için kurulan V-scr+ hücresi (Blok B) her iki tohumda zaman sınırında kesilmiş (epok 2 ve 31/34), eşleşme ölçütlerini ($-11{,}48$ temiz, $+7{,}47$ $w$) kaçırmış ve 3 Aralık tekrarında 83 epokta temiz doğruluk eşiğini ($88{,}00$) geçemeyip sonuç üretememiştir. Ayrıca Blok A'da 3 XCiT dönüştürücü paneline karşı da V-IN, R224-IN'den daha az benzerdir ($\sigma_T$ farkı $-0{,}034$). K-b yön eşdeğerliği ise yalnızca CIFAR-10, $\epsilon=8/255$, target-correct, log ölçeği ve CNN paneli kesişiminde tutmaktadır.  
   **Öneri:** Başlık ve giriş çerçevesi, sağlamlık düzeyinin belirleyiciliğini ve ölçüm/ayrıştırma metodolojisi katkısını daha dengeli yansıtacak biçimde revize edilmeli; ya tamamlanmış (zaman sınırında kesilmemiş, eşleşme koşulunu sınayabilecek) bir V-scr+ koşusu eklenmeli ya da 2×2 sıfırdan karşılaştırmasının sağlamlık-mimari karışmasını çözemediği ana anlatıda daha erken ve açık konumlandırılmalıdır.

2. **Şiddet:** `major`  
   **Yer:** `paper/manuscript/main.tex:183` (Data and Code Availability), `paper/submission/declarations.txt:57`, `paper/submission/cover_letter.tex:90` (PDF s. 24).  
   **Kanıt:** Üç belgede de *"The registration text, records, scripts and checkpoints of the second addendum and the exploratory analyses of 7 November 2026 are not part of that release"* denilmektedir. Oysa makalenin kendi ifadesiyle en sonuç doğurucu bulgu ("The most consequential result limits our own headline", `04_experiments.tex:512`) İkinci Ek'teki Blok G'dir; ayrıca Bölüm IV-H'deki her-ikisi-doğru ve $\kappa$-ölçeği analizleri 7 Kasım keşifsel analizlerine dayanmaktadır. Ön kayıt şeffaflığını temel satış noktası yapan bir makalede, manşeti sınırlayan aşamanın kayıt metni ve analiz betiklerinin kamuya açık depoda bulunmaması ciddi bir yeniden üretilebilirlik açığıdır.  
   **Öneri:** CC-BY-NC-4.0 lisanslı SWSL ağırlıkları dışındaki tüm İkinci Ek ön kayıt metni, sapma kaydı, analiz betikleri ve örnek bazlı kayıtlar (ve 7 Kasım keşifsel analiz betikleri) gönderimden önce kamuya açık GitHub deposuna eklenmelidir.

3. **Şiddet:** `major`  
   **Yer:** `03_methodology.tex:268`, `04_experiments.tex:174-284`, `04_experiments.tex:459-504` (Tablo 8, dipnot), `04_experiments.tex:527-535` (PDF s. 7–8, 11, 14, 17–19).  
   **Kanıt:** 2×2 tasarımın üç yeni hücresinde yalnızca $n=2$ koşu vardır (Welch serbestlik dereceleri 1,10–1,95; Tablo 5). Daha kritik olarak, İkinci Ek'in A, B, C1, C2 ve G bloklarında karar kuralları, koşu-koşu varyansını hiç içermeyen görüntü-bootstrap ($B=2{,}000$) aralıklarıyla uygulanmıştır (Tablo 8 dipnotu). Yazarların kendilerinin de kabul ettiği gibi (`04_experiments.tex:527,535`), koşular üzerinden $t$-aralığı kurulduğunda hem Blok A'daki $\sigma_T$ farkı ($[-0{,}145, +0{,}078]$) hem Blok C2'deki ölçek etkileşimi ($[-0{,}116, +0{,}068]$) sıfırı içermektedir. Buna karşın Tablo 8'de bu iki bulgu sırasıyla "negative" ve "intermediate" (etkileşim $[-0{,}039, -0{,}007]$) olarak kesinmiş gibi özetlenmektedir.  
   **Öneri:** Tablo 8 ve Bölüm IV-I'de görüntü-bootstrap aralıklarının yalnızca sabit kontrol noktaları için görüntü örnekleme belirsizliğini verdiği, koşu düzeyi çıkarım taşımadığı başlıkta ve her ilgili hüküm satırında belirginleştirilmeli; koşular arası $t$-aralıkları Tablo 8'e ek sütun veya parantez içi bilgi olarak taşınmalıdır.

4. **Şiddet:** `major`  
   **Yer:** Tüm makale (`paper/manuscript/main.pdf`, 27 sayfa, 16 şekil, 14 tablo; `03_methodology.tex:287-314`, `04_experiments.tex:448-566`, `07_appendix.tex:23-134`).  
   **Kanıt:** Makale IEEE Access'in 20 sayfa önerisini 7 sayfa aşmakta (s. 27 yalnızca 5 satır biyografi taşımaktadır), sentezlenmiş bir dergi makalesinden çok kronolojik bir iç denetim günlüğü gibi okunmaktadır ("önce 29 Ekim, sonra 30 Ekim, sonra 7 Kasım iç değerlendirmesi, sonra 8 Kasım ikinci ek, sonra 3 Aralık ofis makinesi tekrarı"). Ek A (gradyan seyrekliği, özellik kayması, dikkat entropisi; Tablo 10, Şekil 15–16) ana transfer ayrıştırma sorusuyla organik bağ kurmamaktadır.  
   **Öneri:** Soru 3'teki somut kesinti/birleştirme planıyla makale 16–18 sayfaya (en fazla 19–20 sayfa) sıkıştırılmalı; operasyonel ön kayıt/sapma günlükleri ve önceki bildiriden kalan Ek A materyali çevrimiçi Ek Malzeme'ye (Supplementary Material) taşınmalıdır.

5. **Şiddet:** `minor`  
   **Yer:** `03_methodology.tex:58-89`, `05_discussion.tex:60` (PDF s. 4, 22).  
   **Kanıt:** Çekişmeli eğitim tarifi standart Madry AT değil, temiz kontrol noktasından $\frac{1}{2}\mathcal{L}_{\mathrm{CE}}(x) + \frac{1}{2}\mathcal{L}_{\mathrm{CE}}(x_{\mathrm{adv}})$ karma kaybıyla ince ayardır (temiz doğruluk ViT-Tiny için %73,53, PGD-10 %32,69, AA %29,14). Ayrıca saldırı tarafında kullanılan TGR, özgün bileşen bazlı ölçekleme yerine tek bir $\gamma=0{,}5$ faktörüyle uyarlanmış ve bu uyarlamanın standart bir ViT üzerinde yayımlanan kazanımı yeniden ürettiği doğrulanmamıştır (`05_discussion.tex:60`). Bu nedenle "TGR hiç seçilmedi" bulgusunun uyarlama hatasından kaynaklanmadığı kanıtlanmamıştır.  
   **Öneri:** TGR'nin uyarlanmış sürümünü standart (temiz eğitimli) bir ViT üzerinde doğrulayan tek bir kısa kontrol eklenmeli ya da TGR'nin uyarlanmış doğası Bölüm IV-E ve Şekil 9 altyazısında (yalnızca Sınırlılıklar'da değil) açıkça belirtilmelidir.

---

## 2. İddia ile Kanıt Uyumu ve `% FOY` Sayı Doğrulaması

### A. İddia–Kanıt Uyumsuzluğu ve Aşırı/Eksik Söylem Bulguları

1. **Şiddet:** `major`  
   **Yer:** `paper/manuscript/sections/01_introduction.tex:39` (PDF s. 2), `04_experiments.tex:285-305`, `07_appendix.tex:23-85`.  
   **Kanıt:** Giriş bölümü *"and three behavioral readings that such comparisons readily suggest do not hold under direct measurement (Section IV-E, Appendix A)"* iddiasını ortaya koymaktadır. Ancak ne Bölüm IV-E ne de Ek A "üç davranışsal okuma"nın hangileri olduğunu sıralamakta veya adlandırmaktadır (yorum satırı `01_introduction.tex:5` "uc okuma paragrafi ... kalkti" diyerek bu ifadenin kısaltma artığı olduğunu doğrulamaktadır).  
   **Öneri:** Ya bu cümle kaldırılmalı ya da söz konusu üç bulgu (ör. TGR'nin PGD-10'u geçememesi, daha seyrek CNN gradyanlarının uzamsal olarak daha lokalize olmaması, dikkat entropisinin genişlemeyip son blok kaymasının devrilen/devrilmeyen örnekleri ayırmaması) açıkça adlandırılmalıdır.

2. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/main.tex:138` (Özet), `01_introduction.tex:27-30`, `04_experiments.tex:178-190`, `04_experiments.tex:451-535` (PDF s. 1–2, 11, 16–19).  
   **Kanıt:** Özet ve Giriş, İkinci Ek'in Blok G sonucunu ("largely explained by robustness level") ve K-b sınırlılıklarını çok dürüst biçimde yansıtmaktadır; bu açıdan genel iddia–kanıt uyumu alışılmadık ölçüde yüksektir. Buna karşın Özet'te *"ImageNet-1k initialization narrows the contrast more for the ViT (+0.260); larger pre-training did not"* cümlesi, Blok C2'nin (ResNet'te milyar ölçekli ön eğitimin $+0{,}038$ ile pozitif, ölçek etkileşiminin $-0{,}024$ ile negatif çıkması ve koşu $t$-aralığının sıfırı içermesi) ve Blok A'nın (XCiT dönüştürücü panelinde de V-IN'in R224-IN'den daha az benzer olması, $-0{,}034$) makalenin "farklı aile" okumasına getirdiği sınırlamayı dışarıda bırakmaktadır.  
   **Öneri:** Özet ve Giriş'te Blok A'nın negatif $\sigma_T$ sonucuna tek yan cümleyle yer verilerek "farklılık" ifadesinin aileler arası simetrik bir ayrım anlamına gelmediği en baştan netleştirilmelidir.

3. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/03_methodology.tex:206-207` (PDF s. 7) ve `results/q1_research/ONKAYIT_SAPMALAR.md:55` (31.10.2026, not 8).  
   **Kanıt:** `ONKAYIT_SAPMALAR.md:55`, ön işleme denetiminde Singh ViT-S'te model içi normalizasyon bulunurken aynı gruptaki Singh ViT-B ve ConvNeXt modellerinde bulunmadığını kaydedip *"yöntem bölümünde normalizasyonun RobustBench nesnesindeki haliyle kullanıldığı yazılacaktır"* açık işini bırakmıştır. Oysa `03_methodology.tex:206-207` (Bölüm III-F) ImageNetV2 için yalnızca yeniden boyutlandırma/kırpma ve 1.000 logit bilgisini vermekte, RobustBench modellerinin normalizasyonunun nasıl uygulandığını (ve çift içi asimetrisini) belirtmemektedir.  
   **Öneri:** Bölüm III-F'e her RobustBench modelinin kendi normalizasyon katmanıyla olduğu gibi kullanıldığı ve Singh çiftlerindeki normalizasyon farkının kayıtlı olduğu tek cümle olarak eklenmelidir.

4. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/04_experiments.tex:532-536` ve `05_discussion.tex:60` (PDF s. 19, 21).  
   **Kanıt:** Bölüm IV-I, Blok A ($\sigma_T = -0{,}034$) ve Blok C2 etkileşimi ($-0{,}024$) için koşu düzeyi $t$-aralıklarının sıfırı içerdiğini metinde dürüstçe yazarken, Tablo 8'de yalnızca dar görüntü-bootstrap aralıkları ve bunlara dayanan "negative" / "intermediate" hükümleri görünmektedir; tabloyu tek başına okuyan bir hakem/okur bu sonuçları koşu düzeyinde istatistiksel olarak anlamlı sanabilir.  
   **Öneri:** Tablo 8'in ilgili satırlarına koşu düzeyi $t$-aralıkları veya açık bir uyarı işareti eklenmelidir.

### B. `% FOY` Yorumlarından `results/C1_REFERANS_FOYU.md` Doğrulaması (16 Sayı)

Aşağıdaki 16 sayı (en az 10 gereksiniminin üzerinde), `.tex` dosyalarındaki `% FOY:` yorumlarından izlenerek `results/C1_REFERANS_FOYU.md` içinde doğrudan okunmuş ve karşılaştırılmıştır:

| # | Makaledeki yer | Makaledeki değer | Föy satırı (`results/C1_REFERANS_FOYU.md`) | Föydeki değer | Sonuç |
|---|---|---|---|---|---|
| 1 | `04_experiments.tex:37,40,52` (Tablo 1, IV-A) | ResNet-18 AT AA `37.93±0.14%`, ViT-Tiny AT AA `29.14±0.40%` | `Tablo I`, satır 16–17 | `37.93$\pm$0.14`, `29.14$\pm$0.40` | **Tutuyor** |
| 2 | `04_experiments.tex:37,40,52` (Tablo 1, IV-A) | Cond. PGD-10 ($w$): CNN `48.58±0.80%`, ViT `55.53±0.50%`; ortak küme `7,061±68` | `Tablo II`, satır 28–29, 31 | `48.58$\pm$0.80`, `55.53$\pm$0.50`, `n = 7061$\pm$68` | **Tutuyor** |
| 3 | `04_experiments.tex:61` (IV-B) | Toplamsal kaynak/hedef/artık: `+5.13`, `-2.03`, `+1.30` puan | `Kaynak-hedef`, satır 390 | `+5.13±0.09`, `-2.03±0.51`, `+1.30±0.10` | **Tutuyor** |
| 4 | `main.tex:138`, `04_experiments.tex:107,132` (Özet, IV-C, Tablo 3) | CIFAR-10 K-a $q = 0.936$ `[0.925, 0.948]`, Holm $p = 1.26\times 10^{-4}$ | `M9.5`, satır 1587 | `ort q 0.936`, `[0.925; 0.948]`, Holm `1.26e-04` | **Tutuyor** |
| 5 | `main.tex:138`, `04_experiments.tex:110,133` (Özet, IV-C, Tablo 3) | CIFAR-10 K-b $\rho(\text{V-scr}) = +0.012$ `[-0.007, +0.031]`, Holm $p = 2.73\times 10^{-3}$ | `M9.5`, satır 1588 | `ort rho +0.012`, `[-0.007; +0.031]`, Holm `2.73e-03` | **Tutuyor** |
| 6 | `main.tex:138`, `04_experiments.tex:117,132-133` (Özet, IV-C, Tablo 3) | CIFAR-100 K-a $q = 0.840$ `[0.795, 0.885]`; K-b $\rho = +0.143$ `[+0.101, +0.184]`, 95% `[+0.082, +0.203]`, Holm $p = 0.953$ (refuted +) | `M10.2`, satır 1838–1839 | `0.840 [0.795; 0.885]`; `+0.143 [+0.101; +0.184]`, 95% `[+0.082; +0.203]`, Holm `9.53e-01`, `curutuldu (pozitif yon)` | **Tutuyor** |
| 7 | `main.tex:138`, `04_experiments.tex:182,248-253` (Özet, IV-D, Tablo 5) | H1 `-0.364 [-0.415, -0.314]`, H2 `+0.260 [+0.186, +0.335]` (Holm `9.00e-4`), H3 `+0.003 [-0.020, +0.026]` | `M9.3`, satır 1526–1528 | `-0.364 [-0.415; -0.314]`; `+0.260 [+0.186; +0.335]` (`9.00e-04`); `+0.003 [-0.020; +0.026]` | **Tutuyor** |
| 8 | `04_experiments.tex:289`, `07_appendix.tex:93-96` (IV-E, Tablo 11) | Saldırı tarafı $G_{\text{PGD}} = 0.3893$, $G_{\text{best}} = 0.3738$, korunma oranı `0.960 [0.941, 0.976]` | `M9.6`, satır 1620, 1622, 1624–1625 | `0.3893`, `0.3738`, `0.960`, `[0.941; 0.976]` | **Tutuyor** |
| 9 | `04_experiments.tex:315,355` (IV-F, Tablo 6) | ImageNetV2 $\bar{A}^\sigma_{\text{IN}} = -0.142$ `[-0.197, -0.090]`, $A^\sigma_{\text{scr,Liu}} = -0.055$ `[-0.137, +0.022]` | `M10.4`, satır 1938–1939 | `-0.142 [-0.197; -0.090]`; `-0.055 [-0.137; +0.022]` | **Tutuyor** |
| 10 | `04_experiments.tex:364,389-394` (IV-G, Tablo 7) | Gradyan hizalanması artık Spearman $r_S$: C10 `0.944`, C100 `0.912`, IN-V2 `0.893` ($p = 10^{-4}$, Holm $6\times 10^{-4}$) | `M10.5`, satır 1971, 1973, 1975, 1984–1988 | `+0.944`, `+0.912`, `+0.893`, `1.00e-04`, `6.00e-04` | **Tutuyor** |
| 11 | `main.tex:138`, `04_experiments.tex:486-490,512,515` (Özet, IV-I, Tablo 8) | Blok G artık farkı `-0.0210 [-0.0352, -0.0108]`, CKA kısmi Mantel `+0.231` ($p=0.0058$), keşifsel aile terimi `-0.043` | `M14.5`, satır 2791, 2798 | `-0.0210 [-0.0352; -0.0108]`, `+0.231`, `0.0058`, `-0.043` | **Tutuyor** |
| 12 | `04_experiments.tex:472,542` (IV-I, Tablo 8) | Blok B $\sigma(\text{V-scr+})-\sigma(\text{R224-scr}) = -0.323$ `[-0.337, -0.308]`, temiz fark `-11.48`, $w$ farkı `+7.47`; 3 Aralık tekrarı 83 epok, `83.05` ve `81.55` (eşik `88.00`) | `M14.2`, satır 2714, 2718; `M16.2`, satır 3205; `M16.3`, satır 3216–3217, 3221 | `-0.323 [-0.337; -0.308]`, `-11.48`, `+7.47`; `83`, `88.00`, `83.05`, `81.55` | **Tutuyor** |
| 13 | `04_experiments.tex:429` (IV-H) | Tutarlı her-ikisi-doğru (C10): $G = 0.735$, panel kayması `0.213`, simetrik `0.424`, pay `0.812`; $\rho(\text{V-scr}) = +0.188$ `[+0.166, +0.211]`, H3 `+0.100` (TOST $p=0.501$) | `M15.1`, satır 2911, 2914, 2923; `M17.1`, satır 3241 | `0.735`, `0.213`, `0.424`, `0.812`; `+0.188 [+0.166; +0.211]`, `+0.100`, `0.501` | **Tutuyor** |
| 14 | `04_experiments.tex:535-536,563` (IV-I, Tablo 9) | Keşifsel $\rho(\text{V-scr})$ $\epsilon=16/255$'te `+0.150 [+0.146, +0.154]`; $\epsilon=4/255$'te V-scr `-0.021`, V-IN `-0.136`, R224-scr `-0.125` | `M14.7`, satır 2845–2847, 2849 | `-0.021`, `-0.136`, `-0.125`, `+0.150 [+0.146; +0.154]` | **Tutuyor** |
| 15 | `01_introduction.tex:34`, `04_experiments.tex:570,574,578` (Giriş, IV-J) | Hedef-doğru `+4.36±0.44`, başarılı-kaynak `+19.37±1.27`, yayılım `15.01±0.84`; $p \ge 0.989$ (ort. `0.997`), $h$-ölçeği max $|g| = 0.0044$, kaynak oranı `0.016` (oran `0.316`, logit `1.655`) | `Tablo III`, satır 160, 162–163; `M8.1`, satır 1161–1162; `M9.9`, satır 1764, 1768 | `+4.36±0.44`, `+19.37±1.27`, `15.01±0.84`; `0.989`, `0.997`; `0.0044`, `0.016 / 0.316 / 1.655` | **Tutuyor** *(Not: `04_experiments.tex:577`'deki `% FOY` yorumu kullanılmayan 1770–1771 satırlarını da listeliyor; sayılar doğru.)* |
| 16 | `04_experiments.tex:588` (IV-J) | Üç-protokol yayılımı eğim `+0.796`, $r_{\mathrm{P}} = 0.957$ (60 çift), 57/60 eşitlik, en büyük artık `1.09` puan; dört-protokol eğim `+0.092`, $r_{\mathrm{P}} = 0.053$; S5 sapması `-0.181 [-0.500, +0.138]` | `Yayilim-temiz fark`, satır 1038–1039, 1073, 1075; `M9.4`, satır 1567 | `+0.796`, `0.9571`, `57/60`, `1.09`; `+0.092`, `0.0532`; `-0.181 [-0.500; +0.138]` | **Tutuyor** |

**Özet:** Denetlenen 16 sayı grubunun tamamı (16/16) `results/C1_REFERANS_FOYU.md` ile birebir uyuşmaktadır. Sayısal aktarım disiplini olağanüstü düzeydedir.

---

## 3. Uzunluk Analizi, Kesme/Birleştirme Planı ve Hedef Sayfa Sayısı

**Mevcut uzunluk ölçümü:** Aşağıdaki komutla (`paper/manuscript/` altında yorumlar ve tablo/şekil gövdeleri hariç düz metin sözcük sayımı):
`python -c "..."` (çalıştırılan betik sonuçları):
- `main.tex` Özet: tam **250** boşlukla ayrılmış sözcük (tireli sözcükler bölünürse 274).
- Düz metin (tablo/şekil gövdeleri hariç) toplam ~**13.908** sözcük (`01_introduction`: 1.089, `02_related_work`: 1.021, `03_methodology`: 4.052, `04_experiments`: 4.700, `04z_computational`: 308, `05_discussion`: 1.525, `06_conclusion`: 247, `07_appendix`: 967); tablo/şekil altyazıları ve kaynakçayla birlikte derlenmiş `paper/manuscript/main.pdf` **27 sayfa**, **16 şekil** ve **14 tablo** (ana metin s. 22 ortasında biter, Ekler s. 22–24, Kaynakça s. 25–26, Biyografi s. 26–27 — s. 27 neredeyse tamamen boştur).

**Değerlendirme:** Evet, makale **hâlâ belirgin biçimde uzun**. IEEE Access 20 sayfanın altını önermekte (`cover_letter.tex:78` de bunu kabul etmektedir). Sorun yalnızca sayfa sayısı değil, **16 şekil + 14 tablo = 30 görsel/tablo nesnesi**nin yarattığı görsel boğulma ve ana metnin araştırma günlüğü ayrıntılarıyla (commit karmaları, makine kesintisi dakikaları, ekran logu sızıntısı, 3 Aralık Windows 11 makine tekrarı) dolmasıdır.

### Çıkarılabilecek veya Birleştirilebilecek Öğeler

| # | Dosya ve satır aralığı / Nesne | İşlem | Yaklaşık kazanç | Bilimsel bedel |
|---|---|---|---|---|
| 1 | `07_appendix.tex:23-85` (Ek A metni, Tablo 10, Şekil 15, Şekil 16; `fig16_epsilon_sweep`, `fig17_feature_degradation`) | **Çıkar / Ek Malzeme'ye taşı** (Tablo 11'i Bölüm IV-E'ye al ya da metne göm) | ~302 sözcük + 1 tablo + 2 şekil (~1,5 sayfa) | **Çok düşük.** Gradyan seyrekliği, dikkat entropisi ve özellik kayması ATEEC 2026 bildirisinin parçasıdır ve ana transfer ayrıştırma öyküsüne yalnızca iki cümleyle bağlanır. |
| 2 | `07_appendix.tex:107-134` (Ek B ve Ek C) | **Çıkar / Ek Malzeme'ye taşı**; Ek B'den tek bir 2 cümlelik özet Bölüm IV-J veya IV-K'ya alınabilir | ~581 sözcük (~1 sayfa) | **Düşük.** $L_2$ ve CIFAR-100 protokol öngörüleri ile kontrol noktası seçimi varyansı destekleyici detaydır; ana ayrıştırma kararlarını değiştirmez. |
| 3 | `07_appendix.tex:135-222` (Ek D: Tablo 12, 13, 14) | **Ek Malzeme'ye taşı** (kilit sayılar — ör. 3 üyeli panel O1'i korur, V-IN vs R224-IN `-0.104` — zaten ana metinde var) | ~84 sözcük + 3 tablo (~1,5 sayfa) | **Çok düşük.** Tablo 13 ve 14'ün kritik çıktıları Bölüm IV-D ve V-D'de zaten sayısal olarak verilmiştir; Tablo 12 kayıt öncesi masa analizidir. |
| 4 | `03_methodology.tex:287-314` (Bölüm III-J Pre-Registration) + `fig5_registry_map` | **Sıkıştır ve operasyonel denetim günlüğünü Ek Malzeme'ye taşı** (933 sözcük → ~250–300 sözcük); "launch script printed one source's log lines", 200-görüntü duman matrisi dökümü, tek tek hesaplanmayan S-kodları listesi ve makine kesintisi takvimi Ek Malzeme'ye gider | ~650 sözcük (~0,8 sayfa) | **Çok düşük.** Üç dondurma tarihi, kayıt öncesi görülen verilerin özeti, 2 kural değişikliği ve 3 sapmanın özü 250–300 sözcükte tam dürüstlükle verilebilir; tam döküm Ek Malzeme ve GitHub'da kalır. |
| 5 | `04z_computational.tex:7-24` (Bölüm IV-K Computational Details) | **Sıkıştır** (308 sözcük → ~120 sözcük); GPU saatleri ve ortam sürümü tek kısa paragraf; 3 Aralık Windows 11/PyTorch 2.14.1 detayı Ek Malzeme'ye | ~185 sözcük (~0,3 sayfa) | **Yok.** |
| 6 | `03_methodology.tex:28-36` (`fig1_study_overview`) + `03_methodology.tex:100-105` (`fig2_design_recipe`) | **Birleştir veya Şekil 1'i çıkar.** Şekil 1(a) Şekil 2'nin, Şekil 1(c) Şekil 7'nin, Şekil 1(d) Şekil 5'in küçültülmüş tekrarıdır | 1 tam-genişlik şekil (~0,5 sayfa) | **Yok.** Şekil 2, 3, 4 ve 5 zaten çalışmanın tüm bileşenlerini daha net göstermektedir. |
| 7 | `03_methodology.tex:193-210` (`fig4_panel_members`) | **Ek Malzeme'ye taşı** (ImageNetV2 modelleri zaten Tablo 6'da tam listeli; CIFAR-10/100 14 model adı Ek Malzeme veya kompakt bir tabloda yer alabilir) | 1 tam-genişlik şekil (~0,45 sayfa) | **Düşük.** ImageNetV2 üyelerinin 14'ü de Tablo 6'da zaten mevcuttur. |
| 8 | `04_experiments.tex:157-160` (`fig7_source_gap_split`) + Tablo 3; `07_appendix.tex:87-106` (Tablo 11) + `04_experiments.tex:296-302` (`fig10_attack_side`) | **Yinelemeyi gider:** Tablo 11'in 5 satırlık özeti zaten Bölüm IV-E metninde (`04_experiments.tex:289`) vardır — Tablo 11 çıkarılabilir. Şekil 6 (source gap split) ile Tablo 3 çakışıyor; ya Şekil 6 korunup Tablo 3 sadeleştirilmeli ya da Şekil 6 Ek Malzeme'ye alınmalı | 1 tablo + isteğe bağlı 1 şekil (~0,6–0,8 sayfa) | **Çok düşük.** |
| 9 | `04_experiments.tex:448-566` (Bölüm IV-I: 1.188 sözcük) | **Sıkıştır** (~1.188 → ~750 sözcük); Blok B'nin kesinti/GPU paylaşımı/3 Aralık ikinci makine hikâyesi (230+ sözcük) 2–3 cümleye indirilir, keşifsel Blok G yan hesapları kısaltılır | ~400 sözcük (~0,5 sayfa) | **Düşük.** Tüm kararlar, aralıklar ve Blok G sınırlaması korunur. |
| 10 | `05_discussion.tex:15-68` (Tartışma 1.525 sözcük; Sınırlılıklar tek başına 697 sözcük) + `01_introduction.tex:24-39` | **Yinelemeleri ayıkla:** "largely explained by robustness level / -0.021" ve "target-correct, log scale, CNN panel, CIFAR-10, 8/255" kalıplarının 4–6 kez tekrarlanması azaltılır; Sınırlılıklar 697 sözcükten ~400 sözcüğe, tematik gruplanmış biçimde indirilir | ~450–550 sözcük (~0,7 sayfa) | **Yok; okunabilirlik belirgin biçimde artar.** |

**Toplam tasarruf:** Yaklaşık **2.600–2.800 sözcük**, **4–5 şekil** ve **5–6 tablo** → **~8–9 sayfa kazanç**.

### Kesinlikle Çıkarılmaması Gereken İçerik

- **Önerme 1 ve ayrıştırma tanımları** (`03_methodology.tex:123-182`, Şekil 3): Makalenin kuramsal omurgası.
- **2×2 tasarım ve sonuçları** (Şekil 2, Tablo 4, Tablo 5, Şekil 8): Çalışmanın nedensel müdahalesi.
- **CIFAR-10 ve CIFAR-100 panel sınamaları** (Tablo 3, Şekil 7): Hem desteklenen simetrik payı hem çürütülen CIFAR-100 yön eşdeğerliğini gösterir.
- **Ölçek, protokol ve panel duyarlılıkları** (Bölüm IV-H, Şekil 11) ile **İkinci Ek'in özeti ve Blok G** (Tablo 8, Şekil 12): Makalenin kendi iddiasını dürüstçe sınırlandıran vazgeçilmez kanıtlar.
- **Girdi-gradyan hizalanması** (Bölüm IV-G, Tablo 7, Şekil 10): Simetrik terimin saldırısız bağımsız karşılığını gösteren üç veri kümeli en güçlü tutarlı bulgu.
- **Koşullandırma protokolü katmanı ve Önerme 2** (Bölüm III-G, IV-J, Şekil 13–14): Literatürdeki ölçüm karmaşasını açıklayan yüksek etkili katkı.
- **Ön kayıt özeti ve sapmaların dürüst beyanı** (kısaltılmış biçimiyle Bölüm III-J).

### Önerilen Hedef Sayfa Sayısı ve Gerekçesi

**Hedef: 17–19 sayfa** (kaynakça ve biyografiler dahil; ~10–11 şekil, ~8 tablo; ek ayrıntılar IEEE Access'in desteklediği çevrimiçi Supplementary Material PDF'inde).  
**Gerekçe:** (i) IEEE Access'in 20 sayfa altı önerisini rahatlıkla karşılar ve mevcut s. 27'deki 5 satırlık biyografi taşmasını tamamen ortadan kaldırır; (ii) üç aşamalı ön kayıtlı bir ampirik-yöntemsel çalışma için 17–19 sayfa, bilimsel derinlikten ve çürütülen sonuçların raporlanmasından ödün vermeden hakem ve okur yorgunluğunu önleyen ideal dengedir.

---

## 4. Şekiller ve Tablolar Denetimi

Makalenin 16 PNG şekli (`paper/figures_v3/`) yüksek çözünürlükte incelenmiş ve 14 tablo ile çapraz karşılaştırılmıştır. Genel görsel tasarım, tipografi, renk seçimi ve etiket okunurluğu **yüksek yayın kalitesindedir** (ilk PDF metin çıkarma katmanında eksik görünen Şekil 3'teki $\bar\tau$ ve eksi işaretleri gerçek PNG/PDF görüntüsünde sorunsuz basılmaktadır). Bununla birlikte aşağıdaki somut sorunlar ve yinelemeler tespit edilmiştir:

1. **Şiddet:** `major`  
   **Yer:** `paper/figures_v3/fig12_estimates_forest.png` (PDF Şekil 11, s. 17) ve `04_experiments.tex:441`.  
   **Kanıt:** Üst sıradaki `H1, A(σ, scr)` ve `H2, I(σ)` panellerinde ilk satır (`ε 8/255, PGD-10 (main)`) ile alt dört satır (`ε 4/255`, `16/255`, `PGD-50`, `last checkpoint`) aynı bej renkli `registered region` gölgesini ($\le -0{,}20$ ve $\ge +0{,}10$) kullanmaktadır. Oysa ana ön kayıtta (`ON_KAYIT_2026-10-29.md` §5, `03_methodology.tex:272`) $-0{,}20$ ve $+0{,}10$ karar bölgesi değil yalnızca *öngörülen büyüklük*tür ("predicted sizes are reported without being criteria"); karar bölgesi yalnızca İkinci Ek bloklarında (alt 4 satır) geçerlidir. Aynı renk ve etiket iki farklı istatistiksel kavramı birleştirmektedir.  
   **Öneri:** İlk satırda bej gölge yalnızca öngörülen büyüklük işaretiyle (ör. gri veya açık elmas/çizgi) ayrılmalı ya da altyazı/gösterge bu ayrımı açıkça belirtmelidir.

2. **Şiddet:** `minor`  
   **Yer:** `paper/figures_v3/fig10_attack_side.png` (PDF Şekil 9, s. 14) ve `04_experiments.tex:289-302`.  
   **Kanıt:** `R32 1001`, `1002`, `1003` ve `R224-scr 1202` satırlarında PGD-10 (`|`), momentum PGD (`×`) ve seçilen saldırı halkası (`○`) tamamen üst üste binmektedir. Metin *"Momentum PGD was chosen for all three ViT sources and one of the three ResNet sources"* demesine karşın şekle bakarak R32 tohumlarından hangisinde momentum PGD'nin seçildiğini görmek görsel olarak olanaksızdır.  
   **Öneri:** Seçilen saldırıyı üst üste halka yerine ya yatay fark paneliyle ($L_{\text{attack}} - L_{\text{PGD}}$) ya da satır sonu metin etiketiyle (örn. `PGD`, `MI`) göstermek çok daha okunaklı olacaktır.

3. **Şiddet:** `minor`  
   **Yer:** `paper/figures_v3/fig5_registry_map.png` (PDF Şekil 5, s. 9).  
   **Kanıt:** (a) Alt kısımdaki `ImageNetV2 (descriptive)` satırlarında (`IN pairs`, `Liu pair`) sağda `no rule` yazmasına karşın eksen üzerinde bej `equivalence band` çubuğu çizilmiştir — oysa ImageNetV2 için kayıtlı bir eşdeğerlik bandı yoktur. (b) `predicted` sütununda `K-a`, `K-c`, `H1`, `H2`, `retention`, `IN pairs`, `Liu pair` eşitsizlik işareti ($\ge$, $\le$) taşırken `H10` ve `H10k` satırlarında yalnızca `0.5` ve `0.3` yazılıdır (`≥ 0.5`, `≥ 0.3` yerine).  
   **Öneri:** ImageNetV2 satırlarından `equivalence band` gölgesi kaldırılmalı ve `H10`/`H10k` satırlarına `≥` eklenmelidir.

4. **Şiddet:** `minor`  
   **Yer:** `paper/figures_v3/fig1_study_overview.png` (PDF Şekil 1, s. 4).  
   **Kanıt:** (a) Panel (a) ve (c) yalnızca Ekim'deki 20 modeli (`V-scr`, `V-IN`, `R224-scr`, `R224-IN`, `R32`; `C10 20`) gösterirken Panel (d) 8 Kasım İkinci Ek'ini (`A, B, C1, C2, D, G, B1-09, B1-18`) içermekte; ikinci ekte eğitilen 3 yeni hücre (`V-scr+`, `V-IN21k`, `R224-SWSL`) ve 28 modelli matris Panel (a)/(c)'de görünmemektedir. (b) Panel (b)'nin üst köşesinde `one sheet per CNN` yazmasına karşın ImageNetV2 kutusu tek bir düz kare (`2,000 images`) olarak çizilmiştir (6 CNN yaprağı değil).  
   **Öneri:** Şekil 1 ya tamamen kaldırılmalı (bkz. Soru 3) ya da paneller arası kapsam tutarlılığı (20 vs 28 model, `one sheet per CNN` etiketi) düzeltilmelidir.

5. **Şiddet:** `minor`  
   **Yer:** `paper/figures_v3/fig4_panel_members.png` (PDF Şekil 4, s. 8).  
   **Kanıt:** `panel CNN` (orta gri kare) ile `secondary CNN` (açık gri kare — C100'de `Hendrycks2019Using`) arasındaki ton farkı çok düşüktür; siyah-beyaz baskıda veya hızlı bakışta ayırt edilmesi zordur.  
   **Öneri:** İkincil CNN için açık/içi boş kare veya farklı bir simge kullanılmalıdır.

6. **Şiddet:** `minor`  
   **Yer:** `paper/figures_v3/addendum_sigma_omega.png` (PDF Şekil 12(b), s. 18) ve `04_experiments.tex:506`.  
   **Kanıt:** Panel (b)'deki dar 90% hata çubukları yalnızca görüntü-bootstrap aralıklarıdır (koşu varyansı yok); örneğin `V-IN − R224-IN` için bu çubuk sıfırdan çok uzak görünürken aynı farkın koşu düzeyi Welch 90% aralığı `[-0.318, +0.109]` ile sıfırı kesmektedir (Tablo 13). Altyazı "90% image-bootstrap intervals" dese de şeklin kendi göstergesinde yalnızca `90% interval` yazmaktadır.  
   **Öneri:** Şekil 12(b) içindeki göstergeye `90% image-bootstrap CI (no run variance)` yazılmalıdır.

7. **Şiddet:** `minor`  
   **Yer:** `paper/figures_v3/fig12_estimates_forest.png` (PDF Şekil 11, sol alt panel, s. 17) ve `paper/figures_v3/fig14_protocol_sets.png` (PDF Şekil 13, SVHN paneli, s. 20).  
   **Kanıt:** Şekil 11 sol alt panelde `ε 16/255` satırının `[0.146, 0.154]` aralık metni `-0.1` ile `+0.1` bandının üzerine yerleştirilmiştir, oysa veri noktası sağda `+0.150`'dedir; ilk bakışta aralık konumu kafa karıştırabilir. Şekil 13'te SVHN panelinin yatay ekseninde yalnızca `0` ve `5` çizgileri olup negatif değerler (`-1.16`, `-0.85`) sıfırın solunda işaretsiz boşlukta kalmaktadır.  
   **Öneri:** Şekil 11'de aralık etiketi noktanın yanına veya sağ sütuna taşınmalı; Şekil 13 SVHN eksenine `-2` (veya `-1`) işaret çizgisi eklenmelidir.

8. **Şiddet:** `minor`  
   **Yer:** Tablo–Şekil yinelenmeleri (`Tablo 3` vs `Şekil 6`; `Tablo 4–5` vs `Şekil 8`; `Tablo 11` vs `Şekil 9`; `Tablo 7` vs `Şekil 10`; `Tablo 5/9/3/6` vs `Şekil 11`; `Tablo 8` vs `Şekil 12`; `Tablo 1` vs `Şekil 15`; `Tablo 6` vs `Şekil 4`).  
   **Kanıt:** Aynı nicelikler hem tam tabloda hem tam-genişlik şekilde yinelenmektedir. Özellikle Tablo 11 (5 değer) hem Bölüm IV-E metninde hem Şekil 9'da zaten verilmiş olup ayrıca Ek A'nın ortasına konmuştur (`07_appendix.tex:87`). Tablo 4'te `V-scr` satırlarında masking sütunları `--` olarak boştur (tam-test AA Tablo 1'de olduğu hâlde dipnotla bağlanmamıştır). Tablo 5'te Welch **95%** CI verilirken Tablo 13'te Welch **90%** CI verilmesi karşılaştırmayı hafifçe zorlaştırmaktadır.  
   **Öneri:** Tablo 11 çıkarılmalı; Tablo 4 dipnotuna `V-scr` tam-test AA farkının Tablo 1'de (`3.55` puan) yer aldığı eklenmeli; Şekil 1 ve Şekil 4 (veya Ek A–D tabloları) Soru 3'teki gibi sadeleştirilmelidir.

---

## 5. Kaynakça Denetimi

`references.bib` dosyasında **91** girdi bulunmakta olup tümü metinde en az bir kez atıf almıştır (0 kullanılmayan, 0 eksik anahtar; Python betiğiyle doğrulandı).

### A. Atıf–Bağlam Uyumu ve Künye Doğrulaması

- Bildiğim temel kaynaklar ([1]–[9], [11]–[24], [28]–[31], [33]–[37], [42]–[52], [58]–[87], [90]–[91]) ile web aramasıyla başlığından doğruladığım yeni 2023–2026 kaynakları (`hwang2024similarity` [40], `awad2025defense` [32], `aldahdooh2026adversarial` [10], `klause2025exploring` [89], `west2026adversarial` [88], `li2023efficacy` [39], `hofman2023preregistration` [85]) gerçektir ve metindeki kullanım bağlamlarıyla genel olarak tutarlıdır.
- **Şiddet:** `minor`  
  **Yer:** `02_related_work.tex:32` (PDF s. 3) ve `04_experiments.tex:512` (`references.bib:927`, `west2026adversarial` [88]).  
  **Kanıt:** Bölüm II-B'deki yenilik taraması *"from 2017 to October 2026"* olarak tarihlenirken, Bölüm IV-I'de Aralık 2026 tarihli `arXiv:2612.15845` ([88], West ve ark., 2026) atıf almaktadır. Her ne kadar [88] CKA-transfer ilişkisini inceleyip $w$-$\bar\tau$-$r$ ayrıştırması önermese de tarama bitiş tarihi ile atıf tarihi arasında 2 aylık takvim uyumsuzluğu oluşmaktadır.  
  **Öneri:** Literatür tarama aralığı Aralık 2026'ya güncellenmeli ya da [88]'in ikinci ek/revizyon sırasında eklendiği tutarlı biçimde belirtilmelidir.
- **Şiddet:** `minor`  
  **Yer:** `04_experiments.tex:512` (PDF s. 16) — `klause2025exploring` [89] atfı.  
  **Kanıt:** Metin [89] için *"among standard CNNs no attack shows a consistent correlation across models"* demektedir. Klause ve Bunzel'in (TrustCom 2025) çalışması CKA tabanlı benzerliğin mimari karmaşıklığa göre değiştiğini ve transfer başarısını karar ağacı regresörüyle öngörmeye çalıştığını raporlamakta; "no attack shows a consistent correlation across models" ifadesinin makalenin özgün metninde tam bu sertlikte geçip geçmediği tam metne erişilemediği için doğrulanmalıdır ("Emin olmadıklarım" listesine eklendi).  
  **Öneri:** [89]'un tam metnindeki bulgu ifadesi bir kez daha kontrol edilmelidir.
- **Şiddet:** `minor`  
  **Yer:** `05_discussion.tex:60` (PDF s. 22).  
  **Kanıt:** *"Attacks with input diversity or the self-ensemble of Naseer et al. [11] were not run"* cümlesinde "input diversity" (DI-FGSM) anıldığı hâlde özgün kaynağı (Xie ve ark., CVPR 2019) atıflanmamıştır.  
  **Öneri:** Xie ve ark. (2019) atfı eklenmelidir.
- **Şiddet:** `minor`  
  **Yer:** `references.bib:12` (`sahin2026behavioral` [16]).  
  **Kanıt:** "Proc. ATEEC 2026, 2026, preliminary version of the present study; submitted." Henüz kabul edilmemiş/yayımlanmamış bir konferans bildirisine `Proc.` biçiminde atıf yapılması IEEE Access üretiminde "submitted for publication" (proceedings adından önce) biçimine dönüştürülmesini gerektirir; ayrıca hakemlerin örtüşmeyi değerlendirebilmesi için ön sürümün gönderim ekine konulması gerekir.

### B. Eksik Kalan İlgili Çalışmalar

Aşağıdaki beş çalışma, makalenin tam çekirdeğiyle (transfer altuzayı, sağlam/sağlam olmayan özellikler, mimariye bağlı transfer asimetrisi, giriş çeşitliliği saldırıları, ViT sağlamlığı) doğrudan ilgili olup mevcut kaynakçada yer almamaktadır (hepsi başlık ve yılıyla doğrulanmıştır):

1. F. Tramèr, N. Papernot, I. Goodfellow, D. Boneh, and P. McDaniel, **"The Space of Transferable Adversarial Examples"**, arXiv:1704.03453, **2017** — Çekişmeli altuzayların örtüşmesini ve bunun transfer edilebilirliği nasıl belirlediğini kuramsal/ampirik olarak gösteren temel çalışma; bu makaledeki simetrik benzerlik ($\log\bar\tau$) ve gradyan kosinüsü ($c_{ij}$) yorumuyla doğrudan ilişkili.
2. A. Ilyas, S. Santurkar, D. Tsipras, L. Engstrom, B. Tran, and A. Madry, **"Adversarial Examples Are Not Bugs, They Are Features"**, *NeurIPS*, **2019** — Transferin paylaşılan sağlam-olmayan/sağlam özelliklerden doğduğunu kuran temel çalışma; sağlam modellerin neden birbirine daha benzer ($\sigma$) olduğu tartışmasında eksik.
3. D. Wu, Y. Wang, S.-T. Xia, J. Bailey, and X. Ma, **"Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets"**, *ICLR*, **2020** — ResNet'lerin neden güçlü transfer kaynağı olduğunu mimari (atlama bağlantısı) düzeyinde inceleyen klasik çalışma; ResNet-18 vs ViT-Tiny karşılaştırmasında doğrudan ilgili.
4. C. Xie, Z. Zhang, Y. Zhou, S. Bai, J. Wang, Z. Ren, and A. L. Yuille, **"Improving Transferability of Adversarial Examples with Input Diversity"**, *CVPR*, **2019** — Metinde (`05_discussion.tex:60`) adı geçen "input diversity" saldırısının eksik kaynağı.
5. S. Paul and P.-Y. Chen, **"Vision Transformers are Robust Learners"**, *AAAI*, **2022** — Bölüm II-A'da CNN vs ViT sağlamlık literatürü ([6]–[9], [20]–[21]) özetlenirken sık anılan temel referanslardan biri.

### C. Gereksiz Atıflar

**Bulgu:** Doğrudan gereksiz/alakasız bir atıf tespit edilmedi; ancak Ek A (Tablo 10) çıkarılırsa `hurley2009comparing` [91] (seyreklik ölçüleri) de doğal olarak kaynakçadan düşecektir.

---

## 6. Yazım, Üslup ve Makine Yazımı İzleri

Genel olarak İngilizce dilbilgisi hatasız, terim tutarlılığı yüksek ve akademik açıdan ciddidir. Ancak anlatımda dergi makalesinden ziyade **iç araştırma günlüğü + büyük dil modeli (LLM) destekli yoğun özetleme** izlenimi veren belirgin kalıplar vardır:

1. **Şiddet:** `major`  
   **Yer:** `03_methodology.tex:299-314` (PDF s. 8–10), `04_experiments.tex:451,542` (PDF s. 16, 18), `04z_computational.tex:15-17` (PDF s. 19), `07_appendix.tex:140` (PDF s. 24).  
   **Kanıt:** Makale gövdesinde tam dört kez *"an internal review"* ifadesi geçmektedir (`03_methodology.tex:299,306`, `04_experiments.tex:451`, `07_appendix.tex:140`). Ayrıca *"During the CIFAR-100 matrix a launch script printed one source's log lines to the screen"* (`03_methodology.tex:302`), *"An interruption of the machine counted against the time limit... The training script computed the remaining time before it waited for GPU memory"* (`03_methodology.tex:310`), *"while another project used the card"* (`04z_computational.tex:15`) ve commit/SHA-256 karmaları (`e32f2ce`, `7325419`, `a65507f`, `4bce2c983ace...`) bir hakemli dergi makalesinin ana akışında değil, ek teknik raporda yer alması gereken laboratuvar günlüğü dilidir.  
   **Öneri:** "an internal review" ifadeleri bilimsel gerekçeyle değiştirilmeli (örn. *"To test whether the initial conclusions are confounded by..."*); operasyonel donanım/betik aksaklıkları 1–2 cümlelik özetle ana metinde bırakılıp ayrıntılar Ek Malzeme'ye aktarılmalıdır.

2. **Şiddet:** `minor`  
   **Yer:** `main.tex:138`, `01_introduction.tex:27-39`, `03_methodology.tex:146`, `04_experiments.tex:110,512`, `05_discussion.tex:19-22`, `06_conclusion.tex:12-14`.  
   **Kanıt:** Kalıp ve cümle yinelemeleri göze çarpmaktadır:
   - *"is an accounting identity; its content lies in the values its terms take"* (`01_introduction.tex:27`, `03_methodology.tex:146`, ayrıca `cover_letter.tex:74`).
   - *"largely explained by (the) robustness level"* gövde ve özette 6 kez (`main.tex:138`, `01_introduction.tex:30`, `04_experiments.tex:110,488,512`, `05_discussion.tex:19`, `06_conclusion.tex:12`).
   - *"under the target-correct protocol, on the log scale, against a CNN panel and on CIFAR-10 at $\epsilon = 8/255$"* neredeyse kelimesi kelimesine 4 kez (`01_introduction.tex:39`, `05_discussion.tex:19`, `06_conclusion.tex:12`, ayrıca Özet'te).
   - *"associated with ... and not a mechanism"* (`04_experiments.tex:372`, `06_conclusion.tex:14`, `cover_letter.tex:74`).  
   Bu mekanik tekrarlar, her bölüme aynı sınırlama kalıbının sonradan yamalanmış olduğu izlenimini (LLM revizyon izi) güçlendirmektedir.  
   **Öneri:** Her bölüm kendi rolüne uygun ifade kullanmalı (Giriş öngörüyü/kapsamı, Deneyler ölçümü, Tartışma yorumu, Sonuç sentezi); birebir aynı formül cümleler ayıklanmalıdır.

3. **Şiddet:** `minor`  
   **Yer:** `03_methodology.tex:302` (110+ sözcüklük noktalı virgül zinciri), `05_discussion.tex:57-64` (Sınırlılıklar: 697 sözcüklük üç yoğun duvar paragrafı), `04_experiments.tex:515` (keşifsel Blok G paragrafı).  
   **Kanıt:** Çok uzun, bol ara cümleli ve parantezli cümleler okuma akışını ağırlaştırmaktadır; özellikle Sınırlılıklar alt bölümü alt başlık veya tematik ayırım olmadan 15'ten fazla kısıtı art arda sıralamaktadır.  
   **Öneri:** Sınırlılıklar 3–4 kısa, tematik paragrafa (Model ölçeği ve eğitim tarifi; İstatistiksel güç ve karışma; Ölçek, protokol ve panel bağımlılığı; Dış veri ve saldırı kapsamı) bölünüp sıkıştırılmalıdır.

---

## 7. Diğer Hatalar, Tutarsızlıklar ve Riskler

1. **Şiddet:** `major`  
   **Yer:** `paper/submission/cover_letter.tex:78` vs `paper/manuscript/main.pdf` (27 sayfa).  
   **Kanıt:** Kapak mektubu *"The manuscript is 26 pages long, and its main text ends on page 22"* demektedir; oysa derlenmiş `paper/manuscript/main.pdf` **27 sayfadır** (`main.pdf` s. 27 yalnızca 5 satırlık biyografi taşması içerir). Gönderim öncesinde editör kontrolünde hemen göze çarpacak bir tutarsızlıktır.  
   **Öneri:** Makale zaten kısaltıldığında bu sorun ortadan kalkacaktır; mevcut sürüm gönderilse bile sayfa sayısı düzeltilmeli ve s. 27'deki 5 satırlık taşma giderilmelidir.

2. **Şiddet:** `major`  
   **Yer:** `paper/manuscript/sections/07_appendix.tex:87-106` (Tablo 11) ve `07_appendix.tex:140-167` (Tablo 12); karşılaştırma `04_experiments.tex:70,289` (PDF s. 10, 13, 23–24).  
   **Kanıt:** (a) Tablo 11 (`tab:attack_side`, saldırı tarafı sınaması) yalnızca Bölüm IV-E'de (`04_experiments.tex:289`) atıf almasına karşın fiziksel olarak Ek A'nın ("Behavioral Measurements of the Pair") içine, Şekil 16'nın hemen altına yerleştirilmiştir; Ek A metni Tablo 11'den hiç söz etmez. (b) Tablo 12 (`tab:external_pool`, kayıt öncesi 8 modelli havuz) Bölüm IV-B'de *"Appendix D"* diye atıf almasına karşın Ek D'nin metni (`07_appendix.tex:140`) yalnızca Tablo 13 ve 14'ü tanıtmaktadır (*"The re-analyses of Tables 13 and 14..."*), Tablo 12'den hiç söz etmez.  
   **Öneri:** Tablo 11 ya çıkarılmalı (bkz. Soru 3–4) ya da Bölüm IV-E'ye taşınmalı; Tablo 12 Ek D'de kalacaksa Ek D metninde açıkça tanıtılmalıdır.

3. **Şiddet:** `minor`  
   **Yer:** Tablo ve şekil ilk atıf sıralaması (`03_methodology.tex:219,268`, `04_experiments.tex:70,192,289`).  
   **Kanıt:** IEEE Access düzeninde şekil ve tabloların ilk atıf sırasıyla numaralanması beklenir. Mevcut metinde Şekil 13 (`fig:protocol_sets`) Şekil 5'ten önce (s. 7'de), Tablo 8 (`tab:addendum_blocks`) Tablo 3–7'den önce (s. 8'de), Tablo 12 (`tab:external_pool`) Tablo 3'ten önce (s. 10'da), Tablo 13 (`tab:simple_effects`) Tablo 6–11'den önce (s. 11'de) ilk kez anılmaktadır.  
   **Öneri:** Ek tabloları Ek Malzeme'ye taşındığında ve öne atıflar yerine bölüm atfı kullanıldığında numaralama sırası kendiliğinden düzelecektir.

4. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/main.tex:138` (Özet, PDF s. 1).  
   **Kanıt:** Özet boşlukla ayrılmış tam **250** sözcüktür (tireli sözcükler ayrı sayıldığında 274). IEEE Access gönderim portalının otomatik sözcük sayacı tireli terimleri (`architecture-by-initialization`, `ResNet-family`, `target-correct`, `ViT-Tiny`, `ResNet-18`, `scratch-trained`, `224-pixel`, `ViT-ResNet`, `ImageNet-1k`, `pre-training`, `both-correct`, `same-recipe`, `input-gradient`) ayrı sayarsa 250 sözcük sınırını aşma riski taşır.  
   **Öneri:** Özet ~215–225 sözcüğe indirilerek güvenli pay bırakılmalıdır.

5. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/04z_computational.tex:17` (PDF s. 19) ve `results/q1_research/ONKAYIT_SAPMALAR.md:119`.  
   **Kanıt:** 3 Aralık 2026 ofis makinesi tekrarı için `PyTorch 2.14.1, torchvision 0.29.1 and timm 1.0.30` yazılmıştır (`ONKAYIT_SAPMALAR.md:119`'da `PyTorch 2.14.1+cu130`). Bu sürümler Aralık 2026 ortamında fiilen kullanılmış olabilir; ancak 2025 başındaki PyTorch 2.6.0'dan Aralık 2026'ya sekiz minor sürüm atlanması alışılmadık görünmektedir ve bir hakemin dikkatini çekebilir.  
   **Öneri:** Sürüm dizgesi (`torch.__version__`, `torchvision.__version__`) ofis makinesinin gerçek günlüğünden yeniden doğrulanmalıdır (ve bu ayrıntı Ek Malzeme'ye taşınmalıdır).

6. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/main.tex:189` (Acknowledgment, PDF s. 25), `paper/submission/cover_letter.tex:82`, `paper/submission/declarations.txt:128`.  
   **Kanıt:** Üç belgede de Claude (Anthropic) kullanımı açıkça ve IEEE üretken yapay zekâ politikasına uygun biçimde beyan edilmiştir; ancak bazı IEEE Access hakemleri "assisted with drafting and revising the manuscript text in all sections, and with implementing the analysis and verification scripts" ifadesini okurken kod doğrulamasının nasıl yapıldığını görmek isteyecektir.  
   **Öneri:** Mevcut beyan dürüst ve şeffaftır, korunmalıdır; ancak İkinci Ek betiklerinin de kamuya açılması bu beyana duyulan güveni somut olarak pekiştirecektir.

7. **Şiddet:** `minor`  
   **Yer:** `paper/submission/highlights.txt:43-55`.  
   **Kanıt:** `highlights.txt` sonundaki `Source notes (internal; not part of the portal text)` bloğu dosyanın gönderim portalına doğrudan kopyalanması hâlinde iç notların sızması riskini taşır (her ne kadar başlık uyarsa da). Ayrıca `highlights.txt` içindeki 5 madde toplamda oldukça uzundur (~300 sözcük); bazı portallarda madde başına karakter sınırı bulunur.  
   **Öneri:** Gönderim anında iç kaynak notları ayrı bir dosyaya alınmalı ve highlights maddeleri gerekirse portal sınırına göre kısaltılmalıdır.

---

## Emin Olmadıklarım

1. **V-scr+ (Blok B) deneyinin tamamlanmış hâlinin ne sonuç vereceği:** Her iki V-scr+ tohumunun çekişmeli eğitimi zaman sınırında kesildiği (epok 2 ve 31/34) ve 3 Aralık tekrarında temiz doğruluk eşiği ($88{,}00$) geçilemediği için, kesintisiz ve tam yakınsamış bir sıfırdan ViT-Tiny'nin R224-scr ile temiz doğruluk ve $w$ bakımından eşleşip eşleşemeyeceğini ve eşleşirse $\sigma$ farkının kalıp kalmayacağını mevcut kanıtlardan bilemiyorum.
2. **Klause ve Bunzel [89] (TrustCom 2025) tam metin ifadesi:** Web araması bu makalenin varlığını ve CKA ile transfer başarısı arasındaki ilişkiyi incelediğini doğruladı; ancak makalenin tam metnine erişemediğim için `04_experiments.tex:512`'deki *"among standard CNNs no attack shows a consistent correlation across models"* cümlesinin özgün makalenin bulgularını tam doğrulukla yansıtıp yansıtmadığından emin değilim.
3. **`PyTorch 2.14.1+cu130` ve `torchvision 0.29.1` sürümleri:** `results/q1_research/ONKAYIT_SAPMALAR.md:119` bu sürümleri 03.12.2026 ofis makinesi ortamı olarak kaydediyor; gerçek çalışma ortamını görmediğim için bu sürüm numaralarının doğru kayıt mı yoksa bir yazım hatası mı olduğundan emin değilim.
4. **ATEEC 2026 ön sürümüyle [16] tam metin örtüşmesi:** `sahin2026behavioral` [16] inceleme malzemesi listesinde olmadığı için Giriş'te (`01_introduction.tex:41`) ve kapak mektubunda beyan edilen örtüşme sınırının (ör. Ek A metni ve tablolarının ne kadarının o bildiride aynen yer aldığı, IEEE'nin yeniden kullanım/self-plagiarism eşiğine girip girmediği) doğrudan doğrulanması mümkün olmadı.
5. **TGR uyarlamasının etkisi:** Tek bir $\gamma = 0{,}5$ katsayılı TGR uyarlamasının standart (temiz eğitimli) bir ViT üzerinde özgün makaledeki [34] transfer artışını verip vermediği test edilmediği için, Bölüm IV-E'deki TGR başarısızlığının ne kadarının adversarially trained ViT'lerden, ne kadarının uyarlama farkından kaynaklandığından emin değilim.
