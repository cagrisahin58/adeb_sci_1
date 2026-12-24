# Atıf ve kaynakça denetimi, 25.12.2026

Denetlenen kaynakça `paper/manuscript/references.bib` (94 girdi), denetlenen metin `paper/manuscript/main.tex` ile `sections/01` ile `07` arasındaki bölümlerdir. Metinde 152 atıf kullanımı ve 80 ayrı anahtar vardır. Düzeltme öncesi kaynakça bu klasörde `references.bib.once` adıyla durur. Metin dosyalarına dokunulmadı, girdi silinmedi ya da eklenmedi, commit yapılmadı.

## Özet

Kaynakçada uydurma, geri çekilmiş ya da düzeltme notu almış kaynak yoktur. 18 girdinin künyesi düzeltildi. En önemli ikisi, CIFAR teknik raporunun yazarı (belgenin kendisinde yalnız Krizhevsky var) ve Awad ve ark. çalışmasının artık VISAPP 2026 bildirisi olmasıdır. Makale düzeltmelerden sonra 32 sayfa, 80 kaynak ve sıfır BibTeX uyarısıyla derlendi.

Metinde üç cümle kaynağıyla uyuşmuyor. Pinto ve ark. için yazılan "tarifi sabit tutan karşılaştırma" kaynağın yaptığının tersidir. Tramèr ve ark. savunmaların sabit saldırılarla değil, çoğunlukla uyarlanır saldırılarla değerlendirilmiş olduğunu söyler. TGR için yazılan "original settings" ise yöntemin özgün ölçek katsayılarıyla örtüşmez.

En ağır bulgu eksik kaynaktır. Hwang ve ark. (ECCV 2024) iki yönlü aktarımdan simetrik ve logaritmik bir model benzerliği tanımlar, Maho ve ark. (ICCV 2023) ise aktarımı hedefin beyaz kutu eğrisine göre ölçekler. İkisi de `02_related_work.tex` satır 39'daki yenilik cümlesinin en yakın komşusudur, önceki taramalarda ve metinde anılmamıştır. Okuduğum kadarıyla ikisi de üçlü ayrıştırmayı yapmıyor, dolayısıyla iddia düşmüyor, ancak bu iki çalışma anılmadan savunulması zordur.

## Sınıf sayıları

| Class | Count | Entries |
|---|---|---|
| VERIFIED | 86 | 85 from the script, plus `rw2019timm` (Zenodo DOI, confirmed by Scite) |
| SUSPECT | 0 | |
| HALLUCINATED | 0 | |
| NOT_FOUND | 0 | The script returned 5; all are in the NO_ID or unresolved rows |
| NO_ID (real, no DOI or arXiv id) | 7 | `krizhevsky2009learning`, `netzer2011reading`, `engstrom2019robustness`, `rade2022reducing`, `mantel1967detection`, `wang2020improving`, `zhu2024enhancing` |
| Unresolved (own submission) | 1 | `sahin2026behavioral` |
| RETRACTED or NOTICE | 0 | 86 DOI or arXiv identifiers sent to Scite, no editorial notice, no predatory journal |

NO_ID satırındaki yedi girdiden yalnız CIFAR raporu bu turda belgesinden okundu. Diğer altısının varlığı 31.10.2026 denetimine dayanır (iclr.cc, PubMed PMID 6018555 ve benzeri kayıtlar), bu turda yeniden bakılmadı. Betik çıktıları `betik.json` (düzeltme öncesi) ve `betik_sonra.json` (düzeltme sonrası) dosyalarındadır; ikisi de 85 VERIFIED, 5 NOT_FOUND, 4 GRI_LIT verir.

## Uygulanan künye düzeltmeleri

