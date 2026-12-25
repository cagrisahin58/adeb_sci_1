# Metin revizyonu raporu (Metin kolu, 25.12.2026)

Bu dosya `02_birlesik_plan.md` planının metin tarafını izler ve her aşamada ilerletilir. Aşama 1 (taban ölçümü, D1-D12, föy M17) ve aşama 2 (kaynakça K1-K4, kısaltma, şekil birleştirmelerinin metin tarafı) bitmiştir. Aşama 3 (26 sayfaya iniş, son denetimler, altyazılar, D13, tam kapı zinciri) de bitmiştir ve 10-17. bölümlerde yazılıdır. Çürütücü ve dış konsey bulgularının kapanışı ile en son ölçümler 18-22. bölümlerdedir. 1-9. bölümler aşama 2 sonundaki durumu anlatır; sonradan değişen yerlerde ilgili bölüme gönderme vardır. 2. bölümdeki alıntılar aşama 1 sonundaki metne aittir; aşama 2'de kısaltılan yerler 7. bölümde yazılıdır. Kısaltmalar: 01-07 ve 04z `paper/manuscript/sections/`, main `paper/manuscript/main.tex`; Türkçe karşılıklar aynı değişikliği `paper/manuscript_tr` altında taşır.

## 1. Ölçümler

Ölçüm aracı `raporlar/hakem_2026-12-25/metin_olcum.py` (konteynerde, PyMuPDF ile). Yorumlar sayılmaz, matematik tek sözcük sayılır, şekil ve tablo ortamları düzyazıdan ayrılır. "Önce" sütunu b839fb3 kaydıdır.

| Ölçü | EN önce | EN aşama 1 | EN aşama 2 | TR önce | TR aşama 1 | TR aşama 2 |
|---|---|---|---|---|---|---|
| Toplam sayfa | 32 | 32 | 27 | 34 | 34 | 28 |
| Kaynakçanın bittiği sayfa | 32 | 32 | 27 | 34 | 34 | 28 |
| Sonuç bölümünün başladığı sayfa | 27 | 28 | 22 | 29 | 29 | 23 |
| Sonuç bölümünün bittiği, eklerin başladığı sayfa | 28 | 28 | 23 | 29 | 30 | 24 |
| Düzyazı sözcüğü, toplam | 16.766 | 17.335 | 13.164 | 15.087 | 15.560 | 11.664 |
| Altyazı sözcüğü, toplam | 1.986 | 2.016 | 1.887 | 1.997 | 2.013 | 1.817 |
| Özet (kapının sayımı) | 249 | 250 | 250 | 238 | 245 | 245 |
| Şekil / tablo | 19 / 15 | 19 / 15 | 16 / 15 | 19 / 15 | 19 / 15 | 16 / 15 |
| Atıf yapılan kaynak (.bib girdisi) | 80 (94) | 80 (94) | 91 (91) | 80 | 80 | 91 |

Bölüm başına düzyazı sözcüğü:

| Bölüm | EN önce | EN aşama 2 | Hakem hedefi (A+B) | TR önce | TR aşama 2 |
|---|---|---|---|---|---|
| I Giriş | 1.440 | 1.005 | | 1.275 | 861 |
| II İlgili çalışmalar | 1.124 | 1.006 | 695 | 1.022 | 880 |
| III Yöntem | 4.012 | 3.623 | 3.045 | 3.706 | 3.324 |
| IV Deneyler | 6.061 | 4.379 | | 5.418 | 3.857 |
| IV-K Hesaplama | 325 | 267 | | 295 | 239 |
| V Tartışma | 2.355 | 1.697 | 1.195 | 2.064 | 1.445 |
| VI Sonuç | 445 | 280 | | 398 | 245 |
| Ekler | 1.004 | 907 | | 909 | 813 |

Föy önce 3.239 satırdı (sha256 e46131ed2696a0b7...); aşama 1 sonunda 3.288 satırdır (sha256 170db3eddbc79200...).

Makalede ekler kaynakçadan önce gelir. Bu yüzden ekler ana gövdeden düşse de "kaynakçanın sonuna kadar" ölçüsünü azaltmaz; ana gövdenin ölçüsü bu nedenle Sonuç bölümünün bittiği sayfadır.

## 2. İçerik düzeltmeleri

### D1. Her-ikisi-doğru protokolündeki simetrik pay

Yeni keşifsel betik `experiments/q1_kesif_uc_terimli_ayrisim.py`, sonuç dosyası `results/q1/curutme_2026-11-07/uc_terimli_ayrisim.json` (`KESIFSEL_ON_KAYITLI_DEGIL: true`). Betik örnek bazlı kayıtları doğrudan okur, dondurulmuş betikleri içe aktarmaz; özdeşliği her tohum çiftinde 1e-9 içinde denetler; G ve ρ(V-scr) değerleri `her_ikisi_tutarli.json` ile en çok 3e-16 farklıdır.

| Veri | Protokol | G | Simetrik | Yönlü | Panel kayması | Simetrik/(simetrik + yönlü) |
|---|---|---|---|---|---|---|
| CIFAR-10 | hedef doğru | 0,389 | 0,365 | 0,025 | 0,000 | 0,936 |
| CIFAR-10 | tutarlı her ikisi doğru | 0,735 | 0,424 | 0,098 | 0,213 | 0,812 |
| CIFAR-10 | ön kayıt tanımlı | 0,735 | 0,520 | 0,216 | 0,000 | 0,707 |
| CIFAR-100 | hedef doğru | 0,431 | 0,362 | 0,069 | 0,000 | 0,840 |
| CIFAR-100 | tutarlı her ikisi doğru | 0,810 | 0,401 | 0,151 | 0,258 | 0,725 |
| CIFAR-100 | ön kayıt tanımlı | 0,810 | 0,515 | 0,295 | 0,000 | 0,635 |

Hakem raporundaki 0,812 ve 0,725 tutmaktadır. CIFAR-10'daki 0,346'lık artışın 0,213'ü panel kaymasından, 0,074'ü yönlü, 0,060'ı simetrik terimden gelir (hakemin 0,073 ve 0,059'u yuvarlama farkıdır). Ön kayıt tanımlı sürümde panel kayması sıfır olduğundan 0,707 ve 0,635 geçerlidir.

Metinde 04 (IV-H, "The headline also depends on the conditioning protocol") önce: "most of the growth is directional: q falls from 0.936 to 0.577". Sonra: "the remaining 0.213, most of the growth, is the panel shift. The symmetric part is 0.812 of the symmetric and directional parts together, against 0.936 under target-correct scoring, and 0.725 on CIFAR-100." Girişte (01, ikinci katkı) pay kalkmış, yalnız ρ = +0,188 kalmıştır.

Karar: IV-H'de üç terim ve pay verildi, girişte hiç verilmedi, çünkü açığın 0,39'dan 0,74'e çıkması açıklamasız kalırsa yanıltıcıdır; giriş için ise ρ yeter.

### D2. Artık farkının adı

Özet, giriş (üçüncü katkı), IV-I ve V-A'da "vulnerability-adjusted difference" ve "shrinks to" ifadeleri "residual difference" ve "differ in their mean residuals" oldu. IV-I'ye tek yerde şu eklendi: ortak uydurmanın artık ortalamaları aile ile ω ilişkiliyken farkı küçük gösterir, ω ile birlikte kestirilen aile terimi −0,043'tür, artık farkı H1'in düzeltilmiş hâli değildir (H1 iki hücre, G 15 model) ve bu modeller gürbüzlük ile aileyi ayıramaz. Kayıtlı hüküm ifadesi ve kural değişmedi.

### D3. Kaynak açığı şekli (fig7)

Föy 1930-1932 ve 1945: 0,864 = (1,364 + 0,682 + 0,547)/3, yani Liu çifti ortalamaya girmektedir; payda kuralı D ≤ 0,10 üzerinedir (Liu 0,0999). Altyazı önce: "below the registered floor q is not set". Sonra: "The registered floor of 0.10 applies to G and not to q: K-a gives no decision for a pair whose G does not exceed it, as for the Liu pair (G = 0.0999)." IV-F dipnotu üç q değerini ve kuralı açık yazar. Şekle dokunulmadı; birleştirilmiş yeni şekil ve altyazısı aşama 2'de karşılaştırılıp işlenmiştir (8. bölüm).

### D4-D12

