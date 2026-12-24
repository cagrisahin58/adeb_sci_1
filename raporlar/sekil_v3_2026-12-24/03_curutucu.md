# Şekiller v3, çürütücü raporu (birinci okuma, 24.12.2026)

Bu rapor salt okur çürütücü opus'un son mesajıdır; kol yöneticisi tarafından olduğu gibi kaydedilmiştir. Hüküm: duzeltilmeli.

Basılı hiçbir sayıda kaynakla fark bulunamadı, karantinalı bir kaynak kullanılmıyor, kapı tablosu JSON dosyalarıyla tutuyor ve korunan yollarda bu kola bağlanabilecek bir değişiklik yok. Düzeltme gereği yanıltıcı kodlamadan ve eksik aktarılan ön kayıt kurallarından doğuyor. Bulguların altısı major. Üst Fable'nin `00_gorev_duzeltme_turu.md` notlarında zaten yazılı kusurlar "bilinen" diye ayrılmıştır.

Göreli yolların kökü `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1` klasörüdür. "Ek" sözcüğü `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md` dosyasını anlatır.

## Major bulgular

1. fig5_registry_map, ikinci ek satırları. `sema_sekilleri.py` içindeki `TXT` sözlüğü kayıtlı koşulların yarısını düşürüyor. C1 satırı yalnız "≥ 0.05" yazıyor; kayıt (Ek:171) "σ ≥ +0,05 ve ρ ≤ −0,05" ister. Şekilde ρ hiç geçmediği için "both shifts below 0.05" ifadesinin ikinci kayması da belirsiz kalıyor. C2'de "etkileşim > 0" koşulu (Ek:172) yok. G'nin öngörüsünde "ve Mantel pozitif" koşulu (Ek:174) yok. A bloğunun §5'teki σ_T satırı da yok; bu satırın sonucu olumsuzdur (−0,034, negatif). Aynı makalenin Tablo 10'u bu koşulları taşıyor, yani şekil ile tablo çelişiyor. Öneri: eksik koşullar satırlara eklenir; sığmazsa C1 iki satıra bölünür ve altyazıda "primary quantity only" denir.

2. fig5_registry_map, B6 satırı. "> 10 pt" değeri "predicted" sütununda duruyor ve on puandan büyük fark öngörülmüş gibi okunuyor. Kaynakta (`ON_KAYIT_2026-10-29.md:94`) bu bir işaretleme eşiğidir. Aynı şekildeki D satırı doğru biçimde "no flag" yazıyor. Öneri: "flag if > 10 pt" yazılır ya da değer kural sütununa taşınır.

3. fig3_decomposition_schematic, ilk kart. Kart "T off, w on the diagonal" diyor. Çizilen görüntü ise T matrisi değil, simetrik log τ̄ matrisidir (`matris_png`, `mantel_cifar10.json` içindeki `log_tau_matrisi`; M ile devriği arasındaki en büyük fark 0). Şeklin iddiası T(i, j) ile T(j, i)'nin farklı olduğudur, ama işaretli iki hücre zorunlu olarak aynı renktedir. Köşegen w yerine beyazdır ve renk anahtarı yoktur. Öneri: gerçek T matrisi köşegeniyle basılır (`results/q1/konsey_b4_matris/transfer_matrix.json`) ya da kart "log τ̄ shown; T and w are read at the marked cells" diye adlandırılır ve anahtar eklenir.

4. Bir renk ve bir doluluk birden çok varlığı kodluyor. `palettes/adeb_v3.yaml` başlığı ve `02_cizim.md` kararı, dolu ve boş işaretin yalnız başlatmayı anlattığını söylüyor; şekiller bunu tutmuyor. Boş işaret fig12'de betimsel kestirimi, fig15'te havuzu ve son kontrol noktasını, addendum_sigma_omega'da "w not matched" durumunu anlatıyor. #B36C46 vurgusu fig13 ve fig14'te Successful-source protokolüdür (`_kart3.py:33-34`); aynı renk fig15'te son kontrol noktası, fig7'de toplam G, fig10'da seçilen saldırı, fig5'te çürütme değeridir. #E7D3BC hem Unconditioned protokolü hem eşdeğerlik bandı anahtarıdır. #89A04B, palette 224 piksellik ResNet-18 ve çift CNN'idir; fig11'de R32 ve panel CNN'lerini de içeren bütün CNN çiftlerini kodluyor. Zenginlik ölçümündeki "renk anlam tekliği PASS" boş bir geçiştir, çünkü `renk.hex_sayisi` 0'dır; açılan QC raporlarının hepsinde B2-B5 "no manifest entities" diye atlanmış. Öneri: protokollere ve fig15 gruplarına vurgu dışı ton verilir; fig12 ve addendum_sigma_omega'da boş işaret yerine gri ton ya da başka biçim kullanılır.

