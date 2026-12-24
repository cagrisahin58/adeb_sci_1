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
