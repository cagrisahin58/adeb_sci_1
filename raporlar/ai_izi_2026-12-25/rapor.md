# Üslup ve yapay zekâ izi denetimi (25.12.2026)

Bu rapor salt okur üslup denetçisinin son mesajıdır; ana oturum tarafından değiştirilmeden kaydedilmiştir. Okunan hâl: 0c9b616 kaydı (EN 26, TR 27 sayfa). Betik sayımı `oncesi.json` dosyasındadır. Bulguların uygulanma durumu bu dosyanın sonundaki "Uygulama kararları" bölümündedir.

## Genel hüküm

Metin büyük ölçüde deneyimli bir araştırmacının elinden çıkmış gibi okunuyor. Kalan izlerin çoğu kısaltmanın dikişlerinden geliyor; yapay zekâ kalıbı az. En zayıf iki bölüm `03_methodology.tex` (özellikle ön kayıt ve istatistik alt bölümleri) ile `04_experiments.tex` (özellikle IV-D, IV-H ve ikinci ekin blokları). Betiğin göremediği en belirgin makine izi, `05` ve `06` içinde yığılan "X and not Y" kalıbı. Önerim hedefli düzeltme; yeniden yazım gerekmiyor. Aşağıda 7 yüksek, 27 orta ve 11 düşük bulgu var. Önerilerin tamamı uygulanırsa metin kabaca 40 sözcük kısalır, ancak `03` tek başına yaklaşık 9 sözcük uzar; sayfa sayısı derlemeyle görülmeli.

## İngilizce bulgular

Dosyalar `paper/manuscript/` altındadır. Kısaltmalar: 01–07 = `sections/0X_*.tex`, 04z = `sections/04z_computational.tex`, main = `main.tex`. "…" değişmeyen kısmı gösterir.

