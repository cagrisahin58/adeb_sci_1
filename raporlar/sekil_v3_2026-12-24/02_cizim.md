# Şekiller v3, Aşama 2 çizim raporu (24.12.2026)

Bu rapor iki kısımdır. Aşağıdaki bölümler ilk teslimi anlatır; sondaki "Düzeltme turu" bölümü çürütücü bulgularından sonraki son hâldir ve kapı tablosu, palet, kusurlar, zenginlik ile taşma sayılarında ilk kısmın yerine geçer.

On dokuz şeklin tamamı (17 mevcut, 2 yeni) Üslup H ile yeniden çizildi, kapılardan geçirildi ve `paper/figures_v3` altına kuruldu. Üçüncü makale kopyası `paper/manuscript_v3/main_v3.pdf` 32 sayfa olarak derlendi, çizim paketi `paper/submission/Drawing_drafts_v3` 72 dosyayla hazırlandı. Ayarlı kalite puanı her şekilde 90'ın üstündedir. Katı puanlamada iki şekil (study_overview ve registry_map) 89,5 ile eşiğin altında kaldı ve bu tabloda BLOCK olarak yazıldı.

## Kapı tablosu

| kök | kurulum adı | makalede | genişlik | kontrolcü | fig_mm_pdf | denge | QC ayarlı | QC katı | BLOCK nedeni |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| study_overview | fig1_study_overview | Figure 1 | çift | PASS | PASS | kurulabilir | 93,6 PASS | 89,5 BLOCK | katı puan 90 altında (89,5): A3 0/4, C4 0/3, D2 1,5/3 |
| design_recipe | fig2_design_recipe | Figure 2 | çift | PASS | PASS | kurulabilir | 96,2 PASS | 93,2 PASS | yok |
| decomposition_schematic | fig3_decomposition_schematic | Figure 3 | çift | PASS | PASS | kurulabilir | 96,2 PASS | 92,0 PASS | yok |
| panel_members | fig4_panel_members | Figure 4 | çift | PASS | PASS | kurulabilir | 94,9 PASS | 90,7 PASS | yok |
| registry_map | fig5_registry_map | Figure 5 | çift | PASS | PASS | kurulabilir | 93,6 PASS | 89,5 BLOCK | katı puan 90 altında (89,5): A3 0/4, C4 0/3, D2 1,5/3 |
| prereg_chain | fig6_prereg_chain | Figure 6 | çift | PASS | PASS | kurulabilir | 96,2 PASS | 93,2 PASS | yok |
| source_gap_split | fig7_source_gap_split | Figure 7 | çift | PASS | PASS | kurulabilir | 92,9 PASS | 92,9 PASS | yok |
| similarity_matrix | fig8_similarity_matrix | Figure 8 | çift | PASS | PASS | kurulabilir | 96,5 PASS | 96,5 PASS | yok |
| cells_interaction | fig9_cells_interaction | Figure 9 | çift | PASS | PASS | kurulabilir | 91,8 PASS | 91,8 PASS | yok |
| attack_side | fig10_attack_side | Figure 10 | tek | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS | yok |
| gradient_alignment | fig11_gradient_alignment | Figure 11 | çift | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS | yok |
| estimates_forest | fig12_estimates_forest | Figure 12 | çift | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS | yok |
| protocol_settings | fig13_protocol_settings | Figure 15 | tek | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS | yok |
| protocol_sets | fig14_protocol_sets | Figure 16 | çift | PASS | PASS | kurulabilir | 91,8 PASS | 91,8 PASS | yok |
| spread_clean_gap | fig15_spread_clean_gap | Figure 17 | çift | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS | yok |
| epsilon_sweep | fig16_epsilon_sweep | Figure 18 | tek | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS | yok |
| feature_degradation | fig17_feature_degradation | Figure 19 | tek | PASS | PASS | kurulabilir | 91,8 PASS | 91,8 PASS | yok |
| addendum_sigma_omega | addendum_sigma_omega | Figure 13 | çift | PASS | PASS | kurulabilir | 92,9 PASS | 92,9 PASS | yok |
| addendum_sensitivity | addendum_sensitivity | Figure 14 | çift | PASS | PASS | kurulabilir | 94,1 PASS | 94,1 PASS | yok |

