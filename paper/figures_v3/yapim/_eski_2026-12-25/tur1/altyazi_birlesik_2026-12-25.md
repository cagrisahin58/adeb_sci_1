# Birleşik ve yenilenen beş şeklin altyazı taslakları (25.12.2026)

Metin kolunun girdisidir. Köşeli parantez içindekiler not olup altyazıya girmez: "föy N", `results/C1_REFERANS_FOYU.md` satır N demektir. Yunan harfleri ve kısaltmalar makale makrolarına çevrilmelidir (σ → `\sigma`, A(σ, scr) → `\Asig{scr}`, I(σ) → `\Isig`, τ̄ → `\simt`). Panel adları şekildeki yazılışla aynıdır. Her altyazı 60 sözcüğün altındadır (kalite kapısının dergi sınırı); sığmayan açıklamalar notlardadır ve gövdeye girebilir.

## Ş4. `fig:study_overview`, dosya `fig1_study_overview`, çift sütun

**Study overview.** (a) Trained models: open marks from scratch, filled ImageNet; (b) Reference panels: robust CNNs per data set. The arrow is PGD-10, every model attacking every other. (c) Matrices: cell shade gives the measured CIFAR-10 log similarity, edge strips the model family; (d) Registered before measurement: the tests by freeze date (2026).

Not: (e) paneli çıktı; metindeki "(e)" atıfları `fig:decomposition_schematic`'e gider. (d)'deki B5 ve B6 kodlarının yerine "retention" ve "masking" adları basılıdır; Şekil 5 ile aynıdır.

## Ş2. `fig:registry_map`, dosya `fig5_registry_map`, çift sütun (eski `fig:prereg_chain` ile birleşik)

**Registered tests and what stands outside them.** The time band (2026) sets three numbered freezes against the runs. Rows give each test's predicted size (diamond), refuting value (upright line), equivalence band and refutation rule; for the Second addendum see Table~\ref{tab:addendum_blocks}. The strip names analyses added later or not produced, and deviations, with the 3 December repeat.

Notlar:

- Gövde için sayılar: B bloğunun 3 Aralık tekrarı temiz aşamada %83,05 [föy 3217] ve %81,55 [föy 3221] doğrulama doğruluğunda kaldı, kayıtlı eşik %88,00'dir [föy 3216]; çekişmeli aşama koşulmadı, kestirim yoktur [föy 3182]. Zaman ekseni 11 Kasım ile 3 Aralık arasında kırıktır, iki yanda ölçek aynıdır.
- Şekilde ikinci ek tablosu numarasız anılır: "rules: second-addendum table". Altyazıdaki `\ref` metin kolunca doğrulanmalıdır (bugünkü etiket `tab:addendum_blocks`).
- "Registered, not produced" kartı sayı verir: CIFAR-100 iki (Hodge ayrışımı, her-ikisi-doğru), ImageNetV2 dört (G ve q aralıkları, grup jackknife, dört koşullama kümesi, AutoAttack tablosu), girdi gradyanları yedi (her-ikisi-doğru Mantel ve S10-3 dışındaki altı S10 çözümlemesi). CIFAR-100'ün her-ikisi-doğru çözümlemesi, gradyanın her-ikisi-doğru sınaması ve S10-2 sonradan keşifsel olarak hesaplanmıştır; metindeki paragraf (03, "Several analyses ... were not produced") bunu zaten söylüyor ve kalmalıdır.
- Eski Şekil 6'nın şu içerikleri şekilde artık yoktur ve metinde bulunmalıdır: her dondurmadan önce görülenler (3×3 çift matrisleri, 8×8 havuz matrisi, deneme koşuları; birinci ek öncesinde CIFAR-10 ρ değerleri; ikinci ek öncesinde bütün önceki sonuçlar ile A ve G'nin deneme değerleri), matris ve hücre sayıları (B2-B10), altı eğitim koşusunun süresi. 03'teki "besides the matrices in Figure" ve 04z'deki "block B3 in Figure" atıfları açılmalıdır.
- B2-B10 kodları şekilde hiç geçmez. Satır adları K-a, K-b, K-c, H1-H3, retention, masking, H10, H10k, IN pairs, Liu pair biçimindedir.

## Ş5. `fig:source_gap_split`, dosya `fig7_source_gap_split`, çift sütun

