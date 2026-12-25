# Üslup ve yapay zekâ izi denetimi, ikinci okuma (25.12.2026)

Salt okur üslup denetçisinin ikinci okumasının son mesajıdır; ana oturum tarafından kaydedilmiştir. Okunan hâl: ATEEC cümlesi işlenmiş çalışma ağacı (kayıt 2408542 ile aynı içerik). Fark 0c9b616 kaydına göre alınmıştır. Betik sayımı `ikinci_once.json` dosyasındadır.

## 1. Hüküm

Metin bu hâliyle makine yazımı izlenimi vermiyor; iddialar sayıya ve sınıra bağlı, süs sözcük ve boş övgü yok. Kalan riskin çoğu 25.12'de eklenen düzeltme cümlelerinde: bir cümleye iki üç çekince sığdırılmış, zamirin öncülü kaymış ya da aynı kayıt iki kez söylenmiş. En riskli yerler özetin 2. ve 5. cümleleri, Tartışma'nın ilk paragrafı, `03`'te ön kayıt alt bölümü ile `04`'te ikinci ekin blokları. Öneri hedefli düzeltmedir. Aşağıda 11 yüksek, 21 orta ve 8 düşük bulgu var; hepsi uygulanırsa İngilizce metin yaklaşık 45 sözcük kısalır ve özet 250'de kalır.

Betiğin `04`'te saydığı sekiz noktalı virgül yığınının tamamı tablo hücresi, tablo notu ya da altyazıdır. Gövdedeki gerçek zincirler 04:70, 04:431 ve 04:545'tedir.

### İlk bakılan yerler

Özet (main:138): 1. cümlede ViT ve CNN açılmamış. 2. cümle "averaged …, testing …" diye iki ortaçla uzuyor; yapay zekâ metnini arayan bir okurun tanıyacağı bir kalıp. 5. cümle iki noktalı virgülle üç yargı taşıyor (52 sözcük). 6. cümlede mantık kayması var: iki model arasındaki fark, bunlardan biri için "daha çok daralmaz". 3, 4, 7, 8, 9, 10 ve 11. cümleler sıkışık ama anlaşılır.

Giriş'in ilk iki paragrafı (01:12, 01:14): ilk cümle alanın kalıp açılışı ("carefully crafted perturbations") ve örneği pertürbasyonla eşitliyor. İkinci paragrafta "whereas" iki kez geçiyor. Kalan cümleler doğal.

Tartışma'nın ilk paragrafı (05:19): üçüncü cümle aynı şeyi iki noktanın iki yanında söylüyor. "These models cannot separate robustness from family, however." iyi bir kısa cümle, kalsın.

Sonuç (06:12, 06:14): altı cümlenin beşi 28 ile 38 sözcük arasında, ritim tekdüze. İki ardışık cümle ortaçla açılıyor ("Measured against", "Trained from scratch"). İlk cümle ve "The cell meant to match …" iyi.

## 2. İlk rapordan kapanmayanlar

Öteki bulguların hepsi kapanmış.

| No | Durum |
|---|---|
| EN 33 | Yarım. "The term exceeds" ve panel tanımı işlenmiş, ViT ve CNN hâlâ açılmamış. ViT için çözüm aşağıda 1. satırda; CNN'e yer yok. |
| EN 2 | Kapandı, ama önerilen cümle yeni bir tökezleme üretmiş ("matters cannot separate"). 11. satır. |
| EN 3 | Kapandı, "which … but which" pürüzü kaldı. 33. satır. |
| EN 34 | FGSM cümlesi girmiş, ama PGD tanımı ile "This PGD-10" arasına düştüğü için bağı koparıyor. 13. satır. |
| Terim: premise | 04:576 "the premise $p$ is at least" ve 07:149 "smallest premise $p$" duruyor. Öneri: "the probability $p$ is at least" (0) ve "the smallest $p$" (−1). |
| TR 6 | İşlenirken hata girmiş: main:87'de cümle küçük harfle başlıyor ("kalmaktadır. bu çalışmada"). |
| TR 13 | Sonuç'ta düzelmiş, özette (main:87) "daha büyük ön eğitim bunu genişletmemektedir" kalmış. |
| TR 15 | Giriş'te düzelmiş, 07:116'da "oynatmaktadır" iki kez duruyor. |

