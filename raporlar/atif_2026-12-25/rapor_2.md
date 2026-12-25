# Atıf ve kaynakça denetimi, ikinci tur, 25.12.2026

Denetlenen kaynakça `paper/manuscript/references.bib` (95 girdi), denetlenen metin `paper/manuscript/main.tex` ile `sections/01` ile `07` arasındaki bölümlerdir. Metinde 134 atıf çağrısı, 160 anahtar kullanımı ve 95 ayrı anahtar vardır. Düzeltme öncesi kaynakça `paper/manuscript/references.bib.bak2` adıyla durur. Metin dosyalarına dokunulmadı, derleme ve git kaydı yapılmadı.

## Özet

Kaynakçada uydurma, geri çekilmiş ya da uyarı almış kaynak bulunmadı. On girdinin künyesi düzeltildi. En önemlisi Li ve ark. (2023) çalışmasıdır: ön baskı olarak duruyordu, oysa MILCOM 2023 bildirisi olarak yayımlanmış.

Metinde kaynağıyla tam örtüşmeyen bir cümle var, o da orta şiddette. Awad ve ark. için yazılan "36 model" ve "dört yönün hepsinde" ifadeleri transfer deneyinin kapsamını aşıyor. Bunun dışında düşük şiddette üç ifade önerisi ve isteğe bağlı iki güçlendirme önerisi vardır. Yeni 17 girdinin bağlamında yanlış aktarım bulunmadı.

## Sınıf sayıları

| Class | Before (`betik_2.json`) | After |
|---|---|---|
| VERIFIED (DOI or arXiv id resolves, title matches) | 62 | 87 |
| No DOI or arXiv id, confirmed in a stable catalog or on the owner's page | not separated | 6 |
| Not checkable from outside, left as instructed | not separated | 2 (`sahin2026behavioral`, `anthropic2026claude`) |
| SUSPECT | 0 | 0 |
| HALLUCINATED | 0 | 0 |
| NOT_FOUND | 5 | 0 |
| GRI_LIT | 5 | 0 |
| Network error (HTTP 429) | 23 | 0 |

Ağ hatası veren 23 anahtar beş saniye aralıkla yeniden koşuldu ve 23'ü de doğrulandı (`betik_2_tekrar.json`). 87 sayısı bu 23 ile ilk koşudaki 62'ye iki girdinin eklenmesiyle oluşur. `rw2019timm` girdisinin Zenodo DOI'si Crossref'te bulunmaz, Scite kaydıyla doğrulandı. `hoyer2004nonnegative` girdisinin arXiv kimliği eski biçimdedir (cs/0408058), betik bu biçimi okumadığı için NOT_FOUND vermişti; DataCite, Scite ve JMLR sayfası künyeyi doğruluyor.

Künye alanları ayrıca iki kaynakla karşılaştırıldı: DOI'si olan girdilerde Crossref (cilt, sayı, sayfa, yıl, yazar sırası), arXiv kimliği olan 71 girdide DataCite (başlık ve yazar sırası). Kalan farklar soyadı bölünmesinden ibarettir (El Ghaoui, Noirot Ferrand, Dokania, Babu). Awad ve ark. çalışmasında arXiv üst verisi ikinci yazarı "Akrm" yazar, bildirinin kendisi ve Crossref "Mohamed" der, kaynakça ikincisini kullanıyor.

### Kimliği olmayan, katalogla doğrulanan altı girdi

| Key | Record used |
|---|---|
| holm1979simple | zbMATH Zbl 0402.62058 (cilt 6, s. 65-70); Netlib/Utah kataloğu "Holm:1979:SSR" (number 2, JSTOR 4615733) |
| mantel1967detection | PubMed PMID 6018555: Cancer Res, Feb 1967, 27, sayı "2_Part_1", s. 209-220 |
| krizhevsky2009learning | Toronto Üniversitesi CIFAR sayfası, tek yazar Alex Krizhevsky, 2009 |
| netzer2011reading | Stanford SVHN sayfası, altı yazar, NIPS çalıştayı 2011 |
| rade2022reducing | iclr.cc 2022 poster 5907, iki yazar ve başlık aynı |
| engstrom2019robustness | MadryLab/robustness deposunun kendi atıf kaydı, beş yazar, 2019 |

Holm'un sayı numarası kapandı. JSTOR sayfası otomatik erişimi engelledi, zbMATH ve OpenAlex sayı alanını boş bırakıyor. JSTOR kaydına bağlanan Netlib kataloğu sayıyı açıkça 2 veriyor. Kaynakçadaki değer doğru, değiştirilmedi.

## Scite geçişi

