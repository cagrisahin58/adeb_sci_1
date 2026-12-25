# MAKALE2 — Bağımsız dış denetim, ikinci aşama (kısa ad: minimax-m4)

Tarih: 2026-12-25. Malzeme: `paper/manuscript/main.pdf` (26 sayfa), `main.tex` ve `sections/*.tex`, `results/C1_REFERANS_FOYU.md`, dört ön kayıt belgesi, iki sapma kaydı, 16 şekil, gönderim malzemeleri, karar listesi ve kendi birinci aşama yanıtım. Denetim yalnızca raporlamadır; hiçbir dosya düzeltilmedi. Çalışma notlarım `raporlar/konsey_dis_2026-12-25/calisma/minimax-m4/` altındadır. Öteki modellerin yanıtları, çalışma klasörleri, günlükler, derlemeler ve iç denetim raporları açılmadı; git geçmişine bakılmadı.

## Hüküm

Kararım küçük revizyon (kabul eğilimli); ilk hükmüm ikinci adımda değişmedi, yalnız gerekçeleri netleşti. Revizyon, birinci aşamadaki başlıca sunum sorunlarını kapattı: makale 32 sayfadan 26 sayfaya, 19 şekilden 16'ya, 15 tablodan 14'e indi; özet, giriş ve sonuç artık G bloğunun hükmünü taşıyor; her-ikisi-doğru protokolündeki iki terimli pay hatası üç terimli ayrışımla düzeltildi. İzlediğim on üç sayının (dördü föyün M17 bölümünden) hepsi kaynak yorumundan föye kadar tutuyor; 92 kaynağın hepsine atıf yapılıyor ve doğruladığım dört atıf iddiası yerinde. Kalan maddeler küçük: Tablo 10'un "ViT (native)" sütununun seçim kuralı açıklanmamış, Ek C'deki kayıtlı öngörülerin kayıt belgesi adlandırılmamış, standart WideResNet için iki farklı p değeri (0,933 ve 0,877) ayrıştırılmamış. Gönderime engel gördüğüm bir madde yok; ikinci ekin (G bloğu dahil) açık depoda olmaması hakem sürecinde sorulacak en olası konudur.

## İlk hükmümden ne değişti

İlk hükmümü yalnız PDF'i ve 16 şekli okuduktan sonra `calisma/minimax-m4/03_ilk_hukum_2026-12-25.md` dosyasına yazdım: küçük revizyon. İkinci adımda karar değişmedi. Değişenler:

1. İlk okumada kuşkulandığım dört madde doğrulandı ve kapandı: Şekil 4'ün C100 sütununda 8 CNN işareti yok, 7 + 2 doğru (`fig4_panel_members.kanit.json` rol listesi: C100 birincil üyeler Addepalli, Rade, Rice, Sehwag2021Proxy, Pang, Wang, Jia; Wong2020Fast C100'de yok); özet 248 sözcük (boşluğa göre sayım, `calisma/minimax-m4/sayim.py`); dizin terimi sayısı 7, derginin 3-10 sınırı içinde (IEEE Access kılavuzu, madde 12); [88], [10], [89] ve [53] kaynakları web'de doğrulandı.
2. Buna karşılık üç yeni küçük bulgu çıktı: Tablo 10'un native sütunu (N1), Ek C'nin kayıt belgesi (N2), standart WRN için iki p değeri (N3).
3. Birinci aşamadaki Z2 ve Z5 kapandı; Z1, Z3, Z4, Z6, Z8 kısmen kapandı; Z7, Z9, Z10, Z11 açık kaldı.

## Oy tablosu

| Karar | Oy | Neden (tek cümle) | Kanıt |
|---|---|---|---|
| T1 Uzunluk | TEYİT | 26 sayfa, 16 şekil, 14 tablo ve ana metin 22. sayfada bitiyor; kapak mektubundaki gerekçe derginin kılavuz maddesiyle birebir örtüşüyor. | PDF s. 1-26; `cover_letter.tex` uzunluk paragrafı; IEEE Access kılavuzu madde 17 |
| T2 Her-ikisi-doğru payı | TEYİT | Eski 0,577 ve 0,495 payları metinden çıkmış, yerine üç terimli ayrışımın 0,812 ve 0,725 payları gelmiş; aritmetik de tutuyor. | `04_experiments.tex:428-429`; föy 3240, 3241, 3244 |
| T3 G bloğu adlandırma | ÇEKİNCE (başlık kalemi) | "Residual difference" adlandırması, kapsam cümlesi ve keşifsel okumalar yerinde; ancak başlık değişmediği için Z1'in başlık kısmı açık kalıyor. | `main.tex:138`; `01_introduction.tex:30`; `04_experiments.tex:512, 543`; `05_discussion.tex:19, 21`; `06_conclusion.tex:12` |
| T4 Olumsuz sonuçlar | TEYİT | A'nın negatif σ_T farkı, B'nin betimsel durumu, 3 Aralık tekrarının eşik altında kalması ve ε = 16/255'teki +0,150 değeri metinde ve tabloda görünür. | Tablo 8 (s. 17), Tablo 9 (s. 18); `04_experiments.tex:548, 552, 562` |
| T5 Kayıtlı çözümleme sayımı | TEYİT | Altı sonradan hesaplanan ve sekiz hesaplanmayan çözümleme adlarıyla sayılmış, toplam verilmemiş; sayılar sapma kaydıyla uyuşuyor. | `03_methodology.tex:299, 313`; Şekil 5 (s. 9); `results/q1_research/ONKAYIT_SAPMALAR.md` 31.10 kaydı m. 4 |
| T6 Özet | TEYİT | Özet 248 sözcük, kapsam cümlesi var, A bloğunun negatif sonucu özette yok ama gövdede, Tartışma'da ve kapak mektubunda var. | `main.tex:138`; `sayim.py`; `05_discussion.tex:21`; kapak mektubu |
| T7 Kaynakça | ÇEKİNCE (Holm 1979 kalemi) | 92 girdinin hepsine atıf yapılıyor ve doğruladığım atıf iddiaları yerinde; ancak Holm (1979) hâlâ atıfsız ve gerekçesi zayıf. | `references.bib` (92 girdi), `sayim.py`; `02_related_work.tex:41`; `05_discussion.tex:37`; `04_experiments.tex:512` |
| T8 Süreç anlatımı | TEYİT | Gövdede süreç sözü kalmamış; kayıt karmaları yöntem ve veri erişimi bölümlerinde duruyor. | `sayim.py` (internal review/audit/council/reviewer eşleşmesi yok); `03_methodology.tex:299`; `main.tex:181` |
| T9 Şekil ve tablo birleştirmeleri | TEYİT | 16 şekil ve 14 tablo basılı sırayla numaralanmış; Şekil 1'de ayrışım paneli yok, Şekil 6'nın G sınırı notu ve Tablo 10'un birleşmesi yerinde. | PDF s. 4, 9, 12, 17, 20, 22-24; `04_experiments.tex:70, 289`; `07_appendix.tex:73, 140` |
| T10 Açık depo | ÇEKİNCE (depo föyü kalemi) | Depo erişilebilir ve ikinci ekin dışarıda olduğu üç yerde yazılı; ancak depodaki föy 7 Kasım sürümü olduğu için README'deki "her sayı bu dosyadan" ifadesi güncel değil. | `main.tex:181`; `declarations.txt` m. 2; kapak mektubu; github.com/cagrisahin58/cnn-vit-robustness-protocols |
| T11 Değişmeyen beyanlar | ÇEKİNCE (yapay zekâ beyanı ile CRediT kalemi) | ATEEC kaydı, yapay zekâ beyanı ve CRediT değişmemiş; ancak beyandaki "taslak ve revizyon" ile CRediT'teki "Writing – original draft" ve "Software" örtüşmesi açıklanmamış. | `01_introduction.tex:41`; `references.bib` sahin2026behavioral; `main.tex:189`; `declarations.txt` m. 4, 8, 9 |
| T12 Küçük düzeltmeler | TEYİT | Altı maddenin hepsi metinde: TGR'nin uyarlanmışlığı, ImageNetV2 normalizasyonu, tarama tarihi, G bloğu aralık türü, üç davranışsal okuma, SVHN tarifi. | `03_methodology.tex:64, 86, 201`; `02_related_work.tex:41`; `05_discussion.tex:19, 60`; `01_introduction.tex:39` |
| T13 Koşular arası değişkenlik | TEYİT | Tablo 8 notu iki aralık türünü ayırıyor, koşular üzerinden keşifsel t aralıkları verilmiş, H2'nin Welch p değeri havuzlanmış değerin yanında. | `04_experiments.tex:451, 501, 182`; `05_discussion.tex:57` |
| T14 İddia-kanıt uyumu | TEYİT | Yedi düzeltmenin hepsi yerinde; "weak source" bir kez tanımlı, köprü H1 ile sınanmıyor, −0,59 öngörü olarak yazılmış, Ek C'de "within" kullanılmış. | `01_introduction.tex:16, 27`; `04_experiments.tex:192, 197, 574`; `05_discussion.tex:24, 37`; `07_appendix.tex` Ek C |
| T15 Kayıttan önce görülen veriler | TEYİT | Liste genişletilmiş, iki kural değişikliği ve A ile G'nin kör olmadığı yazılı; ana kaydın ve ikinci ekin kendi listeleriyle uyumlu. | `03_methodology.tex:303, 306, 310`; `ON_KAYIT_2026-10-29.md` §1; `ON_KAYIT_EK_CURUTME_2026-11-08.md` §1 |
| T16 Metinden çıkan keşifsel sayılar | TEYİT | Kayıtlı kestirimler duruyor, keşifsel yan sayılar çıkmış; ancak üç yerde `% FOY` yorumu artık metinde olmayan sayılara işaret ediyor. | `04_experiments.tex:112, 185, 186`; föy 3023, 3024, 3114-3117, 3143-3145 |

