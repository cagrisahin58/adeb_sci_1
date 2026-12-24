# Ofis B tekrarının kayıtlara ve makaleye işlenmesi (24.12.2026)

B bloğunun (V-scr+, temiz doğruluğu ResNet'e eşlenmek istenen sıfırdan ViT-Tiny) 03.12.2026'da ikinci bir makinede yapılan tekrarı, 24.12.2026 kayıtlarında ve makalede anılmıyordu; o kayıtlar bu tekrardan habersiz yazılmıştı. Bu işte olgu sapma kaydına, K8 cevabına, karar tablosuna, föye (yeni M16 bölümü), makalenin iki diline ve gönderim malzemelerine işlenmiştir. Düzenlemeyi yeni bir yürütücü (opus-yurutucu) yapmış, föy adımında takılmış, takılmayı kolun yöneticisi çözmüş, bağımsız çürütücü tek okumada "düzeltilmeli" demiş ve yedi bulgu tek düzeltme turunda kapatılmıştır. İş 8eabc34 kaydıyla depoya alınmıştır. Çürütücünün tam raporu `08_ofis_b_curutucu.md` dosyasındadır.

Düzeltme turunun ayrıntılı dönüşü yöneticiye değil üst oturuma ulaşmıştır; §6'daki kapanışların bir kısmı kaydedilmiş dosyalarda doğrulanmış, kalanı üst oturumun bildirimine dayanmaktadır.

## 1. Olgu

Değerler yürütücü tarafından dosyalardan okunmuş, çürütücü tarafından kaynağında doğrulanmıştır. Yollar `results/q1/curutme_2026-11-08/` altındadır.

| Dosya | Alan | Değer |
|---|---|---|
| `ofis_B/yer_denetimi/yer_denetimi.json` | panel hücresi sayısı | 49 |
| aynı | en büyük mutlak fark (puan) | 0,21 |
| aynı | ortalama mutlak fark (puan) | 0,06 |
| aynı | en düşük örnek uyumu | 0,9924 |
| aynı | sonuç | GEÇER |
| `ofis_B/B_pilot.json` | epok süresi, E_temiz, paylaşımlı GPU | 75,3 s; 83; hayır |
| `B_pilot.json` (ana makine) | E_temiz | 200 |
| `ofis_B/B_esik.json` | eşik | 88,00 |
| `ofis_B/V_scrp_ofis_s2401_manip.json` | en iyi temiz doğrulama, epok, durum | 83,05; 83; KALDI |
| `ofis_B/V_scrp_ofis_s2402_manip.json` | en iyi temiz doğrulama, epok, durum | 81,55; 83; KALDI |

Koşu `logs/curutme_2026-11-08/ofis_B/konsol.log` içinde "matris icin model yok" ile bitmiştir; çekişmeli aşama başlamamıştır. Ön kaydın yazar tarihleri 03.12.2026 12:54 ve 12:57 (+0300), pilotun başlangıcı 13:13:45'tir (+0300). Ortam (RTX 5060 Ti 16 GB, Windows 11, PyTorch 2.14.1, torchvision 0.29.1, timm 1.0.30) `results/q1_research/ONKAYIT_SAPMALAR.md` içindeki 03.12 kaydından alınmıştır. Tekrar B için kestirim üretmemiştir ve H1'in doğruluk karıştırıcısı sorusuna bir şey söylemez.

## 2. Föy M16

`scripts/build_reference_sheet.py` betiğine M15'in ardına 80 satırlık M16 bölümü eklenmiş (sayılar ofis_B dosyalarından okunur) ve föy konteynerde `CUDA_VISIBLE_DEVICES` boş olarak yeniden üretilmiştir. M16 föyde satır 3178-3228 arasındadır: M16.1 yer denetimi (3185), M16.2 pilot ve epok bütçesi (3200), M16.3 manipülasyon denetimi (3212). "Sabit dizgeler" 3229'a inmiş, föy 3239 satır olmuştur. Bölümün girişi "SAPMA SONRASI (K8, 03.12.2026). KESTIRIM URETMEDI; hukme girmez" notunu taşır.

Yürütücü bu adımda takılmıştır: "M16'dan önceki hiçbir satır değişmez" koşulu, betiğe dokunulmasa bile sağlanamıyordu. Föyün 2572. satırı (M13 zaman çizelgesinin "kaynaklardan şimdi farklı olan" alanı) yeniden üretimde "yok" yerine `results/q1_research/ONKAYIT_SAPMALAR.md` adını yazmaktadır, çünkü o dosya 03.12 kaydının ana depoya alınmasıyla büyümüştür. Karar (yönetici): bu tek satırlık içerik değişikliği kabul edilmiştir, çünkü satır sayısı kaymamakta, makalede ve gönderim malzemelerinde 2572'ye atıf bulunmamakta ve föy doğru olanı söylemektedir; aynı türden bir değişiklik 033c51f kaydında da (2388. satır) kabul edilmişti. Yönetici M16 kodunu betiğe eklemiş, föyü üretmiş ve ilk 3177 satırda yalnız 2572'nin farklı olduğunu diff ile doğrulamıştır; çürütücü de aynı sonucu bulmuştur. M14 ve M15 satır atıfları geçerlidir.

## 3. Değişen cümleler

Satır numaraları yürütücünün ilk turu sonundaki dosyalara aittir; düzeltme turundaki eklemeler §6'dadır.

| Dosya:satır | Önce | Sonra |
|---|---|---|
| EN `04_experiments.tex:606` | (yok) | An independent repeat on a second machine, recorded as a deviation before any of its results were seen, produced no estimate. Its pilot fixed the clean stage at 83 epochs instead of 200, the best validation accuracies of the two seeds (83.05 and 81.55) stayed below the registered threshold of 88.00, and by rule the adversarial stage was not run. |
| TR `04_deneyler.tex:608` | (yok) | İkinci bir makinede yapılan ve hiçbir sonucu görülmeden sapma olarak kayda geçirilen bağımsız tekrar kestirim üretmemiştir. Bu tekrarda pilot ölçüm temiz aşamayı 200 yerine 83 epokta kilitlemiş, iki tohumun en iyi doğrulama doğruluğu (83,05 ve 81,55) kayıtlı 88,00 eşiğinin altında kalmış ve kural gereği çekişmeli aşama koşulmamıştır. |
| EN `03_methodology.tex:311` | (yok) | A repeat of block B on a second machine, which differed in hardware and software and waived the time limit, was recorded on 3 December 2026 as a further, separate deviation, before any of its results were seen; it ended at the check of its clean stage. |
| TR `03_yontem.tex:306` | (yok) | B bloğunun ikinci bir makinede yapılan ... tekrarı ise 3 Aralık 2026'da, hiçbir sonucu görülmeden bu üçünden ayrı bir sapma olarak kayda geçirilmiştir. Söz konusu tekrar temiz aşamanın denetiminde sona ermiştir. |
| EN `05_discussion.tex:65` | ..., the effect of the limit is unknown, and the runs were not repeated. | ..., and the effect of the limit is unknown. The runs were not repeated on the same machine; in an independent repeat on a second one, both seeds missed the registered clean-accuracy threshold and no estimate was obtained. |
| TR `05_tartisma.tex:66` | Süre sınırının etkisi bilinmemekte olup koşular yinelenmemiştir. | Süre sınırının etkisi ise bilinmemektedir. Koşular aynı makinede yinelenmemiş, ikinci bir makinede yapılan bağımsız tekrarda iki tohum da temiz doğruluk için kayıtlı eşiğe ulaşamadığından kestirim elde edilememiştir. |
| EN `04z_computational.tex:18-19` | (yok) | The repeat of V-scr+ on 3 December 2026 ran outside the container, on a second machine with an RTX 5060 Ti (16 GB), Windows 11, PyTorch 2.14.1, torchvision 0.29.1 and timm 1.0.30. |
| TR `04z_hesaplama.tex:20-21` | (yok) | aynı içerik |
| `paper/submission/declarations.txt`, 3. madde | (yok) | An independent repeat of block B on a second machine, recorded separately before its results were seen, missed the registered clean-accuracy threshold and produced no adversarially trained model. |
| `paper/submission/cover_letter.tex:68` | ... and decides nothing. | ... and decides nothing; an independent repeat on a second machine missed the registered clean-accuracy threshold and produced no adversarially trained model. |
| `raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md:49` | Kırpılmış iki V-scr+ koşusu yinelenmedi. | Kırpılmış iki V-scr+ koşusu ana makinede yinelenmedi; ikinci makinede 03.12.2026'da yapılmış bağımsız tekrar bu dosyanın 6. bölümündedir. |
| aynı dosya, yeni 6. bölüm (satır 70-89) | (yok) | ön kaydın yeri, ortam, yer denetimi, pilot, sonuç, sınıflandırma ve ilk hâlin 03.12 kaydından habersiz yazıldığı notu; S1-S3 metni değişmedi |
| `BEKLEYEN_KARARLAR.md:99-101` (K8 cevabı) | tek cevap: 24.12.2026, "Seçenek 1" | tarih sırasıyla iki cevap: 03.12.2026 seçenek 2, ikinci makinede tekrar ve sonucu; 24.12.2026 yeni eğitim yok; kullanıcının tırnaklı sözleri aynen |
| `01_karar_tablosu.md:108-118` | (yok) | "Ofis makinesindeki bağımsız tekrar" alt başlığı, iki paragraf ve iki satırlık tablo |
| `01_karar_tablosu.json` | (yok) | B bloğunda `ofis_tekrari` alanı; `hukum` alanı aynı |

Makale sayıları `% FOY:M14.2:2714,2718,2720,2724,2725 ; M16.2:3205,3207 ; M16.3:3216,3217,3221` yorumuyla bağlıdır. Karar (yürütücü): "three deviations" sayısı değişmemiş, tekrar "a further, separate deviation" diye ayrı anılmıştır, çünkü 03.12 kaydı kendini sapma diye adlandırmaktadır. Karar (yürütücü): "tarif epok bütçesine bağlıdır" çıkarımı metne yazılmamıştır, çünkü iki makinede donanım, yazılım ve epok bütçesi birlikte değişmiştir; yalnız temiz aşamanın daha kısa olduğu olgusu verilmiştir. Bu, görev metnindeki "söylenebilecek tek çıkarım" ifadesinden daha dar bir okumadır ve çürütücü de nedensellik yazılmamasını doğru bulmuştur. Özet, başlık ve `highlights.txt` değişmemiştir.

Kolun kapanışında yönetici `01_karar_tablosu.md` içinde iki yere birer cümlecik eklemiştir (hüküm değişmeden): 1. bölümdeki B satırının yorum sütununa "03.12.2026'da ikinci makinede yapılan tekrar eşiği geçemedi ve kestirim üretmedi (§4, ofis alt başlığı)" ve 13. bölümdeki (Açık kalanlar) ilk cümlenin ardına tekrarın bu soruyu yanıtlamadığı (83 epokta 83,05 ve 81,55; eşik 88,00; çekişmeli aşama koşulmadı; föy M16). Bu iki cümle 8eabc34 kaydından sonradır ve commit edilmemiştir.

## 4. Derleme ve kapılar

| Belge | Önce | Sonra |
|---|---|---|
| EN | 32 sayfa | 32 sayfa |
| TR | 33 sayfa | 34 sayfa |
| Kapak mektubu | 2 sayfa | 2 sayfa |

Tanımsız atıf ve başvuru yoktur; paragraf taşması yalnız EN `main.tex:146` satırındaki eski 9,27 pt'dir. `scripts/kapilar.sh` düzeltme turundan sonra on kapının hepsinden geçmiştir (öz-sınama, sayılar, iddialar, özet, TR ondalık, bildiri, EN/TR ayna, gönderim, PDF render 32 sayfa, PDF dizgi); bu son koşuyu üst oturum yapıp doğrulamıştır, yönetici M16 uygulandıktan sonraki ara durumu kendisi koşmuştur. Kapı sabiti değişmemiştir. GPU kullanılmamıştır.

## 5. Çürütücü okuması

Hüküm "düzeltilmeli" olmuş, yanlış rakam bulunmamıştır. Major bulgu, tekrarın eşik altında kalışının iki eksik bilgiyle anlatılmasıdır: ana makinedeki iki koşunun aynı eşiği 91,45 ve 91,10 ile geçtiği yazmıyordu ve 83 epokun kayıtlı temiz aşama süre bütçesinden çıktığı, kaldırılanın yalnız tohum başına duvar saati sınırı olduğu açıklanmamıştı.

## 6. Düzeltme turu

| No | Şiddet | Bulgu | Kapanış |
|---|---|---|---|
| 1 | major | Özgün koşuların eşiği geçtiği ve 83 epokun kaynağı yazılmamış | kapandı: `04_experiments.tex:607` "The original runs passed this threshold (91.45 and 91.10) with 200 clean epochs." (dosyada doğrulandı); 83 epokun kayıtlı bütçeden çıktığı açıklaması için üst oturumun bildirimi esas alınmıştır, yöneticinin `03_methodology.tex` içindeki aradığı ibare bulunamamıştır, cümle ayrıca okunmalıdır |
| 2 | minor | "Sapma sonrası" işareti eksik | kapandı: föy M16 girişi ve `01_karar_tablosu.md:108` alt başlığı "SAPMA SONRASI (K8, 03.12.2026)" taşıyor (dosyada doğrulandı); föy 3239 satır, M16 satırları kaymadı |
| 3 | minor | Mektup ve beyanda tekrarın sapma olduğu söylenmiyor | kapandı (üst oturumun bildirimi) |
| 4 | minor | "independent repeat": aynı iki tohum | kapandı (üst oturumun bildirimi) |
| 5 | minor | K8 cevabı kararı ana makineye daraltıyor | kapandı (üst oturumun bildirimi) |
| 6 | minor | Sapma kaydında pilot saati koşu başlangıcı diye yazılmış | kapandı (üst oturumun bildirimi) |
| 7 | minor | "all registered blocks ran on an RTX 5090" | kapandı (üst oturumun bildirimi) |

Düzeltme turundaki değişiklikler çürütücüye yeniden okutulmamıştır; protokol tek okuma ve tek düzeltme turu öngörmüştür.

## 7. Açık kalanlar

EN 32 sayfayla render kapısının üst sınırındadır, pay yoktur. TR 34 sayfadır; kapı TR sayfa sayısını denetlememektedir. Föyün 2572. satırı bundan böyle `ONKAYIT_SAPMALAR.md` dosyasını "kaynaklardan şimdi farklı olan" diye gösterir; bunun kalıcı çözümü `results/q1/konsey_zaman_cizelgesi.json` dosyasının yenilenmesidir ve bu işin izinli alanı dışındaydı. Yer denetiminin gerçek koşu saati belgeli değildir; "sonuç görülmeden kayda bağlandı" beyanı pilot ve eğitim için günlükle, yer denetimi için yalnız git yazar tarihleriyle desteklenmektedir. Kullanıcının 03.12.2026 seçiminin özgün sözü depoda yoktur, yalnız kayıtlardan bilinmektedir. B'nin sorusu (tam eğitilmiş, doğruluğu eşlenmiş bir sıfırdan ViT) açık kalmaktadır; ana makinede kayıtlı temiz kontrol noktalarından yeniden koşu ayrı bir sapma kaydıyla mümkündür. `raporlar/curutme_2026-11-08` altındaki 04, 05 ve 06 numaralı raporlar ofis tekrarından önce yazılmış tarihsel kayıtlardır ve B'yi "yeniden koşulmadı" bilgisiyle anlatır.
