# Metin revizyonu raporu (24.12.2026)

Makalenin İngilizce metni (`paper/manuscript`) ve Türkçe aynası (`paper/manuscript_tr`), 08-10.11.2026'da koşan ön kayıtlı ek deney zincirinin hükümleri (`01_karar_tablosu.md`) ve 07.11.2026 çürütme konseyinin 19 bulgusuyla güncellenmiştir. İş bir yürütücü (makale-yazari, iki tur) ve bir bağımsız çürütücü (opus-curutucu, iki okuma) ile yürütülmüş, çürütücünün ikinci okumadaki hükmü "geçer" olmuştur. Çürütücünün tam raporu `05_metin_curutucu.md` dosyasındadır. Hiçbir şey commit edilmemiştir.

Satır numaraları için bir uyarı gerekir. §2 ve §3'teki numaralar yürütücünün birinci tur sonundaki EN dosyalarına aittir; ikinci turdaki eklemeler paragraf içinde yapıldığı için (LaTeX kaynağında paragraf tek satırdır) numaralar büyük ölçüde yerinde kalmıştır, ancak birkaç satırlık kayma olabilir. Önek yoksa klasör `paper/manuscript/sections/` klasörüdür.

## 1. Föy M15

Konseyin 07.11.2026'da mevcut matrisler üzerinde koştuğu çözümlemelerin sayıları (`results/q1/curutme_2026-11-07/*.json`) föyde yoktu; B1-01 ve B1-02'nin metinde sayıyla karşılık bulabilmesi için `scripts/build_reference_sheet.py` betiğine M14'ten sonra ve "Sabit dizgeler"den önce bir M15 bölümü eklenmiş (192 satır kod; sayılar dosyadan okunur, elle yazılmamıştır) ve föy konteynerde `CUDA_VISIBLE_DEVICES` boş olarak yeniden üretilmiştir. M15 föyde satır 2898-3177 arasındadır: M15.1 her-ikisi-doğru protokolü (2905), M15.2 ölçek ailesi ve h ölçeği (2946), M15.3 ayrışım denetimleri (2999), M15.4 ölçekli etki ve üç bileşenli belirsizlik (3108), M15.5 çıkarım denetimleri (3139). "Sabit dizgeler" 2898'den 3178'e kaymıştır.