| Key | Before | After | Source |
|---|---|---|---|
| krizhevsky2009learning | Krizhevsky, Alex and Hinton, Geoffrey | Krizhevsky, Alex; address Toronto, ON, Canada | Title page of the report PDF and the CIFAR page at cs.toronto.edu |
| awad2025defense | arXiv preprint, 2025, second author "Akrm, Mahmoud" | Proc. 21st VISAPP, pp. 539-549, 2026, DOI 10.5220/0014231700004084, second author "Mohamed, Mahmoud" | Crossref, Scite, author line of the paper |
| zhang2024why | no pages, venue tag (S&P) | pp. 3365-3384, tag (SP) as in the other S&P entry | Crossref, Semantic Scholar |
| singh2023revisiting | no pages or DOI, "Naman D." | pp. 13931-13955, DOI 10.52202/075280-0614, "Naman Deep" | NeurIPS proceedings, Crossref |
| addepalli2022efficient | no pages or DOI | pp. 1488-1501, DOI 10.52202/068431-0109 | NeurIPS proceedings, Crossref |
| kornblith2019similarity | no volume or pages | PMLR 97, pp. 3519-3529 | PMLR page |
| salman2020adversarially | no pages | pp. 3533-3545 | NeurIPS proceedings |
| springer2021little | no pages | pp. 9759-9773 | NeurIPS proceedings, Semantic Scholar |
| tramer2020adaptive | no pages | pp. 1633-1645 | NeurIPS proceedings |
| dosovitskiy2021image | ten authors "and others" | all twelve authors | arXiv API |
| croce2020reliable, rice2020overfitting | PMLR series and volume missing | PMLR 119 | PMLR pages |
| zhang2019theoretically, cohen2019certified | PMLR series and volume missing | PMLR 97 | PMLR pages |
| liu2017delving | "Proceedings of the 5th International Conference on ..." | "Proc. International Conference on ..." as in the other ICLR entries | Consistency |
| demontis2019adversarial | "... Symposium (USENIX Security 19)" | "Proc. 28th USENIX Security Symposium" | USENIX page (pp. 321-338 confirmed) |
| adam2019reducing, wightman2021resnet | `@misc`, preprint line in roman | `@article`, same form as the other preprints | Consistency |

Vaswani, Carmon ve Balduzzi girdilerinde sayfa hâlâ yoktur. NeurIPS sayfaları bu üçü için sayfa vermiyor, tek kaynaktan gelen sayı yazılmadı. Konferans ve dergi adları kaynakça boyunca açık yazılmıştır; IEEE'nin kısaltmalı biçimine (Proc. IEEE Conf. Comput. Vis. Pattern Recognit. gibi) geçmek bütün girdileri değiştireceği için uygulanmadı, dizgi aşamasında dergi de yapabilir. `sahin2026behavioral` girdisi "submitted" notunu taşıdığı hâlde "in Proc. ATEEC 2026" biçiminde basılıyor; karar gelince güncellenmesi zaten BEKLEYEN_KARARLAR K5'te kayıtlıdır.

Türkçe aynanın ayrı bir kaynakçası yoktur, `main.tex` satır 140 İngilizce dosyayı okur. Bu yüzden düzeltmeler bir sonraki Türkçe derlemede kendiliğinden geçer. `paper/bildiri/bildiri.bib`, `manuscript_v2` ve `manuscript_v3` kopyaları eski künyeleri taşır, dokunulmadı.

## Atıf ile bağlamın uyumu

### Uymayan ve kısmen uyan atıflar

| Key | Location | Claim in text | What the source says | Verdict | Proposed wording |
|---|---|---|---|---|---|
| pinto2022impartial | 02:23 | "Comparisons that hold the recipe fixed have also been urged on general grounds" | "we do not modify the training recipes of CNNs and Transformers to ensure that they are at their current best" (p. 2, repeated on p. 4). Topic is covariate shift, calibration and OOD detection, not adversarial attacks | Uymuyor, yüksek | "Outside the adversarial setting, with each family trained by its own standard recipe, Pinto et al.~\cite{pinto2022impartial} find no clear winner between recent CNNs and transformers." |
| tramer2020adaptive | 02:55 | "defenses judged robust under fixed attacks fall to adaptive ones" | "nearly all defense evaluations we study do perform adaptive attacks"; thirteen defenses fall "despite attempting to perform evaluations using adaptive attacks" | Uymuyor, yüksek | "Tram\`er et al.~\cite{tramer2020adaptive} circumvent thirteen published defenses, nearly all of which had already been evaluated with adaptive attacks." |
| zhang2023tgr | 05:74 (setting given at 03:68) | "TGR ran with its original settings in adapted form"; one $\gamma = 0.5$ on attention, QKV and MLP | Paper: 0.25 for attention and MLP, 0.75 for QKV (p. 6). Released code: 0.25, 0.75, and 0.5 for MLP. Step size $\eps/T$, whereas 03:68 uses 2/255 | Uymuyor, orta | "TGR ran in an adapted form, with one scaling factor in place of the component-wise factors of the original, and without a check that ..." |
| zhao2025revisiting | 02:55 | "restrict the pool to samples every model classifies correctly" | 5000 images correctly classified by the four CNNs; the ViT target is not in that condition (its clean accuracy on the pool is 94.7%) | Kısmen, düşük | "... to samples that all of their CNN models classify correctly" |
| hurley2009comparing | 07:40 | three measures "all scale-invariant" | Covers Hoyer and Gini. The share of components below 1% of the maximum is not among its measures, although its scale invariance is immediate | Kısmen, düşük | Move the citation directly after "the Gini coefficient" |
| chen2023understanding | 02:39 | "exploit the different inductive biases of CNNs and ViTs" | Attacks the bias both families share and suppresses the part unique to ViTs (abstract only) | Kısmen, düşük | "attack the inductive bias the two families share and suppress the part unique to ViTs" |

