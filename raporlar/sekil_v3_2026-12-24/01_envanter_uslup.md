# Şekiller v3, AŞAMA 1: üslup seçimi, palet, altı önizleme ve yeniden envanter

Tarih 24.12.2026. Hazırlayan yürütücü opus. Yollar aksi yazılmadıkça depo köküne (`\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1`) göredir. Skill klasörü değiştirilmedi, makale derlenmedi, `install.py` koşulmadı, commit yapılmadı.

En önemli üç sonuç şunlardır. Birincisi, seçilen üslup görevde önde gelen aday olarak verilen Üslup P değil, Üslup H'dir; çünkü tez deposundaki kayıtlara göre kullanıcı P ile çizilen on şemayı 09.11.2026'da reddetmiştir. İkincisi, altı önizleme de gerçek veriyle çizildi; seçilen üslubun iki önizlemesi ayarlı kapıların hepsinden geçti, P'nin şeması ise denge kapısında "kurulamaz" aldı. Üçüncüsü, seçilen iki önizlemede ikinci tura kalan kusurlar vardır ve bölüm 8'de adlarıyla yazılıdır.

## 1. Üst karara gidecek nokta: P öncülü geçerliliğini yitirmiş

Ortak çerçevenin 2. maddesi P'yi "kullanıcının en son onayladığı yön" diye anar. Tez deposundaki (`C:\Users\cagri\projects\tez\tez`) sonraki kayıtlar bunu doğrulamıyor. Aşağıdaki sözler o depodaki ajan briflerinden ve devir notundan alınmıştır; kullanıcının mesajının kendisi görülmemiştir.

| Tarih | Olay | Kaynak (tez deposu) |
|---|---|---|
| 08.11.2026 | P önizlemesine "devam" denmesi, on şemanın P ile çizilmesi | commit 7032caf, 78c17ba |
| 09.11.2026 | P şekilleri için: "net konuşuyorum hiç birisini beğenmedim." Karar: "h ile makale ölçüsünde tekrar çiz" | `tez_hazirlik_md_dosyalari/raporlar/visio_H2_2026-11-09/BRIF.md:7` |
| 10-11.11.2026 | Üslup H'nin makale ölçüsündeki ilk denemesinin ve görüntü üreticili pilotun da reddi | `raporlar/visio_cokpanel_2026-11-11/BRIF.md:7` |
| 11.11.2026 | Çok panelli, kartları gerçek görüntü ve sayıyla dolu Üslup H şekli için: "gayet güzel duruyor bence bu" | `raporlar/visio_cokpanel_2026-11-11/BRIF_DOKUZ.md:7`; `HANDOFF_2026-11-16.md:7` |

Aynı kayıtlar reddin nedenini de yazar: kabuk kopyalanmış, içerik tek satırlık kutu dizisi olarak kalmıştır (`HANDOFF_2026-11-16.md:56`). Bu yüzden H burada bir çerçeve olarak değil, "her kart gerçek içerik taşır" kuralıyla uygulandı. Tezde bugün geçerli üslup H'dir (`figures/SECILI_USLUP`).

## 2. Hazırlık ölçümleri

| Ölçüm | Sonuç |
|---|---|
| Ekran DPI'ı | 120 (`visiofig._system_dpi`, GetDeviceCaps LOGPIXELSX); basım ızgarası 0,6 pt |
| `styles/_ISARET.json` | 28 dosyanın 27'si tutuyor. `styles/uslup_P/sablonlar.yaml` tutmuyor: işarette 403a7993 (cc_duzen 4e6cfec), diskte 71b6b624 (cc_duzen 8921c64). Kol yöneticisinin kararıyla diskteki sürüm geçerli sayıldı |
| Visio | Çizim öncesinde ve sonunda çalışan örnek yok. Uygulama başlığı "Ürün Etkinleştirilemedi" yazıyor; çizimi engellemedi |
| Yazı ailesi | Open Sans. σ, ω, ρ, ε, Δ Regular, SemiBold, Bold ve Italic yüzlerinde var; birleşen üst çizgi (τ̄) yok |

