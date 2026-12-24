# MAKALE1 — Bağımsız dış denetim (kısa ad: minimax-m4)

Tarih: 2026-12-25. Malzeme: `paper/manuscript/main.pdf` (32 sayfa), `main.tex` ve `sections/*.tex`, `results/C1_REFERANS_FOYU.md`, üç ön kayıt belgesi, iki sapma kaydı, 19 şekil, gönderim malzemeleri. Denetim yalnızca raporlamadır; hiçbir dosya düzeltilmedi.

## Hüküm

Kararım büyük revizyon; ret değil. Makale yöntemsel olarak titiz, kısıtlarını açıkça yazan ve sayıları izlenebilir bir çalışma: 30 tablo satırı ve 15 ek küme olmak üzere kırk beş sayı kümesini `% FOY` yorumlarından `results/C1_REFERANS_FOYU.md` içine kadar izledim, hepsi tuttu. Buna karşılık başlık ve özet, makalenin kendi kayıtlı analizinin (blok G) zayıflattığı bir okumayı öne çıkarıyor; yönlü terimin "sıfıra denkliği" beş koşula bağlı ve iki ölçekte işaret değiştiriyor; 32 sayfa, 19 şekil ve 15 tablo bir dergi makalesi için fazla. Kısaltılıp (hedef ~20 sayfa), başlık ile özet koşullandırılıp blok G bir dipnot değil ana mesaj hâline getirilirse IEEE Access için yayımlanabilir; olduğu gibi sunulursa reddedilme riski yüksek.

## 0. İlk hükümden ne değişti

İlk hükmümü yalnız PDF'i okuduktan sonra `calisma/minimax-m4/01_ilk_hukum.md` dosyasına yazdım: büyük revizyon. İkinci adımdan sonra karar değişmedi, gerekçelerin ağırlığı değişti.

1. Sayı şüphem kalktı. İlk okumada "sayılar tutarlı görünüyor" demiştim; şimdi kırk beş kümenin hepsinin föyde karşılığı var.
2. Blok G'nin kırılganlığı somutlaştı. σ tanımı gereği −ω/2 içeriyor; aile içi eğimler −2,096 (ViT) ve −0,626 (ResNet), ortak eğim −2,073. "Büyük ölçüde gürbüzlükle açıklanıyor" hükmü, verinin kendi keşifsel analizinin desteklemediği bir ortak eğim varsayımına dayanıyor.
3. Şekil 1'in ikinci ek hücrelerini (28 modelli matris) göstermediğini ilk okumada fark etmemiştim.
4. Kaynakçanın dört maddesini web'de doğruladım; hepsi doğru çıktı.

## 1. Hakem kararı ve gerekçesi

### 1.1 Karar

Büyük revizyon (major revision). Ret gerekçesi olabilecek tek nokta, iddianın kapsamı ile kanıtın kapsamı arasındaki orantısızlıktır (bkz. Z1, Z3, Z5); bu, düzeltilebilir bir sunum sorunudur, veri ya da yöntem hatası değildir.

### 1.2 Q1-Q2 düzeyi

Yöntem ve şeffaflık bakımından IEEE Access ortalamasının üstünde; katkının önemi ve sunum bakımından altında. Özgün katkı, transfer oranının hedef zafiyeti + simetrik benzerlik + yönlü artığa ayrıştırılmasıdır; bu bir muhasebe özdeşliğidir ve asıl içeriği ölçülen değerlerdedir. Ölçülen değerler ise küçük modellerle (ViT-Tiny, ResNet-18), karışık kayıplı zayıf bir çekişmeli eğitim tarifesiyle ve hücre başına iki-üç koşuyla elde edilmiş, koşullu ve kısmen olumsuz bir sonuç veriyor. Bu nedenle makale, "büyük bir yöntemsel yenilik" değil, "titiz bir ölçüm ve protokol uyarısı" olarak okunmalıdır. Q1-Q2 düzeyinde yayımlanabilir; ancak bunun için okunabilir olması gerekir, şu an değil.

### 1.3 Güçlü yanlar

**G1 — major (güçlü yan) — Sabit dış panel ile tanımlanabilirlik.** Yer: `03_methodology.tex:132-180` (Denklem 1-5, Önerme 1), PDF s. 6-7. Kanıt: İki modelli tasarımın kaynak/hedef ayrımını neden yapamadığı gösteriliyor; panel ile birlikte w, τ̄ ve r ayrı ayrı tanımlanıyor. Öneri: Korunmalı.

**G2 — major (güçlü yan) — Ön kayıt zinciri belgelerle uyumlu.** Yer: `03_methodology.tex:302-314`, Şekil 6 (PDF s. 12). Kanıt: `ON_KAYIT_2026-10-29.md` satır 50-107 ile karşılaştırdım: K-a/K-b/K-c ve H1-H3 kuralları, δ = 0,10, Holm ilkesi, B5'in izinli saldırıları (PGD-10, MI-PGD-10, ViT kaynaklarında TGR-10) ve bölge sırası (O2 > O5 > O1 > O3 > O3-varyant > O5a) birebir uyuşuyor. Sapma kaydı (`ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md`) S1-S3'ü ve ikinci makinedeki tekrarı ayrıntısıyla veriyor; makale bunları özetliyor. Öneri: Korunmalı; kısaltılabilir (bkz. Soru 3).

**G3 — major (güçlü yan) — Protokol katmanı.** Yer: `04_experiments.tex:663-717`, Şekil 15-17 (PDF s. 24-25), Önerme 2 (`03_methodology.tex:235-240`). Kanıt: Aynı modellerde asimetri dört protokolde +4,36'dan +19,37'ye çıkıyor; h ölçeğinde protokol değişimi yalnız hedef potansiyelini kaydırıyor (en büyük |g| = 0,0044). Bu, makalenin en aktarılabilir bulgusu. Öneri: Korunmalı, öne çıkarılmalı.

**G4 — major (güçlü yan) — Duyarlılıklar kararları ayakta tutuyor, tutmayanlar yazılmış.** Yer: Tablo 4 ve 6 (PDF s. 14, 18), `04_experiments.tex:158, 231`. Kanıt: Panel jackknife, δ = 0,06, logit/oran ölçekleri, Welch ve hiyerarşik bootstrap satırları var; hiçbiri kararı değiştirmiyor. Öneri: Korunmalı.

**G5 — major (güçlü yan) — Kısıtlar bölümü.** Yer: `05_discussion.tex:65-80`. Kanıt: Zayıf AT tarifesi, hücre başına iki koşu, V-scr+'ın kırpılması, TGR uyarlamasının doğrulanmamış olması, PGD-50 ile korunma oranının yeniden hesaplanmaması, sızıntı ablasyonunun zayıf sorusu tek tek yazılmış. Öneri: Korunmalı; madde işaretlerine çevrilebilir.

**G6 — minor (güçlü yan) — Mutlak gürbüzlükte referans sonuçlarla karşılaştırılmaması gerektiği yazılmış.** Yer: `03_methodology.tex:80`. Kanıt: "Half of the loss is clean and training starts from clean checkpoints, so this mixed-loss PGD adversarial fine-tuning is not the PGD adversarial training of Madry et al., and its robust accuracies should not be read against reference results for that method."

### 1.4 Zayıf yanlar

