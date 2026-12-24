# Gönderim malzemelerinin revize makaleyle eşitlenmesi (24.12.2026)

Metin revizyonunun çürütücüsü, gönderim malzemelerinin (kapak mektubu, öne çıkanlar, beyanlar) revize özetten geride kaldığını bulmuştu (`05_metin_curutucu.md`, 3. bulgu). Bu ek işte `paper/submission/highlights.txt`, `declarations.txt`, `cover_letter.tex` (ve yeniden derlenen `cover_letter.pdf`) ile `pre_submission_checklist.md` içindeki durum satırları, 5a37de9 commit'iyle kaydedilen makaleyle aynı sınırları taşıyacak biçimde güncellenmiştir. Makale metnine (`paper/manuscript`, `paper/manuscript_tr`) bu işte dokunulmamıştır. Düzenlemeyi yürütücü yapmış, çürütücü üç dosyayı bir kez okumuş ve "düzeltilmeli" demiş, bulguların izinli alanda kalanları tek düzeltme turunda kapatılmış ve kapılar yeniden koşulmuştur. Düzeltme turundaki dört ibare çürütücüye yeniden okutulmamıştır. Commit yapılmamıştır.

## 1. highlights.txt

Beş madde korunmuştur. Dosyada madde uzunluğu için yazılı bir kural yoktur; çürütücünün sayımıyla maddeler düzeltme turundan önce 267-306 karakterdi, üçüncü madde düzeltmeyle yaklaşık 70 karakter uzamıştır. Kontrol listesi bu dosyayı IEEE Access için isteğe bağlı saymaktadır.

| Madde | Önce | Sonra | Föy satırı |
|---|---|---|---|
| 1 | Against a fixed panel of seven robust CNNs, a share of 0.936 [0.925, 0.948] ... equivalent to zero within the registered bound of +/-0.10. | aynı sayılar; "with target-correct rates on CIFAR-10 at eps = 8/255" kaydı eklendi | M9.5: 1587, 1588 |
| 2 | ... less similar to the panel than a ResNet-18 (-0.364 ...), a contrast that moves with the ViT's lower clean accuracy; ImageNet initialization narrows it more for the ViT (+0.260). | ... (-0.364 [-0.415, -0.314]), but less accurate and more vulnerable. Over all 224-pixel models the vulnerability-adjusted difference is only -0.021: by the registered rule, the dissimilarity is largely explained by robustness level. | M9.3: 1526; M9.2: 1496, 1498; M14.5: 2791, 2794 |
| 3 | On CIFAR-100 the symmetric share replicates (0.840), but equivalence ... is refuted (+0.143). On the logit scale ... limited to CIFAR-10, the log scale and a CNN panel. | Equivalence of the ViT's directional term is limited to target-correct rates on the log scale, a CNN panel and CIFAR-10 at eps = 8/255: refuted on CIFAR-100 (+0.143) ... exploratory readings at eps = 16/255 (+0.150) and on commonly solved images (+0.188) leave the bound; on the logit scale it is strongly negative. | M10.2: 1838, 1839; M14.7: 2849; M15.1: 2911; M9.5: 1603; M10.2: 1857 |
| 4 | The gap is retained under the best of PGD-10, momentum PGD and an adapted token gradient regularization (0.960), AutoAttack flags none of the new models for masking, and on ImageNetV2 ... (-0.142). | The registered two-by-two contrasts, among them the larger effect of ImageNet-1k initialization on the ViT (+0.260), hold at two other budgets, under a longer attack and at the last checkpoint. The gap is retained (0.960) under each source's best permitted attack. | M9.3: 1527; M14.6: 2807-2818; M9.6: 1624 |
| 5 | değişmedi | değişmedi | Tablo III: 159-163; Tablo I: 16, 17 |

