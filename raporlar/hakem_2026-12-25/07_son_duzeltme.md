# Gönderim öncesi son düzeltme turu (25.12.2026)

Bu tur 0c9b616 kaydının üstüne işlendi; git kaydı yapılmadı. Dış konseyin A1-A25 maddeleri, çalışma sırasında gelen A26 (açık depo) kararı ve üslup denetiminin bulguları İngilizce metne ve Türkçe aynaya işlendi. İngilizce 26, Türkçe 28 sayfa, kaynakça 95 girdi oldu, on kapının hepsi geçti. Şekiller, föy, kapı betikleri ve `experiments/` değişmedi.

Kısaltmalar: 01-07 ve 04z `paper/manuscript/sections/` altındaki dosyalar, main `paper/manuscript/main.tex`, föy `results/C1_REFERANS_FOYU.md`. TR satırları `paper/manuscript_tr/sections/` altındaki karşılıktır.

## 1. İçerik maddeleri

| Madde | Yer (EN; TR) | Eski | Yeni | Dayanak |
|---|---|---|---|---|
| A1 | 03:173, 176, 235; 03_yontem:168, 171, 230 | "the additive fit absorbs the term into the source and target effects of V with equal weight −γ" | Gösterge özdeşliği önermenin içinde; "the term equals a constant plus −γ in both the source and the target effect of V. A source-plus-target fit without s loads it there, a fit with free s cannot tell the two forms apart, and the asymmetry is unchanged." 1(d)'ye "and G ≠ 0"; kanıt cümlesi özdeşliği yinelemiyor; Önerme 2'ye "Under a fixed coding" | Cebir; Codex yanıtı satır 114 |
| A2 | 04:327; 04_deneyler:328 | "clean and PGD-10 robust accuracy in the common pipeline" | "accuracy on clean images and on PGD-10 examples, the latter not conditioned on a correct clean prediction" | föy 1905 |
| A3 | 05:37; 05_tartisma:38 | "assuming p = 1, which was not measured on their models" | İki varsayım açık yazıldı (p = 1; hedef-doğru oranların her-ikisi-doğru oranlara eşitliği). "Without the second assumption the shift is only bounded, to [−1.25, +2.15] points, still too little to change the sign." | föy 643, 649 |
| A4 | 04:590; 04_deneyler:590 | "it equals the unconditioned-minus-target-correct difference, which the identity tracks to within 1.09 points"; "deviate from the line" | "it equals the absolute difference between the unconditioned and target-correct asymmetries; the identity predicts the signed difference to within 1.09 points"; "deviate from the three-protocol line" | föy 1073, 1075, 1567 |
| A5 | 04:110, kapak mektubu:56; 04_deneyler:110 | "and which, by the registered rule ..., is largely explained by the robustness level" | "Among our 224-pixel models, which exclude the 32-pixel ResNet-18 of this pair, the registered rule ... finds the ViT-ResNet dissimilarity largely explained by the robustness level." | ikinci ek satır 123; föy 2791 |
| A6 | 03:304; 03_yontem:299 | "Whether the attack-side prediction predates the small momentum and TGR matrices cannot be verified" | "The decision rule and the interval method of the attack-side test were written after the small momentum and TGR matrices had been produced, and whether its predicted size predates them cannot be verified ..."; tek üyeli panel denemesine "for one seed pair, a symmetric share of 0.953" | ana ön kayıt satır 9 ve 11 |
| A7 | 04:244; 04_deneyler:245 | "No sensitivity below the rule changes a decision." | "The sensitivities below the rule change no decision, except that H3 would be undecided on the logit scale, where the band is descriptive." | föy 1551 |
| A8 | 04:519; 04_deneyler:519 | "The last two lines are exploratory, not registered and part of no verdict" | "the first column is the registered K-b estimate, the others are exploratory and part of no verdict" | föy 1588; M14.7 |
| A9 | 04:178; 04_deneyler:179 | "The six runs ... passed the registered manipulation checks" | "Of the six runs ..., the four ImageNet-initialized ones passed the registered manipulation checks, which are defined only for them" | föy 1472; ana ön kayıt 4. bölüm |
| A10 | 01:39, 07:40; 01_giris:39, 07_ek:38 | "do not hold under direct measurement"; "are not more localized" | "are not supported by direct measurement"; "No spatial descriptor shows a difference at the run level, and without an equivalence test it stays open whether the sparser CNN gradients are also more localized." | föy 279-282 |
| A11 | 04:431; 04_deneyler:432 | "The variant named in the registration ..." | "The variant that the first addendum names for CIFAR-100 ... Applied to CIFAR-10, which no registration covers, it gives ..." (sayılar aynı) | birinci ek satır 68 |
| A12 | main:138; TR main | "The gap is retained (0.960)"; "On CIFAR-100"; "On ImageNetV2" | "Under each source's best attack, 0.960 of the source gap remains. On CIFAR-100, with its own panel, ..."; "On an ImageNetV2 panel (ε = 4/255), ..." | özet, sınır 250 sözcük |
| A13 | 07:118; 07_ek:116 | "at most 0.05 points" | "at most 0.06 points" (n−1 böleni; FOY yorumu güncellendi) | föy 2049, 2052 |
| A14 | kapak mektubu:50, `declarations.txt`:8 | "Regular Article"; iç arşiv yolu | "Research Article"; iç yol `paper/submission/declarations_ic_not.md` dosyasına taşındı; kontrol listesindeki iki yer de düzeldi | dergi sayfası (02_teyit R13) |
| A15 | 03:280; 03_yontem:275 | Tablo 8 göndermesi | Bölüm göndermesi (`sec:addendum_blocks`) | R15 |
| A16 | 04:375; 04_deneyler:376 | yok | "The two other gradient analyses computed after the results (Section III-J) are in the deviation record and enter no decision." | Değerler föyde yok, sayı yazılmadı; `ONKAYIT_SAPMALAR.md` satır 60 |
| A17 | 07:46; 07_ek:44 | "that predates the fixed-split protocol" | "... and was selected on the test set" | föy 267 |
| A18 | 07:126; 07_ek:124 | "Three directional predictions and three endpoint bands were registered before any CIFAR-100 measurement." | "Three endpoint bands for the ViT were written before its CIFAR-100 adversarial training began, with the ResNet-18 test results known, and three directional predictions after the validation curve of its first seven adversarial epochs had been seen but before any CIFAR-100 transfer measurement." | `E1_PILOT_KAPISI.md` 3. bölüm, EK B ve B.4 |
| A19 | 04:576; 04_deneyler:576 | "p falls to 0.877 on the standard WideResNet" | "... against our clean-trained pairs (0.9330 in the separate pool of Table 12)" | föy 860, 869, 939 |
| A20 | references.bib:472 | "in Proc. ATEEC 2026" | `@unpublished`; basılan: "2026, submitted to ATEEC 2026; preliminary version of the present study" | E5 |
| A21 | main:191; TR main:132 | "Claude (Anthropic)" | "Claude (Anthropic) [95]"; beyanın metni aynı | E6 |
| A22 | 03:268, 07:40; TR karşılıkları | atıf yok | Holm 1979 ve Hoyer 2004 eklendi | 5. bölüm |
| A23 | 04:601; 04_deneyler:601 | "the first being the identity term of Equation (7)" | "mark the measured steps between protocols, the first given exactly by Equation (6) applied to both directions" | föy 53, 54; Denklem 6 |
| A24 | 04:212; 04_deneyler:213 | yok | "w is from the transfer-matrix run, hence 55.63 against 55.53 in the separate PGD-10 run of Table 1." | föy 29 ve 1496, kaynak satırları |
| A25 | 03:311; 03_yontem:306 | "Three deviations ... are on record." | "... (S1 to S3 in the record and in Figure 5, unrelated to the secondary analyses S1 to S7)" | sapma kaydı satır 11-13 |
| A26 | main:183; TR main:124; kapak mektubu:89; `declarations.txt` 2. ve 3. madde; kontrol listesi 0. ve 5. bölüm | "... are not part of that release" | İkinci ekin kayıt metni, sapma kayıtları, hücre tabloları, betikleri, hüküm tablosu ve çıktıları ile keşifsel çözümlemelerin betikleri, çıktıları ve güncel föy depoda; örnek bazındaki kayıtlar ve kontrol noktaları istek üzerine. SWSL lisans cümlesi aynen duruyor. | kullanıcı kararı, 25.12.2026 |

