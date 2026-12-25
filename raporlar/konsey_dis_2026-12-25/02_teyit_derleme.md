# Dış model konseyi, ikinci aşama (kararların teyidi): derleme

Tur MAKALE2, 25.12.2026. Üç üye de yanıt verdi. Bu dosya üyelerin dediğini aktarır. "Doğrulandı", "doğrulanamadı" ve "yanlış" işaretleri yürütücünün aynı yeri dosyada kendisinin açmasına dayanır; işaret bulgunun dayandığı olguya aittir, önerilen çözümün uygun olup olmadığını söylemez. Kararı üst oturum verir.

Kısaltmalar: Codex = `yanitlar/MAKALE2_codex-gpt-6.md`, Gemini = `yanitlar/MAKALE2_antigravity-gemini-4-neon.md`, MiniMax = `yanitlar/MAKALE2_minimax-m4.md`. 01-07 ve 04z `paper/manuscript/sections/` altındaki dosyalar, main `paper/manuscript/main.tex`, föy `results/C1_REFERANS_FOYU.md`, s. PDF sayfasıdır. Karar listesi `sorular/MAKALE_KONSEY_2_KARARLAR.md`, görev dosyası `sorular/MAKALE_KONSEY_2.md` dosyasıdır. Listeye iskelette olmayan dört karar eklendi: T13 (koşular arası değişkenlik), T14 (iddia ile kanıt uyumu düzeltmeleri), T15 (kayıttan önce görülen veriler), T16 (metinden çıkan keşifsel sayılar).

## 1. Üye durumu ve model kimlikleri

| Üye | Durum | Model | Süre | Yanıt |
|---|---|---|---|---|
| Codex | bitti, çıkış 0 | `gpt-6.3-astra`, efor high (günlük başlığında yazılı) | 15,3 dk | 295 satır, sha256 565089f5… |
| Gemini | bitti, çıkış 0 | `gemini-4-neon-high` (istenen; aracın çıktısı model adını yazmıyor) | 7,0 dk | 212 satır, sha256 459230e5… |
| MiniMax | bitti, çıkış 0 | mcode 0.8.8, varsayılan model (aracın çıktısı model adını yazmıyor; kısa ad minimax-m4) | 31,6 dk | 229 satır, sha256 1df1f03c… |

Yeniden çağrı gerekmedi. Gemini oturumu depo dizininden sınandı ve açıktı. Üç yanıt da istenen biçimdedir: hüküm, oy tablosu, numaralı yanıtlar, "Emin olmadıklarım".

## 2. Sınır ihlali

Üyelere bağlanan bir ihlal bulunmadı. Koşudan önce ve sonra bütün depodaki dosyaların boyutu ve değişme zamanı, ayrıca `paper/` ile `raporlar/` altındaki 3 MB'tan küçük dosyaların SHA-256 özeti alındı (`models/`, `data/` ve `.git` hariç). İzinli klasörler dışında tek fark `raporlar/ai_izi_2026-12-25/rapor.md` dosyasının 16:17'de oluşmasıdır. Dosya kendini ana oturumun üslup denetimi olarak tanıtıyor, yani paralel bir işe benziyor. Codex günlüğünde bu klasörün adı hiç geçmiyor; Gemini ve MiniMax günlükleri yalnız son iletiyi taşıdığı için onlar bakımından günlükten kanıtlanamaz. HEAD değişmedi (0c9b616).

Codex günlüğünde kapalı klasörlerin adları yalnız okunması serbest dosyaların içindeki metin olarak geçiyor (föyün kaynak satırları, `declarations.txt`, görev dosyası). MiniMax ve Gemini'nin hangi dosyaları okuduğu günlükten denetlenemiyor; MiniMax kapalı dosyaları açmadığını yazıyor.

## 3. Oylar