Türkçe metinde aynı üç uyumsuzluk `02_ilgili_calismalar.tex` satır 23 (Pinto) ve 53 (Tramèr) ile `05_tartisma.tex` satır 75'te (TGR) bulunur.

### Uyan atıflar

"Tam metin" ilgili bölümün makalenin kendisinden okunduğunu, "özet" yalnız özetin okunduğunu belirtir.

| Key | Location | Claim | Basis |
|---|---|---|---|
| szegedy2014intriguing, goodfellow2015explaining | 01:12 | Small perturbations cause confident misclassification | Özet |
| dosovitskiy2021image, vaswani2017attention, he2016deep | 01:12, 02:21, 03:57 | Origin of ViT, attention and ResNet | Künye; içerik okunmadı |
| bai2021transformers | 01:14, 02:21 | No adversarial advantage under a unified setup; better out of distribution | Tam metin |
| benz2021adversarial | 01:14 (iki kez), 02:21, 05:41 | ViTs more robust; ViT to CNN transfers more ("the transferability from CNN to ViT is often lower than 20%, while the opposite scenario is higher"); frequency analysis | Tam metin |
| mahmood2021robustness | 01:14, 02:39, 02:55, 03:221, 05:41, main:180 | Low cross-family transfer; both-correct condition (Eq. 2 and 3); diagonal uses an independent copy; pre-training at scale | Tam metin. ImageNet köşegeni ölçülmemiş, 05:41 CIFAR-10 için doğru |
| shao2022adversarial | 01:14, 02:21, 02:39, 05:41 | More robust; less high-frequency content; ViT examples transfer better to CNNs; ImageNet-21K weights | Tam metin (Sec. 5.2.2, Fig. 4) |
| naseer2022improving | 01:14, 02:39, 05:74 | Low transfer due to suboptimal attacks; self-ensemble, token refinement | Tam metin |
| bhojanapalli2021understanding | 02:21 | At least as robust with enough pre-training data | Özet |
| raghu2021vision | 02:21 | Representations differ measurably (CKA) | Tam metin |
| madry2018towards | 02:19, 03:68, 03:80 | PGD and adversarial training | Özet |
| croce2021robustbench | 01:19, 02:19, 03:195, 04:47, main:180 | WideResNets lead CIFAR-10; 62.76% for the Gowal WRN-28-10 | Sıralama tablosu 25.12.2026'da okundu. İlk iki sıra WRN-94-16; 62.76 doğru |
| wu2020skip | 02:19 | Skip connections affect transferability | Özet |
| xie2020intriguing | 02:19 | Clean and adversarial images induce different BN statistics | Tam metin (Fig. 5) |
| mo2022adversarial | 02:23, 03:98, 03:203, 05:65, 05:80 | ViT adversarial training depends on pre-training, also on CIFAR-10; short ImageNet schedule | Tam metin (Sec. 3.1; 10 epochs on ImageNet) |
| debenedetti2023light | 02:23, 03:195 (iki kez), 05:65 | Light recipe; XCiT fine-tuned from adversarial ImageNet pre-training | Tam metin (Sec. IV-B) |
| singh2023revisiting | 02:23, 03:203, 04:387, 05:80 | ConvStem and training scheme matter; initialized from clean models; models released | Tam metin |
| jain2024towards | 02:23 | Softmax underflow in attention causes gradient masking | Tam metin |
| wu2025vision | 02:23 | ViTs surpass WideResNets with diffusion data | Tam metin (özet ve giriş) |
| ali2024adversarial | 02:23 | Direct ViT and CNN comparison in IEEE Access | Özet |
| papernot2016transferability | 02:35 | Transfer enables black-box attacks | Özet |
| demontis2019adversarial | 01:29, 02:35, 03:148, 03:255, 05:24 | Target vulnerability, alignment, surrogate complexity | Tam metin. Girişte üç etken açıkça sayılıyor |
| adam2019reducing | 02:35 | Asymmetry explained by gradient norms, same architecture | Tam metin (Sec. 3.4) |
| zhang2024why | 01:19, 02:35, 03:255, 05:24 | Per-input gradient similarity (Def. 2) and its mean; trade-off with smoothness | Tam metin |
| springer2021little | 02:35 | Slightly robust surrogates transfer well | Özet |
| awad2025defense | 02:35, 05:24 | 36 models; robust surrogates transfer better in all four directions | Tam metin |
| wei2022towards, ma2023transferable | 02:39 | Skips attention gradients; momentum integrated gradients across families | Tam metin |
| zhang2023tgr | 01:34, 02:39, 03:68, 07:96 | Suppresses extreme token gradients | Tam metin (ayar sorunu yukarıda) |
| liu2023comprehensive | 02:39, 03:203, 04:393, 05:80 | Heat map among robust ImageNet models (Fig. 8) | Tam metin |
| sitawarin2024pubdef | 02:39 | Transfer recorded over 24 source models | Tam metin (Fig. 3: 24 sources by 11 attacks). 31.10 raporundaki belirsizlik kapandı |
| caussinus1965contribution | 01:29, 02:47, 03:148 | Quasi-symmetry model | Tam metin, Fransızca özgün sayfa 70 (gösterim sınırlı okundu) |
| jiang2011statistical | 02:47, 03:178 | Orthogonal split into gradient and cyclic flows | Tam metin. $K-1$ ve $(K-1)(K-2)/2$ sayıları bu biçimde aranıp bulunmadı, tam çizge için ayrışımdan çıkar |
| balduzzi2018reevaluating | 02:47 | Hodge split explains when Elo makes sense | Tam metin (Prop. 3) |
| smouse1986multiple | 02:47, 03:258 | Extends the Mantel test to further matrices | Özet (kısaltılmış) |
| carlini2019evaluating | 02:55 | Masking and unconverged attacks | Tam metin (Sec. 4.8) |
| carlini2017towards, croce2020reliable | 02:55, 03:68 | Stronger attacks | Özet |
| liu2017delving, dong2018boosting | 02:55, 03:68, 07:96 | Images all models classify correctly; MI-FGSM | Tam metin |
| ravikumar2023trend | 02:55, 03:221 (iki kez) | Both-correct subset; success on the source as denominator | Tam metin (Eq. 1). `fig_protokol_kumeleri_veri.py` maskesi (hedef doğru, kaynak doğru, kaynak yanıldı) bu tanımla örtüşüyor |
| li2023tabench, yu2025reliable, waseda2023closer | 02:55 | Fixed scoring; three aggregation protocols; same and different mistakes | Tam metin |
| zhang2019theoretically | 02:55 | Natural plus boundary error | Tam metin |
| touvron2021training | 03:57, 03:120, main:180 | Random erasing, label smoothing, RandAugment; weights | Tam metin (Table 9: mixup, CutMix, random erasing) |
| wightman2021resnet | 03:57, main:180 | A1 recipe | Tam metin |
| steiner2022how | 03:120, main:180 | ImageNet-21k AugReg ViT-Ti/16 | Tam metin (Table 1) |
| yalniz2019billion | 03:120, main:180 | Billion-image semi-weakly supervised ResNets | Tam metin (Sec. 4.4) |
| kornblith2019similarity | 04:599 | Linear CKA | Özet |
| rice2020overfitting | 03:80, 03:195 | PGD in training mode in the reference code | Kod okundu: `model.train()` ardından `attack_pgd` |
| loshchilov2016sgdr, loshchilov2017decoupled | 03:85 | Cosine schedule, AdamW | Özet |
| gowal2020uncovering | 03:195, 04:47, 05:53 | Larger model, extra data, stronger recipe | Özet |
| recht2019imagenet | 01:19, 03:203, 04:384, main:180 | ImageNetV2 | Özet |
| hendrycks2019using, salman2020adversarially | 03:195, 03:203, 04:454 | Panel checkpoints | Özet |