Üç maddede karar vermek gerekti.

Karar (A24): iki ortalama iki ayrı PGD-10 değerlendirmesinden geliyor. 55,53 kontrol noktalarının tek tek değerlendirildiği özet dosyasından (`c1_seed_summary.json`), 55,63 dört hücrenin transfer matrisinin köşegeninden okunuyor. Föy iki kaynağı da adıyla veriyor, bu yüzden altyazıya yazıldı. Farkın rastgele başlangıçtan mı işlem sırasından mı doğduğu föyde yazmıyor, metin de bunu söylemiyor.

Karar (A8): tablodaki satır etiketi "ρ(V-scr), exploratory" olarak kaldı, çünkü madde yalnız altyazıyı istiyordu. Altyazı ilk sütunu açıkça ayırıyor.

Karar (A26): üç terimli ayrışım 25 Aralık'ta yapıldı (föy M17), bu yüzden "7 November 2026 and of the later three-term split" diye ayrı anıldı. İkinci ekin kontrol noktaları için "with one exception" kaydı kondu, çünkü hemen ardından SWSL ile başlatılanların dağıtılmadığı söyleniyor.

A26'daki cümleler açık depo ikinci sürümle güncellenene kadar doğru değildir. Kontrol listesinin 0. bölümüne istenen gönderim öncesi madde bu nedenle açık bırakılarak eklendi. Depoyu kuran `scripts/acik_depo_kur.sh` bugünkü hâliyle `results/` altındaki `.md` dosyalarını, föy ve `ONKAYIT_SAPMALAR.md` dışında, siliyor; ikinci ekin belgeleri için güncellenmesi gerekir. Betiğe dokunulmadı.