| Karar | Codex | Gemini | MiniMax |
|---|---|---|---|
| T1 Uzunluk | TEYİT | ÇEKİNCE | TEYİT |
| T2 Her-ikisi-doğru payı | TEYİT | TEYİT | TEYİT |
| T3 G bloğu ve başlık | ÇEKİNCE | ÇEKİNCE | ÇEKİNCE |
| T4 Olumsuz ve sınırlı sonuçlar | TEYİT | ÇEKİNCE | TEYİT |
| T5 Kayıtlı çözümlemelerin sayımı | ÇEKİNCE | ÇEKİNCE | TEYİT |
| T6 Özet | ÇEKİNCE | ÇEKİNCE | TEYİT |
| T7 Kaynakça | ÇEKİNCE | ÇEKİNCE | ÇEKİNCE |
| T8 Süreç anlatımı | TEYİT | TEYİT | TEYİT |
| T9 Şekiller ve tablolar | ÇEKİNCE | ÇEKİNCE | TEYİT |
| T10 Açık depo | İTİRAZ | İTİRAZ | ÇEKİNCE |
| T11 Değişmeyen beyanlar | İTİRAZ | ÇEKİNCE | ÇEKİNCE |
| T12 Küçük düzeltmeler | ÇEKİNCE | TEYİT | TEYİT |
| T13 Koşular arası değişkenlik | TEYİT | ÇEKİNCE | TEYİT |
| T14 İddia ile kanıt uyumu | İTİRAZ | TEYİT | TEYİT |
| T15 Kayıttan önce görülen veriler | ÇEKİNCE | TEYİT | TEYİT |
| T16 Metinden çıkan sayılar | ÇEKİNCE | TEYİT | TEYİT |
| Toplam (TEYİT / ÇEKİNCE / İTİRAZ) | 5 / 8 / 3 | 6 / 9 / 1 | 12 / 4 / 0 |

Üç üyenin de teyit ettiği kararlar T2 ve T8'dir. Üç üyenin de çekince koyduğu kararlar T3 ve T7'dir. T10 iki itiraz ve bir çekince aldı.

## 4. İtirazlar

| Karar | Üye | Üyenin cümlesi | Gösterdiği kanıt |
|---|---|---|---|
| T10 | Codex | "Erişim sınırı dürüstçe yazılmış olsa da ana yorumu belirleyen ikinci ekin kayıt ve hesaplarının gönderim aşamasında bile denetlenememesi kabul edilemez." Codex hakemlere erişim verilmesini yeterli görüyor, bütün ağırlıkların açılmasını istemiyor. | main:181, kapak mektubu:89, declarations:37-56, ikinci ek:123-130 |
| T10 | Gemini | "Makalenin ana başlığını sınırlayan İkinci Ek (Blok G) ile 7 Kasım keşifsel çözümlemelerinin kayıt metni, betikleri ve kayıtları kamuya açık depoda olmadan gönderim ciddi yeniden üretilebilirlik açığı doğurur." | main:181 (s. 24), declarations:57, kapak mektubu:90 |
| T11 | Codex | "ATEEC'in inceleme statüsü ile bildiri kitabı künyesi uzlaştırılmamış ve yapay zekâ beyanının bölüm atıfları eksik." | 01:41, references.bib:472-478, main:189, kapak mektubu:80-82, declarations:99-106, 133-163 |
| T14 | Codex | "Köprü, H3 ve uç nokta düzeltmeleri doğru, fakat Mahmood öngörüsünün ikinci varsayımı eksik ve açıklık formülünde mutlak değer kayıp." | 04:192, 197, 574, 588; 05:37; föy 643-649, 1073-1075 |

## 5. Çekinceler