Dördüncü maddeden maskeleme ve ImageNetV2 cümlecikleri yer açmak için çıkmıştır; ikisi de makalede durmaktadır. "Source notes" bölümü 2026-12-24 tarihini ve M14, M15 satırlarını taşımaktadır. Çürütücü beş maddedeki değerleri atfedilen föy satırlarında aynı işaret ve yuvarlamayla bulmuştur.

## 2. declarations.txt

Tarih satırı 2026-12-24 olmuş ve 1-3 numaralı beyanların ikinci ek için revize edildiği yazılmıştır.

| Madde | Önce | Sonra | Dayanak |
|---|---|---|---|
| 1 Veri | ... DeiT-Tiny ve ResNet-18 A1 ağırlıkları, timm | eklendi: AugReg ViT-Tiny [Steiner et al., 2022] ve yarı zayıf gözetimli ResNet-18 [Yalniz et al., 2019]; ikincisi CC BY-NC 4.0 lisanslıdır ve ondan başlatılan kontrol noktaları dağıtılmaz | makale `main.tex:180`; ön kayıt eki §8 |
| 2 Kod | The analysis pipeline, the scripts behind every table and figure ... all reported numbers can be reproduced without retraining. Trained checkpoints are available from the authors on request. | kapsam "the main registration, the first addendum and the analyses that precede them" ile sınırlandı; "the numbers reported for these stages can be reproduced ... and their trained checkpoints are available ... on request"; a65507f zaman damgası; "The registration text, records, scripts and checkpoints of the second addendum and the exploratory analyses of 7 November 2026 are not part of that release." | makale `main.tex:180` |
| 3 Ön kayıt | tek ek; "the addendum" | "a first addendum"; yeni paragraf: ikinci ek sekiz blokla 8 Kasım 2026'da (a65507f) ilk iki aşamanın sonuçları ve iç değerlendirme bilinirken, tam koşulardan önce donduruldu; kısa duman koşuları yapılmıştı; A ve G blokları kör değildi (hat sınamasının ön değerleri); üç sapma (zaman aşımıyla yinelenen matris adımı, bir koşunun çekişmeli eğitimini kesen makine kesintisi, süre sınırını aşan üç koşu); B bloğunun iki koşusunun çekişmeli eğitimi süre sınırında kesildi, blok eşleşme koşullarını tutturamadı ve hükümsüz, betimsel raporlandı | ön kayıt eki §1, §15; sapma kaydı; föy M14.2 |
| 4 ATEEC ve ötekiler | değişmedi | değişmedi | - |

Çürütücü 3. maddeyi belgelerle karşılaştırmış ve tarihi, commit'i, duman koşularını, A ve G ön değerlerini, üç sapmayı ve B'nin kesilmesini doğrulamıştır. Kontrol noktaları için "istek üzerine" vaadi yalnız yayımlanan aşamalar için kalmıştır; bu vaat önceki sürümde de vardı ve makaledekiyle aynı kapsamdadır.

## 3. cover_letter.tex

