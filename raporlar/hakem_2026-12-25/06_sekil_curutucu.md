# Şekil birleştirme kolu: çürütücü okumaları (25.12.2026)

İki okuma da opus-curutucu tarafından salt okur yapılmış, raporları kol yöneticisi (yardımcı Fable) tarafından ajanların son mesajlarından özetlenerek kaydedilmiştir. Yollar depo köküne göredir; FÖY `results/C1_REFERANS_FOYU.md` dosyasıdır.

## Birinci okuma (03:40 dolayı; beş şeklin birinci tur hâli)

Karar: duzeltilmeli. Sayılar, birleşme, kapı kayıtları, paket ve yasak dokunuş çürütülemedi.

| # | Şiddet | Şekil | Bulgu |
|---|---|---|---|
| 1 | major | fig12 | H1, H2, H3 eksenleri "log units" yazıyor, son satır logit ölçekte (`paper/figures_v3/veri_sekilleri.py:358`). |
| 2 | major | fig5 | Alt şeritte "Added after the results" kartındaki iki çözümleme önceden kayıtlıydı (`results/q1_research/ONKAYIT_SAPMALAR.md:67`, `:75`); "Registered, not produced" kartı sonradan hesaplanan üç çözümlemeyi üretilmedi sayıyor (`11_sonuc_b8_b10.md:60-61`, `ONKAYIT_SAPMALAR.md:60`). |
| 3 | minor | fig12 | ImageNetV2 gölgesi "registered region" gibi okunuyor; kaynak "beklenti, karar değil" diyor (FÖY 1938-1939). |
| 4 | minor | fig12 | Beş ρ(V-scr) satırının %90 aralıkları artık rakamla basılı değil. |
| 5 | minor | fig7 | Singh small çubuğu taslak altyazıyla 0,122 okunuyor (simetrik pay 0,1665). |
| 6 | minor | fig7 altyazı | "the starred G" yazıyor; yıldız q'da. |
| 7 | minor | fig12, fig14 altyazı | Çürütme sınırı cümlesi yalnız H1-H3 için doğru; panel adları anılmıyor. |
| 8 | minor | fig5 | Zaman bandında kimliklerin hangi dondurmaya ait olduğu görünmüyor; "3 Dec" çentiksiz. |
| 9 | minor | QC | QC düz kopyaya karşı koştu; makaledeki altyazılar 78-118 sözcük, E1 payı düşünce fig12 ve fig14 90,0'a iner. |
| 10 | minor | rapor | "Çok panelli pay 0,8125" kaydı bulunamadı; D4 puanları sayıyla verilmemiş. |
| 11 | minor | kanıt | fig14 tohum değerleri FÖY 53-56 ve 163'e bağlı (doğrusu ör. 805); fig5'te 81,55 ve 88,00 tek satıra (3217) bağlı (doğruları 3221, 3216); fig12 "H1 registered size" kaynağı Liu satırı. |

