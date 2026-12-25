# Son düzeltme turunun çürütücü okuması (25.12.2026)

Bu rapor son düzeltme turunun bağımsız çürütücüsünün (salt okur, tek okuma) son mesajıdır; ana oturum tarafından kaydedilmiştir. Okunan hâl: `07_son_duzeltme.md` raporundaki A1-A26 işlendikten sonraki çalışma ağacı (EN 26, TR 28 sayfa). Bulguların kapanışı dosyanın sonundadır.

verdict: duzeltilmeli

İki major, altı minor bulgu var. Hiçbir sayı kaynağıyla çelişmiyor. Major bulguların ikisi de cümle düzeyinde ve yeni hesap istemiyor. Kısaltmada kaybolan olumsuz sonuç, sınırlama ya da kapsam kaydı bulunmadı.

Kısaltmalar: 01-07 ve 04z, `paper/manuscript/sections/` altındaki dosyalar; TR karşılıkları `paper/manuscript_tr/sections/` altında; föy, `results/C1_REFERANS_FOYU.md`.

## Bulgular

| No | Şiddet | Yer | Alıntı | Neden yanlış, kanıt | Önerilen düzeltme |
|---|---|---|---|---|---|
| 1 | major | `main.tex`:138 (özet) | "ImageNet-1k initialization narrows the contrast more for the ViT ($+0.260$); larger pre-training did not." | Kısaltma anlamı değiştirdi. Cümle büyük ön eğitimin farkı daraltmadığını söylüyor gibi okunuyor. C1 bloğu ise ImageNet-1k'ye göre ek etki olmadığını söylüyor: σ farkı +0,014, hüküm "no effect" (Tablo 8; 04:558). Önceki hâl "did not extend this" idi. Sonuç (06:12), kapak mektubu ve TR özet doğru. | "...; larger pre-training added nothing." |
| 2 | major | 05:19; 05_tartisma:20 | "This dissimilarity, in turn, goes largely with lower robustness: over all our 224-pixel models the registered rule of block G finds it largely explained ..." | "This dissimilarity" ve "it", bir önceki cümledeki ViT-Tiny ile panel arasındaki benzemezliği gösteriyor. G bloğu 224 piksellik hücrelerde ViT ile ResNet farkını sınıyor (ikinci ek satır 123) ve R32'yi içermiyor. | EN: "Among our 224-pixel models, which exclude the 32-pixel ResNet-18, the ViT-ResNet dissimilarity goes largely with lower robustness: the registered rule of block G finds it largely explained by the robustness level, with a residual difference of $-0.021$ (...)." TR karşılığı aynı kapsamla. |
| 3 | minor | 07:126; 07_ek:124 | "written before its CIFAR-100 adversarial training began, with the ResNet-18 test results known" | Görülen veri eksik. Bantlar yazılırken ViT'in temiz eğitim doğrulama eğrisi de biliniyordu (`E1_PILOT_KAPISI.md` 2. bölüm "epoch 38'de %42,05"; 3. bölüm aralığın "ViT'in temiz tabanından" türetildiğini yazıyor). | "..., with the ResNet-18 test results and the ViT's clean-stage validation accuracy up to that point known, ..." |
| 4 | minor | 04:375; 04_deneyler:376 | "The two other gradient analyses ... are in the deviation record" | Yarısı doğru. `ONKAYIT_SAPMALAR.md` satır 60 her ikisi doğru Mantel değerlerini veriyor; ViT eksi ResNet panel hizalanması için yalnız hesaplandığını yazıyor. | "... are noted in the deviation record, which gives values only for the Mantel tests, and enter no decision." |
| 5 | minor | Tablo 9 satır etiketi | "$\rho(\cellname{V-scr})$, exploratory" | Yeni altyazı ilk sütunun kayıtlı K-b kestirimi olduğunu söylüyor, etiket bütün satırı keşifsel sayıyor. | Etiket "$\rho(\cellname{V-scr})$" olmalı; ayrımı altyazı yapıyor. |
| 6 | minor | `cover_letter.tex`:89 | "its per-sample records and checkpoints are available on request" | "its" belirsiz. | "the per-sample records and checkpoints of the second addendum are available on request" |
| 7 | minor | `pre_submission_checklist.md`:22 | "The manuscript, the cover letter and `declarations.txt` §2-3 already state that ... the current reference sheet are there" | Kapak mektubu başvuru föyünü anmıyor. | Cümle, föyü yalnız makale ve bildirimin andığını söyleyecek biçimde düzeltilmeli. |
| 8 | minor | `manuscript_tr/main.tex`:87 | "224 piksellik bütün modellerde" | İngilizce "across our 224-pixel models" oldu, Türkçe eski kapsamda kaldı. | "bu çalışmada eğitilen 224 piksellik modellerde" |