DOI'si olan 43 girdinin tamamı ile yalnız arXiv kimliği olan 43 girdi ve Li ve ark. için bulunan yeni DOI gönderildi. Geri çekilme, düzeltme ve endişe kaydı yoktur, yağmacı dergi işareti yoktur, yazılan DOI ile dönen kayıt arasında uyuşmazlık yoktur. On bir kayıtta "çelişen kanıt" işareti çıktı, alıntılar okundu. Hiçbiri atıf yapılan cümleyi etkilemiyor. Konuya en yakını, Liu ve ark.'nın Bhojanapalli ve ark. bulgusuna karşı çıkmasıdır; metin bu tartışmayı zaten iki yönüyle veriyor.

Harcama yedi doğrulama kredisidir. Bunlara ek olarak bir arama ve üç tam metin çağrısı yapıldı; onlar da kredi sayılıyorsa toplam 11'dir.

## Uygulanan künye düzeltmeleri

| Key | Before | After | Source |
|---|---|---|---|
| li2023efficacy | arXiv preprint | Proc. IEEE Mil. Commun. Conf. (MILCOM), pp. 13-18, 2023, DOI 10.1109/MILCOM58377.2023.10356372 | Crossref, Scite |
| hwang2024similarity | no volume | vol. 15126 | Fraunhofer kütüphane kaydı (ISBN 978-3-031-73113-6); Pinto girdisi de LNCS cildini veriyor |
| aldahdooh2026adversarial | "p. 92" | "Art. no. 92" | Crossref makale numarası, IEEE biçimi |
| chen2023understanding | "p. 119474" | "Art. no. 119474" | aynı |
| chen2024data | "p. 110394" | "Art. no. 110394" | aynı |
| mantel1967detection | no. 2 | no. 2, pt. 1 | PubMed |
| croce2021robustbench | "RobustBench: a standardized" | "RobustBench: A standardized" | diğer başlıklarla aynı biçim |
| papernot2016transferability | "learning: from phenomena" | "learning: From phenomena" | aynı |
| rw2019timm | "PyTorch image models" diye basılıyordu | "PyTorch Image Models" | yazılım adı |
| engstrom2019robustness | "(Python library)" diye basılıyordu | "(Python Library)" | yazılım adı |

Ayraç dengesi ve girdi sayısı (95) düzeltmeden sonra denetlendi. Derleme yasak olduğu için basılı görünüm denetlenmedi. Türkçe ayna aynı dosyayı okuduğundan düzeltmeler oraya da geçer.

Ön baskı olarak kalan sekiz kaynağın (Papernot, Carlini 2019, Gowal, Adam, Wightman, Yalniz, Hofman, West) hakemli sürümü Crossref ve OpenAlex'te bulunamadı. West ve ark. için OpenAlex sorgusu hız sınırına takıldı, ama kayıt 9 Aralık 2026 tarihli olduğundan yayımlanmış sürüm beklenmez.

Karar: vaswani2017attention, carmon2019unlabeled ve balduzzi2018reevaluating girdilerine sayfa yazılmadı, çünkü NeurIPS'in kendi kaydında sayfa alanı boştur. Karar: dergi girdilerine ay eklenmedi, çünkü ay yalnız iki girdide var (hurley, mantel) ve hepsine eklemek satır sayısını artırabilir; istenirse Crossref'ten alınabilir. Karar: ön baskılar "arXiv preprint arXiv:..." biçiminde bırakıldı, çünkü biçim bütün girdilerde tutarlıdır.

## Atıf ile bağlamın uyumu

Bu turda 19 kaynağın ilgili bölümü metninden okundu: West, Klause ve Bunzel (ön baskı), Li 2023, Hwang, Maho, Bartoldson, Hofman, Wang 2024, Mo, Aldahdooh (ön baskı), Mahmood, Awad, Liu 2023, Shao, Demontis, Bhojanapalli, Zhao, Ravikumar, Singh. Diğer atıflarda cümlenin son hâli birinci denetimin kaynak bulgularıyla karşılaştırıldı, kaynaklar yeniden açılmadı. Birinci denetimde uyumsuz bulunan altı cümlenin altısı da düzeltilmiş durumdadır.

### Öncelikli kaynakların sonucu

