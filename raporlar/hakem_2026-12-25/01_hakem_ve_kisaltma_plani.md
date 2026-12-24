# İç hakem raporu ve kısaltma planı (hakem-simulasyonu, salt okur; 25.12.2026)

Bu dosya hakemin dönüşünü ana oturumun kaydettiği biçimde tutar. Hakem önceki iç denetim raporlarını okumamıştır. Hesap ve benzetim betikleri aynı klasördedir: `hakem_re.py` (ana sayıların ham kayıttan yeniden hesabı), `hakem_re2.py` (M1'in kanıtı), `hakem_cut.py` (sayfa benzetimi). Aşağıda "01:", "03:", "04:", "05:", "06:", "07:", "04z:" önekleri `paper/manuscript/sections/` altındaki bölüm dosyalarını, "main:" `paper/manuscript/main.tex` dosyasını gösterir.

## Karar ve düzey

Karar büyük revizyondur (güven yüksek). Yöntem titizliği, ham veriden yeniden üretilebilirlik ve olumsuz sonuçların saklanmaması Q1 düzeyindedir; katkının kapsamı (iki küçük model, hücre başına iki ya da üç koşu, tek tarif) ve bugünkü okunabilirlik Q2 düzeyindedir. M1-M5 kapanır ve metin 20-23 sayfaya inerse makale IEEE Access için kabul edilebilir bir Q2 çalışmasıdır. Hakem σ, ρ, q, H1-H3 ve G bloğunu ham örnek kayıtlarından kendi betiğiyle yeniden hesaplamış, hepsi tutmuştur; uydurma ya da kaynaksız sayı görmemiştir.

## İddia-kanıt matrisi

| # | İddia (yeri) | Kanıt | Hüküm |
|---|---|---|---|
| 1 | İki modelde kaynak ve hedef ayrılmaz (01:23) | Önerme 1, 03:173-178 | tutar |
| 2 | CIFAR-10'da q = 0,936 | Tablo 4; yeniden hesap 0,936 | tutar |
| 3 | ρ(V-scr) = +0,012, eşdeğer | Tablo 4; yeniden hesap +0,0119 | kapsam kaydıyla tutar |
| 4 | H1 −0,364; H2 +0,260; H3 +0,003 | Tablo 6; yeniden hesap aynı | tutar |
| 5 | Benzemezliği büyük ölçüde gürbüzlük düzeyi açıklar | G bloğu; yeniden hesap −0,0210, eğim −2,073 | M2 |
| 6 | "Vulnerability-adjusted difference is only −0.021" (özet) | aynı | yanlış adlandırma, düzeltilmeli |
| 7 | Her-ikisi-doğru okumada pay 0,577'ye iner, artışın çoğu yönlüdür (01:29, 04:512) | föy M15.1 | yanlış, M1 |
| 8 | Aynı okumada ρ +0,188, H3 +0,100 | yeniden hesap aynı | tutar |
| 9 | CIFAR-100: q 0,840; ρ +0,143 | yeniden hesap aynı | tutar |
| 10 | Açık en iyi saldırıda korunur (0,960) | Tablo 7, Şekil 10 | "izinli saldırı" kaydıyla tutar |
| 11 | Büyük ön eğitim etkiyi büyütmez | C1, C2 | tutar |
| 12 | Gradyan kosinüsü benzerliği izler | Tablo 9 | tutar (ilişki, mekanizma değil) |
| 13 | ImageNetV2'de dönüştürücüler daha az benzer | Tablo 8 | betimsel, doğru etiketli |
| 14 | Protokol asimetriyi 4,36'dan 19,37'ye taşır | Şekil 15-16, Önerme 2 | tutar |
| 15 | 2×2 karşıtlıkları öteki bütçelerde ve son kontrol noktasında tutar | Tablo 11 | tutar |

## Büyük bulgular

M1. Her-ikisi-doğru protokolündeki simetrik pay yanlıştır (01:29, 04:512, föy M15.1 ve TR karşılıkları). `_curutme_her_ikisi.py` payı (σ_R − σ_V)/(S_R − S_V) ile hesaplar; G = Δσ − ½Δρ özdeşliği panel üyesinin w'si sabitken geçerlidir, ortak maskede panel w'si eşe göre değişir ve sadeleşmez. Üç tohum ortalamaları: CIFAR-10 hedef-doğru G 0,389, simetrik 0,365, yönlü 0,025, panel w kayması 0, pay 0,936; CIFAR-10 her-ikisi-doğru G 0,735, simetrik 0,424, yönlü 0,098, panel w kayması 0,213, simetrik/G 0,577, simetrik/(simetrik + yönlü) 0,812; CIFAR-100 her-ikisi-doğru G 0,810, simetrik 0,401, yönlü 0,151, panel w kayması 0,258, simetrik/G 0,495, simetrik/(simetrik + yönlü) 0,725. "Most of the growth is directional" yanlıştır: CIFAR-10'daki 0,346'lık artışın 0,213'ü panel kırılganlığından, 0,073'ü yönlü, 0,059'u simetrik terimden gelir. Sağlam kalanlar ρ, H1-H3 ve kayıtta adı geçen sürümün 0,707'sidir. Düzeltme: üçüncü terim yazılır, pay 0,812 ve 0,725 olarak verilir ya da q bu protokolde hiç verilmez. Sayı kapısı bu hatayı yakalayamaz, çünkü föy aynı sayıyı taşır; düzeltme önce föyü üreten betikte ve kaynak JSON'da yapılmalıdır.

M2. G bloğunun −0,021'i düzeltilmiş grup farkı değildir ve sıfıra doğru küçülmüştür (main:137, 01:34, 04:599-602, 05:19). Ortak doğrunun artıklarını gruplamak, aile ile ω ilişkiliyken farkı (1 − r²) ile çarpar; burada çarpan 0,49'dur. Standart düzeltilmiş fark (σ ~ ω + aile) −0,043'tür ve makalede yalnız Şekil 13 altyazısında geçer. Kayıtlı eşik dengesizdir: ω'nın hiç etkisi olmasa istatistik −0,123 çıkardı, karşı bölge (≤ −0,15) bu tasarımda pratikte ulaşılmazdı. Hüküm kayıtlı olduğu için kalır; −0,043 de −0,05'in üstündedir. Düzeltme: özette "vulnerability-adjusted difference" yerine "residual difference"; IV-I'ye tek cümle: gruplanmış artık farkı küçültülmüş bir ölçüdür, birlikte kestirilen aile terimi −0,043'tür ve 15 model ikisini ayıramaz.

M3. Sayfa kuralı atlanmıştır (`paper/submission/pre_submission_checklist.md`:40, "without a hard page limit"). Dergi 20 sayfayı aşan makaleyi (ek dosya ve ekler hariç) gönderimde ayrıca değerlendirir. Ana oturumun 25.12.2026 doğrulaması: derginin gönderim sayfası kesin sınır koymaz ama 20 sayfanın altını kuvvetle önerir; 2025 kontrol listesi baş editöre ön başvuru ister; 2026 kontrol listesi 20 sayfayı aşan gönderimin ilk editör incelemesinde kısaltma ya da yazılı gerekçe için taslak olarak iade edilebileceğini söyler.

M4. Manşeti sınırlayan kanıt açık değildir (main:180): G sonucu ikinci ekten gelir, o ekin kayıt metni, verileri ve betikleri açık depoda yoktur.

M5. Ana nedensel soru yanıtsızdır ve eksik koşu lojistik nedenlidir (04:607, 05:65). Hakem "neden süre sınırı olmadan yeniden koşmadınız" diye soracaktır. Ya tek hücre yeni bir ek kayıtla tamamlanır ya da soru "bu tasarım ayıramaz" diye tek yerde ve kısa yazılır; bugün aynı öykü dört yerde anlatılır.

M6. SVHN deneyinin yöntemi yoktur (04:688, Şekil 15): yöntem bölümünde SVHN geçmez. III-A ya da III-C'ye iki cümle gerekir.

M7. Okur yükü: 32 sayfa, 19 şekil, 15 tablo, yirmiden fazla kod (K-a…K-c, H1-H3, H10, H10k, S1-S7, S10-3, O1, A, B, C1, C2, D, G, B1-09, B1-18). Şekil 5 ve 6'daki B2-B10 kodları metinde tanımlı değildir. Kapsam kaydı tam biçimiyle altı yerde yinelenir.

## Küçük bulgular

m1. 05:24, "zayıf kaynak daha güçlü saldırıdan kazanmalı" çıkarımı zayıftır; ifade yumuşatılmalı. m2. Başlıktaki "Different", G hükmüyle "daha az gürbüz" diye okunabilir; Tartışma'da tek cümlelik yanıt yeter. m3. Eksik kaynak: arXiv 2310.11597 (kaynak ve hedef gücünü "transmissibility" ve "receivability" diye ayrı ölçer; II-B'de anılmalı; doğrulanmalı). m4. Tablo 9 altyazısında τ̄ işaretinin çizgisi harfin üstüne biner (s. 20); Şekil 8 ve 11 altyazılarına da bakılmalı. m5. Tablo 1'in (s. 12) son sütunu dipnot yüzünden aşırı geniştir. m6. 03:275, yöntem bölümü sonuç verir ("The results below narrow it…"). m7. Tablo 8'de Liu çiftinin satırı iki kez vardır (04:430 ve 04:432).

