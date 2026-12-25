# Dış model konseyi, birinci aşama (bağımsız denetim): derleme

Tur MAKALE1, 25.12.2026. Üç üyeden ikisi yanıt verdi. **Gemini üyesi eksik:** dört çağrının dördü de oturum açma adımında kaldı. (Güncelleme, 25.12.2026 15:00: Gemini sonradan revize sürümü okudu; 10. bölüme bakınız. 1-9. bölümler ilk iki üyenin 32 sayfalık sürüme dair okumasıdır.) Bu dosya üyelerin dediğini aktarır; yürütücünün kendi denetimi 9. bölümdedir. Satır numaraları koşu sırasındaki dosyalara göredir. `references.bib` koşu sürerken başka bir iş tarafından değiştirildi (2. bölüm).

Kısaltmalar: Codex = `yanitlar/MAKALE1_codex-gpt-6.md`, MiniMax = `yanitlar/MAKALE1_minimax-m4.md`. Bölüm dosyaları yalnız numarayla anılır (03 = `paper/manuscript/sections/03_methodology.tex`). "Föy" = `results/C1_REFERANS_FOYU.md`. "Kanıtlı" = üye dosya, satır ya da hesap göstermiş; "kendim açtım" = yürütücü de kaynağında baktı.

## 1. Üye durumu

| Üye | Durum | Model | Süre | Yanıt |
|---|---|---|---|---|
| Codex | bitti, çıkış 0 | `gpt-6.3-astra`, efor high (günlük başlığı) | 13,1 dk | 234 satır, sha256 318569da… |
| MiniMax | bitti, çıkış 0 | günlükte model adı yok; kısa ad minimax-m4, mcode 0.8.8 | 18,4 dk | 290 satır, sha256 7899799a… |
| Gemini | yanıt yok, çıkış 1 (dört çağrı) | istenen: `gemini-4-neon-high` | yaklaşık 1 dk'lık denemeler | yok |

Gemini günlüğündeki hata satırları aynen: `Error: authentication timed out.` ve `error: authentication failed or timed out`.

Codex yeniden çağrılmadı, çünkü ilk koşu zaten 6.3 modeliyle başlamıştı. CLI'nin model listesinde tek 6.3 modeli `gpt-6.3-astra`'dır ve birinci sıradadır.

Yöntem sınırı: MiniMax kabuk erişimi olmadan çalıştığını, 19 şeklin yalnız beşini (1, 5, 8, 13, 17) görüntü olarak incelediğini yazdı. Codex 19 şekil ve 15 tablonun her biri için ayrı satır yazdı.

## 2. Sınır ihlali

Üyelere bağlanan bir ihlal bulunmadı.

- Koşu sırasında `paper/manuscript/references.bib` (02:46:22) değişti ve makale 02:46'da yeniden derlendi (`main.pdf`, `main.bbl` ve öteki ara dosyalar). Codex 02:44:57'de bitmişti. MiniMax çalışıyordu, ama kabuk erişimi olmadığını yazıyor. Kaynakçadaki yeni yorum "atif denetimi 25.12.2026" diyor; `raporlar/atif_2026-12-25/` klasöründeki ilk dosya da (02:30:55) üyelerden önce yazılmış. Ana oturumun geçici klasöründe de aynı işin betikleri (`atif_duzelt.py`, `atif_derle.sh`) duruyor. Bu yüzden değişiklik paralel atıf denetimine ait görünüyor.
- `raporlar/hakem_2026-12-25/` klasörü de koşu sırasında oluştu. Codex günlüğündeki komutlarda bu klasöre ya da yasaklı klasörlere erişim izi bulunmadı. MiniMax'in günlüğü yalnız son iletiyi içeriyor; hangi dosyaları okuduğu denetlenemedi.
- `results/` ve `raporlar/konsey_2026-10-29/` değişmedi (sha256 karşılaştırması). HEAD aynı.

## 3. Kararlar