### Bakılamayan kaynaklar

Şu kaynakların içeriğine bu turda bakılmadı: `mantel1967detection` (Smouse ve ark. özeti testin kaynağı olarak anıyor), `netzer2011reading`, `krizhevsky2009learning` (yalnız kapak sayfası), `rw2019timm`, `engstrom2019robustness`, `carmon2019unlabeled`, `wong2020fast`, `sehwag2022robust`, `addepalli2022efficient`, `rade2022reducing`, `pang2022robustness`, `wang2023better`, `jia2022lasat`, `chen2024data`, `peng2023robust` ve `sahin2026behavioral`. Hepsi veri kümesi, yazılım ya da panel modeli kaynağıdır, içerikten bir iddia aktarmaz. Panel modellerinin RobustBench kayıtlarıyla eşleşmesi 31.10.2026 denetimine dayanır.

## Hayalet ve yetim listesi

Metinde geçip kaynakçada olmayan anahtar yoktur, yinelenen anahtar yoktur, İngilizce ve Türkçe metin aynı 80 anahtarı anar. Kaynakçada olup hiç anılmayan 14 girdi şunlardır: `wang2020improving`, `tramer2018ensemble`, `guo2018countering`, `cohen2019certified`, `zagoruyko2016wide`, `xie2020adversarial`, `paul2022vision`, `moosavi2017universal`, `zhu2024enhancing`, `lyu2024adaptive`, `chalasani2020concise`, `tsipras2019robustness`, `fu2022patchfool`, `gu2022vision`. Bunlar basılan kaynakçaya girmez, dosyadan silinmeleri makaleyi değiştirmez. Silinmeleri önerilir, karar üstündür.

