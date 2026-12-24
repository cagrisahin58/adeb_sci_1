# Yeni şekil takımının asıl makaleye geçişi (24.12.2026)

Kullanıcının 24.12.2026 kararlarıyla ("yeni şekiller asıl makaleye geçsin, başlık kalsın" ve "sayfa sınırını 32'ye çek") `paper/figures_v3` altındaki 19 şekil İngilizce asıl metne (`paper/manuscript`) ve Türkçe aynaya (`paper/manuscript_tr`) kalıcı olarak taşınmıştır. Taşımayı yeni bir yürütücü (makale-yazari) yapmış, bağımsız bir çürütücü tek okumada "düzeltilmeli" demiş, yedi bulgu tek düzeltme turunda kapatılmıştır. İş 35316dc (sayfa sınırı sabiti) ve 7307c50 (taşıma) kayıtlarıyla depoya alınmıştır. Çürütücünün tam raporu `05_tasima_curutucu.md` dosyasındadır.

Bu rapor yürütücünün dönüşünden, çürütücü raporundan ve yöneticinin kendi denetimlerinden derlenmiştir. Düzeltme turunun ayrıntılı dönüşü yöneticiye ulaşmamış, üst oturuma ulaşmıştır; §6'daki kapanışlar bu yüzden kaydedilmiş dosyalarda grep ile ve üst oturumun bildirimiyle doğrulanmıştır.

## 1. Şekil başına durum

Bütün yollar `../figures/` yerine `../figures_v3/` olmuş, dosya adları aynı kalmıştır. "Çift" `figure*` ve `\textwidth`, "tek" `figure` ve `\columnwidth` demektir. Eski şekil takımı `paper/figures` altında değişmeden durmaktadır.

| No | Etiket (fig:) | Dosya | Ortam, eski ve yeni | Altyazının föy satırları | Altyazıda şekle göre düzeltme |
|---|---|---|---|---|---|
| 1 | study_overview | fig1_study_overview | çift, çift | M9.4: 1569; M10.1: 1826, 1827; M13.3: 2580, 2592; M14: 2669 | "(2026)" yerine "October and November 2026" |
| 2 | design_recipe | fig2_design_recipe | tek, çift | altyazıda sayı yok | yok |
| 3 | decomposition_schematic | fig3_decomposition_schematic | tek, çift | altyazıda sayı yok | "T(i, j) is T_ij" eklendi |
| 4 | panel_members | fig4_panel_members | tek, çift | altyazıda sayı yok | düzeltme turunda "the unpaired ViT-B of Mo et al." geri kondu |
| 5 | registry_map | fig5_registry_map | çift, çift | M13.3: 2580, 2592; M14: 2669 | ortak eksen ve birim ifadesi; "belong to the test above"; tarih |
| 6 | prereg_chain | fig6_prereg_chain | çift, çift | M13.3: 2580, 2592; M14: 2669 | tarih; eski "ikinci ek çizilmedi" cümlesi düştü; düzeltme turunda "its own full runs; smoke runs and a pipeline test preceded the third" |
| 7 | source_gap_split | fig7_source_gap_split | çift, çift | M9.5: 1593; M10.2: 1848; M10.4: 1930-1932 | negatif yönlü parçanın simetrik parçanın ucu üstüne açık renkle çizildiği |
| 8 | similarity_matrix | fig8_similarity_matrix | çift, çift | M9.5: 1595; M10.2: 1850 | düzeltme turunda "matrices registered in October" kaydı geri kondu |
| 9 | cells_interaction | fig9_cells_interaction | tek, çift | M9.3: 1526, 1527 | "which lies outside the design" |
| 10 | attack_side | fig10_attack_side | tek, tek | M9.6: 1635-1646 | yalnız matematik yazımı |
| 11 | gradient_alignment | fig11_gradient_alignment | çift, çift | M10.5: 1970-1975 | düzeltme turunda "registered in October" kaydı geri kondu |
| 12 | estimates_forest | fig12_estimates_forest | tek, çift | M9.3: 1526-1528; M9.4: 1551; M9.5: 1588, 1603; M10.2: 1839, 1857; M10.4: 1930-1939 | "descriptive ImageNetV2 rows" |
| 13 | addendum_sigma_omega | addendum_sigma_omega | yeni, çift | M14.5: 2791, 2798; M14.8: 2871, 2876-2881 | kayıtlı ifade tam; ω örtüşmesine "exploratory" etiketi; düzeltme turunda şekildeki keşifsel aile terimi açıklaması |
| 14 | addendum_sensitivity | addendum_sensitivity | yeni, çift | M9.3: 1526-1528; M9.5: 1588; M14.6: 2807-2818; M14.7: 2841, 2845, 2849, 2853, 2857 | panel adı şekildeki gibi |
| 15 | protocol_settings | fig13_protocol_settings | tek, çift | altyazıda sayı yok | SVHN: "drawn as ticks only, no mean" |
| 16 | protocol_sets | fig14_protocol_sets | tek, çift | Tablo III: 53-56, 163 | yok |
| 17 | spread_clean_gap | fig15_spread_clean_gap | tek, çift | 1016, 1030 | "as a short dash" çıktı |
| 18 | epsilon_sweep | fig16_epsilon_sweep | tek, tek | 371, 373 | yalnız matematik yazımı |
| 19 | feature_degradation | fig17_feature_degradation | tek, tek | 1113; 334-345, 350 | "the last two panels show SD"; TR düzeltme turunda eşitlendi |