5. addendum_sensitivity, hüküm dili. Lejant bandı "registered region (... H3 and ρ within ±0.10)" diye adlandırıyor, aynı bandı taşıyan alt panelin başlığı ise "exploratory, not registered" diyor. Alt paneldeki ilk satır (ε 8/255, +0,012 [−0,007; 0,031]) ana kaydın K-b sınamasıdır ve kayıtlıdır (föy 1588); kayıtsız olan öteki dört koşulun okumasıdır. Öneri: lejantta ρ ayrılır ("±0.10 band, reference only for ρ"); ilk satıra "K-b, registered" notu düşülür.

6. addendum_sigma_omega, sağ panel başlığı. "Cells of similar robustness" altı çifti kapsıyor. İki SWSL çiftinde w farkı 4,24 ve 4,04 puandır, yani 2 puanlık eşiği aşar (föy M14.8, "hayir"). Bu iki satır lejantta "w not matched" diye işaretli olsa da başlık onlar için yanlıştır. Öneri: başlık "Cell pairs with ImageNet-type starts" gibi nötr yazılır ya da iki satır ayrı kümeye alınır.

## Minor bulgular

7. fig9_cells_interaction, altyazı. "omits R32, not tabulated per run" gerekçesi yanlış. Föy 2705 koşu başına w verir (47,56 / 48,85 / 49,15); `konsey_ayrisim_b4.json` de ω'yı taşır (3,862 / 3,889 / 3,895). Öneri: R32 çizilir ya da "R32 lies outside the two-by-two design" yazılır.

8. fig6_prereg_chain, sapmalar. "S2 (B), S3 (B, C1)" kapsamı dar. Sapma kaydı §4 S2'yi D ve G'ye, S3'ü C2 etkileşimine, D ve G'ye de işaretler. "A to G" yazısı da E ve F blokları varmış izlenimi verir. Öneri: "S2 (B, D, G), S3 (B, C1, C2, D, G)" ve "A, B, C, D, G".

9. fig13_protocol_settings, altyazı. "averaged over pairs" SVHN için doğru değil, orada çift başına iki değer basılı (4,14 ve 3,26). Etiketsizlik bilinen kusurdur, altyazı hatası yenidir.

10. fig8_similarity_matrix, altyazı. "five steps at joint quintiles" yanlış. Gerçek beşte birler −1,085 / −0,836 / −0,704 / −0,567'dir; çizilen yuvarlak sınırlarda hücre payları %15, %24, %21, %22 ve %17'dir. Bu bulgu v2 turunda kapanmıştı, v3'te geri gelmiş. Öneri: "rounded" sözcüğü eklenir.

11. `addendum_sigma_omega.fig.json`, message alanı. "little family difference in similarity is left" kayıtlı ifadeden güçlüdür ve çizim paketiyle dışarı gidiyor. Karar tablosu satır 205, kümenin gürbüzlük ile aileyi ayırmaya elverişli olmadığını söyler. Şekil ve altyazı kayıtlı ifadeyi doğru kullanıyor.

12. fig12 ve addendum_sensitivity, bant anahtarı. Lejant karesi #E7D3BC, çizilen bant #FAF1E7'dir (L* 85,6 ve 95,6). Okuyan eşleştirmekte zorlanır.

13. fig12_estimates_forest. "registered H1 size" kesik çizgisi (−0,20) H2 ve ImageNetV2 satırlarından da geçiyor, oysa onların eşikleri farklı. K-b C10 logit satırının %90 aralığı ([−0,320; −0,289]) işaretin altında kalıyor ve aralıksız görünüyor.

14. fig16_epsilon_sweep. ResNet-18'in 16/255 işareti eksen sınırında kırpılmış, sağ köşesi yok.

15. fig3_decomposition_schematic, σ kutuları. Yedi kutu ölçü renk haritasının tonlarıyla boyanmış, ama tonlar elle yazılmış bir dizidir (`ISI[[1,2,3,2,3,2,1][q]]`). Ölçülmüş gibi görünüyor. Öneri: tek ton. v1'deki "source i, target j" tanımı da düşmüş.

16. fig5_registry_map, yerleşim. "refuted if" başlığı kendi sütunundan sağa kaymış (kodda +4 mm). B5'te öngörü elması aynı değerdeki çürütme çizgisini örtüyor.

17. addendum_sigma_omega, etiketler. Aralığın düzeyi (%90) ne şekilde ne altyazıda yazılı. İkinci V-scr+ noktası adsız.