Karar: yazı ailesi Open Sans, çünkü kullanıcının beğendiği makale şekilleri bu aileyle basılmıştır, aile skill'de paketlidir ve beş glifi taşır. Times New Roman tezin enstitü kuralıdır, taşınmadı. IEEE'nin yazı ailesi önerisi bu işte bir kaynaktan doğrulanmadı.

Karar: τ̄ harfi Open Sans τ çeviriminden, üst çizgisiyle birlikte vektör olarak çizildi, çünkü motor bir panelde tek yazı ailesi istiyor.

## 3. Üslup seçimi

Şematikte H seçildi. Kullanıcının beğendiği tek şematik dili budur, betiğin beğeniye uzaklık sırasında ilk sıradadır (0,0; P 0,191) ve makalenin şeması beş ayrı içerik bölümü taşıdığı için çok panelli kurguya uyar. Veride de H seçildi. Beğenilen makalenin on üç veri şekli bu dildedir, uzaklığı 0,0'dır ve makalenin veri şekillerinin çoğu ortak satırlı küçük katlardır. P'nin veri dili için elde bir kullanıcı sözü yoktur.

H'nin üç imzası sanat yönetimine uymadığı için kapatıldı. Karar: panel başlığı cümle düzenindedir, çünkü büyük harf σ, ρ ve ω simgelerini Σ, Ρ ve Ω yapıyor (ilk taslakta görüldü). Karar: panel harfi küçüktür, çünkü metin (a)-(e) diye anıyor. Karar: panel kenarı kesikli değil düz ince çizgidir ve şevron yerine tek biçim ok kullanılır, çünkü ortak çerçeve tutarlı ve süssüz çizgi ister.

| Tür | Betiğin verdiği (`ayrisma.py --onizleme H`) | Atlanan | Önizlenen |
|---|---|---|---|
| Şematik | P, sonra Z | Z, 8, 7 yasak; 5, 3, 2, 6 örneklerde H ile yalnız token farkı taşıyor; 0 yalnız istenirse | H, P, 10 |
| Veri | P, sonra 7 (sınanmış sırada Z) | 7, Z, 8 yasak; 0 yalnız istenirse | H, P, 1 |

Karar: üçüncü aday şematikte 10, veride 1, çünkü uzaklık sırasında yasak ve elenenlerden sonra gelen ilk üsluplar bunlardır; ikisi de H'den ve P'den en az dört kompozisyon anahtarında ayrılır.

## 4. Palet ve proje ayarı

Palet `paper/figures_v3/palettes/adeb_v3.yaml` dosyasındadır, `_palet_v3.py` üretir, ölçümler `paper/figures_v3/qc/palet_olcum.json` içindedir. İki model ailesi komşu iki tondur (çam yeşiline yakın camgöbeği ve adaçayı); model olmayan her şey gridir. İkinci kanal işaret biçimidir. Dolu işaret yalnız ImageNet başlatmasını, boş işaret yalnız sıfırdan eğitimi kodlar.

| Ad | Hex | Varlık | İşaret | L | C | Göreli luminans | Beyaza kontrast |
|---|---|---|---|---|---|---|---|
| vit | #136868 | ViT-Tiny ve incelenen dönüştürücüler | üçgen | 0,471 | 0,075 | 0,110 | 6,55 |
| r224 | #89A04B | ResNet-18, 224 hattı | daire | 0,669 | 0,115 | 0,310 | 2,92 |
| r32 | #558C64 | ResNet-18, CIFAR kökü (R32) | eşkenar dörtgen | 0,590 | 0,085 | 0,216 | 3,95 |
| panel | #929292 | gürbüz CNN panel üyesi | kare | 0,660 | 0 | 0,287 | 3,11 |
| xcit | #BEBEBE | ikincil panel üyesi | ters üçgen | 0,802 | 0 | 0,515 | 1,86 |
| sym | #3D3D3D | simetrik benzerlik (σ, τ̄) | altıgen | 0,360 | 0 | 0,047 | 10,86 |
| dir | #747474 | yönlü pay (ρ, r) | çarpı | 0,559 | 0 | 0,175 | 4,67 |
| vul | #ABABAB | kırılganlık (ω, w) | artı | 0,741 | 0 | 0,407 | 2,30 |