| Karar | Üye | Üyenin cümlesi | Gösterdiği kanıt |
|---|---|---|---|
| T1 | Gemini | "26 sayfa ve 27. sayfa taşmasının giderilmesi kapak mektubuyla uyumludur, ancak 16 şekil + 14 tablo ve Ek A hâlâ 20 sayfa önerisini aşmaktadır." | s. 1-26; kapak mektubu:78; 07:23-85 |
| T3 | Codex | "G ile H1 gövdede ayrılmış, ancak K-b paragrafı ve mektup toplu uyumdan özgün çiftin açığına açıklama taşıyor." | 04:110, 512, 543; 05:19-24; kapak mektubu:56, 68 |
| T3 | Gemini | "[...] başlıkla Blok G hükmü arasında hafif bir çerçeve gerilimi sürmektedir." | main:66-68, 138; 04:512; 05:19-21 |
| T3 | MiniMax | "[...] başlık değişmediği için Z1'in başlık kısmı açık kalıyor." İkinci kalem: sonuç cümlesi "ortak eğim" kaydını taşımıyor. | main:138; 01:30; 04:512, 543; 05:19, 21; 06:12 |
| T4 | Gemini | "[...] çözümsüz kalan V-scr+ hücresi sıfırdan mimari-sağlamlık karışmasını açık bırakmaktadır." | Tablo 8-9 (s. 17-19); 05:72 |
| T5 | Codex | "Sayım analiz başlığı düzeyinde savunulabilir, fakat kısmi S8-6'nın izi ve S9-4'ün kapsamı daha açık verilmeli." | 03:313; 04:429; birinci ek:68, 141, 151, 167 |
| T5 | Gemini | "[...] Şekil 5 kartı S8-6 kısmi hesabını anmaz ve sonradan hesaplanan iki gradyan analizi Bölüm IV-G'de sayısal olarak görünmez." | 03:299, 313; Şekil 5; 04:360-380 |
| T6 | Codex | "A'yı gövdeye bırakmak makul, fakat özetin tek panel ve bütçe varsayımı veri kümesi değişince yanlış taşınabiliyor." | main:138; 03:193-201; s. 1, 15 |
| T6 | Gemini | "[...] tireli ayrıştırmada 291 belirtece ulaşır ve Blok A'nın negatif σ_T sınırını dışarıda bırakır." | main:138; üyenin sayımı (248 / 291) |
| T7 | Codex | "Atıf anahtarları eksiksiz ve yeni bağlamlar büyük ölçüde uygun, ancak ölçüye kaynak eklememe gerekçesi Hoyer için geçersiz." | 07:40; arXiv cs/0408058 |
| T7 | Gemini | "[...] klasik Holm 1979 ve Hoyer 2004 atıflarının doğrulanamadığı gerekçesiyle dışlanması zayıftır." | references.bib; 07:38 |
| T7 | MiniMax | "[...] Holm (1979) hâlâ atıfsız ve gerekçesi zayıf." | references.bib |
| T9 | Codex | "Birleştirmeler yararlı, ancak Şekil 11'in karar çizgileri, Şekil 13'ün ilk adımı ve Tablo 9'un kayıt etiketi düzeltilmeli." | 04:439, 492-496, 517, 599; s. 17-20 |
| T9 | Gemini | "[...] ana metin Tablo 8 hâlâ Şekil 5 altyazısında Tablo 3-7'den önce anılmakta ve bazı şekillerde küçük görsel pürüzler sürmektedir." | 03:281 (s. 9); Şekil 1, 4, 9, 12, 13 |
| T10 | MiniMax | "[...] depodaki föy 7 Kasım sürümü olduğu için README'deki 'her sayı bu dosyadan' ifadesi güncel değil." | main:181; açık deponun README'si |
| T11 | Gemini | "[...] henüz kabul edilmemiş ATEEC 2026 bildirisinin `Proc. ATEEC 2026` biçiminde kaynakçalanması gönderim öncesi güncellenmeli ve ön sürüm eklenmelidir." Yapay zekâ ve CRediT beyanlarını uyumlu buluyor. | references.bib:472-478; 01:41 |
| T11 | MiniMax | "[...] beyandaki 'taslak ve revizyon' ile CRediT'teki 'Writing - original draft' ve 'Software' örtüşmesi açıklanmamış." | main:189; declarations m. 4, 8, 9 |
| T12 | Codex | "[...] üç davranış iddiasının birlikte reddi fazla kesin." | 01:39; 07:40 |
| T13 | Gemini | "[...] Tablo 8 ana sütunu ve Şekil 12(b) göstergesi bu ayrımı görsel olarak öne çıkarmaz." | 04:451, 496; Şekil 12 (s. 18) |
| T15 | Codex | "[...] pilotlardan sonra kesinleştirilen B5 kuralı ve üçüncü çiftin önceden görülen payı hâlâ belirsiz bırakılmış." | 03:193, 299-306; ana ön kayıt:7-11, 115-131 |
| T16 | Codex | "Kesilen keşifsel ayrıntılar ana kararları değiştirmiyor, ancak bazı kayıtlı ikincil aralıklar ve ara epok tahminleri yalnız föyde kalmış." | 04:197, 562; föy 1550, 1565, 2826-2828 |

## 6. Bugünkü hakem kararları