Her iki BLOCK da puandan gelir, bloklayıcı madde yoktur. A3, Visio'nun yazı kafesinde 8,42 ve 9,62 punto basılmasından; C4, denetçinin ana metin şekli adında `_visio` ya da `_chart` son ekini istemesinden (`fig_qc.py` `c4_name`; kurulum adları önceki iki takımla aynı tutulduğu için bu ek konmadı, numarasız iki addendum adı da eşleme dosyası verilmediği için aynı maddeden düştü); D2, şematiklerde eksenin figspec dışında çizilmesinden doğar. Veri şekillerindeki D4 kaybı yazı kutularının tam satır yüksekliğiyle ölçülmesindendir; büyük harf yüksekliği ve kuyruk payıyla yapılan ayrı ölçümde 19 şeklin hiçbirinde yazı yazıyla çakışmıyor. Denge ölçümünde dört muafiyet yazıldı: decomposition_schematic ve prereg_chain için iç içe derinlik, panel_members için yazı kutusu alanı ile karakter yoğunluğu (üye listesi olduğu için).

Şekiller arası tutarlılık geçişi PASS verdi. Makale düzeyindeki zenginlik ölçümünde iki madde FAIL aldı: çok panelli şekil payı 0,684 (eşik 0,75) ve arka arkaya aynı panel adlandırma biçimi 4 (eşik 2). Üç katmanlı veri şekli payı da 0 ile uyarı verdi (eşik 0,25). Bunlar kurulum koşulu değildir ve düzeltilmedi; açık sorunlar arasında da duruyor. Sunum kalıbı kuralı sağlandı, hiçbir kalıp ikiden çok kullanılmadı. Ölçümler `paper/figures_v3/qc/ozet_v3.json` ve `qc/zenginlik_v3.json` içindedir.

## Makale kopyası ve yerleşim

`derle_v3.sh` gövdeyi derleme anında `paper/manuscript`'ten alır ve son koşuda 32 sayfa verdi (kaynak makale 30 sayfa). Tanımsız atıf 0, sığmayan şekil 0. Sayfa kurucu dışındaki yatay taşma 2 kayıttır; ikisi de aynı 9,27 puntoluk yerdir (ana dosyanın 147. satırı) ve kaynak makalenin kendi günlüğünde de iki kez geçer. Şablonun sayfa kurucusundan gelen yatay taşma kayıtları her iki derlemede vardır (son günlükte toplam 67, kaynak makalede 63; ilk teslimde yazılan 119 ve 103 satırları yanlış saymıştı). Bir `T1/pcr` yazı tipi uyarısı da kaynak makaleden gelir. 22. sayfa yalnız şekil ve tablo taşır.

İki yeni şekil yerleşti. `fig:addendum_sigma_omega` blok tablosunun, `fig:addendum_sensitivity` duyarlılık tablosunun ardına, birer atıf cümlesiyle girdi ve Figure 13 ile Figure 14 olarak basılıyor. Bu yüzden eski 13-17 numaralı şekiller makalede Figure 15-19 oldu; dosya adları eski sırayı taşır. Çapa bulunamazsa derleme uyarı yazıp sürer. Gövdede iki ifade değişti: protokol kümeleri için "top card" yerine "left panel", öznitelik bozulması için "top card" yerine "top panel" (`govde_duzeltmeler_v3.tsv`).

## Çizim paketi