İki yeni şekil ortamı (`\label{fig:addendum_sigma_omega}`, Şekil 13; `\label{fig:addendum_sensitivity}`, Şekil 14) `04_experiments.tex` içinde ilgili tabloların ardındadır; eski 13-17 numaralı şekiller 15-19 olmuştur. Asıl PDF ile `paper/manuscript_v3/main_v3.pdf` aynı 19 şekli aynı sıra ve numarayla taşımaktadır.

## 2. Gövdede değişen cümleler

Şekil ortamları ve yorumlar dışında yalnız şu satırlar değişmiştir; bütün `% FOY:`, `% KAYNAK:` ve `% YON:` yorumları durmaktadır.

| Dosya:satır | Önce | Sonra |
|---|---|---|
| EN `03_methodology.tex:180` | split-half (Figure 1(e)) | split-half (step 2 of Figure 1) |
| EN `03_methodology.tex:221` | the top card of Figure | the left panel of Figure |
| EN `07_appendix.tex:84` | top card of Figure | top panel of Figure |
| TR `03_yontem.tex:175` | (Şekil 1(e)) | (Şekil 1, 2. adım) |
| TR `03_yontem.tex:216` | üst kartında | sol panelinde |
| TR `07_ek.tex:82` | üst kartı | üst paneli |
| EN `04_experiments.tex:599` | (yok) | Figure 13 shows the fit model by model. |
| EN `04_experiments.tex:620` | (yok) | Figure 14 sets their estimates against the registered regions. |
| TR `04_deneyler.tex:601` | (yok) | Modellerin tek tek konumu ve ortak doğru Şekil 13 içinde gösterilmiştir. |
| TR `04_deneyler.tex:622` | (yok) | Bu blokların kestirimleri Şekil 14 içinde kayıtlı bölgelerle birlikte verilmiştir. |

Karar (yürütücü): `tab:addendum_blocks` tablosu ve Şekil 13 alt bölümün ilk paragrafının ardına alınmıştır, çünkü v3 düzeninde bir sayfa yalnız şekil ve tablodan oluşuyor ve PDF dizgi kapısı kalıyordu; kapının koduna dokunulmamıştır. Çürütücü tablo atfının tablodan önce kaldığını ve akışın bozulmadığını doğrulamıştır.

## 3. Teşekkür bölümü ve beyan

| Dosya | Önce | Sonra |
|---|---|---|
| `paper/manuscript/main.tex:188` | scripts released with the paper; against the released artifacts | scripts; against the analysis records |
| `paper/manuscript_tr/main.tex:132` | makaleyle birlikte yayımlanan analiz ve denetim betiklerinin; yayımlanan artefaktlarla | analiz ve denetim betiklerinin; analiz kayıtlarıyla |
| `paper/submission/declarations.txt`, 8. madde | EN ile aynı iki ifade | EN ile aynı düzeltme |

Gerekçe, ikinci ekin kayıtlarının açık depoda olmamasıdır; bu, gönderim malzemeleri çürütücüsünün açık kalan major bulgusunu (`raporlar/curutme_2026-11-08/06_gonderim_malzemeleri.md` §5, 1. bulgu) kapatır. `gonderim_tutarlilik.py` bu cümleyi aramadığı için değişmemiştir.

## 4. Sabit değişiklikleri

| Dosya | Eski | Yeni | Gerekçe |
|---|---|---|---|
| `scripts/check_pdf_render.py:111-112` | sayfa üst sınırı 30 | 32, tarih ve gerekçe yorumuyla | kullanıcı kararı 24.12.2026: yeni şekil takımı ve iki ek şekil asıl makaleye geçti |
| `scripts/test_pdf_render.sh:14-15` | geçici kopyaya `paper/figures` PDF'leri | `paper/figures_v3` PDF'leri | öz-sınama yeni yollarla derlenebilsin |

Sınırı ya da şekil sayısını taşıyan başka kapı bulunmamıştır. `paper/submission/pre_submission_checklist.md` içinde durum satırları güncellenmiştir: 32 sayfa, 19 şekil, `../figures_v3`, çizim taslakları paketi `Drawing_drafts_v3`, K3 notu "sınır 32'ye çekildi, kısaltma kararı açık".