18. Lejant yönleri. fig7, addendum_sensitivity ve addendum_sigma_omega'da dikey çizgiler lejantta yatay gösteriliyor.

19. Düşen içerik. fig6'da v1'deki görüntü sayıları (10000, 2000, 1000), "19 models" ve "190/105/91 pairs" yok. fig7'de q üç haneden ikiye inmiş. Görev bu 15 şekilde içeriğin korunmasını istiyordu ve raporda bu değişiklik yazılmamış.

20. fig2_design_recipe ile metin. Gövde (sayfa 5) her koşunun batch boyutunun Şekil 2'de olduğunu söylüyor. Şekilde temiz aşamanın batch değeri (128, `konsey_b3_tarif.json`) yok. Eksik v1'den geliyor.

21. Çizgi kalınlıkları raporda yazılmamış. 19 `fig_mm_pdf.json` dosyasının hepsinde `cizgi.uyumlu` false. Şematiklerin beşinde çizgi basamağı tek kalınlığa (0,601 pt) inmiş, veri şekillerinde üç ile altı ayrı kalınlık var. Kapı bunu uyarı saydığı için PASS yanlış değil, ama uyarı raporda anılmalıydı.

22. Kanıt zinciri. fig16'nın WRN değerleri kodda `results/wrn_eval/wrn_eval_summary.json` dosyasından okunuyor, kanıt dosyası ise föyü kaynak yazıyor; değerler ikisinde de aynıdır ve serinin kalması kararlaştırılmıştır. fig16 ve fig17'de üç koşu ortalamalarının kaynağı yalnız pair1 dosyası olarak yazılmış. "137 sayının 122'si föyde bulundu" ifadesinin kaydı yok; kanıt dosyalarında 17 + 3 karşılaştırma var.

Bilinen kusurlar doğrulandı: fig1 ve fig9'da R32 işaretlerinin üst üste binmesi, "second." ve "transf." kısaltmaları, fig9'da kopuk "difference", fig13'ün sıkışıklığı ve iki zenginlik FAIL'i.

## Şekil tablosu

"Kapı" sütununda "tuttu" şu demektir: kurulu PDF, yapım PDF'i ve denge raporundaki SHA-256 aynıdır; raporlar PDF'ten yenidir; kontrolcü, fig_mm_pdf, denge ve QC değerleri 02_cizim.md ile tutar.

| kök | gözle | açılan / tutan sayı | kapı |
| --- | --- | --- | --- |
| fig1_study_overview | kusurlu | 9 / 9 | tuttu, katı 89,5 BLOCK |
| fig2_design_recipe | iyi | 15 / 15 | tuttu |
| fig3_decomposition_schematic | kusurlu | 1 / 1 (tek basılı sayı) | tuttu, derinlik muafiyetli |
| fig4_panel_members | iyi | 6 / 6 | tuttu, iki muafiyetli |
| fig5_registry_map | kusurlu | 20 / 20, koşullar eksik | tuttu, katı 89,5 BLOCK |
| fig6_prereg_chain | kusurlu | 15 / 15, kapsam eksik | tuttu, derinlik muafiyetli |
| fig7_source_gap_split | iyi | 8 / 8 | tuttu |
| fig8_similarity_matrix | iyi | 3 / 3, altyazı hatalı | tuttu |
| fig9_cells_interaction | kusurlu | 12 / 12 | tuttu |
| fig10_attack_side | iyi | 15 / 15 | tuttu |
| fig11_gradient_alignment | iyi | 9 / 9 (yeniden hesap) | tuttu |
| fig12_estimates_forest | kusurlu | 6 / 6 | tuttu |
| fig13_protocol_settings | zayıf | 3 / 3 | tuttu |
| fig14_protocol_sets | iyi | 15 / 15 | tuttu |
| fig15_spread_clean_gap | iyi | 4 / 4 | tuttu |
| fig16_epsilon_sweep | kusurlu | 3 / 3 | tuttu |
| fig17_feature_degradation | iyi | 6 / 6 | tuttu |
| addendum_sigma_omega | kusurlu | 62 / 62 (eğim, artık farkı ve aile terimi yeniden hesaplandı) | tuttu |
| addendum_sensitivity | kusurlu | 75 / 75 | tuttu |

## Çürütülemeyenler

