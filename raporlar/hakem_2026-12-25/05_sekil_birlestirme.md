# Şekil birleştirmeleri ve iki şekil düzeltmesi (şekil kolu, 25.12.2026)

Beş işin beşi de kuruldu ve makaledeki şekil sayısı 19'dan 16'ya indi. Beş şekil kontrolcü, `fig_mm_pdf`, denge ve kalite (QC) kapılarının hepsinden geçti, bloklayıcı yok. Eski iki takımdan birleşen kestirim ve protokol şekillerinde hiçbir sayı kaybolmadı. Kayıt haritasında ise eski iki şeklin bir bölümü plan gereği çıktı; çıkanlar aşağıda tek tek yazılıdır ve bir kısmının metinde karşılanması gerekir. LaTeX derlemesi yapılmadı, yeni boyların sayfa düzenine etkisine bakılmadı.

Göreli yolların kökü depo köküdür. Eski hâllerin tamamı `paper/figures_v3/yapim/_eski_2026-12-25/` altındadır; eski boylar aynı klasördeki `yukseklikler.json` dosyasındadır.

## Boy ve kapı tablosu

| iş | kurulum adı | genişlik | eski boy (mm) | yeni boy (mm) | kontrolcü | fig_mm_pdf | denge | QC ayarlı | QC katı |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ş4 | fig1_study_overview | çift | 157,69 | 108,80 | PASS | PASS | kurulabilir | 95,7 PASS | 92,2 PASS |
| Ş2 | fig5_registry_map | çift | 164,47 (+ fig6 95,04) | 164,25 | PASS | PASS | kurulabilir | 95,7 PASS | 92,2 PASS |
| Ş5 | fig7_source_gap_split | çift | 64,00 | 61,00 | PASS | PASS | kurulabilir | 94,0 PASS | 94,0 PASS |
| Ş1 | fig12_estimates_forest | çift | 69,00 (+ addendum_sensitivity 92,00) | 89,10 | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |
| Ş3 | fig14_protocol_sets | çift | 62,00 (+ fig13 85,00) | 76,50 | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |

Sekiz eski şeklin boyu 789,2 mm, beş yeni şeklinki 499,7 mm'dir. Kazanç çift sütunda 289,5 mm, sütun cinsinden 57,9 sütun-cm'dir; altyazılar bu hesapta yoktur. Yeni fig12, eski fig12'nin 1,29 katıdır (sınır 1,3).

Kapı değerleri şuralardan okundu (`<kök>` yapım köküdür: study_overview, registry_map, source_gap_split, estimates_forest, protocol_sets):

| kapı | dosya | anahtar |
| --- | --- | --- |
| kontrolcü (şema) | `paper/figures_v3/yapim/visio/<kök>_mm_kontrol.json` | `verdict` |
| kontrolcü (veri) | `paper/figures_v3/yapim/charts/<kök>.mm.json` | `verdict` |
| fig_mm_pdf | `paper/figures_v3/qc/<kök>/fig_mm_pdf.json` | `<kök>.checks.*.verdict`, `issues` |
| denge | `paper/figures_v3/qc/<kök>/denge.json` | `sonuc` |
| QC | `paper/figures_v3/qc/<kök>/qc/report.json` ve `report.md`; özet `paper/figures_v3/qc/ozet_v3.json` | `<kök>.qc`, `qc_kati_karar` |

QC, makalenin kendisine değil düz bir okuma kopyasına karşı koştu (`paper/figures_v3/qc/main_v3_duz_2026-12-25.tex`, betik `_duz_birlesik.py`). Bu kopya 24.12 metnidir; içine altyazı taslakları işlendi ve üç şekil ortamı çıkarıldı. Metin kolunun son altyazıları farklıysa E1 maddesi (60 sözcük sınırı) değişir. Kalan puan kayıpları C4 (dosya adı son eki), şemalarda A3 ile D2, veri şekillerinde D4'tür. D4 satır yüksekliğiyle ölçülen kutuları sayar; PNG'lerde yazı yazıya değmiyor.

Makale düzeyi ölçüm 16 şekille geçiyor: çok panelli pay 0,8125, art arda aynı adlandırma 2, aynı sunum kalıbı en çok 2. Üç katmanlı veri şekli uyarısı öncekinden sürüyor.

## Değerlerin eşlenmesi

Eşleme betikle yapıldı (`paper/figures_v3/_esleme_birlesik.py`): eski kanıt dosyasındaki her sayı yeni kanıt dosyasında 1e-9 içinde arandı. Bu, değerin yeni şeklin kanıtında bulunduğunu gösterir; aynı nicelik olduğunu kanıttaki etiket ve anahtar yolu taşır. Çıktı `paper/figures_v3/qc/esleme_birlesik_2026-12-25.json`.

| yeni şekil | eski şekil | eski kayıt | eski sayı | eşleşen | eşleşmeyen |
| --- | --- | --- | --- | --- | --- |
| fig12_estimates_forest (35 kayıt, 166 sayı) | fig12_estimates_forest | 42 | 70 | 70 | 0 |
| | addendum_sensitivity | 20 | 75 | 75 | 0 |
| fig14_protocol_sets (43 kayıt, 110 sayı) | fig14_protocol_sets | 11 | 31 | 31 | 0 |
| | fig13_protocol_settings | 32 | 79 | 79 | 0 |
| fig7_source_gap_split (38 kayıt) | fig7_source_gap_split | 36 | 36 | 36 | 0 |
| fig1_study_overview (26 kayıt) | fig1_study_overview | 39 | 44 | 31 | 13 |

fig1'de eşleşmeyen 13 sayı çıkarılan (e) panelinindir: 12 koşunun σ değeri ve 0,936 payı. Pay Şekil 3'te, σ değerleri fig9'da duruyor.

fig12'de tekrarlar çıkınca 30 ayrı kestirim vardır: H1, H2, H3 altı koşulda (18), ρ(V-scr) beş koşulda (5), K-b'nin öteki üç satırı (3) ve dört ImageNetV2 kestirimi (4). K-b CIFAR-10 log satırı iki panelde de göründüğü için 31 işaret basılıdır. H1-H3'ün dört duyarlılık koşuluna eskide olmayan %95 aralıkları eklendi. Dört keşifsel ρ satırında yalnız %90 aralık vardır, çünkü `kesif_ek_okumalar.json` %95 aralık taşımıyor.

fig12'den iki çizim öğesi çıktı: H1, H2 ve ImageNetV2 satırlarının arkasındaki ±0,10 bandı. Yerine H1 ile H2'de kayıtlı bölge ve çürütme sınırı, ImageNetV2'de kayıtlı beklenti bölgesi çizildi.

fig5 için sayısal eşleme anlamlı değildir, içerik eşlemesi şöyledir. Eski kayıt haritasının 27 kaydından ana kayıt ile birinci ekin 13 satırı ve ikinci dondurma kaydı duruyor; ikinci ekin 13 kural satırı plan gereği çıktı. Eski zincir şeklinin 10 kaydından dondurmalar, koşu aralıkları ve sapmalar (5 kayıt) duruyor. Şunlar şekilde artık basılı değildir:

