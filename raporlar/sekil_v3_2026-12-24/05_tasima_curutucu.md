# Şekil taşıması çürütücü raporu (24.12.2026)

Bu dosya, yeni şekil takımının (`paper/figures_v3`) asıl makaleye ve Türkçe aynaya taşınmasını okuyan bağımsız çürütücünün (opus-curutucu, salt okur, tek okuma) raporunu taşır. Çürütücü dosya değiştirmemiş, raporu son mesajında döndürmüş, kaydı kolun yöneticisi yapmıştır. Satır numaraları çürütücünün okuduğu andaki (düzeltme turundan önceki) dosyalara aittir. EN yolları `paper/manuscript/sections/`, TR yolları `paper/manuscript_tr/sections/` altındadır.

## 1. Hüküm

Hüküm "düzeltilmeli" olmuştur. Çürütücü yanlış sayı, kırık yol, numara kayması ya da korunan yola dokunma bulmamıştır; bir major ve altı minor altyazı bulgusu yazmıştır.

| No | Şiddet | Yer | Bulgu | Önerilen düzeltme |
|---|---|---|---|---|
| 1 | major | `03_methodology.tex:321` (Şekil 6 altyazısı), TR `03_yontem.tex:316` | "every freeze precedes its own runs": aynı bölümün 308. satırı ikinci ek için yalnız "before any of its full runs" der, dondurmadan önce kısa deneme koşularını ve A ile G bloklarının kör olmadığını yazar. Kayıtsız cümle eski altyazıda yoktu, taşımayla gelmiştir. | "every freeze precedes its own full runs; smoke runs and a pipeline test preceded the third" |
| 2 | minor | `04_experiments.tex:209, 492` (Şekil 8 ve 11), TR `04_deneyler.tex:210, 494` | "for every model pair", "Each point is a model pair": eski altyazılardaki "matrices registered in October" kaydı düşmüş; makalede artık 28 modelli bir matris de var, şekiller 20 modeli ve 190 çifti gösteriyor. | kayıt geri konsun |
| 3 | minor | `04_experiments.tex:200` (Şekil 7), TR `:201` | "Bar length gives the symmetric part and the directional part" "Singh, small" satırında tutmuyor; açık renkli negatif yönlü parça simetrik parçanın ucunun üstüne çizilmiş. | altyazı bu çizimi söylesin |
| 4 | minor | `04_experiments.tex:593` (Şekil 13), TR `:595` | Şekilde basılı "exploratory family term: −0.043" altyazıda ve gövdede açıklanmıyor; gövdedeki öteki −0.043 başka bir nicelik. Sayı föyle tutuyor (M14.5 keşifsel ek tanı). | altyazıya açıklayıcı ibare |
| 5 | minor | TR `07_ek.tex:88` (Şekil 19) | Standart sapma yalnız kosinüs paneline bağlanmış gibi; EN "the last two panels show SD" der. | "son iki panelde değerler standart sapmalarıyla" |
| 6 | minor | `03_methodology.tex:209` (Şekil 4), TR `03_yontem.tex:204` | ImageNetV2 kartındaki "Mo, unpaired, ViT-B" kutusu altyazıda anılmıyor (eski altyazıda vardı). | "and the unpaired ViT-B of Mo et al." |
| 7 | minor | yorum satırları (EN ve TR) | Şekil 5, 6 ve 1'in kaynak yorumları altyazının bugünkü hâliyle tutmuyor (PDF'e etkisi yok). | üç yorum güncellensin |

## 2. Şekil başına durum

19 şeklin hepsinde yol `../figures_v3/` altındadır ve dosya vardır; ortam türü, genişlik ve etiket iki dilde aynıdır.