| Yer | Önce | Sonra | Dayanak |
|---|---|---|---|
| 2. paragraf | On CIFAR-10, a share of 0.936 ... Most of what looks like a weak source is dissimilarity that runs in both directions. | On CIFAR-10 at ε = 8/255 and on the log scale, a share of 0.936 ... In this setting most of what looks like a weak source is dissimilarity that runs in both directions, itself largely explained by the robustness level. | M9.5: 1587, 1588; M14.5: 2794 |
| 3. paragraf | Six new runs ...; an addendum ...; a contrast the design cannot separate from the ViT's lower clean accuracy; ImageNet initialization ...; ardından dondurulmuş betik ve kapsam dışı listesi | "a first addendum"; "but it is also less accurate and more vulnerable; ImageNet-1k initialization narrows the contrast more for the ViT (+0.260)"; betik özeti cümlesi çıktı (beyanlarda duruyor) | M9.3: 1526-1528 |
| yeni 4. paragraf | (yok) | A second addendum, registered on 8 November 2026 with these results known and before any of its full runs, narrows the headline. ... only −0.021, so by the registered rule the dissimilarity is largely explained by the robustness level. A cell meant to match the ViT to the ResNet ... missed both targets, with its adversarial training cut at a time limit, and decides nothing. Against three transformers the ImageNet-initialized ViT is again, in the cell means, less similar than the ResNet, so we make no claim about architecture families, and larger pre-training did not extend the initialization effect. The two-by-two contrasts hold at two other attack budgets, under a longer attack and at the last checkpoint. Kapsam dışı listesi: "... a first CIFAR-10 seed and preliminary pipeline-test values for two blocks of the second addendum seen in advance, a refutation rule widened after data had been seen, a sensitivity analysis computed after the results, and three deviations." | M14.5: 2791, 2794; M14.2: 2714, 2718; M14.1: 2688, 2689; M14.3: 2742-2747; M14.6: 2807-2830 |
| sınırlar paragrafı | The abstract, introduction and conclusion bound the claim in the same terms. A small directional term holds only on CIFAR-10, on the log scale and against a CNN panel ... | Equivalence of the ViT's directional term is established only for target-correct rates, on the log scale, against a CNN panel and on CIFAR-10 at ε = 8/255. On CIFAR-100 ... refuted (+0.143); in exploratory readings the term leaves the bound at ε = 16/255 and when only images that both models classify correctly are counted; and on the logit scale it is strongly negative. | M10.2: 1838, 1839; M14.7: 2849; M15.1: 2911; M9.5: 1603 |
| kapanıştaki depo cümlesi | The registration documents ... are available ... (commits e32f2ce and 7325419). | For the main registration and the first addendum, ... (commits e32f2ce and 7325419). The registration text, records, scripts and checkpoints of the second addendum (time-stamped there in commit a65507f) and of the exploratory analyses of 7 November 2026 are not part of that release. | makale `main.tex:180` |

ATEEC paragrafı, üretken yapay zekâ paragrafı, yayım, onay ve çıkar çatışması cümleleri değişmemiştir (çürütücü diff üzerinde doğrulamıştır). Mektup derlenmiş, tanımsız başvuru ve taşma çıkmamıştır.

## 4. pre_submission_checklist.md

Yalnız durum satırları değişmiştir: özet 248 kelime (2026-12-24), 80 künye, 30 sayfa (K3 kararı açık notuyla; sayfa satırı üst talimat gereği 30 olarak bırakılmıştır), 15 tablo ortamı, kod erişilebilirliği satırına "ikinci ek yayımda değil" notu, dosya tablosunda tarihler. Çürütücü 80 künyeyi ve 15 tablo ortamını saymış, tutmuştur.

## 5. Çürütücü okuması ve düzeltme turu

Çürütücünün hükmü "düzeltilmeli" olmuştur; sayılar, tarihler ve hükümler tutmaktadır, bulgular kapsam ibareleridir.

| No | Şiddet | Yer | Bulgu | Durum |
|---|---|---|---|---|
| 1 | major | `declarations.txt:135-138` (8. madde) ve `paper/manuscript/main.tex:188` (Acknowledgment; TR karşılığı) | "scripts released with the paper ... verified every reported number against the released artifacts": ikinci ekin ve 7 Kasım çözümlemelerinin kayıtları yayımlanmadığı için bu sayılar yayımlanmış dosyalara karşı doğrulanmış olamaz. Mektup "against the analysis records" dediği için doğrudur. | AÇIK; izinli alan dışında (aşağıya bakınız) |
| 2 | minor | `cover_letter.tex:85` | Yayımda olmayanlar listesinde 7 Kasım keşifsel çözümlemeleri yok | kapandı: "and of the exploratory analyses of 7 November 2026" |
| 3 | minor | `cover_letter.tex:68` | "again less similar than the ResNet" makaleden kesin; makale "in the cell means" der ve işaret tohum düzeyinde kırılgandır | kapandı: "again, in the cell means, less similar" |
| 4 | minor | `cover_letter.tex:68` | "test values" test kümesi sonucu gibi okunabilir | kapandı: "preliminary pipeline-test values" |
| 5 | minor | `cover_letter.tex:85` | a65507f, ana kaydın ve ilk ekin belgelerine bağlanmış gibi | kapandı: commit yayımda olmayan ikinci ek cümlesine taşındı |
| 6 | minor, gönderim engeli | `cover_letter.tex:85` | "Both authors have approved the submitted version": kontrol listesi ikinci yazarın yazılı onayını açık iş gösteriyor; metin bugün köklü değişti | AÇIK; kullanıcı işi |
| 7 | minor | `highlights.txt:21` | "limited to that setting" göndermesi belirsiz, log ölçeği maddede yok | kapandı: kayıtlar maddeye açıkça yazıldı |

