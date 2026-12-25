# İkinci üslup ve atıf denetiminin metne işlenmesi (25.12.2026)

Bu turda `raporlar/ai_izi_2026-12-25/rapor_2.md` içindeki üslup bulguları ile `raporlar/atif_2026-12-25/rapor_2.md` içindeki dört atıf cümlesi İngilizce metne ve Türkçe aynaya işlenmiştir. Başlangıç hâli 2408542 kaydıdır; `ikinci_once.json` ölçümünün bu hâlle aynı olduğu düzeltmeden önce denetlenmiştir. Git kaydı yapılmamıştır.

## Sonuç

İngilizce 40 bulgunun 40'ı, Türkçe 14 bulgunun 14'ü ve dört atıf cümlesinin dördü uygulanmıştır. Bazılarında önerilen metin küçük bir sözcük değişikliğiyle girmiştir; bunlar aşağıda "uyarlandı" diye işaretlidir. İngilizce 26, Türkçe 28 sayfadır, iki özet de 250 sözcüktür ve öz-sınama ile dokuz kapı geçmiştir.

## İngilizce bulgular

| No | Yer | Durum |
|---|---|---|
| 1 | özet | Uygulandı. |
| 2 | özet | Uygulandı. |
| 3 | özet | Uygulandı. |
| 4 | özet | Uygulandı; "larger pre-training did not extend this" aynen duruyor. |
| 5 | 05, birinci paragraf | Uygulandı. |
| 6 | 04, IV-D girişi | Uyarlandı: "two-by-two design" sözü korundu. |
| 7 | 04, G bloğu | Uyarlandı: "This value" yerine "The correlation", çünkü araya giren cümle zamirin öncülünü koparıyordu. |
| 8 | 04, öncül paragrafı | Uygulandı; föyde doğrulandı. |
| 9 | 03, karar kuralları | Uygulandı. |
| 10 | 07, öngörüler | Uyarlandı: "so far" yerine metindeki "up to that point" kaldı, "its" yerine "the ViT's" yazıldı. |
| 11 | 05, sınırlılıklar | Uygulandı. |
| 12 | 03, sonradan hesaplananlar | Uyarlandı: noktalı virgüllü liste yeni bir yığın sayıldığı için üç analiz virgülle sıralandı ve S10-3 sona alındı. Kayıt bilgisi aynen duruyor. |
| 13 | 03, saldırılar | Uygulandı: FGSM cümlesi AutoAttack cümlesinin önüne geçti, "This PGD-10" tanımın hemen ardında. Paragraf ve üstündeki kaynak yorumları bölünmedi. |
| 14 | 04, keşifsel okumalar | Uygulandı. |
| 15 | 04, üç yer | Uygulandı. |
| 16 | 04, koşullama | Uygulandı. |
| 17 | 04, koşullama | Uygulandı. |
| 18 | 04, gradyan | Uygulandı. |
| 19 | 04, ImageNetV2 altyazısı | Uygulandı. |
| 20 | 04, H2 | Uygulandı. |
| 21 | 04, H1 | Uygulandı. |
| 22 | 03, kural değişiklikleri | Uygulandı. |
| 23 | 03, saldırı tarafı testi | Uyarlandı: "the test's predicted size", hangi büyüklük olduğu açık kalsın diye. |
| 24 | 05, Mahmood | Uygulandı, "lies within" ile; föyde doğrulandı. |
| 25 | 05, sınırlılıklar | Uygulandı. |
| 26 | 05, birinci paragraf | Uygulandı. |
| 27 | 05, birinci paragraf | Uygulandı. |
| 28 | 06 | Uygulandı. |
| 29 | 06 | Uygulandı. |
| 30 | 06 | Uygulandı. |
| 31 | veri erişimi | Uygulandı. |
| 32 | veri erişimi | Uygulandı. |
| 33 | 06 | Uygulandı. |
| 34 | 01, iki yer | Uygulandı. |
| 35 | 03, iki yer | Uyarlandı: "that excludes both models". Cümle kısalınca ayna kapısının 200 karakterlik paragraf eşiğinin altına düşmüş ve kapı kalmıştı. |
| 36 | 03, sapmalar | Uygulandı. |
| 37 | 03, CIFAR-100 paneli | Uyarlandı: "Its 15-model matrix" yerine "The 15-model matrix". |
| 38 | 04, son iki blok | Uygulandı. |
| 39 | 04, üç yer | Uygulandı. |
| 40 | altı yer | Uygulandı; son kalem ana oturumun kararındaki ifadeyle girdi. |