| | Codex | MiniMax |
|---|---|---|
| Karar | Büyük revizyon (IEEE Access'in ikili sisteminde "yeniden gönderime açık ret") | Büyük revizyon, "ret değil"; olduğu gibi gönderilirse ret riski yüksek |
| Q1-Q2 | Düzeltmelerden sonra "Q1–Q2 düzeyinde değerlendirilebilecek bir ölçüm makalesi" | Yöntem ve şeffaflık IEEE Access ortalamasının üstünde, katkının önemi ve sunum altında; yayımlanabilir, ama okunabilir olması gerekir |
| Hedef uzunluk | 19 sayfa ve ayrı çevrim içi ek | 20 sayfa |
| PDF sonrası ilk hüküm | değişmedi | değişmedi |

## 4. Bulgular

### 4.1 İki üyenin de söyledikleri

| # | Bulgu | Şiddet (Codex / MiniMax) | Yer | Kanıt |
|---|---|---|---|---|
| O1 | Başlık ve özet kanıttan geniş okunuyor. Codex: başlık sabit panelde ölçülen simetri ve yönle sınırlanmalı. MiniMax: başlık blok G ve A'nın sonucunu taşımıyor. | major / major | main.tex 72-74, 137; 01:16-29; 05:19-24; 06:12 | kanıtlı |
| O2 | Blok G'nin "largely explained by the robustness level" hükmü ortak eğime dayanıyor. σ tanımı gereği −ω/2 içeriyor; aile içi eğimler −2,096 ve −0,626; yalnız ResNet doğrusuna göre fark −0,182. Niteleme hükmün yanında durmalı. | major / major | 04:599-602; Tablo 10, Şekil 13 | kanıtlı; föy 2791, 2798, 2871 kendim açtım |
| O3 | Hücre başına iki koşu; Welch ile havuzlanmış sonuçlar aynı kararı çok farklı hassasiyetle veriyor (H2: Welch-Holm 0,0415, havuzlanmış 0,0009). | minor ve genel major içinde / major | 03:270; 04:231; Tablo 6 | kanıtlı; föy 1527, 3143-3145 kendim açtım |
| O4 | Makale çok uzun; sonuçlar, karar kuralları ve sınırlar birçok kez anlatılıyor. | major / major | bütün makale | kanıtlı |
| O5 | Aynı koşul cümlesi ve aynı hüküm etiketi birçok yerde yineleniyor. | minor / minor | main.tex 137; 01:45; 04:517; 05:19; 06:14 | kanıtlı |
| O6 | Yenilik taraması (2017 - Ekim 2026) belgelenmemiş: veri tabanı, sorgu, ölçüt yok. | minor / minor | 02:39 | kanıtlı |
| O7 | "Leakage ablation" makalede tanımlanmadan sınırlılıklarda geçiyor. | minor / minor | 05:80; 03:88 | kanıtlı; kendim açtım |
| O8 | Şekil 7'de "floor for q" yanlış okunuyor: eşik q'ya değil G'ye konuyor (G ≤ 0,10). | major / minor | Şekil 7, 04:197-202 | kanıtlı; şekli kendim açtım |
| O9 | Şekil 1 ikinci ekin hücrelerini ve 28 modelli matrisi göstermiyor. | minor / minor | Şekil 1, 03:36-41 | kanıtlı |
| O10 | Şekil 5 okunması zor (Codex: sıkışık, destek ile öngörü karışıyor; MiniMax: ortak eksen negatif satırlarda okunmuyor). | major / minor | Şekil 5, 03:280-285 | kanıtlı |
| O11 | Üretilmeyen kayıtlı analizler yeterince görünür değil. Codex tam envanter istiyor, MiniMax sınırlılıklarda bir cümle. | major / minor | 03:314 | kanıtlı |
| O12 | ATEEC 2026 ön sürümünün durumu güncellenmeli; kaynakçada "Proc." biçiminde, notunda "submitted". | major / minor | 01:51; references.bib; cover_letter.tex; declarations.txt §4 | kanıtlı; kendim açtım |
| O13 | "En iyi saldırı" sonucu yalnız denenen saldırı kümesini kapsıyor; uyarlanmış TGR doğrulanmamış. | minor / minor | main.tex 137; 04:333-336; 05:74 | kanıtlı |
| O14 | İkinci ek ve 7 Kasım analizleri açık deponun dışında. Codex: başlığı sınırlayan sonuçlar bu yüzden doğrulanamıyor. | major / minor | main.tex 180; declarations.txt §2 | kanıtlı; kendim açtım |

### 4.2 Yalnız Codex

| # | Bulgu | Şiddet | Yer | Kanıt |
|---|---|---|---|---|
| C1 | "Zayıf kaynak" iki anlamda kullanılıyor: düşük giden aktarım ve pozitif ρ. q, giden farka göre normalize edilmiş gelen farkı da ölçüyor: q = 1/2 + (b_R − b_V)/(2G). ρ tek başına kaynağa içkin katkıyı sınırlamaz; 05:24'teki "which the directional term bounds here" çıkarılmalı. | major | 01:16-29; 03:167-178; 05:24, 36 | kanıtlı; özdeşliği sayısal sınadım, tutuyor |
| C2 | Önerme 1(b)'deki yükleme, s serbestken zorunlu değil, olası bir yeniden yazım; kısıtlı uyum ve referans kodlaması belirtilmeli. | major (C1 içinde) | 03:173-178 | kanıtlı (cebir); ayrıca sınamadım |
| C3 | −0,021, H1'in (−0,364) düzeltilmiş hâli değil: H1 iki hücreyi, G 15 modeli karşılaştırıyor. Yalnız ω'ya göre artık alıp aileleri karşılaştırmak aile katsayısını küçültüyor; ortak modelde −0,043. H1'in −0,300 ve −0,065 bileşenleri ana metne alınmalı. | major | main.tex 137; 01:34; 04:599-607; 05:19; 06:12 | kanıtlı; föy 2791, 2798, 3066-3068 kendim açtım, cebiri sınadım |
| C4 | 04:671 genel özdeşliği p = 1 özel denklemine bağlıyor. 04:678 ortak-doğruyu kapsam dışı sayarken 04:685 özdeşliğin üç protokolü kapsadığını söylüyor. h ölçeğinde "only" ve "do not depend" ifadelerinde hata terimi korunmalı; p ≥ 0,989 yalnız incelenen 36 yön için. | major | 01:40; 03:221-240; 04:667-685 | kanıtlı; föy 941-942, 1073, 1075, 1161, 1764 kendim açtım |
| C5 | Mahmood verisi yeniden puanlanmış gibi anlatılıyor; −0,59 ölçüm değil, p = 1 varsayımıyla öngörü. | major | 05:41 | kanıtlı; föy 649 kendim açtım ("p=1 (ust sinir)") |
| C6 | Kayıt öncesi görülen veri "birinci tohum"dan fazla; "before any ... runs" ifadeleri ilgili tam koşularla sınırlanmalı. | major | 01:19; 03:28, 195, 302-314 | kanıtlı (ön kayıt satırları) |
| C7 | "This bridge ... is what H1 tests" yanlış: köprü S1'dir (R224-scr ile R32), H1 V-scr ile R224-scr karşıtlığıdır. S1'in Welch aralığı eşdeğerliği göstermiyor. | major | 04:241 | kanıtlı; metni ve föy 1526'yı kendim açtım |
| C8 | Şekil 7'de "not set" denen Liu çiftinin q'su (0,547) dipnottaki 0,864 ortalamasına giriyor. | major | Şekil 7; 04:396 | kanıtlı; föy 1932, 1945 kendim açtım, (1,364+0,682+0,547)/3 = 0,864 |
| C9 | 0,22 ve 0,48 puanlık paylar için "below the 0.18 to 1.83 points" yazıyor; ikisi de aralığın içinde. | minor | 07:122 | kanıtlı; föy 1245, 1246, 1280 kendim açtım |
| C10 | "The third cannot fail once Eq. (7) holds" doğru değil; r_cond değişince eğim zorunlu pozitif olmaz. | minor | 07:126 | kanıtlı (gerekçe) |
| C11 | "The factorization is exact" yanındaki çarpımlar 37,91 ve 29,12 veriyor; 37,93 ve 29,14 değil. | minor | 04:54 | kanıtlı; hesabı kendim yaptım |
| C12 | Toplamsal bölüşümde +1,30'luk artık yazılmamış. | minor | 04:67 | kanıtlı; föy 390 kendim açtım |
| C13 | "Both-correct Mantel test" üretilmedi deniyor; sapma kaydına göre keşifsel yeniden hesabı var. | major (envanter) | 03:314; ONKAYIT_SAPMALAR.md | kanıtlı; kaydı kendim açtım |
| C14 | "No ViT at native resolution was trained" ifadesi Tablo 12'deki yerel ViT kontrolüyle çelişiyor. | minor | 04:241; 07:40-60 | kanıtlı; kendim açtım |
| C15 | İki ImageNet başlangıçlı çiftte potansiyel payı "undefined" deniyor; föyde 0,037 ve 1,896 var. Raporlanmama ölçütü yazılmalı. | minor | 04:82, 241 | kanıtlı; föy 1577-1578 kendim açtım |
| C16 | V-scr için w Tablo 1'de 55,53, Tablo 5'te 55,63; kaynak farkı yazılmamış. | minor | Tablo 1, 5 | kanıtlı; föy 29, 1496 kendim açtım |
| C17 | H3'ün +0,003'ü zıt basit etkilerin (+0,070, −0,064) ortalaması; özet bunu söylemeli. "Moves only the ViT" yerine ResNet tahmini verilmeli. | major (C7 ile) | main.tex 137; 04:223, 236 | kanıtlı |
| C18 | "No effect" (C1) ve "refuted" kayıtlı kuralın adları; eşik yanında yazılmalı. C1'in görüntü aralığı sıfırı içermiyor. | minor | 04:151, 558-566, 615 | kanıtlı |
| C19 | K-c bootstrap'ında 284 yeniden çekim ön kayıt gereği raporlanmalı. | minor | 04:147, 158 | kanıtlı; föy 1595, 1850 kendim açtım |
| C20 | Yüzde/olasılık ölçeği, logit kırpma sınırları ve boş maske davranışı metinde yok. | minor | 03:132-240 | kanıtlı |
| C21 | Şekil 16 ve 17 ile Tablo 4 ve 10 yanıltıcı ya da karışık (tam eşitlik izlenimi, dört protokol açıklığı, aralık sütununda p). | major | Şekil 16-17, Tablo 4, 10 | kanıtlı |
| C22 | WRN'nin %62,76'sından mimariden büyük etki çıkarılamaz; kapasite, veri ve tarif birlikte değişiyor. | minor | 05:53 | kanıtlı |
| C23 | "Every model is trained ... 8/255" ve "Everything above uses one conditioning protocol" fazla genel. | minor | 04:667; 05:80 | kanıtlı |
| C24 | [11] Krizhevsky raporunda Hinton yazar değil. | minor | references.bib | kanıtlı; paralel iş koşu sırasında düzeltmiş |
| C25 | [16] Demontis için "separates ... alignment terms" kavramsal benzerlik olarak yazılmalı; [8], [51], [24], [7] için bağlam düzeltmeleri. | major / minor | 05:24; 02:35, 55 | kanıtlı (birincil kaynak bağlantılı); doğrulamadım |
| C26 | "Headline", "the title stands" gibi ifadeler editoryal süreci sonuç yerine koyuyor; bazı paragraflar tek soruya odaklanmıyor. | minor | 03:275; 04:241, 536, 599, 607, 611, 621 | kanıtlı |

### 4.3 Yalnız MiniMax

| # | Bulgu | Şiddet | Yer | Kanıt |
|---|---|---|---|---|
| M1 | Yönlü terimin denkliği beş koşula bağlı; logit ölçekteki işaret değişiminin anlamı özete taşınmalı. | major | main.tex 137; 04:506-517, 621 | kanıtlı |
| M2 | Mutlak gürbüzlük düşük (AA 37,93 ve 29,14); "sonuçlar bu zayıf eğitim rejimine koşullu" cümlesi eklenmeli. | major | Tablo 1; 03:80; 05:65 | sayılar kanıtlı; %46-50 kıyası üyenin kendi notuyla kanıtsız |
| M3 | Tanımlanabilirlik "ilk katkı" olarak iddialı; cebirsel olarak basit. | minor | 01:23; 03:173-178 | kanıtlı |
| M4 | p = 0,877 WRN'ye, 1,58 puan temiz ViT-Tiny'ye ait; tek cümlede birleşmiş. | minor | 04:671 | kanıtlı; föy 868-869 kendim açtım |
| M5 | Köprüde ρ'nun Welch aralığı [−0,114; +0,072] verilmemiş. | minor | 04:241 | kanıtlı; föy 1562 kendim açtım |
| M6 | A ve G için kayıt öncesi −0,029 değerlerinin FOY yorumu yok; aynı sayı kopya hatası sanılabilir. | minor | 03:308 | kısmen: paragrafın üstünde KAYNAK yorumu var (03:307) |
| M7 | V-scr'nin maskeleme kuralı dışında olduğu netleşmeli. | minor | 04:339, 618 | kanıtlı; föy 1517 kendim açtım |
| M8 | Özetin aralık tanımı, G ve ImageNetV2'nin görüntü aralıklarını gizliyor. | minor | main.tex 137 | kanıtlı; Codex mevcut iki aralık için tanımı doğru buluyor |
| M9 | "The same happens on CIFAR-10" keşifsel bulguyu kayıtlı sonuçla aynı statüde gösteriyor. | minor | 01:29 | kanıtlı |
| M10 | Highlights 5 protokol yayılımını koşu SD'leriyle yan yana koyuyor; Ek B bu oranın kanıt sayılmadığını söylüyor. | minor | highlights.txt; 07:111 | kanıtlı; kendim açtım |
| M11 | Yapay zekâ beyanı ile CRediT arasında gerilim. | minor | main.tex 188; declarations.txt | kanıtlı; CRediT'i kendim açtım (birinci yazar: Software, Writing -- original draft) |
| M12 | Şekil 17: öngörü çizgisi hata çubuğu sanılabilir; sağda beş nokta sıfırda, açıklanmamış. Şekil 13: "ink edge" altyazıda yok. | minor | Şekil 13, 17 | kanıtlı (üyenin hesabı) |
| M13 | Dosya adları ile basılı şekil numaraları tutmuyor (fig13-fig17 → Şekil 15-19). | minor | paper/figures_v3 | kanıtlı |
| M14 | Kısaltma yoğunluğu, "exploratory" tekrarı, "robust" sözcüğünün iki anlamı, "–" işaretinin üç anlamı, uzun başlık. | minor | 03:120, 275; 04 ve 05 | kanıtlı |
| M15 | Holm, TOST, McNemar, bootstrap, Hoyer kullanılıyor ama kaynak gösterilmiyor. | minor | 03:275; 04:54; 07:40 | kanıtlı; references.bib'de bu adlarla kayıt bulmadım |
| M16 | Lisans makalede yok; süre aşımının ayrıntısı gövdede yok; standart eğitimli ViT'nin düşük temiz doğruluğu girişe taşınmalı. | minor | main.tex 180; 04z:19; Tablo 1 | kanıtlı |

### 4.4 Güçlü bulunan yanlar

İki üye de sabit dış paneli, olumsuz sonuçların açık yazılmasını ve Şekil 13 ile G'nin tutulmasını öne çıkardı. MiniMax ayrıca ön kayıt zincirini, protokol katmanını ("en aktarılabilir bulgu") ve sınırlılıklar bölümünü; Codex çift ile panel ayrımını (+0,115 ve +0,012) ve ImageNetV2'nin betimsel etiketini korunmalı saydı.

## 5. Ayrışılan noktalar

| Konu | Codex | MiniMax |
|---|---|---|
| Kanıtın taşımadığı iddia var mı | Var: 04:241, 05:24, 05:41, 07:122, 07:126 | "Kanıtın taşımadığı bir iddia da bulmadım"; sorun çerçevede |
| Blok G'nin sunumu | Kayıtlı karar kalsın; −0,021 H1'in düzeltilmişi gibi okunmasın | G ana mesaj olsun, özette ikinci cümleye çıksın |
| Yeni başlık | "Symmetry and Direction in Adversarial Transfer Between ViT-Tiny and ResNet Models Under Different Initializations" | "...than a Less Robust One" ya da "...: Decomposing CNN-ViT Adversarial Transfer" |
| Tablo 11 ve Şekil 14 | Şekil kalsın, tablo eke | Tablo kalsın, Şekil 14 çıksın |
| Tablo 5 | Koşu dökümü eke | Kalmalı |
| Tablo 14 | Zıt ρ etkileri Tablo 6'ya, kalanı eke | Ek D bütünüyle dışarı |
| Sınırlılıklar | 05:65-88 yaklaşık 700 sözcük kısalsın | Korunsun, madde yapılabilir |
| Kısaltma ölçeği | yaklaşık 7.750 sözcük | yaklaşık 2.900 sözcük ve 6 sayfa şekil/tablo |
| [16] ve [8] atıfları | Bağlam düzeltmesi gerekli | Bildiği kaynaklarda uyum var |
| Şekiller | Beş major (5, 7, 13, 16, 17) | Major yok (beş şekli inceledi) |

## 6. Kısaltma önerileri

Sözcük kazançları üyelerin kendi sayımıdır. Codex'inki betikli (`calisma/codex-gpt-6/sayim.py`), MiniMax'inki elle. Satır grupları farklı olduğundan toplanmamalıdır.

| Yer | Öneri | Kazanç (Codex / MiniMax) | Bilimsel bedel | Üye |
|---|---|---|---|---|
| 03:302-324, Şekil 6 | Ön kayıt anlatısı eke, kısa özet kalsın | 690 / yaklaşık 780 | Yüksek (Codex): yalnız ek birlikte yayımlanırsa | 2 |
| 07:23-96, 98-126, 128-187 | Ek A-D çevrim içi eke | 1.294 / yaklaşık 1.490'ın çoğu | Orta; başarısız öngörüler erişilebilir kalmalı | 2 |
| 01:19-49 | Katkı ve sınır paragrafları kısalsın | 733 / yaklaşık 500 | Düşük; 01:51 kalsın | 2 |
| 05:19-36 | Sonuç özeti ve Önerme 1 tekrarı | 678 / yaklaşık 320 | Düşük | 2 |
| 04:536, 602-621, 624-649 | İkinci ek anlatısı kısalsın | 559 / yaklaşık 160 | Orta; B'nin başarısızlığı ve A'nın işareti kalmalı | 2 |
| 04:667-688, Şekil 15 ve 17 | İki şekil eke, Şekil 16 kalsın | 454 / 139 ve 2 şekil | Orta; SVHN karşı örneği kalmalı | 2 |
| 04:75, 108-131 (Tablo 3) | Eke | 205 / 185 ve tablo | Pilot ile sınama ayrımı kaybolmamalı | 2 |
| 04:521-526 (Şekil 12) | Çıksın | 504'ün içinde / 61 ve şekil | Yok ya da düşük | 2 |
| 03:280-285 (Şekil 5) | Eke | 246'nın içinde / 73 ve şekil | Orta (Codex) | 2 |
| 02 | Kısalsın | 208 (19-23) / 230 (39, 47, 55) | Düşük | 2, farklı satırlar |
| 05:65-88 | Sınırlılık ve gelecek iş birleşsin | 701 | Orta | 1 (Codex) |
| 04:220-245, 251-279 | Tablo 5 dökümü, S3-S7 eke | 644 | Orta; S1, Welch, basit etkiler kalmalı | 1 (Codex) |
| 04:369-396, 401-435 | Şekil 10 ve Tablo 8 üst bloğu eke | 504 (Şekil 12 ile) | Orta | 1 (Codex) |
| 06:12-16 | Tek paragraf | 327 | Düşük | 1 (Codex) |
| 04:141-158 | Tablo 4 cümle cümle okunmasın | 315 | Düşük | 1 (Codex) |
| 03: Şekil 1 çıksın, Şekil 3 denklemlere insin, Şekil 4 eke | | 246 (Şekil 5 ile) | Orta | 1 (Codex) |
| 04z:15-29 | Donanım dökümü eke | 193 | Düşük | 1 (Codex) |
| 04:503-517 | Sıkıştırılsın | yaklaşık 210 | Her-ikisi-doğru analizi daralır | 1 (MiniMax) |
| 04:653-658 (Şekil 14) | Çıksın | 67 ve şekil | Tablo 11 varken yok | 1 (MiniMax); Codex tersini öneriyor |

İki üyenin de "çıkarılmasın" dedikleri: ayrıştırma tanımı ve paydalar, blok G ile Şekil 13, CIFAR-100'deki çürütme, sapma beyanlarının en az özeti.

## 7. Önerilen eksik kaynaklar

Hepsi **doğrulanmadı** işaretlidir. Son sütun yürütücünün yalnız varlık denetimidir (arXiv kaydı, web araması); içerik uyumu denetlenmedi.

| Üye | Künye (üyenin verdiği) | Varlık denetimi |
|---|---|---|
| Codex | Transferability Bound Theory: Exploring Relationship between Adversarial Transferability and Flatness, NeurIPS 2024 | Başlık var (arXiv 2311.06423) |
| Codex | Boosting Adversarial Transferability with Spatial Adversarial Alignment, NeurIPS 2025 | Başlık var (arXiv 2501.01015) |
| MiniMax | Holm 1979, Scand. J. Stat. 6(2) 65-70 | bakılmadı |
| MiniMax | Schuirmann 1987, J. Pharmacokinet. Biopharm. 15(6) 657-680; ya da Lakens 2017, SPPS 8(4) 355-362 | bakılmadı |
| MiniMax | McNemar 1947, Psychometrika 12(2) 153-157 | bakılmadı |
| MiniMax | Efron ve Tibshirani 1993, An Introduction to the Bootstrap | bakılmadı |
| MiniMax | Hoyer 2004, JMLR 5, 1457-1469 | bakılmadı |
| MiniMax | Bradley ve Terry 1952, Biometrika 39(3/4) 324-345 | bakılmadı |
| MiniMax | Yin, Radev, Li, Narang, Spink 2019, "A Fourier perspective on model robustness in computer vision" | Başlık var, **yazarlar yanlış**: arXiv 1906.08988 Yin, Gontijo Lopes, Shlens, Cubuk, Gilmer |
| MiniMax | Bai, Mei, Yuille, Xie 2022, "How robust are modern neural networks? ...", ECCV 2022 | **Bulunamadı** (alphaXiv ve web araması); uydurma olabilir |
| MiniMax | Aldahdooh, Hamidouche, Déforges 2021, "Adversarial robustness of visual transformers" | **Başlık tutmuyor**: bu yazarların 2021 kaydı "Reveal of Vision Transformers Robustness against Adversarial Attacks" (arXiv 2106.03734) |

## 8. Sayı izleme

Codex 29 satır, MiniMax 30 satır ve 15 ek küme izledi. İkisi de sayı aktarımında uyuşmazlık bulmadı. Codex iki satıra not düştü: +5,13/−2,03'te artık eksik, −0,59'un anlamı yanlış sunuluyor.

Yürütücünün föyde açıp tuttuğunu gördüğü değerler: q 0,936 (1587), ρ +0,012 (1588), Δseed +0,566 (1589), H1, H2, H3 (1526-1528), korunma oranı 0,960 (1624-1625), CIFAR-100 q 0,840 ve ρ +0,143 (1838-1839), G artığı −0,0210 (2791), ε 16/255'te +0,150 (2849), her-ikisi-doğru +0,188 ve q 0,577 (2911, 2919), AutoAttack 37,93 ve 29,14 (16-17), +4,36 ve +19,37 (160, 162). MiniMax'in "izlemedim" dediği hücreler arası benzerlikler de tutuyor (3022-3024, 3029-3030).

## 9. Yürütücünün gözlemleri

- MiniMax'in satır göndermelerinde kaymalar var: başlık için 74-76 diyor (doğrusu 72-74), veri erişimi için 168-172 (doğrusu 180), giriş için 33 ve 44 (doğrusu 34 ve 45). Bulgunun kendisi bundan etkilenmiyor, ama düzeltmede satır yeniden aranmalı.
- MiniMax "kanıtın taşımadığı iddia yok" derken Codex'in C7, C9 ve C11 bulgularını yakalamamış. Bu üçü metinde ve föyde doğrulanıyor.
- Codex'in C3 cebirini (iki aşamalı fark = aile katsayısı × Var(MD)/Var(D)) ve C1'deki q özdeşliğini yapay sayılarla sınadım; ikisi de tutuyor.
- Codex'in C24 bulgusu koşu sırasında paralel iş tarafından düzeltildi. Kaynakça değiştiği için iki üyenin `references.bib` satırları artık kaymış durumda.
- Uygulanabilirlik sınaması bu turda istenmedi.
- `konsey.py` WSL ağ yolunu (`\\wsl.localhost\...`) desteklemiyor: Codex `C:\Windows` içinde, MiniMax var olmayan bir yolda açılırdı. Betik değiştirilmedi; geçici bir sarmalayıcı kullanıldı. İkinci aşamada da gerekecek.

## 10. Gemini, bağımsız okuma (revize sürüm)

**Sürüm farkı:** Codex ve MiniMax 32 sayfa, 19 şekillik sürümü okumuştu. Gemini kısaltılmış ve düzeltilmiş sürümü okudu (kayıt 40804be ve sonrası, 16 şekil, 14 tablo). Bu yüzden Gemini'nin bir bulguyu yazmaması, ona katılmadığı anlamına gelmez; bulgu düzeltilmiş olabilir. Satır numaraları bu sürüme aittir ve metin koşu sırasında da değişti (03, 04 ve 06 dosyaları 14:51'de).