**Source gap split into its two parts.** Bar length gives the symmetric part and the directional part of the gap $G$ per pair; the upright line is $G$, the right column the symmetric share $q$. A light negative part narrows the gap, so $q$ exceeds one; the starred $G$ lies below its registered limit, 0.10 [föy 1926, 1932, 1945], and $q$ is not interpreted.

## Ş1. `fig:estimates_forest`, dosya `fig12_estimates_forest`, çift sütun (eski `fig:addendum_sensitivity` ile birleşik)

**Estimates by scale and condition.** Thick and thin rules are 90% and 95% intervals; shading marks registered regions, dashes refutation limits, set by the main registration in the first row and by the second addendum below it. In ρ(V-scr) only the first row is registered; at $\varepsilon = 16/255$ the term, $+0.150$ [föy 2849], lies outside $\pm0.10$ [föy 1532]. ImageNetV2, descriptive uses image bootstraps.

Notlar:

- Daire log, baklava logit ölçeğidir; üçgenler tohumlardır. K-b CIFAR-100'de (C100, log) çürütülmüştür; ±0,10 bandı logit satırları için kayıtlı değildir. ImageNetV2 panelinde gölgeli alan karar değil beklentidir (ortalama için ≤ −0,10, Liu çifti için ≤ −0,20; föy 1938, 1939).
- Dört keşifsel ρ satırında yalnız %90 aralık vardır, çünkü `kesif_ek_okumalar.json` %95 aralık taşımaz.
- K-b CIFAR-10 log satırı iki panelde de görünür (+0,012; föy 1588); aynı kestirimdir.

## Ş3. `fig:protocol_sets`, dosya `fig14_protocol_sets`, çift sütun (eski `fig:protocol_settings` ile birleşik)

**Conditioning sets and measured asymmetry.** Bars give the CIFAR-10 images each protocol keeps (upper CNN→ViT); each set lies inside the one above. Setting panels share the rows and one scale: squares are means over three pairs with SD, ticks single pairs, grey rules steps, the first the identity term of Equation~\eqref{eq:raw_identity}. The last row is the spread.

Not: ölçüm PGD-10 iledir ve asimetri CNN→ViT eksi ViT→CNN farkıdır (puan); SVHN'de iki tohum çifti vardır, ortalama basılmaz. Yayılım, dört değerin en büyüğü ile en küçüğü arasındaki farktır ve çift başına hesaplanır. Şekilde basılı değerlerin föy satırları CIFAR-10 için 53-56 (kümeler ve asimetriler), 212, 214 ve 215 (basamaklar), yayılım için 163'tür.

## Ş5 bulgusu: hangi q değerleri 0,864 ortalamasına giriyor

"not set" diye işaretlenen Liu çiftinin q değeri (0,547) ortalamaya giriyor. Kaynak kayıt `results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json`, `b2.F_B2.K-a.sinama`: `n` = 3, `degerler` = 1,3641; 0,6824; 0,5468; `ort` = 0,8644; %90 aralık [0,126; 1,603] (föy 1945; çift değerleri föy 1930, 1931, 1932). Liu çifti dışarıda bırakılırsa iki Singh çiftinin ortalaması 1,023 olur; bu sayı föyde yoktur, yalnız denetim içindir ve metne girmemelidir.

Eşik q'ya değil G'ye konmuştur. Ana ön kayıt §5: "Payda kuralı: bir tohumda D_s ≤ 0,10 ise q_s anlamsızdır; bu durumda K-a kararsız sayılır, Holm ailesinde p = 1 ile kalır" (`raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md:60`; aynı kural B8 ve B9 için `ON_KAYIT_EK_B8_B10_2026-10-30.md:53`; föy 2528, 1926, 1945). Liu çiftinde G = 0,0999'dur (föy 1932). Kural q'yu hesaplamadan çıkarmaz, yorumlanmasını engeller ve K-a'yı kararsız bırakır; betik de böyle davranmıştır (`experiments/q1_konsey_ayrisim.py:542`).

Bu yüzden şekilde "not set" yerine değer yıldızla basıldı (0.547*) ve anahtar "registered limit on G, 0.10" ile "* G at or below 0.10: q not interpreted" oldu. Dipnotta 0,864 kalacaksa üç çiftin tamamının ortalaması olduğu ve yıldızlı çifti içerdiği söylenmelidir. Önerilen İngilizce cümle:

The mean covers all three pairs, including the starred one, whose gap of 0.0999 [föy 1932] triggers the registered denominator rule; under that rule K-a is undecided here and the mean of 0.864 [föy 1945] carries no decision.
