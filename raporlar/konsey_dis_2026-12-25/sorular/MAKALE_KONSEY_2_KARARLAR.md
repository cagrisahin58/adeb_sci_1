# Karar listesi (tur etiketi MAKALE2)

Bu dosya, makalenin birinci aşama denetiminden sonra yapılan revizyonda verilen kararları listeler. Her karar için ne yapıldığı, metinde nerede olduğu, gerekçesi ve hangi bulgu türüne karşılık geldiği yazılıdır. Liste bilgi verir; kararların doğru olup olmadığını denetleyen okuyucu söyler. "Yazar kararı" ya da "yazar tercihi" sözü yalnız kararın kaynağını bildirir.

Kısaltmalar: 01-07 ve 04z `paper/manuscript/sections/` altındaki dosyalar (03 = `03_methodology.tex`), main = `paper/manuscript/main.tex`, föy = `results/C1_REFERANS_FOYU.md`, s. = `paper/manuscript/main.pdf` sayfası. "03:313" 03 dosyasının 313. satırıdır. Blok harfleri (A, B, C1, C2, D, G, B1-09, B1-18) 8 Kasım 2026'da dondurulan ikinci ekin bloklarıdır ve Tablo 8'de (s. 17) tanımlıdır.

## Kararlar

### T1. Uzunluk
Karar: Makale 32 sayfadan 26 sayfaya indirildi; ana metin 22. sayfada biter. Daha fazla kısaltma yapılmadı. Hiçbir şekil ek dosyaya taşınmadı ve silinmedi; şekil sayısı birleştirmeyle 19'dan 16'ya, tablo sayısı 15'ten 14'e indi. Kapak mektubuna uzunluk gerekçesi kondu.
Yer: bütün PDF; `paper/submission/cover_letter.tex` ("The manuscript is 26 pages long" ile başlayan paragraf).
Gerekçe: Yazar şekillerden vazgeçmemeyi, sayfanın metinden kazanılmasını tercih etti. Dergi 20 sayfanın altını önerir, kesin sınır koymaz ve uzun gönderimde kısaltma ya da yazılı gerekçe isteyebilir.
Karşılık gelen bulgu türü: uzunluk ve yineleme (hedef olarak 17 ile 20 sayfa arası önerilmişti).

### T2. Her-ikisi-doğru protokolünde simetrik pay
Karar: Bu protokol için iki terimli özdeşlikle bulunan 0,577 (CIFAR-10) ve 0,495 (CIFAR-100) payları metinden çıkarıldı, çünkü panel üyesinin w değeri koşullama kümesiyle değiştiğinde iki terimli özdeşlik geçerli değildir. Yerine kaynak açığını simetrik terim, yönlü terim ve panel kırılganlığı kayması olarak üçe ayıran bir hesap yapıldı. Simetrik/(simetrik + yönlü) payı 0,812 (CIFAR-10) ve 0,725 (CIFAR-100) olarak, keşifsel etiketiyle verildi. "Büyümenin çoğu yönlüdür" okuması kaldırıldı; açığın 0,389'dan 0,735'e büyümesinin 0,213'ü panel kaymasıdır. Girişte bu protokol için pay verilmez.
Yer: 04:429 (s. 16); föy M17 bölümü (3229-3273); betik `experiments/q1_kesif_uc_terimli_ayrisim.py`; sonuç `results/q1/curutme_2026-11-07/uc_terimli_ayrisim.json`. Föyün M15.1 bölümündeki eski pay satırları (2919, 2920, 2924, 2925) geçersizlik notu taşır.
Karşılık gelen bulgu türü: hesap ve yorum hatası (iç denetimde bulundu).