İkinci ek alanları (a65507f, 08.11.2026 17:51:23 ve zincirin 14:51:46Z ile 10.11 00:39:54Z sınırları) kaynakta aynen duruyor. G için şekil ve altyazıda yalnız "largely explained by robustness level" var; artık farkın sıfırı dışladığı, −0,043 aile terimi ve 16/255'teki +0,150 açıkça yazılı; "truncated AT" lejantta duruyor. Paletin on renginin çift ölçümleri yeniden hesaplandı ve tuttu; ResNet-18 224 ile panel grisi ΔL* 11,6'dır; R32 ile vurgu gri baskıda ayrışmıyor (0,9), rapor bunu yazıyor; cırtlak renk, mavi baskınlık ve veri grafiğinde 3B yok. Hiçbir sunum kalıbı ikiden çok şekilde kullanılmamış. main_v3.pdf 32 sayfa, tanımsız atıf yok, 19 şekil de `figures_v3` yolundan geliyor; Figure 13 Tablo 10'un, Figure 14 Tablo 11'in ardında. Paket 72 dosya, özetler tutuyor, yol taraması 0, vsdx yazar alanları boş. `paper/figures`, `figures_v2`, `manuscript_v2`, `bildiri` ve iki eski pakette bugün bu işin başlamasından sonra değişen dosya yok; `manuscript`, `manuscript_tr`, föy ve `scripts` değişiklikleri 5a37de9 ile 033c51f'ye ait; tez deposunda bugünkü tarihli dosya yok; `cc_duzen` içindeki bugünkü değişiklikler visio-cizici klasörünün dışında.

## Denetlenemeyenler

Kapılar yeniden koşulmadı, yalnız çıktıları ve özetleri doğrulandı. `paper/submission` altındaki beş değişmiş dosyanın (kapak mektubu, beyan, öne çıkanlar, kontrol listesi) hangi kola ait olduğu git'ten anlaşılmıyor. Başlangıç git listesi Windows git'iyle alınmış görünüyor (satır sonu kaynaklı M satırları var), karşılaştırma ise WSL git'iyle yapıldı; o satırlar için kesin fark çıkarılamadı. fig8, fig12, fig15 ve fig17'de noktaların tamamı değil, tablodaki kadar örnek açıldı. Rapordaki sayfa kurucu taşma sayıları (119 ve 103) doğrulanamadı; günlüklerde yatay taşma toplamı 67 ve 63, sayfa kurucu dışındakiler ikisinde de 2.


# Şekiller v3, çürütücü raporu (ikinci okuma, 24.12.2026)

Bu bölüm salt okur çürütücü opus'un son mesajıdır; kol yöneticisi tarafından olduğu gibi eklenmiştir.

verdict: gecer

Major bulgu kalmadı. Birinci okumadaki 22 bulgunun 21'i kapandı, 4. bulgu kısmen açık. Üst Fable'nin altı notu uygulandı. Basılı sayılarda kaynakla fark bulmadım. Aşağıdaki yeni bulguların hepsi minor.

İkinci okuma sürerken takım e7426d5 ile commit'lendi (21:02:43).

Göreli yolların kökü `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1`.

## 22 bulgunun durumu

| no | konu | durum | kanıt |
| --- | --- | --- | --- |
| 1 | fig5 ikinci ek koşulları | kapandı | A'nın σ satırı, C1'in "and ≤ −0.05", C2'nin "and > 0" ve G'nin Mantel satırı basılı. Metinler ek ön kaydın §5, §7, §8 ve §10 tablolarıyla tutuyor. B'ye "if matched" eklenmiş |
| 2 | fig5 B6 | kapandı | "flag if > 10 pt" |
| 3 | fig3 matrisi | kapandı | Gerçek T, köşegende w. Uçları kaynaktan yeniden hesapladım: 8,52 ve 55,91. İşaretli hücreler 19,73 ve 14,98, artık farklılar |
| 4 | renk ve doluluk tekliği | kısmen | Aşağıda ayrıca anlatıldı |
| 5 | addendum_sensitivity | kapandı | İlk satır "K-b, registered" ve bantlı, ötekiler yalnız kesik başvuru çizgili |
| 6 | addendum_sigma_omega başlığı | kapandı | "ViT minus ResNet cells" |
| 7 | fig9 R32 gerekçesi | kapandı | Altyazı "without R32, outside the design" |
| 8 | fig6 sapma kapsamı | kapandı | S2 (B, D, G), S3 (B, C1, C2, D, G); "A, B, C, D, G" |
| 9 | fig13 altyazısı | kapandı | "averaged over three pairs; SVHN has two pairs, no mean" |
| 10 | fig8 beşte birler | kapandı | "near the joint quintiles, bounds rounded" |
| 11 | message alanı | kapandı | "largely explained by robustness level; ... entangled" |
| 12 | bant anahtarı | kapandı | Bant ve anahtar aynı ton, #F3E2D0 |
| 13 | fig12 | kapandı | H1 çizgisi yalnız H1 satırında, K-b C10 logit aralığı görünüyor |
| 14 | fig16 kırpılma | kapandı | 16/255 işareti tam |
| 15 | fig3 σ kutuları | kapandı | Tek ton; "source i (row), target j" geri gelmiş |
| 16 | fig5 yerleşimi | kapandı | "refuted if" sütununa oturmuş, B5'te çizgi elmasın üstünde |
| 17 | addendum_sigma_omega etiketleri | kapandı | "90% interval" lejantta, ikinci V-scr+ adlı. Sol paneldeki −0,021 aralığının düzeyi yalnız sağ lejanttan anlaşılıyor |
| 18 | lejant yönleri | kapandı | fig7, fig12 ve iki ek şekilde dikey |
| 19 | düşen içerik | kapandı | fig6'da görüntü sayıları, 19 model ve 190/105/91; fig7'de q üç hane |
| 20 | fig2 batch | kapandı | Beş hücrede "batch 128", `konsey_b3_tarif.json` ile aynı |
| 21 | çizgi kalınlığı | kapandı | İstenen raporda anılmasıydı, anılmış. Kalınlıklar değişmedi, `cizgi.uyumlu` hâlâ false |
| 22 | kanıt zinciri | kapandı | WRN gerçek dosyasını ve föy satırını gösteriyor, üç koşu dosyası özetiyle kayıtlı. 122/137 taraması `paper/figures_v3/qc/foy_tarama.json` içinde (52 + 70) |

