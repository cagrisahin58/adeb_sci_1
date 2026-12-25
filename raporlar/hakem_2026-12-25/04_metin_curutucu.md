# Metin kolu çürütücü okuması (25.12.2026)

Bu rapor metin kolunun bağımsız çürütücüsünün (salt okur hakem, tek okuma) son mesajıdır; kol yöneticisi tarafından değiştirilmeden kaydedilmiştir. Okunan hâl: 25.12.2026 öğleden sonraki çalışma ağacı (EN 26, TR 27 sayfa). Bulguların kapanış durumu `03_metin_revizyonu.md` dosyasının çürütücü bölümündedir.

verdict: duzeltilmeli

Sayısal omurga sağlam. Üç terimli ayrışım ham `per_sample_*.npz` kayıtlarından çürütücünün kendi betiğiyle yeniden hesaplanmış; CIFAR-10 ve CIFAR-100'de M17'nin bütün ortalamaları tutmuştur. Derlenen PDF 26 sayfa, 16 şekil, 14 tablo ve 91 kaynak içeriyor. Sorunların hiçbiri hesap hatası değil: beşi major (bir özet cümlesi, bir atıf bağı, bir yumuşatılmış çelişki, iki kesim kaybı), kalanı minor. Kabul için en önemli koşul 1-5 numaralı bulguların düzeltilmesidir.

## Bulgular

Kısaltmalar: 01-07 `paper/manuscript/sections/`, main `paper/manuscript/main.tex`, TR karşılıkları `paper/manuscript_tr/sections/`.