### T3. İkinci ekin G bloğu
Karar: −0,021 değeri "vulnerability-adjusted difference" yerine "residual difference" (artık farkı) diye adlandırıldı ve H1'in (−0,364) düzeltilmiş hâli olmadığı yazıldı. Kayıtlı hüküm ifadesi ("largely explained by the robustness level") korundu. Ortak eğime bağlılık, aile içi eğimler (−2,096 ve −0,626), yalnız ResNet doğrusuna göre −0,182 ve birlikte kestirilen aile terimi −0,043 hükmün ardından keşifsel okuma olarak verildi. Sonuç bölümündeki cümle 224 piksel girdili bütün modeller üzerindeki çözümlemeye bağlandı. Başlık değiştirilmedi; başlıktaki "Different" sözcüğünün A, B ve G bloklarıyla birlikte nasıl okunacağı Tartışma'da yazıldı.
Yer: main:138; 01:30; 04:512 ve 04:543 (s. 16-17); 05:19 ve 05:21 (s. 20-21); 06:12 (s. 22).
Gerekçe: Kayıtlı kural ve hüküm sözü sonradan değiştirilmez; başlık yazar kararıyla aynı kaldı.
Karşılık gelen bulgu türü: başlık ile kanıtın kapsamı, G hükmünün ortak eğime dayanması, −0,021'in yanlış okunabilmesi.

### T4. İkinci ekin olumsuz ve sınırlı sonuçları
Karar: A bloğunda σ_T farkı −0,034 [−0,048; −0,019] olarak negatif raporlandı ve sonucun bir aile ile öteki aile karşıtlığı olarak okunamayacağı yazıldı. B bloğu betimsel verildi: çekişmeli eğitim süre sınırında kesildi, eşleştirme koşulları tutmadı, hüküm yoktur. B'nin ikinci makinedeki 3 Aralık 2026 tekrarı kayıtlı temiz doğruluk eşiğinin (88,00) altında kaldı (83,05 ve 81,55) ve kestirim üretmedi. Sıfırdan eğitilen ViT'nin yönlü terimi ε = 16/255'te +0,150 [+0,146; +0,154] ile ±0,10 dışında, keşifsel olarak raporlandı. V-scr+ hücresi yeniden eğitilmedi.
Yer: Tablo 8 (s. 17); 04:548, 04:552, 04:562 (s. 17-19); Tablo 9 (s. 18); 03:310 (s. 10).
Karşılık gelen bulgu türü: olumsuz sonuçların görünürlüğü, eşleştirilmiş hücrenin eksikliği.

### T5. Kayıtlı çözümlemelerin sayımı
Karar: İlk iki kaydın çözümlemelerinden altısının sonuçlar görüldükten sonra hesaplandığı, sekizinin hiç hesaplanmadığı saptandı. S8-6'nın yalnız bir kısmı (yönlü artık) hesaplanmıştır, potansiyel payı yoktur; S8-4 uygulanmadı, çünkü koşulu olan işaretli model çıkmadı. Metin bunları adlarıyla iki ayrı grupta sayar, toplam sayı yazmaz. Şekil 5'in alt kartları aynı ayrımı gösterir; kart S8-6'yı anmaz.
Yer: 03:299 ve 03:313 (s. 8 ve 10); Şekil 5 (s. 9). Kayıt: `results/q1_research/ONKAYIT_SAPMALAR.md`.
Karşılık gelen bulgu türü: üretilmeyen kayıtlı çözümlemelerin envanteri.

### T6. Özet
Karar: Özet 248 sözcüktür (boşluğa göre sayım; sınır 250). Kapsamı (hedef-doğru oranlar, log ölçek, bu panel, CIFAR-10, ε = 8/255) tek cümle verir. A bloğunun negatif σ_T sonucu özette anılmaz; gövdede, Tartışma'da ve kapak mektubunda vardır. ε = 16/255 ile her-ikisi-doğru okumalarının sınırın dışına çıktığı ve logit ölçeğinde terimin güçlü negatif olduğu özette vardır.
Yer: main:138 (s. 1); 04:552; 05:21; kapak mektubu.
Gerekçe: sözcük sınırı.
Karşılık gelen bulgu türü: özetin kanıttan geniş okunması, eksik olumsuz sonuç, sözcük sınırı.