## Üst Fable'nin notları

| not | durum | kanıt |
| --- | --- | --- |
| 1 R32 kaydırması | uygulandı | fig1 ve fig9'da üç koşu ayırt ediliyor. fig1'de birbirine değiyorlar |
| 2 kısaltmalar | uygulandı | fig1 "secondary", fig8 "transformer" |
| 3 fig9 bağı | uygulandı | İki "shift" tek kiremit bağla birleşiyor, ucunda "difference I(σ) +0.260" |
| 4 fig13 | uygulandı | Çift sütun, doğrudan etiketli. SVHN yayılımları "pair 1" ve "pair 2" adlı |
| 5 zenginlik | uygulandı | Çok panelli pay 0,842, ardışık adlandırma 2. Artışın bir bölümü fig3 ile fig6'nın panel sayısının yeniden bildirilmesinden geliyor; rapor bunu açıkça yazıyor |
| 6 WRN serisi | uygulandı | Seri fig16'da duruyor |

## Renk, doluluk ve gri baskı

- **Kapanan kısım:** Protokollerin kendi gül dizisi var. Vurgu rengi yalnız numaralı bağlantı, anahtar sayı, kayıtlı sınır ve uyarıda. fig11'de CNN çiftleri mürekkep rengine geçti. Boş model işareti her yerde sıfırdan başlatmayı anlatıyor.
- **Açık kalan:** fig7'deki boş çubuk eksi yönlü parçayı gösteriyor (raporda yazılı). #89A04B hem 224 piksellik ResNet-18'i hem ImageNetV2 çiftlerindeki CNN'leri kodluyor. Palet bunu tek varlık diye tanımlıyor, ama okuyucu iki ayrı şey görüyor.
- **Gri baskı ΔL\*:**

| çift | ΔL* |
| --- | --- |
| ViT / R224 | 22,8 |
| ViT / R32 | 14,0 |
| R224 / panel | 11,6 |
| R224 / R32 | 8,9 |
| R32 / vurgu | 0,9 |
| komşu protokoller | 15,4; 18,6; 20,8 |

- **Genel izlenim:** Cırtlak renk ve mavi baskınlık yok.
- **QC B2-B5:** 18 şekilde artık koşuyor, fig15'te hâlâ atlanıyor.

## Yeni bulgular (hepsi minor)