## 3. İngilizce bulgular

"…" değişmeyen kısımdır. 1-4. ve 40. satırlar (özetle ilgili kısmı) özet paketidir ve birlikte uygulanmalıdır: +2, +1, 0, −2, −1; toplam 0.

| No | Şiddet | Tür | Dosya:satır | Alıntı | Sorun | Önerilen metin (fark) |
|---|---|---|---|---|---|---|
| 1 | yüksek | kısaltma | main:138 | "Adversarially trained ViTs look like" | ViT açılmamış. | "Adversarially trained vision transformers (ViTs) look like" (+2) |
| 2 | yüksek | makine izi | main:138 | "averaged over seven … CNNs (the panel), testing registered predictions" | Ortaç zinciri, özne kayıyor. | "… CNNs (the panel), and test registered predictions" (+1) |
| 3 | yüksek | yığın | main:138 | "more vulnerable; across our 224-pixel models, … is $-0.021$; by the registered rule" | Üç yargı, iki noktalı virgül. | "more vulnerable. Across our 224-pixel models, … is $-0.021$. By the registered rule" (0) |
| 4 | yüksek | dil | main:138 | "narrows the contrast more for the ViT" | Mantık kayması. | "raises the ViT's similarity more" (−2) |
| 5 | yüksek | yineleme | 05:19 | "goes largely with lower robustness: the registered rule of block G finds it largely explained by the robustness level" | Aynı yargı iki kez, "largely" iki kez. | "…, the registered rule of block G finds the ViT-ResNet dissimilarity largely explained by the robustness level, with a residual difference of …" (−6) |
| 6 | yüksek | dikiş | 04:178 | "Of the six runs …, the four ImageNet-initialized ones passed the registered manipulation checks, which are defined only for them" | Öteki iki koşu kalmış gibi okunuyor. | "The registered manipulation checks are defined only for the four ImageNet-initialized runs among the six trained for the design of Figure~\ref{fig:design_recipe}, and all four passed, with a first-epoch …" (−1) |
| 7 | yüksek | telgraf | 04:514 | "but either of the rule's two conditions suffices" | Neye yettiği söylenmiyor, en önemli sonuçta mantık kapalı. | "… $p = 0.0058$). The verdict stands, as either condition suffices. This value should not be read beyond the layer it was measured on, …" (−2) |
| 8 | yüksek | dil | 04:576 | "$p$ falls to $0.877$ on the standard WideResNet against our clean-trained pairs" | "against" karşılaştırma gibi okunuyor; bu çiftler kaynak. | "… on the standard WideResNet attacked from our clean-trained pairs ($0.9330$ in …). On the clean ViT-Tiny, …" (0) |
| 9 | yüksek | dikiş | 03:273 | "flag is applied after the region is chosen. In region O1, …, it attributes" | "it" bayrağa bağlanıyor, kastedilen manşet. | "flag applies after the region is chosen. In region O1, …, the headline attributes" (0) |
| 10 | yüksek | uzun cümle | 07:126 | "with the ResNet-18 test results and … up to that point known, and three directional predictions after the validation curve" | Yüklemi düşmüş ikinci yarı, 50 sözcüğü aşıyor. | "… began, when the ResNet-18 test results and the ViT's clean-stage validation accuracy so far were known. Three directional predictions were written after the validation curve …" (0) |
| 11 | yüksek | dikiş | 05:64 | "our check of whether checkpoint selection on images already seen in clean pre-training matters cannot separate" | İki yüklem üst üste. | "our check on selecting checkpoints with images already seen in clean pre-training cannot separate" (−2) |
| 12 | orta | uzun cümle | 03:314 | "and three on gradients, namely S10-3 (an exploratory partial Mantel test …)" | Yeni parantezle cümle 85 sözcüğe çıkmış. | "… computed only after the results were seen: …, and three gradient analyses. These are S10-3, an exploratory partial Mantel test with family indicators, registered in one sentence and specified in full only then; the Mantel tests on images that both models classify correctly; and the ViT-minus-ResNet …" (0) |
| 13 | orta | dikiş | 03:64 | "FGSM takes one step of size $\eps$. This PGD-10 is used" | Araya giren cümle "This"in öncülünü kesiyor. | FGSM cümlesi aynen "AutoAttack~\cite{croce2020reliable} is …" cümlesinin önüne alınır. (0) |
| 14 | orta | yığın | 04:545 | "from the line through the ResNets alone, …, the ViTs lie $-0.182$ off" | Zincir ve konuşma dili. | "($-0.626$). Against the line through the ResNets alone, extrapolated beyond their range, the ViT residual is $-0.182$." (0) |
| 15 | orta | yığın | 04:545; 04:70 | "are correlated; fitted jointly"; "to $-0.024$; the two pairs"; "$0.928$; these values" | Noktalı virgülle eklenen üç yargı. | Üçü de noktayla ayrılır: "Fitted jointly …", "The two pairs …", "These values …" (0) |
| 16 | orta | dikiş | 04:431 | "which leaves $w$ target-correct so that …, departs further: $\rho$ is $+0.670$ (…) there" | Neden uzaklaştığı belirsiz, "there" boşta. | "… names for CIFAR-100 leaves $w$ target-correct, so the panel term cancels again, and gives a still larger $\rho$ there, $+0.670$ ($[+0.610, +0.729]$)." (0) |
| 17 | orta | yığın, tik | 04:431 | "is this panel shift; the symmetric part"; "Under both-correct conditioning, then," | Yığın; ", then," 04:110'da da var. | "… panel shift. The symmetric part …" (0); "The ViT is thus also a directionally weaker source under both-correct conditioning." (0) |
| 18 | orta | kayıt dili | 04:375 | "are noted in the deviation record, which gives values only for the Mantel tests, and enter no decision" | Tutanak cümlesi, araya giren yan cümle. | "enter no decision, and the deviation record gives values only for one of them, the Mantel tests" (−1) |
| 19 | orta | altyazı | 04:327 | "the latter not conditioned on a correct clean prediction, $w$," | Açıklama sütun listesini bölüyor. | "and on PGD-10 examples (over all images), $w$," (−6) |
| 20 | orta | dil | 04:182 | "narrows that difference more for the ViT than for the ResNet" | 4. satırdaki mantık kayması. | "raises panel similarity more for the ViT than for the ResNet" (0) |
| 21 | orta | dikiş | 04:204 | "a less converged solution, which the design cannot separate" | "separate" nesnesiz kalmış. | "…, which the design cannot exclude" (0) |
| 22 | orta | uzun cümle | 03:304 | "also follows from the original rule, and the clean-phase check was moved" | İki kural değişikliği tek cümlede. | "… from the original rule. The clean-phase check was moved …" (−1) |
| 23 | orta | dikiş | 03:304 | "and whether its predicted size predates them cannot be verified from the file history" | İki zamir, geç gelen yüklem. | "… had been produced. The file history cannot show whether the predicted size predates them." (−3) |
| 24 | orta | dikiş | 05:37 | "takes two assumptions, $p = 1$, which was not measured on their models, and equal … rates" | Virgüller sıralamayı bozuyor; "only bounded, to" telgraf. | "assumes that $p = 1$, which was not measured on their models, and that target-correct and both-correct rates are equal." ve "the shift lies within $[-1.25, +2.15]$ points," (−1) |
| 25 | orta | dil | 05:57 | "and two in each other cell" | "each other" diye okunuyor. | "and two in the others" (−1) |
| 26 | orta | uzun cümle | 05:19 | "and the unlikeness runs both ways: once each target's" | Açılış cümlesi 53 sözcük, "unlikeness" yadırgatıcı. | "and the dissimilarity runs both ways. Once each target's" (0) |
| 27 | orta | yığın | 05:19 | "at $\eps = 8/255$ and, in an exploratory reading, at $4/255$. On CIFAR-100 its equivalence is refuted. On the images" | Beşli sıralama, ardından iki "On" açılışı. | "at $\eps = 8/255$ and (exploratory) at $4/255$. Its equivalence is refuted on CIFAR-100. On the images" (−3) |
| 28 | orta | açılış | 06:12 | "Measured against a fixed panel of robust CNNs, with the vulnerability of each target taken out," | Ardışık iki ortaç açılışı. | "Against a fixed panel of robust CNNs, with each target's vulnerability taken out," (−3) |
| 29 | orta | uzun cümle | 06:12 | "did not extend, and averaged over initialization, architecture leaves the directional term within the margin" | İki ayrı sonuç bitişik; "margin" Sonuç'ta tanıtılmamış. | "… did not extend. Averaged over initialization, architecture leaves the directional term within the equivalence margin." (0) |
| 30 | orta | dil | 06:12 | "The directional term of the scratch-trained ViT itself is small … $8/255$; on CIFAR-100" | "itself" yanlış yerde. | "The scratch-trained ViT's own directional term is small … $8/255$. On CIFAR-100 …" (−2) |
| 31 | orta | dikiş | main:183 | "the deviation records, which cover the repeat of 3 December 2026, the cell tables" | Yan cümle listeyi bölüyor. | "the deviation records (including the repeat of 3 December 2026), the cell tables" (−1) |
| 32 | orta | dikiş | main:183 | "on request, with one exception. Checkpoints initialized from …" | Boş duyuru, ardından açıklama. | "on request, except the checkpoints initialized from the semi-weakly supervised weights, which are not distributed because …" (0) |
| 33 | düşük | dil | 06:14 | "which a gradient-alignment account requires but which does not establish a mechanism" | Çift "which". | "as a gradient-alignment account requires, but this does not establish a mechanism" (0) |
| 34 | düşük | kalıp | 01:12; 01:14 | "carefully crafted perturbations that cause confident misclassification …"; ikinci "whereas" | Hazır açılış; yineleme. | "inputs altered within a small norm budget so that the model misclassifies them with confidence" (0); "but Naseer et al." (0) |
| 35 | düşük | dil | 03:28; 03:108 | "are factored against a fixed panel"; "H1, H2 and H3, in order, use" | Uzun özneli edilgen; araya sıkışmış kayıt. | "We factor the transfer rates of one …, using a fixed panel …" (0); "In order, the registered contrasts H1, H2 and H3 use" (0) |
| 36 | düşük | yığılmış parantez | 03:311 | "are on record (S1 to S3 in the record and in Figure …, unrelated to …)" | "record" iki kez. | "are on record, labeled S1 to S3 there and in Figure~\ref{fig:registry_map} and unrelated to the secondary analyses S1 to S7." (0) |
| 37 | düşük | tekdüzelik | 03:196 | "…; the matrix has 15 models" | Aynı kuyruk 03:193'te de var. | "Its 15-model matrix includes three seeds each of ResNet-18 and ViT-Tiny, selected under … the CIFAR-10 rule." (−2) |
| 38 | düşük | açılış | 04:564 | "At the epochs that …"; "At $\eps = 16/255$ the scratch-trained ViT" | Altı cümlenin dördü "At" ile açılıyor. | "The ImageNet-initialized ViT stays below its ResNet counterpart in $\sigma$ at the epochs that all checkpointed runs share." (0); "The scratch-trained ViT has $\rho = +0.150$ (…) at $\eps = 16/255$, entirely outside $\pm0.10$." (0) |
| 39 | düşük | simetri | 04:110; 04:113; 04:434 | "The second test, K-b, asks"; "The third test, K-c, asks"; "The directional term depends, finally, on the panel" | Üç paragraf aynı kalıpla; "depends" dizisi. | "K-b asks" (−3); "K-c then asks" (−2); "The choice of panel matters as well." (−1) |
| 40 | düşük | sözcük | main:138; 04:453; 04:550; 05:21; 05:64; main:183 | "of the source gap remains"; "limit their reading"; "block G becomes the primary block"; "goes largely with"; "The mechanism account"; "current reference sheet" | Yineleme, iç terim. | "of the gap remains" (−1); "narrow their scope" (0); "G becomes the primary block" (−1); "mostly follows" (−1); "Our account" (−1); "and a sheet that lists the reported numbers" (−1) |

