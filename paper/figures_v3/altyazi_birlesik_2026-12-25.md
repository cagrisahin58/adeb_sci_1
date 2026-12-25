# Birleşik ve yenilenen beş şeklin altyazı taslakları (25.12.2026)

Metin kolunun girdisidir. Köşeli parantez içindekiler not olup altyazıya girmez: "föy N", `results/C1_REFERANS_FOYU.md` satır N demektir. Yunan harfleri ve kısaltmalar makale makrolarına çevrilmelidir (σ → `\sigma`, A(σ, scr) → `\Asig{scr}`, I(σ) → `\Isig`, τ̄ → `\simt`). Panel adları şekildeki yazılışla aynıdır. İkinci turda (çürütücü okumasından sonra) dört altyazı değişti; içerik doğruluğu 60 sözcük sınırından önce tutuldu. Sözcük sayıları: fig1 53, fig5 67, fig7 72, fig12 126, fig14 69.

## Ş4. `fig:study_overview`, dosya `fig1_study_overview`, çift sütun

**Study overview.** (a) Trained models: open marks from scratch, filled ImageNet; (b) Reference panels: robust CNNs per data set. The arrow is PGD-10, every model attacking every other. (c) Matrices: cell shade gives the measured CIFAR-10 log similarity, edge strips the model family; (d) Registered before measurement: the tests by freeze date (2026).

Not: (e) paneli çıktı; metindeki "(e)" atıfları `fig:decomposition_schematic`'e gider. (d)'deki B5 ve B6 kodlarının yerine "retention" ve "masking" adları basılıdır; Şekil 5 ile aynıdır.

## Ş2. `fig:registry_map`, dosya `fig5_registry_map`, çift sütun (eski `fig:prereg_chain` ile birleşik)

**Registered tests, their dates, and departures from them.** The time band (2026, UTC+3) sets three numbered freezes, with their commits, against the runs. Rows give each test's predicted size (diamond), refuting value (upright line), any equivalence band and refutation rule; for the Second addendum see Table~\ref{tab:addendum_blocks}. The strip names registered analyses computed only after the results or not computed, and the deviations, with the 3 December repeat.

Notlar:

- Gövde için sayılar: B bloğunun 3 Aralık tekrarı temiz aşamada %83,05 [föy 3217] ve %81,55 [föy 3221] doğrulama doğruluğunda kaldı, kayıtlı eşik %88,00'dir [föy 3216]; çekişmeli aşama koşulmadı, kestirim yoktur [föy 3182]. Zaman ekseni 11 Kasım ile 3 Aralık arasında kırıktır, iki yanda ölçek aynıdır.
- Şekilde ikinci ek tablosu numarasız anılır: "rules in its table". Altyazıdaki `\ref` metin kolunca doğrulanmalıdır (bugünkü etiket `tab:addendum_blocks`).
- Alt şeridin iki kartı ikinci turda yeniden sınıflandı, üçüncü turda sayımı düzeltildi. "Registered, computed later": önceden kayıtlı olup sonuçlar görüldükten sonra hesaplanan altı çözümleme: K-a ve K-b'nin hiyerarşik bootstrap'ı (ana ön kayıt satır 86; föy M11.1), CIFAR-100'ün her-ikisi-doğru kümesi (S9-4; ek ön kayıt satır 68; föy 2936), ImageNetV2'de w ile RobustBench AutoAttack doğruluğunun yan yana okunması (S8-8; ek satır 141; föy M10.4, 1909-1922) ve gradyan ailesinde aile terimli kısmi Mantel (S10-3; ek satır 167; föy M11.2), her-ikisi-doğru kosinüsler (ek satır 151; `11_sonuc_b8_b10.md:242`), tohum çiftlerinde ViT eksi ResNet hizalanması (S10-2; ek satır 167; `11_sonuc_b8_b10.md:373`). "Registered, not computed": hiç hesaplanmayan sekiz çözümleme: CIFAR-100'ün Hodge ayrışımı (S9-2), ImageNetV2'de üç (G ve q aralıkları, grup jackknife, dört koşullama kümesi), gradyanda dört (S10-1, S10-4, S10-5, S10-7). S10-6 ek ön kayıtta yalnız "her-ikisi-doğru görüntü alt kümesi" diye geçer ve sonradan hesaplanan her-ikisi-doğru kosinüslerle aynı çözümleme sayıldı. 03'teki "Besides the hierarchical bootstrap ..." paragrafı bu ayrıma göre düzeltilmelidir: orada "a reading of w against the reported AutoAttack accuracies" hâlâ hesaplanmayanlar arasındadır.
- Eski Şekil 6'nın şu içerikleri şekilde artık yoktur ve metinde bulunmalıdır: her dondurmadan önce görülenler (3×3 çift matrisleri, 8×8 havuz matrisi, deneme koşuları; birinci ek öncesinde CIFAR-10 ρ değerleri; ikinci ek öncesinde bütün önceki sonuçlar ile A ve G'nin deneme değerleri), matris ve hücre sayıları (B2-B10), altı eğitim koşusunun süresi. 03'teki "besides the matrices in Figure" ve 04z'deki "block B3 in Figure" atıfları açılmalıdır.
- Bant yalnız ±0,10'un bir sınamayı karara bağladığı satırlarda çizilir: K-b, H1, H2, H3 (`ON_KAYIT_2026-10-29.md:62`, `:70`, `:72`, `:74`). ImageNetV2'nin iki satırında bant kaldırıldı (ek ön kayıt satır 120, 122, 124); H10 ve H10k'nin öngörüsü "≥ 0.5" ve "≥ 0.3" oldu (ek ön kayıt satır 163).
- B2-B10 kodları şekilde hiç geçmez. Satır adları K-a, K-b, K-c, H1-H3, retention, masking, H10, H10k, IN pairs, Liu pair biçimindedir.