1. **fig15, QC:** Rapor "B2-B5 artık ölçülüyor" diyor, ama `paper/figures_v3/qc/spread_clean_gap/qc/report.md` "no manifest entities" diye atlıyor. Bu istisna raporda yazılmamış.
2. **fig13 ve fig14, QC gerekçesi:** B2-B4 "mitigated by marker" ile geçiyor. Palet dört protokole ayrı işaret yazıyor (s, p, h, 8), `paper/figures_v3/_kart3.py` içindeki `PROTOKOL` ise hepsini kare çiziyor. Şekiller doğrudan etiketli olduğu için okunuyor, ama geçişin gerekçesi doğru değil.
3. **fig15, sol panel:** Havuz işareti artı oldu ve yatay kolu özdeşlik öngörüsünün kısa çizgisiyle üst üste biniyor. Havuz çiftlerinde ikisi zor ayrılıyor.
4. **fig13, çentikler:** Bütün tekil çift çentikleri aynı renkte. CIFAR-100 ve CIFAR-10 L2 satırlarında Successful-source ile Unconditioned çentikleri iç içe, hangisinin hangi protokole ait olduğu seçilemiyor.
5. **fig13, lejant:** Aynı gri kare iki kez, iki ayrı anlamla duruyor ("mean of three pairs" ve "SVHN: one square per pair").
6. **fig5, B1-18:** "same" yazıyor, ama ek §12'deki "|Δ| < 0,10" koşulu yok. Makaledeki Tablo 10 bunu "shift below 0.10" diye taşıyor.
7. **fig5, bant:** Eşdeğerlik bandı ana kayıt kartının zemininde soluk (ΔL* 4,8).
8. **fig9 (a):** A(σ, scr) okunun sağ ucu R32'nin üst işaretine değiyor.
9. **Git:** `paper/figures_v3/fig1_study_overview.png` ve `yapim` altındaki üç PNG e7426d5'e girmemiş, izlenmeyen dosya olarak duruyor. `paper/manuscript_v3` altındaki sınıf ve yazı tipi dosyaları da girmemiş; temiz bir kopyada `derle_v3.sh` bunları `paper/manuscript`'ten alır.

## Şekil başına güncel hüküm

Kurulu PDF, yapım PDF'i ve denge raporundaki SHA-256 on dokuzunda da aynı. Kapı raporları PDF'lerden yeni, katı BLOCK yok.

| kök | gözle | not |
| --- | --- | --- |
| fig1_study_overview | iyi | R32 işaretleri değiyor ama ayırt ediliyor |
| fig2_design_recipe | iyi | batch eklendi |
| fig3_decomposition_schematic | iyi | gerçek T matrisi ve anahtarı |
| fig4_panel_members | iyi | ikincil CNN açık gri dolgulu |
| fig5_registry_map | iyi | yoğun ama okunuyor |
| fig6_prereg_chain | iyi | yazı ağırlığı arttı, ilk kartın altı boş |
| fig7_source_gap_split | iyi | boş çubuk istisnası |
| fig8_similarity_matrix | iyi | "transformer" açık |
| fig9_cells_interaction | iyi | ok ucu R32'ye değiyor |
| fig10_attack_side | iyi | sağdaki işaretler sık |
| fig11_gradient_alignment | iyi | CNN çiftleri ayrı renkte |
| fig12_estimates_forest | iyi | aralıklar görünüyor |
| fig13_protocol_settings | iyi | ilk okumada zayıftı; çentik ve lejant kusuru kaldı |
| fig14_protocol_sets | iyi | kusur görmedim |
| fig15_spread_clean_gap | kusurlu | artı ile öngörü çizgisi karışıyor |
| fig16_epsilon_sweep | iyi | kırpılma yok |
| fig17_feature_degradation | iyi | seriler çizgi biçimiyle ayrışıyor |
| addendum_sigma_omega | iyi | hüküm dili doğru |
| addendum_sensitivity | iyi | kayıtlı ve kayıtsız ayrımı açık |

## Makale, paket ve korunan yollar

- **main_v3.pdf:** 32 sayfa. Tanımsız atıf 0, sığmayan şekil 0. Yatay taşma 67 (kaynakta 63), sayfa kurucu dışında ikisinde de 2; dikey taşma ikisinde de 2. On dokuz şekil de `figures_v3` yolundan geliyor. Figure 13 Tablo 10'un, Figure 14 Tablo 11'in ardında.
- **Drawing_drafts_v3:** 72 dosya, özetlerin hepsi tutuyor, yol taraması 0, vsdx yazar alanları boş. SVG ve kanıt dosyaları kurulu olanlarla bayt bayt aynı.
- **Korunan yollar:** 20:07'den sonra `paper/manuscript`, `manuscript_tr`, `manuscript_v2`, `figures`, `figures_v2`, `bildiri`, `results`, `experiments` ve `scripts` altında değişen dosya yok. 5a37de9 ile HEAD arasında da bu yollarda fark yok. `paper/submission` içindeki değişiklik 3fe5c95 ile kaydedilen gönderim malzemeleri işine ait. Tez deposunda değişiklik yok; `cc_duzen` için baktığım ilk beş dosyanın hepsi `skills/synced` altındaydı.

## Denetleyemediklerim

- Kapıları yeniden koşmadım, çıktılarını ve özet eşliğini doğruladım.
- fig8, fig15 ve fig17'de noktaların tamamını değil örneklerini açtım.
- `cc_duzen` için değişen dosyaların tam listesini çıkarmadım.
- vsdx dosyalarını Visio'da açmadım, yalnız paket içeriğine baktım.


# Şekiller v3, çürütücü raporu (üçüncü okuma, 24.12.2026)