| | Codex | Gemini | MiniMax |
|---|---|---|---|
| Birinci aşama | büyük revizyon | büyük revizyon | büyük revizyon |
| Bugün | büyük revizyon ("Ret gerekçesi görmüyorum") | küçük revizyon | küçük revizyon (kabul eğilimli) |
| Yalnız PDF ile ilk hüküm | aynı | aynı | aynı |
| Q1-Q2 | "Q1-Q2 düzeyinde bir çalışma görüyorum"; mevcut sonuçlar "daha dar bir ölçüm iddiasını destekliyor" | "Evet"; ölçüm yöntemi ve ön kayıt şeffaflığı dergi ortalamasının belirgin biçimde üzerinde | yöntem, şeffaflık ve raporlama IEEE Access ortalamasının üstünde; "titiz bir ölçüm ve protokol uyarısı" olarak "bu nitelikte bir dergi makalesi için yeterli" |
| Yeni eğitim | istemiyor, kapsam dürüst sınırlandırılırsa | hakem isterse | istemiyor |

## 7. "Gönderime engel" denilen maddeler

MiniMax engel görmüyor ve gönderimden önce beş küçük düzeltme öneriyor (N1-N4 ve Şekil 1'e not). Codex beş, Gemini iki engel yazdı.

| # | Üye | Madde | Yürütücünün işareti |
|---|---|---|---|
| E1 | Codex | Tanımlanabilirlik ve ölçü tanımları. Önerme 1(b) serbest simetrik terimli modelde zorunlu yükleme söylüyor (03:173-176; 01:23); PGD doğruluğu iki ayrı biçimde tanımlı (03:130, Tablo 6) | doğrulandı, ikisi de. 1(b): aynı matris, terim simetrik kısımda bırakılarak da birebir yazılabiliyor (sayısal sınama, fark 3e-16). Terimin yüklenmesi yalnız simetrik terimsiz kaynak artı hedef uyumunda zorunlu. Tablo 6 için R1'e bakınız |
| E2 | Codex | Protokol dönüşümü: Mahmood çıkarımı ve açıklık cümlesi | doğrulandı (R2, R3) |
| E3 | Codex | Ana yorum ve kayıt statüsü: H1, K-a ve G'nin karşılaştırma evreni özet, gövde ve mektupta eşlenmeli; pilotların sırası ve ölçek kaydı düzeltilmeli | doğrulandı (R4, R5, R6, R7) |
| E4 | Codex, Gemini | İkinci ekin kayıt metni, sapmaları, betikleri ve G'yi yeniden hesaplatacak kayıtları erişilebilir olmalı | doğrulandı: main:181, declarations ve mektup kapsam dışında olduğunu yazıyor; açık deponun sayfasında yalnız iki kayıt belgesi listeli. Engel olup olmadığı yargıdır; MiniMax bunu hakem sürecine bırakıyor |
| E5 | Codex, Gemini | ATEEC künyesi "Proc. ATEEC 2026" biçiminde ve notu "submitted"; gerçek statüyle uzlaştırılmalı. Gemini ön sürüm PDF'inin eklenmesini de istiyor | doğrulandı: references.bib:472-478 |
| E6 | Codex | Yapay zekâ metni içeren bölümlerde sisteme atıf | doğrulandı: derginin gönderim sayfasındaki 2. madde teşekkür açıklamasının yanında "The sections of the paper that use AI-generated text shall have a citation to the AI system" diyor. Makalede yalnız teşekkürde beyan var, references.bib'de Claude ya da Anthropic kaydı yok |

## 8. Yeni hata ve risk iddiaları

"Eski" sütunu bulgunun revizyondan önce de var olup olmadığına dair üyenin ifadesidir. Codex, ilk kez yakaladığı her hatayı revizyonun üretmiş olduğunu varsaymadığını yazıyor.

| # | Üye ve şiddet | İddia | Yer | İşaret ve dayanağı |
|---|---|---|---|---|
| R1 | Codex Y2, major | Yöntem temizde yanlış olanı gürbüz saymazken Tablo 6'nın PGD-10 sütunu yalnız saldırı altındaki doğruluktur. Fark bir satırda 0,05 puan (45,65 ve 45,60) | 03:130; Tablo 6 (s. 15) | doğrulandı. Föy 1905 "temiz dogrulukla kosullanmamis" diyor; föy 1924'te saldırıda doğruya dönen bir örnek var; hesap 45,60'ı veriyor. σ ve ρ etkilenmiyor |
| R2 | Codex Y3, major, sürüyor | Mahmood öngörüsü yalnız p = 1 varsayımını söylüyor; hedef-doğru oranın her-ikisi-doğru orana eşitlendiği ikinci varsayım yazılmamış. Varsayımsız aralık değişim için [−1,25; +2,15] puan | 05:37 | doğrulandı. Föy 643 iki ikameyi de yazıyor, 649 aralığı veriyor; metinde yalnız p = 1 var |
| R3 | Codex Y4, major | "At 57 of the 60 points it equals the unconditioned-minus-target-correct difference" cümlesinde mutlak değer eksik | 04:588 (s. 19) | doğrulandı. Föy 1075 "\|ham - tc\|" yazıyor; föy 963'te işaretli fark −21,25, yayılım 21,25. Aynı cümlenin 1,09 puanlık bölümü ham eksi hedef-doğru farkına ait ve föy 1073 ile tutuyor |
| R4 | Codex T3, major | Özgün çiftin (R32 ile V-scr) görünümü G hükmüne bağlanıyor; R32, G uyumunda yok | 04:110; kapak mektubu, ilk paragrafın son cümlesi | doğrulandı. İkinci ek:123 yalnız 224 piksel girdili hücreleri sayıyor; cümle K-b'nin hemen ardında "largely explained by the robustness level" diyor |
| R5 | Codex T15, major | B5'in karar kuralı ve aralık yöntemi küçük saldırı matrislerinden sonra yazılmış; makale yalnız öngörünün sırasının bilinmediğini söylüyor. Tek üyeli panelde görülen q = 0,953 da yazılmamış | 03:303 | doğrulandı. Ana ön kayıt:11 "Matrisler B5'in karar kuralı ve aralık yöntemi (§8 madde 12) yazılmadan önce üretilmiştir" diyor; :9 q = 0,953'ü veriyor. Metinde ikisi de yok |
| R6 | Codex Y6, minor | Tablo 5 başlığı "No sensitivity below the rule changes a decision" diyor, oysa logit satırında H3 kararsız kalır | 04:241 (s. 14) | doğrulandı. Föy 1551 [−0,110; −0,064]; 04:192 de aynı kuralın logitte ne destek ne çürütme vereceğini yazıyor, yani başlık gövdeyle çelişiyor |
| R7 | Codex Y5, minor | Tablo 9 başlığı son iki satırı tümüyle keşifsel sayıyor; ilk sütun K-b'nin kayıtlı kestirimidir | 04:517 (s. 18) | doğrulandı. Şekil 11'in altyazısı (04:439) ilk satırı "registered (K-b)" diye ayırıyor |
| R8 | Codex Y7, minor | "The six runs ... passed the registered manipulation checks" ifadesi altı koşunun da denetlendiğini düşündürüyor | 04:178 (s. 11) | doğrulandı. Föy 1472'de R224_scr koşusu için "temiz denetimi satiri yok"; denetim ana ön kayıtta IN koşuları için tanımlı |
| R9 | Codex Y8, minor | Uzamsal farkın saptanmaması "do not hold" ve "are not more localized" diye eşitlik gibi yazılmış | 01:39; 07:40 | doğrulandı. Uzamsal ölçüler için eşdeğerlik sınaması verilmiyor |
| R10 | Codex T5, minor | "The variant named in the registration" ifadesi CIFAR-10 uygulamasını da kayıtlı gösteriyor; kayıt yalnız CIFAR-100 için | 04:429 | doğrulandı. Birinci ek:68 S9-4'ü CIFAR-100 bloğunda tanımlıyor |
| R11 | Codex Y1, minor | Özetteki "this panel" CIFAR-100 ve ImageNetV2'de başka panele, ImageNetV2'de 4/255 bütçesine geçiyor; 0,960 oranı H3'ün ardında hangi açığa ait olduğu belli olmadan geliyor | main:138 | doğrulandı (metin okuması) |
| R12 | Codex Y9, minor | Saldırı tohumu SD'si n, eğitim tohumu SD'si n−1 böleniyle hesaplanmış | 07:118 | doğrulandı. Föy 2049 ve 2052: 0,0471 ve 0,0577 |
| R13 | Codex Y11, minor | Mektup ve bildirim "Regular Article" diyor, dergi türü "Research Article" | kapak mektubu; declarations:8 | doğrulandı (derginin gönderim sayfası) |
| R14 | Codex, minor | `declarations.txt` başında iç arşiv yolu duruyor | declarations:10-12 | doğrulandı |
| R15 | Gemini 4.1, minor | Şekil 5 altyazısı Tablo 8'i Tablo 3-7'den önce anıyor | 03:280 | doğrulandı (üye satırı 281 yazmış) |
| R16 | Gemini 4.2, minor | 03:313'te adı geçen iki gradyan çözümlemesinin sonucu metinde yok | 03:313; 04:360-380 | doğrulandı. Değerler sapma kaydında (0,927 / 0,928; 0,972 / 0,906; 0,720 / 0,879) |
| R17 | Gemini 4.3, minor | Sınırlılıkların son cümlesi, başka yerde anlatılmayan bir denetime gönderme yapıyor | 05:64; 03:81 | doğrulandı; Codex de "ayrı karşılaştırmanın düzeni hâlâ özetlenmemiş" diyor |
| R18 | Gemini 4.4 ve MiniMax N4, minor | `% FOY` yorumları metinden çıkmış sayılara işaret ediyor | Gemini 04:196, 587; MiniMax 04:112, 185, 186 | doğrulandı; PDF'i etkilemiyor |
| R19 | MiniMax N1, minor | Tablo 10'un "ViT (native)" kontrol noktası test kümesinde seçilmiş, makale bunu yazmıyor | 07:46 | doğrulandı. Föy 267 "test kumesinde secilmis" diyor; altyazı yalnız "predates the fixed-split protocol" diyor. Gemini de sütunun Ek A metninde anılmadığını yazdı |
| R20 | MiniMax N2, minor | Ek C'nin "registered before any CIFAR-100 measurement" ifadesinin kayıt belgesi adlandırılmamış ve üç ön kayıt belgesinde yok | 07:125 (s. 23) | doğrulandı, ve kaynak belge ifadeyle çelişiyor (9. bölüm, birinci gözlem) |
| R21 | MiniMax N3, minor | Standart WideResNet için 0,877 (metin) ve 0,9330 (Tablo 12) ayrı havuzlardan, metin söylemiyor | 04:574; Tablo 12 | doğrulandı. Föy 869 ve 07 Tablo 12 |
| R22 | MiniMax N5, minor | Açık deponun README'si makaledeki her sayının depodaki föyden geldiğini söylüyor | açık depo | cümle doğrulandı; depodaki föyün 7 Kasım sürümü olduğu açılmadan çıkarım olarak kaldı (tek kayıt var) |
| R23 | MiniMax N6, minor | Ek C'deki yayılım öngörüsü kayıtta adı geçen sayıya göre (13,83 > 10,45) tutuyor, makale başarısız sayıyor | 07:125; föy 240 | sayılar doğrulandı; hangi okumanın geçerli olduğu yorumdur |

"Yanlış" çıkan yeni bulgu yoktur. Codex'in Klause ve Bunzel cümlesine dair kuşkusu ("bu özetten doğrulayamadım") MiniMax'in tam metin alıntısıyla karşılanıyor: "there does not appear to be a single attack that has a consistent correlation across all models". Alıntıyı yürütücü ayrıca açmadı.

## 9. Yürütücünün gözlemleri

Ek C'nin ilk cümlesi kaynağıyla çelişiyor. Kaynak yorumunun gösterdiği `results/q1_research/E1_PILOT_KAPISI.md` üyelere verilmemişti, yürütücü açtı. Üç uç nokta aralığını yazan 3. bölüm, gerekçesinde ResNet-18'in CIFAR-100 test sonucunu veriyor ("temiz %64,24 / PGD-10 %19,14"); belgenin ilk kaydında da (bb08868, 17.08.2026) bu satır var. Üç yönlü öngörü ise EK B.4'te, ViT'in ilk yedi epoğunun doğrulama eğrisi görüldükten sonra yazılmış; aynı ek hiçbir CIFAR-100 transfer ölçümünün görülmediğini söylüyor. Kaynağın taşıdığı ifade, aralıkların ViT'in çekişmeli sonucundan, öngörülerin transfer ölçümlerinden önce yazıldığıdır; "before any CIFAR-100 measurement" bundan geniştir.

Üyelerin ayrıştığı en belirgin yer T14'tür. Gemini ve MiniMax listedeki düzeltmelerin yapıldığını denetleyip teyit verdi. Codex aynı cümlelerin kalanına baktı ve iki eksik buldu; ikisi de föyde doğrulandı. Benzer biçimde T15'te iki üye listeyi ön kayıtla uyumlu buldu, Codex'in gösterdiği B5 cümlesi ise ön kayıtta açıkça duruyor. Yalnız teyit sayısına bakmak bu iki kararda yanıltır.

Hoyer 2004 için karar listesindeki gerekçe geçerli değil: arXiv cs/0408058 aynı başlıkla var (yürütücü açtı). Karar listesinde "DOI ya da arXiv kimliği doğrulanamadı" yazıyordu. Holm 1979 için Codex JSTOR kaydını gösterdi, DOI bulamadı.

MiniMax'in "eklenmemiş" dediği üç eski önerinin (Yin ve ark. 2019, Bai ve ark. 2022, Aldahdooh 2021) yazar ya da başlık bilgisi birinci aşamada sorunlu bulunmuştu (`01_derleme.md`, 7. bölüm). MiniMax'te birkaç satır kayması var: kural değişiklikleri 03:306 değil 03:303'te, A ile G'nin kör olmadığı 03:310 değil 03:306'da, Tablo 8 notu 04:501 değil 04:496'da. Bulguları etkilemiyor.

Karar listesinde yürütücünün bir yer hatası vardı: H2'nin Welch p değeri s. 12'de değil s. 11'dedir. Üyeler doğru yeri buldu.

Uygulanabilirlik sınaması istenmedi. Codex M17'nin altı tohum satırında toplamın tuttuğunu kendi betiğiyle denetledi (`calisma/codex-gpt-6/denetim2.py`); yürütücü de `uc_terimli_ayrisim.json` dosyasından altı satırın ortalamalarını okuyup metinle karşılaştırdı, tuttu.

## 10. Birinci aşama bulgularından açık kalanlar

Tam tablolar üyelerin 2. bölümlerindedir. Aşağıda yalnız "açık" dedikleri vardır.

| Üye | Açık dedikleri |
|---|---|
| Codex | Önerme 1(b) ve tekillik; ATEEC statüsü ve künye; ikinci ekin yeniden üretimi; yüzde dönüşümü, logit kırpması, boş payda ve sıfır hücre davranışı; tasarım dökümünün tek paragrafta toplanması (04:197); donanım ayrıntısı; Ek A-D'nin taşınması (engel değil); Şekil 3, 9, 14, 15; Tablo 1 ve 4'te V-scr için iki w değeri (55,53 ve 55,63); Tablo 9 etiketi; Tablo 10'un ölçü tanımları; iki isteğe bağlı kaynak |
| Gemini | İkinci ekin açık depoda olmaması; 17-19 sayfa hedefi; Şekil 9'da üst üste binen işaretler; Şekil 1'de model sayısı ile ikinci ek ve "one sheet per CNN"; Şekil 4'te gri ton farkı; Şekil 12(b) göstergesi; Klause cümlesi; ATEEC künyesi; ikinci makinenin sürüm kaydı |
| MiniMax | Z7 (tanımlanabilirliğin ilk katkı olarak sunulması); Z9 ("best permitted attack"); Z10 (ATEEC); Z11 (yapay zekâ beyanı ile CRediT); köprüde ρ'nun Welch aralığı; iki −0,029 değerinin FOY yorumu; üretilmeyen çözümlemelerin sınırlılıklarda anılmaması; Şekil 1, 5, 12, 14 ayrıntıları; dosya adları; kısaltma yoğunluğu ve başlık uzunluğu; lisansın makalede olmaması; eksik güncel çalışmalar |

İkinci makinenin sürümleri için Gemini'nin kuşkusunu MiniMax karşılıyor: torchvision 0.29.1 sürüm notu PyTorch 2.14.1 ile uyumlu diyor (üyenin okuması).

## 11. Sayı izleme

Codex 24 satır (altısı M17'den), Gemini 8 sayı grubu (üçü M17'den), MiniMax 13 satır (ikisi M17'den) izledi. Üç üye de sayı aktarımında uyuşmazlık bulmadı. Ortak izlenenler: q 0,936 ve ρ +0,012 (föy 1587, 1588; Codex ve MiniMax), H1 ve H2 (1526, 1527; Codex ve MiniMax), 0,812 ve 0,725 (3241, 3244), G artığı −0,0210 (2791), ε = 16/255'te +0,150 (2849), ikinci makine 83,05 ve 81,55 (3217, 3221). Yürütücü M17'nin bütün değerlerini ve 2688, 2689, 2714, 2718, 2791, 2798, 2849, 2911, 2914, 2915, 2935, 2936, 3205, 3217, 3221 satırlarını kendisi açtı; metindeki değerlerle tutuyor.