### 10.1 Durum

- Görev: `sorular/MAKALE_KONSEY_1G.md` (sha256 333b1926…). Sorular ve yanıt biçimi aynı; durum bölümü, şekil listesi ve yasaklı klasörler güncellendi. Bağımsızlık için git geçmişi de kapatıldı, çünkü kayıt iletileri önceki bulguları anlatıyor.
- Yanıt: `yanitlar/MAKALE1G_antigravity-gemini-4-neon.md`, 306 satır, çıkış 0, 11,4 dk. İstenen model `gemini-4-neon-high`; günlükte ayrıca model adı yok.
- Sınır: Gemini'ye bağlanan bir ihlal bulunmadı. Koşu sırasında `paper/` altında değişen dosyalar İngilizce metin, Türkçe ayna, şekil hattı ve kapak mektubunun derlemesidir; `arsiv/b2_yardimci/` altında dört kapı sınama dosyası, `logs/_a3/` altında bir görüntü oluştu. Bunlar o sırada süren metin ve şekil işine benziyor. Gemini'nin günlüğü yalnız son iletiyi içerdiği için bu, günlükten kanıtlanamadı. `results/` ve `raporlar/konsey_2026-10-29/` değişmedi.

### 10.2 Karar

- **Büyük revizyon.** PDF sonrası ilk hüküm de buydu.
- **Q1-Q2:** "Evet, revizyon sonrası". Metodolojik dürüstlük ve ölçüm hijyeni dergi ortalamasının üzerinde; çekirdek katkı günlük üslubu ve kopuk eklerin altında kalıyor.
- **Uzunluk:** Makale "hâlâ belirgin biçimde uzun". Hedef 17-19 sayfa, 10-11 şekil, yaklaşık 8 tablo.
- **Güçlü yanlar:** tanımlanabilirlik ve ayrıştırma; protokol ve h ölçeği; çürütmelerin açık yazılması; üç veri kümesinde gradyan hizalanması.