## Güncellik

| Year | In .bib | Cited |
|---|---|---|
| 1965-1986 | 3 | 3 |
| 2009-2014 | 5 | 5 |
| 2015-2018 | 14 | 10 |
| 2019-2020 | 25 | 20 |
| 2021-2022 | 24 | 21 |
| 2023-2026 | 23 | 21 |

Anılan 80 kaynağın 62'si 2019 ve sonrasındandır. 2015 öncesi sekiz girdinin sekizi de anılıyor ve sekizi de kalmalıdır.

| Key | Decision | Reason |
|---|---|---|
| caussinus1965contribution | Temel kaynak, kalmalı | Yarı simetri modelinin özgün kaynağı; ayrıştırma ona dayandırılıyor |
| mantel1967detection | Temel kaynak, kalmalı | Kullanılan permütasyon sınamasının özgün kaynağı |
| smouse1986multiple | Temel kaynak, kalmalı | Kısmi Mantel sınamasının özgün kaynağı |
| hurley2009comparing | Temel kaynak, kalmalı | Hoyer ve Gini ölçülerinin özelliklerini kanıtlayan kaynak |
| krizhevsky2009learning | Temel kaynak, kalmalı | CIFAR veri kümesi; veri sahibi bu raporun anılmasını istiyor |
| netzer2011reading | Temel kaynak, kalmalı | SVHN veri kümesi |
| jiang2011statistical | Temel kaynak, kalmalı | Önerme 1'in dayandığı Hodge ayrışımı |
| szegedy2014intriguing | Temel kaynak, kalmalı | Çekişmeli örneği tanıtan çalışma |

2015 ile 2018 arasındaki anılan on kaynak da yöntemin, mimarinin ya da protokolün özgün kaynağıdır (PGD, MI-FGSM, C&W, ResNet, dikkat, SGDR, ilk aktarım çalışmaları, Elo çözümlemesi). Yaşı nedeniyle çıkarılması gereken anılan kaynak bulunmadı. Uymayan üç atıf dışında zayıf bağlı iki atıf vardır: 02:19'daki `wu2020skip` ve `xie2020intriguing` cümlesi makalenin sonraki hiçbir bölümüne bağlanmıyor. Yer gerekirse ilk çıkarılacak cümle odur.