### T7. Kaynakça
Karar: 16 girdi çıktı, 14 girdi eklendi, toplam 92 girdi var ve hepsine metinde atıf yapılıyor. Aldahdooh ve ark. cümlesi dergi özetinin söylediğiyle sınırlı tutuldu, çünkü derginin tam metni açılamadı. West ve ark.'ın benzerlik ile aktarım ilişkisini son evrişim aşamasında ters yönde bulduğu, yeriyle birlikte yazıldı. Hofman ve ark. atfı özet eşleştirmesine değil ön kaydın kendisine bağlandı. Xie ve ark. 2019 (girdi çeşitliliği) eklendi. Tramèr ve ark. 2017, Ilyas ve ark. 2019 ile Paul ve Chen 2022 eklenmedi, çünkü metinde doğrudan destekledikleri bir cümle yok. Holm 1979 ve Hoyer 2004 eklenmedi, çünkü DOI ya da arXiv kimlikleri doğrulanamadı.
Yer: 01:14, 05:37 (Aldahdooh); 04:512 (West, Klause); 03:299 (Hofman); 05:60 (Xie); 02:41 (en yakın ölçüler); `paper/manuscript/references.bib`.
Karşılık gelen bulgu türü: atıf ile bağlam uyumu, eksik kaynaklar.

### T8. Süreç anlatımı
Karar: "An internal review" ve benzeri süreç sözleri metinden çıkarıldı. Geliştirme sürecine ait bilgi yalnız kayıttan önce görülen verilerin beyanında, kural değişikliklerinde ve sapma kayıtlarında kaldı. Kayıt karmaları (SHA-256 başlangıcı, a65507f) yöntem ve veri erişimi bölümlerinde duruyor.
Yer: 03:299-313 (s. 8 ve 10); 04:451 (s. 16); 07:140 (s. 24).
Karşılık gelen bulgu türü: günlük üslubu.

### T9. Şekil birleştirmeleri ve tablolar
Karar: Kestirimler ile duyarlılık şekli birleşip Şekil 11, kayıt haritası ile zaman çizelgesi birleşip Şekil 5, iki protokol şekli birleşip Şekil 13 oldu. Özet şemasından (Şekil 1) ayrışım paneli çıkarıldı, çünkü Şekil 3 aynı içeriği taşıyor. Şekil 11'de öngörülen büyüklük (gri) ile eşdeğerlik bandı (bej) ayrıldı. Şekil 6'da 0,10 sınırının q'ya değil G'ye konduğu ve Liu çiftinin q değerinin yorumlanmadığı yazıldı. Havuz tablosu Ek D'ye (Tablo 12), saldırı tarafı tablosu Ek A'ya (Tablo 11) taşındı, iki gradyan tablosu Tablo 10'da birleşti. Ek tabloları gövdede "Appendix X, Table Y" biçiminde anılır; bu yüzden bazı ek tablolarının numarası gövdede ilk anılış sırasını izlemez.
Yer: Şekil 1 (s. 4), 5 (s. 9), 6 (s. 12), 11 (s. 17), 13 (s. 20); Tablo 10 (s. 22), 11 (s. 23), 12 (s. 24); 04:70, 04:289; 07:73, 07:140.
Karşılık gelen bulgu türü: yinelenen, okunması zor ya da yanıltıcı şekiller; eklerde tanıtılmayan tablolar.

### T10. Açık depo
Karar: İkinci ekin kayıt metni, kayıtları, betikleri ve kontrol noktaları ile 7 Kasım 2026 keşifsel çözümlemeleri henüz açık depoda değildir. Makale, bildirimler ve kapak mektubu bunu yazar. Eklenmesi yazar kararını bekliyor.
Yer: main:181 (s. 24); `paper/submission/declarations.txt` 2. madde; `paper/submission/cover_letter.tex`.
Karşılık gelen bulgu türü: ana okumayı sınırlayan sonuçların okuyucu tarafından doğrulanamaması.

### T11. Değişmeyen beyanlar
Karar: ATEEC 2026 bildirisiyle ilişki paragrafı ve kaynakça kaydı ("submitted"), yapay zekâ kullanım beyanı ve yazar katkı beyanı (CRediT) değiştirilmedi.
Yer: 01:41 (s. 2); `references.bib` 472-478; main:189 (s. 24); `paper/submission/declarations.txt` 4., 8. ve 9. maddeler.
Gerekçe: Bu ifadeler yazarların kararını bekliyor.
Karşılık gelen bulgu türü: ön sürümün durumu ve kaynakça biçimi, yapay zekâ beyanı ile katkı beyanının uyumu.