### 10.3 Bulgular

"Kendim açtım" dışındaki satırlarda kanıt üyenin gösterdiği yerdir.

| # | Bulgu | Şiddet | Yer | Kanıt |
|---|---|---|---|---|
| Y1 | Başlık "farklılık"ı öne çıkarıyor; blok G, A ve B bunu sınırlıyor. Ya tamamlanmış bir V-scr+ koşusu eklenmeli ya da karışmanın çözülmediği daha erken söylenmeli. | major | main.tex 66-68; 04:486-548; 05:19-22 | kanıtlı; föy 2714, 2791 kendim açtım |
| Y2 | Manşeti sınırlayan ikinci ek ile 7 Kasım analizleri açık depoda yok; SWSL ağırlıkları dışında hepsi eklenmeli. | major | main.tex 183; declarations.txt 57; cover_letter.tex 90 | kanıtlı |
| Y3 | Hücre başına iki koşu. A, B, C1, C2, G hükümleri koşu değişkenliği içermeyen görüntü aralıklarına dayanıyor; koşu t aralıkları A'nın σ farkında ve C2 etkileşiminde sıfırı içeriyor. Bunlar Tablo 8'e taşınmalı. | major | 03:268; Tablo 8; 04:527-536 | kanıtlı |
| Y4 | 27 sayfa, 30 şekil ve tablo; metin kronolojik denetim günlüğü gibi okunuyor. | major | bütün makale | kanıtlı |
| Y5 | Girişteki "three behavioral readings" hiçbir yerde adlandırılmıyor. | major | 01:39 | kanıtlı; cümleyi kendim açtım |
| Y6 | Şekil 11: ana satırdaki −0,20 ve +0,10 yalnız öngörülen büyüklük, ama "registered region" diye gölgeli. | major | fig12_estimates_forest.png; 03:272 | kanıtlı; şekli kendim açtım |
| Y7 | Günlük dili: "an internal review" dört kez; betik ve makine aksaklıkları, kayıt karmaları ana metinde. | major | 03:299-314; 04:451, 542; 04z:15-17; 07:140 | kanıtlı; dört geçişi kendim saydım |
| Y8 | Kapak mektubu 26 sayfa diyor, PDF 27 sayfa. | major | cover_letter.tex 78 | okuma anında doğru; **şimdi geçersiz**, 15:00'teki PDF 26 sayfa |
| Y9 | Tablo 11 yalnız IV-E'de anılıyor ama Ek A'da duruyor. Tablo 12 Ek D'de, ama Ek D metni onu tanıtmıyor. | major | 07:87-106, 140-167; 04:70, 289 | kanıtlı; kendim açtım |
| Y10 | ImageNetV2 modellerinin kendi normalizasyonuyla kullanıldığı ve Singh çiftindeki fark yazılmamış; sapma kaydı bunu açık iş saymıştı. | minor | 03:206-207; ONKAYIT_SAPMALAR.md not 8 | kanıtlı; metni kendim açtım, cümle yok |
| Y11 | Özet, blok A'nın negatif σ_T sonucunu taşımıyor. | minor | main.tex 138 | kanıtlı |
| Y12 | TGR uyarlaması doğrulanmamış; bu uyarı IV-E'de ve Şekil 9 altyazısında yok. | minor | 04:289-302; 05:60 | kanıtlı; IV-E ve altyazıyı kendim açtım |
| Y13 | Şekil 5: "no rule" yazan ImageNetV2 satırlarında eşdeğerlik bandı çizili; H10 ve H10k'de "≥" yok. | minor | fig5_registry_map.png | kanıtlı; şekli kendim açtım |
| Y14 | Şekil 1: (a) ve (c) 20 modeli, (d) ikinci eki gösteriyor. | minor | fig1_study_overview.png | kanıtlı |
| Y15 | Şekil 9'da seçilen saldırı okunmuyor; Şekil 4'te iki gri ton yakın; Şekil 12(b) göstergesi aralığın yalnız görüntüye dayandığını söylemiyor; Şekil 11'de 16/255 aralık metni bandın üstünde; Şekil 13 SVHN ekseninde negatif işaret yok. | minor | ilgili şekiller | kanıtlı; Şekil 11'i kendim açtım |
| Y16 | Tablo 4'te V-scr boşlukları Tablo 1'e bağlanmalı; Tablo 5'te Welch %95, Tablo 13'te %90. | minor | Tablo 4, 5, 13 | kanıtlı |
| Y17 | Yenilik taraması Ekim 2026'da bitiyor, [88] ise Aralık 2026 tarihli. | minor | 02:38; references.bib | kanıtlı; ikisini kendim açtım (arXiv:2612.15845) |
| Y18 | [89] için "no attack shows a consistent correlation" cümlesi tam metinden doğrulanmalı. | minor | 04:512 | üye tam metne erişemedi |
| Y19 | [16] için "Proc." biçimi yanlış izlenim veriyor; ön sürüm hakemlere verilmeli. | minor | references.bib | kanıtlı |
| Y20 | Aynı kalıplar yineleniyor ("largely explained" altı kez, koşul cümlesi dört kez); sınırlılıklar duvar gibi. | minor | main.tex 138; 01, 04, 05, 06 | kanıtlı |
| Y21 | Şekil ve tablolar ilk anılış sırasıyla numaralı değil. | minor | 03:219, 268; 04:70, 192, 289 | kanıtlı |
| Y22 | Özet tam 250 sözcük; tireli sözcükler ayrı sayılırsa sınır aşılabilir. | minor | main.tex 138 | kanıtlı; 250'yi kendim saydım |
| Y23 | PyTorch 2.14.1 ve torchvision 0.29.1 sürümleri günlükten yeniden doğrulanmalı. | minor | 04z:17 | kuşku, kanıtsız |
| Y24 | `highlights.txt` içindeki iç notlar portala sızabilir. | minor | highlights.txt 43-55 | kanıtlı |