| No | Şiddet | Mercek | Yer | Alıntı | Neden yanlış, kanıt | Önerilen düzeltme |
|---|---|---|---|---|---|---|
| 1 | major | 5, 6 | main:138 | "narrows the contrast more for the ViT ($+0.260$); larger pre-training did not." | Eksiltili cümle "daha büyük ön eğitim farkı ViT'te daha çok daraltmadı" diye okunur. Bu yanlış: büyük ön eğitimli çiftin farkı −0,128 (föy M14.8, V-IN21k eksi R224-SWSL), sıfırdan satırın farkı −0,364. Taban metin "did not extend this" diyordu. TR özeti doğru ("bunu genişletmemektedir"). | "larger pre-training did not extend this". 250 sözcük için iki sözcük "strongly negative on the logit scale" yerine "strongly negative in logits" ile kazanılır. |
| 2 | major | 2, 6 | 03:299 | "The digests ... match the records written at the time, a practice proposed for predictive modeling as a guard against data-dependent decisions~\cite{hofman2023preregistration}" | "a practice" dilbilgisel olarak özet eşleştirmesine bağlanıyor. Hofman ve ark. ön kaydı öneriyor (arXiv 2311.18807). TR 03:294 doğru yazıyor, iki dil ayrışıyor. | "... match the records written at the time. Pre-registration itself has been proposed for predictive modeling as a guard against data-dependent decisions~\cite{...}." |
| 3 | major | 2 | 04:512; TR 04:512 | "it is positive at most depths and reverses at one late stage~\cite{west2026adversarial}" | Çelişki yumuşatılmış. West'te ters dönüş layer4'te, yani sınıflandırıcıdan önceki son evrişim aşamasında (r = −0,804; "deepest convolutional stage"). Makalenin CKA'sı da "penultimate features" üzerinde. Ters sonuç ölçülen katmana en yakın aşamada; metin bunu söylemiyor. | "reverses sharply at the last convolutional stage, the one closest to the features used here". TR: "sınıflandırıcıdan önceki son evrişim aşamasında, yani burada kullanılan özniteliklere en yakın yerde, belirgin biçimde ters yönlüdür". |
| 4 | major | 3, 7 | 01:39; TR 01:39 | "three behavioral readings that such comparisons readily suggest do not hold" | Okumalar adlandırılmıyor. Tabanda adları vardı: "about gradient locality, attention under attack and transformer-specific attacks". Kesimde düştü, kesim tablosunda yok. | Aynı ibareyi "readings" sözcüğünden sonra geri koyun. TR: "gradyan lokalitesi, saldırı altındaki dikkat ve dönüştürücüye özgü saldırılar hakkındaki üç davranışsal okuma". |
| 5 | major | 3 | 03:201; TR 03:196 | "through one preprocessing pipeline (...) and with all 1{,}000 logits" | Tabandaki "normalization stays as each RobustBench model applies it" cümleciği düşmüş, metnin başka yerinde yok. `ONKAYIT_SAPMALAR.md` 64 bunun yöntem bölümüne yazılacağını taahhüt ediyor; Singh ViT-S'te model içi normalizasyon var, Singh ViT-B'de yok. Kesim tablosunda (G6) kayıtlı değil. | "..., with normalization left as each RobustBench model applies it". |
| 6 | minor | 1, 5 | 06:12; TR 06:12 | "the ViT is less similar to the panel than the ResNet, and a registered analysis finds this dissimilarity largely explained" | "this dissimilarity" H1'in iki hücresine gider. IV-I ise G'nin H1'in düzeltilmiş hâli olmadığını söylüyor. Ortak eğimle (−2,073) H1 hücrelerinde beklenen fark yaklaşık −0,267, kalan yaklaşık −0,097'dir (çürütücünün hesabı; föyde yok). | "a registered analysis over all our 224-pixel models finds the ViT-ResNet dissimilarity largely explained by the robustness level". |
| 7 | minor | 5 | 04:110; TR 04:110 | "On this panel, then, ViT-Tiny's weak-source appearance ... is carried by its dissimilarity" | Tabandaki "on CIFAR-10 at $\eps = 8/255$, on the log scale and under the target-correct protocol" kaydı düştü. Plan §5 bu kaydı yönlü sonucun her cümlesinde istiyor. | "On this panel and at $\eps = 8/255$, then, ...". |
| 8 | minor | 3 | 04:192; TR 04:193 | "so the architecture effects of the two rows have opposite signs" | Yalnız log ölçeğinde doğru; logitte ikisi de negatif (−0,061 ve −0,112, Tablo 13). Tabandaki "differ in sign only on the log scale" sınırlaması kayboldu. | "have opposite signs on the log scale only". |
| 9 | minor | 4, 6 | 03:313 | "some registered analyses were computed only after the results" | TR 03:308 "İlk iki kaydın" diye sınırlıyor, EN sınırlamıyor; ikinci eki de kapsıyor gibi okunuyor. | "some analyses of the first two registrations". |
| 10 | minor | 4 | 03:313; TR 03:308 | "Others were not computed: ..." | S8-6'nın potansiyel payı hiçbir yerde yok ve anılmıyor. S9-4 "aynı nicelikler"i istiyor, ama `ayrisim.json` CIFAR-100'de yalnız q, G ve K-b taşıyor; K-c'nin her ikisi doğru değeri hesaplanmamış. | "the both-correct analysis of CIFAR-100, in two variants and without K-c" ve madde 4'teki S8-6 cümlesi. |
| 11 | minor | 4 | 03:299; TR 03:294 | "The first addendum has none; its exploratory S10-3 ... was specified at that point." | "that point" ekin dondurulması gibi de okunur. Belirtim sonuçlardan sonradır (`ONKAYIT_SAPMALAR.md` 85); 03:313 S10-3'ü kayıtlı sayıyor. | "S10-3, registered in one sentence, was specified in full only after the results were seen". |
| 12 | minor | 3 | 03:306; TR 03:301 | "the exploratory analyses of 7 November" | Tabandaki "both-correct, scale and error-component analyses ... reported in Sections" açıklaması düştü; okur hangi analizler olduğunu bilemez. | "the exploratory protocol and scale analyses of 7 November (Section~\ref{subsec:scale})". |
| 13 | minor | 7 | 07:84, 146; 04:192, 201, 289; 05:62 | "(Table~\ref{tab:attack_side})" | Tablo 11 Ek A metninde, Tablo 12 Ek D metninde tanıtılmıyor. Tablo 11, 13 ve 14 gövdede ek adı olmadan anılıyor. | Ek A'ya "Table 11 gives the attack-side test of Section IV-E.", Ek D'ye "Table 12 lists the pool of Section IV-B." ekleyin; gövdede "Appendix X, Table Y" yazın. |
| 14 | minor | 7 | 03:219, 268, 313; 04:70 | "(Figure~\ref{fig:protocol_sets})" | PDF'te Şekil 13, Şekil 5'ten önce; Tablo 8, 6 ve 12, Tablo 3'ten önce anılıyor. | 03:219'da "Section IV-J" deyin, 03:268'de tablo yerine Bölüm IV-I'ye gönderin. |
| 15 | minor | 3 | 04:571; TR 04:571 | "The CIFAR-100 and $L_2$ settings show the same sign and a comparable spread" | L2 yayılımı 10,92, CIFAR-10'unki 15,01; Ek C "fell to 10.92" diyor. | "show the same sign, with spreads of 13.83 and 10.92 points". |
| 16 | minor | 3, 7 | 07:57-58; TR 07:55-56 | "Alignment (absolute)", "Alignment (signed)" | Satırların metin karşılığı düştü (tabanda ViT'nin yüksek mutlak hizalanması, p = 0,0009). Ne hizalanması olduğu yazmıyor; IV-G'deki modeller arası kosinüsle karışır. | Altyazıya "alignment: cosine between gradients of different images within one model" ya da iki satırı çıkarın. |
| 17 | minor | 8 | 03:35; TR 03:30 | "(a) Trained models: one mark per run" | Şekil 1(a) ikinci ekin altı koşusunu ve SVHN çiftlerini göstermiyor; (d) ise ikinci eki sayıyor. | "(a) Trained models of the pair and the two-by-two design". |
| 18 | minor | 7 | 04:451; 03:299, 306; 07:140 | "An internal review of the results above listed the objections" | Süreç anlatımı dört yerde. 03'teki ikisi "görülmüş veri" beyanı için gerekli, 04:451 ve 07:140 değil. | 04:451: "The eight blocks of the second addendum test the objections most likely to overturn the reading above". 07:140: "after the results had been seen". |
| 19 | minor | 7 | 02:37-38; TR 02:35-36 | "Three measures come close to the terms used here." | Boş satır yok; saldırı kaynaklı zayıflık paragrafı ile ölçü paragrafı tek blokta birleşiyor. | Araya paragraf sonu koyun. |
| 20 | minor | 5 | 05:21; TR 05:20 | "$-0.021$ (90\% interval $[-0.035, -0.011]$)" | Aralık türü yazılı değil; öteki %90 aralıklar koşular üzerinden. | "(90\% image-bootstrap interval ...)". |
| 21 | minor | 3 | 04:197, 512, 548 | "(S3)"; "Block B was meant to remove" | Kayıtlı ikincil sonuçlar metinde yok: S3 etkileşimi −0,096 [−0,151; −0,041]; B'nin ikincilleri +0,056 ve +0,042; PGD özniteliklerinde CKA +0,232 (p = 0,0043). Hepsi föyde. | S3'e etkileşimi ekleyin; ötekiler için Tablo 8 notuna tek cümle. |
| 22 | minor | 2 | 02:38; TR 02:36 | "from 2017 to October 2026" | Makale Aralık 2026 tarihli West'i anıyor; tarama tarihi eskimiş görünür. | Taramayı güncelleyin ya da "a systematic search up to October 2026" deyin. |
| 23 | minor | 3 | 04:289; TR 04:290 | "TGR was never selected ... and transfers worse than PGD-10" | III-B'deki "its results speak for this adaptation only" kaydı düştü; sınır yalnız V-D'de. | "Our TGR adaptation was never selected". |
| 24 | minor | 9 | `highlights.txt` 43-55 | "Source notes (internal; not part of the portal text)" | İç notlar yükleme dosyasının içinde. "24.12.2026 version, with M14 and M15" ibaresi M17'yi anmıyor. | Notları ayrı dosyaya alın, sürümü güncelleyin. |

## D1-D13

| Kalem | Hüküm |
|---|---|
| D1 | Doğru, EN ve TR. Çürütücünün hesabı 0,8118 ve 0,7254 verdi; açık 0,3893'ten 0,7355'e çıkıyor, panel kayması 0,2130. Keşifsel etiketi var, "growth is directional" kalmadı. Föyde M17'den önce yalnız 2919, 2920, 2924 ve 2925 değişmiş. |
| D2 | Adlandırma her yerde doğru, kayıtlı hüküm ifadesi duruyor. 06:12'de hüküm H1 karşıtlığına bağlanıyor (bulgu 6). |
| D3 | Doğru. Eşik G'de; 1,364, 0,682 ve 0,547'nin ortalaması 0,864; dipnot ile şekil tutuyor. |
| D4 | Doğru. |
| D5 | Doğru; öngörü olarak yazılmış, −0,59 ve −36,80 föy 649'la aynı. |
| D6 | Doğru; 0,877 WideResNet'e, 1,58 temiz ViT-Tiny'ye bağlı (föy 868-869). |
| D7 | Doğru; liste iki ön kaydın §1'iyle karşılaştırıldı, eksik yok. |
| D8 | Doğru. |
| D9 | Uygulanmış; cümle çıkarılmış. |
| D10 | Doğru; 50 epok, 10 epok ısınma ve 2.000 görüntü günlükte, çevirmenin kapalı olduğu E7 belgesinde. |
| D11 | Uygulanmış; "weak source" tanımlı, H2 için 0,0415 görünür, Liu satırı tek. |
| D12 | Uygulanmış; kapsam cümlesi ve "Different" yanıtı yerinde. Özetin ön eğitim cümlesi bozuk (bulgu 1). |
| D13 | Uygulanmış; sayılar PDF ile tutuyor. |

## K1-K4

| Kalem | Hüküm |
|---|---|
| K1 | Altı cümle de rapordaki önerilerle aynı, iki dilde. |
| K2 | Dört yöntem kaynağının künyesi doğru. |
| K3 | On iki kaynağın cümlesi içerikçe tutuyor. Hofman'ın EN bağı yanlış (bulgu 2), West yumuşatılmış (bulgu 3). |
| K4 | 91 girdi, 91 anahtar, iki yönde fark yok. `wu2020skip` ve `xie2020intriguing` cümleleri de kalkmış; ikisine gerek kalmamış. |

## On üç yeni kaynak

| Kaynak | Hüküm | Neye bakıldı |
|---|---|---|
| hwang2024similarity | tutuyor | arXiv tam metninde arama (2,73; 3,27; 3,44), scite künyesi |
| maho2023choose | tutuyor | arXiv tam metninde arama, scite künyesi |
| west2026adversarial | kısmen; ters dönüşün yeri yumuşatılmış | arXiv metni, §4.1 ve §5.1 |
| klause2025exploring | tutuyor | arXiv metni, §4.5.1: "does not appear to be a single attack that has a consistent correlation across all models" |
| wang2024revisiting | tutuyor | arXiv metni, Tablo 2: 54,7'den 56,1'e |
| li2023efficacy | tutuyor | arXiv metni |
| bartoldson2024adversarial | çalışma tanımı tutuyor | arXiv sayfası; güncel birincilik doğrulanamadı |
| hofman2023preregistration | TR tutuyor, EN tutmuyor | arXiv sayfası |
| aldahdooh2026adversarial | tutuyor, fazlasını söylemiyor; çelişki açık yazılmış | Semantic Scholar'daki dergi özetinin aktarımı |
| muller2021trivialaugment | tutuyor | scite künyesi |
| schuirmann1987comparison | tutuyor | scite künyesi ve özeti |
| mcnemar1947note | tutuyor | scite künyesi ve özeti |
| efron1979bootstrap | tutuyor | scite künyesi ve özeti |

V-B'de ek cümlede kullanılan mo2022adversarial de tutuyor (§3.1: ImageNet-21K "fails in providing higher robustness").

## Kesim örnekleri

| Kalem | Beyan | Sonuç |
|---|---|---|
| E3 | Tablo 8 notu | var, 04:496 |
| E4 | Tablo 2 notu | var, 04:95 |
| E5 | IV-C'ye döndü; aralık föyde | sınırlayan yarı var, 04:113; sıfırdan ViT'nin ResNet'lere uzaklığı (−1,135; −1,085) yalnız föyde |
| E6 | p ve aralıklar metinde | var, Tablo 5 |
| E7 | föy; −2,16 Ek B'de | var, 07:118; 3,91 Şekil 13'te |
| E8 | IV-H'ye döndü | var, 04:426 |
| E9 | Tablo 8 | var, 04:488 |
| E10 | IV-I | var, 04:548 |
| G4 | aynı cümle | var, 03:81 |
| G5 | V-D | var, 05:62 |
| G6 | V-D; Tablo 6 altyazısı | hat ve mimari farkı var; normalizasyon cümleciği kayıp (bulgu 5) |
| G8 | Tablo 8 notu | var |
| G9 | IV-B | var, 04:66 |
| G10 | V-D; Tablo 3 altyazısı | var, 05:59 ve 04:124 |
| G11 | Tablo 13 | değerler var; "yalnız log ölçeğinde" sınırı kayıp (bulgu 8) |
| G12 | Tablo 6 | var |
| G13 | Tablo 7 alt bloğu | var |
| G14 | IV-I; III-G | var, 04:552 ve 03:219 |
| G17 | Önerme 2 | var, 03:235 |
| G20 | Tablo 1 | 62,76 var; yorumun kalktığı beyan edilmiş |
| G23 | Tablo 10; Şekil 16 | değerler var; hizalanma satırları açıklamasız (bulgu 16) |
| G24 | IV-E; föy | var |
| G25 | Ek B ve C | var, 07:118 ve 07:133 |
| H2 | IV-I | var, 04:548 |
| H3 | Tablo 3 | var, "same decisions" |
| H7 | V-A ve V-E | var, 05:28 ve 05:74 |

Kesilemeyeceklerin hepsi yerinde: kayıtlı sınamaların kararları, S1-S7 (S3'ün etkileşimi hariç, bulgu 21), Ek C, G hükmü, "not blind" beyanı, üç sapma ve 3 Aralık tekrarı, eski çift, ATEEC paragrafı, veri erişimi, teşekkür ve yapay zekâ beyanı. Şekilden çıkan üç bilgi de metinde: görülen veri 03:303 ve 306'da, hücre sayıları 04z:16'da (föy 2631-2640 ile aynı), süreler 04z:24'te.

## Kayıtlı çözümlemelerin bağımsız sayımı (03:313 paragrafı)

| Çözümleme | Kayıt | Çürütücünün sınıfı | Makalede |
|---|---|---|---|
| K-a ve K-b hiyerarşik bootstrap | ana kayıt 86 | sonradan | sonradan |
| S9-4 her ikisi doğru, CIFAR-100 | ek 68 | sonradan; K-c'siz | sonradan, eksik söylenmiyor |
| S8-8 w ile AutoAttack | ek 141 | sonradan (föy 1909-1922) | sonradan |
| S10-3 | ek 167 | sonradan | sonradan |
| §6.1 ve S10-6, her ikisi doğru Mantel | ek 151, 167 | sonradan | sonradan |
| S10-2 | ek 167 | sonradan | sonradan |
| S9-2 | ek 68 | hesaplanmadı | hesaplanmadı |
| S8-1 kalanı, G ve q aralıkları | ek 141 | hesaplanmadı | hesaplanmadı |
| S8-3 kalanı, Salman grubu | ek 141 | hesaplanmadı | hesaplanmadı |
| S8-7 | ek 141 | hesaplanmadı | hesaplanmadı |
| S10-1, S10-4, S10-5, S10-7 | ek 167 | hesaplanmadı (dört) | hesaplanmadı (dört) |
| S8-4 | ek 141 | uygulanmadı, işaretli model yok | anılmıyor, sorun değil |
| S8-6 | ek 141 | r var (−0,433), pay yok | anılmıyor |

Altı ve sekiz sayımı tutuyor, yanlış sınıfa konan çözümleme yok. Güncel Şekil 5 de aynı sayımı basıyor.

S8-6 için hüküm: pay "hesaplanmamış"tır. S8-1 ve S8-3'ün yarım kalan parçaları sayılırken S8-6'nınki dışarıda bırakılamaz. En ucuz çözüm şekle dokunmadan metne bir cümle eklemektir: "For one cross-size ImageNetV2 pair only the directional residual was computed, not its potential share." Pay saklı iki değerden yaklaşık 0,37 çıkıyor; föyde olmadığı için sayı metne girmemeli.

## Öteki mercekler

| Mercek | Hüküm |
|---|---|
| 5 | Kapsam kaydı özet, 05:21 ve 06'da var. Görüntü bootstrap kaydı Tablo 8 notunda. "İlk kez", "bildiğimiz kadarıyla" ve post-hoc güç yok. |
| 6 | Sayılar ve çekinceler eşit; ayrışma bulgu 1, 2 ve 9'da. "ikinci bir sürücü ekler" TR 05:65'te duruyor. |
| 7, TR | Koyu paragraf etiketi, uzun tire, birinci kişi ya da madde yığını bulunmadı. |
| 8 | Şekil 6 ve 13'ün altyazıları PNG ile tutuyor; Şekil 1 için bulgu 17. Şekil 5 ve 11'de gövdeyle çelişki görülmedi. |
| 9 | 26, 16, 14 ve 91 doğru; ana metin 22. sayfada bitiyor. Yapay zekâ beyanı ve CRediT tabana göre değişmemiş. |

## Doğrulanamayanlar

- RobustBench CIFAR-10 sıralamasının bugünkü birincisi: site tabloyu metin olarak vermedi. 02:19'daki "currently" sözü bu yüzden riskli.
- Aldahdooh ve ark. dergi tam metni: Springer sayfası 503 döndü.
- `muller2021`, `schuirmann1987`, `mcnemar1947` ve `efron1979` tam metinleri açılmadı; yalnız künye ve varsa özet görüldü.
- K1'deki altı kaynağın tam metinleri yeniden açılmadı; denetim raporundaki alıntılara dayanıldı.
- Ofis makinesinin PyTorch ve torchvision sürümleri yalnız sapma kaydından görüldü, günlükten doğrulanmadı.