Doğrulama iki adımda yapılmıştır. Önce betiğe dokunmadan föy yeniden üretilmiş ve git'e göre fark çıkmamıştır; yani föy bugünkü depo durumunda yeniden üretilebilirdir. M15 eklendikten sonra ilk 2897 satırın SHA-256 özeti HEAD'deki ile aynıdır (5959887f...), fark 280 ekleme ve sıfır silmedir; M14 atıfları kaymamıştır. Metinde, kapı betiklerinde, `paper/bildiri` ve `paper/submission` altında 2898 ve üstü satıra atıf yoktu (grep ile bakıldı; bildiri ve gönderim kapıları M15'ten sonra da geçti); sayı kapısı "Sabit dizgeler" başlığını çalışma anında bulur.

Karar: bölüm başlığı föydeki öteki başlıklar gibi ASCII yazılmıştır ("M15: Curutme konseyi ic gecerlilik cozumlemeleri (2026-11-07)"), çünkü föyün bütün başlıkları ASCII'dir ve kapı satır numarasına bakar. Karar: `cikarim.json` içindeki güç ve en küçük saptanabilir etki alanı föye alınmamıştır, çünkü post-hoc güç hesabı metne girmez ve föyde durması metne sızma yolu açar. M15'in hepsi keşifseldir ve föyde öyle etiketlidir.

## 2. Hüküm başına değişen cümleler

| Hüküm | Yer | Önce | Sonra |
|---|---|---|---|
| G | `main.tex:137` (özet) | a contrast confounded with its lower clean accuracy | but also less accurate and more vulnerable; across all 224-pixel models, the vulnerability-adjusted ViT-ResNet difference is only −0.021, so by the registered rule the dissimilarity is largely explained by robustness level |
| G | 01:34 | (yok) | shrinks from −0.251 to −0.021 ([−0.035, −0.011]) ... largely explained by the robustness level |
| G | 04:144 | (benzemezlik kayıtsız) | by the registered rule ... largely explained by the robustness level (ikinci turda "traces largely to" yerine kayıtlı ifade) |
| G | 04:540-543 | (yok) | yeni alt bölüm: artık farkı, sıfırı dışlayan aralık, ω ile ailenin iç içeliği, kırpılmış iki V-scr+ modelinin regresyona girmesi ve dışlanmış keşifsel yineleme, yakın gürbüzlüklü çiftler (keşifsel; seçim ölçütü, dışarıda kalan iki SWSL çifti ve yalnız ResNet doğrusuna göre artık −0.182) |
| G | 05:19 | (yok) | The remainder is small but not zero ... the set cannot apportion the shared part between robustness and family |
| G | 06:12 | a contrast that also carries the ViT's lower clean accuracy | finds the dissimilarity largely explained by the robustness level, with a small remainder that differs from zero |
| B | 04:547, 05:65 | stays less similar to the panel only in an unregistered comparison | iki eşleşme koşulu tutmadı, blok betimsel; Sınırlılıklar'da tohum 2401 epok 2, tohum 2402 epok 31, paylaşımlı GPU ve 08.11 kesintisi, "the effect of the limit is unknown"; bu iki modelin G'ye girdiği ve dışlanmış yinelemenin keşifsel olduğu |
| A | 04:515, 04:551 | Against a single transformer reference, without an interval, the ViT is a directionally weak source. | Three XCiT models give +0.213 ([+0.173, +0.255]), nearly half of which the ResNet cells share; ρ_T(V-IN) eşdeğer, σ_T farkı negatif, yönün kayıttan önce bilindiği ve işaretin tohum düzeyinde kırılgan olduğu |
| A | 05:24 | Similarity to the target family then accounts for most of a source's transfer deficit into it | On this panel, similarity to the targets then accounts for most of the ViT's transfer deficit ... This is no statement about families. |
| C1 | 05:41 | Whether pre-training, scale or both reverse the direction remains open. | More pre-training data did not add to this at our model size; iki koşu, farklı tarif ve normalizasyon kaydıyla |
| C2 | `main.tex:137`, 04:555 | ImageNet initialization narrows it more for the ViT | ImageNet-1k initialization narrows the contrast more for the ViT (+0.260); larger pre-training did not extend this |
| D | 04:339, 04:558 | six new models | the six models trained for the design; ikinci ekin altı modeli ve "does not prove that masking is absent"; kısmi Mantel 28 modelde 0.844 (04:447 ardına) |
| B1-09, B1-18 | 04:561, iki yeni tablo | (yok) | H1, H2, H3 beş koşulda H doğru bölgesinde; keşifsel ρ(V-scr) satırı; ε = 16/255'te +0.150 bant dışında; ε = 4/255'te V-IN ve R224-scr hücreleri bant dışında |
| B1-09 | 05:74 | input diversity, more steps or the self-ensemble ... were not run | PGD with fifty steps koştu, "the retained fraction was not recomputed with it"; input diversity ve self-ensemble koşulmadı |
| ε, protokol, ölçek kaydı | `main.tex:137`, 01:30, 01:45, 04:144, 04:517, 05:19, 05:36, 06:14 | small only on the log scale, against a CNN panel and on CIFAR-10 | small only under the target-correct protocol, on the log scale, against a CNN panel, on CIFAR-10 and at ε = 8/255 (4/255 keşifsel okuma olarak) |
| Yöntem | 03:67, 03:97, 03:119, 03:194, 03:269, 03:300-313 | tek ek, tek panel | ikinci ek (08.11.2026 dondurma, a65507f), V-scr+, V-IN21k ve R224-SWSL hücreleri, üç XCiT'li ayna paneli, 22 ve 28 modelli matrisler, süre sınırı kuralı, üç sapma, A ve G için "were not blind" beyanı, dondurmadan önceki kısa duman koşuları, eşiklerin hangisinin konseyden hangisinin ekten geldiği |
| Hesaplama | `04z_computational.tex:18, 22, 28` | iki kampanya | ek zincir RTX 5090'da, GPU başka bir projeyle paylaşılırken; C1 kampanyaları RTX 5060 Ti'de |
| Veri erişilebilirliği | `main.tex:180` | bütün tablo ve şekiller için açık depo | açık depo ilk ön kayıt, birinci ek ve öncesiyle sınırlandı; ikinci ekin ön kayıt metni, kayıtları, betikleri ve kontrol noktalarının o sürümde olmadığı; SWSL ile başlatılan kontrol noktalarının dağıtılmadığı |

Türkçe aynada karşılıkları `01_giris.tex` 19, 29, 34, 45, 51; `03_yontem.tex` 62, 92, 114, 189, 264, 269, 295-313; `04_deneyler.tex` 144-255, 341, 392, 448-519 ve `sec:addendum_blocks` (536-620); `05_tartisma.tex` 20-89; `06_sonuc.tex` 12, 14; `main.tex` 87, 124 satırlarındadır.

Sabit sözleşme yerine gelmiştir: `\label{sec:addendum_blocks}` (EN `04_experiments.tex:534`, TR `04_deneyler.tex:536`), `\label{tab:addendum_blocks}` (EN 568, TR 570) ve `\label{tab:addendum_sensitivity}` (EN 616, TR 618) iki dilde birebir aynı adladır. Şekil ortamı sayısı iki dilde 17'dir (HEAD'de de 17), `\includegraphics` satırı değişmemiştir.