### 10.4 Sayı izleme

Gemini 16 sayı grubu izledi, hepsini tutuyor buldu. Yürütücü şu değerleri föyde açtı, hepsi tutuyor: AutoAttack (16-17), toplamsal bölüşüm (390), H1-H3 (1526-1528), K-a ve K-b (1587-1588, 1838-1839), korunma oranı (1622, 1624), ImageNetV2 (1938-1939), gradyan (1971, 1984), blok B ve G (2714, 2791, 2798), bütçe okumaları (2845-2847, 2849), her-ikisi-doğru (2911, 2914, 2923, 3241), ikinci makine (3205, 3217, 3221), protokol eğimleri (1038-1039, 1073, 1075), S5 (1567).

### 10.5 Kısaltma önerileri

Üyenin toplamı: yaklaşık 2.600-2.800 sözcük, 4-5 şekil, 5-6 tablo, 8-9 sayfa. "Önceki üyeler" sütunu 32 sayfalık sürüme dair görüştür.

| Yer (revize sürüm) | Öneri | Kazanç | Bedel (üyeye göre) | Önceki üyeler |
|---|---|---|---|---|
| 07:23-85 (Ek A, Tablo 10, Şekil 15-16) | Ek malzemeye | 302 sözcük, 1 tablo, 2 şekil | çok düşük | ikisi de |
| 07:107-134 (Ek B, C) | Ek malzemeye | 581 | düşük | ikisi de |
| 07:135-222 (Ek D, Tablo 12-14) | Ek malzemeye | 84 ve 3 tablo | çok düşük | ikisi de; Codex zıt basit etkilerin ana metinde kalmasını istiyordu |
| 03:287-314 (ön kayıt) | 933 sözcükten 250-300'e | 650 | çok düşük | ikisi de; Codex bedeli yüksek saymıştı |
| 04z:7-24 | Tek paragraf | 185 | yok | Codex |
| Şekil 1 | Çıksın ya da Şekil 2 ile birleşsin | 1 şekil | yok | Codex |
| Şekil 4 | Ek malzemeye | 1 şekil | düşük | Codex |
| Tablo 11 | Çıksın | 1 tablo | çok düşük | hayır; Codex tabloyu tutup şekli eke almıştı |
| Şekil 6 ya da Tablo 3 | Biri sadeleşsin | 1 şekil | çok düşük | kısmen |
| 04:448-566 (ikinci ek) | 1.188 sözcükten 750'ye | 400 | düşük | ikisi de |
| 05:15-68, 01:24-39 | Yinelemeler ayıklansın, sınırlılıklar 697'den 400'e | 450-550 | yok | Codex; MiniMax sınırlılıkları korumak istemişti |