**Z1 — major — Başlık ve özet, blok G'nin zayıflattığı okumayı öne çıkarıyor.** Yer: `main.tex:74-76` (başlık), `main.tex:137` (özet), `01_introduction.tex:29`, `06_conclusion.tex:12`. Kanıt: Başlık "Less a Weak Source than a Different One". Blok G'ye göre (`04_experiments.tex:599-602`, Tablo 10, PDF s. 21) benzerlik farkı −0,251'den −0,0210'e düşüyor ve kayıtlı kurala göre "büyük ölçüde gürbüzlük düzeyiyle açıklanıyor"; blok A (`04_experiments.tex:611`) ViT'in transformatör paneline de daha uzak olduğunu gösteriyor (σ_T farkı −0,034, aralık [−0,048, −0,019]), yani "farklı olma" CNN-transformer ayrımına oturmuyor. Özet bu iki sonucu da içeriyor, başlık ikisini de taşımıyor. Öneri: Başlığı koşullandırın (ör. "...under a target-correct, log-scale protocol" ya da "Less a Weak Source than a Less Robust One"), özette blok G cümlesini ikinci cümleye taşıyın.

**Z2 — major — Yönlü terimin denkliği beş koşula bağlı ve kırılgan.** Yer: `main.tex:137`, `04_experiments.tex:506-517, 621`, `05_discussion.tex:19-21`, `06_conclusion.tex:14`. Kanıt: ρ(V-scr) = +0,012 yalnız hedef-dogru + log ölçeği + CNN paneli + CIFAR-10 + ε = 8/255'te bant içinde. Logit ölçekte −0,304 (CIFAR-10) ve −0,413 (CIFAR-100), yani işaret değişiyor ve ViT yönlü olarak daha güçlü kaynak oluyor; her-ikisi-doğru'da +0,188; ε = 16/255'te +0,150; CIFAR-100'de +0,143 (kayıtlı, çürütüldü). Ölçek ailesinde bant içi κ aralığı [−0,20, +0,25]. Öneri: Özette denkliği koşul listesiyle birlikte verin; logit ölçekteki işaret değişiminin anlamını özete taşıyın.

**Z3 — major — Blok G'nin "büyük ölçüde açıklanıyor" hükmü ortak eğim varsayımına dayanıyor.** Yer: `04_experiments.tex:599-602`, Tablo 10 ve Şekil 13 (PDF s. 21). Kanıt: σ, Denklem 2 ve 5 gereği −ω/2 içeriyor, yani yordayıcı sonucun içinde. Ortak eğim −2,073; ViT içi −2,096, ResNet içi −0,626; yalnız ResNet doğrusuna göre ViT'ler −0,182 sapıyor (föy 2871). Kayıtlı kural (artık farkı > −0,05 ise "açıklanıyor") ortak eğimle hesaplanan −0,0210 değerini kullanıyor. Makale bunu "keşifsel" olarak yazıyor ama hükmün kendisi kayıtlı ve birincil okuma. Öneri: "Büyük ölçüde açıklandı" ifadesini "ortak eğim varsayımı altında" ile niteleyin; ResNet eğimiyle elde edilen −0,182'yi hükmün yanına koyun.

**Z4 — major — İkiye-iki tasarımda hücre başına iki koşu; birincil çıkarım havuzlanmış varyansla 5 serbestlik derecesinde.** Yer: `03_methodology.tex:270`, Tablo 6 (PDF s. 18), `04_experiments.tex:231`. Kanıt: Welch %95 aralıkları H1 [−0,569, −0,160] (df 1,10) ve H2 [+0,029, +0,491] (df 1,63); Welch-Holm p değerleri 0,027, 0,042, 0,026 (föy 3143-3145). H2'nin Welch alt sınırı +0,029. Makale bunu dürüstçe yazıyor. Öneri: H1-H3'ü "iki koşuyla sınırlı" olarak adlandırın; havuzlanmış varyansın gerekçesini (V-scr hücresinin üç koşusu) açıkça yazın ya da Welch'i birincil yapın.

**Z5 — major — Ölçek: 32 sayfa, 19 şekil, 15 tablo, ~17.250 sözcük gövde metni.** Yer: PDF s. 1-32. Kanıt: Bölüm dosyalarındaki gövde metni (yorum satırları, tablolar ve şekil blokları hariç) 17.253 sözcük: 01: 1.514; 02: 1.189; 03: 3.586; 04: 6.676; 04z: 331; 05: 2.420; 06: 447; 07: 1.090 (kendi hesabım, `.tex` dosyalarından). Öneri: ~20 sayfaya indirin (bkz. Soru 3).

**Z6 — major — Mutlak gürbüzlük düşük; sonuçların geçerlilik alanı dar.** Yer: Tablo 1 (PDF s. 12), `03_methodology.tex:80`, `05_discussion.tex:53, 65`. Kanıt: Karışık kayıplı ince ayar ile ResNet-18 AutoAttack %37,93, ViT-Tiny %29,14; temiz doğruluklar %85,78 ve %73,53. Makale bunun Madry tipi AT olmadığını yazıyor. Öneri: Kısıtlar bölümüne "sonuçlar bu zayıf AT rejimine koşulludur; daha güçlü bir tarifeyle doğrulanmadı" cümlesini ekleyin.

**Z7 — minor — "İlk katkı" olarak sunulan tanımlanabilirlik sonucu cebirsel olarak basit.** Yer: `01_introduction.tex:23`, `03_methodology.tex:173-178`. Kanıt: Önerme 1(a) iki modelli matriste antisimetrik kısmın tek sayı olduğunu söylüyor; bu, K = 2 için Hodge derece sayımının doğrudan sonucu. (b)-(d) yerine koyma ile birkaç satırda çıkıyor (`03_methodology.tex:178`). Öneri: "İlk katkı" yerine "yöntemsel çerçeve" deyin.

**Z8 — minor — Yenilik iddiası belgelenmemiş bir taramaya dayanıyor.** Yer: `02_related_work.tex:39`. Kanıt: "In a search of the transfer literature from 2017 to October 2026 we did not find a study that separates a transfer rate into..." Veritabanları, sorgular ve ölçütler yazılmamış; 2017 başlangıcı gerekçesiz. Öneri: Taramayı bir cümleyle belgelendirin ya da "bilgimiz dahilinde" ifadesine çekilin.

**Z9 — minor — "En iyi izinli saldırı" ifadesi saldırı uzayını olduğundan geniş gösteriyor.** Yer: `main.tex:137`, `04_experiments.tex:333-336`, `05_discussion.tex:74`. Kanıt: İzinli saldırılar PGD-10, MI-PGD-10 ve ViT kaynaklarında TGR ile sınırlı (`ON_KAYIT_2026-10-29.md` satır 90). Girdi çeşitliliği, kendi kendine topluluk ve PGD-50 ile korunma oranı yeniden hesaplanmamış; TGR uyarlaması yayımlanmış kazancına karşı doğrulanmamış (`03_methodology.tex:68`). Öneri: Özette "best permitted attack" yerine "kayıtlı saldırılar arasında en iyisi" deyin.

**Z10 — minor — [18] önceki sürüm "submitted" olarak atıf yapılmış.** Yer: `01_introduction.tex:51`, `references.bib` (sahin2026behavioral), kapak mektubu, `declarations.txt` madde 4. Kanıt: ATEEC 2026 bildirisi "under review"; örtüşme girişte ve kapak mektubunda beyan edilmiş. Öneri: ATEEC kararı geldiyse durumu gönderim öncesi güncelleyin.

**Z11 — minor — Yapay zekâ beyanı ile CRediT arasında gerilim.** Yer: `main.tex:188`, `declarations.txt` madde 8-9. Kanıt: Teşekkürde "drafting and revising the manuscript text in all sections, and with implementing the analysis and verification scripts" deniyor; CRediT'te birinci yazar "Writing – original draft" ve "Software" taşıyor. Öneri: Teşekkürdeki ifadeyi "dil ve biçim yardımı ile betik yazımı" olarak somutlaştırın.