Şekil altyazılarında üç cümle düzeltilmiştir: Şekil 6'da "the first addendum of the text (the second, frozen in November, is not drawn)"; Şekil 8 ve 11'de "all models / every model pair" yerine "of the matrices registered in October" (matris artık 28 modelli). Mevcut `tab:panel_tests` tablosunun CIFAR-10 "Predicted size met" hücresinden "(90% CI in ±0.10)" ifadesi, yeni sayfa düzeninde dizgi kapısı bu satırı taşma saydığı için çıkarılmıştır; aynı ölçüt CIFAR-100 hücresinde ve metinde durur (çürütücü kaybı önemsiz bulmuştur). `tab:cells` ve `tab:mantel` altyazılarında yalnız koşu ve ek adları netleştirilmiştir.

## 3. Karar tablosundaki 72 alıntının dökümü

Numaralar `01_karar_tablosu.json` sırasıdır; "eski yer" HEAD'deki satırdır.

| Blok | No | Eski yer | Sonuç |
|---|---|---|---|
| A | 1 | main:72 | değişmedi; kural başlığı korur |
| A | 2 | main:133 | değişti: yönlü terime protokol, ölçek ve ε kaydı (main:137) |
| A | 3 | 01:42 | değişti: üç XCiT değeri +0.213, yanında ResNet hücreleri +0.097 ve +0.095 (01:45) |
| A | 4 | 03:189 | alıntı aynı; ardına üç üyeli panel, 22 ve 28 modelli matris (03:194) |
| A | 5 | 05:83 | değişti: "holds beyond these small models" (05:88) |
| A | 6 | 04:189 | değişmedi; satır kayıtlı ikincil paneli verir, üç üyeli değer 04:515 ve 551'de |
| A | 7 | 04:241 | değişmedi; S6 kayıtlı ikincil çözümlemedir, A'nın farkları 04:551'de |
| A | 8 | 04:509 | değişti (04:515) |
| A | 9 | 04:511 | değişti; hücre adı yazıldı (04:517) |
| A | 10 | 05:19 | değişti: protokol ve ε kaydı |
| A | 11 | 05:21 | değişti (05:24) |
| A | 12 | 05:69 | değişti: +0.20 yerine +0.213 ve ResNet değerleri (05:74) |
| A | 13 | 06:14 | değişti: kayıtlar ve iki keşifsel istisna |
| B | 14 | main:133 | değişti |
| B | 15 | 01:42 | değişti: "A cell built to match them missed its targets" (01:45) |
| B | 16 | 04:245 | alıntı aynı; paragraf sonuna B ve G göndermesi, ikinci turda M15.3(f) keşifsel cümlesi |
| B | 17 | 01:19 | alıntı aynı; ilk altı koşu için doğru, paragraf sonuna ikinci ek |
| B | 18 | 04:223 | değişmedi; cümle `tab:cells` koşularıyla sınırlı |
| B | 19 | 03:108 | alıntı aynı; süre sınırı kuralı ayrı paragraf (03:119) |
| B | 20 | 03:295 | değişti: "a first addendum" (03:300) |
| B | 21 | 03:295 | değişti: "The first addendum has none"; ikinci ekin sapmaları 03:309 |
| B | 22 | 04:220 | değişti: "all six stopped early" |
| B | 23 | 05:61 | alıntı aynı; ardına kırpılma cümleleri (05:65) |
| B | 24 | 06:12 | değişti |
| C1, C2 | 25, 26 | 05:38 | değişti: "ImageNet-1k initialization"; "More pre-training data did not add ..." (05:41) |
| C1, C2 | 27 | main:133 | değişti |
| C1, C2 | 28 | 01:32 | alıntı aynı; ardına "does not extend to larger pre-training" |
| C1, C2 | 29 | 04:227 | alıntı aynı; paragraf sonunda aynı kayıt |
| C1, C2 | 30 | 05:19 | değişti |
| C1, C2 | 31 | 06:12 | değişti |
| D | 32 | main:133 | özetten çıktı (250 kelime sınırı); 01:34, 04:339, 04:558 ve 06:12'de duruyor |
| D | 33 | main:133 | aralık aynı; söz dizimi değişti |
| D | 34 | 01:32 | değişti: "none of the twelve models trained after the first registration" |
| D | 35 | 04:339 | alıntı aynı; ikinci altı modelin aralığı 04:558 |
| D | 36 | 04:447 | alıntı aynı; ardına 28 modelde 0.844 |
| D | 37 | 04:253 | değişti: "the six runs trained for this design" |
| D | 38 | 03:189 | alıntı aynı; ardına 22 ve 28 model |
| D | 39 | 04:454 | değişti: "in the registered matrices" |
| D | 40 | 06:12 | değişti: "none of the twelve models" |
| G | 41 | main:133 | değişti: G hükmü eklendi |
| G | 42 | 01:28 | değişti: ε, protokol ve ölçek kaydı (01:30) |
| G | 43 | 01:32 | alıntı aynı; ardına G hükmü |
| G | 44 | 03:269 | alıntı aynı; ardına "The results below narrow it" ve G |
| G | 45 | 04:144 | değişti (kayıtlı ifade) |
| G | 46 | 04:227 | alıntı aynı; ardına "the size of the contrast and not its cause" |
| G | 47 | 04:245 | alıntı aynı; ardına B ve G cümlesi |
| G | 48 | 04:511 | değişti: "the measured symmetric dissimilarity keeps its sign" ve G |
| G | 49 | 05:19 | alıntı aynı; ardına G okuması |
| G | 50 | 05:21 | değişti: "two quantities that move together in our models" |
| G | 51 | 05:61 | değişti: "unregistered comparisons" |
| G | 52 | 04:223 | değişmedi; ω bağı 04:540-543'te |
| G | 53 | 05:23 | değişti: "the part of the dissimilarity that the robustness level leaves unexplained" |
| G | 54 | 05:33 | değişti: "a dissimilarity that the robustness level largely explains" (05:36) |
| G | 55 | 05:83 | değişti: "what robustness leaves of the dissimilarity" |
| G | 56 | 06:12 | alıntı aynı; hemen ardından G hükmü |
| G | 57 | 03:298 | alıntı aynı; A ve G için "were not blind" beyanı 03:306 |
| G | 58 | main:72 | değişmedi (başlık; §8) |
| B1-09, B1-18 | 59 | 05:69 | değişti |
| B1-09, B1-18 | 60 | 03:66 | değişti: PGD-10 istisnaları (03:67) |
| B1-09, B1-18 | 61, 62, 63 | main:133, 01:28, 01:42 | değişti |
| B1-09, B1-18 | 64 | 04:144 | değişti: "at ε = 8/255, on the log scale and under the target-correct protocol" |
| B1-09, B1-18 | 65, 66, 67, 68 | 04:511, 05:19, 05:33, 06:14 | değişti |
| B1-09, B1-18 | 69, 70 | 04:231 | alıntı aynı; paragrafa duyarlılık tablosu göndermesi |
| B1-09, B1-18 | 71 | 05:46 | değişmedi; genel raporlama önerisi |
| B1-09, B1-18 | 72 | 07:106 | alıntı aynı; paragraf sonuna duyarlılık tablosu göndermesi |