### T12. Küçük düzeltmeler
Karar: Aşağıdakiler yapıldı.
- TGR'nin uyarlanmış olduğu ve yayımlanmış kazancına karşı doğrulanmadığı yazıldı (03:64, 04:289, Şekil 9 altyazısı, 05:60).
- ImageNetV2 modellerinde normalizasyonun her modelin kendi uyguladığı gibi bırakıldığı yazıldı (03:201, s. 7).
- Literatür taramasının tarihi "run in October 2026 and updated in December 2026" oldu; ifade "we did not find" düzeyinde kaldı (02:41, s. 3).
- G bloğu aralığının görüntü bootstrap'i olduğu Tartışma'da yazıldı (05:19).
- Giriş'te üç davranışsal okumanın adları kondu (01:39, s. 2).
- SVHN çiftlerinin eğitim ve saldırı tarifi yönteme iki cümleyle girdi (03:86).

### T13. Koşular arası değişkenlik
Karar: İkinci ekin A, B, C1, C2 ve G hükümleri kayıtlı kurala uygun olarak görüntü bootstrap aralıklarına dayanır ve değiştirilmedi. Bu aralıkların koşular arası değişkenlik taşımadığı metinde ve Tablo 8 notunda yazıldı; koşular üzerinden keşifsel t aralıkları (A'nın σ_T farkında [−0,145; +0,078], C2'nin iki satırında sıfırı içerir) nota kondu. H2 için Welch serbestlik dereceli Holm p değeri (0,0415, keşifsel) havuzlanmış değerin (9,0 × 10⁻⁴) yanında verildi. Yeni koşu eklenmedi.
Yer: 04:451 (s. 16); Tablo 8 notu (s. 17); 04:182 (s. 12); 05:57 (s. 21).
Karşılık gelen bulgu türü: hücre başına iki ya da üç koşu, aralık türlerinin karışması.

### T14. İddia ile kanıt uyumu düzeltmeleri
Karar: Aşağıdakiler yapıldı.
- "Weak source" bir kez tanımlandı; küçük bir ρ'nun kaynağa içkin zayıflığı tek başına dışlamadığı yazıldı (01:16, 01:27, 05:24).
- 32 piksel ile 224 piksel ResNet arasındaki köprünün H1 ile sınanmadığı yazıldı (04:197).
- Mahmood ve ark. çifti için −0,59 puan ölçüm değil, p = 1 varsayımıyla öngörü olarak yazıldı (05:37).
- Protokol özdeşliğinin yalnız hedef-doğru ile koşulsuz oranları bağladığı yazıldı; 0,877 ve 1,58 puan kendi modellerine bağlandı (04:574 çevresi, s. 19).
- Ek C'de iki uç nokta için "below the 0.18 to 1.83 points" ifadesi "within" oldu (07, Ek C, s. 23).
- H3'ün iki başlangıç üzerinden ortalama olduğu ve her hücrede küçük bir yönlü terim anlamına gelmediği yazıldı (04:192).
Karşılık gelen bulgu türü: kanıtın taşımadığı ya da yanlış bağlanan cümleler.

### T15. Kayıttan önce görülen veriler
Karar: Ana kayıttan ve birinci ekten önce görülen verilerin listesi genişletildi; üç tohum çiftinin matrisleri, sekiz modelli havuz, deneme koşuları ve küçük matrisler sayılır. Veri görüldükten sonra değişen iki kural ve A ile G bloklarının kör olmadığı yazılıdır.
Yer: 03:303 ve 03:306 (s. 8 ve 10).
Karşılık gelen bulgu türü: ön bilginin eksik beyanı.

### T16. Metinden çıkan keşifsel sayılar
Karar: Kısaltmada bazı keşifsel yan sayılar metinden çıktı ve yalnız föyde kaldı (örneğin sekiz modelli havuzun protokol eğimleri, TGR ile momentumlu saldırının eski karşılaştırması, H1 ve H3 için Welch-Holm p değerleri, CIFAR-10 dolaşım RMS değeri). Kayıtlı sınamaların kestirimleri, aralıkları ve kararları metinde ve tablolarda duruyor.
Yer: bölüm IV ve ekler geneli.
Gerekçe: uzunluk.
Karşılık gelen bulgu türü: uzunluk; bilgi kaybı riski.