| No | Etiket | Altyazı şekille | Açılan sayılar |
|---|---|---|---|
| 1 | study_overview | tutuyor | tutuyor (20/15/14 model, 0.936, tarihler) |
| 2 | design_recipe | tutuyor | altyazıda sonuç sayısı yok |
| 3 | decomposition_schematic | tutuyor | tutuyor (0.936; yedi kutu) |
| 4 | panel_members | eksik, bulgu 6 | altyazıda sonuç sayısı yok |
| 5 | registry_map | tutuyor | tutuyor (tarihler) |
| 6 | prereg_chain | panel adları tutuyor, cümle bulgu 1 | tutuyor (föy 2580, 2592) |
| 7 | source_gap_split | bulgu 3 | tutuyor (q değerleri, 0.0999) |
| 8 | similarity_matrix | bulgu 2 | 20/15/14 tutuyor; renk sınırları açılmadı |
| 9 | cells_interaction | tutuyor | tutuyor (−0.364, +0.260) |
| 10 | attack_side | tutuyor | tutuyor (12 kaynak, TGR 0/5) |
| 11 | gradient_alignment | bulgu 2 | tutuyor (altı r, p tabanı) |
| 12 | estimates_forest | tutuyor | H1-H3, K-b CIFAR-10 ve ImageNetV2 satırları tutuyor |
| 13 | addendum_sigma_omega | tutuyor, −0.043 için bulgu 4 | tutuyor (15 model, −0.021 [−0.035, −0.011], altı çift) |
| 14 | addendum_sensitivity | tutuyor | tutuyor (15 kestirim, beş ρ satırı ve tohumları) |
| 15 | protocol_settings | tutuyor | tutuyor (15.01, 13.83, 4.14/3.26, 10.92) |
| 16 | protocol_sets | tutuyor | tutuyor (N değerleri, 13.57, 4.36, 8.27, 19.37) |
| 17 | spread_clean_gap | tutuyor | tutuyor (60 çift) |
| 18 | epsilon_sweep | tutuyor | 0.08 föyde açılmadı; eski altyazıdan değişmeden taşınmış |
| 19 | feature_degradation | tutuyor, TR için bulgu 5 | tutuyor (±0.05, 12/12 katman) |

## 3. Doğrulananlar

İki `main.aux` dosyasında şekiller 1-19 aynı sıradadır ve `../figures/` yolu kalmamıştır. EN PDF 21:38:27'de, TR PDF 21:38:45'te derlenmiştir; en yeni şekil PDF'i 21:35:46 tarihlidir, yani PDF'ler şekillerden sonra derlenmiştir. Şekil ortamları dışında yalnız bildirilen atıf cümleleri ve teşekkür paragrafı değişmiş, silinmiş `% FOY:` ya da `% KAYNAK:` yorumu çıkmamıştır. Tablo atfı tablodan öncedir; `sec:addendum_blocks`, `tab:addendum_blocks` ve `tab:addendum_sensitivity` iki dilde yerindedir. Gövdedeki "step 2", "left panel", "top panel" atıfları ve TR karşılıkları şekillerle tutmaktadır. G için yalnız "largely explained by the robustness level" kullanılmış, sıfırı dışlayan aralık ve keşifsel örtüşme yanında verilmiştir; B destek sayılmamış, aile yorumu yapılmamıştır. TR altyazılar en çok dört cümledir; uzun tire, birinci kişi ve "ilk kez" iddiası yoktur. Teşekkür cümlesi ve beyanların 8. maddesi artık yayımlanmamış kayıtları "released" diye anmamaktadır; `declarations.txt` içinde başka değişiklik yoktur. `check_pdf_render.py` içinde yalnız üst sınır (30'dan 32'ye) ve gerekçe yorumu, `test_pdf_render.sh` içinde yalnız kopyalanan şekil klasörü değişmiştir. Günlüklerde tanımsız atıf yoktur; paragraf taşması yalnız EN `main.tex:146` satırındaki bilinen 9,27 pt'dir. EN 32, TR 33 sayfadır; kapı TR sayfa sayısını denetlememektedir. Korunan yollarda izlenen dosya değişikliği yoktur. Başlık değişmemiş, "submitted to ATEEC 2026" ve "ikinci bir sürücü ekler" yerindedir. `scripts/kapilar.sh` çürütücünün koşusunda on kapıdan geçmiştir (render 32 sayfa).

## 4. Bakılamayanlar

Derlenmiş PDF sayfaları görüntü olarak incelenmemiş, gömülü şekillerin güncelliği zaman damgasından çıkarılmıştır. `scripts/test_pdf_render.sh` latexmk çağırdığı için koşulmamış, yalnız farkı okunmuştur. Şekil 5'teki eşikler ön kayıt metniyle, Şekil 6'daki blok sayıları ve Şekil 12'nin CIFAR-100 ile logit satırları föyle tek tek karşılaştırılmamıştır. Kontrol listesindeki "19 figures passed the printed-PDF check" cümlesi şekil kolunun raporuna dayanılarak kabul edilmiştir.