Tabloda olmayıp işlenenler: 03:97'deki "The bundle is the same" cümlesi (başlatma tarifleri farklı), 03:269'daki marj ve aralık türü notu, 03:311, 04:154 ve 05:74'teki CIFAR-100 her-ikisi-doğru analizi ("üretilmedi" yerine "sonradan, keşifsel"), 04:509 ve 512'deki ölçek ailesi ve her-ikisi-doğru paragrafları, 05:21'deki protokol ve ölçek seçiminin savunması, 04:390'daki ImageNet ölçeği cümlesi ("cannot be read off" yerine "cannot be excluded"), 04:500 alt bölüm başlığına "Protocol" eklenmesi.

## 4. Konseyin 19 bulgusu

Karar harfleri: (a) ek zincirin bir bloğuyla yanıtlandı, (b) yalnız metinle yanıtlandı, (c) kapsam dışı, Sınırlılıklar'da açık iş.

| Bulgu | Şiddet | Karar | Karşılık |
|---|---|---|---|
| B1-01 manşet koşullama protokolüne bağlı | major | b | 04:512 (keşifsel; q 0.577, ρ +0.188, H3 +0.100; kayıtlı tanımla +0.492, H3 +0.244, CIFAR-100 +0.670), 04:154, 01:30, 05:21, özet; föy M15.1 |
| B1-02 ölçek penceresi, h ölçeği | major | b | 04:509 (κ penceresi; h ölçeğinde −0.316), 05:21; föy M15.2 |
| B1-03 temiz doğruluk karıştırıcısı | major | a, kısmen | G: 04:540; B karar vermedi: 04:547, 05:65; M15.3(f) keşifsel cümlesi 04:245; H1'in karıştırıcısı açık |
| B1-04 mimari ailesi | major | a ve c | A: 04:551; 04:147, 05:24; ikinci bağımsız dönüştürücü 05:88'de açık iş |
| B1-05 V-scr başka kampanyadan | minor | b | 05:65 |
| B1-06 hücre başına iki koşu | minor | b | 04:231 (Welch-Holm p 0.027, 0.042, 0.026; föy M15.5) |
| B1-07 kapasite | major | c | 05:65, 05:88 |
| B1-08 genelleme | major | b ve c | 05:65 (tek tarif), 05:88, 06:12-14 |
| B1-09 tek saldırı gücü ve tek ε | major | a ve c | 04:561, `tab:addendum_sensitivity`; girdi çeşitliliği ve TGR doğrulaması 05:74'te açık |
| B1-10 başlatma demeti | major | b ve c | 03:97, 05:74; C1 ve C2 04:555 |
| B1-11 w beyaz kutu saldırısına bağlı | minor | b | 05:74 (q 0.866, H3 +0.045; altı yeni modelde ilk 1000 görüntü kaydıyla) |
| B1-12 üç bileşenli belirsizlik | minor | b | 04:158, 05:24 |
| B1-13 eşdeğerlik sınırı | minor | b | 03:269, 05:21 |
| B1-14 ayrışım özdeşliği | minor | b | 04:241 |
| B1-15 maskeleme denetimi | minor | a ve b | D: 04:558; 04:339 |
| B1-16 R32 köprüsü tek ayaklı | minor | b | 04:241 ("covers the CNN side only") |
| B1-17 ImageNetV2 sıfırdan satırı | minor | b | 05:26, 04:390 |
| B1-18 kontrol noktası seçimi | minor | a | 04:561, `tab:addendum_sensitivity`, 07:106 |
| B1-19 ölçekli etki | minor | b | 04:231 (z −4.82, −2.19, −0.45; föy M15.4) |