| Key | Location | Verdict | Basis |
|---|---|---|---|
| west2026adversarial | 04:514 | Uyuyor | Altı gürbüz CIFAR-10 modeli; conv1-layer3 ve fc artı (0.519 ile 0.756), layer4 için r = -0.804 (Sec. 4.1) |
| klause2025exploring | 04:514 | Uyuyor | "there does not appear to be a single attack that has a consistent correlation across all models" (ön baskı, Sec. 4.5.1) |
| li2023efficacy | 02:41, 05:37 | Uyuyor | Kaynak ve hedef için iki ayrı puan (transmissibility, receivability); ViT'den CNN'e aktarım yüksek |
| hwang2024similarity | 02:41 | Uyuyor | Eş. 1, iki yönün ortalamasının logaritması, ikisinin de doğru bildiği görüntüler; 2.73'e karşı 3.27 ve 3.44 |
| hwang2024similarity | 05:26 | Kısmen, düşük | Aşağıda |
| maho2023choose | 02:41 | Uyuyor | Eş. 4, hedefin kara kutu ve beyaz kutu eğrileri arasındaki konum |
| aldahdooh2026adversarial | 01, 05:37 | Uyuyor, sınırlı kanıt | Ön baskı: "Black-box attacks are transferable to CNNs when they are generated using vanilla ViTs and hybrid-ViTs and not vice versa"; 1000 ImageNet görüntüsü. Dergi metni açılamadı |
| mahmood2021robustness | 05:37 | Uyuyor | Tablo 2, CIFAR-10: 5.7 ve 42.5, fark -36.8; köşegen bağımsız kopya |
| mo2022adversarial | 02, 03, 05:37, 05:64 | Uyuyor | Sec. 3.1: 21K, 1K'dan iyi değil, biraz kötü; ImageNet'te 10 epok |
| wang2024revisiting | 05:37 | Uyuyor | Tablo 2: ViT-L/16, aynı süreyle PGD-20 54.7'den 56.1'e |
| bartoldson2024adversarial | 02:19 | Uyuyor | 73.71 AutoAttack, önceki en iyiye göre artış |
| croce2021robustbench | 02:19 | Uyuyor, zamana bağlı | 25.12.2026'da RobustBench kayıtları okundu: ilk yedi sıranın hepsi WideResNet ya da türevi; birinci MeanSparse WRN-94-16 (75.28), ikinci Bartoldson WRN-94-16 (73.71) |
| hofman2023preregistration | 03:299 | Uyuyor | Öneri niteliği ve "data-dependent decision-making" gerekçesi özette |
| muller2021trivialaugment, schuirmann1987comparison, mcnemar1947note, holm1979simple, hoyer2004nonnegative, xie2019improving | 03, 04, 05:60, 07 | Uyuyor | Yöntemin özgün kaynağı olarak anılıyor; künye düzeyinde bakıldı, içerik okunmadı |
| efron1979bootstrap | 03:219 | Uyuyor | Özet bootstrap yöntemini tanıtıyor. Yüzdelik aralığın bu makalede bulunup bulunmadığı doğrulanamadı |

### Yazara devredilen

Birinci cümle orta şiddettedir ve düzeltilmesi önerilir. Yeri `02_related_work.tex` satır 33'tür.

> Eski: Across 36 CNNs and ViTs evaluated on ImageNet, adversarially trained surrogates transfer better than standard ones in all four directions between families~\cite{awad2025defense}.

Kaynak 36 mimari eğitmiş, ancak transfer deneyini sekiz vekil ve on altı hedefle yapmıştır (Sec. 3.3). ViT'den ViT'e yönde, hedef standart eğitilmişse sonuç tersinedir: hedef doğruluğu çekişmeli vekille 39.45, standart vekille 33.90 (Tablo 4). Makale bunu "minor deviation" diye anıyor. Bulgu ortalamada geçerlidir.

> Öneri: On ImageNet, adversarially trained CNN and ViT surrogates transfer better on average than standard ones, both within and between the two families~\cite{awad2025defense}.

> Türkçe karşılığı (`02_ilgili_calismalar.tex` satır 33): ImageNet üzerinde çekişmeli eğitilmiş CNN ve ViT vekilleri, hem aile içinde hem aileler arasında, ortalamada standart vekillerden daha iyi transfer etmiştir~\cite{awad2025defense}.

İkinci cümle düşük şiddettedir, `05_discussion.tex` satır 26. Hwang ve ark. mimariyi yalnız eğitim farkıyla karşılaştırır, modelleri de yüzde 79 ile 83 arası doğrulukla sınırlar. Gürbüzlük düzeyini sınamadıkları için "matter most" fazla geneldir.

> Eski: Among standard ImageNet models Hwang et al.~\cite{hwang2024similarity} find architecture to matter most for similarity, whereas ...

> Öneri: Among standard ImageNet models Hwang et al.~\cite{hwang2024similarity} find architecture to matter more than training for similarity, whereas ...

> Türkçe karşılığı (`05_tartisma.tex` satır 27): Hwang vd.~\cite{hwang2024similarity} standart ImageNet modellerinde mimarinin benzerliği eğitimden daha çok etkilediğini bulmuştur.

Üçüncü ifade düşük şiddettedir, `05_discussion.tex` satır 37. -36.80 değeri Mahmood ve ark.'nın yalnız CIFAR-10 tablosuna aittir (CIFAR-100'de -32.1, ImageNet'te 224 piksellik ViT-L-16 için -31.6 çıkar), cümle veri kümesini söylemiyor.

> Eski: ... would move their BiT-M-R50x1 and ViT-L-16 pair by only $-0.59$ points, ...