Raporun 4. bölümündeki iki ", so" önerisi de uygulanmıştır (04, mutlak doğruluk paragrafı ve D bloğu). İlk rapordan kalan "premise" kalıntılarının ikisi de düzelmiştir ("the probability $p$" ve "the smallest $p$"); Türkçede yalnız sembol ya da "$p$ olasılığı" yazılmıştır. CNN kısaltmasının özette açılmaması olduğu gibi kalmıştır, çünkü özet 250 sözcük sınırındadır.

## Türkçe bulgular

| No | Yer | Durum |
|---|---|---|
| 1 | özet | Uygulandı. |
| 2 | 05, birinci paragraf | Uygulandı; 32 piksellik ResNet-18 kaydı korundu. |
| 3 | özet | Uygulandı. |
| 4 | 05 | Uygulandı. |
| 5 | 05 | Uygulandı. |
| 6 | 04 | Uygulandı. |
| 7 | 04 | Uygulandı. |
| 8 | 04 | Uyarlandı: "Kuraldaki iki koşuldan biri", ardından "Bu korelasyon". |
| 9 | 04 | Uygulandı. |
| 10 | 04 | Uygulandı. |
| 11 | 03 | Uygulandı. |
| 12 | 04, tablo altyazısı | Uygulandı. |
| 13 | 06 | Uygulandı. |
| 14 | 07, iki yer | Uygulandı. |

İngilizce değişikliklerden aynaya ayrıca işlenenler şunlardır: 4 ve 20 (benzerlik artışı), 8 (saldırı yönü), 13 (FGSM cümlesi), 14 (cümle bölme), 32 (dağıtılmayan kontrol noktaları) ve 40'ın föy kalemi. Öteki İngilizce bulgularda Türkçe cümle zaten bölünmüş ya da doğru kurulmuş olduğundan dokunulmamıştır. Özetin başında "görü dönüştürücüleri (ViT)" açılımı denenmiş, özet 253 sözcüğe çıktığı için geri alınmıştır.

## Föyde doğrulanan üç öneri

| Bulgu | Föy satırı | Bulunan |
|---|---|---|
| 8 | 860 (0,877), 857 (1,58) | 860. satır `ViT_Tiny_clean->Standard_WRN28_10` yönüdür ve p en küçük değeri 0,8774'tür. Temiz eğitilmiş çift modelleri kaynak, standart WideResNet hedeftir. 1,58 puanlık sapma `ResNet18_clean->ViT_Tiny_clean` yönündedir. |
| 24 | 643, 649 | [-1,25; +2,15] bir güven aralığı değildir. Hedef doğru oranın alabileceği en küçük ve en büyük değerlerden hesaplanan "varsayımsız aralık"tır ve p = 1 satırındadır. Birinci varsayım cümlede korunduğundan "lies within" doğrudur. |
| 40, son kalem | föyün kendisi | Depodaki dosya raporlanan sayıların alındığı föydür; "the reference sheet from which the reported numbers are taken" yazıldı. |

7. bulgudaki "either condition suffices" ifadesi de ikinci ekin kayıt metninde (`ON_KAYIT_EK_CURUTME_2026-11-08.md`, satır 130) denetlenmiştir: kural "artık farkı > -0,05 ya da kısmi Mantel sıfıra yakınsa" biçimindedir.

## Dört atıf cümlesi

| Yer | Eski | Yeni |
|---|---|---|
| 02, Awad ve ark. | Across 36 CNNs and ViTs evaluated on ImageNet, adversarially trained surrogates transfer better than standard ones in all four directions between families | On ImageNet, adversarially trained CNN and ViT surrogates transfer better on average than standard ones, both within and between the two families |
| 02, Türkçe | ImageNet üzerinde değerlendirilen 36 CNN ve ViT içinde çekişmeli eğitilmiş vekiller, iki aile arasındaki dört yönün hepsinde standart vekillerden daha iyi transfer etmiştir | ImageNet üzerinde çekişmeli eğitilmiş CNN ve ViT vekilleri, hem aile içinde hem aileler arasında, ortalamada standart vekillerden daha iyi transfer etmiştir |
| 05, Hwang ve ark. | find architecture to matter most for similarity | find architecture to matter more than training for similarity |
| 05, Türkçe | benzerliği en çok mimarinin belirlediğini bulmuştur | mimarinin benzerliği eğitimden daha çok etkilediğini bulmuştur |
| 05, Mahmood ve ark. | would move their BiT-M-R50x1 and ViT-L-16 pair by only | would move their CIFAR-10 pair of BiT-M-R50x1 and ViT-L-16 by only |
| 05, Türkçe | BiT-M-R50x1 ve ViT-L-16 çiftini | CIFAR-10'daki BiT-M-R50x1 ve ViT-L-16 çiftini |
| 05, aynı paragraf | Their models are pre-trained at scale | Both models of their pair are pre-trained at scale |
| 05, Türkçe | Mahmood vd.'nin modelleri büyük ölçekte ön eğitilmiştir | Mahmood vd.'nin bu çiftindeki iki model de büyük ölçekte ön eğitilmiştir |