## 5. Kapılar, derleme ve sayfa sayıları

`scripts/kapilar.sh` son koşusunda (yöneticinin üç ibarelik son düzeltmesinden ve iki dilin sıfırdan derlenmesinden sonra) on kapının hepsi geçmiştir: öz-sınama (19 sınamanın 80 bozması yakalandı), sayılar, iddialar, özet, TR ondalık, bildiri, EN/TR ayna, gönderim, PDF render (30 sayfa), PDF dizgi. Kapı betikleri torch ya da CUDA kullanmamaktadır (grep ile doğrulandı); föy üretimi ve tekil komutlar `CUDA_VISIBLE_DEVICES` boş koşmuştur. GPU kullanılmamıştır.

| | EN | TR |
|---|---|---|
| Sayfa, önce | 26 | 27 |
| Sayfa, sonra | 30 | 31 |
| Tanımsız atıf ya da başvuru | 0 | 0 |
| Log'da "Overfull" satırı, önce ve sonra | 55, 65 | 0, 0 |
| Özet (kelime; sınır 250) | 249 | 238 |

EN'deki 65 "Overfull" satırı son derlemenin log'unda sayılarak doğrulanmıştır: 61'i ve iki "vbox" satırı sınıfın sayfa çıktısı sırasındaki uyarısıdır ("has occurred while \output is active"), paragraf içinde olan yalnız ikisi `main.tex:146` satırındaki, önceden de var olan 9,27 pt'lik başlık bloğu taşmasıdır. İki yeni tabloya ya da yeni paragraflara düşen taşma yoktur; dizgi kapısı da gövdede sütun taşması bulmamaktadır. EN log'undaki tek "undefined" satırı bir yazı tipi uyarısıdır.

