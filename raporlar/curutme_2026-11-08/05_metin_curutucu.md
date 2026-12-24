# Metin revizyonu çürütücü raporu (24.12.2026)

Bu dosya, metin revizyonu kolunun bağımsız çürütücüsünün (opus-curutucu, salt okur) iki turdaki raporunu taşır. Çürütücü dosya değiştirmemiş, raporu son mesajında döndürmüş, kaydı kolun yöneticisi yapmıştır. Birinci tur yürütücünün ilk teslimatına, ikinci tur yalnız düzeltilen kısma bakmıştır. EN yolları `paper/manuscript/`, TR yolları `paper/manuscript_tr/` altındadır; satır numaraları çürütücünün okuduğu andaki dosyalara aittir.

## 1. Birinci tur: hüküm "düzeltilmeli"

Çürütücü föyden metne aktarılan sayılarda işaret, yuvarlama ya da aralık hatası bulmamıştır. Bulgular bir atıf uyumsuzluğu, kayıtlı tanımla çıkan en olumsuz sonucun eksik verilmesi, birkaç yanlış ya da çelişen kapsam cümlesi ve eskimiş gönderim malzemeleridir.

| No | Şiddet | Yer | Bulgu | Önerilen düzeltme |
|---|---|---|---|---|
| 1 | major | `sections/03_methodology.tex:119`, TR `03_yontem.tex:114` | "in the manner of DeiT III \cite{touvron2022deit}" kaynakla tutmuyor (arXiv 2204.07118 Tablo 1: DeiT III tarifi LAMB, 3-Augment ve BCE kullanır; rastgele silme ve etiket yumuşatma yoktur). Sayılan bileşenler ilk DeiT tarifine uyar, yalnız RandAugment yerine TrivialAugment vardır. Hata konsey raporundan gelir (`raporlar/curutme_2026-11-07/02_literatur_dis_gecerlilik.md:88`). | İlk DeiT makalesine atıf, "TrivialAugment in place of RandAugment"; `touvron2022deit` çıkarılsın. |
| 2 | major | `sections/04_experiments.tex:512`, TR `04_deneyler.tex:514`; `03_methodology.tex:312` | Ön kayıtta adı geçen her-ikisi-doğru tanımıyla CIFAR-100'de ρ(V-scr) +0,670 [+0,610; +0,729] ve CIFAR-10'da H3 +0,244 [+0,221; +0,266] (föy M15.1) metinde yok; yalnız daha küçük olan +0,286 verilmiş. | İkisi de keşifsel etiketiyle eklensin. |
| 3 | major, 17 dosyanın dışında | `paper/submission/cover_letter.tex:63, 68, 79`, `declarations.txt:25, 43-46, 55-63`, `highlights.txt:18, 24, 27` | Kapak mektubu özetin iddiayı yalnız CIFAR-10, log ölçeği ve CNN paneliyle sınırladığını söylüyor; özet artık ε, protokol ve G hükmünü de taşıyor. Üç dosyada G hükmü ve ikinci ek yok. `declarations.txt` kontrol noktalarını istisnasız vaat ediyor. Gönderim kapısı bunu yakalamadan geçiyor. | Üç dosya yeni özet ve veri erişilebilirliği paragrafıyla eşitlensin. |
| 4 | minor | `main.tex:137`, TR `main.tex:87` | "each source's best of three attacks": TGR yalnız ViT kaynaklarında koşuyor. | "best permitted attack". |
| 5 | minor | `05_discussion.tex:19`, TR `05_tartisma.tex:20` | "only ... at ε = 8/255" H3 için yanlış; H3 ε 4/255, 16/255 ve PGD-50'de de eşdeğer bölgede (M14.6). | ε kaydı yalnız ρ(V-scr)'ye bağlansın. |
| 6 | minor | `04_experiments.tex:517, 561`, TR `:519, :563` | "at ε = 8/255 or below": 4/255'in altı ölçülmedi; 4/255'te V-IN (−0,136) ve R224-scr (−0,125) bant dışında, yazılmamış. | İki bütçe adıyla yazılsın, iki hücre eklensin. |
| 7 | minor | `03_methodology.tex:306`, TR `:301` | "The thresholds came from the review": G'nin Mantel ölçütleri ile B1-09 ve B1-18'in aleyhte bölgeleri ekin kendi işlemselleştirmesi. | Beyan düzeltilsin. |
| 8 | minor | aynı yer | "before any of its own runs": ek §1 dondurmadan önce kısa duman koşularını beyan ediyor. | "before any of its full runs" ve duman koşuları. |
| 9 | minor | `04_experiments.tex:390` | "cannot be read off accuracy or vulnerability" G'den sonra daraltılmamış kalmış. | Cümle sınırlansın. |
| 10 | minor | `04_experiments.tex:543` | M14.8'deki altı yakın çiftten dördü verilmiş, seçim ölçütü ve dışarıda kalan iki SWSL çifti yok; yalnız ResNet doğrusuna göre artık (−0,182) yok. | Birer yan cümleyle eklensin. |
| 11 | minor | `04_experiments.tex:147` | "no closer to it than to those cells": V-IN x V-scr −0,798, yani R224-scr'den (−0,842) daha yakın. | "about as close". |
| 12 | minor | `04_experiments.tex:144` | "traces largely to its robustness level" kayıtlı ifadeden güçlü ve TR ile ayrışıyor. | Kayıtlı ifade kullanılsın. |
| 13 | minor | `05_discussion.tex:41`, TR `:42` | C1'de tarif ve normalizasyon da değişiyor; sonuç yalnız veri miktarına atfedilmiş. | Kayıt eklensin. |
| 14 | minor | `03_methodology.tex:269`, TR `:264` | İkinci ekin aralıkları toptan "image bootstrap" denmiş; B1-09 ve B1-18 koşular üzerinden t aralığı. | A, B, C1, C2 ve G ile sınırlansın. |
| 15 | minor | `03_methodology.tex:67`, TR `:62` | PGD-10 istisna listesi eksik (momentumlu PGD ve TGR aktarımları). | İstisna tamamlansın. |
| 16 | minor | `main.tex:180`, TR `main.tex:124` | "the scripts behind every table and figure ... are available" iki yeni tablo için doğru değil; "istek üzerine" yeni bir yazar taahhüdü. | İki cümle kayıtlansın ya da kayıtlar depoya konsun. |
| 17 | minor | `04_experiments.tex:245`, `05_discussion.tex:65` | B1-03 (major bulgu) yalnız nitel karşılık bulmuş; M15.3(f) temiz doğruluk çözümlemesi geçmiyor. | Keşifsel tek cümle. |
| 18 | minor | `05_discussion.tex:65, 74` | V-scr+ dışlanmış yineleme keşifsel etiketi taşımıyor; AutoAttack'lı w hesabında altı yeni modelde yalnız ilk 1000 görüntü kaydı yok. | İki kayıt eklensin. |