| Çift | ΔE00 normal | Deuteranopi | Protanopi | Tritanopi | Gri baskıda ΔL* |
|---|---|---|---|---|---|
| vit / r224 | 35,0 | 38,9 | 33,8 | 26,8 | 22,8 |
| vit / r32 | 20,4 | 23,8 | 22,0 | 12,9 | 14,0 |
| vit / panel | 28,6 | 23,7 | 19,0 | 28,7 | 20,9 |
| r224 / r32 | 15,4 | 14,6 | 12,6 | 15,8 | 8,9 |
| r224 / panel | 23,3 | 20,9 | 22,7 | 8,4 | 1,9 |
| r32 / panel | 22,4 | 12,9 | 14,7 | 20,1 | 6,9 |

İki ana aile bütün koşullarda ayrışır. Adaçayı ile panel grisi gri baskıda renkle ayrışmaz (ΔL* 1,9); bu çifti yalnız işaret biçimi ya da doğrudan etiket ayırır. Adaçayının beyaza kontrastı 3'ün biraz altındadır, bu yüzden metin bu renkle yazılmaz.

Proje ayarı `paper/figures_v3/visio_cizici_v3.yaml`: venue `ieee_access` (85,290 ve 177,530 mm; `raporlar/visio_2026-10-31/venue_probe_ieee_access.json`), DPI 120, merdiven 8,4 / 9,0 / 9,6 pt, tek 3B görünüm eğik 45. Kart motoru kendi venue basamaklarını (8,0 ve 9,0 pt) basıyor. Motor paleti yalnız manifeste yazdığı için renkleri `paper/figures_v3/_v3.py` süreç içinde bağlar. Kapıların okuduğu palet, `denge.json` alanı `palet`e göre `paper/figures_v3/palettes/adeb_v3.yaml`'dır (kaynağı `VZ_PALET_DIZINI`).

## 5. Önizleme şekilleri ve dosyalar

Şematik olarak fig1_study_overview seçildi (beş panel, `dokum_17_sekil.md` özet tablosu). Veri olarak fig9_cells_interaction seçildi, çünkü üç paneli tek satır kümesini paylaşır; fig12_estimates_forest iki panellidir ve satırları ortak değildir.

fig1'de yer tutucu glifler gerçek veriyle değişti: matris küçük resmi ölçülen CIFAR-10 log τ̄ matrisi (`mantel_cifar10.json`, `log_tau_matrisi`), σ şeridi 12 koşunun değerleri (`konsey_ayrisim_b4.json`), pay çubuğu ölçülen simetrik pay (0,936; `konsey_ayrisim_b2.json`, `b2.F_B2.K-a.sinama.ort`, föy 1587). fig9'da kompozisyon baştan kuruldu: her hücre bir satır, her koşu bir işaret, dik çizgi hücre ortalaması, iki ortalamayı bağlayan çizginin eğimi başlatma etkisidir; iddiayı taşıyan σ büyük karttadır.

| Şekil | Üslup | PNG (PDF aynı adla yanında) |
|---|---|---|
| fig1 | H, seçilen | `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1\paper\figures_v3\yapim\visio\study_overview_H.png` |
| fig1 | P | `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1\paper\figures_v3\yapim\visio\study_overview_P.png` |
| fig1 | 10 | `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1\paper\figures_v3\yapim\visio\study_overview_10.png` |
| fig9 | H, seçilen | `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1\paper\figures_v3\yapim\charts\cells_interaction_H.png` |
| fig9 | P | `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1\paper\figures_v3\yapim\charts\cells_interaction_P.png` |
| fig9 | 1 | `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1\paper\figures_v3\yapim\charts\cells_interaction_1.png` |

Sayfa bağlamı ve üçlü montajlar `paper/figures_v3/onizleme/` altındadır (`study_overview_montaj.png`, `cells_interaction_montaj.png`). Düzeltmeden önceki PNG'ler `paper/figures_v3/yapim/tur1/` altında durur.