TR sayı kapısı varsayılan olarak yalnız bilgi verir. Betik `--tr-zorunlu` ile bir kez koşulmuş ve 38 kalem okunmuştur (iş öncesinde 26 idi). 29'u "atıf eksik" türündedir ve hepsi tasarım sabitidir: 224 ve 32 (piksel), 90 ve 95 ("%90", "%95" aralık adı); TR'de yüzde işareti sayıdan önce yazıldığı için betik bunları EN'deki gibi tasarım sabiti saymamaktadır. Kalanı yıl (2017, 2026), sürüm ve tohum dizgeleri (25.01, 12.8, 42) ve bu işten önce de var olan iki kalemdir (`07_ek.tex:82` içindeki 13.14 işaret uyarısı, `03_yontem.tex:249` içindeki 0.1). Aralarında föyle tutmayan bir ölçüm sayısı yoktur; EN tarafında eksik sıfırdır. TR aynasının bu kapıdan zorunlu kipte geçmesi isteniyorsa "%90" yazımı için betikte bir kural gerekir; bu kolda betiğe dokunulmamıştır.

Kapı sabiti değişikliği yoktur; hiçbir kapı betiğine dokunulmamıştır. `scripts` altında değişen tek dosya `build_reference_sheet.py` dosyasıdır (M15).

## 6. Atıflar

Üç künye eklenmiştir: `steiner2022how` (AugReg ViT ağırlıkları), `yalniz2019billion` (yarı zayıf denetimli ResNet ağırlıkları), `kornblith2019similarity` (CKA). Üçü de `raporlar/curutme_2026-11-07/02_atif_dogrulama.json` içinde doğrulanmış durumdadır; çürütücü künyeleri doğrulama dosyasıyla karşılaştırmıştır. Birinci turda eklenen `touvron2022deit` (DeiT III) künyesi, çürütücü tarifin kaynakla tutmadığını gösterince ikinci turda silinmiş, V-scr+ tarifi zaten kaynakçada bulunan ilk DeiT makalesine (`touvron2021training`) "TrivialAugment in place of RandAugment" kaydıyla bağlanmıştır. TR aynı `references.bib` dosyasını kullanır. "İlk kez" türü iddia ve post-hoc güç hesabı eklenmemiştir.

## 7. Çürütücü bulguları ve kapanışları