## 4. Sözcük sıklığı

Tablo, altyazı ve denklemler sayım dışıdır. "main" sütunu özet, veri erişimi ve teşekkürü kapsar.

| Sözcük | main | 01 | 02 | 03 | 04 | 04z | 05 | 06 | 07 | Toplam |
|---|---|---|---|---|---|---|---|---|---|---|
| largely | 1 | 1 | 0 | 0 | 2 | 0 | 3 | 1 | 0 | 8 |
| however | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 3 |
| thus | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 2 |
| therefore | 0 | 0 | 0 | 3 | 4 | 0 | 2 | 0 | 0 | 9 |
| finally | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 2 |
| ", then," | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 |
| ", so" | 0 | 1 | 0 | 10 | 18 | 0 | 6 | 0 | 5 | 40 |
| ", which" | 1 | 4 | 8 | 5 | 18 | 0 | 3 | 1 | 1 | 41 |
| "On" ya da "At" ile açılan cümle | 2 | 2 | 1 | 2 | 16 | 0 | 3 | 0 | 1 | 27 |
| read, reading | 1 | 3 | 0 | 6 | 10 | 0 | 1 | 0 | 1 | 22 |
| carry | 1 | 1 | 0 | 2 | 4 | 0 | 1 | 1 | 0 | 10 |
| verdict | 1 | 0 | 0 | 1 | 6 | 0 | 0 | 1 | 0 | 9 |