| Şekil | H / P | H / üçüncü | P / üçüncü |
|---|---|---|---|
| fig1 | derinlik, adlandırma | panel, derinlik, adlandırma | panel, derinlik, adlandırma |
| fig9 | panel, derinlik, adlandırma | derinlik, adlandırma | panel, adlandırma |

Altı çiftin altısı da geçerlidir (en az iki anahtar; `onizleme/onizleme_ozet.json`).

## 6. Kapılar

Komut: `python -B -X utf8 paper/figures_v3/_kapilar_v3.py H P`. Ham çıktı `paper/figures_v3/visio_loglari/kapilar.log`, özet `paper/figures_v3/qc/kapilar.json`. P'nin iki şekli istenmediği hâlde karşılaştırma için kapılardan geçirildi.

| Kapı | fig1 H | fig9 H | fig1 P | fig9 P |
|---|---|---|---|---|
| Kontrolcü | PASS (en büyük sapma 0,00005 mm) | PASS | PASS | PASS |
| fig_mm_pdf, taban 8,0 | PASS, en küçük 8,40 pt | PASS, en küçük 8,00 pt | PASS, 8,40 pt | PASS, 8,00 pt |
| denge | kurulabilir | kurulabilir | kurulamaz | kurulabilir |
| Beğeniye uzaklık | 0,09 | 0,00 | 0,37 | 0,38 |
| QC ayarlı | 93,6 PASS | 94,1 PASS | 91,3 PASS | 96,5 PASS |
| QC katı | 89,5 BLOCK | 94,1 PASS | 89,8 BLOCK | 96,5 PASS |

fig1 H'nin katı kipteki BLOCK nedeni tek bir bloklayıcı değil puan toplamıdır: 8,4 ve 9,6 pt venue'nun 8, 9, 10 basamağında olmadığı için A3'te 4 puan, önizleme adı numarasız olduğu için C4'te 3 puan, Visio şemasına eksen denetimi doğrulanamadığı için D2'de 1,5 puan gitti. C4 kurulum adıyla kapanır. fig1 P'nin "kurulamaz" nedeni yazı yoğunluğu (4,53 karakter/cm², sınır 4,5) ve gruplama aracının olmamasıdır; ayrıca P'nin iç içe derinlik maddesi üslup kuralı gerekçesiyle muaf tutulmuştur.

PASS'lere eşlik eden uyarılar: iki fig1'de yalnız 0,6 pt çizgi basılıyor, σ ve ρ gibi iki glif PDF metin katmanına boşluk olarak geçiyor; fig9 H'de 0,5 ve 0,8 pt çizgiler üslup tokenlarında yok. fig9 altyazısı QC'de bugünkü hâliyle okundu; "green title", "orange title" ve "open markers are single runs" ifadeleri yeni şekle uymaz, metin aşamasında değişmelidir.

## 7. Gözle eleştiri (altı PNG)

fig1 H beş bölümü doğru sırada okutuyor, gerçek görüntü, matris ve koşu işaretleri kartları dolduruyor; amatör ya da magazin görünmüyor, sahne yok. fig1 P daha hafif ve kısa (108,5 mm, H 154,5 mm), ama alt yarısı yazı listesi gibi duruyor ve (b) ile (d) blokları hizasız. fig1 10'un ikinci kutusunun sağ yarısı ve yan sütununun altı boş, tablo ile kutu arasında yoğunluk farkı var. fig9 H'de iddia bir bakışta görünüyor. fig9 P en derli toplu olanı, 52 mm ile en kısası; ancak 15 mm'lik eksenlerde işaretler üst üste biniyor ve eksen sayıları sıkışık. fig9 1 okunaklı, ama 112,5 mm ile en uzun olanı ve kapı eşiklerinin ikisini aşıyor.

## 8. Düzeltme turu