## 1. Kararlar (T1-T16)

**T1 — TEYİT.** PDF 26 sayfa (PyMuPDF ile sayfa sayımı); ana metin 22. sayfada bitiyor (VI. Sonuç s. 22'de, Ek A aynı sayfada başlıyor). Şekil ve tablo etiketleri `calisma/minimax-m4/pdf_metin_temiz.txt` içinden `sayim.py` ile sayıldı: FIGURE 1-16, TABLE 1-14, kaynak etiketleri [1]-[92]. Kapak mektubundaki gerekçe derginin kılavuzunun 17. maddesiyle örtüşüyor: "we strongly recommend keeping the page count under 20 pages ... Submissions over 20 pages undergo initial editorial review and may be returned as a draft for length reduction or a written justification" (ieeeaccess.ieee.org/authors/submission-guidelines, 25.12.2026'da okundu). Gövde metni kendi sayımımla 13.510 sözcük (`calisma/minimax-m4/sekil_yazi.py`; yorum, tablo ve şekil blokları hariç). Sınır: gerekçe kapak mektubunda, makalede değil; kılavuz yazılı gerekçeyi kabul ediyor, dolayısıyla karar yerinde.

**T2 — TEYİT.** `04_experiments.tex:428-429` (s. 16) paragrafı artık üç terimli ayrışımı veriyor: açık 0,389'dan 0,735'e büyüyor, büyümenin 0,213'ü panel kayması, simetrik kısım 0,424 ve pay 0,812; CIFAR-100'de 0,725. Föyün M15.1 satırları (2919, 2920, 2924, 2925) "bu protokolde iki terimli pay tanimi gecersizdir, bkz. M17" notunu taşıyor; 0,577 ve 0,495 metinde yok (grep). Kaynak yorumu M17.1'in 3240, 3241 ve 3244. satırlarını gösteriyor ve bu satırlardaki değerler metinle birebir aynı (aşağıdaki 9. ve 10. izler). Aritmetik denetim: 0,424 + 0,098 + 0,213 = 0,735; hedef-doğru satırında 0,365 + 0,025 + 0,000 = 0,390 ≈ 0,389 (yuvarlama). Girişte bu protokol için pay verilmiyor (`01_introduction.tex:36` yalnız +4,36 ve +19,37'yi anıyor). Yeni pay kayıtlı K-a payından farklı bir nicelik (simetrik/G yerine simetrik/(simetrik + yönlü)); metin bunu "of the symmetric and directional parts together" diye açıkça yazıyor ve keşifsel etiketiyle veriyor.

**T3 — ÇEKİNCE (başlık kalemi).** Kararın uygulanışı tam: özet "the residual ViT-ResNet difference after a common vulnerability fit is −0.021" diyor (`main.tex:138`), giriş "the mean residuals of ViTs and ResNets differ by only −0.021" (`01_introduction.tex:30`), gövde "the registered residual difference is −0.0210" ve "The residual difference is therefore not H1 corrected for vulnerability" (`04_experiments.tex:512, 543`), Tartışma "Different, there and in the title, names a measured dissimilarity to this panel and not a cause located in the architecture" (`05_discussion.tex:21`), sonuç "a registered analysis over all our 224-pixel models finds the ViT-ResNet dissimilarity largely explained by the robustness level, while the cell meant to match the two models in accuracy missed its targets and decides nothing" (`06_conclusion.tex:12`). Kayıtlı hüküm ifadesi korunmuş. Çekincem iki kalemde: (a) başlık değişmediği için birinci aşamadaki Z1'in başlık kısmı açık; başlık, G bloğunun hükmü okunmadan mimari bir iddia gibi okunuyor (yorum); (b) sonuçtaki cümle "ortak eğim" kaydını taşımıyor, oysa özet taşıyor. Kalan kalemler teyit.

**T4 — TEYİT.** Tablo 8 (s. 17) A bloğunun σ_T satırını −0,034 [−0,048; −0,019] ile "negative" olarak veriyor; `04_experiments.tex:552` "the results cannot be read as one family set against the other" diyor. B bloğu betimsel (`04_experiments.tex:548`): eşleştirme koşulları tutmamış (−11,48 ve +7,47 puan), iki çekişmeli aşama süre sınırında kesilmiş, 3 Aralık tekrarı 88,00 eşiğinin altında kalmış (83,05 ve 81,55) ve kestirim üretmemiş. ε = 16/255'te ρ = +0,150 [+0,146; +0,154] Tablo 9'da ve `04_experiments.tex:562`'de keşifsel olarak duruyor. V-scr+ yeniden eğitilmemiş, gelecek iş olarak yazılmış (`05_discussion.tex:72`).