## Uygulanmayan öneriler

| Öneri | Durum ve neden |
|---|---|
| Makaleyi 17-20 sayfaya indirmek; ekleri ve bazı şekilleri çevrim içi ek dosyaya almak | Uygulanmadı; yazar şekillerin makalede kalmasını tercih etti (T1) |
| Yeni bir başlık | Uygulanmadı; yazar kararı (T3) |
| G bloğunu makalenin ana mesajı yapmak | Uygulanmadı; hüküm özette, girişte, Tartışma'nın ilk paragrafında ve sonuçta yer alıyor (T3) |
| A bloğunun negatif sonucunu özete almak | Uygulanmadı; sözcük sınırı (T6) |
| Süre sınırına takılmayan yeni bir V-scr+ koşusu | Yapılmadı; gelecek iş olarak yazıldı (T4; 05:72) |
| İkinci ekin kayıtlarını açık depoya koymak | Yazar kararı bekliyor (T10) |
| ATEEC kaydının biçimini ve durumunu güncellemek | Yazar kararı bekliyor (T11) |
| Tramèr 2017, Ilyas 2019, Paul ve Chen 2022, Holm 1979, Hoyer 2004 | Eklenmedi (T7) |
| Welch aralıklarını iki tabloda aynı düzeye getirmek (Tablo 5 yüzde 95, Tablo 13 yüzde 90) | Değiştirilmedi; düzey sütun adında yazılı |

## Dosyaların özetleri (SHA-256)

| Dosya | SHA-256 |
|---|---|
| `paper/manuscript/main.pdf` | `dab1d08a1f08c640191e2acd129cdc116ba2ff2e54f9c09aed0ee18d77a1d2fc` |
| `paper/manuscript/main.tex` | `16ddd169be51d28a7ecbe4a59c729da4f599cb483cecfd7175651855cd09e8a5` |
| `paper/manuscript/sections/01_introduction.tex` | `ecac45e42448293c33b159facb08f7e0ae7c9c50e37fdb0b0631cd6cfea8f64b` |
| `paper/manuscript/sections/02_related_work.tex` | `2e5dd7f9679eda309f71dcc4a91cb4e839a26cd95bd71dc32baeac9e34571cd0` |
| `paper/manuscript/sections/03_methodology.tex` | `993f8fb74462bd8e840b0ca098a76bc690df3450973d20f0c5d68b48d479c810` |
| `paper/manuscript/sections/04_experiments.tex` | `1266db81acb5d4247bf5e7ff13e5c6cbf1c4a85f58c40f8348be749a58dab804` |
| `paper/manuscript/sections/04z_computational.tex` | `200f588ce5afe0ca7d4aae7ea72654ed12019457b6ed0ba49f44dda2fb366db3` |
| `paper/manuscript/sections/05_discussion.tex` | `f18233ac3030bf288096394eee85383ade06a21ed85962bc7de57e0c0abe9e25` |
| `paper/manuscript/sections/06_conclusion.tex` | `e0f33eae060aa977acfb164f3dec2ec03cc01511af325ce0b0fa36e04fe754f0` |
| `paper/manuscript/sections/07_appendix.tex` | `af11b1274c2466691e7ba96623d6c9089845f0c3720d2b2b807e7a010c2e5062` |
| `paper/manuscript/references.bib` | `99677669ef2511e4a1d4f4fc71348c83f7f43724ddecdae692ff6b9e3731b9a2` |
| `results/C1_REFERANS_FOYU.md` | `170db3eddbc792008e84612ec1f3e1ed26d468d4023ed0ca33b579a70349a147` |
| `paper/submission/cover_letter.tex` | `67a5bb0a8a0f22bca3b88bcc9f6ee39bbc48dc9ad4d2d1fb495df9be6e14d7da` |
| `paper/submission/highlights.txt` | `ae1995d3c150f1937e278fce7c68b8d74f210a320fcfd8a72b1ec22dada0cefc` |
| `paper/submission/declarations.txt` | `5d3b0671ba0fed607a5073782a349a46bba6285e2ff8724107082cc4d1975bde` |