Tek tur yapıldı. Düzelenler: büyük harfe dönen σ, ρ, ω başlıkları; uydurma oranlı ve yanlış renkli pay çubuğu; "Log rate" diye yanlış adlandırılan ω başlığı; kart zemininin mavimsi tonu; matris anahtarındaki yanlış işaret; şevron ve ok karışımı; başlık ile sağ not arasındaki hiza; model adı ile işaretlerin yapışması; R32'nin ω satırındaki açıklamasız boşluk; P'de (b) ile (c)'nin çakışacak kadar yakın durması.

| Kalan kusur | Şekil |
|---|---|
| Dolu işaretler beyaz kenar yüzünden boş işaretlerden küçük basılıyor (bu turda doğdu) | fig9, üç üslup |
| "interaction, I(σ)" yazısı satır adlarının hemen yanında başlıyor, satır adı gibi okunabiliyor | fig9 H ve 1 |
| A(σ, scr) ölçü çizgisi, ViT'nin bağlantı çizgisine çok yakın başlıyor | fig9 H ve 1 |
| ±0,10 bandı şeklin içinde adlandırılmıyor; ω'nın birimi (w yüzde) yazmıyor | fig9 H |
| Matrisin gri ölçeği için anahtar yok; şerit anahtarı yalnız panel ve ikincili sayıyor | fig1 H |
| PGD-10 oku yalnız (a)'dan çıkıyor, (b)'nin girdiği yalnız yazıdan anlaşılıyor | fig1 H |
| "Mantel" oku bir karşılaştırmayı akış gibi gösteriyor | fig1 H |
| ImageNetV2 destesinin ön yüzü boş gri; (b) kartlarında görüntü altı boşluk | fig1 H |
| Üst üste binen R32 işaretlerinden üçü ayrı seçilmiyor | fig1 ve fig9 |
| Dört koşullama kümesinin adları "4 nested sets" diye kısaldı; adlar fig14'te ya da altyazıda kalmalı | fig1, üç üslup |

## 9. Yeniden envanter

Mekanik döküm (altyazı, atıf satırları, kaynak listeleri) `raporlar/sekil_v3_2026-12-24/dokum_17_sekil.md` içindedir; bir sonnet-amele çıkardı, kaynak listeleri 17 şekilde `kanit.json` ile karşılaştırıldı, eksik çıkmadı. Döküm 18:40'ta alındı; makale metni aynı saatlerde başka bir ajanca değiştirildiği için aşağıdaki satırlar 19:00'dan sonra yeniden okunmuştur. "v1" `paper/figures`, "v2" `paper/figures_v2` demektir. Adım, panel adlandırma kuralının adımıdır.