"however", "thus", "therefore" ve "finally" seyrek, dokunulmamalı. "largely" yalnız `05`'te fazla; 5. satır ve 40. satırdaki "mostly follows" onu üçten bire indirir. ", so" metnin en belirgin tikidir; iki kolay yer: 04:52 "for the ViT, so the ViT is the more vulnerable target" yerine "for the ViT, the more vulnerable target" (−4); 04:561 "flag, so every block keeps" yerine "flag, and every block keeps" (0). "reading" için `04`'te 27. ve 40. satırlardaki düzeltmeler yeterli. "X and not Y" gövdede yalnız üç kez kalmış, sorun değil; "rather than" bir kez geçiyor ve gerekçe taşıyor.

## 5. Türkçe bulgular

`tara.py` yedi bölüm dosyasında kesin ihlal bulmadı.

| No | Şiddet | Dosya:satır | Alıntı | Sorun | Önerilen metin (fark) |
|---|---|---|---|---|---|
| 1 | yüksek | main:87 | "kalmaktadır. bu çalışmada eğitilen" | Cümle küçük harfle başlıyor. | "kalmaktadır. Bu çalışmada eğitilen" (0) |
| 2 | yüksek | 05_tartisma:20 | "benzemezlik büyük ölçüde daha düşük gürbüzlüğe eşlik etmektedir. Bu modellerde artık farkı … benzemezlik büyük ölçüde" | Aynı yargı iki kez. | "224 piksellik modellerde artık farkı yalnız $-0{,}021$ (…) bulunmuş ve ViT ile ResNet arasındaki benzemezlik G bloğunun kayıtlı kuralına göre büyük ölçüde gürbüzlük düzeyiyle açıklanmıştır." (−10) |
| 3 | orta | main:87 | "farkı ViT'te daha çok daraltmakta (…), daha büyük ön eğitim bunu genişletmemektedir" | Mantık kayması ve çeviri. | "ViT'in benzerliğini daha çok artırmakta ($+0{,}260$), daha büyük ön eğitim bunu artırmamaktadır" (0) |
| 4 | orta | 05_tartisma:20 | "$8/255$ ile, keşifsel bir okumada, $4/255$ için" | "ile" yanlış bağlanıyor. | "$\eps = 8/255$ ve (keşifsel olarak) $4/255$ için" (−1) |
| 5 | orta | 05_tartisma:65 | "$L_2$ gürbüzlüğüne değil protokole ilişkin olmaktadır" | Zorlama yüklem. | "$L_2$ gürbüzlüğünü değil protokolü ilgilendirmektedir" (−1) |
| 6 | orta | 04_deneyler:205 | "tasarımın ayıramadığı daha az yakınsamış bir çözümü" | Neden ayıramadığı eksik. | "tasarımın dışlayamadığı daha az yakınsamış bir çözümü" (0) |
| 7 | orta | 04_deneyler:432 | "sonuçlar ise daha da uzağa düşmektedir" | "departs further" çevirisi. | "$\rho$ ise sıfırdan daha da uzaklaşmaktadır" (0) |
| 8 | orta | 04_deneyler:514 | "Ancak kural iki koşuldan yalnız birini aramaktadır." | Hükme etkisi söylenmiyor. | "İki koşuldan biri yettiğinden hüküm değişmemektedir." (−1) |
| 9 | orta | 04_deneyler:376 | "sapma kaydında anılmakta, kayıt yalnız … vermekte ve ikisi de hiçbir karara girmemektedir" | Üç yüklemli tutanak cümlesi. | "hiçbir karara girmemekte, sapma kaydında bunlardan yalnız Mantel testlerinin değerleri bulunmaktadır" (−4) |
| 10 | orta | 04_deneyler:550 | "karıştırıcı sorusunun birincil okuması G bloğuna geçmektedir" | "primary reading" çevirisi. | "… desteklememekte ve G bloğu birincil blok olmaktadır" (−1) |
| 11 | düşük | 03_yontem:306 | "kayda geçmiştir (kayıtta ve Şekil … ilgisi yoktur)" | Parantezde tam cümle. | "kayda geçmiştir. Kayıtta ve Şekil~\ref{fig:registry_map} içinde … ilgisi yoktur." (0) |
| 12 | düşük | 04_deneyler:245 | "bunun tek ayrığı, bandın" | "ayrık" bu anlamda yerleşik değil. | "tek istisna, bandın" (−1) |
| 13 | düşük | 06_sonuc:14 | "bir ilişki olarak yorumlanmış ve bir mekanizma olarak ele alınmamıştır" | İngilizce iskelet, "bir" yığını. | "Gradyan hizalanmasına dayalı bir açıklama bu ilişkiyi gerektirmekte, ancak ilişki tek başına bir mekanizmayı göstermemektedir." (−3) |
| 14 | düşük | 07_ek:116 | "puan arasında oynatmaktadır"; "puan oynatmaktadır" | Konuşma dili, iki kez. | "değiştirmektedir" (0) |