Birinci okumada çürütücü "düzeltilmeli" demiş, üçü major on sekiz bulgu yazmıştır (tam liste `05_metin_curutucu.md` §1). Sayılarda hata bulmamış; en ağır iki bulgu DeiT III atfının kaynakla tutmaması ve ön kayıtta adı geçen her-ikisi-doğru tanımıyla çıkan en olumsuz iki değerin (CIFAR-100'de ρ +0,670; CIFAR-10'da H3 +0,244) metne girmemiş olmasıydı. Yürütücü ikinci turda gönderim malzemeleri dışındaki on yedi bulguyu kapatmıştır. Veri erişilebilirliği paragrafı için yöneticinin kararı şudur. Karar: "istek üzerine verilir" vaadi çıkarılmış, yerine yalnız olgu (ikinci ekin malzemesi yayımlanan sürümde yoktur) yazılmıştır, çünkü yazarlar adına yeni taahhüt bu kolun yetkisinde değildir.

İkinci tur doğrulaması: çürütücü yalnız değişen kısmı bir kez okumuş, on yedi bulgunun hepsini iki dilde kapanmış bulmuş, ikinci turda giren sayıları föy satırlarında (M14.7: 2846, 2847; M14.8: 2871, 2876-2881; M15.1: 2932, 2935, 2936; M15.3: 3001, 3008, 3009, 3081-3094) açmış ve hükmünü "geçer" olarak vermiştir. Yer açmak için silinmiş olumsuz sonuç ya da kayıt bulmamıştır.

Aynı okumada üç yeni minor bulgu çıkmıştır. Bunlar yeni bir yürütme turu açılmadan, yönetici tarafından iki dilde birer ibareyle düzeltilmiş, ardından iki dil sıfırdan derlenmiş ve on kapı yeniden geçmiştir.

| Bulgu | Yer | Önce | Sonra |
|---|---|---|---|
| Y1 protokol ve ölçek kaydı düşmüş | `05_discussion.tex:19`, `05_tartisma.tex:20` | stays within the margin at all three budgets | stays within the margin under the same protocol and scale at all three budgets; TR "aynı protokol ve ölçekte" |
| Y2 "ters yön" işaret değişimi gibi okunuyor | `04_experiments.tex:543`, `04_deneyler.tex:545` | point the other way | differ by less than predicted; TR "öngörülenden küçük bir fark vermektedir" |
| Y3 ikinci ekin ön kayıt metni listede yok | `main.tex:180`, TR `main.tex:124` | The records, scripts and checkpoints of the second addendum | The registration text, records, scripts and checkpoints of the second addendum; TR "İkinci ön kayıt ekinin metni ile bu ekin ..." |

Bu altı düzenleme çürütücüye yeniden okutulmamıştır; sayı içermezler ve kapılardan geçmişlerdir.

İkinci turda kapanmayan tek bulgu çürütücünün 3. bulgusudur (gönderim malzemeleri; §9).

## 8. Başlık ile G hükmü arasındaki gerilim

Üst karar gerektirir. Başlık ("Less a Weak Source than a Different One") ön kaydın A kuralına göre korunmuştur ve bildiri, kapak mektubu ve açık depo adıyla bağlıdır; bu kolda değiştirilmemiştir. Ancak başlıktaki "different" sözcüğünün taşıdığı benzemezlik G hükmüne göre büyük ölçüde gürbüzlük düzeyiyle açıklanmaktadır, A'nın σ satırı aile yorumunu kullanım dışı bırakmıştır ve keşifsel her-ikisi-doğru okumasında ViT yönlü olarak da zayıf bir kaynak çıkmaktadır. Metin bu gerilimi saklamamakta, 05:21'de başlıktaki yargının protokol, ölçek ve bütçe belirtilerek okunması gerektiğini yazmaktadır. Başlığın bu hâliyle kalıp kalmayacağı kullanıcı kararıdır.

## 9. Açık kalanlar