| Şekil, etiket, satır | Tür | İddia | Veri kaynağı | Zayıf yan (v1; v2) | Önerilen biçim | Genişlik, adım |
|---|---|---|---|---|---|---|
| 1 study_overview, 03:37 | şematik | Eğitilen çift ve 2x2 tasarım sabit panele karşı ölçülür, her oran üç paya tam ayrışır | hucre_tablosu*.json, mantel_*.json, b8_dondurulmus_b2.json | kutu ve yazı yığını, uydurma glif; sahne ve uzun kılavuz çizgiler | Çizildi: beş panel, gerçek matris ve koşu işaretleri | çift, 5 |
| 2 design_recipe, 03:103 | şematik | Dört hücre aynı çekişmeli tarifi, farklı temiz aşamayı paylaşır | konsey_b3_tarif.json; src/models/r224.py | dört özdeş küp; dolap maketi, küçük yazı | Hücre tablosu: satırda model glifi, hücrede epok uzunluğu çubuk, tohum başına işaret, altta ortak tarif şeridi | tek, 4 |
| 3 decomposition_schematic, 03:152 | şematik | Bir hücre çifti kırılganlık, benzerlik ve yöne tam ayrışır | fig_decomposition_schematic (sembolik) | yeşil ve turuncu formül blokları; eğik levhalar, çok küçük yazı | Gerçek matristen çekilen bir (i, j) ve (j, i) çifti, üç terim çubuğu, panel ortalaması; oklar etiketli | tek, 2 |
| 4 panel_members, 03:207 | veri (tablo) | Panel üyeleri ve rolleri sabittir | hucre_tablosu*.json, b8_betimsel.json, a10_panel.json | uzun kimlik listesi, lejant altta; aynı liste bej | Satır tablosu: kimlik, veri kümesi sütunlarında işaret, ResNet-18 türü kalın | tek, 4 |
| 5 registry_map, 03:280 | karma | Her sınamanın büyüklüğü ve çürütme eşiği önceden yazılıdır | konsey_kayit_kurallari.json | ağır tablo ızgarası; dönüşümlü taş bantları | Satır tablosu ve ortak sayı doğrusu; aileler ince ayırıcıyla | çift, 4 |
| 6 prereg_chain, 03:317 | şematik | Kayıtlar ilgili koşulardan önce dondurulmuştur | konsey_zaman_cizelgesi.json, ON_KAYIT dosyaları | metin dolu üç kutu, zaman ölçeksiz; aynı kutular | Tek zaman ekseni, iki şerit: dondurma ve koşu; sonradan eklenenler ayrı şeritte | çift, 2 |
| 7 source_gap_split, 04:199 | veri | Kaynak açığının çoğu simetriktir | konsey_ayrisim_b2, b9 ve b8 dondurulmus_b2 | gri alan, küçük marklar, uzun lejant; kahverengi çubuk ve üç çerçeve | Ortak eksende yığılı çubuk, koyu gri simetrik, orta gri yönlü, q sütunu; ImageNetV2 satırları açık tonda | çift, 4 |
| 8 similarity_matrix, 04:208 | veri | Sıfırdan ViT tohumları kendi içinde benzer, panele uzaktır | mantel_*.json | mavi rampa; kiremit rampa | Beş basamaklı gri rampa, kenarda aile renkli şerit (fig1 ile aynı dil), köşegen beyaz | çift, 4 |
| 9 cells_interaction, 04:321 | veri | ImageNet başlatması yalnız ViT'yi panele yaklaştırır | konsey_ayrisim_b4.json | üç ayrı lejantlı kart; askılı kartlar | Çizildi: ortak satır, bağlı ortalamalar | tek, 4 |
| 10 attack_side, 04:371 | veri | TGR hiçbir ViT kaynağında en iyi saldırı değildir | konsey_ayrisim_b5.json | işaretler okunmayacak kadar küçük; satır bantları | Kaynak başına nokta satırı, seçilen saldırı halkayla; saldırı biçimle, aile renkle | tek, 1 |
| 11 gradient_alignment, 04:491 | veri | Gradyan hizası benzerlikle birlikte artar | mantel_*.json | sarı üçgen, altı gri alan; koyu yığılma, eksenler v1'e göre yer değişmiş | İki satır üç sütun açık kart; karma çiftler gri, aile içi çiftler renkli; eksen yönü v1'deki gibi | çift, 4 |
| 12 estimates_forest, 04:523 | veri | H1 ve H2 iki ölçekte tutar; yön terimi ölçeğe bağlıdır | b2, b4, b9 ayrisim; b8_betimsel.json | sekiz maddelik lejant; aynı düzen kahverengi | Orman grafiği, sağda kestirim ve %90 aralık sütunu, ölçek bölüm başlığıyla | tek, 4 |
| 13 protocol_settings, 04:674 | veri | Asimetri koşullama protokolüne göre değişir | c1_transfer_summary, e1, e6_l2, e7 özetleri | mor dört ton, kalabalık lejant; dört kutu ve sayı sütunu ayrı | Ayar başına satır, dört protokol aynı satırda işaretle, yayılım çubuk olarak | tek, 1 |
| 14 protocol_sets, 04:684 | karma | Dört küme iç içedir ve asimetriyi değiştirir | fig_protokol_kumeleri_veri.json, c1_transfer_summary | mor iç içe kutu; basamaklı piramit | N ile orantılı yatay çubuklar (iç içe), altında aynı satırlarda asimetri | tek, 4 |
| 15 spread_clean_gap, 04:694 | veri | Protokol yayılımı temiz doğruluk farkıyla büyür | fig_yayilim_temiz_fark_veri.json | dokuz sınıf, küçük işaret; iri halkalar | Vurgu ve bağlam: havuz gri, makalenin çiftleri renkli, sınıf adları doğrudan | tek, 4 |
| 16 epsilon_sweep, 07:32 | veri | ViT-Tiny her bütçede ResNet-18'in altındadır | c1_sweep CSV'leri; wrn_eval_summary.json | tek seri için büyük alan; altta sayı tablosu | Üç çizgi, doğrudan etiket, daha alçak kart | tek, 1 |
| 17 feature_degradation, 07:89 | veri | Dikkat entropisi değişmez, dikkat yer değiştirir, CLS çıktısı bozulur | c1_c4 özetleri, c4_entropy_tost.json | üç ayrı eksen adı, uzun lejant; blok kulesi | Dikey yığın, ortak katman ekseni, altında on iki katmanlı küçük şerit | tek, 4 |