## 2. Üslup bulguları

İngilizce 45 bulgudan 44'ü, Türkçe 15 bulgudan 14'ü uygulandı.

| Bulgu | Durum | Neden |
|---|---|---|
| EN 35 (main, "the authors', who verified") | uygulanmadı | Yapay zekâ beyanının metni dokunulmayacaklar listesinde |
| TR 11 ("ikinci bir sürücü ekler") | uygulanmadı | İddia kapısı (F1) bu ibareyi harfiyen arıyor |
| EN 33 (özet) | kısmen | ViT ve CNN açılımları 250 sözcük sınırına sığmadı; "the panel", "best attack" ve "exceeds" uygulandı |
| EN 6 (Şekil 11 altyazısı) | ayrıkla | +0.150 cümleciği korundu |
| EN 30 (05:19) | uygulandı, sonra kısaltıldı | "goes largely with lower robustness" cümlesi G bloğu cümlesiyle birleştirildi |

Terimlerden "residual", işaret anlamında "asymmetry" ya da "sign", "dataset", "Gray", tanımlıksız "XCiT-S12" ve "randomly initialized" uygulandı. Türkçede başlık çevirisi olan "two data sets" şeklin panel adı olduğu için kaldı.

## 3. Sayfa sınırı için kısaltılanlar

Eklemeler metni önce 27 sayfaya çıkardı. 26'ya dönmek için şu cümleler kısaltıldı; olumsuz sonuç, sınırlama ya da kapsam cümlesi silinmedi.