## 2. İddia ile kanıt uyumu

### 2.1 İzlenen sayılar

Her satırda: makaledeki yer, makaledeki değer, `% FOY` yorumunun gösterdiği föy satırı, föydeki değer, sonuç. Föy satırlarını `results/C1_REFERANS_FOYU.md` içinden tek tek açtım.

| # | Makaledeki yer | Makaledeki değer | Föy satırı | Föydeki değer | Sonuç |
|---|---|---|---|---|---|
| 1 | Özet (`main.tex:137`), Tablo 4 (PDF s. 14) | q = 0,936 [0,925; 0,948] | 1587 | ort q 0.936 (q_s 0.940/0.928/0.940); [0.925; 0.948] | tutuyor |
| 2 | Özet, Tablo 4 | ρ(V-scr) = +0,012 [−0,007; +0,031] | 1588 | ort rho +0.012 (tohumlar +0.025/+0.007/+0.004); [−0.007; +0.031] | tutuyor |
| 3 | Giriş (`01_introduction.tex:29`), Tablo 4 | Δ_seed = +0,566 [0,537; 0,604] | 1589 | Delta_w +0.566; bootstrap [+0.537; +0.604] | tutuyor (ad farkı: föyde Δ_w) |
| 4 | Özet, Tablo 6 (PDF s. 18) | H1 = −0,364 [−0,415; −0,314] | 1526 | aynı | tutuyor |
| 5 | Özet, Tablo 6 | H2 = +0,260 [+0,186; +0,335] | 1527 | aynı | tutuyor |
| 6 | Özet, Tablo 6 | H3 = +0,003 [−0,020; +0,026] | 1528 | aynı | tutuyor |
| 7 | Özet, Tablo 7 (PDF s. 18) | korunma 0,960 [0,941; 0,976] | 1624-1625 | 0.960; [0.941; 0.976] | tutuyor |
| 8 | IV-E (`04_experiments.tex:339`) | PGD-10 − AA farkı 3,20-7,40 puan | 1673 | "Fark araligi 3.20; 7.40 puan" | tutuyor |
| 9 | Özet, Tablo 4 | CIFAR-100 q = 0,840 [0,795; 0,885] | 1838 | aynı | tutuyor |
| 10 | Özet, Tablo 4 | CIFAR-100 ρ = +0,143 [+0,101; +0,184], TOST p 0,953 | 1839 | aynı | tutuyor |
| 11 | Özet, Tablo 8 (PDF s. 19) | Ā^σ_IN = −0,142 [−0,197; −0,090] | 1938 | aynı | tutuyor |
| 12 | Özet, Tablo 9 (PDF s. 20) | artık Spearman 0,944 / 0,912 / 0,893 | 1971, 1973, 1975 | aynı | tutuyor |
| 13 | Giriş (`01_introduction.tex:33`), IV-I (`04_experiments.tex:599`) | artık farkı −0,021 [−0,035; −0,011]; ham fark −0,251 | 2791, 2798 | −0.0210; [−0.0352; −0.0108]; ham sigma farki −0.251 | tutuyor |
| 14 | Giriş (`01_introduction.tex:44`), Tablo 11 (PDF s. 23) | ε = 16/255'te ρ = +0,150 [0,146; 0,154] | 2849 | aynı | tutuyor |
| 15 | Giriş (`01_introduction.tex:29`), IV-H (`04_experiments.tex:512`) | her-ikisi-doğru ρ = +0,188 [0,166; 0,211]; q = 0,577 | 2911, 2919 | aynı | tutuyor |
| 16 | Giriş (`01_introduction.tex:44`), IV-I (`04_experiments.tex:611`) | XCiT paneli ρ_T = +0,213 [0,173; 0,255]; ResNet hücreleri +0,097, +0,095 | 2690, 2703, 2704 | aynı | tutuyor |
| 17 | IV-B (`04_experiments.tex:71`), Tablo 2 (PDF s. 13) | r_RV = +0,115 (0,010); potansiyel payı 0,541 | 1706, 1708 | aynı | tutuyor |
| 18 | Giriş (`01_introduction.tex:40`), IV-J (`04_experiments.tex:671`) | p en küçük 0,989; artık en çok 0,41 puan | 1161, 1157 | 0.989014; 0.41 | tutuyor |
| 19 | Giriş (`01_introduction.tex:40`), IV-J (`04_experiments.tex:674`) | h ölçeğinde en büyük \|g\| = 0,0044 | 1764 | aynı | tutuyor |
| 20 | IV-A (`04_experiments.tex:54`), Tablo 1 (PDF s. 12) | AA 37,93 ± 0,14 / 29,14 ± 0,40 | 16, 17 | aynı | tutuyor |
| 21 | IV-C (`04_experiments.tex:144`), Tablo 4 | logit ρ = −0,304 [−0,320; −0,289] | 1603 | aynı | tutuyor |
| 22 | IV-I (`04_experiments.tex:602`) | ω aralıkları 3,876-4,065 / 3,806-3,899; eğimler −2,096 / −0,626; ResNet doğrusuna göre −0,182 | 2871 | aynı | tutuyor |
| 23 | IV-I (`04_experiments.tex:607`) | V-scr+ farkları −11,48 ve +7,47 puan; seçilen epoklar 2 ve 31 | 2718, 2724-2725 | aynı | tutuyor |
| 24 | IV-I (`04_experiments.tex:615`) | C1 +0,014 [0,002; 0,026]; C2 +0,038 [0,026; 0,048]; etkileşim −0,024 [−0,039; −0,007] | 2742, 2744, 2745 | aynı | tutuyor |
| 25 | IV-I, IV-K (`04z_computational.tex:19`) | ikinci makine: 83 epok, 83,05 ve 81,55, eşik 88,00 | 3205, 3216-3221 | aynı | tutuyor |
| 26 | IV-J (`04_experiments.tex:685`) | üç protokol eğimi +0,796, r_P = 0,957, n = 60; özdeşlik sapması en çok 1,09, ortalama 0,13; 57/60 nokta | 1038-1039, 1073-1075 | aynı | tutuyor |
| 27 | Ek A (`07_appendix.tex:27`) | 2/255'te 77,30 / 64,10; 16/255'te 20,38 / 12,16 | 361, 364 | aynı | tutuyor |
| 28 | IV-D (`04_experiments.tex:231`) | z = −4,82 / −2,19 / −0,45; CNN SD 0,102 | 3114-3117 | aynı | tutuyor |
| 29 | IV-D (`04_experiments.tex:231`) | Welch-Holm p = 0,027 / 0,042 / 0,026 | 3143-3145 | 0.0266 / 0.0415 / 0.0263 | tutuyor |
| 30 | V-D (`05_discussion.tex:74`) | AA w ile q 0,866, H3 +0,045 | 3008-3009 | aynı | tutuyor |