## Sözcük bütçesi (yorumlar hariç)

| Bölüm | Düzyazı | Altyazı | Şekil | Tablo | A sonrası | A+B sonrası |
|---|---|---|---|---|---|---|
| I Giriş | 1.462 | 0 | 0 | 0 | ~1.080 | ~940 |
| II İlgili çalışmalar | 1.129 | 0 | 0 | 0 | ~950 | ~695 |
| III Yöntem | 4.024 | 369 | 6 | 0 | ~3.670 | ~3.045 |
| IV Deneyler | 6.125 | 1.378 | 11 | 11 | ~4.900 | ~3.890 |
| IV-K Hesaplama | 327 | 0 | 0 | 0 | ~255 | ~190 |
| V Tartışma | 2.380 | 0 | 0 | 0 | ~1.515 | ~1.195 |
| VI Sonuç | 446 | 0 | 0 | 0 | ~245 | ~200 |
| Ekler | 1.016 | 253 | 2 | 4 | ~915 | ~520 |
| Toplam | 16.909 | 2.000 | 19 | 15 | ~13.530 | ~10.680 |

En uzun alt bölümler IV-I (1.283), IV-D (1.038), V-D (908) ve III-J'dir (901). Özet 248 sözcüktür. Kaynakça 80 kayıt, yaklaşık 2,4 sayfadır.