Çıkarılmasın dedikleri: Önerme 1 ve ayrıştırma, 2×2 tasarım, iki panel sınaması, IV-H ve blok G (Tablo 8, Şekil 12), gradyan hizalanması, protokol katmanı, kısaltılmış ön kayıt özeti.

### 10.6 Önerilen kaynaklar

Hepsi **doğrulanmadı** işaretlidir. Yürütücü yalnız başlıkların arXiv'de bulunduğunu denetledi; beşi de var.

- Tramèr vd. 2017, "The Space of Transferable Adversarial Examples" (arXiv 1704.03453)
- Ilyas vd. 2019, "Adversarial Examples Are Not Bugs, They Are Features", NeurIPS (1905.02175)
- Wu vd. 2020, "Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets", ICLR (2002.05990)
- Xie vd. 2019, "Improving Transferability of Adversarial Examples with Input Diversity", CVPR (1803.06978); "input diversity" saldırısının kaynağı olarak
- Paul ve Chen 2022, "Vision Transformers are Robust Learners", AAAI (2105.07581)

### 10.7 Öteki iki üyeyle karşılaştırma

**Örtüşenler (revizyondan sonra da söylenenler):** büyük revizyon; başlığın kanıttan geniş okunması (O1); iki koşu sınırı (O3); uzunluk ve yineleme (O4, O5); Şekil 1 ve 5 (O9, O10); ATEEC durumu (O12); TGR'nin kapsamı (O13); açık depo boşluğu (O14). Codex de "three behavioral readings" cümlesinin çıkarılmasını, aynı bölge gölgesinin ayrılmasını ve `highlights.txt` notlarının ayrılmasını istemişti. Üç üye de sayı aktarımında hata bulmadı.