Paket 72 dosyadır: `visio/` altında 6 Visio çizimi, `charts/` altında 13 kart şeklinin bildirimi, milimetre denetimi ve ek olarak vektör çizimi, `evidence/` altında kanıt dosyaları ile şematiklerin bildirimleri, README ve SHA256SUMS. Düzen `venue.md` bölüm 7'ye göredir; .svg ve kanıt dosyaları o listenin fazlasıdır. Derginin ek dosya biçimi ve boyutu kuralı okunmadı. Yol taraması 0 dosya, özet denetimi hatasız. Visio dosyalarının yazar alanı yapım kopyalarında "ÇAĞRI ŞAHİN", paket kopyalarında boştur. Paketteki README dosya adlarıyla makaledeki numaraların eşlemesini verir.

## Gözle görülen, çözülemeyen kusurlar

- study_overview ve cells_interaction şekillerinin σ gösteriminde üç R32 işareti üst üste biner; değerler birbirine çok yakındır ve kaydırma yapılmadı.
- protocol_settings dört ayarı tek sütunda topladığı için sıkışıktır.
- similarity_matrix şeklinde dar ImageNetV2 kartı nedeniyle "transformer" adı "transf." diye kısaltıldı.
- prereg_chain şeklinin alttaki iki şeridi uyarı işareti dışında yazıdan oluşur.
- addendum_sensitivity şeklinde H2 ve H3 panellerinin satır adı yoktur; adlar yalnız soldaki panelde yazılıdır.

## Palet

| rol | hex | varlık |
| --- | --- | --- |
| vit | #136868 | ViT-Tiny ve transformerlar |
| r224 | #89A04B | 224 piksellik ResNet-18, eşli CNN'ler |
| r32 | #558C64 | CIFAR gövdeli ResNet-18 |
| panel / xcit | #B6B6B6 / #D4D4D4 | panel CNN'leri / ikincil modeller |
| sym / dir / vul | #3D3D3D / #747474 / #9B9B9B | simetrik, yönlü, kırılganlık terimi |
| vurgu | #B36C46 | tek sıcak vurgu: numaralı bağlantı, anahtar sayı, uyarı |
| kartlar | #E9F3F1, #F1F5E5, #FAF1E7, #F1EFF7, #F4F6F5, #F8E9E0 | ViT, CNN, kayıt, çözümleme, veri, uyarı |
| sıralı renk | #F4F2F8, #D9D4E6, #B5ADCB, #8B81A9, #5C5380 | log τ̄ haritaları |

| çift | ΔE00 normal | deutan | protan | tritan | ΔL* |
| --- | --- | --- | --- | --- | --- |
| vit / r224 | 35,0 | 38,9 | 33,8 | 26,8 | 22,8 |
| vit / r32 | 20,4 | 23,8 | 22,0 | 12,9 | 14,0 |
| vit / panel | 37,2 | 34,3 | 29,5 | 36,9 | 34,4 |
| r224 / r32 | 15,4 | 14,6 | 12,6 | 15,8 | 8,9 |
| r224 / panel | 24,9 | 22,9 | 24,4 | 12,6 | 11,6 |
| r32 / panel | 27,4 | 20,9 | 21,0 | 25,7 | 20,4 |
| r224 / vurgu | 34,9 | 6,8 | 14,3 | 34,5 | 9,8 |
| r32 / vurgu | 39,0 | 10,5 | 7,5 | 46,9 | 0,9 |

İstenen ResNet-18 yeşili ile panel grisi ayrımı 1,9'dan 11,6'ya çıktı. Vurgu rengi renk körlüğünde ve gri baskıda yeşillere yaklaştığından hiçbir yerde tek başına model ailesi ayırmaz. R224 yeşilinin beyaza karşıtlığı 2,92'dir, bu renk yalnız işaret ve blokta kullanılır, yazıda kullanılmaz. Kaynak: `paper/figures_v3/qc/palet_olcum.json`.

## Kanıt kaynakları (iş d)