Çürütücünün kaynağında açıp doğru bulduğu yerler şunlardır. İki yeni tablo (`tab:addendum_blocks`, `tab:addendum_sensitivity`) iki dilde M14.1-M14.7 ile hücre hücre okunmuş, uyuşmazlık çıkmamış, tablo notu iki aralık türünü doğru ayırmıştır. Yeni bölümdeki ve özetteki sayılar M14 ile, keşifsel sayılar M15 ile tutmuş, karantinalı sayı görülmemiştir. G ifadesi kayıtlı güçtedir; artık farkı, sıfırı dışlayan aralık, ω ile ailenin iç içeliği ve kırpılmış modeller yazılıdır. B betimseldir; epok 2 ve 31, iki neden ve "etkisi bilinmiyor" kaydı Sınırlılıklar'dadır. A'nın ön bilgisi ve tohum kırılganlığı yazılıdır, C1 ve C2 hükümleri doğrudur, D maskelemenin yokluğuna kanıt gibi sunulmamıştır. "More steps were not run" cümlesi kalkmıştır. Dondurma commit'i a65507f 08.11.2026 17:51:23 +0300 tarihlidir ve zincir 23 saniye sonra başlamıştır; S1-S3 doğru aktarılmıştır. Dört künye doğrulama dosyasıyla uyumludur. Başlık ve `\includegraphics` satırları değişmemiş, üç şekil altyazısındaki değişiklik asgari ve doğru bulunmuştur. "submitted to ATEEC 2026" ve "sürücü ekler" yerindedir. "None of the twelve" (M9.7'de altı, M14.4'te altı model), "about a quarter" (0,10 / 0,39) ve "not recomputed" ifadeleri tutmaktadır. EN log'undaki tek "undefined" satırı bir yazı tipi uyarısıdır (`T1/pcr/n/n`). Özetten çıkan D cümlesi destekleyici bir sonuçtur, olumsuz sonuç gizlenmemiştir.

Bakılamayanlar: föyün arkasındaki JSON'lar (yalnız ε = 4/255 hücre değerleri `B109_ayrisim_e4.json` içinde doğrulandı), PDF'lerin görsel okuması, EN log'undaki 65 "Overfull" satırı, DeiT III dışındaki üç yeni atfın içeriği, TR özet, giriş, hesaplama ve ek dosyalarında `tara.py`.

## 2. İkinci tur: hüküm "geçer"

Çürütücü yalnız değişen kısmı bir kez okumuştur. 1, 2 ve 4-18 numaralı on yedi bulgunun hepsi iki dilde kapanmış, yeni major sorun çıkmamıştır. 3. bulgu (gönderim malzemeleri) kol kapsamı dışında olduğu için açıktır.