> Öneri: ... would move their CIFAR-10 pair of BiT-M-R50x1 and ViT-L-16 by only $-0.59$ points, ...

> Türkçe karşılığı (`05_tartisma.tex` satır 38): "BiT-M-R50x1 ve ViT-L-16 çiftini" yerine "CIFAR-10'daki BiT-M-R50x1 ve ViT-L-16 çiftini".

Dördüncü ifade düşük şiddettedir ve aynı paragraftadır. Mahmood ve ark.'nın ResNet-56 ve ResNet-164 modelleri büyük ölçekte ön eğitilmemiştir, yalnız ViT ve BiT modelleri öyledir.

> Eski: Their models are pre-trained at scale, and in our design ...

> Öneri: Both models are pre-trained at scale, and in our design ...

> Türkçe karşılığı: "Mahmood vd.'nin modelleri büyük ölçekte ön eğitilmiştir." yerine "Bu çiftin iki modeli de büyük ölçekte ön eğitilmiştir."

### İsteğe bağlı güçlendirmeler

`05_discussion.tex` satır 37'de C1 sonucu yalnız Mo ve ark. ile destekleniyor. Kaynakçada zaten bulunan Singh ve ark. aynı sonucu ImageNet üzerinde verir (Ek D.1, Tablo 15: ViT-B/16 için 21K başlatması gürbüzlüğü 0.4 puan düşürür). Beş sözcük uzar: "in line with Mo et al.~\cite{mo2022adversarial} and Singh et al.~\cite{singh2023revisiting}, who see no robustness gain from ImageNet-21k over ImageNet-1k pre-training."

Liu ve ark. çiftinin sıfırdan eğitildiği metinde "on indirect evidence" kaydıyla veriliyor. Swin-B için kanıt daha doğrudandır: makale 21K ön eğitimli modeli "the model trained from scratch" ile karşılaştırır (arXiv v1, s. 17), Wang ve ark. (2024) Tablo 5'te Liu'nun ConvNeXt-B ve Swin-B satırlarında ön eğitim işareti boştur. Kayıtlı ifade yanlış olmadığından değişiklik zorunlu değildir.

`02_related_work.tex` satır 19'daki "lead the CIFAR-10 ranking" bugün doğrudur ama 2021 tarihli makaleye bağlıdır. Yer bulunursa "as of December 2026" eklenebilir.

## Hayalet, yetim, yinelenen

Kaynakçada olup anılmayan girdi, metinde olup kaynakçada bulunmayan anahtar ve yinelenen anahtar yoktur. İngilizce ve Türkçe metin aynı 95 anahtarı anar. Aynı çalışmanın iki sürümü yoktur. Sıra ilk anılışa göredir, anormallik yoktur. Loshchilov ve Hutter'ın ikinci girdisi yazar adı yerine çizgiyle basılıyor, bu IEEEtran stilinin varsayılanıdır. Öz atıf bir tanedir (`sahin2026behavioral`).

## Güncellik

95 kaynağın 16'sı 2017 öncesinden, 7'si 2017-2018'den, 41'i 2019-2022'den, 31'i 2023 ve sonrasındandır. 2017 öncesi on altı girdinin on beşi yerindedir: istatistik ve yöntem klasikleri (McNemar, Caussinus, Mantel, Efron, Holm, Smouse, Schuirmann, Hoyer, Hurley, Jiang), veri kümeleri (Krizhevsky, Netzer), çekişmeli örneğin ilk iki çalışması ve ResNet.

Çıkarılabilecek tek kaynak `papernot2016transferability` girdisidir. Yalnız `02_related_work.tex` satır 33'te, transferin kara kutu saldırıyı mümkün kıldığı cümlesinde anılıyor ve hakemli sürümü yok. Yerine kaynakçada zaten bulunan `liu2017delving` (ICLR 2017) ya da `zhao2025revisiting` (TPAMI 2026) kullanılabilir. Uygulanmadı.

## Doğrulanamayanlar

- Aldahdooh ve ark. (2026) dergi metni Springer ve Scite üzerinden açılamadı. İçerik, aynı yazarların 2021 ön baskısına (arXiv 2106.03734) dayanır.
- Klause ve Bunzel'in TrustCom sürümü açılamadı. İçerik, başlığı biraz farklı olan ön baskıya (arXiv 2501.18629) dayanır.
- Efron 1979'un tam metni açılamadı.
- Holm'un sayı numarası JSTOR'un kendi sayfasında görülemedi, ona bağlanan katalogdan doğrulandı.
- `sahin2026behavioral` dışarıdan doğrulanamaz, yazar beyanıdır.
- DBLP bot engeli, Semantic Scholar hız sınırı nedeniyle kullanılamadı.

Dış servislere e-posta, ad ya da proje bilgisi gönderilmedi.