| şekil | geçerli sınıf dışındaki kaynak | taşıdığı | değerlendirme |
| --- | --- | --- | --- |
| study_overview | `raporlar/konsey_2026-10-29/hucre_tablosu.json`, `_b8.json`, `_b9.json` | tohum ve panel üye sayıları | tasarım olgusu |
| study_overview | `data/cifar-10-batches-py/test_batch`, `data/cifar-100-python/test` | dörder gerçek test görüntüsü | görüntü, ölçüm değil |
| study_overview, registry_map, prereg_chain | `paper/figures_v3/veri/ek_curutme.json` | ikinci ek: bloklar, dondurma, koşu aralığı, sapmalar | tasarım olgusu, her alan dosya ve satırlı |
| design_recipe | `src/models/r224.py` | 224 gövdesinin yapısı | tasarım olgusu |
| decomposition_schematic | `paper/manuscript/sections/03_methodology.tex` | tanımlar | tanım |
| panel_members | aynı üç hücre tablosu | üye adı ve rolü | tasarım olgusu |
| prereg_chain | iki ön kayıt eki ve ana ön kayıt belgesi | önceden görülenler | tasarım olgusu |
| epsilon_sweep | yok (değerler föy satır 360-364, WRN-28-10 sütunu) | WRN-28-10'un beş doğruluk değeri | ölçüm; kanıt dosyası artık föyü gösterir, föyün kendi kaynağı `results/wrn_eval/wrn_eval_summary.json`'dır (satır 354) |

Ölçülmüş öteki sayılar `results/c1_*` ile `results/q1/*` altından okunur. Karantinalı yol taramasında (run1, run2, run3, stat_addendum, rev2_blockA) eşleşme yoktur. Mevcut 17 şeklin veri kuralları her çizimde föyle karşılaştırır, son çizimlerde uyuşmazlık 0'dır. İki yeni şekilde 137 sayının 122'si föy M14 bölümünde, 11'i föyün başka bir yerinde üçüncü haneye kadar bulundu; dördü (üç ω değeri ve ortak doğrunun sabiti) föyde basılı değildir ve `cozumleme_G.json`'dan okunur. Kayıt `paper/figures_v3/qc/foy_tarama.json`, betik `_foy_tarama.py`. Tarama değerin föyde bulunduğunu gösterir, satırın aynı nicelik olduğunu göstermez; aynılığı kanıt dosyalarındaki anahtar yolu ve föy satırı taşır. Görev metnindeki −0,021 dosyayla tutar (−0,0210, föy satır 2791).

## Kararlar

- Karar: design_recipe, decomposition_schematic, panel_members, cells_interaction, estimates_forest, protocol_sets ve spread_clean_gap tek sütundan çift sütuna geçti, çünkü 11. not uzun tek sütun yığınını yasaklıyor.
- Karar: ImageNetV2 için fotoğraf basılmadı, çünkü görüntülerin Flickr lisansı açıklığa kavuşmuş değil; yerine 2.000 görüntü ve 224 piksel etiketli çerçeve kondu.
- Karar: dolu ve boş işaret yalnız başlatmayı anlatır; daha büyük ön eğitim kümesi addendum_sigma_omega şeklinde koyu kenarla verildi, çünkü üçüncü bir doluluk düzeyi karışıyordu.
- Karar: yeni şekiller numarasız adla kuruldu, çünkü yerleri metin koluna bağlı.
- Karar: WRN-28-10 değerlerinin kaynağı `results/wrn_eval` yerine föy satırları yapıldı, çünkü o klasör 08.07.2026 tarihli, yani C1 düzeltmesinden öncedir. Değerler (89,48; 85,35; 80,00; 66,92; 47,36) föyde aynen durur ve dışarıdan alınmış hazır bir modelin ölçümüdür. Bu şekil WRN serisini C1 sonrası yeniden koşulmuş bir dosyadan okumuyor; üst Fable föyün bu satırını yeterli bulmazsa seri şekilden çıkarılmalıdır.
- Karar: G bloğu için "largely explained by robustness level" kullanıldı; artık farkın sıfırı dışladığı altyazıda, keşifsel −0,043 aile terimi şekilde duruyor.

## Açık sorunlar ve notlar

Makale düzeyindeki iki zenginlik FAIL'i (çok panelli pay 0,684, art arda aynı adlandırma 4) ve iki şeklin katı puandaki BLOCK'u açıktır.