## Kesim listesi

Bir sayfa yaklaşık 48 sütun-cm'dir; tam genişlik şeklin kazancı iki sütun üzerinden, altyazı dahil verilmiştir.

### Kademe A, bedelsiz (yaklaşık 3.380 sözcük ve 40 sütun-cm; beklenen 28 sayfa)

| # | Yer | Ne | Kazanç | Bilgi nerede kalıyor | Öneri |
|---|---|---|---|---|---|
| A1 | 04:651-658 | Şekil 14 (addendum_sensitivity) | 22 cm | Tablo 11, eşikler Tablo 10 ve Şekil 5; yalnız tohum üçgenleri gider | sil |
| A2 | 04:519-526 | Şekil 12 (estimates_forest) | 18 cm | Tablo 4, 6, 8 | sil |
| A3 | 05:19 | 298 sözcüklük bulgu özeti | 150 | IV-C, IV-D, IV-H, IV-I | yarıya indir |
| A4 | 05:36 | Önerme 1'in ve çift ayrışımının yinelenmesi | 105 | 04:67-71 | üç cümle |
| A5 | 05:21, 05:24, 05:26 | Protokol, saldırı ve ImageNet yinelemesi | 55+90+60 | IV-E, IV-F, IV-H | kısalt |
| A6 | 05:65, 05:74, 05:80 | Sınırlılıklarda sonuç sayıları ve V-scr+ öyküsü | 130+80+55 | 04:607, 04:515, 04:621 | içerik kalır, sayı yerine bölüm atfı |
| A7 | 05:41, 05:49, 05:53, 05:88 | Raporlama ve gelecek işlerde yineleme | 30+60+25+25 | IV-J | kısalt |
| A8 | 06:12, 06:14 | Sonuçta bulguların yeniden sayılması | 125+75 | Özet, V-A | toplam ~245 sözcük |
| A9 | 01:45 | Girişteki sınır paragrafı | 105 | Özet, IV-H, V-D | üç cümle |
| A10 | 01:19 | Kayıt ve ikinci ek ayrıntısı | 95 | III-D, III-J | iki cümle |
| A11 | 01:29, 01:34, 01:40, 01:49, 01:51 | Katkılarda sayı yığını (M1'deki 0,577 de çıkar) | 55+45+45+20+20 | IV-C, IV-D, IV-J | katkı başına bir ana sayı |
| A12 | 04:517 | "For this scratch-trained ViT-Tiny, then…" paragrafı | 67 | 05:19 | sil |
| A13 | 04:141, 04:144, 04:151 | Tablo 4 ve Şekil 7'deki sayılar, kapsam yinelemesi | 40+45+30 | Tablo 4 | kısalt |
| A14 | 04:226, 04:333 | Tablo 6 ve 7'nin metinde okunması | 55+40 | Tablo 6, 7 | yalnız hüküm ve kestirim |
| A15 | 04:67, 04:75, 04:158 | Ayrıştırma gerekçesi, masa çözümlemesi, bootstrap açıklaması | 35+45+35 | Önerme 1, Tablo 3, Tablo 4 | kısalt |
| A16 | 04:607 ile 03:312, 04z:19 | V-scr+ öyküsü dört kez | 55+60+45 | tam öykü yalnız 04:607 | birleştir; sapma beyanı 03:312'de kalır |
| A17 | 04:536, 04:599, 04:602, 04:611-621 | İkinci ek girişi ve tablo okuması | 30+35+30+100 | Tablo 10, 11 | kısalt |
| A18 | 04:444, 04:454, 04:503-515 | Tablo 9'un metinde okunması, ölçek yinelemesi | 30+45+100 | Tablo 4, 9 | kısalt |
| A19 | 04:667-688 | Özdeşliğin yeniden anlatılması | 115 | III-G, Şekil 15-16 | kısalt |
| A20 | 04:19, 57, 71, 147, 220, 231, 236, 241, 245, 339, 384, 387, 393 | Yol gösterici ve yinelenen son cümleler | ~300 | ilgili tablolar | sil |
| A21 | 03:148, 03:221, 03:28, 03:275 | Yarı-simetri modeli, koşullama gerekçesi, giriş, sonuç cümlesi | 40+45+28+45 | 02:47, 02:55, IV-I | sil ya da kısalt |
| A22 | 03:178, 03:233, 03:258, 03:302-308 | Yinelenen açıklama | 15+12+20+90 | Şekil 6, Sınırlılıklar | kısalt; beyanlar kalır |
| A23 | 02:19, 02:23, 02:39, 02:47, 02:55 | Girişle ve III-E ile örtüşme | 20+30+45+50+35 | Giriş, III-E, III-G | kısalt |
| A24 | 04z:29; 07:40, 84, 103, 111, 118, 126 | Yinelenen süre ve varyans bilgisi | 25+100 | Şekil 6, IV-J | kısalt |
| A25 | 04:253, 04:460, 04:593, 04:82 altyazıları | 78-90 sözcüklük altyazılar | ~100 | metin | iki-dört cümle |
| A26 | 04:432; 04:576-581 | Yinelenen Liu satırı; Tablo 10'da H1 satırları Tablo 11 ile aynı | ~2 cm | Tablo 8, 11 | sil; hüküm satırları kalır |

### Kademe B, düşük bedelli (yaklaşık 2.450 + 395 sözcük ve 160 sütun-cm; A+B sonrası beklenen 23 sayfa, ekler hariç yaklaşık 22,3)

| # | Yer | Ne | Kazanç | Bedel | Öneri |
|---|---|---|---|---|---|
| B1 | 03:316-324 | Şekil 6, kayıt zinciri | 23 cm | Zaman çizelgesi görseli; tarihler Şekil 1(d) ve 5'te | ek dosyaya; önce 03:305'teki "besides the matrices in Figure 6" ifadesi metne açılır |
| B2 | 03:205-211 | Şekil 4, panel üyeleri | 22 cm | ImageNet kimlikleri Tablo 8'de | ek dosyaya, CIFAR kimlikleri için ~70 sözcüklük cümle eklenir |
| B3 | 03:277-285 | Şekil 5'in "Second addendum" bölümü | 12 cm | Aynı kurallar Tablo 10'da; B1-09 ve B1-18'de H2-H3 bölgeleri Tablo 10 notuna yazılmalı | yeniden çiz |
| B4 | 03:36-41 | Şekil 1'in (e) paneli | 7 cm | Şekil 3 ile aynı içerik | küçült |
| B5 | 07:23-96 | Ek A: Tablo 12-13, Şekil 18-19, 394 sözcük | ~50 cm | Üç davranışsal okuma ana PDF'ten çıkar | ek dosyaya; 01:49 atfı güncellenir |
| B6 | 04:709-717 | Şekil 17 | 18 cm | Eğim ve r değerleri 04:685'te | ek dosyaya |
| B7 | 04:367-374 | Şekil 10 | 10 cm | Kaynak bazında değerler; aralıklar 04:336'da | ek dosyaya |
| B8 | 07:165-187, 04:108-131 | Tablo 15 ve Tablo 3 | 13 cm | Keşifsel panel ve havuz tablosu; p en küçük değeri 04:674'te | ek dosyaya |
| B9 | 04:341-365 | Tablo 7 | ~8 cm | Karar ve aralık 04:333'te | sil |
| B10 | 03:302, 305, 308, 312, 270, 275 | Kayıt ve istatistik anlatımı | 35+60+50+30+60+40 | Özet hash'leri ve ayrıntı | beyanların özü kalır, ayrıntı ek dosyada |
| B11 | 03:68, 85, 98, 110, 120, 195, 203 | Tarif ve panel ayrıntısı | 35+20+35+20+40+40+50 | Şekil 2 ve ek dosyada kalır | sıkıştır |
| B12 | 02:19-55 | İlgili çalışmalar | 255 | Birkaç kaynağın açıklaması | sıkıştır |
| B13 | 04:231, 241, 245, 454, 509, 602, 607 | Keşifsel duyarlılık ayrıntısı | 35+55+40+70+35+55+55 | İkincil sayılar | sıkıştır; S1-S7 sonuçları kalır |
| B14 | 04:54, 75, 147, 158, 396, 611-621, 667-688 | Yoğun sayı cümleleri | ~490 | Yan sayılar | sıkıştır |
| B15 | 01, 05, 06, 04z | İkinci tur sıkıştırma | 135+320+45+65 | Üslup dışında yok | sıkıştır |

### Kademe C, bedelli (yaklaşık 80 sütun-cm; A+B+C sonrası beklenen 21 sayfa, ekler hariç yaklaşık 20,4)

| # | Yer | Ne | Kazanç | Bedel |
|---|---|---|---|---|
| C1 | 04:690-697 | Şekil 15 | 21 cm | CIFAR-100, L2 ve SVHN'in protokol değerleri küçük tabloya ya da Şekil 16'ya taşınmalı |
| C2 | 04:204-211 | Şekil 8 | 17 cm | CIFAR-100 ve ImageNetV2 ısı haritası gider; CIFAR-10 Şekil 1(c)'de kalır |
| C3 | 04:195-202 | Şekil 7 | 17 cm | En anlaşılır sonuç görseli; tohum bazında q ve ImageNet payları metne girmeli |
| C4 | 04:317-324 | Şekil 9 | 17 cm | Değerler Tablo 5'te; 2×2'nin tek görseli gider |
| C5 | 07:135-163 | Tablo 14 | 8 cm | Basit etkiler; H3'ün dar okuması 04:236'da kalır |

Hakemin önerisi: A ve B tümüyle, C'den yalnız C1 ile C2 uygulanır (yaklaşık 22 sayfa), Şekil 7 ve 9 kalır ve baş editöre kısa bir gerekçe yazılır. Kapsam kaydı için en az tekrar: özet (kısa), 05:19 (tam biçim), 05:74 (sınırlılık) ve sonuçta tek cümle; girişte tek cümle ve IV-H'ye atıf yeter. Yönlü terimin sonuç olarak söylendiği her cümlede ε = 8/255 kaydı kalır.

## Kesilmemesi gerekenler ve teknik uyarılar

İçerik: K-a, K-b, K-c (iki veri kümesi), H1-H3, saldırı tarafı, maskeleme, H10/H10k ve sekiz bloğun hükümleri, S1-S7; Ek C (tutmayan kayıtlı öngörüleri taşır, 07:118-126); G hükmü, "A ve G kör değildi" beyanı, üç sapma ve 3 Aralık tekrarı; üretilmeyen çözümlemeler paragrafı (03:314), eski kontrol noktası çifti beyanı (03:88), ATEEC paragrafı (01:51), veri erişimi ve yapay zekâ beyanı.

Teknik: (1) Satırın üstündeki `% FOY:` yorumu paragrafla birlikte taşınmalı ya da silinmeli; birleştirilen paragrafta iki yorumun satır listeleri de birleşmeli; `% YON:` ve `% KAYNAK:` için de aynısı geçerlidir. (2) Türkçe ayna: kapı alt bölüm, tablo, şekil, denklem ve 200 karakteri aşan satır sayısını eşit ister; her silme ve birleştirme iki dilde aynı anda yapılmalı. (3) İddia kapısının aradığı ifadeler: "four sources of variance", "$25$ epochs", 0.32, 0.22, 0.48, 1.58, 2.85, 0.989, 1.000, "not testable in this design", "weaker question", "we report the slope rather than a correlation", `e\,p + r_{\text{cond}}`, tohum yayılımına oran verilmediği cümlesi, ikinci sürücü ve üç/dört protokol cümleleri, "covers three datasets". (4) Ek A taşınırsa sayı kapısının kapsamına ek dosya eklenmeli (Hoyer ve Gini gibi değerler artefaktlarla karşılaştırılıyor). (5) Silinen şekillerin atıfları: Şekil 14 → 04:621; Şekil 12 → 04:503; Şekil 6 → 03:302, 03:305, 04z:29; Şekil 4 → 03:195; Şekil 17 → 04:685; Şekil 10 → 04:336; Tablo 3 → 04:75, 04:685; Tablo 15 → 07:133. (6) M1 düzeltmesi önce föyü üreten betikte ve kaynak JSON'da, sonra EN ve TR'de yapılmalı. (7) Kapak mektubu, beyanlar ve kontrol listesindeki şekil, tablo ve sayfa sayıları güncellenmeli; `paper/supplementary` şu an boştur.

## Hakemin doğrulayamadıkları

Sayfa tahminleri geçici kopyada gerçek derlemeyle ölçülmüş, ama kısaltma cümle silerek taklit edilmiştir; ±1 sayfa oynayabilir. ImageNetV2 değerleri, Mantel ve CKA sınamaları, bootstrap aralıkları, AutoAttack, McNemar, protokol katmanı ve Ek A yeniden hesaplanmamıştır. ε ve son kontrol noktası matrisleri yalnız föyle karşılaştırılmıştır. Literatür için iki kısa arama yapılmıştır. Derginin güncel çeyrek dilimine bakılmamıştır; Q1-Q2 değerlendirmesi içerik düzeyine ilişkindir. Birinci ek kaydın tam metni okunmamış, kapılar koşulmamıştır.