## Ş5. `fig:source_gap_split`, dosya `fig7_source_gap_split`, çift sütun

**Source gap split into its two parts.** Bar length gives the symmetric part and the directional part of the gap $G$ per pair; the upright line is $G$, the right column the symmetric share $q$. A negative directional part, drawn light over the end of the symmetric part, narrows the gap, so $q$ exceeds one. For the starred $q$, $G$ does not exceed its registered limit, 0.10 [föy 1926, 1932, 1945], and $q$ is not interpreted.

## Ş1. `fig:estimates_forest`, dosya `fig12_estimates_forest`, çift sütun (eski `fig:addendum_sensitivity` ile birleşik)

**Estimates by scale and condition.** Thick and thin rules are 90% and 95% intervals. Grey shades the predicted sizes of H1 ($\le -0.20$ [föy 2534]), H2 ($\ge +0.10$ [föy 2535]) and ImageNetV2, descriptive, which are not decision criteria of the main registration or the first addendum. Beige is the equivalence band of H3 and K-b, $\pm0.10$ [föy 1532], whose edges are also their refutation limits. In H1 and H2 these limits (dashes) are those of the main registration in the first row and of the second addendum in the four rows below. In ρ(V-scr) in five conditions only the first row is registered (K-b); $+0.150$ [föy 2849] at $\varepsilon = 16/255$ lies outside $\pm0.10$. K-b, two data sets, two scales has the band on log rows only, registered for CIFAR-100 in the first addendum.

### Kısa sürüm (en çok 70 sözcük)

**Estimates by scale and condition.** Grey is the predicted size, beige the equivalence band ±0.10. Dashed lines are limits, refuted beyond: in H1, H2 and H3 the main registration's in the first row, the second addendum's in the next four. In ρ(V-scr) in five conditions only the first row is registered; $+0.150$ [föy 2849] at $\varepsilon = 16/255$ lies outside $\pm0.10$ [föy 1532]. Thick and thin bars are 90% and 95% intervals.

Sözcük sayısı 68 (föy notları hariç). Uzun sürümden düşenler: bant kenarının H3 ve K-b'de çürütme sınırıyla aynı olması, K-b panelinde bandın yalnız log satırlarında bulunması ve CIFAR-100 için birinci ekte kayıtlı olması, ImageNetV2'de karar kuralı olmaması. Kısa sürüm seçilirse bunlar metinde kalmalıdır.

Notlar:

- Daire log, baklava logit ölçeğidir; üçgenler tohumlardır. K-b CIFAR-100'de (C100, log) çürütülmüştür; ±0,10 bandı logit satırları için kayıtlı değildir. Gölgenin iki tonu iki ayrı şeydir. Gri ("predicted size") öngörülen büyüklüktür: H1 ≤ −0,20 ve H2 ≥ +0,10 (`ON_KAYIT_2026-10-29.md:70`, `:72`), ImageNetV2'de ortalama ≤ −0,10 ve Liu çifti ≤ −0,20 (föy 1938, 1939; ek ön kayıt satır 122, 126). Ana kayıtta öngörülen büyüklük karar ölçütü değildir (`ON_KAYIT_2026-10-29.md:54`), ImageNetV2'de karar kuralı hiç yoktur; ikinci ek aynı büyüklükleri alttaki dört satırda "H doğruysa" bölgesi olarak kullanır (`ON_KAYIT_EK_CURUTME_2026-11-08.md:144`). Bej ("equivalence band ±0.10") H3 ile K-b'nin eşdeğerlik bandıdır (`ON_KAYIT_2026-10-29.md:74`, `:62`). Kesik çizgi ("refuted beyond") çürütme sınırıdır; H3 ve K-b'de bandın kenarıyla çakışır, çürütme için %95 aralığın sıfırı dışlaması da gerekir.
- H1 ve H2'nin çürütme sınırı ilk satırda ana kaydındır: %90 aralık (−0,10; 0,10) içindeyse (`ON_KAYIT_2026-10-29.md:70`, `:72`). Alttaki dört satırda ikinci ekindir: H1 > −0,15, H2 ≤ 0 (`ON_KAYIT_EK_CURUTME_2026-11-08.md:140`, `:141`, `:156`, `:157`). H3'te iki kayıt da ±0,10 der.
- Beş ρ satırından yalnız ε = 16/255'in %90 aralığı rakamla basılıdır; öteki dördü `tab:addendum_sensitivity` tablosundadır.
- Dört keşifsel ρ satırında yalnız %90 aralık vardır, çünkü `kesif_ek_okumalar.json` %95 aralık taşımaz.
- K-b CIFAR-10 log satırı iki panelde de görünür (+0,012; föy 1588); aynı kestirimdir.