Gönderim malzemeleri eskimiştir ve bu kolun izinli alanı dışındadır. `paper/submission/cover_letter.tex` (satır 63, 68, 79), `declarations.txt` (25, 43-46, 55-63) ve `highlights.txt` (18, 24, 27) G hükmünü, ikinci eki ve yeni kayıtları taşımamaktadır; kapak mektubu özetin iddiayı yalnız CIFAR-10, log ölçeği ve CNN paneliyle sınırladığını söylemekte, özet ise artık protokol, bütçe ve G hükmünü de taşımaktadır. Gönderim kapısı geçmekte, ancak bu içerik farkını görmemektedir.

Makaledeki veri erişilebilirliği cümlesi artık `declarations.txt` ve kapak mektubundan daha dardır: makale yeniden üretilebilirliği yayımlanan aşamalarla sınırlar ve SWSL ile başlatılan kontrol noktalarının dağıtılmadığını söyler, `declarations.txt` ise bütün sayıların yeniden üretilebildiğini ve kontrol noktalarının istisnasız verileceğini yazar. Ya ikinci ekin kayıtları açık depoya konmalı ya da beyan dosyası makaleyle eşitlenmelidir.

EN PDF tam 30 sayfadır ve render kapısının üst sınırı 30'dur; bir sayfa daha eklenirse kapı kalır. Sayfa sayısı bekleyen K3 kararının konusudur, sınıra dokunulmamıştır. TR 31 sayfadır; kapı TR sayfa sayısını denetlememektedir.

Şekil 5 ve 6 ikinci eki göstermemektedir (Şekil 6'nın altyazısı bunu söyler); çizim şekil kolunun işidir. Dizgi kapısı özetin son satırının uzunluğuna duyarlıdır; özet yeniden düzenlenirse kapı yeniden koşulmalıdır.

Konsey raporu (`raporlar/curutme_2026-11-07/02_literatur_dis_gecerlilik.md` §8) C1 kampanyasının RTX 5060 Ti'de koştuğu bilgisini `TIMING.md`'ye dayanarak sorgulamaktadır; metin proje CLAUDE.md'sindeki donanım ayrımına göre bırakılmıştır ve bu nokta ayrıca doğrulanmamıştır. Aynı raporun önerdiği iki ek atıf (Wu ve ark., arXiv 1802.09707; Jones ve ark.) eklenmemiştir; ikincisinin doğrulanmış DOI ya da arXiv kimliği yoktur.

Bakılmayanlar: PDF'ler görsel olarak okunmamıştır; çürütücü föyün arkasındaki JSON'ları açmamış (föy betikle üretildiği için föy satırı esas alınmıştır), yeni atıflardan yalnız DeiT III'ün içeriğini kaynağından okumuştur. Konseyin B1-03, B1-04, B1-07, B1-08, B1-09 ve B1-10 bulgularının (c) işaretli kısımları (doğruluğu eşlenmiş denetim, ikinci bağımsız dönüştürücü, kapasite eşlemesi, ikinci veri kümesinde 2x2, girdi çeşitliliği saldırıları, aynı tarifli başlatmalar) yeni eğitim gerektirir ve Sınırlılıklar'da açık iş olarak durmaktadır.

## 10. Değişen dosyalar

`paper/manuscript`: `main.tex`, `references.bib`, `sections/01_introduction.tex`, `03_methodology.tex`, `04_experiments.tex`, `04z_computational.tex`, `05_discussion.tex`, `06_conclusion.tex`, `07_appendix.tex`, `main.pdf`. `paper/manuscript_tr`: `main.tex`, `sections/01_giris.tex`, `03_yontem.tex`, `04_deneyler.tex`, `04z_hesaplama.tex`, `05_tartisma.tex`, `06_sonuc.tex`, `07_ek.tex`, `main.pdf`. Ayrıca `scripts/build_reference_sheet.py` (M15) ve `results/C1_REFERANS_FOYU.md` (yalnız betikle; SHA-256 761c5144...). Yeni dosyalar: bu rapor ve `05_metin_curutucu.md`. `paper/bildiri`, `paper/submission`, `paper/figures*`, `paper/manuscript_v2`, `paper/manuscript_v3`, `experiments`, ön kayıt belgeleri ve `results/q1` altındaki izlenen dosyalarda değişiklik yoktur.