## Madde madde hüküm

| Madde | Hüküm | Gerekçe |
|---|---|---|
| A1 | doğru | Özdeşlik i ≠ j için sağlanıyor. Simetrik terimsiz uyum terimi −γ, −γ olarak yüklüyor, serbest simetrik terim ayıramıyor. 01:23 ve 04:62 ile tutarlı. |
| A2 | doğru | Föy 1905 "temiz dogrulukla kosullanmamis" diyor. |
| A3 | doğru | Föy 643 iki ikameyi, 649 −0,59 ile [−1,25; +2,15] değerlerini veriyor. |
| A4 | doğru | Föy 1075 mutlak farkı, 1073 işaretli farkın 1,09 sapmasını veriyor. |
| A5 | kısmen | 04:110, mektubun ilk paragrafı, Sonuç ve özet düzgün; 05:19 kalmıştı (bulgu 2). |
| A6 | doğru | Ana ön kayıt satır 9 (0,953, tek çift) ve satır 11 (kural matrislerden sonra). |
| A7 | doğru | Föy 1551: [−0,110; −0,064] banttan taşıyor. |
| A8 | kısmen | Altyazı doğru, satır etiketi çelişiyordu (bulgu 5). |
| A9 | doğru | Föy 1472: yalnız dört IN koşusunda denetim satırı var, farklar 48,40 ile 69,38. |
| A10 | doğru | Föy 276-284; eşdeğerlik iddiası kalktı. |
| A11 | doğru | Birinci ek satır 68 S9-4'ü CIFAR-100 bloğunda tanımlıyor; föy 2936 +0,670'i veriyor. |
| A12 | kısmen | "This panel" ve 0,960 giderildi; aynı özette bulgu 1 doğdu. |
| A13 | doğru | n böleni 0,0471, n−1 böleni 0,0577, yani 0,06. Eğitim tohumu sapması da n−1 bölenli. FOY satırları 2049 ve 2050 doğru. |
| A14 | doğru | Üç dosyada "Research Article"; iç yol bildirimden çıktı. |
| A15 | doğru | Bölüm göndermesi iki dilde var. |
| A16 | kısmen | Bulgu 4. |
| A17 | doğru | Föy 267 "test kumesinde secilmis". |
| A18 | kısmen | Sıralama doğru, görülen veri eksikti (bulgu 3). |
| A19 | doğru | 0,8774 temiz çiftlerle (föy 860, 869), 0,9330 havuzda (föy 939) ve Tablo 12'de. |
| A20 | doğru | Basılan künye "submitted to ATEEC 2026"; "Proc." yok. |
| A21 | doğru | Atıf iki dilde var. |
| A22 | doğru | Künyeler aşağıda. |
| A23 | doğru | İlk adım genel özdeşliğin iki yöne uygulanması. |
| A24 | doğru | Föy 29 ve 1496. |
| A25 | doğru | `ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md` satır 11-13. |
| A26 | kısmen | Kapsam dört yerde aynı; bulgu 6 ve 7 kalmıştı. |

Özet, matematik tek sözcük sayıldığında 250 sözcük (TR 246). Üslup değişikliklerinde 03:303 listesinden hiçbir kalem düşmemiş. Şekil 11 altyazısında +0,150 cümleciği duruyor. 04:197 bölünmesi, 05:64, 06:12-14, 01:14 ve 01:39 anlamı korumuş.