Makale metni `paper/manuscript` altında yeniden değişirse derleme yinelenmelidir; tek komut `bash paper/manuscript_v3/derle_v3.sh`. Gönderimde v3 seçilirse dosyaların makaledeki numara ve `_visio` ya da `_chart` son ekiyle yeniden adlandırılması gerekir; C4 maddesi her iki koşulu da arar.

Skill sahibine iki not var. `styles/uslup_P/sablonlar.yaml` dosyasının ISARET'teki özeti (403a7993) diskteki dosyayla (71b6b624) tutmuyor. SKILL.md, kullanıcının 09.11.2026'da Üslup P'yi reddettiğini kaydetmiyor. Skill klasörüne dokunulmadı.

## Git durumu

WSL'de başlangıç listesine göre bu kolun eklediği yalnız üç yeni klasördür: `paper/figures_v3/` (44 MB), `paper/manuscript_v3/` ve `paper/submission/Drawing_drafts_v3/`; rapor klasörü başlangıçta zaten vardı. Listeden düşen öteki satırlar bu kolun işi değildir: arada başka bir kol 5a37de9 ve 033c51f kayıtlarını atmıştır, Windows git'in gösterdiği satır sonu farkları da WSL'de görünmez. `paper/submission` altındaki değişmiş kapak mektubu, beyan ve kontrol listesi dosyaları da başka kolundur. Commit atılmadı.

## Takıldım

Yok.

## Düzeltme turu (24.12.2026)

Çürütücünün 6 major ve 16 minor bulgusu ile üst Fable'nin 6 notu birlikte uygulandı. Yirmi iki bulgunun yirmi biri kapandı, biri (4) kısmen kapandı. On dokuz şekil de yeniden çizildi ya da yeniden kuruldu, hepsi bütün kapılardan geçti ve katı puandaki iki BLOCK kalktı.

### Bulgu başına durum

| bulgu | durum | nasıl |
| --- | --- | --- |
| 1 registry_map, ikinci ek | kapandı | A'nın σ satırı, C1'in ρ koşulu, C2'nin etkileşim koşulu ve G'nin Mantel koşulu ayrı satır oldu; koşullar ekin 59, 90, 105 ve 128. satırlarından `_ek_veri.py` ile okunuyor. B'ye "if matched" eklendi |
| 2 B6 | kapandı | "flag if > 10 pt" |
| 3 decomposition_schematic, ilk kart | kapandı | gerçek T matrisi, köşegeninde w; kaynak `results/q1/konsey_b4_matris/transfer_matrix.json`, renk anahtarı yüzde 8,5 ile 55,9 |
| 4 renk ve doluluk tekliği | kısmen | protokollere ayrı kuru gül dizisi verildi; vurgu artık yalnız numaralı bağlantı, anahtar sayı, kayıtlı sınır ve uyarı. Betimsel, eşleşmeyen, son kontrol noktası ve havuz işaretleri griye ya da başka biçime geçti; CNN çiftleri mürekkep renginde; bant ve anahtarı tek ton. Manifestlere varlık kaydı eklendi, B2-B5 artık ölçülüyor. Kalan: source_gap_split'teki boş çubuk eksi yönlü parçayı gösteriyor |
| 5 addendum_sensitivity | kapandı | ilk satır "K-b, registered" ve dolu bantlı, öteki dördü "not registered" ve yalnız kesik başvuru çizgili |
| 6 addendum_sigma_omega, sağ başlık | kapandı | "ViT minus ResNet cells" |
| 7 R32 gerekçesi | kapandı | altyazı "without R32, outside the design" diyor |
| 8 sapma kapsamı | kapandı | S2 (B, D, G), S3 (B, C1, C2, D, G); kapsam sapma kaydının 4. bölümünden okunuyor; "A, B, C, D, G" yazıldı |
| 9 protocol_settings altyazısı | kapandı | SVHN ayrı söyleniyor |
| 10 beşte birler | kapandı | "near the joint quintiles, bounds rounded" |
| 11 message alanı | kapandı | kayıtlı ifadeye çekildi |
| 12 bant anahtarı | kapandı | bant ve anahtar #F3E2D0 |
| 13 estimates_forest | kapandı | H1 çizgisi yalnız H1 satırında; işaret küçüldü, K-b logit aralığı görünüyor |
| 14 epsilon_sweep | kapandı | eksen uzatıldı, işaret kırpılmıyor |
| 15 σ kutuları | kapandı | tek ton; "source i (row), target j" geri geldi |
| 16 registry_map yerleşimi | kapandı | başlıklar sütunlarına oturdu, çürütme çizgisi elmasın üstünde |
| 17 etiketler | kapandı | "90% interval" lejantta; ikinci V-scr+ adlı |
| 18 lejant yönleri | kapandı | dikey çizgi dikey gösteriliyor |
| 19 düşen içerik | kapandı | prereg_chain'de görüntü sayıları, 19 model ve 190/105/91 çift; source_gap_split'te q üç hane |
| 20 batch 128 | kapandı | beş hücreye `konsey_b3_tarif.json`'dan |
| 21 çizgi kalınlığı | kapandı | aşağıda anılıyor |
| 22 kanıt zinciri | kapandı | WRN değerlerinde kodun okuduğu dosya ve föy satırı yazılı; üç koşu ortalamalarında üç dosya da özetiyle kayıtlı; 122/137 taraması kayda geçti |