| Kalem | Yer | Önce | Sonra |
|---|---|---|---|
| D4 | 04, IV-D köprü paragrafı | "This bridge ... is what H1 tests" | "H1 does not test the bridge; it contrasts V-scr with R224-scr ..." |
| D5 | 05, V-B | "rescored with Equation (7), their ... pair moves by −0.59 points" | "Equation (7) predicts that unconditioned scoring would move ... by −0.59 points ... under the assumption p = 1" |
| D6 | 04, IV-J ikinci, üçüncü, dördüncü ve beşinci paragraf | "Most of that range is arithmetic"; "The identity does not cover ..."; "the three protocols that the identity covers"; p = 0,877 ile 1,58 puan tek hedefte | yalnız hedef doğru ile koşulsuz arasındaki adım aritmetiktir; özdeşlik yalnız bu ikisini bağlar; 57/60 noktada her ikisi doğru değeri arada kalır; 0,877 standart WideResNet'e, 1,58 puan temiz ViT-Tiny'ye bağlandı |
| D7 | 03, III-J; 01, kayıt paragrafı | "extend the first seed ..."; görülen verinin kısmi listesi | ana kayıttan ve birinci ekten önce görülenlerin tam listesi (ön kayıt belgelerinin §1'leri), "extend these observations to full-sample matrices of three seeds and seven panel members" |
| D8 | 07, Ek C | "margins below the 0.18 to 1.83 points" | "margins within the 0.18 to 1.83 points ..., so neither endpoint is a sharp test" |
| D9 | 04, IV-A | "the factorization is exact, 85.78×0.442 = 37.93 ..." | her koşuda tam, yuvarlanmış ortalamalardan ≈ 37,9 ve ≈ 29,1; aşama 2'de cümle tümüyle kesildi |
| D10 | 03, III-C sonu (yeni kısa paragraf, iki cümle) | yoktu | iki tohum çifti, ε = 8/255 PGD-10, 26.032 test görüntüsü (föy 1346), 50 epok sınırı, 10 epok bütçe ısınması, çevirme kapalı, 2.000 görüntüde PGD-10 ile seçim |
| D11 | 01, 05 | "weak source" iki anlamda; "which the directional term bounds here" | bir kez tanımlandı; küçük ρ'nun kaynağa içkin katkıyı tek başına sınırlamadığı girişte ve V-A'da yazıldı; saldırı çıkarımı yumuşatıldı |
| D11 | 03, III-I | "The results below narrow it ..." | çıkarıldı |
| D11 | 04, Tablo 8 | Liu satırı iki kez | tek satır, A(σ; scr,Liu) adıyla |
| D11 | 04, Tablo 9, Şekil 8 ve 11 altyazıları | τ̄ çizgisi harfe biniyor | yeni `\simtc` makrosu (`macros_konsey.tex`); PDF'te doğrulandı |
| D11 | 04, Tablo 1 | son sütun aşırı geniş | `tabular*` ve tablo dışında dipnot; PDF'te doğrulandı |
| D11 | 05, sınırlılıklar | "Our leakage ablation" | ne yapıldığı tanımlandı; "weaker question" ifadesi kaldı |
| D11 | 03, III-J | −0,029 iki kez | ikisi de doğru: ek ön kayıt §1'de A için σ_T farkı −0,029 [−0,042; −0,014], G için artık farkı −0,029 [−0,045; −0,016]; değişiklik gerekmedi |
| D11 | 04, IV-D | H2 için Welch-Holm p yalnız ileride | havuzlanmış p'nin yanında 0,0415 (föy 3144, keşifsel) |
| D11 | 03, III-J | B2-B10 kodları tanımsız | blok adlarının yanına yazıldı; yeni şekillerde kodlar geçmediği için aşama 2'de metinden çıkarıldı |
| D12 | main, özet; 05, V-A | kapsam dağınık | özette tek kapsam cümlesi; V-A'da "Different" sözcüğünün okunuşuna tek cümle; başlık aynı |

Planda adı geçmeyen ama aynı okumalarda doğrulanan sekiz olgu düzeltmesi ve kanıtları aşağıdadır. Föy satırları `results/C1_REFERANS_FOYU.md` dosyasına aittir ve aşama 2'de yeniden açılarak okunmuştur.

| Yer | Düzeltme | Kanıt |
|---|---|---|
| 04, IV-B | Toplamsal bölüşümün +1,30 puanlık artığı yazıldı; önce yalnız +5,13 ve −2,03 veriliyordu | föy 390 (+5,13; −2,03; +1,30; iki terim +4,41'lik farkı artıkla birlikte verir) |
| 04, Tablo 2 (tab:pair_decomposition) | Potansiyel payı için "undefined" yerine "not reported" | föy 1577-1578: iki tohumda değer vardır (0,037 ve 1,896), yalnız payda sıfıra yakın olduğu için kararsızdır |
| 04, tab:panel_tests notu (K-c; aşama 1'de Tablo 4, şimdi Tablo 3) | Bootstrap'ta 284 yeniden çekim | föy 1595 (CIFAR-10) ve 1850 (CIFAR-100); raporlanma koşulu `raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md` satır 64 |
| 04, IV-D | "No ViT at native resolution was trained" yerine "The design has no ViT at native resolution" | föy 260-263: Ek A'da kullanılan yerel çözünürlüklü tek ViT kontrol noktası vardır |
| 05, sınırlılıklar | "Every model is trained" yerine "Every model we train" | föy 1905 ve model tablosu: ImageNetV2 modelleri dışarıdan alınmıştır ve ε = 4/255 bütçesiyle değerlendirilmiştir |
| 07, Ek C | L2'deki üçüncü öngörü için "cannot fail" yerine "nearly guaranteed", koşuluyla | makaledeki eq:raw_identity denklemi (eğim 1 − r olur, yalnız r hedefler arasında az değişirse); föy 1172 (eğim 0,914) |
| 04, IV-I | A bloğunda "the title stands" yerine bloğun yönlü terim hipotezinin karşılandığı | `ON_KAYIT_EK_CURUTME_2026-11-08.md` §5 (satır 61, karar kuralı); föy 2688 (+0,026 [−0,004; +0,056]) ve 2697 (hüküm: ρ satırı eşdeğer, σ satırı negatif; ikisi de metinde ve Tablo 8'de yazılıdır) |
| 03, III-J | Her ikisi doğru Mantel sınamasının kayıtlı çıktısı yok, sonradan keşifsel hesabı var | `results/q1_research/ONKAYIT_SAPMALAR.md` satır 60; `raporlar/konsey_2026-10-29/11_sonuc_b8_b10.md` §7 |

Karar: SVHN tarifindeki 50 ve 10 epok sayıları föyde olmadığı için `results/q1_research/E7_KOSUM_ONCESI_KONTROL.md` ve `Q1_ARASTIRMA_RAPORU.md` belgelerine KAYNAK yorumuyla bağlandı, çünkü bunlar tasarım sabitidir; değerler ayrıca eğitim günlükleriyle (`logs/Q1_svhn_at_*.log`) karşılaştırıldı ve tuttu.

Karar: üretilmeyen çözümlemeler paragrafında (03, III-J sonu) her ikisi doğru Mantel testinin sonradan keşifsel olarak yeniden hesaplandığı yazıldı, çünkü sapma kaydı (`ONKAYIT_SAPMALAR.md` satır 60) kayıtlı çıktının üretilmediğini ama keşifsel yeniden hesabın bulunduğunu söylemektedir. Değerleri föyde olmadığı için sayı verilmedi.

## 3. Föy M17

`scripts/build_reference_sheet.py` M15.1'deki dört pay satırının etiketine "(bu protokolde iki terimli pay tanimi gecersizdir, bkz. M17)" notunu ekler ve M16 ile Sabit dizgeler arasına M17 bölümünü üretir. Satır aralığı 3229-3277'dir (M17.1 değerleri 3240-3245, M17.2 değerleri 3254-3263, M17.3 değerleri 3272-3273). Diff doğrulaması: ilk 3.228 satırda yalnız 2919, 2920, 2924 ve 2925 değişmiş, hiçbir satır kaymamış, 49 satır eklenmiş, Sabit dizgeler bölümünün içeriği aynı kalmıştır. Bölüm başlığı 3229'dan 3278'e geçmiştir; iki dilde de metinde o satırlara FOY atfı olmadığından güncelleme gerekmemiştir.

## 4. Kapılar (aşama 1 sonu)

Sayı kapısı geçti (EN eksik 0; TR 38 eksik, hepsi önceden var olan ve yalnız bilgi veren satırlar). İddia kapısı geçti (45/45). Özet, TR ondalık, EN/TR ayna ve PDF render kapıları da geçti. PDF dizgi kapısı kaldı: 16. sayfa yalnız yüzen ögelerden oluştuğu için (Şekil 8, Tablo 5, Şekil 9) denetleyici tam genişlik tablonun satırlarını sol sütun taşması sayıyor ve sayfada 16,3 pt'lik dikey taşma var. Aşama 2'de düzen değişince bu durum kalkmıştır (9. bölüm). Kapı sabitlerinde değişiklik yapılmadı. Türkçe dosyalarda üslup taraması kesin ihlal bulmadı.

## 5. Kaynakça (K1-K4)

Künyeler Crossref ve arXiv arayüzlerinden, genel istemci adıyla ve e-posta parametresi olmadan doğrulandı. `atif-kontrol` becerisinin hazır betiği `bib_dogrula.py` istemci adında kullanıcının e-postasını gönderdiği için kullanılmadı. Toplam 13 girdi eklendi, 16 girdi silindi; .bib 94'ten 91'e indi ve hepsi iki dilde de anılmaktadır.

K1'deki altı cümle düzeltildi: `pinto2022impartial` (II-A), `tramer2020adaptive` (II-D), `zhang2023tgr` (V, sınırlılıklar), `zhao2025revisiting`, `hurley2009comparing` (Ek A) ve `chen2023understanding`. Hepsinde iddia kaynağın kendi söylediği kapsama çekildi.

| Kalem | Girdi | Yer | Dayanak |
|---|---|---|---|
| K2 | `muller2021trivialaugment` | III, tasarım | künye doğrulandı |
| K2 | `schuirmann1987comparison` | III, eşdeğerlik sınaması | künye doğrulandı |
| K2 | `mcnemar1947note` | IV-A | DOI 10.1007/BF02295996 |
| K2 | `efron1979bootstrap` | III, bootstrap | DOI 10.1214/aos/1176344552 |
| K3 | `hwang2024similarity`, `maho2023choose` | II-B (yeni paragraf), hwang ayrıca V-A | tam metin okundu |
| K3 | `west2026adversarial`, `klause2025exploring` | IV-I, gradyan bloğu | tam metin okundu |
| K3 | `wang2024revisiting` | V | tam metin okundu |
| K3 | `li2023efficacy` (arXiv 2310.11597) | II, V | tam metin okundu |
| K3 | `bartoldson2024adversarial` | II | özet okundu |
| K3 | `hofman2023preregistration` | III | özet okundu |
| K3 | `aldahdooh2026adversarial` | I, V | künye Crossref'te doğrulandı; o aşamada dergi özeti açılamamıştı, sonra okundu (11. bölüm) |

Hâlihazırda kaynakçada bulunan `mo2022adversarial` V. bölümde ek bir cümlede de kullanıldı (ImageNet-21k ön eğitiminin kazanç vermediği; kaynağın 3.1. bölümü okundu).

Bu paragraf aşama 2'ye aittir; dergi özeti sonradan okunmuştur (11. bölüm). Aldahdooh ve arkadaşlarının dergi sayfası açılmadı ve özet açık dizinlerde yoktu. Metindeki cümle, aynı yazarların 2021 ön baskısındaki ifadeye (arXiv 2106.03734) ve atıf denetçisinin dergi özetini okumasına dayanmaktadır. Gönderimden önce dergi sürümünün bir kez açılıp okunması gerekir, çünkü cümle bizim bulgumuzun tersini söyleyen bir sonucu anmaktadır.

K4'te silinen 14 girdi: wang2020improving, tramer2018ensemble, guo2018countering, cohen2019certified, zagoruyko2016wide, xie2020adversarial, paul2022vision, moosavi2017universal, zhu2024enhancing, lyu2024adaptive, chalasani2020concise, tsipras2019robustness, fu2022patchfool, gu2022vision. Cümleleri kesildiği için wu2020skip ve xie2020intriguing de silindi.

Önerilip eklenmeyenler: Holm 1979 (Crossref'te kayıt bulunamadı), Hoyer 2004 ve Jones 2022 (yayımcı sayfaları var, DOI ya da arXiv kimlikleri yok; kural gereği alınmadı), 2311.06423 ve 2501.01015 (gerçek kaynaklar, destekleyecekleri cümle yok), Bradley-Terry ve Bai 2022 (gerek görülmedi), yazar adı yanlış verilen Fourier önerisi ile Aldahdooh 2021 (planda reddedildi). Karar: Jones 2022 iletişim boşluğu tartışmasını desteklese de alınmadı, çünkü bağlayıcı kural kimliği doğrulanmayan kaynağı dışarıda tutmaktadır; üst oturum PMLR sayfasını yeterli kimlik sayarsa tek cümleyle eklenebilir.

## 6. Şekiller ve altyazılar

Üç şekil ortamı kalktı ve atıfları birleşik şekillere yönlendirildi: kayıt zinciri `fig:registry_map`'e, ikinci ekin duyarlılık şekli `fig:estimates_forest`'e, protokol ayarları `fig:protocol_sets`'e. Şekil sayısı 19'dan 16'ya indi; içerik birleşik şekillerde durmaktadır, hiçbir şekil ek dosyaya atılmamıştır. `paper/figures_v3/altyazi_birlesik_2026-12-25.md` dosyasındaki beş altyazı taslağı, beş görüntü tek tek açılıp karşılaştırıldıktan sonra iki dile işlendi: `fig1_study_overview`, `fig5_registry_map`, `fig7_source_gap_split`, `fig12_estimates_forest`, `fig14_protocol_sets`. Şekiller sonradan ikinci kez değiştiği için altyazıların son durumu 13. bölümdedir.

Karar: V-scr+ tekrarının temiz doğrulukları (83,05; 81,55; eşik 88,00) altyazıya yazılmadı, çünkü hem şeklin içinde hem IV-I metninde vardır.

## 7. Kesimler

Hakem listesinden uygulananlar: A3-A26 ile B10-B15. B8 ve B9'daki iki tablo silinmedi, eke taşındı (`tab:external_pool` Ek D'ye, `tab:attack_side` Ek A'ya). A1, A2, B3 ve B4 şekil kolunun birleştirmesiyle karşılandı; A1'in şekli A2'nin şekline katıldı, ikisi de silinmedi. B1'in şekli de aynı yolla `fig:registry_map` içindedir.

Uygulanmayanlar: B2, B5, B6, B7 ve C1-C5. Karar: bunlar şekil ya da tablo çıkarmayı gerektirir ve kullanıcı şekillerden vazgeçilmemesini, sayfanın metinden kazanılmasını istemiştir.

Hakem listesinin dışındaki ek kesimler aşağıdadır. Son sütun, çıkarılan bilginin hâlâ nerede bulunduğunu gösterir.

| No | Yer | Ne çıktı | Bilgi nerede kaldı |
|---|---|---|---|
| E1 | I, II | Komşu paragraflar birleşti | içerik aynı |
| E2 | III-E | Maskelerin ikinci açıklaması | protokol kümeleri şekli |
| E3 | III-I | Aralık karşılaştırma cümlesi | Tablo 8 notu |
| E4 | IV-B | Görüntü bootstrap cümlesi; masa çözümlemesinin σ değerleri | Tablo 2 notu; ilgili tablo |
| E5 | IV-C | K-c'de hücreler arası keşifsel benzerlikler; panel üyesi seçimini taşıyan keşifsel aralık | benzerliklerden sınırlayıcı olanlar aşama 3'te IV-C'ye döndü (11. bölüm); aralık föyde |
| E6 | IV-C, IV-D | z değerleri | p değerleri ve aralıklar metinde, z föyde |
| E7 | IV-J | Sekiz modelli havuzun eğimleri, 3,91 puanlık fark, MI-FGSM denetimi | föy; seçim kuralı ve −2,16 ± 0,93 Ek B'de |
| E8 | IV-H | H1 ve H2'nin h ölçeğindeki değerleri | aşama 3'te IV-H'ye geri kondu |
| E9 | IV-I | G bloğunun −0,15 eşiğinin metindeki tekrarı | Tablo 8 |
| E10 | IV-I | V-scr+ tekrarının öyküsü sıkıştırıldı | eşik, iki doğruluk ve kestirim çıkmadığı metinde |
| E11 | V-A, V-D | Bulguların yinelenen okunuşu | IV. bölüm |
| E12 | IV-K | Kısa paragraflar birleşti | içerik aynı |
| E13 | Tablo ve şekil altyazıları | tab:pair_decomposition, tab:cells, tab:mantel, tab:addendum_blocks, fig:addendum_sigma_omega kısaldı | metin ve tablo notları |
| E14 | III-J | B2-B10 blok kodları | blok adları metinde |

E5, E7 ve E8 ile çıkan keşifsel sayılar artık yalnız föyde ve sonuç dosyalarındadır. Bunların hiçbiri kayıtlı bir hükmün dayanağı değildir. Olumsuz ya da sınırlayıcı sonuçlar ana metinde durmaktadır: K-b'nin CIFAR-100'de yinelenmemesi, H3'ün dar okunması gerektiği, ikinci ekin kararsız ya da betimsel kalan blokları, V-scr+ tekrarının temiz doğruluk eşiğini geçememesi ve sınırlılıklar listesi. Tohumların neredeyse yineleme olduğunu söyleyen sınırlılık cümlesi önce kesilmiş, içerik kaybı sayıldığı için geri konmuştur. "Weak source" tanımı girişte ve V-A'da durmaktadır.

Karar (aşama 2, sonradan aşıldı; bkz. 10. bölüm): 27 sayfada duruldu, çünkü 26 için yaklaşık 0,8 sayfa (yaklaşık 850 sözcük) daha gerekmektedir ve kalan metin adayları yöntemin yeniden üretilebilirliğini ya da ön kayıt beyanlarını inceltmektedir.

## 8. Kalan en büyük kesim adayları

| Aday | Yaklaşık kazanç | Bedel |
|---|---|---|
| Tablo 14, basit etkiler (C5) | 8 cm | H3'ün dar okuması IV-D'de kalır |
| Ek A'nın iki tablosu (B5'in tablo kısmı) | 15-20 cm (tahmin) | davranışsal okumaların değerleri ana PDF'ten çıkar |
| Şekil 14, `fig:spread_clean_gap` (B6) | 18 cm | şekil gider, kullanıcı kararı gerekir |
| Şekil 9, `fig:attack_side` (B7) | 10 cm | şekil gider, kullanıcı kararı gerekir |
| II. bölüm | yaklaşık 310 sözcük | yeni eklenen kaynakların bağlamı daralır |
| III. bölüm, özellikle ön kayıt anlatımı | yaklaşık 580 sözcük | beyan ayrıntısı eke gider |
| V. bölüm | yaklaşık 500 sözcük | sınırlılıkların açıklaması daralır |

## 9. Kapılar (aşama 2 sonu)

İki dilde de latexmk hatasız bitti; tanımsız atıf ve başvuru yoktur. Kalan taşma uyarıları sınıf dosyasından gelen ve revizyondan önce de var olan satırlardır (çıktı sırasında 505,12 pt uyarısı ve main.tex 147. satırda iki kez 9,27 pt). Aşama 1'de görülen 16,3 pt'lik dikey taşma ile Türkçedeki 18,07 pt'lik taşma kalkmıştır.

| Kapı | Sonuç |
|---|---|
| Sayı (EN ve TR, manşet dahil) | geçti; EN 123 grup, eksik 0; TR 122 grup, 35 bilgi satırı (aşama 1'de 38) |
| İddia | geçti |
| Özet uzunluğu | geçti |
| TR ondalık yazımı | geçti |
| EN/TR ayna | geçti |
| PDF render | geçti |
| PDF dizgi | geçti |

Dizgi kapısı ara derlemede 19. sayfada takıldı: denetleyici, tam genişlik tablonun sütun sonuna yakın biten kısa satırını gövde metni sayıyordu. Tablo 8'in altyazısı ve bir hücresi kısaltılınca geçti; kapı sabitlerine dokunulmadı. Üslup taraması son Türkçe düzenlemelerden önceki turda sekiz dosyada kesin ihlal bulmadı, son hâl aşama 3'te yeniden taranacaktır.

Kayıt için not: föy M17'nin kaynağı olan `results/q1/curutme_2026-11-07/uc_terimli_ayrisim.json` ile onu üreten `experiments/q1_kesif_uc_terimli_ayrisim.py` o sırada git kaydında değildi; 25.12.2026 kayıtlarında (c0db7fd, 40804be) bulunup bulunmadığı kayıt öncesi listeden denetlenmelidir.

Aşama 2'de koşulmayanlar (hepsi sonra koşuldu, 16. bölüm): `scripts/kapilar.sh` zincirinin tamamı, öz sınama, bildiri ve gönderim kapıları. Hepsi aşama 3'tedir. Geçici görüntü klasörü `logs/_kisalt_gecici` aşama 3 sonunda silinecektir.

## 10. Aşama 3: 27 sayfadan 26 sayfaya

Bu aşama iki oturumda yapılmıştır. İlk oturum 25.12.2026 04:05'te bilgisayarın yeniden başlamasıyla kesilmiş, metni 26 sayfaya indiren kesimler kesintiden önce bitmiştir (kayıtlar c0db7fd ve 40804be). İkinci oturum yarım kalan denetimleri kapatmış, yedi içerik eksiğini gidermiş ve bunun açtığı bir sayfalık taşmayı yinelenen cümleleri keserek geri almıştır. Birinci oturumun kesimleri oturumun kendi düzenleme betiklerinden (yedi dosya, her değişiklik eski ve yeni metniyle), ikincininkiler git farkından çıkarılmıştır. Türkçe metin aynı kesimleri taşır.

### 10.1. Birinci oturumun kesimleri

| No | Yer | Ne çıktı | Bilgi nerede kaldı |
|---|---|---|---|
| G1 | II-B | Kaynak ana etkisinin özdeşlikteki yeri; "parametresiz özdeşlik" cümlesi | Önerme 1(d) ve III-E |
| G2 | II-C | Transfer matrisinin tanım cümlesi; Smouse ile artık istatistiği bağı | III-H |
| G3 | II-D | "Her çalışma kendi kümesini belirtir" yan cümlesi | aynı cümlenin atıfları |
| G4 | III-C | Eski çiftin sızıntısız protokolden önceye ait olması | sayılarının girmediği aynı cümlede |
| G5 | III-F | XCiT panelinin temsil sınırı | V-D'ye taşındı, tam hâliyle |
| G6 | III-F, IV-F | ImageNetV2 mimarilerinin farkı; ortak ön işleme hattının ikinci anlatımı | V-D; Tablo 6 altyazısı |
| G7 | III-H | Demontis'in simetrik etkeni | II-B |
| G8 | III-I | İkinci ek aralıklarının koşu değişimini taşımaması | Tablo 8 notu |
| G9 | V-B | Çift düzeyindeki +0,115 artığının yorumu (paragraf silindi) | IV-B'de tek cümle |
| G10 | IV-C | İki aralık türünün zıt yönde hata yapması | koşu bileşeninin küçük kestirilmesi V-D'de, görüntülerin sabit tutulması Tablo 3 altyazısında |
| G11 | IV-D | Mimari basit etkileri (+0,070 ve −0,064) ve −0,104 karşıtlığının iki aralığı | Tablo 13 |
| G12 | IV-F | Dört dönüştürücünün ρ aralığı, Singh CNN'lerinin negatif olması | Tablo 6 |
| G13 | IV-G | Çift türüne göre hizalanma sıralaması | Tablo 7 alt bloğu |
| G14 | IV-H | Üç XCiT'e karşı +0,213; hedef doğru protokolünün neden birincil olduğu | IV-I (A bloğu); III-G |
| G15 | IV-D | Duyarlılıkların ikinci sayımı (bütçe, son kontrol noktası, üç üyeli panel) | Tablo 9 ve 14, IV-I, V-D |
| G16 | IV-E | Çapraz uydurmalı seçimin ikinci tarifi | III-B |
| G17 | IV-J | h ölçeğinde protokol seçimi yalnız hedef potansiyelini oynatır | Önerme 2 |
| G18 | IV-K | AutoAttack bileşenleri; ikinci ekin bekleme ve kesinti öyküsü | III-B; III-J sapma beyanı |
| G19 | V-A | Her ikisi doğru okumasının ve XCiT sonucunun yinelenmesi, saldırı çıkarımının uzun hâli, ImageNet çiftlerinin durumu | IV-H, IV-I, IV-F |
| G20 | V-C | WideResNet'in %62,76'sının yorumu; başlatma karışması | değer Tablo 1'de; başlatma aynı paragrafta kısa hâliyle; yorum kalktı |
| G21 | V-E | Normalizasyon hücresi ve PGD yolu boyunca hizalanma önerileri | kalktı (gelecek iş önerisi, sonuç taşımaz) |
| G22 | VI | 4/255 için keşifsel okuma; eğitim veri kümelerinin sayımı | V-A; V-D |
| G23 | Ek A | İki gradyan tablosu tek tablo oldu; CLS kaymasının yama ortalamasının üç katı olması | Tablo 10; değerler Şekil 16'da |
| G24 | Ek A | TGR ile MI-FGSM'in eski karşılaştırması (12,70 ve 15,71) | aynı yöndeki sonuç IV-E ve Şekil 9'da; sayılar yalnız föyde |
| G25 | Ek B, C | χ² aralığı ayrıntısı; altı yönün WideResNet hedefini paylaşması | oranın kanıt sayılmadığı Ek B'de; yedi farklı hedef hatası Ek C'de |
| G26 | references.bib | Dergi ve bildiri adları IEEE kısaltmasına çekildi, yayıncı alanları çıktı | künyeler aynı |

Aşama 2'de çıkan iki bilgi bu oturumda geri konmuştur: H1 ve H2'nin h ölçeğindeki değerleri (−0,134; +0,094; IV-H) ve kayıtlı blokların hücre ve model çifti sayıları (IV-K). İkincisi eski kayıt zinciri şekliyle birlikte metinden düşmüştü.

### 10.2. İkinci oturumun eklemeleri ve onları karşılayan kesimler

Denetimde eksik bulunup iki dile konanlar aşağıdadır.

| Yer (EN) | Ne eklendi ya da düzeltildi | Neden | Kaynak |
|---|---|---|---|
| 01:39 | Üç davranışsal okuma için IV-E atfı | TGR okuması Ek A'dan çıkınca atıf yalnız iki okumayı gösteriyordu | IV-E, Ek A |
| 03:303 | Ana kayıttan önce görülenlere kısa eğitilmiş tasarım hücrelerinin küçük matrisleri ve AutoAttack denetimi | liste eksikti | ana ön kayıt §1 |
| 03:313 | "Üretilmeyen çözümlemeler" paragrafı ikiye ayrıldı: sonradan hesaplananlar ve hiç hesaplanmayanlar | eski metin ikisini karıştırıyordu ve Şekil 5'in kartlarıyla çelişiyordu | `ONKAYIT_SAPMALAR.md` (31.10.2026, madde 4), `11_sonuc_b8_b10.md` §0 ve §7, `06_sekil_curutucu.md` |
| 04:113 | K-c'nin dönüştürücü ailesi hakkında bir şey göstermediği (−0,798'e karşı −0,842 ve −0,787) | sınırlayıcı okuma E5 ve G10 ile bütünüyle kalkmıştı | föy 3022, 3029, 3030 |
| 04, IV-G | "Two exploratory checks" yerine tek denetim | ikinci denetim kesilmişti | |
| 05:37 | Aldahdooh cümlesine "on ImageNet images" | kapsam | dergi özeti |
| 07:73 | Son blok kaymasının yanıltılan ve yanıltılmayan görüntüleri ayırmaması (p = 0,20 ve 0,080) | olumsuz sonuç aşama 2'de kayıtsız çıkmıştı | föy 1138, 1139 |

Bu eklemeler metni 27 (TR 28) sayfaya çıkarmıştır. Geri kazanım için kesilenler:

| No | Yer | Ne çıktı | Bilgi nerede kaldı |
|---|---|---|---|
| H1 | III, giriş | Bütün karar kurallarının önceden kaydedildiği cümle | III-J |
| H2 | III-D | V-scr+ tarifinin amacı | IV-I, B bloğu |
| H3 | IV-C | Hiyerarşik bootstrap'in hiçbir kararı değiştirmediğini söyleyen tek cümlelik paragraf | Tablo 3 satırı ve notu, III-J (sonradan üretildi), V-D |
| H4 | IV-D | H1'in nedeni belirlemediği cümlesi iki yerdeydi | alternatif açıklama paragrafının ilk cümlesi |
| H5 | IV-G | Tablo 7 alt bloğuna gönderme | tablo altyazısı |
| H6 | Tablo 8 altyazısı | Blokların Holm ailesine girmediği | III-I |
| H7 | VI | ImageNet ölçeğinde açık soru | V-A ve V-E |
| H8 | TR ekler, V, VI, IV-H | Yirmiye yakın cümle ve altyazı kısaltıldı (yeni Şekil 5 3,8 mm uzun olduğu için ikinci bir geçişle), bilgi çıkmadı | aynı yerde |

Tartışma başlığı 19. sayfanın dibinde yalnız kaldığından İngilizce metne sayı taşımayan bir sayfa kırma tercihi (`\filbreak`) konmuştur. Tablo 9'un ortamı kaynakta beş paragraf yukarı alınmıştır, çünkü tablo 20. sayfaya kaydığında dizgi kapısı kalıyordu; tablonun içeriği ve numarası aynıdır.

### 10.3. Hakem listesinden uygulananlar ve bilginin yeri

7. bölümde yalnız kalem numaralarıyla anılan kesimlerin karşılığı aşağıdadır. Satır numaraları hakem raporundaki eski sürüme aittir.

| Kalem | Ne çıktı | Bilgi nerede kaldı |
|---|---|---|
| A3-A5 | V-A'da bulgu özeti, Önerme 1 ve çift ayrışımı yinelemesi, protokol ve saldırı tekrarı | IV-B ile IV-I arası, Önerme 1 |
| A6 | Sınırlılıklarda sonuç sayıları ve V-scr+ öyküsü | sınırlılığın kendisi V-D'de, sayılar IV-H ve IV-I'de |
| A7, A8 | Raporlama, gelecek iş ve sonuçta yineleme | IV-J; özet ve V-A |
| A9-A11 | Girişte sınır paragrafı, kayıt ayrıntısı, katkılardaki yan sayılar | IV-C, IV-D, IV-H, IV-J, III-J |
| A12-A15 | IV-H'nin kapanış paragrafı, Tablo 3'ün metinde okunması, ayrıştırma gerekçesi | V-A; Tablo 3; Şekil 6; Önerme 1 |
| A16-A18 | V-scr+ öyküsünün üç kopyası, ikinci ek girişi, Tablo 7'nin metinde okunması | tam öykü IV-I'de, sapma beyanı III-J'de; Tablo 7, 8, 9 |
| A19, A20 | Özdeşliğin yeniden anlatılması, yol gösterici cümleler | III-G; ilgili tablolar |
| A21-A24 | Yöntem ve ilgili çalışmalarda yinelenen açıklamalar, süre ve varyans tekrarı | II-C, II-D, III-E, III-G, IV-K, Ek B |
| A25, A26 | Uzun altyazılar; yinelenen Liu satırı; Tablo 8'deki H1 satırları | metin; Tablo 6 ve 9 |
| B10, B11 | Kayıt, istatistik, tarif ve panel ayrıntısının sıkıştırılması | beyanların özü III-J'de, tarif Şekil 2'de, üyeler Şekil 4'te |
| B12 | İlgili çalışmalarda açıklama cümleleri | atıflar duruyor, açıklamaların bir kısmı kalktı |
| B13, B14 | Keşifsel duyarlılığın yan sayıları | S1-S7 sonuçları metinde; dolaşım RMS'i (0,022), serbest eğim (0,950), ortak epok farkları ve Welch-Holm p'lerinden H1 ile H3'ünkiler yalnız föyde |
| B15 | İkinci tur sıkıştırma | içerik aynı |
| B8, B9 | Havuz tablosu ve saldırı tarafı tablosu | Tablo 12 ve Tablo 11 olarak eklerde |

## 11. Kesinti sonrası doğrulama

| Konu | Hüküm | Kanıt |
|---|---|---|
| Aldahdooh cümlesi | yapılmıştı; bu oturumda kaynağıyla doğrulandı, kapsam sözü eklendi | 01:14, 05:37 |
| E5, E7, E8 denetimi | yapılmamıştı; yapıldı, bir kalem (E5) geri kondu | 04:113; aşağıdaki açıklama |
| Türkçe üslup taraması | son hâl için yapılmamıştı; yapıldı | sekiz dosyada kesin ihlal 0 |
| logs/_kisalt_gecici | duruyordu; silindi | klasör yok |
| Gönderim malzemeleri (D13) | büyük ölçüde yapılmıştı; kalan beş yer düzeltildi | 14. bölüm |
| Eski Şekil 6'dan çıkan içerik | hücre sayıları ve süreler vardı; görülen veri listesi ve hesaplanmayanlar paragrafı eksikti | 03:303, 03:313, 04z:16, 04z:24 |

Aldahdooh ve arkadaşlarının dergi özeti Semantic Scholar kaydından okunmuştur ve "Black-box attacks created with ViTs transfer to CNNs, but not the other way around" cümlesini aynen taşır. Metindeki cümle bu özetle örtüşmektedir. Dergi sürümünün tam metni okunamadı: yayımcı sayfası yanıt vermedi, scite'ta metin yok, Crossref kaydında özet yok, OpenAlex açık kopya göstermiyor. 2021 ön baskısının 4.6 bölümü bulgunun sorgu tabanlı RayS ve Square saldırılarına ve çekişmeli eğitilmemiş ImageNet modellerine ait olduğunu söyler; bu ayrıntı ön baskıya dayandığı için metne konmamıştır. 5. bölümdeki "özet açılamadı" kaydı böylece geçersizdir.

E5'te çıkan üç şey denetlendi. Hücreler arası benzerlikler K-c'nin bir aile özelliği olarak okunmasını sınırlayan tek dayanaktı ve geri kondu. Panel üyesi seçimini taşıyan aralık ([−0,031; +0,055] ve [−0,411; −0,317]; föy 3128, 3130) kararları destekleyen bir okumadır; ResNet-18 ağırlığı sınırlılığının metindeki dayanağı Tablo 14'tür. E7'deki havuz eğimleri, dört protokollü yayılımın temiz farkı izlemediği okumasını yineler; bu okumanın dayanağı 60 çift üzerindeki +0,092 eğimi olarak IV-J'de durur. MI-FGSM denetimi işareti doğrulayan bir okumadır, 3,91 puanlık fark Şekil 13'te basılıdır. E8'in değerleri metne dönmüştür, bu kalem artık kesim değildir.

Şekil 5'ten çıkan içeriğin metindeki yeri şöyledir. Ana kayıttan ve birinci ekten önce görülenler 03:303'te, ikinci ekten önce bilinenler ile A ve G bloklarının deneme değerleri 03:306'da yazılıdır. Hücre, model ve çift sayıları 04z:16'da (föy 2631-2636, 1970, 1972, 1974), süreler 04z:24'tedir (21,7 ve 17,79 saat; föy 1315, 1316, 1470). `fig:prereg_chain`, `fig:addendum_sensitivity` ve `fig:protocol_settings` etiketleri yalnız yorum satırlarında geçer; Şekil 1'in (e) paneline atıf yoktur.

## 12. Yeni kaynaklar ve silinenler

| Anahtar | Yer (EN) | Yer (TR) | Taşıdığı cümle | Kaynak nereden okundu |
|---|---|---|---|---|
| muller2021trivialaugment | 03:118 | 03:113 | V-scr+ tarifinde RandAugment yerine TrivialAugment | künye (Crossref) |
| schuirmann1987comparison | 03:268 | 03:263 | eşdeğerlik iki tek yönlü testle sınanır | künye (Crossref) |
| mcnemar1947note | 04:52 | 04:52 | görüntü bazında eşleştirilmiş McNemar testi | künye (Crossref) |
| efron1979bootstrap | 03:219 | 03:214 | sabit kontrol noktalarında yüzdelik bootstrap | künye (Crossref) |
| hwang2024similarity | 02:38, 05:26 | 02:36, 05:27 | iki yönün ortalama transferinin logaritması; mimari farkı benzerliği eğitim farkından çok düşürür | tam metin |
| maho2023choose | 02:38 | 02:36 | transfer, hedefin kara ve beyaz kutu bozulma eğrileri arasında | tam metin |
| west2026adversarial | 04:512 | 04:512 | CKA ile transfer çoğu derinlikte pozitif, geç bir aşamada ters | tam metin |
| klause2025exploring | 04:512 | 04:512 | standart CNN'lerde tutarlı korelasyon yok | tam metin |
| wang2024revisiting | 05:37 | 05:38 | ViT-L/16'da ImageNet-21k ile çekişmeli eğitim gürbüzlüğü artırır | tam metin |
| li2023efficacy | 02:38, 05:37 | 02:36, 05:38 | kaynak ve hedef olarak transfer için iki ayrı puan; ters yönü bildirenler | tam metin (arXiv 2310.11597) |
| bartoldson2024adversarial | 02:19 | 02:19 | RobustBench CIFAR-10 sıralamasının ilk modeli | özet |
| hofman2023preregistration | 03:299 | 03:294 | ön kaydın veriye bağlı kararlara karşı önerilmesi | özet |
| aldahdooh2026adversarial | 01:14, 05:37 | 01:14, 05:38 | ViT'te üretilen kara kutu saldırıları CNN'lere geçer, tersi geçmez | dergi özeti (Semantic Scholar) ve 2021 ön baskısı; dergi tam metni okunamadı |

Okuma düzeyleri ilk on iki satırda önceki oturumun kaydıdır, bu oturumda yalnız Aldahdooh yeniden açılmıştır. Silinen on altı girdi: wang2020improving, tramer2018ensemble, guo2018countering, cohen2019certified, zagoruyko2016wide, xie2020adversarial, paul2022vision, moosavi2017universal, zhu2024enhancing, lyu2024adaptive, chalasani2020concise, tsipras2019robustness, fu2022patchfool, gu2022vision, wu2020skip, xie2020intriguing.

## 13. Altyazıların son durumu

Altyazılar PNG'lerle ve güncel taslaklarla karşılaştırılmıştır. Şekil kolu bu sırada çalışmayı sürdürdüğü için fig12 iki kez daha değişmiştir; son görüntüsü (15:10) yeniden açılıp altyazı ona göre yazılmıştır.

| Şekil | Yer (EN; TR) | Ne değişti |
|---|---|---|
| fig5_registry_map | 03:280; 03:275 | Alt kartlar artık şekildeki üç adla anlatılır (sonradan hesaplananlar, hesaplanmayanlar, sapmalar ve 3 Aralık tekrarı). Önceki altyazı "sonuçlardan sonra eklenen" ve "üretilmeyen" diyordu ve şekille çelişiyordu |
| fig7_source_gap_split | 04:158; 04:159 | Değişmedi. Sınırın G'ye konduğu, yıldızlı Liu çiftinin q değerinin yorumlanmadığı yazılıdır. Dipnot üç q değerini ve 0,864'ü birlikte verir (föy 1930-1932, 1945) |
| fig12_estimates_forest | 04:439; 04:440 | Gri (öngörülen büyüklük) ile bej (H3 ve K-b'nin eşdeğerlik bandı) ayrıldı, H1 ve H2'de çürütme sınırının ilk satırda ana kayda, altta ikinci eke ait olduğu ve ImageNetV2'nin karar kuralı taşımadığı yazıldı. Eski altyazı bütün gölgeleri kayıtlı bölge sayıyordu |
| fig14_protocol_sets | 04:599; 04:599 | Değişmedi, şekille tutuyor |
| fig1_study_overview | 03:35; 03:30 | Değişmedi; (e) paneli anılmıyor |

Taslakla şekil arasında bir çelişki bulunmuş ve gün içinde kapanmıştır. Şekil 5'in "Registered, not computed" kartı ImageNetV2 için dört çözümleme yazıyordu; bunlardan biri olan w ile RobustBench AutoAttack dökümü üretilmiştir ve makalede Tablo 6'dır. Şekil ayrıca ImageNetV2 satırlarında kaydı olmayan bir eşdeğerlik bandı çiziyordu. Şekil kolu düzeltilmiş şekli kurmuştur (üç çözümleme, bant yok; son kurulum 15:23, kalite denetimi geçti); son PNG açılıp altyazı ve 03:313 ile karşılaştırılmış, ikisi de tutmuştur.

## 14. Gönderim malzemeleri

`highlights.txt` madde 5, protokol yayılımını koşu değişimiyle oran kurmadan verir ve üç koşuyla bu oranın kanıt sayılmadığını söyler; Ek B ile uyumludur. İç notta "adjusted difference" sözü "residual difference" olmuştur. `cover_letter.tex` 26 sayfayı, ana metnin 22. sayfada bittiğini, üç kayıtlı aşamayı, olumsuz sonuçların tam raporunu ve 16 şekli üç cümlede gerekçelendirir; metni değişmemiş, PDF yeniden derlenmiştir. `declarations.txt` 3. maddesi sonradan hesaplanan ve hiç hesaplanmayan çözümlemeleri ayrı anar. `pre_submission_checklist.md` 26 sayfa, 16 şekil, 14 tablo ve 91 kaynağı, derginin 20 sayfa önerisini ve iade kuralını taşır; dosya tarihleri ve TODO maddesi güncellenmiştir.

## 15. Son ölçümler

| Ölçü | EN önce (b839fb3) | EN son | TR önce | TR son |
|---|---|---|---|---|
| Toplam sayfa | 32 | 26 | 34 | 27 |
| Kaynakçanın bittiği sayfa | 32 | 26 | 34 | 27 |
| Sonuç bölümünün bittiği, eklerin başladığı sayfa | 28 | 22 | 29 | 23 |
| Düzyazı sözcüğü, toplam | 16.766 | 12.501 | 15.087 | 11.079 |
| Altyazı sözcüğü, toplam | 1.986 | 1.872 | 1.997 | 1.806 |
| Özet | 249 | 250 | 238 | 245 |
| Şekil / tablo | 19 / 15 | 16 / 14 | 19 / 15 | 16 / 14 |
| Atıf yapılan kaynak | 80 | 91 | 80 | 91 |

| Bölüm | EN önce | EN son | TR önce | TR son |
|---|---|---|---|---|
| I Giriş | 1.440 | 988 | 1.275 | 850 |
| II İlgili çalışmalar | 1.124 | 936 | 1.022 | 819 |
| III Yöntem | 4.012 | 3.594 | 3.706 | 3.326 |
| IV Deneyler | 6.061 | 4.149 | 5.418 | 3.635 |
| IV-K Hesaplama | 325 | 287 | 295 | 260 |
| V Tartışma | 2.355 | 1.452 | 2.064 | 1.240 |
| VI Sonuç | 445 | 242 | 398 | 212 |
| Ekler | 1.004 | 853 | 909 | 737 |

## 16. Kapılar (son hâl)

İki dil sıfırdan derlenmiştir (`latexmk -C`, sonra tam derleme). Tanımsız atıf ve başvuru yoktur. İngilizcede sınıf dosyasından gelen iki eski yatay taşma uyarısı sürer, son derlemede yeni taşma yoktur.

| Kapı | Sonuç |
|---|---|
| Öz sınama | geçti, 19 sınamanın 80 bozması yakalandı |
| Sayılar | geçti, EN eksik 0; TR'de 34 bilgi satırı (aşama 2'de 35) |
| İddialar | geçti |
| Özet | geçti |
| TR ondalık yazımı | geçti |
| Bildiri tutarlılığı | geçti |
| EN/TR ayna | geçti |
| Gönderim malzemeleri | geçti |
| PDF render | geçti, 26 sayfa |
| PDF dizgi | geçti |

Kapı sabitlerinde değişiklik yapılmamıştır. Föy bu aşamada değişmemiştir (3.288 satır, sha256 170db3eddbc79200...).

Türkçe üslup taramasında kesin ihlal çıkmamıştır. Norm dışı kalan ölçüler yapıdan gelir: istatistik sonuçlarını veren bölümlerde ek-fiil payı yüksek, Tartışma'da "-mıştır" payı düşüktür. Taramanın işaret ettiği 52 sözcüklük cümle (03, görülen veriler) dört cümleye bölünmüştür.

## 17. Açık sorunlar

1. Şekil 5 ya da Şekil 11 yeniden kurulursa makale bir kez daha derlenmelidir. Türkçe sürüm sayfa sınırındadır: Şekil 5 gün içinde 3,8 mm uzayınca bir sayfa taşmış ve metinden birkaç satır kısaltılmıştır.
2. Aldahdooh ve arkadaşlarının dergi sürümünün tam metni gönderimden önce okunmalıdır; kontrol listesinde açık maddedir.
3. Ana metin 22. sayfada bitmektedir ve dergi 20 sayfanın altını önermektedir. Yayın yönetmenine ön soru yazısı kontrol listesinde açık durur.
4. Türkçe metinde "test" ile "sınama", "analiz" ile "çözümleme" bölümler arasında karışık kullanılmaktadır. Revizyondan önce de böyleydi, bu turda dokunulmadı.
5. Son sayfalar doludur: İngilizcede yaklaşık dört, Türkçede birkaç satırlık yer vardır. Metne eklenecek her cümle sayfa sayısını artırabilir.

## 18. Çürütücü okuması ve düzeltme turu

Çürütücünün raporu `04_metin_curutucu.md` dosyasındadır (24 bulgu, beşi major). Hepsi kaynağında açılmış, yirmi dördü de doğru bulunup kapatılmıştır; reddedilen ya da kapanmayan bulgu yoktur. Satırlar düzeltmeden sonraki İngilizce dosyalara aittir, Türkçe karşılıklar aynı değişikliği taşır. 10-17. bölümlerdeki satır numaraları önceki hâle aittir ve birkaç satır kaymış olabilir.

| No | Durum | Yer | Ne yapıldı |
|---|---|---|---|
| 1 | kapandı | main:138 | "larger pre-training did not extend this"; özet 248 sözcük. Türkçe özet zaten doğruydu |
| 2 | kapandı | 03:299 | Hofman atfı özet eşleştirmesinden ayrılıp ön kayda bağlandı |
| 3 | kapandı | 04:512 | West'teki ters dönüşün son evrişim aşamasında, yani ölçülen katmana en yakın yerde ve keskin olduğu yazıldı (arXiv 2612.15845, §4.1: r = −0,804; tam metinden okundu) |
| 4 | kapandı | 01:39 | Üç okuma adıyla yazıldı |
| 5 | kapandı | 03:201 | Normalizasyonun her RobustBench modelinde olduğu gibi bırakıldığı ve Singh çiftlerinde yalnız ViT-S'nin model içinde uyguladığı (`ONKAYIT_SAPMALAR.md`, not 8) |
| 6 | kapandı | 06:12 | Hüküm bütün 224 piksellik modellere bağlandı; çürütücünün −0,267 ve −0,097 hesabı föyde olmadığı için girmedi |
| 7 | kapandı | 04:110 | "On this panel and at ε = 8/255" kaydı eklendi |
| 8 | kapandı | 04:192 | Zıt işaretin yalnız log ölçeğinde olduğu yazıldı (Tablo 13) |
| 9 | kapandı | 03:313 | İlk iki kayıtla sınırlandı |
| 10 | kapandı | 03:313 | S9-4'ün K-c'siz olduğu ve S8-6'da yalnız yönlü artığın hesaplandığı yazıldı; pay değeri girmedi |
| 11 | kapandı | 03:299 | S10-3'ün tek cümleyle kaydedildiği, tam belirtimin sonuçlardan sonra yapıldığı |
| 12 | kapandı | 03:306 | 7 Kasım çözümlemeleri "protocol and scale" diye adlandırıldı, IV-H'ye bağlandı |
| 13 | kapandı | 07:73, 07:140; 04:70, 192, 201, 289; 05:60 | Tablo 11 ve 12 eklerde tanıtıldı; gövdede "Appendix X, Table Y" biçimi |
| 14 | kapandı | 03:219, 268, 313; Tablo 2 altyazısı | Öne giden şekil ve tablo atıfları bölüm atfı oldu. Gövde tabloları ve şekilleri artık ilk anılış sırasında; ek tabloları (10-14) gövdede numaralarından önce anılır, bu ek düzeninin sonucudur |
| 15 | kapandı | 04:571 | "Comparable spread" yerine 13,83 ve 10,92 (föy 163) |
| 16 | kapandı | 07:46 | Hizalanma, tek model içinde farklı görüntülerin gradyan kosinüsü olarak tanımlandı |
| 17 | kapandı | 03:35 | Şekil 1(a) çiftin ve 2×2 tasarımın modelleri |
| 18 | kapandı | 04:451, 07:140, 03:299, 03:306 | "Internal review" dört yerden de çıktı; görülmüş veri beyanı kaldı |
| 19 | kapandı | 02:41 | Paragraf ayrıldı |
| 20 | kapandı | 05:19 | Aralığın görüntü bootstrap'i olduğu yazıldı |
| 21 | kapandı | 04:197; Tablo 8 notu | S3 etkileşimi −0,096 [−0,151; −0,041] (föy 1566); A, B ve G'nin kayıtlı ikincilleri (föy 2691, 2715, 2716, 2782). A'nınki (−0,313) çürütücünün listesinde yoktu, kaynakta görülünce eklendi |
| 22 | kapandı | 02:41 | Tarama Ekim 2026, güncelleme Aralık 2026 (`02_literatur.md`; `atif_2026-12-25/rapor.md` satır 160, 189). Güncelleme eksiksiz sayılmadığı için ifade "we did not find" düzeyinde kaldı |
| 23 | kapandı | 04:289; Şekil 9 altyazısı; 05:60 | TGR'nin uyarlama olduğu ve yayımlanmış kazancına karşı doğrulanmadığı |
| 24 | kapandı | `paper/submission/highlights_kaynak_notu.md` | İç notlar ayrı dosyaya alındı, föy sürümü güncellendi |

Çürütücünün "doğrulanamayan" notundaki 02:19 cümlesi değişti: RobustBench birinciliği iddiası çıktı, ölçekleme çalışmasının CIFAR-10'da ek kazanç bildirdiği kaldı. İkinci makinenin PyTorch 2.14.1 ve timm 1.0.30 sürümleri koşu günlüğünün ilk satırında doğrulandı (`logs/curutme_2026-11-08/ofis_B/ofis_b.log`); torchvision 0.29.1 yalnız sapma kaydında ve karar tablosunda yazılıdır.

Süreç sözcükleri taramasında "internal review", "smoke run", "launch script" ve "pipeline test" çıkarıldı. Bir CIFAR-100 kaynağının transfer oranlarının çözümlemeden önce görüldüğü ve A ile G'nin kör olmadığı bilgisi duruyor. A ve G eşiklerinin deneme koşusundan önce belirlendiği cümlesi ikinci ekin §1'ine dayanır: eşikler 7 Kasım raporundandır, deneme 8 Kasım'da yapılmıştır.

### 18.1. Taşmayı karşılayan yineleme kesimleri

Eklemeler İngilizceyi 27, Türkçeyi 28 sayfaya çıkardı. Yalnız başka yerde de duran cümleler çıkarılarak 26 ve 27 sayfaya dönüldü.

| No | Yer | Ne çıktı | Bilgi nerede |
|---|---|---|---|
| J1-J3 | V-D | V-scr+ öyküsünün, TGR uyarlamasının ve başlatma demetinin uzun anlatımı; kısa hâlleri kaldı | IV-I; III-B; III-D |
| J4 | IV-A, IV-D | İki yol gösterici cümle | giriş; IV-I |
| J5, J6 | IV-I | Modellerin gürbüzlük ile aileyi ayıramadığı cümlesi; A ve C2'nin koşu aralıkları metinden nota taşındı | V-A; Tablo 8 notu |
| J7, J15 | Tablo 5, 6 altyazıları | O1 bölgesi; karar ailesi bulunmadığı | IV-D; IV-F |
| J8 | I, ikinci katkı | Ayrışımın muhasebe özdeşliği olduğu | III-E |
| J9 | IV-G | Sorunun ikinci kurulumu | III-H |
| J10, J11 | V-D | Welch aralıkları ve S1; kısmi istatistiğin sınırı | IV-D (iki paragraf); III-H |
| J12, J13 | IV-E, III-J | İkinci ek modellerinin maskeleme sonucu; sapmalı blokların listesi | IV-I, D bloğu; Tablo 8 notu |
| J14 | VI | Raporlama önerisi kısaldı | V-C |
| J16, J17 | V-A, V-D | ImageNet ölçeği açık sorusu; yönlü terimin koşullu olduğu | V-E; V-A |
| J18, J19 | III-I, IV girişi | Blok kurallarının ikinci tarifi | IV-I ve Tablo 8 |
| J20-J23 | I (dördüncü katkı), IV-D, IV-K, Şekil 1 ve 10 altyazıları | h ölçeği cümlesi, tasarım sorusu, kartın paylaşıldığı, p tabanı | Önerme 2 ve IV-J; III-D; IV-I; Tablo 7 |

## 19. Kayıtlı çözümlemelerin sayımı (03:313)

Sayım ana ön kayıttan (satır 62-90), birinci ekten (satır 68, 141, 151, 167), `11_sonuc_b8_b10.md` §0 tablosundan, `ONKAYIT_SAPMALAR.md` kayıtlarından ve föy M10.4'ten yeniden yapıldı.

| Sınıf | Çözümlemeler | Sayı |
|---|---|---|
| Sonuçlardan sonra hesaplanan | K-a ve K-b hiyerarşik bootstrap'ı; S9-4 (K-c'siz); S8-8; S10-2; S10-3; her ikisi doğru Mantel (§6.1 ve S10-6) | 6 |
| Hiç hesaplanmayan | S9-2; S8-1'in G ve q aralıkları; S8-3'ün Salman grubu; S8-7; S10-1; S10-4; S10-5; S10-7 | 8 |
| Uygulanmayan | S8-4 (işaretli model yok) | 1 |
| Kısmen | S8-6: yönlü artık var, potansiyel payı yok | 1 |

Çürütücünün ve şekil kolunun sayımıyla fark yoktur. Tek ayrılık S8-6'dadır: şekil kolu onu eksik saymamış, çürütücü payın hesaplanmadığının yazılmasını istemiştir. Metin çürütücünün hükmünü izler, Şekil 5'in kartı S8-6'yı anmaz; sayı verilmediği için iki yer çelişmez.

## 20. Dış konsey üçüncü üye (Gemini)

Kaynak: `raporlar/konsey_dis_2026-12-25/yanitlar/MAKALE1G_antigravity-gemini-4-neon.md`; numaralar derlemenin 10.3 bölümündendir.

| No | Durum |
|---|---|
| Y1 | Metin tarafı kapandı: V-A'daki tek cümle başlığı G, A ve B hükümleriyle birlikte okutuyor (05:21). Başlığın kendisi ve yeni V-scr+ koşusu kullanıcı kararı bekliyor |
| Y2 | Kullanıcı kararı bekliyor (ikinci ek kayıtlarının açık depoya girmesi, K12) |
| Y3 | Kapandı: koşu üzerinden keşifsel t aralıkları Tablo 8 notunda (föy 2887-2889), sınır IV-I'de (04:451) |
| Y4 | Kısmen: 32 sayfadan 26'ya inildi; 17-19 sayfa önerisi bu turda uygulanmadı, kullanıcı kararı bekliyor |
| Y5 | Kapandı (01:39) |
| Y6 | Kapandı: şekil kolu gölgeleri ayırdı; altyazı şekil kolunun son kurulumunu bekliyor |
| Y7 | Kapandı, kısmen: süreç sözcükleri çıktı; sapma beyanı, kesinti kaydı ve özet karmaları kesilemeyecekler arasında olduğu için kaldı |
| Y8 | Kapandı: PDF 26 sayfa, mektup 26 diyor |
| Y9 | Kapandı (07:73, 07:140) |
| Y10 | Kapandı (03:201) |
| Y11 | Reddedildi: özet sınırda; A'nın negatif sonucu V-A'da, IV-I'de ve kapak mektubunda |
| Y12 | Kapandı (04:289, Şekil 9 altyazısı) |
| Y13 | Kapandı: şekil kolu düzeltti |
| Y14 | Metin tarafı kapandı (03:35); (d) ile kapsam farkı şekil kolunun işi |
| Y15 | Şekil 11 kapandı; Şekil 4, 9, 12(b) ve 13'ün önerileri şekil kolunun işi |
| Y16 | Kapandı: Tablo 4 altyazısı V-scr için Tablo 1'e gönderiyor. Tablo 5'in %95, Tablo 13'ün %90 Welch aralığı sütun adında yazılı, değiştirilmedi |
| Y17 | Kapandı (02:41) |
| Y18 | Kapandı: çürütücü cümleyi tam metnin §4.5.1'inde buldu |
| Y19 | Kullanıcı kararı bekliyor (ATEEC durumu, K5) |
| Y20 | Kısmen: özdeşlik cümlesi girişten çıktı, V-D kısaldı. Kapsam cümlesi birleşik planın 5. bölümü gereği özet, V-A, V-D ve sonuçta kalıyor |
| Y21 | Kapandı (18. bölüm, bulgu 14) |
| Y22 | Kapandı: 248 sözcük. Sayım boşluğa göredir; tireli sözcükleri ayıran bir araçta sınır aşılabilir |
| Y23 | Kapandı: PyTorch ve timm günlükte, torchvision yalnız kayıtta |
| Y24 | Kapandı |

Kaynak önerileri: dört aday `bib_dogrula` ile doğrulandı (e-posta göndermeyen sürüm).

| Kaynak | Karar |
|---|---|
| Xie ve ark. 2019, girdi çeşitliliği | Eklendi (05:60). Saldırı metinde adıyla geçiyor ve kaynağı yoktu; DOI 10.1109/CVPR.2019.00284 |
| Tramèr ve ark. 2017 | Eklenmedi: transferin varlığını söyleyen cümle papernot2016 ile destekli |
| Ilyas ve ark. 2019 | Eklenmedi: metinde destekleyeceği bir cümle yok |
| Paul ve Chen 2022 | Eklenmedi: doğal bozulma gürbüzlüğünü inceliyor, II-A'nın cümleleri çekişmeli gürbüzlük hakkında |
| wu2020skip | Dışarıda: cümlesi aşama 2'de kesilmişti |

## 21. Düzeltme turundan sonra ölçümler ve kapılar

Bu tablo 15. bölümdeki "son" sütunlarının yerine geçer.

| Ölçü | EN | TR |
|---|---|---|
| Toplam sayfa | 26 | 27 |
| Kaynakçanın bittiği sayfa | 26 | 27 |
| Sonuç bölümünün bittiği, eklerin başladığı sayfa | 22 | 23 |
| Düzyazı sözcüğü | 12.394 | 10.978 |
| Altyazı sözcüğü | 1.868 | 1.810 |
| Özet | 248 | 245 |
| Şekil / tablo / kaynak | 16 / 14 / 92 | 16 / 14 / 92 |

| Bölüm | EN | TR |
|---|---|---|
| I Giriş | 956 | 831 |
| II İlgili çalışmalar | 941 | 826 |
| III Yöntem | 3.632 | 3.344 |
| IV Deneyler | 4.122 | 3.595 |
| IV-K Hesaplama | 280 | 254 |
| V Tartışma | 1.364 | 1.170 |
| VI Sonuç | 237 | 211 |
| Ekler | 862 | 747 |

İki dil sıfırdan derlendi; tanımsız atıf ve başvuru, yeni taşma yoktur. `kapilar.sh` on kapının onunu geçti (öz sınama, sayılar, iddialar, özet, TR ondalık, bildiri, EN/TR ayna, gönderim, PDF render, PDF dizgi); kapı sabitleri ve föy değişmedi. Türkçe taramada kesin ihlal yoktur.

Kaynak sayısı 92'dir: taban 94, eklenen 14, silinen 16. Bu turda eklenen tek girdi xie2019improving'dir.

## 22. Bu turdan sonra açık kalanlar

1. `fig:registry_map` ve `fig:estimates_forest` altyazıları şekil kolunun son kurulumunu bekliyor. Bugünkü metin 15:23 ve 15:10 kurulumlarıyla tutuyor.
2. Aldahdooh ve arkadaşlarının dergi tam metni okunamadı; cümle özetle sınırlı.
3. Kullanıcı kararı bekleyenler: ikinci ek kayıtlarının açık depoya eklenmesi (K12), ATEEC bildirisinin durum ifadesi (K5), başlık, daha fazla kısaltma, yayın yönetmenine ön soru yazısı.
4. Şekil kolunun işi: Şekil 1 (d), 4, 9, 12(b) ve 13 için Gemini önerileri.