| Yer | Çıkan | Nerede duruyor |
|---|---|---|
| 04 (B bloğu) | −0.323 ve aralığının metindeki yinelemesi | Tablo 8 |
| 04z | Mantel çift sayıları (190, 105, 91) | Tablo 7 |
| 03 (SVHN) | 2.000 görüntüde seçim cümleciği | Aynı bölümde eğitim tarifi |
| 03 (ön kayıt) | S10-3'ün ikinci anlatımı; 3 Aralık tekrarının nerede bittiği | Aynı alt bölümün son paragrafı; IV-I |
| 04 (ImageNetV2) | Singh çiftlerinin ikinci tanıtımı | III-F ve Tablo 6 |
| 04 (protokol) | Kayıtlı öngörülerin Ek C'de değerlendirildiğini söyleyen cümlecik | Ek C göndermesi kaldı |
| 05:19 | G bloğu regresyonunun ikinci anlatımı kısaldı | IV-I |
| 07 | İki tablo tanıtım cümlesi | Tablolar 04'te anılıyor |

Ayrıca yaklaşık 35 yerde paragraf sonunda tek sözcüklük satır bırakan ifadeler bir iki sözcük kısaltıldı; bunlar anlamı değiştirmiyor ve Türkçeye taşınmadı.

## 4. Değişmez karşılaştırması

`oncesi.json` ile `sonrasi.json` arasındaki her fark bir maddeye bağlanıyor.

| Dosya | Fark | Kaynak |
|---|---|---|
| main | yeni 4/255; 3 ve 2026; Claude atfı | A12; A26; A21 |
| 03 | yeni 0.953; 0; Holm atfı; Şekil 5 ve bölüm göndermesi; kayıp Tablo 8 göndermesi | A6; A1; A22; A25 ve A15; A15 |
| 03 | kayıp 2.000 ve S10-3'ün bir geçişi | 3. bölüm |
| 04 | yeni 55.53, 55.63; 0.9330; 224, 32, 18; Denklem 7 yerine 6; dört yeni gönderme | A24; A19; A5; A23; A5, A16, A19, A24 |
| 04 | kayıp −0.323, −0.337, −0.308 | 3. bölüm (Tablo 8'de duruyor) |
| 04z | kayıp 190, 105, 91 | 3. bölüm (Tablo 7'de duruyor) |
| 05 | yeni −1.25, +2.15 | A3 |
| 07 | 0.05 yerine 0.06; model ve veri kümesi adlarındaki 10, 18, 100; Hoyer atfı; dört gönderme kaybı | A13; A18 ve EN 36; A22; 3. bölüm |

Etiketlerde fark yok. Betiğin kalıp sayımlarında özetteki noktalı virgül bir arttı, yöntemdeki bir azaldı; ötekiler aynı.

## 5. Eklenen kaynakların doğrulaması

| Kaynak | Doğrulama |
|---|---|
| Hoyer 2004, J. Mach. Learn. Res. 5, 1457-1469 | arXiv cs/0408058 kaydı ve JMLR'nin kendi sayfası (cilt, ilk ve son sayfa) açıldı; Scite doğruladı |
| Holm 1979, Scand. J. Statist. 6(2), 65-70 | OpenAlex ve zbMATH kayıtları (cilt 6, 65-70, 1979) açıldı; sayı 2 bilgisi ve JSTOR 4615733 kaydı web araması özetinden. Crossref'te ve Scite'ta kayıt yok, DOI yazılmadı |
| Anthropic 2026, Claude | Görevde verilen künye |

## 6. Sayfa, sözcük ve kapılar

| Ölçü | Önce | Sonra |
|---|---|---|
| İngilizce sayfa | 26 | 26 (ana metin 22, kaynakça 26. sayfada bitiyor) |
| Türkçe sayfa | 27 | 28 (son sayfa yarım; içerik atılmadı) |
| İngilizce özet | 248 | 250 (sınır 250) |
| Türkçe özet | 245 | 248 |
| Kaynak | 92 | 95 |
| Kapak mektubu | 3 | 3 |

İki dil `latexmk -C` sonrası sıfırdan derlendi; tanımsız atıf ya da başvuru yok. `scripts/kapilar.sh`: öz sınama, sayılar, iddialar, özet, TR ondalık, bildiri, EN/TR ayna, gönderim, PDF render ve PDF dizgi kapılarının hepsi geçti. Türkçe için sayı kapısının bilgi satırları (atfı eksik görünen tasarım sayıları) kapıya girmiyor ve bu turda giderilmedi.