Birinci bulgu kapatılamamıştır, çünkü iki yeri de bu işin sınırları dışındadır: makale metnine dokunulmaması istenmiştir ve beyanların 1-3 dışındaki maddeleri değişmeyecektir. Bulgu doğrudur ve gönderimden önce kapanmalıdır. Önerilen düzeltme iki dilde makalenin teşekkür bölümünde ve `declarations.txt` 8. maddede "released artifacts" yerine "analysis records" yazmak ve "released with the paper" ibaresini çıkarmaktır; bu, üretken yapay zekâ beyanının anlamını değil yalnız kapsamını düzeltir. Çürütücü bu cümleyi önceki iki okumada kendisinin de kaçırdığını not etmiştir.

Mektubun uzunluğu hedefi aşmaktadır: iki sayfadır, çürütücünün ölçümüyle yaklaşık 1,6-1,7 sayfa. Kısaltma bu turda yapılmamıştır, çünkü kısaltılabilecek yerlerin çoğu sınır bildiren cümlelerdir (muhasebe özdeşliği, ImageNetV2 ve gradyan kaydı, kapsam dışı listesi) ve bunları silmek mektubu makaleden güçlü kılar. Çürütücünün gösterdiği güvenli adaylar şunlardır: ikinci paragraf sonundaki "itself largely explained by the robustness level" yinelemesi (dördüncü paragrafta sayısıyla var), kapsam dışı listesinin beyanlara göndermeyle kısaltılması (üç sapmanın sayısı kalmak koşuluyla) ve depo dökümünün adres ile yayımda olmayanlar cümlesine indirilmesi.

Çürütücünün bakamadıkları: açık deponun gerçek içeriği (yayımda ne olduğu belgelerin beyanına dayanır), makaledeki son üç ibarenin TR karşılıklarının bir kısmı ve TR teşekkür cümlesi.

## 6. Kapılar

Düzeltme turundan ve mektubun yeniden derlenmesinden sonra `scripts/kapilar.sh` on kapının hepsinden geçmiştir: öz-sınama, sayılar, iddialar, özet, TR ondalık, bildiri, EN/TR ayna, gönderim, PDF render (30 sayfa), PDF dizgi. Kapı sabiti değiştirilmemiştir. `git status` ile bakıldığında izlenen dosyalardaki değişiklik yalnız `paper/submission` altındaki beş dosyadır.

## 7. Açık kalanlar

Makalenin teşekkür bölümü (EN ve TR) ile `declarations.txt` 8. maddedeki "released artifacts" ifadesi (çürütücünün 1. bulgusu) gönderimden önce düzeltilmelidir. İkinci yazarın revize sürüm için yazılı onayı alınmadan mektup yüklenmemelidir. Mektup iki sayfadır. Kontrol listesinin sayfa satırı 30'dur; sayfa sınırının 32'ye çekilmesi ve yeni şekillerin makaleye geçmesi ayrı bir işte yapılacağından o satır o işte güncellenmelidir. Açık depo ikinci ekin malzemesini içermemektedir; depo güncellenirse makale, mektup ve beyanlardaki "not part of that release" cümleleri birlikte değişmelidir.