| No | Şiddet | Tür | Dosya:satır | Alıntı | Sorun | Önerilen metin (fark) |
|---|---|---|---|---|---|---|
| 1 | yüksek | uzun cümle | 03:303 | "Before the main registration they were the three-model matrices of all three seed pairs on CIFAR-10 … ; … ; … ; … ; and the clean accuracies" | Beş noktalı virgüllü, 120 sözcüğü aşan tek cümle; hakemin en dikkatle okuyacağı yer. | "Before the main registration we had seen the three-model matrices of all three seed pairs on CIFAR-10, at the selected and last checkpoints, and on CIFAR-100, and the single-seed matrix of the eight-model pool. We had run desk analyses of these, of the SVHN pairs, of the training trajectories and of the published matrix of Mahmood et al.~\cite{mahmood2021robustness}. A mock run of the two-by-two code on real pair matrices with one panel member had given the directional terms of all three ViT seeds. Matrices of at most $200$ images included the first ViT seed against all seven panel members, trials of momentum PGD and TGR, and briefly trained versions of the design cells, whose clean accuracies and a small AutoAttack check were known." (0) |
| 2 | yüksek | dikiş | 05:64 | "our check of whether selecting checkpoints on images already seen in clean pre-training changes the result answers a weaker question … the leakage are not separable" | Bu denetim metnin başka yerinde anlatılmıyor; "the leakage" öncülsüz, iki çekimli fiil üst üste geliyor. | "Finally, our check of whether checkpoint selection on images already seen in clean pre-training matters cannot separate that leakage from the change of split. It therefore answers a weaker question than the one posed, and no result here rests on it." (−6) |
| 3 | yüksek | dikiş | 06:14 | "an association a gradient-alignment account requires and not a mechanism" | Telgraf cümlesi; makalenin kapanışında ilk okumada çözülmüyor. | "Input-gradient alignment tracks pairwise similarity on CIFAR-10, CIFAR-100 and ImageNetV2, which a gradient-alignment account requires but which does not establish a mechanism." (+2; 4 ile denkleşir) |
| 4 | yüksek | dikiş | 06:14 | "from the similarity between models against models outside the compared pair" | "models against models" tökezletiyor; son cümle bulanık. | "A cross-architecture transfer comparison should state its conditioning set and scale, and use models outside the compared pair to separate each target's vulnerability from pairwise similarity." (−2) |
| 5 | yüksek | dikiş | 04:197 | "so this bridge covers the CNN side only. H1 does not test the bridge, which only relates its contrast to the gap" | "bridge" gövdede tanıtılmadan geliyor (yalnız Şekil 2'de var). Aynı paragrafa S1, S3, S4, S6 ve S7 sıkışmış. | "The design has no ViT at native resolution, so this comparison covers the CNN side only. It lies outside H1 and only relates that contrast to the gap seen before registration." Yeni paragraf: "Initialization also changes the ViT's log vulnerability by …" (−1) |
| 6 | yüksek | altyazı | 04:439 | "In $\rho$(V-scr) in five conditions only the first row is registered … K-b, two data sets, two scales adds CIFAR-100" | Panel başlıkları cümleye işaretsiz gömülmüş, sözdizimi bozuk. $+0.150$ hükmü tartışma taşıyor ve 04:562'de zaten var. | "In the $\rho$(V-scr) panel only the first row is registered (K-b); the others are exploratory, and triangles are seeds. The K-b panel adds CIFAR-100 and the logit scale, where no band is registered; the descriptive ImageNetV2 panel has intervals over images only and no decision rule." (−10) |
| 7 | yüksek | dikiş | 03:108, 169, 74 | "The registered contrasts use the cell means"; "the null value of K-a" | K-a, H1, H2, H3 ve K-c yöntem metninde açılmadan kullanılıyor; tanımları yalnız Şekil 5'te ve IV'te. | 108: "The registered contrasts H1, H2 and H3, in order, use the cell means of …" (+6). 169: "the null value of the registered test K-a" (+3) ve "cancel from it" yerine "cancel" (−2). 74: "One recipe serves every cell." silinir (−5): "cell" orada henüz tanımsız, bilgi Şekil 2'de var. |
| 8 | orta | dikiş | 03:299 | "Pre-registration itself has been proposed for predictive modeling as a guard against data-dependent decisions" | Özet değerleri ile uygulama sapması arasına düşmüş, konu atlatıyor. | Cümle aynen paragrafın başına taşınır. (0) |
| 9 | orta | makine izi | 05:21, 57, 64; ayrıca 04:201, 05:60, 03:313 | "and not a cause located in the architecture"; "and not with one dedicated"; "test the attack and not the training budget" | Aynı "X and not Y" iskeleti V'te beş kez. 04:201 ve 05:60 kalabilir. | 21: "… names a measured dissimilarity to this panel without locating its cause in the architecture. The dissimilarity goes largely with …" (0). 57: "one mixed-loss recipe that was not dedicated to robust transformers" (−1). 64: "so matrices at other budgets vary only the attack budget, and the $L_2$ result concerns the protocol, not $L_2$ robustness" (−4) |
| 10 | orta | dikiş | 04:562 | "where H1 moves by $+0.020$, and at the epochs shared by the checkpointed runs the ImageNet-initialized ViT stays below" | İlgisiz üçüncü yargı cümlenin sonuna eklenmiş. | "… where H1 moves by $+0.020$. At the epochs that all checkpointed runs share, the ImageNet-initialized ViT stays below its ResNet counterpart in $\sigma$." (−1) |
| 11 | orta | dikiş | 04:543 | "Comparing the mean residuals of a common fit, finally, understates"; "both matching conditions of block B" | "finally"den sonra üç madde daha var. B'nin koşulları ancak sonraki paragrafta tanımlanıyor. | "Comparing the mean residuals of a common fit understates …" ve "In the four cell pairs that meet both matching conditions of block B (given below), none with a scratch-trained ViT, $\sigma$ differs by …" (0) |
| 12 | orta | uzun cümle | 04:116 | "holding that subset fixed does not remove the term, however, but enlarges it" | 52 sözcüklük cümlenin sonunda "not X but Y". | "… may reflect clean accuracy. Holding that subset fixed, however, enlarges the term (Section~\ref{subsec:scale})." (−5) |
| 13 | orta | dil | 04:426 | "How narrow the equivalence is shows in an exploratory family of scales" | "is shows" okuru yanlış yola sokuyor; aynı paragrafta "so that scale" da öyle. | "An exploratory family of scales, $\log x - \kappa\log(1-x)$, running from log ($\kappa = 0$) to logit ($\kappa = 1$), shows how narrow the equivalence is." (−2); "so this scale does not remove the target's vulnerability" (−1) |
| 14 | orta | uzun cümle | 01:39 | "against a CNN panel and on CIFAR-10 at $\eps = 8/255$, the design cannot separate architecture" | Üç bağımsız yargı virgülle dizilmiş, ilkinin içinde de sıralama var. | "… and on CIFAR-10 at $\eps = 8/255$. The design cannot separate …, and the ImageNetV2 panel is descriptive." (0) |
| 15 | orta | dikiş | 01:14 | "and the direction measured in this paper is the opposite of the first group's" | "the first group" adlandırılmamış; üç farklı yargı tek sıralamada. | "… transfer poorly under conventional attacks. The asymmetry measured here is opposite to the one most studies report (Section~\ref{subsec:prior})." (−2) |
| 16 | orta | terim | 04:66 | "Target vulnerability thus carries about half of the pair's direction" | "direction" makalede $\rho$ demek; burada log asimetrisi kastediliyor. | "Target vulnerability thus accounts for about half of the pair's asymmetry on CIFAR-10 …" (+1) |
| 17 | orta | noktalı virgül | 03:273 | "K-a is undecided if any seed pair has … ; the retained fraction is undecided if … ; H2 support also needs" | Üç kural noktalı virgülle zincirli. | "K-a is undecided if any seed pair has $G_s \leq \delta$, and H2 support also needs a positive logit estimate. The retained fraction is undecided if $\Gk{PGD} \leq \delta$, supported if its 90\% lower bound reaches $0.5$ and refuted if its upper bound falls below it." (+1) |
| 18 | orta | dikiş | 03:273; 04:182 | "the masking rule applies after the region is chosen" | "masking rule" önceden tanımlanmıyor. | 03: "and the gradient-masking flag is applied after the region is chosen" (+1). 04: "it stands after the masking check" (0) |
| 19 | orta | uzun cümle | 03:201 | "with all 1{,}000 logits and with normalization left as each RobustBench model applies it, which in the Singh et al. pairs" | 66 sözcük, iç içe ekler. | "… center crop to 224), with all 1{,}000 logits. Normalization is left as each RobustBench model applies it; in the Singh et al.\ pairs only the ViT-S does so internally." (−1) |
| 20 | orta | uzun cümle | 03:256 | "which removes every model-level property … in the spirit of the partial Mantel test, but not interactions" | "but not" fiilinden çok uzakta. | "… to each matrix, in the spirit of the partial Mantel test~\cite{smouse1986multiple}. The fit removes every model-level property that adds to both members of a pair, such as robustness or gradient norm, but not interactions or the block structure of the two families." (+1) |
| 21 | orta | dikiş | 03:64 | "at $\eps = 16/255$ ($\alpha = 4/255$) and, at $8/255$, with fifty steps"; "applies this one factor" | Sıralama paralel değil; "this one factor"ın öncülü ($\gamma$) belirsiz. | "at $\eps = 4/255$ ($\alpha = 1/255$), $\eps = 16/255$ ($\alpha = 4/255$) and fifty steps at $8/255$ (PGD-50)" (−2); "Our TGR applies the same $\gamma$ to the attention, QKV and MLP paths" (0) |
| 22 | orta | dikiş | 04:367 | "An exploratory check outside the family points the same way:" | Tek cümlelik kopuk paragraf. | Cümle değişmeden 04:364 paragrafının sonuna alınır. (0; yaklaşık bir satır kazanç) |
| 23 | orta | uzun cümle | 04:374 | "and $0.842$, and permuting models only within their family leaves all six" | 63 sözcükte üç ayrı çözümleme. | "…, and residuals restricted to CNN pairs give $0.963$, $0.929$ and $0.842$. Permuting models only within their family leaves …" (0) |
| 24 | orta | uzun cümle | 04:512 | "but the rule needs only one of its two conditions … has been uneven: among robust CIFAR-10 models" | Hangi koşulun yettiği anlaşılmıyor; ardından 63 sözcüklük cümle. | "…, but either of the rule's two conditions suffices. This value should not be read beyond …, since elsewhere the relation between CKA and transfer has been uneven. Among robust CIFAR-10 models …" (−2) |
| 25 | orta | dikiş | 04:577 | "In the pool the largest calibration term is $\|g\| = 0.0044$" | Havuz sayfalar önce geçiyor; "calibration term" hiç tanımlanmamış. | "In the eight-model pool the largest correction is $\|g\| = 0.0044$" (0) |
| 26 | orta | dil | 04:292 | "A preset flag on a thousand images does not prove that masking is absent" | Mantık kayması: bir şey göstermeyen, eşiğin aşılmaması. | "Passing this check on a thousand images does not prove that masking is absent" (0) |
| 27 | orta | dikiş | 04:548 | "supports neither reading, and block G becomes the primary one" | "one" en yakın ad olan "reading"e bağlanıyor. | "…, and block G becomes the primary block." (0) |
| 28 | orta | dil | 04:317; 05:64 | "counted as trained from scratch on indirect evidence" | "dolaylı kanıt üzerinde eğitilmiş" gibi okunuyor. 05:64'te ayrıca 53 sözcüklük virgül zinciri var. | 04: "counted, on indirect evidence, as trained from scratch" (0). 05: "… on one pair counted, on indirect evidence, as scratch-trained. The unpaired ViT-B of Mo et al.~\cite{mo2022adversarial} has …" (0) |
| 29 | orta | dikiş | 05:37 | "Several studies report the opposite direction" | Alt bölüm açılışında öncül yok: neyin tersi? | "Several studies report easier transfer from ViTs to CNNs~\cite{…}" (+3); "but not the reverse, contrary to our measurements" (−4); "so the question remains open for larger models" (+1) |
| 30 | orta | uzun cümle | 05:19 | "its equivalence is refuted, on the images that both models solve the ViT is a directionally weaker source" | Virgül eksik, üç yargı zincirli. Bir önceki satırdaki "Being unlike the panel … goes largely with being less robust" konuşma dili. | "On CIFAR-100 its equivalence is refuted. On the images that both models solve, the ViT is also a directionally weaker source, and on the logit scale it is the directionally stronger one …" (−1); "This dissimilarity, in turn, goes largely with lower robustness." (−3) |
| 31 | orta | dikiş | 04z:16 | "training pairs of the original cell"; "and the Mantel tests use" | "original cell" tanımsız; zaman kayması. | "The three original CIFAR-10 training pairs and their evaluations ran …" (−3); "the Mantel tests used" (0) |
| 32 | orta | uzun cümle | 06:12 | "while the cell meant to match the two models in accuracy missed its targets and decides nothing" | 54 sözcük; hücrenin "karar vermesi" kişileştirme. | "… largely explained by the robustness level. The cell meant to match the two models in accuracy missed its targets and carries no verdict." (0) |
| 33 | orta | dil | main:138 | "Adversarially trained ViTs look like weak transfer sources against CNNs"; "The term leaves the margin" | ViT ve CNN özette açılmamış. "leaves" iki cümlede zıt anlamda ("leaves the term within"). | "Adversarially trained Vision Transformers (ViTs) look like weak transfer sources against convolutional networks (CNNs), …"; "averaged over seven robust ResNet-family CNNs (the panel)"; "under each source's best attack"; "The term exceeds the margin". Toplam 250. |
| 34 | orta | dikiş | 03:64; 04:39 | Tablo 1'de "FGSM" | Yöntemde tanımı kalmamış; yalnız "MI-FGSM" geçiyor. | PGD cümlesinden sonra: "FGSM takes one step of size $\eps$." (+7; `src/attacks/fgsm.py` ile uyumlu) |
| 35 | düşük | dil | main:189 | "all conclusions are the authors', who verified" | İlgi zamiri iyelik ekine bağlanamaz. | "The study design, experimental protocol, and all conclusions are those of the authors, who verified …" (+1) |
| 36 | düşük | dil | 07:125 | "The predicted larger spread than on CIFAR-10 named the CIFAR-10 spread, then quoted as" | Öngörünün bir şeyi "adlandırması" tuhaf. | "The second prediction, a larger spread than on CIFAR-10, cited the then-quoted $10.45$ points; the measured …" (−2) |
| 37 | düşük | dil | 04:588 | "places every measured pair on the clean-accuracy gap" | Yanlış edat, çeviri kokusu. | "plots every measured pair against its clean-accuracy gap" (0) |
| 38 | düşük | dil | 04:591 | "this pair could crown either architecture as the stronger source" | Gazete dili. | "this pair could make either architecture the stronger source" (−1) |
| 39 | düşük | dil | 04:423; 02:49 | "on that scale and on CIFAR-100 reverses"; "such as a transfer matrix Caussinus" | Eksik virgüller yanlış bölünmeye yol açıyor. | "on that scale and, on CIFAR-100, reverses …"; "such as a transfer matrix, Caussinus …" (0) |
| 40 | düşük | terim | 04:571 | "The direction is positive under all four protocols" | "direction" yine işaret anlamında. | "The asymmetry is positive under all four protocols …" (0) |
| 41 | düşük | makine izi | 01:23–36 | "The first contribution is … The second contribution is … The third contribution is … The fourth contribution" | Dört paragraf aynı kalıpla açılıyor. | "The second is the decomposition, …" (−1); "The third is an intervention …" (−1) |
| 42 | düşük | makine izi | 01:12 | "a natural question followed: which family is more robust, and why?" | Hazır giriş kalıbı. | "the question became which family is more robust, and why." (−1) |
| 43 | düşük | altyazı | 04:609 | "no line is fitted, as pairs share models" | 04:588 eğim verdiği için çelişki gibi okunuyor. | "no line is drawn, as pairs share models" (0) |
| 44 | düşük | dil | 04:201 | "How large a part, the data do not settle, because" | Yapmacık devrik cümle. | "The data do not settle how large a part, because …" (0) |
| 45 | düşük | dil | main:181 | "The registration documents, the frozen analysis script and the cell tables are also time-stamped" | Önceki cümlenin listesi yineleniyor. | "The documents, script and tables are also time-stamped …" (−6) |

Tabloya girmeyen üç gözlem var. Kapsam dizisi ("target-correct protocol, log scale, CNN panel, CIFAR-10 at 8/255") 01:39, 05:19 ve 06:12'de neredeyse aynı sözcüklerle yineleniyor; sınırlama taşıdığı için kesilmesi önerilmiyor. Şekil altyazılarının hepsi koyu girişle açılıyor. Tablo 9'un dipnotu (04:496) ikincil sonuç da taşıyan uzun bir blok; tablo içeriği sayıldığı için öneri yazılmadı.

## Terim tutarsızlıkları

| Terim | Geçtiği biçimler | Örnek yer | Önerilen |
|---|---|---|---|
| Yönlü nicelik | directional residual, term, part, remainder | 03:146, 04:110, 04:158, 02:41 | $r_{ij}$ için "directional residual", $\rho$ için "directional term", $G$'nin parçası için "directional part"; 02:41'deki "remainder" → "residual" |
| direction | $\rho$; asimetrinin işareti; $i \to j$ sırası | 01:19, 04:571, 03:221 | İşaret için "sign" ya da "asymmetry" |
| cell | tasarım hücresi; matris girdisi | 03:108; 04z:16, 03:193 | Matris için "matrix entry"; 04z:16'da hiç değilse "matrix cells" |
| S1–S3 | ikincil çözümlemeler; Şekil 5'te sapma kodları | 04:197; `fig5_registry_map.pdf` | Şekil yeniden kurulursa sapmalara başka kod |
| Sıfırdan eğitilmiş | scratch-trained, trained from scratch, random-initialized | 04:178, 03:96, 03:108 | Sıfat olarak "scratch-trained"; 03:108'de "randomly initialized" |
| data set / dataset | data set, dataset | 03:35, 04:439; öteki yerler "dataset" | dataset (Şekil 11'in panel başlığında da "data sets" var) |
| Grey | Grey | 04:439, 04:599 | Gray (ABD) |
| XCiT-S12 | the XCiT-S12, XCiT-S12 | 03:306, 04:197, 04:432; 03:193 | Tanımlıksız "XCiT-S12" |
| premise | $p = 1$ önermesi; $p$ olasılığının kendisi | 04:574 "the premise $p$ is at least"; 07:148 | Önerme "premise", sayı "probability $p$" |
| Sıra virgülü | gövdede çoğunlukla yok; teşekkür, biyografi ve bazı başlıklarda var | main:72, main:189, 03:280 | IEEE dili virgüllüdür; tek geçişte bütün metne, yer yetmezse redaksiyona |

## Türkçe bulgular

Dosyalar `paper/manuscript_tr/` altındadır.

| No | Şiddet | Tür | Dosya:satır | Alıntı | Sorun | Önerilen metin (fark) |
|---|---|---|---|---|---|---|
| 1 | yüksek | dikiş | 05_tartisma:20 | "Panele benzememek ise büyük ölçüde daha az gürbüz olmakla birlikte görülmektedir." | "olmakla birlikte" Türkçede "olmasına rağmen" diye okunur, anlam tersine döner. | "Bu benzemezlik büyük ölçüde daha düşük gürbüzlüğe eşlik etmektedir." (−2) |
| 2 | yüksek | dil | 05_tartisma:38 | "Daha büyük modellerin durumu ise açıktır." | "açıktır" burada "bellidir" diye okunur. | "Bu soru daha büyük modeller için yanıtlanmamıştır." (+1) |
| 3 | yüksek | dil | 05_tartisma:20 | "kırılganlığı bölündükten sonra panel örnekleri ViT'e, ViT'in kendi örneklerinin dışarı transfer olduğu ölçüde" | "divided out" ve "transfer out" çevirisi. | "Hedeflerin beyaz kutu kırılganlığının etkisi arındırıldığında panel örnekleri ViT'e, ViT örneklerinin panele olduğu kadar zayıf transfer olmuştur." (−3) |
| 4 | yüksek | dikiş | 06_sonuc:14 | "modeller arasındaki benzerlikten, karşılaştırılan çiftin dışındaki modellere karşı ayrılmalıdır" | "against" çevirisi, yüklem çözülmüyor. | "her hedefin kırılganlığı da karşılaştırılan çiftin dışındaki modeller kullanılarak modeller arası benzerlikten ayrılmalıdır" (0) |
| 5 | orta | dil | 06_sonuc:12; main:87 | "mimari yönlü terimi … içinde bırakmaktadır" | "mimari" sıfat gibi okunuyor. | Sonuç: "mimarinin yönlü terim üzerindeki etkisi eşdeğerlik sınırının içinde kalmaktadır" (+2). Özet: "mimarinin yönlü terime etkisi $\pm0{,}10$ içinde kalmaktadır ($+0{,}003$)" (+1) |
| 6 | orta | dil | main:87 | "daha düşük doğruluk ve daha yüksek kırılganlık taşımaktadır" | Model doğruluk "taşımaz". | "ancak doğruluğu daha düşük, kırılganlığı daha yüksek kalmaktadır" (−1) |
| 7 | orta | dil | 01_giris:12 | "sınırlı kaldığı hâlde … götüren, özenle üretilmiş pertürbasyonlar olan çekişmeli örneklere" | Üst üste üç sıfat-fiil. | "küçük bir norm bütçesiyle sınırlı pertürbasyonlarla üretilen ve modeli yüksek güvenle yanlış sınıflandırmaya götüren çekişmeli örneklere (adversarial examples) karşı savunmasızdır" (−3) |
| 8 | orta | dil | 01_giris:12 | "hangi ailenin daha gürbüz olduğu ve bunun nedeni sorusu doğal olarak gündeme gelmiştir" | Tamlama bozuk. | "hangi ailenin neden daha gürbüz olduğu sorusu gündeme gelmiştir" (−4) |
| 9 | orta | dil | 05_tartisma:22 | "mimariye yerleştirilmiş bir nedeni ifade etmemektedir" | "located in" çevirisi. | "mimariden kaynaklanan bir nedene işaret etmemektedir" (0) |
| 10 | orta | dil | 05_tartisma:58; 06_sonuc:12 | "hücre bir karar verdirmemiştir" | Zorlama ettirgen. | 05: "ve hücreden bir karar çıkmamıştır" (0). 06: "hedeflerine ulaşamamış ve bir karara temel olmamıştır" (+1) |
| 11 | orta | dil | 05_tartisma:65 | "ikinci bir sürücü ekler" | "driver" çevirisi; paragrafın kipinden de kopuk. | "ikinci bir etken eklemektedir" (0) |
| 12 | düşük | dil | 05_tartisma:27 | "açıklanmayan kısmını neyin taşıdığı bilinmemektedir" | "what carries" çevirisi. | "benzemezliğin gürbüzlük düzeyiyle açıklanmayan kısmının kaynağı bilinmemektedir" (−1) |
| 13 | düşük | dil | 06_sonuc:12 | "bu örüntü daha büyük ön eğitimle genişlememektedir" | "larger pre-training" çevirisi. | "daha çok veriyle ön eğitim bu etkiyi artırmamaktadır" (+1) |
| 14 | düşük | dil | 01_giris:16 | "Bu ad bir görünümü betimlemekte ve nedenini açık bırakmaktadır." | İngilizce iskelet. | "Bu niteleme yalnız görünümü betimlemekte, nedenini belirtmemektedir." (−2) |
| 15 | düşük | dil | 01_giris:36 | "puan arasında oynatmaktadır" | Konuşma dili. | "puan arasında değiştirmektedir" (0) |

`tara.py` bu üç bölümde kesin ihlal bulmadı. Tartışmada "-maktadır" payı bandın biraz üstünde, "-mıştır" altında; okuyunca doğal duruyor, toplu ek değişikliği önerilmiyor.

## Dokunulmaması gerekenler

- 01:16: zayıf kaynak görünümünün iki olası nedenini ayıran paragraf, girişin en iyi yeri.
- 04:192: "H3 needs a narrower reading than its decision suggests" ile başlayan paragraf; sınırlamayı açık ve ölçülü söylüyor.
- 04:512'nin ilk cümlesi, "The most consequential result limits our own headline": vurgulu ama içi dolu, yazarın sesi duyuluyor.
- 05:26 ve 05:24: bilinmeyeni düz söyleyen iki kısa paragraf.
- 07:112 ve 07:133'teki "deliberately not as a ratio …" ve "we report the slope rather than a correlation": kalıba benziyor ama gerekçe taşıyor; dosya başındaki nota göre denetim de arıyor.

## Denetçinin doğrulayamadıkları

- Metin derlenmedi; satır ve sayfa etkisi yalnız sözcük farkından tahmin. Proje kapıları çalıştırılmadı. 6. satır altyazıdan $+0.150$ değerini çıkarıyor, 33. satır özeti tam 250'ye getiriyor; ikisi de kapıdan geçirilmeli.
- Atıfların içeriği ve sayıların föyle uyumu denetlenmedi.
- $R^2 = 0.201$ değeri (05:60) makalede başka yerde geçmiyor; dayandığı çözümleme yalnız 03:303'te "desk analyses" diye anılıyor. Okur kaynağını göremez; kısa bir çözüm önerilemedi.
- İkinci yazarın biyografisinde derece bilgisi yok; derginin bunu şart koşup koşmadığına bakılmadı.

## Uygulama kararları (ana oturum)

Öneri hedefli düzeltmedir; yeniden yazım yapılmayacaktır. İngilizce 45 ve Türkçe 15 bulgu aşağıdaki ayrıklarla uygulanır.

- 6 numaralı bulguda altyazıdaki "$+0.150$ at $\eps = 16/255$ lies outside $\pm0.10$" cümleciği korunur, çünkü şekil bu değeri renkli basıyor ve olumsuz bir sonucun şeklin altında da söylenmesi gerekiyor. Yalnız panel adlarının cümleye gömülmesi düzeltilir.
- S1–S3 kod çakışması için şekil yeniden kurulmaz (Şekil 5'te boy payı yok). Sapma kayıtlarının kendi kodları S1–S3'tür; yöntemdeki sapma paragrafına kısa bir açıklama eklenir.
- Şekil 11'in panel başlığındaki "data sets" yazımı şekilde kalır; metin "dataset" biçiminde birleştirilir.
- Sıra virgülü toplu değiştirilmez; derginin redaksiyonuna bırakılır.