Satır sütununda 03, 04 ve 07 sırasıyla `paper/manuscript/sections/03_methodology.tex`, `04_experiments.tex` ve `07_appendix.tex` dosyalarıdır. Kaynak adları kısaltılmıştır; tam yollar dökümdedir. Bütün şekillerde bugünkü genişlik korunur ve öteki 15 şeklin veri içeriği değişmez. Aynı sunum kalıbı en çok iki şekilde kullanılabildiği için kalıplar AŞAMA 2'de 7-17 arasında dağıtılmalıdır.

## 10. Yeni şekil adayları ve fig5, fig6 eki (yalnız öneri, çizilmedi)

Aşağıdaki kaynakların hepsi `results/q1/curutme_2026-11-08/` altındadır, yani geçerli sınıftadır. Föyde karşılıkları M14 bölümündedir (satır 2665'ten başlar); bu bölüm bugün 18:40'ta başka bir ajanca yazılmıştır ve henüz commit edilmemiştir.

| Aday | Biçim | Kaynak | Dikkat |
|---|---|---|---|
| σ ile ω saçılımı | Tek kart, 15 model (9 V, 6 R), ortak doğru, her modelden doğruya ince artık çizgisi; V-scr+ üstünde çapraz çizgi; tek sütun, adım 1 | `cozumleme_G.json` (`sonuc.tum_modeller.hucreler.<hücre>.model.<m>.{sigma, omega}`; eğim −2,073, artık farkı −0,021, `blok_sonucu`); föy M14.5 satır 2787, M14.8 satır 2865 | Aileler ω ekseninde neredeyse ayrı durur (V 3,876-4,065; R 3,806-3,899). Şekil bunu gizlememeli; aile terimli keşifsel okuma altyazıda anılmalı |
| Duyarlılık | Üstte H1, H2, H3 için beş koşullu üç dar orman kartı, altta hücre düzeyinde ρ(V-scr) ve ±0,10 bandı; çift sütun, adım 4 | `B109_ayrisim_e4.json`, `_e16`, `_pgd50`, `B118_ayrisim_son.json` (`b4.F_B4.karsitliklar`), seçilen koşul `results/q1/konsey_ayrisim_b4.json`; ρ(V-scr) `kesif_ek_okumalar.json` (`a_hucre_duzeyi`); föy M14.6 satır 2803, M14.7 satır 2835 | ε = 16/255'te ρ(V-scr) +0,150, %90 [+0,146; +0,154], bandın dışında; alt kart "exploratory" yazmalı, çünkü ön kayıtta yok |

Karar: V-scr+ için boş işaret yerine çapraz çizgi önerildi, çünkü boş işaret bu palette yalnız sıfırdan eğitimi gösterir ve V-scr de boştur; yalnız boş işaretle iki hücre ayrılmazdı.

fig5_registry_map'e ikinci ek, var olan satırların altına "Second addendum, 8 Nov 2026" başlıklı yeni bir bölüm olarak girmelidir: A, B, C1, C2, D, G, B1-09 ve B1-18 için sekiz satır, her birinde birincil nicelik, H doğru ve H yanlış sınırı. Sınırlar `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md` §13 tablosundadır. Şekil yaklaşık üçte bir uzar; yer yetmezse ek bölümü makale ekine ikinci bir harita olarak konabilir.

fig6_prereg_chain'e zaman ekseninin sağına üçüncü dondurma eklenmelidir: 8 Kasım 2026, commit a65507f (`ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md:3`). Ek şeridi sekiz bloğu, "sapma" şeridi S1 (A), S2 (B) ve S3 (B, C1; C2 etkileşimi, D ve G'ye taşınır) kayıtlarını göstermelidir (aynı dosya §1). "Görülmüş veriler" kutusuna A ve G sınama değerlerinin ekten önce görüldüğü yazılmalıdır (`01_karar_tablosu.md` bölüm 8, `03_methodology.tex` satırı).