02:19'daki sıralama cümlesi yalnız 2021 tarihli kıyaslama makalesine dayanıyor. Bugünkü birinci model Bartoldson ve ark. (2024) çalışmasından geldiği için o atıfla güncellenebilir.

## Eksik güncel çalışmalar

Arama alphaXiv, Scite ve Consensus üzerinden yapıldı. Aşağıdaki sekiz adayın kimliği Crossref ya da arXiv ile doğrulandı, BibTeX kayıtları `onerilen_yeni.bib` dosyasındadır.

| Key | Reference | Finding | Sentence it bears on | Relation |
|---|---|---|---|---|
| hwang2024similarity | Hwang ve ark., ECCV 2024, 10.1007/978-3-031-73113-6_7 | SAT, iki yöndeki aktarımın ortalamasının logaritmasıdır, iki modelin de doğru bildiği görüntülerde hesaplanır. 69 ImageNet modelinde mimari farkı benzerliği eğitim farkından daha çok düşürür (ortalama 2.73'e karşı 3.27 ve 3.44) | 02:39 yenilik cümlesi; 03:148 $\simt$ tanımı; 02:55 | Sınırlıyor. Eklenmesi zorunlu görünüyor |
| maho2023choose | Maho ve ark., ICCV 2023, 10.1109/ICCV51070.2023.00419 | Aktarımı hedefin beyaz kutu ve kara kutu bozulma eğrileri arasına yerleştirerek ölçekler; 48 modelin kaynak ve hedef matrisini verir | 02:39 yenilik cümlesi; 03:148 $w_j$ ile ölçekleme | Sınırlıyor. Eklenmesi zorunlu görünüyor |
| west2026adversarial | West ve ark., arXiv 2612.15845 (09.12.2026) | RobustBench modellerinde CKA ile aktarım ilişkisi katmana bağlıdır: CIFAR-10 $\Linf$ için çoğu katmanda artı, 4. katmanda $r = -0.804$; ImageNet'te sıfıra yakın | 04:599 kısmi Mantel ve CKA cümlesi | Kısmen çelişiyor |
| klause2025exploring | Klause ve Bunzel, TrustCom 2025, 10.1109/TrustCom66490.2025.00175 | Standart CNN'lerde CKA ile aktarım başarısı arasında tek saldırı düzeyinde açık bir örüntü bulunmaz | 04:599 | Sınırlıyor. arXiv sürümü okundu |
| aldahdooh2026adversarial | Aldahdooh ve ark., Neural Comput. Appl. 38(5):92, 2026, 10.1007/s00521-025-11734-0 | ViT ve hibrit ViT üzerinde üretilen kara kutu saldırılar CNN'lere geçer, tersi geçmez | 01:14 ve 05:41 karşı yönü bildirenler listesi | Çelişiyor. Dergi özeti ve 2021 ön baskısı okundu |
| wang2024revisiting | Wang ve ark., CVPR 2024, 10.1109/CVPR52733.2024.02330 | ViT-L/16'nın çekişmeli eğitiminde ImageNet-1K yerine 21K kullanmak gürbüzlüğü 1.4 puan artırır; daha büyük veri ve model daha çok artırır | 05:41 "the amount of data finds no support ... larger models are an open case" | Sınırlıyor. Temiz ön eğitim değil çekişmeli ön eğitim |
| bartoldson2024adversarial | Bartoldson ve ark., ICML 2024, arXiv 2404.09349 | Çekişmeli eğitim için ölçekleme yasaları; CIFAR-10 sıralamasının birinci modeli (WRN-94-16, 73.71) | 02:19 "wide residual networks at the top" | Destekliyor, öncelik düşük |
| hofman2023preregistration | Hofman ve ark., arXiv 2311.18807 | Kestirimci modellemede ön kayıt için şablon ve nitel çalışma | 03:302 ya da 01:19 ön kayıt cümlesi | Destekliyor. Metin ön kayıt uygulamasını hiçbir kaynağa bağlamıyor |

Yenilik cümlesi için önerilen yazım (02:39, "In a search of the transfer literature" cümlesinden önce): "Closest to our symmetric term, Hwang et al.~\cite{hwang2024similarity} score the similarity of two models by the log of their transfer rates averaged over both directions, and Maho et al.~\cite{maho2023choose} normalize transfer by the target's white-box and black-box distortion curves. The first leaves out vulnerability and direction, the second does not separate a symmetric part." Ardından gelen "we did not find a study" cümlesi bu haliyle kalabilir, tarama tarihinin güncellenmesi gerekir. Bu yazım iki makalenin ilgili bölümlerinin okunmasına dayanır, eklerinin tamamı okunmadı.

Güncellikten ayrı iki eksik daha vardır. 03:120'de kullanılan TrivialAugment (Müller ve Hutter, ICCV 2021) ve 03:270'teki TOST (Schuirmann, 1987) hiçbir kaynağa bağlanmamış; ikisinin doğrulanmış kaydı da aynı dosyadadır. Holm düzeltmesi de atıfsızdır, onun kaynağını bu turda doğrulamadım.

Jones ve ark. (UAI 2022, PMLR 180:928-937) çok yakın bir dayanaktır: çekişmeli gürbüzlük arttıkça farklı mimarilerin gösterimleri ve girdi gradyanları birbirine benzer. Bu, 04:599 ve 05:19'daki "benzemezlik büyük ölçüde gürbüzlük düzeyiyle açıklanır" hükmünü destekler. DOI ve arXiv kimliği olmadığı ve 2023 öncesine düştüğü için aday listesine konmadı. `rade2022reducing` ve `mantel1967detection` için yapılan istisna buraya da uygulanabilir.

### Makaleyle çelişen ya da onu sınırlayan bulgular

Aktarım yönünde Aldahdooh ve ark. (2026) makalenin ölçtüğünün tersini bildirir, bu nedenle karşı yönü bildiren üç çalışmanın yanına yazılmalıdır. CKA konusunda West ve ark. ile Klause ve Bunzel, gösterim benzerliğinin aktarımı düzenli biçimde izlemediğini gösterir; 04:599'daki artı ilişki yalnız sondan bir önceki katmanda ölçüldüğü için bu sınır cümlede belirtilmelidir. Hwang ve ark. standart eğitilmiş ImageNet modellerinde mimarinin ağır bastığını bulur, G bloğu ise gürbüz modellerde gürbüzlük düzeyini öne çıkarır. İki sonuç farklı model kümelerine aittir, ama gerilim metinde anılmaya değer.

Kaynakçada zaten bulunan iki çalışma makalenin C1 sonucunu destekliyor ve bu amaçla kullanılmamış. Mo ve ark. ViT'lerin çekişmeli eğitiminde ImageNet-21K ön eğitiminin ImageNet-1K'dan daha iyi olmadığını, hatta biraz kötüleştirdiğini bildirir (Sec. 3.1). Liu ve ark. ImageNet üzerinde 21K ön eğitimli Swin-B'nin sıfırdan eğitilenle benzer sonuç verdiğini yazar. İkisi de gürbüz doğruluğu ölçer, benzerliği değil; 05:41'deki "More pre-training data did not add to this" cümlesine bu kayıtla eklenebilir.

## Yöntem notları

E-posta konusunda bir sapma oldu. Görevde e-posta gönderilmemesi istenmişti, ancak `bib_dogrula.py` satır 19 kullanıcının e-posta adresini her istekte User-Agent başlığında gönderiyor. Betiği okumadan arka planda başlattım, fark edince durdurdum. O sırada Crossref'e ve muhtemelen arXiv'e belirsiz sayıda istek bu adresle gitmiş olabilir; günlük arabellekte kaldığı için sayısı bilinmiyor. Bu klasördeki iki JSON, adresi çıkarılmış bir kopyayla üretildi. Betiğin aslı değiştirilmedi, düzeltilmezse sonraki her koşuda adres yine gider.

Scite'a 9 çağrı yapıldı (6 doğrulama, 3 arama). Consensus'ta 6 arama yapıldı; ücretsiz katman arama başına üç sonuç verdiği için bu tarama eksiksiz sayılmamalıdır. DBLP bot doğrulaması istediği için kullanılmadı. Yapay zekâ destekli özetler yerine makale metinleri okundu, ancak "tam metin" işareti ilgili bölümlerin okunduğu anlamına gelir, baştan sona okuma anlamına gelmez.

Derleme `paper/manuscript/main.pdf` dosyasını değiştirdi (32 sayfa, 1.031.798 bayt; önceki 1.031.908). Türkçe makale derlenmedi.