## Silinen cümle ve bilgilerin dökümü

| Yer | Çıkan | Durduğu yer |
|---|---|---|
| 04, B bloğu | −0,323, [−0,337; −0,308] | Tablo 8, B satırı |
| 04z:16 | 190, 105, 91 model çifti | Tablo 7, "K / pairs" sütunu |
| 03:92 (SVHN) | 2.000 görüntüde PGD-10 ile seçim | 03:81; SVHN "follow the recipe above" diyor |
| 03:74 | "One recipe serves every cell." | 01:19, 03:118, Şekil 2 |
| 03:299 | S10-3'ün tek cümleyle kaydedilip sonradan belirlendiği | 03:314, parantez içinde |
| 03:311 | 3 Aralık tekrarının temiz aşama denetiminde bittiği | 04:550 |
| 04:317 | Singh çiftlerinin tanıtımı | 03:201, Tablo 6 |
| 04:573 | Kayıtlı öngörülerin Ek C'de değerlendirildiği | Gönderme kaldı; değerlendirme 07:126 ve sonrasında |
| 04:201 | "one alternative explanation cannot be separated by the design" | Aynı paragrafta "which the design cannot separate" |
| 04:292 | "for any of the five ViT sources" | "was never selected ... from all five ViT sources" |
| 04:110 | "against CNNs" | Aynı cümlede "dissimilarity to the CNNs" |
| 05:19 | Regresyonun anlatımı | 04:514; −0,021 ve aralığı 05:19'da duruyor |
| 05:64 | "identity of the split and the leakage are not separable" | Aynı cümlede yeniden kurulmuş |
| 07:73, 07:140 | İki tablo tanıtım cümlesi | 04:292 ve 04:70 tabloları anıyor |
| `declarations.txt` | Sürüm notu ve iç yol | `declarations_ic_not.md` |

## Kaynak künyesi doğrulama kaydı

- Hoyer 2004: JMLR sayfası açıldı (https://www.jmlr.org/papers/v5/hoyer04a.html). Patrik O. Hoyer, cilt 5, 1457-1469, 2004; `references.bib` ile aynı.
- Holm 1979: OpenAlex kaydında Sture Holm, Scandinavian Journal of Statistics, cilt 6, 65-70, 1979 var; sayı bilgisi boş. Sayı 2 ve JSTOR 4615733 bilgisi web araması özetinden geliyor.
- Anthropic 2026: basılan künye "Large language model, 2026" ve URL. Adres açılmadı, model sürümü yazmıyor.

## Çürütücünün doğrulayamadıkları

- 55,53 ile 55,63'ün iki ayrı koşudan geldiği yalnız föyün kaynak satırlarından görüldü.
- Holm makalesinin sayı numarası birincil kayıtta görülmedi.
- "Research Article" adı dergi sayfasında yeniden açılmadı; dayanak `raporlar/konsey_dis_2026-12-25/02_teyit_derleme.md` R13'tür.

## Kapanış (ana oturum, 25.12.2026)

Sekiz bulgunun sekizi de işlenmiştir. Bulgu 1'de çürütücünün önerdiği "added nothing" yerine daha önce denetlenmiş olan "did not extend this" ifadesine dönülmüş, çünkü C2 bloğunun hükmü "ara" olup "hiçbir şey eklemedi" demek fazladır; iki sözcük "On CIFAR-100, with its own panel" ifadesi "On CIFAR-100 (own panel)" yapılarak kazanılmıştır. Bulgu 3 için `results/q1_research/E1_PILOT_KAPISI.md` satır 40 ve 55 açılıp doğrulanmıştır. Bulgu 7'de kontrol listesi cümlesi düzeltilmiştir. Açık deponun README özetindeki aynı iki ifade de `scripts/acik_depo_kur.sh` içinde eşitlenmiştir. İki dil ve kapak mektubu yeniden derlenmiş (EN 26, TR 28 sayfa), öz sınama ve dokuz kapı geçmiştir.