## 6. Dokunulmaması gerekenler ve doğrulanamayanlar

Dokunulmasın: ilk rapordaki koruma listesi geçerli (01:16, 04:192, 04:514'ün ilk cümlesi, 05:24 ve 05:26, 07:112, 07:134). Yeni cümlelerden 04:295 ("Passing this check …"), 07:40 ("it stays open whether …"), 03:307 ("Blocks A and G were not blind") ve 04:558 ("Nor is the reverse shown") iyi yazılmış. `check_manuscript_claims.py` şu ibareleri de arıyor: "weaker question", "second driver tied to", "second and partly opposing term", "incomplete", "three of the four protocols", "covers three datasets". Kapsam dizisinin 01:39, 05:19 ve 06:12'de yinelenmesi sınırlama taşıyor, kesilmesi önerilmiyor. Teşekkürdeki beyan için öneri yok.

Doğrulanamayanlar: metin derlenmedi, proje kapıları çalıştırılmadı. Föyde yalnız iki yere bakıldı (8. satır için 855-873, 14. satır için 2871 civarı). 24. satırdaki "lies within" aralığın kesin bir sınır olduğunu varsayıyor; dayandığı föy satırına (643) bakılmadı. 40. satırdaki "a sheet that lists the reported numbers" ifadesinin depodaki dosyayı doğru anlatıp anlatmadığı denetlenmedi. 03:235'teki "Under a fixed coding" uzman olmayan okura kapalı; hangi kodlamanın kastedildiğinden emin olunamadığı için öneri yazılmadı.

## Uygulama kararları (ana oturum)

Hedefli düzeltme uygulanır; aşağıdaki ayrıklarla.

- Bulgu 4 ve 20 ("narrows the contrast more for the ViT" yerine "raises the ViT's similarity more"): uygulanır, çünkü H2 etkileşimi ImageNet başlatmasının ViT'in benzerliğini ResNet'inkinden daha çok artırmasıdır (föydeki tanım: I(σ) = [σ(V-IN) − σ(V-scr)] − [σ(R224-IN) − σ(R224-scr)]); özetteki "larger pre-training did not extend this" cümleciği aynen kalır.
- Bulgu 24: "the shift lies within" yazılmadan önce föy 643-649 açılıp aralığın neyin aralığı olduğu doğrulanır; kesin sınır değilse yalnız virgül düzeltmesi yapılır.
- Bulgu 40'ın son kalemi ("current reference sheet"): "the reference sheet from which the reported numbers are taken" biçiminde düzeltilir, çünkü depodaki dosya sayıların alındığı föydür.
- Bulgu 8: föy 855-873 açılıp kaynak ve hedef yönü doğrulandıktan sonra uygulanır.
- TR 3: Türkçe özet İngilizcedeki yeni ifadeyle eşlenir.