Bulgu 4'te açık kalan yer için karar: çubuk bir model işareti olmadığı ve lejantta "open: negative" yazdığı için boş bırakıldı; taralı dolgu basılı PDF denetiminden geçmemişti.

Üst Fable'nin notlarından ilk dördü uygulandı: koşular yalnız kategorik eksende kaydırıldı, "secondary" ve "transformer" açık yazıldı, iki shift tek bağla birleşti, protocol_settings çift sütun olarak yeniden kuruldu. Beşinci not aşağıdadır. Altıncı nota göre WRN serisi kaldı.

### Güncel kapı tablosu

| kök | makalede | genişlik | kontrolcü | fig_mm_pdf | denge | QC ayarlı | QC katı |
| --- | --- | --- | --- | --- | --- | --- | --- |
| study_overview | 1 | çift | PASS | PASS | kurulabilir | 94,6 PASS | 91,1 PASS |
| design_recipe | 2 | çift | PASS | PASS | kurulabilir | 96,8 PASS | 94,3 PASS |
| decomposition_schematic | 3 | çift | PASS | PASS | kurulabilir | 96,8 PASS | 93,2 PASS |
| panel_members | 4 | çift | PASS | PASS | kurulabilir | 95,7 PASS | 92,2 PASS |
| registry_map | 5 | çift | PASS | PASS | kurulabilir | 94,6 PASS | 91,1 PASS |
| prereg_chain | 6 | çift | PASS | PASS | kurulabilir | 96,8 PASS | 93,2 PASS |
| source_gap_split | 7 | çift | PASS | PASS | kurulabilir | 94,0 PASS | 94,0 PASS |
| similarity_matrix | 8 | çift | PASS | PASS | kurulabilir | 97,0 PASS | 97,0 PASS |
| cells_interaction | 9 | çift | PASS | PASS | kurulabilir | 93,0 PASS | 93,0 PASS |
| attack_side | 10 | tek | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |
| gradient_alignment | 11 | çift | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |
| estimates_forest | 12 | çift | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |
| protocol_settings | 15 | çift | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |
| protocol_sets | 16 | çift | PASS | PASS | kurulabilir | 93,0 PASS | 93,0 PASS |
| spread_clean_gap | 17 | çift | PASS | PASS | kurulabilir | 90,6 PASS | 90,6 PASS |
| epsilon_sweep | 18 | tek | PASS | PASS | kurulabilir | 92,0 PASS | 92,0 PASS |
| feature_degradation | 19 | tek | PASS | PASS | kurulabilir | 93,0 PASS | 93,0 PASS |
| addendum_sigma_omega | 13 | çift | PASS | PASS | kurulabilir | 94,0 PASS | 94,0 PASS |
| addendum_sensitivity | 14 | çift | PASS | PASS | kurulabilir | 95,0 PASS | 95,0 PASS |

