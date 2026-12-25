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