## 5. Derleme ve kapılar

| | EN | TR |
|---|---|---|
| Sayfa, önce | 30 | 31 |
| Sayfa, sonra | 32 | 33 |
| Tanımsız atıf ya da başvuru | 0 | 0 |
| Paragraf ve hizalama taşması | yalnız eski `main.tex:146` (9,27 pt) | 0 |

`scripts/kapilar.sh` düzeltme turundan sonra on kapının hepsinden geçmiştir (öz-sınama, sayılar, iddialar, özet, TR ondalık, bildiri, EN/TR ayna, gönderim, PDF render 32 sayfa, PDF dizgi); üst oturum da ayrıca koşup doğrulamıştır. GPU kullanılmamıştır.

## 6. Çürütücü bulguları ve kapanışları

| No | Şiddet | Bulgu | Kapanış |
|---|---|---|---|
| 1 | major | Şekil 6 altyazısı: "every freeze precedes its own runs" kayıtsız | kapandı: `03_methodology.tex:321` "every freeze precedes its own full runs; smoke runs and a pipeline test preceded the third" (dosyada doğrulandı); TR karşılığı |
| 2 | minor | Şekil 8 ve 11: "registered in October" kaydı düşmüş | kapandı: `04_experiments.tex` içinde iki altyazıda kayıt var (dosyada doğrulandı) |
| 3 | minor | Şekil 7: negatif yönlü parçanın çizimi altyazıda yok | kapandı: `04_experiments.tex:200` "drawn light over the end of the symmetric part, narrows the gap" (dosyada doğrulandı) |
| 4 | minor | Şekil 13: basılı keşifsel aile terimi açıklanmıyor | kapandı (üst oturumun bildirimi; yöneticinin grep denetimi ibareyi aradığı sözcüklerle bulamamıştır, altyazı ayrıca okunmalıdır) |
| 5 | minor | Şekil 19 TR: standart sapma tek panele bağlanmış | kapandı: `07_ek.tex:88` "son iki panelde değerler standart sapmalarıyla verilmektedir" (dosyada doğrulandı) |
| 6 | minor | Şekil 4: "Mo, unpaired, ViT-B" kutusu anılmıyor | kapandı: `03_methodology.tex:209` "unpaired ViT-B of Mo et al." (dosyada doğrulandı) |
| 7 | minor | Üç kaynak yorumu altyazıyla tutmuyor | kapandı (üst oturumun bildirimi; PDF'e etkisi yok) |

Düzeltme turundaki değişiklikler çürütücüye yeniden okutulmamıştır; protokol tek okuma ve tek düzeltme turu öngörmüştür. `paper/manuscript_v3/BENI_OKU.md` eklenmiş, `main_v3.pdf` dosyasının şekillerin son kurulumundan önce derlendiği notunu da taşımaktadır.

## 7. Değişen dosyalar

`paper/manuscript`: `main.tex`, `main.pdf`, `sections/03_methodology.tex`, `04_experiments.tex`, `07_appendix.tex`. `paper/manuscript_tr`: `main.tex`, `main.pdf`, `sections/03_yontem.tex`, `04_deneyler.tex`, `07_ek.tex`. `paper/submission`: `declarations.txt` (8. madde), `pre_submission_checklist.md`. `scripts`: `check_pdf_render.py`, `test_pdf_render.sh`. Yeni: `paper/manuscript_v3/BENI_OKU.md`. Korunan yollarda (`paper/figures`, `figures_v2`, `manuscript_v2`, `bildiri`, ilk iki çizim paketi, `experiments`, föy, ön kayıt belgeleri, `kapilar.sh`, `build_reference_sheet.py`) değişiklik yoktur.

## 8. Açık kalanlar

EN 32 sayfayla render kapısının yeni üst sınırındadır, pay yoktur; kısaltma (K3) kararı açıktır. TR 33 sayfadır ve kapı TR sayfa sayısını denetlememektedir. `paper/manuscript_v3/main_v3.pdf` eski şekilleri taşımaktadır ve `derle_v3.sh` koşulmayacağı için öyle kalacaktır. `scripts/teslim_paketi.sh` ve `scripts/acik_depo_kur.sh` hâlâ `paper/figures` yollarını kullanmaktadır; paketlemeden önce güncellenmeleri gerekir. Şekil kolu taşımadan sonra bir düzeltme turu daha yapmıştır (9fd868c; Şekil 7 altyazısı için "A light negative part" önerisi dahil); asıl makaledeki altyazıların şekillerin en son hâliyle bir kez daha karşılaştırılması yararlı olur. Derlenmiş PDF sayfaları görüntü olarak okunmamıştır.