Sayım: birleşmede eski fig12 70, addendum_sensitivity 75, eski fig14 31, fig13 79 değer; 255'in 255'i yeni kanıtta. Kaynakta aranan değerler fig12 166/166, fig14 110/110, fig7 38/38, fig5 17/17, fig1 23/31 (8'i görüntü sıra numarası, denetlenmedi). Yöntem: değerler kaynak dosyada betikle arandı, anahtar yolları tek tek açılmadı. Paket 16 şekil, 61 dosya, 59 özet tutuyor, yol taraması 0. Ş1 koşulları (kayıtlı bölgeler, sınırlar, "main (K-b, registered)" ve "exploratory, not registered", +0,150 bandın dışında; boy oranı 1,291), Ş2 öğeleri, Ş4 ve Ş5 (ortalama (1,3641 + 0,6824 + 0,5468)/3 = 0,8644, n = 3) tuttu. Denetlenemeyen: `results/q1/adv_archive` okuma hatası, sayfa düzeni etkisi, fig1 test görüntülerinin sırası.

## İkinci okuma (14:50 dolayı; dört şeklin ikinci tur hâli, son okuma)

Karar: duzeltilmeli. On bir bulgunun dokuzu kapandı, 2 ve 11 kısmen kapandı. Üçüncü düzeltme turu açılmadığı için aşağıdaki yeni bulgular açık kalmıştır (yalnız 3 numaralı altyazı pürüzü kol yöneticisince taslak dosyasında düzeltildi).

| # | Durum | Kanıt |
|---|---|---|
| 1 | kapandı | fig12'nin üç üst ekseninde "log or logit units". |
| 2 | kısmen | "Computed later" kartının beş kalemi doğru (ONKAYIT_SAPMALAR.md:60, :67, :75; FÖY 2076, 2119, 2936; 11_sonuc_b8_b10.md:242, :373). "Dokuz hesaplanmadı" yanlış (yeni bulgu 1). S10-6'nın her-ikisi-doğru kosinüslerle aynı sayılması savunulur ama yorumdur. |
| 3 | kapandı | Gri bölge mean satırında −0,10, Liu satırında −0,20; FÖY 1938-1939 ve ek ön kayıt :122 ile tutuyor; lejantta "expected size, no rule". |
| 4 | kapandı | H1 sınırı ilk satırda −0,10, altta −0,15; H2 ilk satırda +0,10, altta 0 (ON_KAYIT_2026-10-29.md:70, :72; ON_KAYIT_EK_CURUTME_2026-11-08.md:140, :141, :156, :157). |
| 5 | kapandı | [0,146; 0,154] FÖY 2849 ile tutuyor; öteki dört aralık `04_experiments.tex` 560-562'de (tab:addendum_sensitivity). |
| 6 | kapandı | Simetrik çubuk 0,167'ye uzanıyor, açık kutu 0,122-0,167; yıldız q'da. |
| 7 | kapandı | Panel adları iki taslakta şekildeki yazılışla. |
| 8 | kapandı | e32f2ce 29.10 16:53, 7325419 30.10 07:17, a65507f 08.11 17:51 (`git log`); "3 Dec" çentikli, eksen kırığı işaretli. |
| 9 | kapandı | `qc/qc_iki_altyazi_2026-12-25.json` iki altyazıyla puanları ayrı veriyor; D4 beş şekilde 5/5. |
| 10 | kapandı | `qc/zenginlik_v3_2026-12-25.json`: 16 şekil, cok_panelli_pay 0,8125. |
| 11 | kısmen | 81,55 → 3221, 88,00 → 3216, H1 → 2534, CIFAR-10 tohumları 805-807 düzeldi. fig14'te CIFAR-100 ve L2'nin 10 kaydında föy satırı yok (sekizi gerekçeli, iki yayılım kaydı ortalamanın satırına, 163'e gidiyor). |

Yeni bulgular:

1. Major, fig5, "Registered, not computed" kartı, "ImageNetV2: four analyses" satırı. S8-8 (her modelin w'si ile RobustBench AutoAttack doğruluğu yan yana; ek ön kayıt :141) üretilmiştir: FÖY M10.4, 1909-1922; makalede `tab:imagenet`. Hata `veri/kayit_birlesik.json`, kanıt dosyası ve altyazı notunda da var. Doğru sayım sekiz hesaplanmamış, altı sonradan hesaplanmış. Düzeltme: "ImageNetV2: three analyses"; öteki karta "ImageNetV2: w beside AutoAttack".
2. Orta, makaledeki fig5 altyazısı (`03_methodology.tex`:281) eski kart adlarını anlatıyor ("analyses added after the results, ... not produced"); taslaktaki cümle işlenmeli. Metin kolunun işi.
3. Küçük, fig12 taslağı: "whose rules differ" H3 için yanlış (iki kayıtta da ±0,10). Kol yöneticisi taslakta "whose rules differ for H1 and H2" yaptı.
4. Küçük, fig12, ρ paneli, ε 16/255 satırı: "[0.146, 0.154]" yazısı eksende −0,11 ile +0,05 arasına basılı, sıfır ve −0,10 çizgilerini o satırda kesiyor; üç tohumdan ikisi (0,1490 ve 0,1489) üst üste; "exploratory, not registered" yazısı veri alanına giriyor ama çizgiye değmiyor.
5. Küçük, kanıt: fig7'nin 38 kaydının 36'sında föy satırı yok (değerler FÖY 1587, 1593, 1848, 1930-1932'de); fig5 kural satırlarında föy satırı yok; fig12'de −0,20 beklentisi 1938'e bağlı, doğrusu 1939.
6. Küçük, rapor: `05_sekil_birlestirme.md` ikinci turu içermiyordu (bu okumadan sonra eklendi).

Kapılar ve boylar (JSON'lardan; `yapim/visio/<kök>_mm_kontrol.json`, `yapim/charts/<kök>.mm.json`, `qc/<kök>/fig_mm_pdf.json`, `qc/<kök>/denge.json`, `qc/<kök>/qc/report.json`, `qc/ozet_v3.json`):

| Şekil | Boy (mm) | Kontrolcü | fig_mm_pdf | Denge | QC ayarlı / katı |
|---|---|---|---|---|---|
| fig1 | 177,59 × 108,80 | PASS | PASS | kurulabilir | 95,7 / 92,2 |
| fig5 | 177,59 × 164,25 | PASS | PASS | kurulabilir | 93,5 / 90,1 |
| fig7 | 177,53 × 61,00 | PASS | PASS | kurulabilir | 95,0 / 95,0 |
| fig12 | 177,53 × 89,60 | PASS | PASS | kurulabilir | 95,0 / 95,0 |
| fig14 | 177,53 × 76,75 | PASS | PASS | kurulabilir | 95,0 / 95,0 |

Beş şekilde kurulu PDF, yapım PDF'i ve denge özetindeki sha256 aynı; bloklayıcı yok; QC kurulumdan sonra koşmuş (03:58). Paket: 16 şekil, 61 dosya, 59 özetin 59'u yeniden hesapta tuttu, README sayıları doğru (5 şema, 11 veri şekli), yol ve kullanıcı adı taraması .vsdx içleri dahil 0. Altyazı sözcük sayıları 53, 66, 72, 100, 69 (fig12 düzeltmeden sonra 104). Sayım: 335 değer açıldı, 335'i tuttu (321 betikle, 14 elle; betik mutlak değer karşılaştırdı); satırı verilen 252 değerin 249'u o föy satırında; birleşme 255/255; karantinalı yol yok; eski üç şekil 24.12 hâlinde. Denetlenemeyen: sekiz çözümlemenin hiçbir yerde hesaplanmadığı (yalnız ad taraması; karşı kanıt yok), derleme ve sayfa görünümü, Visio'da açılış, Türkçe makaledeki altyazılar.