Ayrıca denetlediklerim (tutuyor): Tablo 5'in dokuz koşu satırı ve dört hücre ortalaması (föy 1496-1513); Tablo 2'nin üç ayarı ve S4 çiftleri (föy 1703-1720, 1575-1578); Tablo 3'ün σ ve ρ değerleri (föy 1745-1751); Tablo 1'in koşullu sütunları ve McNemar sınırları (föy 28-29, 43-45); saldırı tarafının G_PGD, G_best ve TGR farkları (föy 1620-1629, 1648-1655); hiyerarşik bootstrap aralıkları ve karar karşılaştırması (föy 2088-2114); S10-3 ve aile içi kısıtlı permutasyon (föy 2131-2133, 2171-2176); blok D'nin maskeleme farkları ve 28 modelli gradyan korelasyonları (föy 2763-2776); ölçek ailesi ve h ölçeği (föy 2953-2967); Hodge dolaşımı ve serbest eğim (föy 3054-3057); temiz doğruluk doğrusu artıkları (föy 3081-3093); üç bileşenli aralık (föy 3128-3130); havuz eğimleri (föy 1006-1007); standart eğitimli hedeflerde p (föy 868-871); manipülasyon denetimi farkları (föy 1472).

**Sonuç: izlediğim 30 tablo satırında ve 15 ek kümede tek bir sayı uyuşmazlığı bulmadım.** Kanıtın taşımadığı bir iddia da bulmadım; sorun iddianın koşullandırılmasında ve çerçevelenmesinde (Z1-Z3).

### 2.2 Aşırı ya da eksik söylenenler

**A1 — minor — Özetteki aralık tanımı, gövdedeki iki tür aralığı gizliyor.** Yer: `main.tex:137` ("brackets: 90% intervals over runs, conditional on images and panel"), Tablo 10 dipnotu (PDF s. 21). Kanıt: Özetteki köşeli parantezler gerçekten koşu aralıkları; ancak blok A-G ve ImageNetV2 aralıkları görüntü bootstrap'idir ve Tablo 10'un dipnotu bunların karşılaştırılamayacağını söylüyor. Öneri: Özette "blok A-G ve ImageNetV2 aralıkları görüntü örneklemesini kapsar" diye kısa bir not ekleyin ya da dipnota yönlendirin.

**A2 — minor — Standart eğitimli hedeflerde iki farklı modelin değeri tek cümlede birleştirilmiş.** Yer: `04_experiments.tex:671`. Kanıt: "where p falls to 0.877 and the p = 1 form misses by up to 1.58 points on the clean ViT-Tiny target" — p = 0,877 standart WRN-28-10 hedefine, 1,58 puan temiz ViT-Tiny hedefine ait (föy 869, 868). Öneri: İki değeri ayrı cümlelere bölün.

**A3 — minor — Köprü karşılaştırmasında yalnız σ'nun Welch aralığı verilmiş.** Yer: `04_experiments.tex:241`. Kanıt: σ için Welch %90 [−0,120; +0,119] yazılmış; ρ'nun Welch aralığı [−0,114; +0,072] (föy 1562) yazılmamış. Öneri: İkisini birlikte verin.

**A4 — minor — Ön kayıt bölümündeki iki öz test sayısının kaynak yorumu yok.** Yer: `03_methodology.tex:308`. Kanıt: "an equivalent ρ_T and a negative σ_T contrast (−0.029) for A, and for G a residual difference of −0.029 ([−0.045, −0.016]) over the nine models then available". A değeri föy 2891'de, G değeri `ON_KAYIT_EK_CURUTME_2026-11-08.md` satır 127 ve 174'te; paragrafın üstünde `% FOY` yorumu yok. Makalenin kendi kuralı (`04_experiments.tex:15`: "Foyde olmayan sayi metne girmez") bu iki sayı için ihlal ediliyor. İki değerin de −0,029 olması okuyucuda kopya hatası izlenimi bırakabilir. Öneri: Kaynak yorumunu ekleyin ve "farklı nicelikler, aynı sayı" diye bir dipnot düşün.

**A5 — minor — "AutoAttack kuralı hiçbir modeli işaretlemedi" cümlesi V-scr hücresini kapsıyormuş gibi okunuyor.** Yer: `04_experiments.tex:339, 618`, Tablo 5 (PDF s. 17). Kanıt: V-scr hücresi B6 kapsamı dışında (föy 1517); Tablo 5'te "–". Öneri: "on iki modelden hiçbiri; V-scr hücresi B6 kapsamı dışında" diye netleştirin.

**A6 — minor — Kayıtlı ama üretilmemiş analizler yalnız ön kayıt bölümünde.** Yer: `03_methodology.tex:314`. Kanıt: "Several analyses of the first two registrations were not produced, among them the Hodge analysis of CIFAR-100, part of the ImageNetV2 and gradient analyses, and the both-correct Mantel test." Kısıtlar bölümünde bu liste yok. Öneri: Kısıtlar bölümüne bir cümleyle taşıyın.

**A7 — minor — Sonuç bölümü, girişin "katkı 3" cümlesini tekrarlıyor ama blok G'nin eğim koşulunu taşımıyor.** Yer: `06_conclusion.tex:12` ("a registered analysis that adjusts for vulnerability finds the dissimilarity largely explained by the robustness level, with a small remainder that differs from zero"), `01_introduction.tex:34`. Kanıt: İkisi de "kayıtlı analiz" diyor; ikisi de ortak eğim varsayımını söylemiyor. Öneri: Z3'teki nitelemeyi buralara da ekleyin.

**A8 — minor — Girişteki "katkı 2" paragrafı, her-ikisi-doğru bulgusunu "aynı şey olur" diye özetliyor.** Yer: `01_introduction.tex:29` ("The same happens on CIFAR-10 when, in an exploratory re-scoring, only images that both models classify correctly are kept: the share falls to 0.577 and ρ rises to +0.188"). Kanıt: Bu, kayıtlı denkliğin çürütülmesidir; "aynı şey" ifadesi okuyucuyu CIFAR-100 replikasyonuyla aynı statüde olduğunu düşünmeye itebilir. Öneri: "keşifsel ve kayıt dışı; kayıtlı denklik bu okumada da çürütülür" diye yazın.

## 3. Uzunluk

### 3.1 Hedef

**Önerim: 20 sayfa** (ana metin ~14, ek ~1,5, kaynakça ~2,5, ön bilgi ~1). Gerekçe: IEEE Access'te tipik makale 8-14 sayfa; bu makalenin dört kayıtlı blok, üç veri kümesi ve iki ek içermesi 20 sayfayı haklı çıkarır, 32 sayfayı değil. 20 sayfanın altına inmek kayıtlı sınamaların tablolarını (4, 6, 10, 11) ve kısıtlar bölümünü bozar. Kesilecek içeriğin çoğu ya tekrar ya da ek malzemeye taşınabilir nitelikte.

### 3.2 Kesilebilecekler