## Ş3. `fig:protocol_sets`, dosya `fig14_protocol_sets`, çift sütun (eski `fig:protocol_settings` ile birleşik)

**Conditioning sets and measured asymmetry.** Conditioning sets: CIFAR-10 images each protocol keeps (upper bar CNN→ViT), each set inside the one above. CIFAR-10, CIFAR-100, SVHN and CIFAR-10, L2: transfer asymmetry on the same rows and one scale; squares are means over three pairs with SD, ticks single pairs (SVHN has two and no mean), grey rules steps, the first the identity term of Equation~\eqref{eq:raw_identity}. The last row is the spread.

Not: ölçüm PGD-10 iledir ve asimetri CNN→ViT eksi ViT→CNN farkıdır (puan); SVHN'de iki tohum çifti vardır, ortalama basılmaz. Yayılım, dört değerin en büyüğü ile en küçüğü arasındaki farktır ve çift başına hesaplanır. Şekilde basılı değerlerin föy satırları CIFAR-10 için 53-56 (kümeler ve asimetriler), 212, 214 ve 215 (basamaklar), yayılım için 163'tür.

## Ş5 bulgusu: hangi q değerleri 0,864 ortalamasına giriyor

"not set" diye işaretlenen Liu çiftinin q değeri (0,547) ortalamaya giriyor. Kaynak kayıt `results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json`, `b2.F_B2.K-a.sinama`: `n` = 3, `degerler` = 1,3641; 0,6824; 0,5468; `ort` = 0,8644; %90 aralık [0,126; 1,603] (föy 1945; çift değerleri föy 1930, 1931, 1932). Liu çifti dışarıda bırakılırsa iki Singh çiftinin ortalaması 1,023 olur; bu sayı föyde yoktur, yalnız denetim içindir ve metne girmemelidir.

Eşik q'ya değil G'ye konmuştur. Ana ön kayıt §5: "Payda kuralı: bir tohumda D_s ≤ 0,10 ise q_s anlamsızdır; bu durumda K-a kararsız sayılır, Holm ailesinde p = 1 ile kalır" (`raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md:60`; aynı kural B8 ve B9 için `ON_KAYIT_EK_B8_B10_2026-10-30.md:53`; föy 2528, 1926, 1945). Liu çiftinde G = 0,0999'dur (föy 1932). Kural q'yu hesaplamadan çıkarmaz, yorumlanmasını engeller ve K-a'yı kararsız bırakır; betik de böyle davranmıştır (`experiments/q1_konsey_ayrisim.py:542`).

Bu yüzden şekilde "not set" yerine değer yıldızla basıldı (0.547*) ve anahtar "registered limit on G, 0.10" ile "* G at or below 0.10: q not interpreted" oldu. Dipnotta 0,864 kalacaksa üç çiftin tamamının ortalaması olduğu ve yıldızlı çifti içerdiği söylenmelidir. Önerilen İngilizce cümle:

The mean covers all three pairs, including the starred one, whose gap of 0.0999 [föy 1932] triggers the registered denominator rule; under that rule K-a is undecided here and the mean of 0.864 [föy 1945] carries no decision.

## İkinci okumanın ardından düzeltme notu (25.12.2026; üçüncü turda güncellendi)

fig12 altyazısında "whose rules differ" ifadesi "whose rules differ for H1 and H2" oldu, çünkü H3'te iki kayıt da ±0,10 der. fig5'in alt şeridindeki sayım kaynağında yeniden yapıldı: ImageNetV2'nin AutoAttack tablosu (S8-8; ek ön kayıt satır 141) sonradan üretilmiştir (föy M10.4, satır 1909-1922; makalede tab:imagenet), doğru sayım sekiz hesaplanmamış, altı sonradan hesaplanmış çözümlemedir. Veri dosyası (`veri/kayit_birlesik.json`) ve çizim betiği düzeltildi, yukarıdaki fig5 notu yeni sayıma göredir. Şekil 120 DPI'lık oturumda bu sayımla yeniden kuruldu (165,31 mm); `onizleme/fig5_registry_map_tur3_96dpi.png` eski bir ön izlemedir, kullanılmaz. Altyazı cümlesi ("registered analyses computed only after the results or not computed") sayı taşımadığı için değişmedi.