**Ayrışanlar:**

| Konu | Gemini | Codex / MiniMax |
|---|---|---|
| Yeni eğitim | Seçenek olarak tamamlanmış V-scr+ koşusu | Codex: daraltılmış makale için yeni eğitim şart değil |
| Skip Connections Matter | Eklensin | Codex: bu tür cümleler kısalsın; revizyonda çıkarılmış |
| Tablo 11 ile Şekil 9 | Tablo çıksın, şekil kalsın | Codex tersini önermişti |
| Sınırlılıklar | Kısalsın | MiniMax: korunsun |
| Blok G'nin ortak eğimi | Ayrı bulgu olarak yazmadı | İkisi de major saydı |
| Ön kayıt anlatısını kısaltmanın bedeli | Çok düşük | Codex: yüksek |

**Yalnız Gemini:** Y9 (Tablo 11-12'nin yeri), Y10 (normalizasyon cümlesi), Y13'ün ImageNetV2 bandı, Y17 (tarama tarihi), Y18, Y21, Y22.

### 10.8 Yürütücünün gözlemleri

- Y10'un konusu olan normalizasyon cümlesi önceki sürümde vardı ("normalization stays as each RobustBench model applies it"); kısaltmada düşmüş. Üyenin verdiği satır (ONKAYIT_SAPMALAR.md 55) bölüm girişidir, ilgili metin aynı başlığın 8. notudur.
- Skip Connections Matter önceki kaynakçada vardı (`wu2020skip`), bugünkünde yok.
- Kapak mektubu ile PDF'in sayfa sayısı şu an tutuyor (26), ama metin değiştikçe yeniden bakılmalı.