| No | Durum | EN | TR | Kanıt |
|---|---|---|---|---|
| 1 | kapandı | `sections/03_methodology.tex:119` | `03_yontem.tex:114` | "of DeiT ... and TrivialAugment in place of RandAugment"; `touvron2022deit` künyesi silindi |
| 2 | kapandı | `04_experiments.tex:154, 512` | `04_deneyler.tex:514` | +0,670 ve H3 +0,244 aralıklarıyla, "likewise exploratory" |
| 3 | açık, kapsam dışı | `paper/submission/` | - | üst karara bırakıldı |
| 4 | kapandı | `main.tex:137` | `main.tex:87` | "best permitted attack" |
| 5 | kapandı | `05_discussion.tex:19` | `05_tartisma.tex:20` | ε kaydı ViT'in terimine bağlandı, H3 ayrıldı |
| 6 | kapandı | `04_experiments.tex:517, 561`; `06_conclusion.tex:14` | `:519, :563`; `06_sonuc.tex:14` | "in an exploratory reading, at 4/255"; −0,136 ve −0,125 eklendi |
| 7 | kapandı | `03_methodology.tex:306` | `:301` | Mantel ölçütleri ve aleyhte bölgeler "set in the addendum itself" |
| 8 | kapandı | `03_methodology.tex:306` | `:301` | "before any of its full runs", duman koşuları sayılı |
| 9 | kapandı | `04_experiments.tex:390` | `:392` | "cannot be excluded" |
| 10 | kapandı | `04_experiments.tex:543` | `:545` | seçim ölçütü, iki SWSL çifti ve −0,182 yazılı |
| 11 | kapandı | `04_experiments.tex:147` | `:147` | "about as close to it" |
| 12 | kapandı | `04_experiments.tex:144` | `:144` | "by the registered rule ... largely explained" |
| 13 | kapandı | `05_discussion.tex:41` | `:42` | iki koşu, farklı tarif ve normalizasyon kaydı |
| 14 | kapandı | `03_methodology.tex:269` | `:264` | "intervals of blocks A, B, C1, C2 and G" |
| 15 | kapandı | `03_methodology.tex:67` | `:62` | iki kaynak saldırısı ve L2 denetimi istisnada |
| 16 | kapandı | `main.tex:180` | `main.tex:124` | yeniden üretilebilirlik yayımlanan aşamalarla sınırlı; "istek üzerine" vaadi kalktı |
| 17 | kapandı | `04_experiments.tex:245`; `05_discussion.tex:65` | `:247`; `:66` | iki uydurma doğru, keşifsel ve dışdeğerleme kaydıyla |
| 18 | kapandı | `05_discussion.tex:65, 74` | `:66, :75` | "in an exploratory repeat"; ilk 1000 görüntü kaydı |

İkinci turda giren sayılar föyde açılmıştır: M14.7 (satır 2846, 2847), M14.8 (2871, 2876-2881), M15.1 (2932, 2935, 2936), M15.3 (3001, 3008, 3009, 3081-3094). İşaret ve yuvarlama tutmakta, keşifsel olanlar etiketlidir. Hüküm tablosuyla çelişki ve EN-TR içerik farkı görülmemiş, yer açmak için silinmiş olumsuz sonuç ya da kayıt bulunmamıştır.

İkinci turda üç yeni minor bulgu çıkmıştır.

| No | Yer | Bulgu | Önerilen düzeltme |
|---|---|---|---|
| Y1 | `05_discussion.tex:19`, TR `05_tartisma.tex:20` | "Its dependence on architecture ... stays within the margin at all three budgets, under the longer attack and at the last checkpoint" beş koşul için doğru, ama protokol ve ölçek kaydı düşmüş; her-ikisi-doğru protokolünde H3 eşdeğer değil. | "under the same protocol and scale" eklensin. |
| Y2 | `04_experiments.tex:543`, TR `04_deneyler.tex:545` | "point the other way" σ farkının işaret değiştirdiği gibi okunabilir; fark yine negatif, yalnız öngörülenden küçük. | "differ by less than predicted". |
| Y3 | `main.tex:180`, TR `main.tex:124` | Dışarıda kalanlar listesi ikinci ekin ön kayıt metnini anmıyor; okur onu da açık depoda sanabilir. | Listeye "registration text" eklensin. |

Bu üç bulgu çürütücüden sonra kolun yöneticisi tarafından birer ibareyle kapatılmıştır (ayrıntı `04_metin_revizyonu.md` §7); bu son altı düzenleme çürütücüye yeniden okutulmamıştır.

Çürütücünün çalışma notu: karşılaştırma için scratchpad'e fark dosyaları ve iki betik yazmış, betiklerin kopyaları `/home/firat/curutucu_tur2.sh` ve `/home/firat/curutucu_tur2b.sh` olarak kalmıştır; depoda dosya değiştirmemiştir.