| # | Yer (dosya:satır) | İçerik | Yaklaşık sözcük | Sayfa kazancı | Bilimsel bedel |
|---|---|---|---|---|---|
| 1 | `03_methodology.tex:302-314` + Şekil 6 (`03:319-324`) | Ön kayıt süreç anlatısı | 906 + 76 | ~0,9 | Denetim izi ana metinden çıkar; kayıt belgeleri açık depoda. 200 sözcüklük özet + Şekil 6 bırakılmalı. |
| 2 | `07_appendix.tex:128-187` (Ek D, Tablo 14-15) | Keşifsel yeniden analizler | 492 | ~0,7 | Tablo 15, IV-D'deki tek cümleyi tekrarlıyor; Tablo 14'ün basit etkileri IV-D'de var. Ek malzemeye taşınabilir. |
| 3 | `07_appendix.tex:23-96` (Ek A, Tablo 12-13, Şekil 18-19) | Gradyan, dikkat, öznitelik kayması | 435 + tablolar | ~1,4 | Girişteki "üç davranışsal okuma tutmuyor" iddiasının kanıtı ana metinden çıkar; 120 sözcüklük özet + ek malzeme. |
| 4 | `07_appendix.tex:98-111` (Ek B) | Kontrol noktası seçimi, varyans kaynakları | 283 | ~0,3 | Varyans tartışması kısalır; 120 sözcüğe indirilebilir. |
| 5 | `07_appendix.tex:113-126` (Ek C) | CIFAR-100 ve L2 kayıtlı öngörüleri | 281 | ~0,3 | Başarısız öngörü raporu kısalır; dürüstlük değeri yüksek, 120 sözcüğe indirilebilir. |
| 6 | `04_experiments.tex:521-526` (Şekil 12) | Kayıtlı kestirimler iki ölçekte | 61 + şekil | ~0,4 | Tablo 4 ve 6'nın logit satırlarının tekrarı; bilgi kaybı yok. |
| 7 | `04_experiments.tex:653-658` (Şekil 14) | Bütçe ve kontrol noktası duyarlılığı | 67 + şekil | ~0,5 | Tablo 11'in tekrarı; bilgi kaybı yok. |
| 8 | `03_methodology.tex:280-285` (Şekil 5) | Kayıtlı sınamalar haritası | 73 + şekil | ~0,6 | Kayıt belgelerinin kopyası; ek malzemeye taşınabilir. |
| 9 | `04_experiments.tex:108-131` (Tablo 3) | Sekiz modelli havuz, kayıt öncesi masa analizi | 185 + tablo | ~0,5 | "Sınama değil" diye yazılmış; ek malzemeye taşınabilir. |
| 10 | `04_experiments.tex:692-697, 712-717` (Şekil 15 ve 17) | Protokol ayarı ve temiz farkı | 139 + 2 şekil | ~0,8 | IV-J'nin ana mesajı Şekil 16'da; ikisi ek malzemeye taşınabilir. |
| 11 | `01_introduction.tex:19, 29, 34, 40, 45` | Katkı ve sınır paragrafları | 997 → ~500 | ~0,4 | Giriş yarıya iner; sayılar gövdede zaten var. |
| 12 | `05_discussion.tex:19-26` (V-A) | Ölçümlerin gösterdiği | 769 → ~450 | ~0,3 | IV-C, IV-D, IV-H ve IV-I'nin tekrarı. |
| 13 | `04_experiments.tex:503-517` (IV-H) | Ölçek, protokol, panel, veri kümesi bağımlılığı | 660 → ~450 | ~0,2 | Her-ikisi-doğru analizi sıkışır. |
| 14 | `04_experiments.tex:602, 607` | Blok G keşifsel okumaları, V-scr+ öyküsü | 514 → ~350 | ~0,2 | V-scr+ anlatısı kısalır. |
| 15 | `02_related_work.tex:39, 47, 55` | Uzun ilgili çalışma paragrafları | 680 → ~450 | ~0,2 | Literatür taraması sıkışır. |