- her dondurmadan önce görülen veriler (3×3 ve 8×8 matrisler, deneme koşuları; CIFAR-10 ρ değerleri; önceki bütün sonuçlar ile A ve G'nin deneme değerleri),
- B2-B10 bloklarının model, hücre, çift ve görüntü sayıları,
- altı eğitim koşusunun sayısı ve süresi.

Birinci madde ön kaydın kör olmadığını söylediği için metinde kalmalıdır (03, kayıt öncesi veri paragrafı). 04z'deki "block B3 in Figure" atfının da açılması gerekir. İkisi altyazı dosyasına not düşüldü.

## Ş5 bulgusu

"not set" yazılan Liu çiftinin q değeri ortalamaya giriyor. Kaynak kayıtta (`results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json`, `b2.F_B2.K-a.sinama`) n = 3, değerler 1,3641, 0,6824 ve 0,5468, ortalama 0,8644'tür; yeniden hesap tuttu. Föyde ortalama 1945, çift değerleri 1930, 1931 ve 1932. satırdadır. Liu çıkarılırsa ortalama 1,023 olur; bu sayı föyde yoktur ve metne girmemelidir.

Eşik q'ya değil G'ye konmuştur: "bir tohumda D_s ≤ 0,10 ise q_s anlamsızdır; bu durumda K-a kararsız sayılır" (`raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md:60`; B8 ve B9 için `ON_KAYIT_EK_B8_B10_2026-10-30.md:53`; föy 2528, 1926, 1945). Liu çiftinde G 0,0999'dur (föy 1932). Şekilde "not set" yerine 0.547* basıldı; anahtarda "registered limit on G, 0.10" ve "* G at or below 0.10: q not interpreted" yazıyor. Dipnot için önerilen cümle altyazı dosyasının sonundadır.

## Ş2 verisi

Şekle giren yeni alanlar `paper/figures_v3/veri/kayit_birlesik.json` içindedir, her biri dosya ve satırıyla (betik `_birlesik_veri.py`, kaynak satırı değişirse durur). 3 Aralık tekrarı: başlangıç 10:13:46Z ve bitiş 13:39:06Z (`logs/curutme_2026-11-08/ofis_B/konsol.log:2` ve `:13`), temiz doğrulama 83,05 ve 81,55 (föy 3217, 3221), eşik 88,00 (föy 3216), kestirim yok (föy 3182). İkinci ekin blokları ve S1-S3 kapsamları önceki `veri/ek_curutme.json` dosyasından okunuyor.

"Registered, not produced" kartındaki sayılar `raporlar/konsey_2026-10-29/11_sonuc_b8_b10.md` tablosundan sayıldı: CIFAR-100 iki (satır 42, 44), ImageNetV2 dört (51, 53, 56, 57), gradyan yedi (60 ve 61; S10-3 hariç altı S10 çözümlemesi ile her-ikisi-doğru sınaması). Bunlardan CIFAR-100'ün her-ikisi-doğru çözümlemesi, gradyanın her-ikisi-doğru sınaması ve S10-2 sonradan keşifsel olarak hesaplanmıştır. Kart bunu söylemiyor, metindeki paragraf söylemelidir.

## Altyazılar

Taslaklar `paper/figures_v3/altyazi_birlesik_2026-12-25.md` dosyasındadır. Dosya paketten önce yazıldı, sonra bir kez kısaltıldı: ilk sürüm 88 ile 159 sözcüktü ve dergi sınırı (60 sözcük) aşılıyordu, son sürüm 53 ile 60 sözcük. Metin kolunun `03_methodology.tex` ve `04_experiments.tex` içine ilk uzun sürümden türetilmiş altyazılar koyduğu görüldü. İçerikleri şekillerle tutuyor, ama kısaltma hedefi için son sürüme bakılmalıdır. "Main registration (1)" yazılışı da değişti: şekilde numara artık başlığın solundaki dairede.

## Çizim paketi

`paper/submission/Drawing_drafts_v3` 16 şekle göre yeniden kuruldu: 61 dosya (5 Visio çizimi, 11 veri şekli, kanıt dosyaları, README ve SHA256SUMS). 59 özetin hepsi tutuyor, yol taraması 0, üç eski şeklin dosyası yok. Şekil numaraları metin kolunun güncel `paper/manuscript/main.aux` dosyasından okundu; numaralama değişirse `_paket_v3.py` yeniden koşulmalıdır. Visio yazar alanı paket kopyalarında boştur.

## Kararlar

- Karar: şekilde ikinci ek tablosu "rules: second-addendum table" diye numarasız anıldı, çünkü metin kolu tabloları yeniden numaralıyor.
- Karar: B5 ve B6 kodları "retention" ve "masking", B8 satırları "IN pairs" ve "Liu pair" adıyla yazıldı, fig1 (d) de aynı adlara çevrildi, çünkü iki şekilde aynı sınama aynı adı taşımalı. A-G, B1-09 ve B1-18 kaldı, çünkü metinde tanımlıdırlar.
- Karar: çürütme sınırları fig12'de satıra göre ayrı çizildi, çünkü ana kayıtta H1 ve H2 %90 aralık ±0,10 içindeyse, ikinci ekte ise H1 > −0,15 ve H2 ≤ 0 ise çürütülür (ek §11 ve §12).
- Karar: ImageNetV2 beklenti bölgeleri aynı tonla gölgelendi ve başlığa "descriptive" yazıldı, çünkü Liu çiftinin beklentinin (≤ −0,20) dışında kaldığı görünmelidir.
- Karar: fig14'te dört ayar aynı protokol satırlarını ve aynı ölçeği paylaşıyor, çünkü eski fig13'te her satırda dört ad yineleniyordu.
- Karar: fig5'in boyu eski kayıt haritasınınkinde tutuldu, çünkü karakter yoğunluğu 4,49'dur (eşik 4,5) ve şekil kısalırsa kapı geçmez. Muafiyet istenmedi, metin kısaltıldı.
- Karar: fig1'de tek bağlantı kaldığı için numara dairesi kaldırıldı, çünkü tek başına "1" bir sıra anlatmıyor.
- Karar: fig12'de K-b panelinin değerleri eksen alanının içine yazıldı, çünkü ayrı değer sütunu veri eksenini kapının alt sınırının (0,45) altına itiyordu; pay şimdi 0,47.

## Gözle görülen, çözülemeyen kusurlar

- fig12: ε 16/255 satırında üç tohum üçgeni üst üste biniyor (0,149, 0,149, 0,153); aralık onların altında ayrı çiziliyor. K-b C10 satırlarında aralık kısa, işaretin iki yanından ancak görünüyor.
- fig14: birbirine 0,35 puandan yakın tohum çentikleri dikeyde basamaklandı; CIFAR-10 L2'de 2,22 ile 2,23 yine tek çizgi gibi. SD çizgilerinin dar olanları kare işaretin altında kalıyor.
- fig5: "Added after the results" ve "Registered, not produced" kartlarının altı boş, çünkü üç kart aynı boyda. Bant sağındaki kırık eksen işareti küçük.
- fig1: (d) paneli hâlâ akışın dışında duruyor, ona giden ok yok.
- Çizgi kalınlığı uyarısı ile dosya adı (C4) kaybı önceki turdaki gibi sürüyor.

## Dokunulmayanlar ve yazılan dosyalar

Makale klasörlerine, `results/`, `experiments/`, `scripts/`, eski şekil takımlarına ve skill'e yazılmadı; git listesinde föy, `scripts/build_reference_sheet.py` ve `experiments/q1_kesif_uc_terimli_ayrisim.py` altında görünen değişiklikler bu kolun değildir. `fig6_prereg_chain.*`, `fig13_protocol_settings.*` ve `addendum_sensitivity.*` değişmeden duruyor. Commit atılmadı, alt ajan açılmadı.

`paper/figures_v3` altında yeni dosyalar: `_birlesik_veri.py`, `_duz_birlesik.py`, `_esleme_birlesik.py`, `veri/kayit_birlesik.json`, `altyazi_birlesik_2026-12-25.md`, `qc/esleme_birlesik_2026-12-25.json`, `qc/main_v3_duz_2026-12-25.tex`, `yapim/_eski_2026-12-25/`. Değişenler: `veri_sekilleri.py`, `sema_sekilleri.py`, `_hepsi_v3.py`, `_paket_v3.py`. İlerleme kaydı `raporlar/hakem_2026-12-25/sekil_ilerleme.tsv`.

## Takıldım

Yok.


## İkinci tur (25.12.2026; kol yöneticisi tarafından yazıldı)

Bu bölümü yürütücü değil kol yöneticisi yazmıştır: yürütücü ikinci turun kurulumlarını 03:52-03:58'de bitirmiş, makine 04:05'te yeniden başladığı için raporu tamamlayamamıştır. Yukarıdaki birinci tur bölümlerinde geçen boylar (fig12 89,1; fig14 76,5), QC puanları ve fig5'in "not produced" sayımı eskidir; geçerli değerler buradadır. Çürütücünün iki okuması `06_sekil_curutucu.md` dosyasındadır.

Birinci okumanın on bir bulgusu için yürütücü fig5, fig7, fig12 ve fig14'ü yeniden kurmuş, QC'yi beş şekilde hem taslak hem makaledeki altyazıyla koşmuş (`paper/figures_v3/qc/qc_iki_altyazi_2026-12-25.json`), zenginlik ölçümünü dosyaya yazdırmış (`qc/zenginlik_v3_2026-12-25.json`) ve paketi yenilemiştir. Kol yöneticisi dört PNG'yi açarak baktı; çürütücü ikinci okumada her bulguyu kaynağında açtı. Sonuç aşağıdadır.

| # | Bulgu | Durum |
|---|---|---|
| 1 | fig12 eksen adı | Kapandı: H1, H2, H3 eksenleri "log or logit units". |
| 2 | fig5 alt şerit sınıflaması | Kısmen: kartlar "Registered, computed later" ve "Registered, not computed" oldu, ilk kartın beş kalemi doğru; ikinci kartta bir kalem yanlış kutuda (aşağıda kalan kusur 1). |
| 3 | fig12 ImageNetV2 bölgesi | Kapandı: bölge gri, lejantta "expected size, no rule"; sınırlar mean satırında −0,10, Liu satırında −0,20 (föy 1938, 1939). |
| 4 | fig12 H1 ve H2 sınırları | Kapandı: ilk satır ana kaydın (H1 −0,10; H2 +0,10), alttaki dört satır ikinci ekin (H1 −0,15; H2 0) kuralıdır; altyazı bunu söyler. |
| 5 | fig12 ρ(V-scr) aralıkları | Kapandı (kısmi tercihle): yalnız ε 16/255 satırında "[0.146, 0.154]" basılı; öteki dört aralık makalede `tab:addendum_sensitivity` içinde duruyor. |
| 6 | fig7 Singh small ve yıldız | Kapandı: simetrik çubuk 0,167'ye uzanıyor, açık kutu 0,122-0,167; "0.547*"; anahtar "registered limit on G, 0.10" ve "* G at or below 0.10: q not interpreted". |
| 7 | Altyazılarda panel adları | Kapandı. |
| 8 | fig5 zaman bandı | Kapandı: e32f2ce 1'in, 7325419 2'nin, a65507f 3'ün yanında; "3 Dec" çentikli, eksen kırığı işaretli. |
| 9 | QC iki altyazıyla | Kapandı: makaledeki altyazıyla da beş şekil PASS (aşağıdaki tablo). |
| 10 | 0,8125 kaydı | Kapandı: `qc/zenginlik_v3_2026-12-25.json`. |
| 11 | Kanıt satır atıfları | Kısmen: anılan atıflar düzeldi; fig14'te CIFAR-100 ve L2'nin on kaydında föy satırı yok. |

Güncel kapı tablosu (çürütücünün JSON'lardan okuduğu değerler; kurulu PDF, yapım PDF'i ve denge özetindeki sha256 beş şekilde aynı; bloklayıcı yok):

| Kurulum adı | Genişlik | Eski boy (mm) | Yeni boy (mm) | Kontrolcü | fig_mm_pdf | Denge | QC ayarlı | QC katı |
|---|---|---|---|---|---|---|---|---|
| fig1_study_overview | çift sütun | 157,7 | 108,80 | PASS | PASS | kurulabilir | 95,7 (makaledeki altyazıyla 93,5) | 92,2 (90,1) |
| fig5_registry_map | çift sütun | 164,5 + 95,0 | 164,25 | PASS | PASS | kurulabilir | 93,5 | 90,1 |
| fig7_source_gap_split | çift sütun | 64,0 | 61,00 | PASS | PASS | kurulabilir | 95,0 | 95,0 |
| fig12_estimates_forest | çift sütun | 69,0 + 92,0 | 89,60 | PASS | PASS | kurulabilir | 95,0 | 95,0 |
| fig14_protocol_sets | çift sütun | 62,0 + 85,0 | 76,75 | PASS | PASS | kurulabilir | 95,0 | 95,0 |

fig12 eski tek şeklin 1,299 katıdır (sınır 1,3; 89,7 mm). Toplam boy 789,2 mm'den 500,4 mm'ye inmiştir; kazanç 288,8 mm'dir. Birinci turda yürütücünün verdiği 57,9 sütun-cm değeri ikinci turda 0,75 mm azalmıştır (fig12 +0,50; fig14 +0,25); çift sütun şeklin her milimetresi iki sütun milimetresi sayılırsa kazanç 57,8 sütun-cm'dir. Altyazılar hesaba katılmamıştır, derleme yapılmamıştır.

Paket `paper/submission/Drawing_drafts_v3`: 16 şekil, 61 dosya, `SHA256SUMS.txt` içindeki 59 özetin 59'u yeniden hesapta tuttu, yol ve kullanıcı adı taraması .vsdx içleri dahil 0.

### Altyazı taslaklarının eski ve yeni metni

Birinci turun taslak metinleri diskte kalmamıştır: altyazı dosyası ikinci turda yerinde güncellenmiş, depoya alınan ilk sürüm (c0db7fd) zaten ikinci turun metnidir. Bu yüzden eski metin tam olarak verilemiyor; birinci turdan bilinen farklar şunlardır: fig5'te "analyses added later" ifadesi vardı; fig7'de "the starred G" yazıyordu ve negatif yönlü pay cümlesi yoktu; fig12'de "refutation limits, set by the main registration in the first row and by the second addendum below it" cümlesi bütün paneller için yazılmıştı, panel adları ve ImageNetV2 cümleciği yoktu; fig14'te CIFAR-100, SVHN ve "CIFAR-10, L2" adları anılmıyordu. fig1 değişmedi. Metin kolu makaleye birinci tur metnini işlediği için dört altyazıyı aşağıdaki güncel metinle baştan karşılaştırmalıdır (föy satır notlarıyla tam hâli `paper/figures_v3/altyazi_birlesik_2026-12-25.md` içindedir).

fig5 (66 sözcük): **Registered tests, their dates, and departures from them.** The time band (2026, UTC+3) sets three numbered freezes, with their commits, against the runs. Rows give each test's predicted size (diamond), refuting value (upright line), equivalence band and refutation rule; for the Second addendum see Table~\ref{tab:addendum_blocks}. The strip names registered analyses computed only after the results or not computed, and the deviations, with the 3 December repeat.

fig7 (72 sözcük): **Source gap split into its two parts.** Bar length gives the symmetric part and the directional part of the gap $G$ per pair; the upright line is $G$, the right column the symmetric share $q$. A negative directional part, drawn light over the end of the symmetric part, narrows the gap, so $q$ exceeds one. For the starred $q$, $G$ does not exceed its registered limit, 0.10, and $q$ is not interpreted.

fig12 (104 sözcük; ikinci okumadan sonra kol yöneticisi "whose rules differ" ifadesini "whose rules differ for H1 and H2" yaptı, çünkü H3'te iki kayıt da ±0,10 der): **Estimates by scale and condition.** Thick and thin rules are 90% and 95% intervals. In H1, H2 and H3 the refutation limits are those of the main registration in the first row and of the second addendum, whose rules differ for H1 and H2, in the four rows below. In ρ(V-scr) in five conditions only the first row is registered (K-b) and has a limit; $+0.150$ at $\varepsilon = 16/255$ lies outside $\pm0.10$. K-b, two data sets, two scales has the same limit on log rows only, registered for CIFAR-100 in the first addendum; ImageNetV2, descriptive shades expected sizes, which carry no decision rule.

fig14 (69 sözcük): **Conditioning sets and measured asymmetry.** Conditioning sets: CIFAR-10 images each protocol keeps (upper bar CNN→ViT), each set inside the one above. CIFAR-10, CIFAR-100, SVHN and CIFAR-10, L2: transfer asymmetry on the same rows and one scale; squares are means over three pairs with SD, ticks single pairs (SVHN has two and no mean), grey rules steps, the first the identity term of Equation~\eqref{eq:raw_identity}. The last row is the spread.

### İkinci okumadan sonra kalan kusurlar (üçüncü tur açılmadı)

1. fig5, "Registered, not computed" kartı, "ImageNetV2: four analyses" satırı yanlıştır (major). Kayıtlı S8-8 çözümlemesi (her modelin w'si ile RobustBench AutoAttack doğruluğu yan yana; ek ön kayıt satır 141) üretilmiştir: föy M10.4, satır 1909-1922; makalede `tab:imagenet`. Doğru sayım sekiz hesaplanmamış, altı sonradan hesaplanmış çözümlemedir. Şekilde satır "ImageNetV2: three analyses" olmalı, "Registered, computed later" kartına "ImageNetV2: w beside AutoAttack" eklenmelidir; aynı düzeltme `paper/figures_v3/veri/kayit_birlesik.json` ve kanıt dosyasında gerekir. Şekil yeniden kurulmadı; altyazı dosyasının sonuna düzeltme notu düşüldü. Altyazı cümlesi sayı taşımadığı için değişmez. Çürütücü öteki sekiz çözümlemenin hiçbir yerde hesaplanmadığını yalnız ad taramasıyla denetleyebildi.
2. Makaledeki fig5 altyazısı (`paper/manuscript/sections/03_methodology.tex` 281 dolayı) eski kart adlarını anlatıyor; metin kolu güncel taslağı işlemelidir. 03'teki "Several analyses ... were not produced" paragrafı da aynı ayrıma göre gözden geçirilmelidir.
3. fig12, ρ(V-scr) paneli, ε 16/255 satırı: "[0.146, 0.154]" yazısı değerin kendi konumunda değil, eksenin −0,11 ile +0,05 arasında basılıdır ve o satırda sıfır çizgisi ile −0,10 kesik çizgisinin yerini kaplar; üç tohum üçgeninden ikisi (0,1490 ve 0,1489) üst üstedir; "exploratory, not registered" yazısı veri alanının soluna taşar ama çizgiye değmez. Küçük.
4. Kanıt dosyalarında eksik ya da kaymış föy satırları: fig7'nin 38 kaydının 36'sında föy satırı yok (değerler föy 1587, 1593, 1848, 1930-1932'de), fig5 kural satırlarında föy satırı yok, fig12'de −0,20 beklentisi 1938'e bağlı (doğrusu 1939), fig14'te CIFAR-100 ve L2'nin on kaydında föy satırı yok. Değerlerin hepsi kaynak dosyada tutuyor (335/335); kusur yalnız satır atfındadır.
5. QC beş şekilde makaledeki o anki altyazılarla da PASS vermiştir; altyazılar kesinleşince gerçek metinle bir kez daha koşulmalıdır. Sayfa düzenine etki derleme yasak olduğu için görülmemiştir.

Karar: fig5'teki sayım hatası için şekil yeniden kurulmadı, çünkü üret-eleştir döngüsü iki turla sınırlıdır ve Visio'da yeniden kurulum bir tur demektir; düzeltme tek satırlık iki yazı değişikliğidir ve bir sonraki şekil denetiminde yapılabilir.


## Üçüncü, dar kapsamlı düzeltme

Üç maddeden ikisi tamamlandı, birincisi yarım kaldı. fig12 yeniden kuruldu, kanıt atıfları tamamlandı. fig5'in sayımı, veri dosyası ve çizim betiği düzeltildi ama kurulu PDF ve PNG değişmedi: şekilde hâlâ "ImageNetV2: four analyses" yazıyor. Nedeni "Takıldım" başlığındadır.

### Madde 1: kayıtlı çözümlemelerin sayımı

Kısaltmalar: ON_KAYIT `raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md`, EK aynı klasörde `ON_KAYIT_EK_B8_B10_2026-10-30.md`, SONUC aynı klasörde `11_sonuc_b8_b10.md`, SAPMA `results/q1_research/ONKAYIT_SAPMALAR.md`. Çıktı dosyalarının anahtarları betikle açıldı (`results/q1` altında B8, B9, B10, `konsey_ek_masa`, `curutme_2026-11-07` ve `curutme_2026-11-08`); bu çıktıları okuyan betiklere de bakıldı.

| Blok | Çözümleme | Kayıt | Durum | Yer |
|---|---|---|---|---|
| Ana ön kayıt, B2 ve B4 duyarlılıkları | tam örneklem; logit; oran; δ = 0,06; panel jackknife | ON_KAYIT:86 | koşularla | föy 1601-1605 (B2), 1549-1552 ve 1554 (B4) |
| Ana ön kayıt, B4 | hiyerarşik bootstrap, H1-H3; Welch aralıkları | ON_KAYIT:86 | koşularla | föy 1555, 1553 |
| Ana ön kayıt, B2 | K-c'nin hiyerarşik bootstrap'ı (birincil aralık) | ON_KAYIT:64 | koşularla | föy 1589 |
| Ana ön kayıt, B2 (ve aynı betikle B9) | **K-a ve K-b'nin hiyerarşik bootstrap'ı** | ON_KAYIT:86 | **sonradan** (31.10; SAPMA:46, :67) | föy M11.1, 2088, 2090 (CIFAR-10), 2094, 2096 (CIFAR-100); `results/q1/konsey_ek_masa/bootstrap_cifar{10,100}.json` |
| Ana ön kayıt, B4 ikincil | S1, S2, S3, S4, S5, S6, S7 | ON_KAYIT:78-84 | koşularla | föy 1561-1569, S4 1571-1578 |
| Ana ön kayıt, B5 | tam örneklemle saldırı seçimi | ON_KAYIT:90 | koşularla | föy 1629 |
| CIFAR-100 | S9-1 ikincil panel | EK:68 | koşularla | föy 1860 |
| CIFAR-100 | **S9-2 r'nin Hodge ayrışımı** | EK:68 | **üretilmedi** (SONUC:42) | B9 JSON'larında `hodge` anahtarı yok; betikte `hodge_r` yalnız B4 ve B8 için çağrılıyor (`q1_konsey_ayrisim.py:835`, `q1_ek_ayrisim.py:276`). `konsey_masa` altındaki 3×3 CIFAR-100 değerleri kayıttan önceki masa hesabıdır, bu panel değildir |
| CIFAR-100 | S9-3 tam örneklem, logit, oran, jackknife | EK:68 | koşularla | föy 1856-1859 |
| CIFAR-100 | **S9-4 her-ikisi-doğru koşullama** | EK:68 | **sonradan** (07.11) | föy 2936, 2941; `results/q1/curutme_2026-11-07/ayrisim.json` `e_her_ikisi_dogru.cifar100` (q, G, K-b; Δ_w yok) |
| CIFAR-100 | S9-5 XCiT ile Hendrycks | EK:68 | koşularla | föy 1886, 1887 |
| ImageNetV2 | S8-1, A^σ aralıkları | EK:141 | koşularla | föy 1930-1932 |
| ImageNetV2 | **S8-1 kalanı, G (D_k) ve q aralıkları** | EK:141 | **üretilmedi** (SONUC:51) | `b8_dondurulmus_b2.json` `K-a.D`, `.q` yalnız nokta değeri; `b8_betimsel.json` `ciftler[k]` aralığı yalnız A^σ |
| ImageNetV2 | S8-2 Hodge ve potansiyel payı | EK:141 | koşularla | föy 1947 |
| ImageNetV2 | S8-3, tam örneklem, logit, oran, δ, üye bırakmalı jackknife | EK:141 | koşularla | föy 1953-1956, 1959 |
| ImageNetV2 | **S8-3 kalanı, Salman üyeleri tek grup jackknife** | EK:141 | **üretilmedi** (SONUC:53) | `duyarlilik.panel_jackknife` yalnız altı tek üyeyi taşır |
| ImageNetV2 | S8-4 işaretli modeller çıkarılınca | EK:141 | uygulanmadı, işaretli model yok (SONUC:54) | sayılmaz |
| ImageNetV2 | S8-5 Singh ViT-B eksi Mo ViT-B | EK:141 | koşularla (farkı raporda alınmış) | föy 1913, 1915; SONUC:190 |
| ImageNetV2 | S8-6 ResNet-18 ile ViT-S çiftinde r ve potansiyel payı | EK:141 | r koşularla; pay hiçbir yerde yazılmamış | r: `b8_betimsel.json` `hodge_r_kesifsel.r_matrisi[8][13]`, SONUC:190; pay, dosyadaki log w ile r'nin tek oranıdır |
| ImageNetV2 | **S8-7 dört koşullama protokolü** | EK:141 | **üretilmedi** (SONUC:56) | ImageNetV2 çıktılarında protokol anahtarı yok |
| ImageNetV2 | **S8-8 w ile AutoAttack yan yana** | EK:141 | **sonradan** (SONUC:57, SAPMA:60; föy tablosu 2fc9f57, 31.10 08:26) | föy 1909-1922 (M10.4); makalede `tab:imagenet` |
| Gradyan | **§6.1 her-ikisi-doğru kosinüsler; S10-6 aynı sayıldı** | EK:151, EK:167 | **sonradan** (SAPMA:60) | SONUC:242; kosinüsler koşuda var (`kosinus_ozet.json` `c_iki_model_dogru`), Mantel sınaması yalnız `c_turu` = tum |
| Gradyan | **S10-1 γ ile σ** | EK:167 | **üretilmedi** (SONUC:61) | çıktılarda γ anahtarı yok; `_ek_rapor_b10_yeniden.py` γ'yı yalnız S10-2 için kullanıyor |
| Gradyan | **S10-2 γ(ViT) − γ(ResNet)** | EK:167 | **sonradan** (SAPMA:60) | SONUC:242, 373 |
| Gradyan | **S10-3 aile terimli kısmi Mantel** | EK:167 | **sonradan** (SAPMA:75) | föy M11.2 (2119); `mantel_aile.json` |
| Gradyan | **S10-4 norm oranı ile w oranı** | EK:167 | **üretilmedi** (SONUC:61) | normlar girdi olarak var (`log_gradyan_normu`), korelasyon yok |
| Gradyan | **S10-5 c ile \|r\|** | EK:167 | **üretilmedi** (SONUC:61) | çıktı ve betik yok |
| Gradyan | **S10-7 norm ile σ** | EK:167 | **üretilmedi** (SONUC:61) | normlar yalnız `kismi_omega_gradnorm` ortak değişkeni olarak kullanılmış |

Toplam: sonradan hesaplanan altı (K-a ve K-b bootstrap'ı, S9-4, S8-8, S10-2, S10-3, her-ikisi-doğru kosinüsler), hesaplanmayan sekiz (CIFAR-100 bir, ImageNetV2 üç, gradyan dört). Beklenen sonuçla aynıdır; başka sayı değişmedi.

S8-8 "sonradan" sayıldı. w değerleri koşuyla gelmiştir (`b8_betimsel.json`, 31.10 04:43:53Z), ama AutoAttack ile yan yana tablo koşu çıktılarında yoktur; sonuç raporu ve sapma kaydı onu üretilmemiş sayar, tablo ilk kez föyde belirir.

Karar: S8-6'nın yazılmamış potansiyel payı ayrı bir "hesaplanmayan çözümleme" sayılmadı, çünkü çözümlemenin r değeri raporlanmıştır, pay saklı iki değerin tek oranıdır ve sapma kaydı da S8-6'yı eksik saymaz. Katı bir okur bunu eksik sayabilir; o okumada ImageNetV2 dört olur. Aynı biçimde S9-4'te Δ_w hesaplanmamıştır, çözümleme yine de "sonradan" kartındadır.

### Madde 1: şekilde yapılan ve yapılamayan

`_birlesik_veri.py` ve `veri/kayit_birlesik.json` yeni sayımı kaynak satırlarıyla taşıyor. `sema_sekilleri.py` içinde kart satırları "ImageNetV2: three analyses" ve "ImageNetV2: w beside AutoAttack" oldu. Yeni satır karakter yoğunluğunu 4,5 sınırının üstüne çıkaracağı için bloklar arasındaki beş boşluğa 0,75'er mm eklendi; yeni boy 164,25 yerine 168,06 mm olacak. Zaman bandının ve sınama satırlarının içeriği ile boyu değişmedi.

Yalnız ön denetim, 120 DPI varsayılarak ve Visio açılmadan, 0 sorun verdi. Gerçek 96 DPI ile çizilen ön izleme `paper/figures_v3/onizleme/fig5_registry_map_tur3_96dpi.png` dosyasındadır; gözle bakıldı, çakışma yok. Bu ön izleme kontrolcüden geçmedi (iki yazı kutusundan 0,27 ve 0,31 mm taşıyor), kurulmadı ve kurulacak dosya değildir.

### Madde 2: fig12

"[0.146, 0.154]" değer sütununda, "+0.150"nin hemen altında ve onunla aynı sağ hizada. 0,1490 ve 0,1489 tohumları düşeyde ayrıldı, değerleri aynı. "exploratory, not registered" −0,10 çizgisinden önce bitiyor. Bunun için yalnız bu panelde satır aralığı 3,9 mm'den 3,5 mm'ye indi, yatay eksen −0,13…0,175 yerine −0,165…0,18 oldu ve çizim alanı 2 mm daraldı. Öteki beş panelin çizim kodu değişmedi.

### Madde 3: kanıt atıfları

| Dosya | Yapılan |
|---|---|
| fig7 | 36 kaydın 36'sı satırını aldı: 1587, 1593 (CIFAR-10), 1838, 1848 (CIFAR-100), 1930-1932 (ImageNetV2). Betik değeri kendi hücresinde arar, bulamazsa durur |
| fig14 | On kayıttan biri föyde basılıymış (CIFAR-100 her-ikisi-doğru, 1186). Dokuzu föyde yok; kanıtta çıktı dosyası, anahtar yolu ve "not printed in the sheet" yazıyor |
| fig12 | İki beklenti ayrı satıra bağlandı: −0,10 → 1938, −0,20 → 1939 |
| fig5 | 13 kural satırının hepsi föy satırını (2528-2536, 2547-2550, 2552-2557) ve ön kayıt dosyası ile satırını taşıyor |

Karşılaştırmada fig7, fig12 ve fig14'te değer, kaynak ve anahtar yolu değişmedi. fig7 ve fig14'ün PDF ve PNG'leri bayt bayt aynı (sha256); `veri_sekilleri.py --yalniz-kanit` yalnız kanıt dosyasını yazar. Kurulu fig5'in kanıtında iki sayım kaydı, şekilde basılı olanı anlattığı için eski bırakıldı; bu yüzden oradaki `kayit_birlesik.json` özeti yeni dosyayla tutmaz. Yeniden kurulumda ikisi de kendiliğinden düzelir.

### Kapılar ve paket

| Şekil | Boy (mm) | Kontrolcü | fig_mm_pdf | Denge | QC ayarlı / katı | Durum |
|---|---|---|---|---|---|---|
| fig12_estimates_forest | 177,53 × 89,60 | PASS | PASS | kurulabilir | 94,0 / 94,0, bloklayıcı yok | yeni hâli kurulu |
| fig5_registry_map | 177,59 × 164,25 | PASS | PASS | kurulabilir | 93,5 / 90,1, bloklayıcı yok | ESKİ hâli kurulu; satır eski hâlindir |

Kaynaklar: `paper/figures_v3/yapim/charts/estimates_forest.mm.json`, `yapim/visio/registry_map_mm_kontrol.json`, `qc/<kök>/fig_mm_pdf.json`, `qc/<kök>/denge.json`, `qc/<kök>/qc/report.json`, `qc/ozet_v3.json`. fig12 önceki 95,0'dan bir puan düştü (D4, bir metin kutusu çifti). QC düz okuma kopyasındaki taslak altyazılarla koştu. fig7 ve fig14 QC'de 95,0 / 95,0.

`sekil_ilerleme.tsv` içinde registry_map'in 14:56 ve estimates_forest'in 15:00-15:02 arasındaki ilk "kapi" satırları, çizim durduğu için diskteki eski yapımı ölçmüştür; geçerli olan son satırlardır.

Paket `paper/submission/Drawing_drafts_v3` yeniden kuruldu: 16 şekil, 61 dosya, 59 özetin 59'u tuttu, .vsdx içleri dahil yol ve kullanıcı adı taraması 0. İçindeki fig5 eski hâlidir; şekil kurulunca paket de yenilenmelidir.

### Altyazı dosyasında değişen notlar

Altyazı cümlelerinin hiçbiri değişmedi. İki not değişti.

ESKİ (fig5 notu):

- Alt şeridin iki kartı ikinci turda yeniden sınıflandı. "Registered, computed later": önceden kayıtlı olup sonuçlar görüldükten sonra hesaplanan beş çözümleme: K-a ve K-b'nin hiyerarşik bootstrap'ı (ana ön kayıt satır 86; föy M11.1), CIFAR-100'ün her-ikisi-doğru kümesi (S9-4; ek ön kayıt satır 68; föy 2936) ve gradyan ailesinde aile terimli kısmi Mantel (S10-3; ek satır 167; föy M11.2), her-ikisi-doğru kosinüsler (ek satır 151; `11_sonuc_b8_b10.md:242`), tohum çiftlerinde ViT eksi ResNet hizalanması (S10-2; ek satır 167; `11_sonuc_b8_b10.md:373`). "Registered, not computed": hiç hesaplanmayan dokuz çözümleme: CIFAR-100'ün Hodge ayrışımı (S9-2), ImageNetV2'de dört (G ve q aralıkları, grup jackknife, dört koşullama kümesi, AutoAttack tablosu), gradyanda dört (S10-1, S10-4, S10-5, S10-7). S10-6 ek ön kayıtta yalnız "her-ikisi-doğru görüntü alt kümesi" diye geçer ve sonradan hesaplanan her-ikisi-doğru kosinüslerle aynı çözümleme sayıldı. 03'teki "Several analyses ... were not produced" paragrafı bu ayrıma göre okunmalıdır; her-ikisi-doğru Mantel sınaması "hiç üretilmedi" değildir.

YENİ:

- Alt şeridin iki kartı ikinci turda yeniden sınıflandı, üçüncü turda sayımı düzeltildi. "Registered, computed later": önceden kayıtlı olup sonuçlar görüldükten sonra hesaplanan altı çözümleme: K-a ve K-b'nin hiyerarşik bootstrap'ı (ana ön kayıt satır 86; föy M11.1), CIFAR-100'ün her-ikisi-doğru kümesi (S9-4; ek ön kayıt satır 68; föy 2936), ImageNetV2'de w ile RobustBench AutoAttack doğruluğunun yan yana okunması (S8-8; ek satır 141; föy M10.4, 1909-1922) ve gradyan ailesinde aile terimli kısmi Mantel (S10-3; ek satır 167; föy M11.2), her-ikisi-doğru kosinüsler (ek satır 151; `11_sonuc_b8_b10.md:242`), tohum çiftlerinde ViT eksi ResNet hizalanması (S10-2; ek satır 167; `11_sonuc_b8_b10.md:373`). "Registered, not computed": hiç hesaplanmayan sekiz çözümleme: CIFAR-100'ün Hodge ayrışımı (S9-2), ImageNetV2'de üç (G ve q aralıkları, grup jackknife, dört koşullama kümesi), gradyanda dört (S10-1, S10-4, S10-5, S10-7). S10-6 ek ön kayıtta yalnız "her-ikisi-doğru görüntü alt kümesi" diye geçer ve sonradan hesaplanan her-ikisi-doğru kosinüslerle aynı çözümleme sayıldı. 03'teki "Besides the hierarchical bootstrap ..." paragrafı bu ayrıma göre düzeltilmelidir: orada "a reading of w against the reported AutoAttack accuracies" hâlâ hesaplanmayanlar arasındadır.

ESKİ (son bölüm):

İkinci okumanın ardından düzeltme notu (25.12.2026, kol yöneticisi)

fig12 altyazısında "whose rules differ" ifadesi "whose rules differ for H1 and H2" oldu, çünkü H3'te iki kayıt da ±0,10 der. fig5'in alt şeridindeki sayım yanlıştır ve şekil yeniden çizilmemiştir: ImageNetV2'nin AutoAttack tablosu (S8-8; ek ön kayıt satır 141) üretilmiştir (föy M10.4, satır 1909-1922; makalede tab:imagenet). Doğru sayım sekiz hesaplanmamış, altı sonradan hesaplanmış çözümlemedir; şekildeki "ImageNetV2: four analyses" satırı "three analyses" olmalı, öteki karta "ImageNetV2: w beside AutoAttack" eklenmelidir. Yukarıdaki fig5 notunda geçen "dokuz" ve "ImageNetV2'de dört (... AutoAttack tablosu)" ifadeleri bu düzeltmeyle okunmalıdır. Altyazı cümlesi ("registered analyses computed only after the results or not computed") sayı taşımadığı için değişmez.

YENİ:

İkinci okumanın ardından düzeltme notu (25.12.2026; üçüncü turda güncellendi)

fig12 altyazısında "whose rules differ" ifadesi "whose rules differ for H1 and H2" oldu, çünkü H3'te iki kayıt da ±0,10 der. fig5'in alt şeridindeki sayım kaynağında yeniden yapıldı: ImageNetV2'nin AutoAttack tablosu (S8-8; ek ön kayıt satır 141) sonradan üretilmiştir (föy M10.4, satır 1909-1922; makalede tab:imagenet), doğru sayım sekiz hesaplanmamış, altı sonradan hesaplanmış çözümlemedir. Veri dosyası (`veri/kayit_birlesik.json`) ve çizim betiği düzeltildi, yukarıdaki fig5 notu yeni sayıma göredir. KURULU ŞEKİL HENÜZ DÜZELMEDİ: `fig5_registry_map.pdf` ve `.png` hâlâ "ImageNetV2: four analyses" basar, çünkü bilgisayar 04:00'te yeniden başladıktan sonra oturumun ekran çözünürlüğü 96 DPI olmuştur ve kurulum kapısı projenin 120 DPI'ını ister. Düzeltilmiş hâlin ön izlemesi `onizleme/fig5_registry_map_tur3_96dpi.png` dosyasıdır. Altyazı cümlesi ("registered analyses computed only after the results or not computed") sayı taşımadığı için iki hâlde de doğrudur.

### Kalan kusurlar

- fig5'in kurulu hâli yanlış sayımı basıyor (yukarıda).
- Makalede `paper/manuscript/sections/03_methodology.tex:313` S8-8'i hâlâ hesaplanmayanlar arasında sayıyor ("a reading of $w$ against the reported AutoAttack accuracies"); Türkçe karşılığına bakılmadı. Metin kolunun işi.
- fig12, ε 16/255: 0,1489 ile 0,1530 üçgenleri yatayda hâlâ kısmen örtüşüyor, ama üç işaret de seçiliyor.

### Takıldım

Visio'nun baskı ızgarası oturumun ekran DPI'ına bağlıdır. Beş şema 120 DPI'da çizildi, `visio_cizici_v3.yaml` ve kurulum kapısı 120 ister. Bilgisayar 25.12.2026 04:00'te yeniden başladı ve oturum şimdi 96 DPI (`GetDeviceCaps(LOGPIXELSX)`), ekran 1920×1080. Motorda DPI'ı elle 120 göstermeye yarayan bir ortam değişkeni var (`VZ_VISIO_DPI`), kullanılmadı: Visio yine 96 ızgarasında basardı ve kapı yanlış kayıtla geçilmiş olurdu. Ekran ölçeğini değiştirip oturumu kapatmak kullanıcının açık işlerini etkilediği için yapılmadı.

Öneri: kullanıcı birincil ekranın ölçeğini %125 yapıp oturumu kapatıp açsın (ya da önceki birincil ekran düzenine dönsün); sonra depo kökünden Windows Python ile, her adım PASS verirse sıradakine geçerek:

```
python -B -X utf8 paper/figures_v3/sema_sekilleri.py registry_map
python -B -X utf8 paper/figures_v3/_hepsi_v3.py kapi registry_map
python -B -X utf8 paper/figures_v3/_hepsi_v3.py kur registry_map
python -B -X utf8 paper/figures_v3/_hepsi_v3.py qc registry_map
python -B -X utf8 paper/figures_v3/_paket_v3.py
```

Ardından altyazı dosyasının son bölümündeki "KURULU ŞEKİL HENÜZ DÜZELMEDİ" cümlesi kaldırılmalıdır.


### Ek geçiş (Gemini bulguları)

Kaynak: `raporlar/konsey_dis_2026-12-25/01_derleme.md` bölüm 10.3, Y6 ve Y13. İkisi de kayıtta tuttu. fig12 yeniden kuruldu. fig5'te kaynak ve ön izleme düzeltildi; kurulum yine 120 DPI'lık oturumu bekliyor. Kısaltmalar yukarıdaki gibidir; EK2 `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md`.

**Y13, fig5.** Bant ve işaretler satır satır kayıtla karşılaştırıldı:

| Satır | Kayıt | Şekilde |
|---|---|---|
| K-b, H3 | eşdeğerlik sınaması, TOST ±0,10 (ON_KAYIT:62, :74) | bant kaldı |
| H1, H2 | %90 aralık (−0,10; 0,10) içindeyse çürütüldü (ON_KAYIT:70, :72) | bant kaldı |
| K-a, K-c, retention, H10, H10k | bant yok (ON_KAYIT:60, :64, :90; EK:163) | zaten yoktu |
| IN pairs, Liu pair | karar ailesi yok (EK:120), yalnız beklenti: ≤ −0,10 (EK:122), ≤ −0,20 (EK:126) | bant kalktı, baklava kaldı |
| H10, H10k | "öngörülen büyüklük ≥ 0,50" ve "≥ 0,30" (EK:163; özet EK:179, :180) | "0.5", "0.3" yerine "≥ 0.5", "≥ 0.3" |

ImageNetV2 için bir ayrıntı var: EK:124 ±0,10'u betimsel bir etikette kullanır ("ihmal edilebilir mimari farkı"), ama aynı cümlede etiketlerin karar olmadığını söyler. Bandın kalkması bununla çelişmez.

Kurallar `veri/kayit_birlesik.json` içine `bant_satirlari` ve `ongoru_isareti` alanlarıyla, dosya ve satırıyla girdi; `sema_sekilleri.py` bandı ve işareti oradan okur, kanıt kurulumda bunlarla üretilir. 120 DPI varsayımlı ön denetim 0 sorun verdi, beklenen sayfa 177,59 × 168,06 mm, karakter yoğunluğu ön izlemenin 1338 karakterinden 4,48 (sınır 4,5). 96 DPI ön izleme (`paper/figures_v3/onizleme/fig5_registry_map_tur3_96dpi.png`) yenilendi ve gözle bakıldı; önceki gibi kontrolcüden geçmez (0,27 ve 0,31 mm taşma) ve kurulacak dosya değildir.

**Y6, fig12.** Lejanttaki "registered region" iki ayrı şeyi aynı adla gösteriyordu:

| Panel | Gölge gerçekte ne | Yeni ton ve ad |
|---|---|---|
| H1, H2 | öngörülen büyüklük, ≤ −0,20 ve ≥ +0,10 (ON_KAYIT:70, :72; föy 2534, 2535). Ana kayıtta karar ölçütü değil (ON_KAYIT:54); ikinci ek alttaki dört satırda aynı büyüklükleri "H doğruysa" bölgesi yapar (EK2:140, :141, :144, :156, :157) | gri, "predicted size" |
| H3, K-b | eşdeğerlik bandı ±0,10 (ON_KAYIT:74, :62; föy 1532) | bej, "equivalence band ±0.10" |
| ImageNetV2 | kural taşımayan öngörülen büyüklük (EK:122, :126) | gri, "predicted size" |

Kesik çizginin adı "refutation limit" yerine "refuted beyond" oldu. H3 ve K-b'de çizgi bandın kenarıdır, yani ikisi aynı sınırı gösterir; çürütme için ayrıca %95 aralığın sıfırı dışlaması gerekir. Bej ton artık fig5'teki eşdeğerlik bandıyla aynı anlamdadır.

Karar: H1, H2 ve ImageNetV2 aynı griyi paylaşıyor, çünkü üçü de öngörülen büyüklüktür. "expected size, no rule" adı lejanttan çıktı; kuralın bulunmadığını panel başlığı ("descriptive") ve altyazı söylüyor.

fig12 kapı satırı: 177,53 × 89,60 mm; kontrolcü PASS, fig_mm_pdf PASS, denge kurulabilir, QC ayarlı 94,0 / katı 94,0, bloklayıcı yok (kaynak dosyalar yukarıdaki listeyle aynı). Basılı hiçbir sayı değişmedi. Paket yenilendi: 16 şekil, 61 dosya, 59/59 özet, yol taraması 0. fig5 pakette ESKİ hâliyledir: "four analyses", ImageNetV2 bantları ve işaretsiz "0.5", "0.3" orada hâlâ görünür.

**fig5 için bekleyen komutlar.** Birincil ekran %125 ölçeğe alınıp oturum kapatılıp açıldıktan sonra, depo kökünden Windows Python ile, her adım geçerse sıradaki:

```
python -B -X utf8 paper/figures_v3/_birlesik_veri.py
python -B -X utf8 paper/figures_v3/sema_sekilleri.py registry_map
python -B -X utf8 paper/figures_v3/_hepsi_v3.py kapi registry_map
python -B -X utf8 paper/figures_v3/_hepsi_v3.py kur registry_map
python -B -X utf8 paper/figures_v3/_hepsi_v3.py qc registry_map
python -B -X utf8 paper/figures_v3/_paket_v3.py
```

Sonra altyazı dosyasının son bölümündeki "KURULU ŞEKİL HENÜZ DÜZELMEDİ" cümlesi ve fig5 notundaki "Kurulu şekil bunları da ancak yeniden kurulunca gösterir" cümlesi kaldırılır.

**Değişen altyazılar.** Bu, yukarıdaki "Altyazı cümlelerinin hiçbiri değişmedi" cümlesinin yerine geçer. Köşeli parantezler altyazıya girmez.

fig5, ESKİ (66 sözcük):

**Registered tests, their dates, and departures from them.** The time band (2026, UTC+3) sets three numbered freezes, with their commits, against the runs. Rows give each test's predicted size (diamond), refuting value (upright line), equivalence band and refutation rule; for the Second addendum see Table~\ref{tab:addendum_blocks}. The strip names registered analyses computed only after the results or not computed, and the deviations, with the 3 December repeat.

fig5, YENİ (67 sözcük):

**Registered tests, their dates, and departures from them.** The time band (2026, UTC+3) sets three numbered freezes, with their commits, against the runs. Rows give each test's predicted size (diamond), refuting value (upright line), any equivalence band and refutation rule; for the Second addendum see Table~\ref{tab:addendum_blocks}. The strip names registered analyses computed only after the results or not computed, and the deviations, with the 3 December repeat.

fig12, ESKİ (104 sözcük):

**Estimates by scale and condition.** Thick and thin rules are 90% and 95% intervals. In H1, H2 and H3 the refutation limits are those of the main registration in the first row and of the second addendum, whose rules differ for H1 and H2, in the four rows below. In ρ(V-scr) in five conditions only the first row is registered (K-b) and has a limit; $+0.150$ [föy 2849] at $\varepsilon = 16/255$ lies outside $\pm0.10$ [föy 1532]. K-b, two data sets, two scales has the same limit on log rows only, registered for CIFAR-100 in the first addendum; ImageNetV2, descriptive shades expected sizes, which carry no decision rule.

fig12, YENİ (126 sözcük; dergi sınırı 60'tır, QC E1 maddesinde 2/4 verir):

**Estimates by scale and condition.** Thick and thin rules are 90% and 95% intervals. Grey shades the predicted sizes of H1 ($\le -0.20$ [föy 2534]), H2 ($\ge +0.10$ [föy 2535]) and ImageNetV2, descriptive, which are not decision criteria of the main registration or the first addendum. Beige is the equivalence band of H3 and K-b, $\pm0.10$ [föy 1532], whose edges are also their refutation limits. In H1 and H2 these limits (dashes) are those of the main registration in the first row and of the second addendum in the four rows below. In ρ(V-scr) in five conditions only the first row is registered (K-b); $+0.150$ [föy 2849] at $\varepsilon = 16/255$ lies outside $\pm0.10$. K-b, two data sets, two scales has the band on log rows only, registered for CIFAR-100 in the first addendum.

fig12'nin ilk notunda gölge cümlesi de değişti. ESKİ: ImageNetV2 panelindeki gri alan öngörülen büyüklüktür, karar kuralı yoktur (ortalama için ≤ −0,10, Liu çifti için ≤ −0,20; föy 1938, 1939; ek ön kayıt §5.6, satır 122); lejantta "expected size, no rule" diye ayrıdır.

YENİ: Gölgenin iki tonu iki ayrı şeydir. Gri ("predicted size") öngörülen büyüklüktür: H1 ≤ −0,20 ve H2 ≥ +0,10 (`ON_KAYIT_2026-10-29.md:70`, `:72`), ImageNetV2'de ortalama ≤ −0,10 ve Liu çifti ≤ −0,20 (föy 1938, 1939; ek ön kayıt satır 122, 126). Ana kayıtta öngörülen büyüklük karar ölçütü değildir (`ON_KAYIT_2026-10-29.md:54`), ImageNetV2'de karar kuralı hiç yoktur; ikinci ek aynı büyüklükleri alttaki dört satırda "H doğruysa" bölgesi olarak kullanır (`ON_KAYIT_EK_CURUTME_2026-11-08.md:144`). Bej ("equivalence band ±0.10") H3 ile K-b'nin eşdeğerlik bandıdır (`ON_KAYIT_2026-10-29.md:74`, `:62`). Kesik çizgi ("refuted beyond") çürütme sınırıdır; H3 ve K-b'de bandın kenarıyla çakışır, çürütme için %95 aralığın sıfırı dışlaması da gerekir.

Makaledeki iki altyazı (`03_methodology.tex` ve `04_experiments.tex`, fig:registry_map ve fig:estimates_forest) metin kolunca bu metinlerle karşılaştırılmalıdır; bu geçişte makaleye dokunulmadı.


### Son geçiş (fig5 boy ve QC, kanıt atıfları)

fig5 yeniden kuruldu ve QC'den geçti. Bu bölüm, yukarıdaki "Kapılar ve paket", "Takıldım" ve "bekleyen komutlar" bölümlerindeki fig5 kayıtlarının yerine geçer. Oturum artık 120 DPI (`GetDeviceCaps`, ölçüldü).

**Neden BLOCK verdi.** İki madde birlikte puanı 93,5'ten 88,2'ye indirmişti:

- A4 (yükseklik): `ieee_access` sınırı 6,509 inç, yani 165,33 mm ve tolerans yok. Önceki kurulum 168,06 mm idi. Bu hata bu kolundur: boy uzatılırken yalnız karakter yoğunluğuna bakılmış, A4 sınırı denetlenmemişti.
- A3 (punto): basılan ayrı boy sayısını sayar. Panel başlıkları 9,6 pt'dir; Visio bunu düşey konuma göre 9,6 ya da 9,625 basar. Önceki kurulumda bir başlık 9,6, öteki 9,625 çıktığı için ölçek dışı boy sayısı bir arttı (ayarlı 3/4'ten 2/4'e, katı 1/4'ten 0/4'e). Blok aralarının bölünüşü değiştirildi, iki başlık da 9,625 basıldı ve A3 eski puanına döndü. Kalan bir puan, 9,6'nın Üslup H punto listesinde (8,0; 8,4; 9,0) olmamasındandır; fig1'de de aynıdır.

**Ne kısaldı.** Boy iki sınırın arasında kalmak zorundaydı: A4 en çok 165,33 mm, karakter yoğunluğu en çok 4,5 karakter/cm². 164,25 mm'ye inmek 26 karakter daha silmeyi gerektirirdi. Yapılanlar:

- 3 Aralık kaydı iki satırdan bire indi: "3 Dec, B: 83.05, 81.55% clean (88 needed), no estimate". Hiçbir alan düşmedi; kartlar bir satır (4 mm) kısaldı.
- Üç kartın genişliği 50,0, 45,0 ve 78,5 mm oldu.
- İkinci ek satırının sağındaki "rules: second-addendum table" yazısı "rules in its table" oldu; aynı satır zaten "Second addendum" diye başlıyor. Karar: bu yazı kısaltıldı, çünkü yalnız boş payı almak yoğunluğu 4,5'in üstüne çıkarıyordu.

Yeni boy 165,31 mm, 1320 karakter, 4,496 karakter/cm². İki sınıra da pay çok azdır: şekle yeni yazı eklenirse biri aşılır.

| Şekil | Boy (mm) | Kontrolcü | fig_mm_pdf | Denge | QC ayarlı / katı | Bloklayıcı | Kurulum |
|---|---|---|---|---|---|---|---|
| fig5_registry_map | 177,59 × 165,31 | PASS | PASS | kurulabilir | 93,5 / 90,1 | yok | kuruldu |
| fig12_estimates_forest | 177,53 × 89,60 | PASS | PASS | kurulabilir | 94,0 / 94,0 | yok | kuruldu, dosyalar aynı |
| fig7_source_gap_split | 177,53 × 61,00 | PASS | PASS | kurulabilir | 95,0 / 95,0 | yok | kurulum betiği reddetti, içerik güncel |
| fig14_protocol_sets | 177,53 × 76,75 | PASS | PASS | kurulabilir | 95,0 / 95,0 | yok | kurulum betiği reddetti, içerik güncel |

Yollar: `paper/figures_v3/fig5_registry_map_mm_kontrol.json`, `fig{7,12,14}_*.mm.json`, `qc/<kök>/fig_mm_pdf.json`, `qc/<kök>/denge.json`, `qc/<kök>/qc/report.json`, `qc/ozet_v3.json`. QC bu geçişte yalnız fig5 için koşuldu; ötekilerin puanı önceki koşudandır, PDF'leri o günden beri değişmedi. fig5 PNG'si gözle denetlendi: çakışma, taşma yok.

**Kanıt atıfları.** Dört şeklin atıflarının hepsi yapım betiğinden üretiliyor; kurulu kanıt dosyası, yapım kanıtının yalnız `stem` adı değişmiş hâline bayt bayt eşit.

| Şekil | Üreten yer | Föy satırı taşıyan kayıt |
|---|---|---|
| fig5 | `sema_sekilleri.py` (`kural_yeri`), `_birlesik_veri.py` | 17/26: 13 kural satırı, 83,05 → 3217, 81,55 → 3221, 88,00 → 3216, sonradan hesaplananlar → 1909, 2076, 2119, 2936. Kalan dokuzu tarih, blok ve sapma kaydıdır, kendi kaynak satırını taşır |
| fig7 | `veri_sekilleri.py` (`foy7`) | 38/38 |
| fig12 | `veri_sekilleri.py` | 36/37; kalan ikinci ekin sınırlarıdır, ön kayıt satırlarını taşır |
| fig14 | `veri_sekilleri.py` (`tohum_yeri`) | 38/47; dokuz değer föyde yok |

**Bekleyen git işlemi.** fig7 ve fig14'ün kanıt dosyaları üçüncü düzeltmede kurulum betiğiyle değil, `stem` adı değiştirilerek doğrudan kopyalanmış ve 30e13ea kaydına öyle girmişti. Bu yüzden kurulum betiği onları kendi çıktısı saymıyor. İçerik doğrudur, eksik olan yalnız kurulum kaydıdır. Gereken sıra:

1. `paper/figures_v3/fig7_source_gap_split.kanit.json` ve `paper/figures_v3/fig14_protocol_sets.kanit.json` c0db7fd hâline döndürülüp kaydedilir (özetleri kurulum günlüğündeki son çıktıyla aynı: a2aa803e…, 210247b5…).
2. `python -B -X utf8 paper/figures_v3/_hepsi_v3.py kur source_gap_split protocol_sets`
3. `python -B -X utf8 paper/figures_v3/_paket_v3.py`

Sonuçta bugünkü dosyaların aynısı çıkar. Yapılmazsa bugün bozuk bir şey yoktur; yalnız bu iki şeklin bir sonraki kurulumu reddedilir.

**Paket.** 16 şekil, 61 dosya, 59/59 özet tuttu, yol ve ad taraması 0. Beş .vsdx kopyasında `docProps/core.xml` içindeki `dc:creator` ve `cp:lastModifiedBy` ile `app.xml` içindeki `Manager` ve `Company` boş. Paket betiğinin yazdırdığı adlar yalnız `yapim/visio` altındaki taslaklara aittir.

**fig12 kısa altyazısı** (68 sözcük; uzun sürüm dosyada duruyor):

**Estimates by scale and condition.** Grey is the predicted size, beige the equivalence band ±0.10. Dashed lines are limits, refuted beyond: in H1, H2 and H3 the main registration's in the first row, the second addendum's in the next four. In ρ(V-scr) in five conditions only the first row is registered; $+0.150$ [föy 2849] at $\varepsilon = 16/255$ lies outside $\pm0.10$ [föy 1532]. Thick and thin bars are 90% and 95% intervals.

**Takıldım.** Yok; bekleyen tek iş yukarıdaki git sırasıdır.