Bu bölüm salt okur çürütücü opus'un son mesajıdır; kol yöneticisi tarafından olduğu gibi eklenmiştir.

verdict: gecer

Major bulgu yok. Dokuz maddenin sekizi kapandı. Dokuzuncusu, yani çizgi kalınlığı, yürütücünün yazdığı gibi kısmen kapandı. Basılı hiçbir sayı değişmedi. Bu turda beş küçük kusur doğdu ya da görünür oldu.

Göreli yolların kökü `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1`.

## Dokuz madde

| madde | durum | kanıt |
| --- | --- | --- |
| 1 fig15 | kapandı | Havuz işareti gri daire, öngörü çizgisi iki yanından taşıyor. Yalnız sol altta sık çiftlerde kısmen örtülüyor. QC B2-B5 koşuyor, puan 92,0 |
| 2 fig13, fig14 | kapandı | Çentikler protokol renginde ve kendi adının yanında. Lejantta tek gri kare var. SVHN'de kareler yerine çentik var. Palet dört protokole de kare yazıyor, `_kart3.py` de kare çiziyor. En küçük renk körlüğü farkı 12,9, eşik 12; "mitigated by marker" aracın kalıp sözü |
| 3 fig5 | kapandı | B1-18 "same, shift < 0.10"; koşul ek ön kaydın §12 tablosunda (satır 156) duruyor. Bandın ana kayıt zemininden ΔL\* farkı 11,1 |
| 4 fig9 (a) | kapandı | Ok ucu ile R32 işaretleri arasında açık boşluk var |
| 5 fig7 | kapandı | Eksi parça açık gri dolgulu ve koyu kenarlı, lejantta "negative directional part". Boş işaret kuralıyla çelişmiyor. "A light negative part" şekille tutuyor |
| 6 ImageNetV2 CNN'leri | kapandı | #71632D beşgen, palette `cnn_cift` adıyla kayıtlı. fig4 lejantında ve fig8 kenar şeridinde var. ResNet-18 (224) ile ΔE00 23,5 ve ΔL\* 20,3, karışmıyor |
| 7 fig1 | kapandı | Üç R32 işareti ayrık. PNG 820.105 bayt, 450 dpi, 3147 × 2794. Gözle kalite kaybı yok |
| 8 addendum_sigma_omega | kapandı | "−0.021 [−0.035, −0.011], 90%" |
| 9 çizgi kalınlığı | kısmen | fig1, fig3, fig5 ve fig6'da 0,601 ve 1,200 pt basılıyor. fig2 ve fig4'te tek kalınlık kaldı. `cizgi.uyumlu` 19 şeklin hepsinde false |

Dokuzuncu maddedeki gerekçe ölçümle tutuyor: 0,4 punto hiçbir şemada basılmıyor. fig2 ve fig4'ün dışarıda kalması ise ölçüme değil, bu iki şekilde akış oku ya da eksen bulunmamasına dayanıyor. Bu doğru ve kabul edilebilir.

## Yeni bulgular (hepsi minor)