Toplam: ~2.900 sözcük (gövdenin yaklaşık %17'si) ve ~6 sayfa şekil/tablo. Ek malzemeye taşınanlarla birlikte 32 sayfadan ~20-21 sayfaya inilir.

### 3.3 Kesilmemesi gerekenler

1. Önerme 1 ve 2 ile ayrıştırmanın tanımı (`03_methodology.tex:132-180, 223-240`): makalenin çekirdeği.
2. Kayıtlı sınamaların tabloları: Tablo 4 (`04:164-193`), Tablo 5 (`04:251-279`), Tablo 6 (`04:283-315`), Tablo 10 (`04:540-585`), Tablo 11 (`04:624-649`). Bunlar olmadan "ön kayıtlı" iddiası boş kalır.
3. Blok G (`04:599-602`) ve Şekil 13 (`04:590-595`): başlığı sınırlayan sonuç; çıkarılması cherry-picking olur.
4. Protokol katmanı (`04:663-717`): en aktarılabilir katkı.
5. Kısıtlar (`05:65-80`).
6. Sapma ve kayıt dışı analiz beyanları (`03:305-314`): en azından özet biçimde.
7. Tablo 1 ve Tablo 2: mutlak gürbüzlük ve çiftin ayrışması.
8. Şekil 8 (`04:206-211`): blok yapısının tek görsel kanıtı.

## 4. Şekiller ve tablolar

Beş şekli tam çözünürlükte inceledim (basılı numaralarla Şekil 1, 5, 8, 13 ve 17); kalan 14 şekli PDF metin çıkarımından ve altyazılardan değerlendirdim. Okunmayan ya da yanıltıcı öğe bakımından major bulgu yok: incelediğim beş şekil baskı boyutunda okunaklı.

**F1 — minor — Şekil 1 ikinci ek hücrelerini göstermiyor.** Yer: Şekil 1 (PDF s. 5), `03_methodology.tex:36-41`. Kanıt: Panel (a) yalnız V-scr, V-IN, R224-scr, R224-IN ve R32'yi gösteriyor; panel (c) "C10 20" diyor. Oysa son matris 28 modeldir ve V-scr+, V-IN21k, R224-SWSL hücreleri (altı koşu) makalenin en sonuçlu bloğunu (G) üretiyor (`04_experiments.tex:536-621`). Panel (d) "8 Nov" satırında A, B, C1, C2, D, G'yi sayıyor, yani şeklin kendi içinde tutarsızlık var. Öneri: Altı koşuyu (a)'ya ekleyin ya da altyazıya "Ekim kaydındaki tasarım; ikinci ek hücreleri Şekil 13'te" notu düşün.

**F2 — minor — Şekil 5'in ortak ekseni negatif satırlarda okunmuyor.** Yer: Şekil 5 (PDF s. 10), `03_methodology.tex:280-285`. Kanıt: Üstteki eksen 0; 0,4; 0,8. H1 (≤ −0,2), H2 (≥ 0,1), G (≤ −0,15), B8 (≤ −0,1) satırlarında elmas ve çizgiler bu etiketlerle karşılaştırılamıyor; okuyucu konumu yalnız metin sütunundan okuyabiliyor. Öneri: Satır başına kendi ölçeğini yazın ya da ekseni kaldırıp yalnız metin sütununu bırakın.

**F3 — minor — Şekil 17'nin sol panelinde "identity prediction" işaretleri yatay çizgi; hata çubuğu sanılabilir.** Yer: Şekil 17 (PDF s. 25), `04_experiments.tex:712-717`. Kanıt: Her noktaya eklenen kısa yatay çizgi lejantta "identity prediction at p = 1" olarak tanımlı; yatay çizgi görsel dilde belirsizlik aralığı demektir. Veride öngörü ile ölçülen yayılım arasındaki fark en çok 1,09 puan olduğundan çizgi noktayla neredeyse çakışıyor (kendi hesabım: `paper/figures_v3/fig15_spread_clean_gap.kanit.json` içindeki `yayilim_uc` ve `ozdeslik_ongorusu_mutlak` alanlarından 60 nokta için |fark|; en büyük 1,09, ortalama 0,139). Not: makalenin "ortalama 0,13" değeri farklı bir niceliktir (özdeşlik öngörüsü ile ölçülen ham−tc farkı arasındaki sapma, föy 1073) ve benim hesabımla çelişmez. Öneri: Dikey çizgi ya da ayrı bir işaret kullanın.

**F4 — minor — Şekil 17'nin sağ panelinde beş nokta tam sıfırda; altyazı bunu açıklamıyor.** Yer: Şekil 17 (PDF s. 25). Kanıt: `bas_kaynak_eksi_bc_asimetri` alanı |y| < 0,01 olan beş noktanın hepsi "CIFAR-10 Linf / standart egitimli modeller" grubunda (kendi hesabım, aynı dosya). Altyazı yalnız "no line is fitted, as pairs share models" diyor. Öneri: "Standart eğitimli kaynaklarda başarılı-kaynak ve her-ikisi-doğru protokolleri neredeyse çakışır" cümlesini ekleyin.

**F5 — minor — Şekil 13'ün altyazısı "ink edge" kodlamasını açıklamıyor.** Yer: Şekil 13 (PDF s. 21), `04_experiments.tex:590-595`. Kanıt: Şeklin içindeki lejantta "ink edge: larger pre-training" var, altyazıda yok; ayrıca 15 noktanın yalnız yaklaşık 10'u etiketli (V-IN iki kez, V-scr+ iki kez yazılmış, bazı tohumlar etiketsiz). Öneri: Kodlamayı altyazıya taşıyın; tohumları ayırt etmek için numara ekleyin.

**F6 — minor — Şekil 7'nin altyazısı q tabanı ile payda kuralını karıştırıyor.** Yer: Şekil 7 (PDF s. 14), `04_experiments.tex:197-202`. Kanıt: "below the registered floor q is not set" — K-a'nın q tabanı 0,5'tir (çürütme ölçütü), "not set" durumu ise payda kuralından gelir (G_s ≤ δ). ImageNetV2'deki üçüncü çiftte payda kuralı tetikleniyor (G = 0,0999; föy 1945). Öneri: "payda kuralı tetiklendiğinde q hesaplanmaz" diye yazın.

**F7 — minor — Dosya adları ile basılı şekil numaraları tutmuyor.** Yer: `paper/figures_v3/`. Kanıt: `fig13_protocol_settings.pdf` basılı Şekil 15, `fig14_protocol_sets.pdf` Şekil 16, `fig15_spread_clean_gap.pdf` Şekil 17, `fig16_epsilon_sweep.pdf` Şekil 18, `fig17_feature_degradation.pdf` Şekil 19. Hakem kaynak dosyaları isterse eşleme yapması zorlaşır. Öneri: Dosyaları yeniden adlandırın ya da `main.tex` içine bir eşleme yorumu ekleyin.

**F8 — minor — Yinelenen bilgi çiftleri.** Yer: Tablo 6 ↔ Şekil 9; Tablo 7 ↔ Şekil 10; Tablo 11 ↔ Şekil 14; Tablo 4 ↔ Şekil 7; Tablo 9 ↔ Şekil 11; Tablo 4 ve 6'nın logit satırları ↔ Şekil 12. Kanıt: Şekil 12 ve 14 tümüyle, Şekil 9 ve 10 kısmen tabloların tekrarı. Öneri: Şekil 12 ve 14'ü çıkarın (bkz. Soru 3, madde 6-7); Şekil 9 ve 10'u koruyun çünkü koşu düzeyindeki dağılımı gösteriyorlar.

**F9 — minor (güçlü yan) — Tablo 10'un aralık dipnotu doğru ve gerekli.** Yer: Tablo 10 (PDF s. 21). Kanıt: "Two kinds of interval that cannot be compared with each other. A to G: image bootstrap (B = 2,000), which carries no run-to-run variation; B1-09 and B1-18: t intervals over runs." Öneri: Korunmalı.

**F10 — minor (güçlü yan) — Tablo 2'deki "–" kullanımı altyazıda açıklanmış.** Yer: Tablo 2 (PDF s. 13). Kanıt: "the potential share, their ratio, is undefined (–) when the log ratio is near zero"; föyde aynı satırlar için 0,037 ve 1,896 değerleri var (föy 1577-1578) ama makale "–" ile geçiyor. Tutarlı.

**F11 — minor — Şekil 8'de tek tek model adları yok.** Yer: Şekil 8 (PDF s. 15), `04_experiments.tex:206-211`. Kanıt: Yalnız grup etiketleri (V-scr, V-IN, R224-scr, R224-IN, R32, panel, secondary) var; altyazı "Edge strips color the model family" diyor. Blok yapısı için yeterli, tek tek hücre değerleri için yetersiz. Öneri: Değişiklik gerekmez; gerekirse ek malzemede tam matris verilebilir.

## 5. Kaynakça

### 5.1 Doğrulananlar

**K1 — minor (olumlu) — Dört kaynak web'de doğrulandı.** Kanıt: [34] Awad, Akrm, Gomaa, "Defense That Attacks: How Robust Models Become Better Attackers", arXiv:2512.02830 (2 Aralık 2025, v3 12 Aralık 2025); özeti "a diverse zoo of 36 models, including CNNs and ViTs" diyor — makalenin başlık, yıl, numara ve "36 model" ifadeleri doğru. [30] Ali vd., "Adversarial Robustness of Vision Transformers Versus Convolutional Neural Networks", IEEE Access, cilt 12 — yazar sırası ve cilt doğru. [76] Chen ve Lee, "Data filtering for efficient adversarial training", Pattern Recognition 151, 110394, 2024 — doğru. [65] Engstrom vd.'nin RobustBench kütüphanesi ve [12] RobustBench makalesi bilinen kaynaklar.

### 5.2 Gövdedeki atıfların içerikle uyumu

Bildiğim kaynaklar için atıf yeri ile kaynağın söylediği şey uyuşuyor. Örnekler: [15] Caussinus'un yarı-simetri modeli `02_related_work.tex:47`'de doğru özetlenmiş; [16] Demontis vd.'nin üç terimi (hedef zafiyeti, gradyan hizalanması, vekil karmaşıklığı) `02_related_work.tex:35`'te doğru verilmiş ve makale üçüncü terimin kendi ayrıştırmasında nereye gittiğini Önerme 1(d) ile açıkça söylüyor; [40] Jiang vd. HodgeRank, [41] Balduzzi vd., [42]-[43] Mantel ve Smouse, [55] TRADES'in "natural-plus-boundary" ayrışması, [46] AutoAttack, [57]-[58] ve [62]-[63] timm ağırlıkları, [13] ImageNetV2 yerinde.

### 5.3 Eksik kalan yöntemsel kaynaklar

Aşağıdakiler için başlık ve yıl konusunda eminim; makale bunları kullanıyor ama atıf yapmıyor.

1. Holm, S. (1979). "A simple sequentially rejective multiple test procedure." Scandinavian Journal of Statistics, 6(2), 65-70. — Holm düzeltmesi makalenin birincil karar kuralı (`03_methodology.tex:275`), kaynak yok.
2. Schuirmann, D. J. (1987). "A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability." Journal of Pharmacokinetics and Biopharmaceutics, 15(6), 657-680; ya da Lakens, D. (2017). "Equivalence tests: A practical primer for t tests, correlations, and meta-analyses." Social Psychological and Personality Science, 8(4), 355-362. — K-b ve H3'ün dayandığı TOST ve eşdeğerlik sınırı için.
3. McNemar, Q. (1947). "Note on the sampling error of the difference between correlated proportions or percentages." Psychometrika, 12(2), 153-157. — `04_experiments.tex:54`'teki McNemar testi için.
4. Efron, B. ve Tibshirani, R. J. (1993). An Introduction to the Bootstrap. Chapman & Hall. — Bootstrap aralıkları için.
5. Hoyer, P. O. (2004). "Non-negative matrix factorization with sparseness constraints." Journal of Machine Learning Research, 5, 1457-1469. — Hoyer seyrekliği için; [79] yalnız ölçütlerin karşılaştırıldığı makale.
6. Bradley, R. A. ve Terry, M. E. (1952). "Rank analysis of incomplete block designs. I. The method of paired comparisons." Biometrika, 39(3/4), 324-345. — Potansiyel farkı modelinin klasik kaynağı; `02_related_work.tex:47` HodgeRank ile başlıyor, Bradley-Terry ile başlamıyor.

### 5.4 Eksik kalan güncel ve ilgili çalışmalar

1. Yin, D., Radev, D., Li, N., Narang, S. ve Spink, A. (2019). "A Fourier perspective on model robustness in computer vision." NeurIPS 2019. — [7]'deki frekans tartışmasının doğal tamamlayıcısı; makale frekans tercihlerini yalnız [7] ve [9] üzerinden tartışıyor.
2. Bai, Y., Mei, J., Yuille, A. L. ve Xie, C. (2022). "How robust are modern neural networks? A case study on the robustness of image classification models." ECCV 2022. — [6]'nın genişletilmiş izi; aynı grubun daha geniş model kümesiyle yaptığı karşılaştırma.
3. Aldahdooh, A., Hamidouche, W. ve Déforges, O. (2021). "Adversarial robustness of visual transformers." arXiv (numara doğrulanmalı). — ViT gürbüzlüğü karşılaştırmalarının erken bir örneği.

### 5.5 Gereksiz atıf

Bulmadım. [56] (timm) yalnız bir kez, model tanımında kullanılıyor (`03_methodology.tex:57`) ve yerinde. [18] öz-atıf, örtüşmesi beyan edilmiş. [55] TRADES tek cümleyle, yerinde.

### 5.6 Küçük riskler

**K2 — minor — [50] atıf anahtarı ile bib yılı tutmuyor.** Yer: `02_related_work.tex:55` (anahtar `zhao2025revisiting`), `references.bib` (yıl 2026, TPAMI 48(1), 765-780). Kanıt: Anahtar adı okura görünmez; bib kaydı doğruysa sorun yok. [50]'nin "her modelin doğru sınıflandırdığı örnekler" havuzunu kullandığı iddiası doğrulanmalı.

## 6. Yazım

**W1 — minor — Aynı koşul cümlesi beş kez tekrarlanıyor.** Yer: `main.tex:137`, `01_introduction.tex:45`, `04_experiments.tex:517`, `05_discussion.tex:19`, `06_conclusion.tex:14`. Kanıt: "small only under the target-correct protocol, on the log scale, against a CNN panel and on CIFAR-10 at ε = 8/255 and, in an exploratory reading, at 4/255" cümlesi ya da yakın biçimi beş yerde. Yaklaşık 150 sözcük. Öneri: Bir kez tam, sonra "yukarıdaki koşullarda" diye kısaltın.

**W2 — minor — "Robust" sıfatı aşırı yüklenmiş.** Yer: `main.tex:137` ("seven robust ResNet-family CNNs"), `03_methodology.tex:195`, Tablo 1 ("robust accuracy"). Kanıt: Aynı sıfat hem "çekişmeli eğitimli" hem "gürbüzlüğü ölçülmüş" anlamında kullanılıyor; okuyucu panel üyelerinin neye göre "robust" olduğunu arıyor. Öneri: Panel üyeleri için "adversarially trained CNNs" deyin.

**W3 — minor — "Keşifsel" işaretlemesi bilgi taşımıyor.** Yer: `04_experiments.tex:158, 231, 241, 244, 447, 454, 509, 512, 515, 517, 602, 611, 615, 621, 685, 688`; `05_discussion.tex:19, 74, 80`. Kanıt: Yirmiden fazla yerde "exploratory"; okuyucu için ayrım, işaretlemenin kendisinden değil, karar kuralına girip girmemesinden geliyor. Öneri: Tablolarda "kayıtlı / kayıt dışı" sütunu yeterli; metinde "keşifsel" sözcüğünü yalnız ilk geçtiği yerde açıklayın.

**W4 — minor — Kısaltma yoğunluğu yüksek.** Yer: `03_methodology.tex:120, 275`, Şekil 5, Tablo 10. Kanıt: B1-09, B1-18, S1-S10, O1, H10k, V-scr+, V-IN21k, R224-SWSL, Ā^σ_IN, A^σ_scr,Liu — yirmiden fazla kısaltma; S1-S10 ve O1'in tanımları dağınık. Öneri: Kısaltma sözlüğünü bir tabloya alın ya da S1-S10'u "ikincil analizler" başlığı altında toplayın.

**W5 — minor — Kalıp ifadeler makine yazımı izlenimi veriyor.** Yer: `01_introduction.tex:29, 34` (198 ve 219 sözcüklük paragraflar), `04_experiments.tex:599-621`. Kanıt: Her cümlenin sayıyla başlaması ("a share of 0.936 ...", "the ViT's directional term ρ = +0.012 ..."), "which does not imply", "in an exploratory reading", "in the cell means" gibi kalıpların sık tekrarı. Öneri: Girişteki katkı paragraflarını yarıya indirin; sayıları gövdeye bırakın.

**W6 — minor — Ton tutarsızlığı.** Yer: `03_methodology.tex:302-314` ("The main registration", "the first addendum") ile gövdenin "we" dili. Kanıt: Süreç anlatısı üçüncü tekil şahısla, sonuçlar "we" ile yazılmış. Öneri: Süreç anlatısını da "we registered ..." biçimine çekin.

**W7 — minor — "Leakage ablation" terimi ilk kez kısıtlar bölümünde geçiyor.** Yer: `05_discussion.tex:80`. Kanıt: "Our leakage ablation, finally, answers a weaker question than the one posed, since split identity and leakage are not separable in its design." Okuyucu hangi ablasyondan söz edildiğini bulmak için geri dönmek zorunda; `03_methodology.tex:88` sızıntılı eski kontrol noktalarından söz ediyor ama ablasyonu tanımlamıyor. Öneri: İlk geçtiği yerde bir cümleyle tanımlayın.

**W8 — minor — Başlık uzun.** Yer: `main.tex:74-76`. Kanıt: 18 sözcük, üç satır. Öneri: "Less a Weak Source than a Different One: Decomposing CNN-ViT Adversarial Transfer" gibi daha kısa bir alt başlık.

**W9 — minor — Boşluk işaretleri üç farklı anlam taşıyor.** Yer: Tablo 2 ("–": tanımsız), Tablo 5 ("–": kapsam dışı), Şekil 7 ("not set": payda kuralı). Öneri: Tek bir dipnotta üç anlamı toplayın.

## 7. Diğer hatalar, tutarsızlıklar ve riskler

**R1 — minor — Ön kayıt bölümündeki iki öz test sayısı izlenemiyor.** Yer: `03_methodology.tex:308`. Kanıt: Bkz. A4. A değeri föy 2891'de, G değeri `ON_KAYIT_EK_CURUTME_2026-11-08.md` satır 127 ve 174'te.

**R2 — minor — Standart eğitimli hedeflerde iki değer aynı modele atfedilmiş gibi.** Yer: `04_experiments.tex:671`. Kanıt: Bkz. A2.

**R3 — minor — Köprü karşılaştırmasında ρ'nun Welch aralığı eksik.** Yer: `04_experiments.tex:241`. Kanıt: Bkz. A3.

**R4 — minor — Öne çıkanlar dosyası, makalenin kendi kanıt disipliniyle çelişiyor.** Yer: `paper/submission/highlights.txt` madde 5; `07_appendix.tex:111`. Kanıt: Highlight 5, protokol yayılımını (15,01 ± 0,84) koşu SD'leriyle (0,23-1,27) yan yana koyuyor; Ek B ise "The ratio of protocol to run dispersion is not used as evidence, since with two degrees of freedom its χ² interval is very wide" diyor. Öneri: Highlight 5'i "iki ayrı ölçek, karşılaştırılmaz" diye düzeltin ya da son cümleyi çıkarın.

**R5 — minor — Lisans bilgisi yalnız beyan dosyasında.** Yer: `declarations.txt` madde 2 (MIT / CC BY 4.0), `main.tex:168-172` (Veri ve Kod bölümü). Kanıt: Makale lisanstan söz etmiyor. Öneri: Veri ve Kod bölümüne bir cümle ekleyin.

**R6 — minor — Depo adresi doğrulanamadı.** Yer: `main.tex:168-172`. Kanıt: `https://github.com/cagrisahin58/cnn-vit-robustness-protocols` adresine erişemedim. Ayrıca ikinci ek ve 7 Kasım keşifsel analizleri deponun dışında; makale bunu söylüyor ("not part of that release") ama "reproduced without retraining" cümlesinin kapsamı yalnız ilk iki aşama için geçerli. Öneri: Gönderim öncesi depo erişimini sınayın.

**R7 — minor — Sürüm bilgileri doğrulanmalı.** Yer: `04z_computational.tex:15, 19`. Kanıt: "PyTorch 2.14.1, torchvision 0.29.1, timm 1.0.30" ikinci makinedeki tekrar için; sapma kaydı "PyTorch 2.14.1+cu130" diyor. Tutarlı, ama sürümlerin varlığı doğrulanmadı.

**R8 — minor — Süre sınırı aşımının ayrıntısı gövdede yok.** Yer: `04z_computational.tex:19`, `04_experiments.tex:607`. Kanıt: Sapma kaydına göre V_IN21k_s2501 süre sınırını aştı ve sınır kesin uygulansaydı ~37. epokta kesilecekti; seçilen epok 22 olduğu için sonuç değişmiyor (S3). Makale "three runs exceeded their limits" diye özetliyor. Öneri: Kısıtlar bölümüne bir cümle ekleyin.

**R9 — minor — Maskeleme kuralının kapsamı.** Yer: `04_experiments.tex:339, 618`. Kanıt: Bkz. A5. V-scr hücresi B6 kapsamı dışında (föy 1517); panel üyeleri hiç denetlenmemiş (makale bunu yazıyor).

**R10 — minor — K-b'nin çürütme ölçütü veri görüldükten sonra genişletildi.** Yer: `03_methodology.tex:305`. Kanıt: "The refutation criterion of K-b was widened to both signs, which makes refutation easier, although the CIFAR-100 refutation also follows from the original one-sided rule." Kayıt belgesi bu değişikliği "desteği zorlaştıran yön" olarak not ediyor (`ON_KAYIT_2026-10-29.md` §8 madde 8-9). Öneri: K-b'nin iki veri kümesindeki zıt sonuçlarını sonuç bölümünde birlikte yorumlayın (şu an Tablo 4'te yan yana, sonuçta ayrı cümlelerde).

**R11 — minor — Kayıtlı ama üretilmemiş analizler.** Yer: `03_methodology.tex:314`. Kanıt: Bkz. A6.

**R12 — minor — V-scr hücresinin standart eğitimli temiz doğruluğu H1'in karıştırıcısını açıklıyor.** Yer: Tablo 1 (PDF s. 12), `04_experiments.tex:245`. Kanıt: ViT-Tiny standart eğitimde %80,09 temiz doğrulukta kalıyor (224 piksele yükseltilmiş CIFAR-10). Makale bunu "the scratch-trained ViT has both the lowest clean accuracy and the highest vulnerability" diye yazıyor. Öneri: Bu gözlemi girişe taşıyın; okuyucu H1'in neden dar okunması gerektiğini baştan görsün.

**R13 — minor — Risk: hakem süresi.** Yer: tüm makale. Kanıt: 32 sayfa, 19 şekil, 15 tablo. Öneri: Kısaltma, kabul olasılığını artıracak en ucuz adım.

**R14 — minor — "Gürbüzlük düzeyiyle açıklanıyor" ifadesinin iki okuması var.** Yer: `04_experiments.tex:599-602`, `05_discussion.tex:19`, `06_conclusion.tex:12`. Kanıt: (i) σ, ω'nun bir parçasını tanımı gereği içeriyor (mekanik kısım), (ii) ω ile σ arasındaki ilişki aile içinde farklı eğimlerle gidiyor (istatistiksel kısım). Makale (i)'i "Part of the slope is also arithmetic" diye yazıyor, (ii)'yi keşifsel olarak veriyor. Öneri: İkisini ayıran bir cümle, hükmün yanında dursun.

## Emin olmadıklarım

1. RobustBench'un `Gowal2020Uncovering_28_10_extra` için raporladığı AutoAttack değeri: makale ve föy 62,76 diyor (föy 19); hafızamda 62,80 var. Doğrulanmalı.
2. [30] Ali vd.'nin sayfa numaraları (105281-105293) ve yedinci yazarı (S. Akram) doğrulanmadı; web araması cilt 12'yi ve ilk altı yazarı doğruladı.
3. [50] Zhao vd.'nin cilt, sayı ve sayfa bilgisi (TPAMI 48(1), 765-780, 2026) ve "her modelin doğru sınıflandırdığı örnekler" protokolüyle ilişkisi doğrulanmadı.
4. [34] Awad vd.'nin "evaluated on ImageNet" ve "in all four directions" ifadeleri doğrulanmadı; yalnız başlık, yıl, arXiv numarası ve 36 modelli zoo doğrulandı.
5. Depo adresinin erişilebilirliği doğrulanmadı (ağ erişimi kısıtlı).
6. IEEE Access'in üretken yapay zekâ beyanı ve "highlights" gereksinimi konusundaki güncel politikası doğrulanmadı; `highlights.txt` dosyasının portalda istenip istenmediğini bilmiyorum.
7. ATEEC 2026 bildirisinin durumu bilinmiyor; [18] "submitted" olarak duruyor.
8. Şekillerin basılı boyuttaki yazı tipi boyutlarını ölçemedim. Beş şekli tam çözünürlükte inceledim (1, 5, 8, 13, 17) ve okunaklı buldum; kalan 14 şekli yalnız PDF metin çıkarımından ve altyazılardan değerlendirdim.
9. Kabuk (bash) erişimi bu oturumda verilmediği için sayı denetimini betikle yapamadım; föy satırlarını tek tek okudum. Sözcük sayımları ve Şekil 17 hesapları `.tex` ve `.kanit.json` dosyalarından kendi hesabımdır; betik çıktısı değildir.
10. `03_methodology.tex:308`'deki G öz testi değerinin (−0,029 [−0,045; −0,016]) föyde karşılığı bulunamadı; ek ön kayıtta (satır 127, 174) buldum. Föyün başka bir sürümünde olabilir mi, doğrulanmalı.
11. Madry tipi PGD-AT ile eğitilmiş ResNet-18'in tipik AutoAttack değeri (%46-50) literatür bilgisidir, doğrulanmadı; Z6'daki değerlendirme bu kıyaslamaya dayanıyor.
12. `04_experiments.tex:146`'daki hücreler arası benzerlik değerleri (−0,798; −1,135; −1,085; −0,842; −0,787) föyde izlenmedi (FOY yorumu M15.3:3022-3030'a işaret ediyor, satırları açmadım).