Karar: son cümlede "Both models" yerine "Both models of their pair" yazıldı, çünkü çift dört cümle önce anılıyor ve yalın ifade hangi iki modelin kastedildiğini belirsiz bırakıyordu. İsteğe bağlı iki güçlendirme uygulanmadı, `references.bib` dosyasına dokunulmadı. `02_related_work.tex` içindeki "Awad 36 model, dort yon" kaynak yorumu yerinde duruyor; yorumlar bu turda değiştirilmedi.

## Kategori sayıları

Sayım `ai_izi_tara.py` ile İngilizce dokuz dosyanın toplamıdır. Listede olmayan bütün kategoriler önce de sonra da sıfırdır.

| Kategori | Önce | Sonra |
|---|---|---|
| Koyu etiket (hepsi tablo ve altyazıda) | 13 | 13 |
| Üçleme | 7 | 7 |
| Noktalı virgül yığını | 13 | 12 |
| First/second sıralaması | 1 | 1 |

Türkçe altı bölüm dosyasında `tara.py` düzeltmeden önce de sonra da kesin ihlal bulmamıştır. Norm sapması yalnız Tartışma'da 3'ten 4'e çıkmıştır: bir cümle silinince ek-fiil "-dır" payı yüzde 16,67 olmuş, bandın 16,66'lık üst sınırını yüzde birlik basamakta aşmıştır. Bunun için metin değiştirilmedi.

## Değişmez karşılaştırması

Atıf, `\ref` ve `\label` farkı sıfırdır. İki sayı farkı vardır ve ikisi de atıf düzeltmelerinden gelir: `02_related_work.tex` içinden "36" çıkmıştır, `05_discussion.tex` içine "CIFAR-10" veri kümesi adındaki "10" girmiştir. Türkçe aynada `degismez.py` aynı iki farkı vermekte, başka fark bulmamaktadır. Betik bu iki fark yüzünden genel sonucu "korunmadı" diye basmaktadır. Aynen kalması istenen ibarelerin tamamı yerindedir.

## Derleme ve kapılar

| Ölçüt | Sonuç |
|---|---|
| İngilizce sayfa | 26 |
| Türkçe sayfa | 28 |
| İngilizce özet | 250 sözcük |
| Türkçe özet | 250 sözcük |
| Tanımsız atıf ya da gönderme | 0 (iki dil) |
| BibTeX uyarısı | 0 (iki dil) |
| Öz-sınama ve dokuz kapı | geçti |

İlk derlemede İngilizce metin 27 sayfaya taşmış, özet ve ayna kapıları kalmıştır. Taşmanın nedeni değişiklikler tek tek geri alınarak aranmış ve 7. bulguya eklenen "of the rule's two conditions" sözü bulunmuştur; raporun kısa önerisine dönülünce metin 26 sayfaya inmiştir. Sayfa sınırı bu nedenle dardır: G bloğu paragrafına eklenecek birkaç sözcük metni yeniden 27 sayfaya taşırabilir.

## Bu turun dışında kalan, eşlenmesi gereken yerler

Kapak mektubu (`paper/submission/cover_letter.tex`, satır 65) hâlâ "narrows the contrast more for the ViT" diyor; özette bu ifade "raises the ViT's similarity more" oldu. `paper/submission/declarations.txt` (satır 56-57) ile gönderim kontrol listesi (satır 22) föyü hâlâ eski adıyla, "current reference sheet" diye anıyor. Üçü de görev kapsamında olmadığı için değiştirilmedi; gönderim kapısı bu farkları denetlemiyor.