**T5 — TEYİT.** `03_methodology.tex:313` (s. 10) sonradan hesaplananları ve hesaplanmayanları adlarıyla iki grupta sayıyor, toplam vermiyor. Sayımım: sonradan hesaplananlar altı (K-a/K-b hiyerarşik bootstrap; CIFAR-100 her-ikisi-doğru, iki tanım ve K-c'siz; ImageNetV2'de w'nin AutoAttack yanında listelenmesi; S10-3; her-ikisi-doğru görüntülerde Mantel; panel hizalanmasında ViT eksi ResNet farkı), hesaplanmayanlar sekiz (CIFAR-100 Hodge; ImageNetV2 G ve q aralıkları; Salman modellerini birlikte çıkaran jackknife; dört koşullama protokolü; dört gradyan çözümlemesi). Bu sayılar sapma kaydının 31.10.2026 tarihli 4. maddesiyle uyuşuyor (S9-2, S8-1, S8-3, S8-7, S10-1, S10-4, S10-5, S10-7). S8-6'nın yalnız yönlü artığı hesaplanmış, potansiyel payı hesaplanmamış: metin bunu yazıyor. Şekil 5'in alt kartları aynı ayrımı gösteriyor ve S8-6'yı anmıyor. S8-4'ün uygulanmaması metinde açıkça yazılmıyor; "no model is flagged" (`04_experiments.tex:292`) ve "every block keeps all of its models" (`04_experiments.tex:559`) cümlelerinden çıkarılıyor.

**T6 — TEYİT.** Özet `main.tex:138`'de 248 boşluk tokeni (`sayim.py`; "kelime-benzeri" sayım 250, sınırın üstünde değil). Kapsam cümlesi var: "Unless noted, results concern target-correct log rates, this panel and CIFAR-10 at ε = 8/255." A bloğunun negatif σ_T sonucu özette yok; gövdede (`04_experiments.tex:552`), Tartışma'da (`05_discussion.tex:21`) ve kapak mektubunda var. ε = 16/255, her-ikisi-doğru ve logit ölçeği özette var.

**T7 — ÇEKİNCE (Holm 1979 kalemi).** `references.bib` 92 girdi, hepsi benzersiz; `sayim.py` ile metindeki atıf anahtarları sayıldı: 92 atıf, atıfsız girdi yok, bib'de olmayan atıf yok. Doğruladıklarım: [10] Aldahdooh ve ark., Neural Computing and Applications 38, makale no. 92, 28 Şubat 2026; dergi özeti "Black-box attacks created with ViTs transfer to CNNs, but not the other way around" diyor, makalenin cümlesi (`05_discussion.tex:37`) bununla sınırlı. [88] West ve ark., arXiv:2612.15845 (9 Aralık 2026); tam metin "Layer 4, however, produces a sharp inversion: Pearson r=−0.804 ... the deepest convolutional stage ... This result runs directly against the trend observed at every other layer" diyor, makalenin "reverses sharply at the last convolutional stage" ifadesi yerinde. [89] Klause ve Bunzel, TrustCom 2025, s. 1507-1512 (dblp kaydı başlığı doğruluyor); tam metin "there does not appear to be a single attack that has a consistent correlation across all models" diyor. [53] Zhao ve ark., TPAMI 48(1) doğrulandı. Hofman atfı ön kaydın kendisine bağlanmış (`03_methodology.tex:299`), Xie 2019 eklenmiş (`05_discussion.tex:60`). Çekincem: Holm (1979) hâlâ kaynakçada yok (grep) ve karar listesindeki gerekçe (DOI ya da arXiv kimliği doğrulanamadı) 1979 tarihli bir dergi makalesi için ikna edici değil; makalenin birincil çoklu düzeltmesi Holm. Kalan kalemler teyit.

**T8 — TEYİT.** `sayim.py` ile `main.tex` ve `sections/*.tex` içinde "internal review", "internal audit", "council", "reviewer" arandı: gövdede eşleşme yok; "konsey" ve "hakem" yalnız yorum satırlarında. Kayıt karmaları duruyor: `03_methodology.tex:299` (SHA-256 4bce2c983ace…), `main.tex:181` (e32f2ce, 7325419, a65507f).

**T9 — TEYİT.** Şekil 1 (s. 4) dört panelli, ayrışım paneli yok; Şekil 3 aynı içeriği taşıyor. Şekil 5 (s. 9) kayıt haritası ile zaman çizelgesini birleştiriyor. Şekil 11 (s. 17) kestirimler ile duyarlılıkları birleştiriyor; gri öngörülen büyüklük ile bej eşdeğerlik bandı ayrılmış. Şekil 13 (s. 20) iki protokol şeklini birleştiriyor. Şekil 6'nın altyazısı ve lejantı 0,10 sınırının q'ya değil G'ye konduğunu ve Liu çiftinin q değerinin yorumlanmadığını yazıyor. Tablo 10 iki gradyan tablosunu birleştirmiş; Tablo 11 Ek A'da, Tablo 12 Ek D'de ve gövdede "Appendix A, Table 11" / "Appendix D, Table 12" biçiminde anılıyor (`04_experiments.tex:70, 289`; `07_appendix.tex:140`).

**T10 — ÇEKİNCE (depo föyü kalemi).** Depo erişilebilir (github.com/cagrisahin58/cnn-vit-robustness-protocols, 25.12.2026'da açıldı): MIT lisansı, README'de ana kayıt, B8-B10 eki, hücre tabloları, sapma kaydı, dondurulmuş betik ve üç ek betik listeleniyor; tek commit 7 Kasım 2026 tarihli. Makale (`main.tex:181`), `declarations.txt` 2. maddesi ve kapak mektubu ikinci ekin kayıt metni, kayıtları, betikleri ve kontrol noktalarıyla 7 Kasım keşifsel çözümlemelerinin yayının dışında olduğunu yazıyor. Çekincem: depodaki `results/C1_REFERANS_FOYU.md` 7 Kasım sürümü olduğu için M14-M17 bölümlerini taşımıyor; README'deki "Every number in the paper is taken from this file" ifadesi güncel makale için doğru değil. Makalenin kendi ifadesi ("the numbers reported for these stages can be reproduced without retraining") ilk iki aşamayla sınırlı ve doğru. Kalan kalemler teyit.

**T11 — ÇEKİNCE (yapay zekâ beyanı ile CRediT kalemi).** ATEEC paragrafı (`01_introduction.tex:41`), kaynakça kaydı ("submitted"), yapay zekâ beyanı (`main.tex:189`) ve CRediT (`declarations.txt` m. 9) değişmemiş. Çekincem: teşekkürdeki "drafting and revising the manuscript text in all sections, and with implementing the analysis and verification scripts" ile CRediT'teki "Writing – original draft" ve "Software" maddeleri örtüşüyor; beyan bunu açıkça ilişkilendirmiyor. ATEEC durumu kapak mektubunda "under review", makalede "submitted" (tutarlı). Kalan kalemler teyit.

**T12 — TEYİT.** TGR'nin uyarlanmış ve doğrulanmamış olduğu `03_methodology.tex:64`, `04_experiments.tex:289`, Şekil 9 altyazısı ve `05_discussion.tex:60`'ta yazıyor. ImageNetV2 normalizasyonu `03_methodology.tex:201`'de. Tarama tarihi `02_related_work.tex:41`'de ("run in October 2026 and updated in December 2026"). G bloğu aralığının görüntü bootstrap'i olduğu `05_discussion.tex:19`'da. Üç davranışsal okuma `01_introduction.tex:39`'da adlarıyla. SVHN tarifi `03_methodology.tex:86`'da iki cümleyle.

**T13 — TEYİT.** `04_experiments.tex:451` "The intervals of blocks A to G cover image sampling only, so their verdicts hold for the trained checkpoints and do not extend to new training runs" diyor. Tablo 8'in notu (`04_experiments.tex:501`) iki aralık türünün karşılaştırılamayacağını ve koşular üzerinden keşifsel t aralıklarının A'nın σ_T satırında ve C2'nin iki satırında sıfırı içerdiğini yazıyor. H2'nin Welch p değeri (0,0415) havuzlanmış değerin yanında (`04_experiments.tex:182`). Kısıtlar bölümü hücre başına koşu sayılarını ve hiyerarşik bootstrap'ın sonradan üretildiğini tekrarlıyor (`05_discussion.tex:57`).

**T14 — TEYİT.** "Weak source" bir kez tanımlı (`01_introduction.tex:16`); küçük ρ'nun kaynağa içkin zayıflığı dışlamadığı `01_introduction.tex:27` ve `05_discussion.tex:24`'te. Köprünün H1 ile sınanmadığı `04_experiments.tex:197`'de. Mahmood çifti için −0,59 öngörü olarak yazılmış (`05_discussion.tex:37`). 0,877 ve 1,58 kendi modellerine bağlanmış (`04_experiments.tex:574`). Ek C'de "within the 0.18 to 1.83 points". H3'ün iki başlangıç üzerinden ortalama olduğu `04_experiments.tex:192`'de. Artık: 0,877'nin hangi havuzdan geldiği yazılmamış (aşağıda N3).

**T15 — TEYİT.** `03_methodology.tex:303` kayıt öncesi görülen verileri genişletilmiş listeyle veriyor; `03_methodology.tex:306` iki kural değişikliğini (K-b çürütme ölçütünün iki yöne genişletilmesi, temiz aşama denetiminin ilk epoka taşınması) yazıyor; `03_methodology.tex:310` A ve G bloklarının kör olmadığını ve eşiklerin o denemeden önce konduğunu söylüyor. Liste ana kaydın §1'i ve ikinci ekin §1'i ile uyumlu.

**T16 — TEYİT.** Kayıtlı sınamaların kestirimleri, aralıkları ve kararları metinde ve tablolarda duruyor. Çıkan örnekler: sekiz modelli havuzun protokol eğimleri, H1 ve H3 için Welch-Holm p değerleri, CIFAR-10 dolaşım RMS'i (sayısız yazılmış, `03_methodology.tex:13`). Çekincem: `% FOY` yorumlarından üçü artık metinde olmayan sayılara işaret ediyor (aşağıda N4).

## 2. Birinci aşama bulgularımın durumu

| Bulgu (aşama 1 şiddeti) | Durum | Bugünkü kanıt |
|---|---|---|
| Z1 Başlık ve özet, G bloğunun zayıflattığı okumayı öne çıkarıyor (major) | kısmen kapandı | Özet, giriş, Tartışma ve sonuç G hükmünü taşıyor (`main.tex:138`; `01_introduction.tex:30`; `05_discussion.tex:19, 21`; `06_conclusion.tex:12`). Başlık değişmedi (T3). |
| Z2 Yönlü terimin denkliği beş koşula bağlı (major) | kapandı | Özet "leaves the margin under both-correct conditioning and at ε = 16/255 (exploratory), and is strongly negative in logits" diyor; koşul listesi `01_introduction.tex:39`, `05_discussion.tex:19` ve `06_conclusion.tex:12`'de. |
| Z3 G hükmü ortak eğim varsayımına dayanıyor (major) | kısmen kapandı | Özet "after a common vulnerability fit" diyor; `04_experiments.tex:543` aile içi eğimleri (−2,096 ve −0,626), ResNet doğrusuna göre −0,182'yi ve ortak kestirimdeki aile terimini (−0,043) hükmün ardından veriyor; `05_discussion.tex:19` "These models cannot separate robustness from family". Sonuç cümlesi kaydı taşımıyor. |
| Z4 Hücre başına iki koşu, havuzlanmış varyans (major) | kısmen kapandı | H2'nin Welch p değeri (0,0415) ve Welch aralıkları verilmiş (`04_experiments.tex:182`; Tablo 5); kısıtlar koşu sayılarını yazıyor (`05_discussion.tex:57`). Birincil çıkarım hâlâ 5 serbestlik dereceli havuzlanmış t. |
| Z5 Ölçek: 32 sayfa, 19 şekil, 15 tablo (major) | kapandı | 26 sayfa, 16 şekil, 14 tablo; gövde 13.510 sözcük (kendi sayımım); kapak mektubunda gerekçe. |
| Z6 Mutlak gürbüzlük düşük, geçerlilik alanı dar (major) | kısmen kapandı | `03_methodology.tex` (s. 4) "should not be read against reference results for that method" diyor; `05_discussion.tex:57` "trained with one mixed-loss recipe and not with one dedicated to robust transformers". Önerdiğim açık koşulluluk cümlesi yok. |
| Z7 Tanımlanabilirlik sonucu cebirsel olarak basit (minor) | açık | `01_introduction.tex:23` hâlâ "The first contribution is an identifiability result" diyor. |
| Z8 Yenilik iddiası belgelenmemiş tarama (minor) | kısmen kapandı | `02_related_work.tex:41` tarihleri veriyor ("run in October 2026 and updated in December 2026"); veritabanı, sorgu ve ölçüt hâlâ yok. |
| Z9 "En iyi izinli saldırı" saldırı uzayını geniş gösteriyor (minor) | açık | Özet "each source's best permitted attack" diyor; izinli küme (PGD-10, momentum PGD, TGR) yalnız yöntemde ve kısıtlarda. |
| Z10 [16] önceki sürüm "submitted" (minor) | açık | `01_introduction.tex:41`, `references.bib`, kapak mektubu. |
| Z11 Yapay zekâ beyanı ile CRediT gerilimi (minor) | açık | `main.tex:189`, `declarations.txt` m. 8-9. |
| A1 Özetteki aralık tanımı iki tür aralığı gizliyor (minor) | kapandı | Özetteki köşeli parantezler yalnız koşu aralıkları (K-a ve H1); ImageNetV2 değeri parantezsiz. |
| A2 Standart eğitimli hedeflerde iki değer tek cümlede (minor) | kapandı | `04_experiments.tex:574` her değeri kendi modeline bağlıyor. Yeni N3 doğdu. |
| A3 Köprü karşılaştırmasında ρ'nun Welch aralığı eksik (minor) | açık | `04_experiments.tex:197` yalnız σ için Welch aralığı veriyor. |
| A4 Ön kayıt bölümündeki iki −0,029 sayısının FOY yorumu yok (minor) | açık | `03_methodology.tex:310` yalnız "KAYNAK" yorumu taşıyor; G değeri föyde yok (grep: "-0.045" föyde bulunmadı). |
| A5 AutoAttack kuralı V-scr hücresini kapsıyormuş gibi okunuyor (minor) | kapandı | Tablo 4 altyazısı "which covers the six runs trained for this design; V-scr has full-test AutoAttack in Table 1" diyor. |
| A6 Üretilmemiş kayıtlı analizler yalnız ön kayıt bölümünde (minor) | açık | `03_methodology.tex:313`; kısıtlar bölümünde liste yok. |
| A7 Sonuç, G bloğunun eğim koşulunu taşımıyor (minor) | kısmen kapandı | `06_conclusion.tex:12` artık B bloğunun başarısızlığını söylüyor; ortak eğim kaydı yok. |
| A8 Girişteki "katkı 2" her-ikisi-doğru bulgusunu "aynı şey" diye özetliyor (minor) | kapandı | `01_introduction.tex:27` bu cümleyi taşımıyor. |
| F1 Şekil 1 ikinci ek hücrelerini göstermiyor (minor) | açık | Şekil 1(a) yalnız beş hücre; panel (c) "C10 20"; altyazıda not yok. |
| F2 Şekil 5'in ortak ekseni negatif satırlarda okunmuyor (minor) | açık | Üst eksende yalnız "0" ve "0,5" etiketleri var; H1'in elması 0'ın solunda, etiketsiz. |
| F3 Şekil 14'ün "identity prediction" işaretleri yatay çizgi (minor) | açık | Şekil 14 lejantı aynı. |
| F4 Şekil 14'ün sağ panelinde beş nokta tam sıfırda (minor) | açık | Altyazı açıklamıyor. |
| F5 Şekil 12 altyazısı "ink edge" kodlamasını açıklamıyor (minor) | açık | Altyazı yalnız "V-scr+ is slashed" diyor. |
| F6 Şekil 6 altyazısı q tabanı ile payda kuralını karıştırıyor (minor) | kapandı | "For the starred Liu pair G = 0.0999 does not exceed the registered limit of 0.10 on G (dashed line), so its q is shown but not interpreted." |
| F7 Dosya adları basılı şekil numaralarıyla tutmuyor (minor) | açık | `fig7_source_gap_split.png` basılı Şekil 6, vb. |
| F8 Yinelenen bilgi çiftleri (minor) | kısmen kapandı | 19 → 16 şekil; Tablo 3 ↔ Şekil 6, Tablo 5 ↔ Şekil 8, Tablo 7 ↔ Şekil 10 duruyor (şekiller koşu düzeyini gösteriyor). |
| F9 Tablo 8'in aralık dipnotu (güçlü yan) | korundu | `04_experiments.tex:501`. |
| F10 Tablo 2'deki "–" kullanımı (güçlü yan) | korundu | Tablo 2 altyazısı. |
| F11 Şekil 7'de tek tek model adları yok (minor) | açık | Değişiklik gerekmez. |
| K1 Doğrulanan kaynaklar (güçlü yan) | genişletildi | [10], [53], [88], [89] bu turda doğrulandı. |
| K2 [53] atıf anahtarı ile bib yılı (minor) | kapandı | Kayıt doğru: TPAMI 48(1), 2026. |
| 5.3 Eksik yöntemsel kaynaklar (minor) | kısmen kapandı | McNemar [86], Efron [83], Schuirmann [84], Hurley-Rickard [92] eklenmiş; Holm 1979 ve Hoyer 2004 yok. |
| 5.4 Eksik güncel çalışmalar (minor) | açık | Yin ve ark. 2019, Bai ve ark. 2022, Aldahdooh 2021 eklenmemiş. |
| W1 Aynı koşul cümlesi beş kez tekrarlanıyor (minor) | kısmen kapandı | Dört yerde: `main.tex:138`, `01_introduction.tex:39`, `05_discussion.tex:19`, `06_conclusion.tex:12`. |
| W2 "Robust" sıfatı aşırı yüklenmiş (minor) | açık | Özet "seven-member panel of robust ResNet-family CNNs" diyor. |
| W3 "Keşifsel" işaretlemesi bilgi taşımıyor (minor) | açık | Yirmiden fazla yerde. |
| W4 Kısaltma yoğunluğu yüksek (minor) | açık | Değişmemiş. |
| W5 Kalıp ifadeler makine yazımı izlenimi veriyor (minor) | kısmen kapandı | Girişin katkı paragrafları kısalmış (ör. `01_introduction.tex:27` yaklaşık 100 sözcük). |
| W6 Ton tutarsızlığı (minor) | açık | `03_methodology.tex:299` edilgen; gövde "we" dili. |
| W7 "Leakage ablation" terimi ilk kez kısıtlarda (minor) | kapandı | `05_discussion.tex:64` terimi kullanmadan denetimi sözcüklerle anlatıyor. |
| W8 Başlık uzun (minor) | açık | 18 sözcük, üç satır. |
| W9 Boşluk işaretleri üç farklı anlam taşıyor (minor) | kısmen kapandı | Her biri kendi altyazısında açıklanmış; tek notta toplanmamış. |
| R1 (= A4) | açık | — |
| R2 (= A2) | kapandı | — |
| R3 (= A3) | açık | — |
| R4 Öne çıkanlar dosyası protokol yayılımı ile koşu SD'sini yan yana koyuyor (minor) | kapandı | `highlights.txt` madde 5: "with three runs, the ratio of the two is not used as evidence". |
| R5 Lisans bilgisi yalnız beyan dosyasında (minor) | açık | `declarations.txt` m. 2; `main.tex:181` lisanstan söz etmiyor. |
| R6 Depo adresi doğrulanamadı (minor) | kapandı | Depo açıldı ve içeriği listelendi. Yeni N5 doğdu. |
| R7 Sürüm bilgileri doğrulanmalı (minor) | kapandı | TorchVision 0.29.1 sürüm notu "compatible with PyTorch 2.14.1" diyor (pytorch/vision releases, 25.12.2026). |
| R8 Süre sınırı aşımının ayrıntısı gövdede yok (minor) | kısmen kapandı | `03_methodology.tex:310` ve `04z_computational.tex` özeti veriyor; V_IN21k_s2501'in ~37. epokta kesileceği ayrıntısı gövdede yok. |
| R9 (= A5) | kapandı | — |
| R10 K-b'nin çürütme ölçütü sonradan genişletildi (minor) | kapandı | `03_methodology.tex:306`; özet ve sonuç K-b'nin iki veri kümesindeki zıt sonuçlarını birlikte veriyor. |
| R11 (= A6) | açık | — |
| R12 V-scr hücresinin temiz doğruluğu H1'in karıştırıcısı (minor) | kapandı | Özet: "but less accurate and more vulnerable". |
| R13 Hakem süresi riski (minor) | kısmen kapandı | 26 sayfa, yazılı gerekçe. |
| R14 "Gürbüzlük düzeyiyle açıklanıyor" ifadesinin iki okuması (minor) | kapandı | `04_experiments.tex:543`: "Part of the slope is also arithmetic, as σ contains −ω/2 by definition"; `05_discussion.tex:19`. |
| Sayı denetimi (30 tablo satırı + 15 küme, hepsi tutuyor) | doğrulandı | Bugünkü sürümde 13 sayı yeniden izlendi (Soru 4), hepsi tutuyor. |

## 3. Hakem kararı

**Karar: küçük revizyon.** Gerekçe: revizyon, birinci aşamadaki sunum ve kapsam sorunlarının çoğunu kapattı; sayılar izlenebilir ve kaynak yorumlarıyla örtüşüyor; kalan maddelerin hepsi küçük ve gönderimden önce ya da hakem sürecinde düzeltilebilir. İlk hükmümle aynı karar; ağırlık, birinci aşamadaki "büyük revizyon" gerekçelerinin (başlık/özet kapsamı, uzunluk, koşulluluk) kapandığını gösteren kanıtlarla değişti.

**Q1-Q2 düzeyi:** Yöntem, şeffaflık ve raporlama bakımından IEEE Access ortalamasının üstünde. Katkı, aktarım oranının hedef kırılganlığı, simetrik benzerlik ve yönlü artığa ayrıştırılması ve bunun sabit bir dış panelle ön kayıtlı sınanmasıdır; ayrıştırma bir muhasebe özdeşliğidir, içeriği ölçülen değerlerdedir. Ölçülen değerler küçük modellerle (ResNet-18, ViT-Tiny), karışık kayıplı bir çekişmeli eğitim tarifesiyle ve hücre başına iki-üç koşuyla elde edilmiş, koşullu ve kısmen olumsuz bir sonuç veriyor. Bu nedenle makale "büyük bir yöntemsel yenilik" değil, "titiz bir ölçüm ve protokol uyarısı" olarak okunmalıdır; bu nitelikte bir dergi makalesi için yeterli.

**Gönderime engel gördüğüm maddeler:** Yok. Hiçbir madde, düzeltilmeden gönderilmesi hâlinde makalenin geçerliliğini bozacak ya da reddedilmesine yol açacak ağırlıkta değil.

**Gönderimden önce düzeltilmesini önerdiğim maddeler (kısa, birkaç cümle):**

1. N1 — Tablo 10'un "ViT (native)" sütunu: seçim kuralı ya açıklanmalı ya da sütun çıkarılmalı.
2. N2 — Ek C: altı kayıtlı öngörünün kayıt belgesi adlandırılmalı ya da "registered" ifadesi yumuşatılmalı.
3. N3 — Standart WRN için iki p değeri (0,933 ve 0,877) ayrı havuzlara bağlanmalı.
4. N4 — Kaynak dosyalardaki üç bayat `% FOY` yorumu temizlenmeli (yalnız kaynak dosyada).
5. F1 — Şekil 1'e ikinci ek hücrelerinin gösterilmediğine dair bir not düşülmeli.

**Hakem sürecine bırakılabilecek maddeler:**

1. Başlığın kapsamı (T3) ve sonuçtaki "ortak eğim" kaydı (Z3, A7).
2. İkinci ekin kayıt metni, betikleri ve kontrol noktalarının açık depoya konması (T10); G bloğu bu olmadan doğrulanamıyor.
3. Hücre başına iki koşu ve havuzlanmış varyans (Z4).
4. Zayıf çekişmeli eğitim tarifesi (Z6) ve "en iyi izinli saldırı" ifadesi (Z9).
5. Holm (1979) atfı (T7), tanımlanabilirlik sonucunun sunuluşu (Z7), taramanın belgelenmesi (Z8).
6. Şekil 5'in ekseni (F2), Şekil 12 ve 14'ün altyazıları (F5, F3, F4), dosya adları (F7).
7. Yapay zekâ beyanı ile CRediT'in ilişkisi (T11), ATEEC kaydının durumu (Z10).
8. Depo README'sindeki föy ifadesi (N5) ve lisans bilgisinin makaleye taşınması (R5).

## 4. Revizyonun getirdiği yeni hata ya da riskler ve sayı izleri

### Yeni bulgular

**N1 — minor — Tablo 10'un "ViT (native)" sütununun seçim kuralı açıklanmamış.** Yer: `07_appendix.tex:44-68` (Tablo 10, altyazı 46; PDF s. 22). Kanıt: altyazı yalnız "Native: one CIFAR-native ViT checkpoint (4×4 patches) that predates the fixed-split protocol" diyor. Föyün "Tablo 8 ek sutunlari" bölümü (`results/C1_REFERANS_FOYU.md`, 254-262. satırlar dolayı) aynı sütun için "egitim bolunme protokolunden once, test kumesinde secilmis" ve "native checkpoint yolu artefaktta YOK" diyor. Yani föy, kontrol noktasının test kümesinde seçildiğini söylüyor; makale bunu yazmıyor. Sütun metindeki hiçbir iddiayı taşımıyor (Hoyer 0,380/0,347 karşılaştırması temiz eğitimli çiftten geliyor). Öneri: sütunu çıkarın ya da seçim kuralını altyazıya yazın. Şiddet minor, ancak test kümesinde seçim bir veri sızıntısı biçimidir; hakem bunu fark ederse daha ağır değerlendirebilir.

**N2 — minor — Ek C'deki altı kayıtlı öngörünün kayıt belgesi adlandırılmamış.** Yer: `07_appendix.tex` Ek C (PDF s. 23). Kanıt: Ek C "Three directional predictions and three endpoint bands were registered before any CIFAR-100 measurement" diyor. Dört ön kayıt belgesinde bu öngörüler yok: `ON_KAYIT_EK_B8_B10_2026-10-30.md` içinde "yayılım/spread" ve "10,45" geçmiyor (grep), §7 öngörü özeti B9 için yalnız K-a, K-b, K-c'yi sayıyor; ana kayıtta CIFAR-100 için yönlü öngörü yok. Kaynak yorumu `results/q1_research/E1_PILOT_KAPISI.md` dosyasını gösteriyor (malzeme listesinde olmadığı için açılmadı). Ayrıca `03_methodology.tex:303` "Before the main registration they were the three-model matrices of all three seed pairs ... and on CIFAR-100" diyor; yani CIFAR-100 ölçümleri ana kayıttan önce görülmüş. "Herhangi bir CIFAR-100 ölçümünden önce" ifadesi, pilot kapısı E1 ölçümlerinden önce yazıldıysa doğru olabilir; makale bunu söylemiyor. Öneri: kayıt belgesini ve tarihini bir cümleyle verin ya da ifadeyi "kayıtlı" yerine "önceden yazılmış" diye yumuşatın.

**N3 — minor — Standart WideResNet için iki farklı p değeri ayrıştırılmamış.** Yer: `04_experiments.tex:574` (s. 19) ve Tablo 12 (s. 24). Kanıt: metin "p falls to 0.877 on the standard WideResNet" diyor; Tablo 12 aynı model için p_min = 0,9330 veriyor. Föy 868-871. satırlar: standart eğitimli havuzda (üç çift × kaynaklar) standart WRN hedefine p en küçük 0,8774; sekiz modelli havuzda (Tablo 12) p_min 0,9330. İki değer farklı havuzlardan geliyor, çelişki yok; ama metin hangi havuzdan geldiğini söylemiyor. Öneri: "0,877 (standart eğitimli üçlü havuzda)" ve "0,9330 (sekiz modelli havuzda)" diye ayırın.

**N4 — minor — Üç `% FOY` yorumu metinden çıkan sayılara işaret ediyor.** Yer: `04_experiments.tex:112, 185, 186`. Kanıt: 04:112 "M15.3:3022,3023,3024,3029,3030" diyor; 3023 ve 3024. satırlar (−1,135 ve −1,085) metinde yok (grep). 04:185 "M12.3:2335,...,2362-2368" ve 04:186 "M15.4:3114-3117 ; M15.5:3143-3145" diyor; bu satırlardaki z değerleri ile H1/H3 Welch-Holm p değerleri T16 ile metinden çıkarılmış. Yorumlar kaynak dosyada, PDF'te görünmüyor. Öneri: yorumları güncelleyin.

**N5 — minor — Açık depodaki föy güncel değil.** Yer: `main.tex:181`, depo README'si. Kanıt: deponun tek commit'i 7 Kasım 2026 tarihli; depodaki `results/C1_REFERANS_FOYU.md` bu sürüm. Makalenin sayıları M14-M17'yi içeren 25 Aralık sürümünden geliyor (föy SHA-256 `170db3ed…`, karar listesiyle aynı). README'deki "Every number in the paper is taken from this file" ifadesi güncel makale için doğru değil. Öneri: depoyu güncelleyin ya da README'deki ifadeyi "the released stages" ile sınırlayın.

**N6 — minor — Ek C'deki "yayılım" öngörüsünün değerlendirilmesi tartışmaya açık.** Yer: `07_appendix.tex` Ek C (PDF s. 23). Kanıt: "The predicted larger spread than on CIFAR-10 named the CIFAR-10 spread, then quoted as 10.45 points; the measured 13.83 exceeds that number but not the spread under the strict successful-source reading (15.01), and the prediction counts as failed." Föy 240. satır: 10,45 CIFAR-10'un gevşek başarılı-kaynak okumasındaki yayılımı; sıkı okumada 15,01. Kayıtta adı geçen sayı 10,45 olduğuna göre öngörü (13,83 > 10,45) tutuyor; yazarlar karşılaştırmayı sıkı okumadaki 15,01 ile yapıp öngörüyü başarısız sayıyor. Bu daha katı bir okuma ve şeffaf biçimde yazılmış; ancak "counts as failed" ifadesi kayıtlı ölçüte göre tutan bir öngörüyü başarısız gösteriyor. Öneri: iki okumayı ayrı ayrı raporlayın ("kayıtlı sayıya göre tutuyor, sıkı okumaya göre tutmuyor").

### Sayı izleri

Her satırda: makaledeki yer, makaledeki değer, kaynak yorumu, föy satırı, föydeki değer, sonuç. Föy satırları `results/C1_REFERANS_FOYU.md` içinden tek tek açıldı.

| # | Makaledeki yer | Makaledeki değer | Kaynak yorumu | Föy satırı | Föydeki değer | Sonuç |
|---|---|---|---|---|---|---|
| 1 | Özet (`main.tex:138`), Tablo 3 (s. 12) | q = 0,936 [0,925; 0,948] | `main.tex:110` → M9.5:1587 | 1587 | ort q 0.936 (q_s: 0.940 / 0.928 / 0.940); [0.925; 0.948]; [0.919; 0.953]; Holm p 1.26e-04; destek | tutuyor |
| 2 | Özet, Tablo 3 | ρ(V-scr) = +0,012 [−0,007; +0,031] | `main.tex:110` → M9.5:1588 | 1588 | ort rho +0.012 (tohumlar: +0.025 / +0.007 / +0.004); [−0.007; +0.031]; TOST 2.73e-03 | tutuyor |
| 3 | Özet, Tablo 5 (s. 14) | H1 = −0,364 [−0,415; −0,314] | `main.tex:111` → M9.3:1526 | 1526 | −0.364; [−0.415; −0.314]; [−0.428; −0.300]; t −14.60 (5); Holm p 4.09e-05; destek | tutuyor |
| 4 | Özet, Tablo 5 | H2 = +0,260 [+0,186; +0,335] | `main.tex:111` → M9.3:1527 | 1527 | +0.260; [+0.186; +0.335]; [+0.165; +0.355]; t +7.03 (5); Holm p 9.00e-04; destek | tutuyor |
| 5 | Özet, Tablo 11 (s. 23) | korunma 0,960 [0,941; 0,976] | `main.tex:112` → M9.6:1624, 1625 | 1624-1625 | Korunma orani G_best / G_PGD 0.960; %90 [0.941; 0.976] | tutuyor |
| 6 | Özet, Tablo 3 | CIFAR-100 ρ = +0,143 [+0,101; +0,184] | `main.tex:114` → M10.2:1839 | 1839 | ort rho +0.143 (tohumlar: +0.134 / +0.123 / +0.170); [+0.101; +0.184]; [+0.082; +0.203]; curutuldu (pozitif yon) | tutuyor |
| 7 | IV-I (`04_experiments.tex:512`, s. 16) | artık farkı −0,0210 [−0,0352; −0,0108] | `04_experiments.tex:510` → M14.5:2791 | 2791 | ON KAYITLI: n 15; egim −2.073; −0.0210; [−0.0352; −0.0108]; CKA r +0.231; p 0.0058; gurbuzlukle_aciklanir | tutuyor |
| 8 | IV-I (`04_experiments.tex:552`, s. 18), Tablo 8 (s. 17) | σ_T farkı −0,034 [−0,048; −0,019] | `04_experiments.tex:550` → M14.1:2689 | 2689 | sigma_T(V-IN) − sigma_T(R224-IN) (birincil, 22 model): −0.034; [−0.048; −0.019] | tutuyor |
| 9 | IV-H (`04_experiments.tex:429`, s. 16) | açık 0,389 → 0,735; panel kayması 0,213; simetrik 0,424; pay 0,812 | `04_experiments.tex:428` → M17.1:3240, 3241 | 3240, 3241 | hedef-dogru: G 0.389, simetrik 0.365, yonlu 0.025, kayma 0.000, pay 0.936; tutarli her-ikisi-dogru: G 0.735, simetrik 0.424, yonlu 0.098, kayma 0.213, pay 0.812 | tutuyor (0,424 + 0,098 + 0,213 = 0,735) |
| 10 | IV-H (`04_experiments.tex:429`, s. 16) | CIFAR-100 payı 0,725 | `04_experiments.tex:428` → M17.1:3244 | 3244 | CIFAR-100 tutarli her-ikisi-dogru: G 0.810, simetrik 0.401, yonlu 0.151, kayma 0.258, pay 0.725 | tutuyor |
| 11 | IV-I (`04_experiments.tex:562`, s. 19), Tablo 9 (s. 18) | ε = 16/255'te ρ = +0,150 [+0,146; +0,154] | `04_experiments.tex:561` → M14.7:2849 | 2849 | eps 16/255, V-scr: +0.150; [+0.146; +0.154]; tohumlar +0.149 / +0.149 / +0.153; bant disinda: evet | tutuyor |
| 12 | IV-I (`04_experiments.tex:548`, s. 18) | 83 epok (200 yerine), eşik 88,00, 83,05 ve 81,55 | `04_experiments.tex:545` → M16.2:3205, 3207; M16.3:3216, 3217, 3221 | 3205, 3207, 3216, 3217, 3221 | E_temiz ikinci makine 83; ana makine 200; esik 88.00; tohum 2401 83.05; tohum 2402 81.55 | tutuyor |
| 13 | IV-E (`04_experiments.tex:289`, s. 12) | TGR farkı −0,218 ile −0,147 | `04_experiments.tex:288` → M9.6:1648 | 1648 | V-scr kaynaklarinda S_TGR − S_PGD araligi −0.218; −0.147 (3 kaynak); V-IN kaynaklarinda −0.217; −0.168 (2 kaynak) | tutuyor |

M17 satırları 3240, 3241 ve 3244'ten dört değer izlendi (9. ve 10. satırlar). Ayrıca denetlediklerim (tutuyor): saldırı seçimi tablosu (föy 1635-1646: üç V-scr kaynağında momentum, üç R32 kaynağından birinde momentum); blok B'nin betimsel çiftleri (föy 1654-1655: 0,399 / 0,383 / 0,959 ve 0,072); hücreler arası benzerlikler (föy 3021, 3022, 3029, 3030: −0,443, −0,798, −0,842, −0,787); blok G keşifsel okumaları (föy 2871-2881: ω aralıkları, eğimler −2,096 ve −0,626, −0,182, altı çift −0,104 ile −0,081); protokol tablosu (föy 159-163: 13,57 / 4,36 / 8,27 / 19,37 ve 15,01); ikinci makinedeki V-scr+ tekrarlarının özgün değerleri (föy 2724-2725: 91,45 ve 91,10).

**Sonuç: izlediğim 13 sayıda ve ek denetlediğim kümelerde tek bir uyuşmazlık bulmadım.** Bulgu, sayıda değil, yukarıdaki N1-N6'daki açıklama ve kaynak düzeyindedir.

## 5. Gördüğüm başka her şey

1. **Şekiller.** 16 şeklin hepsini tam çözünürlükte inceledim. Şekil ile altyazı arasında, yukarıda sayılanların (F1-F5) dışında uyumsuzluk bulmadım. Vektör PDF'lerden ölçülen en küçük yazı boyutu 8,00-8,43 pt (`calisma/minimax-m4/sekil_yazi.py`; şekil sayfası 503 pt genişlikte ve `\textwidth`'e 1:1 basıldığı varsayıldı); IEEE'nin 8 pt önerisiyle uyumlu.
2. **Şekil 4.** İlk okumada C100 sütununda 8 CNN işareti gördüğümü sanmıştım; yakınlaştırılmış görüntüde ve `fig4_panel_members.kanit.json` rol listesinde 7 + 2 olduğu doğrulandı. Bulgu yok.
3. **Şekil 12(a).** 15 noktanın konumu metinle tutuyor (şekilden okunan yaklaşık değerler): V-scr+ noktaları ω ≈ 4,00 ve 4,07'de, σ ≈ −0,885 ve −1,055'te; hücre ortalaması ≈ −0,970, R224-scr ortalaması −0,645 (Tablo 4); fark ≈ −0,325, Tablo 8'deki −0,323 ile uyumlu. Ham σ farkını (−0,251) Tablo 4'teki dokuz koşu değeri ile şekilden okuduğum altı ikinci ek koşusunu kullanarak yeniden kurdum: ViT ortalaması ≈ −0,877, ResNet ortalaması ≈ −0,626, fark ≈ −0,251. Şekilden okunan değerler yaklaşık olduğu için bu bir doğrulama değil, tutarlılık denetimidir.
4. **Şekil 9.** Şeklin işaretleri föy 1635-1646'daki S değerlerinden üretilmiş (`fig10_attack_side.kanit.json` her değeri föy satırına bağlıyor); V-scr kaynaklarının üçünde de halka momentum işaretini çevreliyor (föy 1638-1640: üçünde de mi). R32 satırlarında PGD-10 ve momentum işaretleri neredeyse çakıştığı için (föy 1635-1637: fark ≤ 0,004) halkanın hangisini seçtiğini bu çözünürlükte ayırt edemedim. TGR hiçbir ViT kaynağında seçilmemiş (föy 1648).
5. **Dizin terimleri.** 7 terim; IEEE Access kılavuzu 3-10 arası istiyor. Bulgu yok.
6. **Kaynakça.** 92 girdi, hepsi atıflı, bib'de olmayan atıf yok. [10], [53], [88] ve [89] web'de doğrulandı; [89]'un TrustCom başlığı dblp kaydıyla birebir aynı.
7. **Depo.** Erişilebilir, MIT lisanslı; README ana kaydı, B8-B10 ekini, hücre tablolarını, sapma kaydını ve dondurulmuş betiği listeliyor. İkinci ek depoda yok (tek commit 7 Kasım 2026); makale bunu üç yerde yazıyor.
8. **Hesaplama ayrıntıları.** `04z_computational.tex` hücre sayıları tutuyor: 14 × 14 = 196, 20 × 20 = 400, 12 × 19 = 228, 5 × 19 = 95, 15 × 15 = 225, 14 × 14 = 196.
9. **Kaynak yorumu disiplini.** `05_discussion.tex:63` "KAYNAK: CLAUDE.md (eps = 8/255)" diyor; eğitim bütçesi ön kayıtta ve föyde olduğu için bu yorum kaynak değiştirmeli (küçük, kaynak dosyada).
10. **Sözcük sayımı.** Gövde 13.510 sözcük (kendi betiğim). Aşama 1'deki 17.253 ile yöntem farkı nedeniyle doğrudan karşılaştırılamaz; yönü açık.
11. **Özet ve giriş.** Özetteki her sayının kaynak yorumu var (`main.tex:110-121, 134-135`); girişteki dört katkı paragrafının her biri kendi yorumunu taşıyor.

## Emin olmadıklarım

1. Ek C'deki altı kayıtlı öngörünün kayıt metni: `results/q1_research/E1_PILOT_KAPISI.md` malzeme listesinde olmadığı için açılmadı. Dört ön kayıt belgesinde bulunamadı (N2).
2. Tablo 10'un native sütununun seçim kuralı: föy "test kümesinde seçilmiş" diyor; bunu üreten artefaktı açmadım (`results/` dokunulmayacaklar arasında), dolayısıyla föyün ifadesini bağımsız doğrulayamadım (N1).
3. [53] Zhao ve ark.'ın "her CNN modelinin doğru sınıflandırdığı örnekler" protokolü ve sayfa numaraları (765-780) doğrulanmadı; cilt 48, sayı 1 doğrulandı.
4. [32] Awad ve ark.'ın "ImageNet üzerinde değerlendirildi" ve "dört yönün hepsinde" ifadeleri doğrulanmadı (aşama 1'de başlık, yıl, arXiv numarası ve 36 modelli zoo doğrulanmıştı).
5. RobustBench'un `Gowal2020Uncovering_28_10_extra` için raporladığı AutoAttack değeri (62,76) doğrulanmadı; makale bunu RobustBench raporu olarak işaretliyor.
6. ATEEC 2026 bildirisinin durumu bilinmiyor.
7. Depodaki föyün 7 Kasım sürümü olduğu sonucu, deponun tek commit'inin tarihinden çıkarıldı; depodaki föy dosyası açılmadı (N5).
8. Şekil yazı boyutları şekil PDF'lerinden ölçüldü; LaTeX'in şekli tam genişliğe ölçeklediği varsayıldı.
9. Gövde metni sözcük sayımı (13.510) kendi betiğimle; aşama 1'deki sayımla yöntem farkı var.
10. "İnceleme malzemesi bu listedir" kuralı gereği `results/q1/`, `experiments/` ve `results/q1_research/E1_PILOT_KAPISI.md` altındaki artefaktlar açılmadı; föy satırları tek tek okundu.
11. IEEE Access'in yapay zekâ beyanı politikasının güncel ayrıntısı doğrulanmadı; kılavuz sayfasında yalnız anahtar kelime (madde 12) ve sayfa (madde 17) maddeleri denetlendi.
12. Makalenin derlenmiş PDF'i ile `.tex` kaynaklarının aynı sürüm olduğu varsayıldı; 15 dosyanın SHA-256 özeti karar listesiyle birebir tutuyor.