İki şeklin veri dosyaları (`konsey_kayit_kurallari.json`, `konsey_zaman_cizelgesi.json`) ikinci eki taşımıyor. Çizimden önce ek kuralları ve tarihleri aynı biçimde bir JSON'a çıkarılmalıdır.

Var olan şekilleri de etkileyen öneriler `raporlar/curutme_2026-11-08/01_karar_tablosu.md` bölüm 11'dedir (fig1, 2, 4, 8, 9, 11 ve 12'ye yeni hücre ya da model). Bunlar veri içeriğini değiştirdiği için uygulanmadı. Birleştirme ya da bölme önerilmiyor.

## 11. Açık sorunlar

1. Üslup kararı üstün onayını ister, çünkü ortak çerçevedeki P öncülünden ayrılıyor. P istenirse iki önizleme hazırdır, ama P şemasının denge kapısı için yoğunluğu ve gruplaması düzeltilmelidir.
2. Kullanıcı 09.11'de makalelerinin şekillerini tez için iyi örnek göstermiştir ve tez brifi bu makalenin `paper/figures/visio` şekillerini de örnekler arasında sayar. Aynı takım bu makalede eleştirilmiştir. v3 bu yüzden v1'in çok panelli kurgusunu tutar, renk ve kutu dilini bırakır.
3. Skill sahibine iş: `styles/_ISARET.json` içinde `styles/uslup_P/sablonlar.yaml` satırı yenilenmeli; SKILL.md ve P README'si kullanıcının 09.11 reddini yazmıyor.
4. Kanıt kaynağı sınıfı: fig1 sayımları ve hücre üyelikleri `raporlar/konsey_2026-10-29/hucre_tablosu*.json` dosyalarından, görüntüler `data/cifar*` klasöründen geliyor; ikisi de geçerli sonuç sınıfında değil. Sayılar föyle denetleniyor (19 karşılaştırma, uyuşmayan 0). fig2, 3, 4, 6 ve 16'da da sınıf dışı kaynak var (fig16: `results/wrn_eval/wrn_eval_summary.json`).
5. Föy, makale metni ve şekil sayıları aynı saatlerde başka ajanlarca değiştiriliyor. İki önizlemenin föy denetimi değişen föyle yeniden koşuldu (fig1 19, fig9 78 karşılaştırma, uyuşmayan 0). Satır numaraları AŞAMA 2'de yeniden okunmalıdır.
6. Bu aşamada yalnız fig1 ve fig9 çizildi; öteki 15 şeklin biçimi denenmemiş öneridir.

## 12. Git durumu

WSL'de alınan `git status --short`, `00_once_git_status.txt` ile karşılaştırıldı. Bu işin eklediği tek yeni yol `paper/figures_v3/`'tür; rapor klasörü başlangıç kaydında zaten vardı. Karşılaştırmada bana ait olmayan farklar da çıkıyor. Başlangıç kaydı Windows git'iyle alındığı için satır sonu ve dosya kipi farkı olan 60'tan fazla dosyayı değişmiş gösteriyor. `paper/manuscript`, `paper/manuscript_tr`, `results/C1_REFERANS_FOYU.md` ve `scripts/build_reference_sheet.py` bu iş sürerken başka bir ajanca değiştirildi; commit 033c51f de o sırada atıldı. `cc_duzen` deposunda skill klasörü temizdir.