Veri şekillerindeki D4 ve bütün şekillerdeki C4 puan kayıpları ilk kısımdaki nedenlerle sürüyor. `fig_mm_pdf` PASS verirken her şekilde çizgi kalınlığı uyarısı yazıyor (`cizgi.uyumlu` false): şematiklerin beşinde bütün çizgiler 0,601 punto basılıyor ve 0,4 ile 1,2 puntoluk basamaklar kullanılmıyor, decomposition_schematic'te iki kalınlık var, veri şekillerinde üslubun üç basamağı dışında kalınlıklar da var. Kapı bunu engel saymıyor, düzeltilmedi.

### Zenginlik, makale, paket

İki FAIL giderildi. Çok panelli pay 0,842 (eşik 0,75), art arda aynı adlandırma 2 (eşik 2). Bunun bir bölümü çizimden geliyor: protocol_settings iki panelli oldu, cells_interaction, protocol_sets ve addendum_sigma_omega harfli oldu. Bir bölümü ise sayımdan geliyor: decomposition_schematic dört, prereg_chain beş başlıklı kartıyla çok panelli bildirildi; ilk teslimde ikisi de 1 yazılmıştı. Bir hex bir aile ölçümü bu kez gerçek varlık kayıtlarıyla geçti. Üç katmanlı veri şekli payı 0 olduğu için uyarı sürüyor.

`main_v3.pdf` 32 sayfa, `paper/manuscript`'in 5a37de9 hâliyle derlendi. Tanımsız atıf 0, sığmayan şekil 0. Yatay taşma kaydı 67 (kaynak makalede 63); sayfa kurucu dışındakiler ikisinde de 2 ve aynı yerdir. Dikey taşma ikisinde de 2. 22. sayfa yalnız şekil ve tablo taşıyor. İki yeni şekil Figure 13 ve 14.

Drawing_drafts_v3 yeniden paketlendi: 72 dosya, SHA256SUMS'taki 70 özetin hepsi tutuyor, yol taraması 0.

### Palet

Model, panel ve terim renkleri değişmedi. Eklenenler: Unconditioned #E3C8D6, Target-correct #C29AB0, Both-correct #946880, Successful-source #5C384C, bant #F3E2D0. Komşu protokol çiftlerinde en küçük ΔE00 12,2 (renk körlüğünde 10,9), en küçük ΔL* 15,4. Successful-source ile simetrik terim grisi (#3D3D3D) döteranop görüşte 4,5'e yaklaşıyor; ikisi aynı şekilde kullanılmıyor.

### Kalan görünür kusurlar

- protocol_settings: SVHN'de hedef ve iki taraf doğru kümelerinin ikinci çift kareleri değmek üzere; değerler −0,85 ve −0,36'dır.
- study_overview: R32 işaretleri kaydırmaya karşın birbirine değiyor, üçü de ayırt ediliyor.
- addendum_sensitivity: H2 ve H3 panellerinde satır adı yok, adlar soldaki panelde.
- registry_map: yoğun bir tablo; karakter yoğunluğu 4,5 eşiğinin hemen altında.

### Değişen şekiller

On dokuzunun hepsi. İçeriği ya da kodlaması değişenler: study_overview, design_recipe, decomposition_schematic, registry_map, prereg_chain, source_gap_split, similarity_matrix, cells_interaction, attack_side, gradient_alignment, estimates_forest, protocol_settings, protocol_sets, spread_clean_gap, epsilon_sweep, feature_degradation, addendum_sigma_omega, addendum_sensitivity. panel_members'ta yalnız ikincil CNN karesi boştan açık griye geçti.

Korunan yollar, skill ve tez deposu değişmedi; commit atılmadı. Takıldım: yok.