1. **fig15, örtülme:** Son kontrol noktası yıldızı griden mürekkep rengine geçti ve üste çizildi. Temiz fark 11,3 puan dolayında sol panelde bir CIFAR-10 çiftini, sağ panelde bir L2 beşgenini büyük ölçüde kapatıyor. Önceki sürümde bu işaretler üstteydi.
2. **fig13, SVHN:** Kareler kalkınca hangi çentiğin birinci, hangisinin ikinci çift olduğu okunmuyor, oysa sağ panel "pair 1" ve "pair 2" diyor. Both-correct çentikleri (−0,34 ve −0,36) tek çizgi gibi basılıyor. Kalınlaşan çentikler CIFAR-10 L2 Successful-source satırında da birleşiyor.
3. **fig5, B1-18:** Kayıtta |Δ| < 0,10 koşulu yalnız H1 içindir. Satır "H1 to H3" yazdığı için koşul üçüne de aitmiş gibi okunuyor. Doğrusu "same, H1 shift < 0.10" olurdu.
4. **fig6 ile bant tonu:** Yeni bant tonu (#E3D0BC), fig6'daki ana kayıt koşu çubuğunun tonuna (#E7D3BC) çok yakın. İki ayrı anlam neredeyse aynı renkte, ama aynı şekilde kullanılmıyorlar.
5. **fig1, "224 px" ölçü oku:** Akış oku olmadığı hâlde akış oklarıyla aynı kalınlığa çıktı.

Bunların dışında kalınlaşan çizgiler ve oklar gözle sorun yaratmıyor. Yazıya değen, kırpılan ya da hizası bozulan bir öğe görmedim. Ok uçları 2,117 mm basılıyor, üslubun değeri 1,83 mm; raporda yazılı.

## Palet

- **#71632D:** Düşük doygunlukta koyu haki; cırtlak değil. ViT ile gri baskıda ayrışmıyor (ΔL\* 2,5). fig4'te beşgen ve üçgen, fig8'de satır adları ayırıyor.
- **Vurgu rengiyle ilişkisi:** Renk körlüğünde #71632D ile vurgu arasındaki en küçük fark 7,6'ya iniyor. İkisi aynı şekilde kullanılmıyor.
- **Protokol dizisi:** Komşu ΔL\* değerleri 17,3, 18,6 ve 19,0. Önceki diziden biraz daha canlı ama yumuşak.
- **Genel:** Mavi baskınlık ve doygun zıt çift yok. fig15'in üç nötr tonu yalnız o şekle ait.

## Kapılar, sayılar, paket ve korunan yollar

- **Kapılar:** On dokuz şekilde kurulu PDF, yapım PDF'i ve denge özeti aynı. Raporların hepsi PDF'ten yeni. Rapordaki QC puanları JSON ve rapor dosyalarıyla tutuyor, katı BLOCK yok.
- **Sayılar:** Şekillerin yazı katmanını e7426d5 sürümüyle karşılaştırdım. Fark yalnız bildirilen metinlerde. Kanıt dosyalarına eklenen tek değer "shift < 0.10". Kaynak dosyaların özetleri kanıttakilerle aynı.
- **Kaynakta yeniden hesap:** Bu turda yalnız fig7, fig14 ve addendum_sigma_omega sayılarını yeniden açtım, tuttu. Öteki değişen şekiller için şekil başına üç sayı yerine bu değişmezlik karşılaştırmasına dayandım.
- **Paket:** 72 dosya, 70 özet tutuyor, yol taraması 0, yazar alanları boş.
- **`main_v3.pdf`:** Damgası 20:58:26, yani `derle_v3.sh` yeniden koşulmamış. Bu yüzden eski şekilleri ve eski fig7 altyazısını taşıyor.
- **Asıl makale:** `paper/manuscript` ve `manuscript_tr` bugün 21:02'den sonra değişti. Değişiklik v3 şekillerinin ve altyazılarının işlenmesi, yani görev dosyasında anılan taşıma işiyle uyumlu. Yürütücü bu yollara yazmadığını bildiriyor.
- **fig7 altyazısı:** Asıl makale "A negative directional part" diyor, Türkçe ayna da aynı anlamda. İkisi de yeni şekille tutuyor, ek düzeltme gerekmiyor.
- **Öteki korunan yollar:** `paper/figures`, `figures_v2`, `manuscript_v2`, `bildiri` ve eski paketlerde fark yok.

## Değişen kökler, gözle hüküm

| kök | hüküm |
| --- | --- |
| fig1_study_overview | iyi, işaretler ayrık |
| fig3_decomposition_schematic | iyi, oklar belirgin |
| fig4_panel_members | iyi, beşgen açık seçiliyor |
| fig5_registry_map | iyi, bant artık görünüyor |
| fig6_prereg_chain | iyi, eksen güçlendi |
| fig7_source_gap_split | iyi, eksi parça anahtarlı |
| fig8_similarity_matrix | iyi, CNN şeridi ayrıştı |
| fig9_cells_interaction | iyi, çakışma gitti |
| fig12_estimates_forest | iyi, yalnız bant tonu değişti |
| fig13_protocol_settings | iyi, SVHN çift kimliği kayıp |
| fig14_protocol_sets | iyi, kusur görmedim |
| fig15_spread_clean_gap | iyi, önceki "kusurlu" notu kalktı; bir işaret örtülüyor |
| fig17_feature_degradation | iyi, yalnız bant tonu değişti |
| addendum_sigma_omega | iyi, aralık düzeyi yazılı |
| addendum_sensitivity | iyi, bant daha belirgin |

## Kapanmayanlar

- Çizgi kalınlığı: fig2 ve fig4 tek basamaklı, `cizgi.uyumlu` hiçbir şekilde true değil.
- Yukarıdaki beş minor bulgu.

## Denetleyemediklerim

- Kapıları yeniden koşmadım, çıktılarını doğruladım.
- Asıl makaledeki değişikliği hangi kolun yaptığını git tek başına göstermiyor; içerikten ve görev dosyasından çıkardım.
- Yeni şekillerin asıl makale sayfalarındaki yerleşimine bakmadım. fig1 ve fig9 yaklaşık 2 mm uzadı.
- Görünümü aynı kalan dört şeklin PNG'sini açmadım. PDF yazı katmanları ve kanıt değerleri önceki sürümle aynı.
