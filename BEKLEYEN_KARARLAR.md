# Bekleyen kararlar (01.11.2026)

Her karar soru, kanıt, seçenekler ve öneri sırasıyla yazılmıştır; cevap verildiğinde "Cevap:" satırı doldurulur ve uygulanan iş commit'le birlikte `HANDOFF` notuna işlenir. Devir notu `HANDOFF_2026-10-31.md` dosyasıdır.

## K1. Herkese açık deponun yayımı ve zamanı

Soru: github.com/cagrisahin58/cnn-vit-robustness-protocols deposu gönderimden önce mi açılsın, yoksa kabule mi bırakılsın?

Kanıt: Depo 31.10.2026'da 404 dönmektedir ve yerel kopya `teslim/acik_depo/cnn-vit-robustness-protocols` eski başlıklı tek commit'tir (`raporlar/hakem_konsey_2026-10-31/gonderim_paketi_notu.md` §4.1). Kurulum betiği `scripts/acik_depo_kur.sh` push etmez, komutlar aynı notun §4.5 bölümündedir. Metin bugün "upon acceptance / kabulde yayımlanacak" der (`paper/manuscript/main.tex` Data and Code Availability paragrafı, `paper/manuscript_tr/main.tex` Veri erişimi paragrafı, `paper/submission/cover_letter.tex`, `paper/submission/declarations.txt` §2-3).

Seçenekler: (1) Depo yüklemeden önce açılır ve dört dosyadaki ifade "available at" diline çevrilir. (2) Depo kabule kadar kapalı kalır, ön kayıt e32f2ce ve 7325419 commit'leriyle zaman damgalı olarak istek üzerine verilir.

Öneri: Seçenek 1, çünkü ön kayıtlı bir çalışmada hakemin ön kayıt belgesini ve dondurulmuş betiği doğrudan görebilmesi iddianın en güçlü dayanağıdır ve iş yalnız betik koşusu ile dört dosyada tek cümlelik değişiklikten ibarettir.

Cevap:

## K2. Drawing drafts içindeki `.vsdx` dosyalarında yazar adı

Soru: `paper/submission/Drawing_drafts/visio/` altındaki altı `.vsdx` dosyasının belge özelliklerinde (`docProps/core.xml`, `dc:creator` ve `cp:lastModifiedBy`) duran "ÇAĞRI ŞAHİN" adı kalsın mı?

Kanıt: Ad yalnız bu altı dosyada geçer, paketin öteki dosyalarında yoktur (`raporlar/visio_2026-10-31/10_derleme_qc_paket.md` bölüm 6). Kontrol listesi dergiyi "Single-Blind Review" diye yazar (`paper/submission/pre_submission_checklist.md` başlık satırları), ancak hakemlik türü ve ek dosya kuralı dergi kılavuzundan okunmamıştır.

Seçenekler: (1) Ad olduğu gibi kalır. (2) Ad belge özelliklerinden silinir, `SHA256SUMS.txt` yeniden üretilir. (3) Paket ilk gönderimde yüklenmez, yalnız istenirse verilir.

Öneri: Önce IEEE Access kılavuzundan hakemlik türü teyit edilsin; tek körse seçenek 1 yeterlidir, çift körse seçenek 2 uygulanmalıdır, çünkü yazar adı tek kör hakemlikte zaten görünür ama çift körde kimliği açığa çıkarır.

Cevap:

## K3. EN el yazmasının sayfa sayısı

Soru: EN el yazması 26 sayfa olarak mı gönderilsin, yoksa yaklaşık beş satır kısaltılıp 25 sayfaya mı dönülsün?

Kanıt: Son sayfada yalnız ikinci yazarın üç satırlık biyografisi vardır; plandaki sınır en çok 26 sayfadır ve iki deneme sayfayı geri kazanmamıştır (`raporlar/visio_2026-10-31/11_duzeltme.md` bölüm 2). Kontrol listesi IEEE Access'in kesin sayfa sınırı olmadığını, ayrıca yöntem bölümünün sözcük bütçesinin üstünde olduğunu yazar (`paper/submission/pre_submission_checklist.md` §2, hakem paneli B18).

Seçenekler: (1) 26 sayfa kalır. (2) Yöntem bölümündeki tekrarlar kısaltılarak 25 sayfaya dönülür.

Öneri: Seçenek 2, çünkü B18 zaten yöntem bölümünde kısaltma istemektedir ve aynı iş sayfayı da geri kazandırır; kısaltmadan sonra kapı zinciri ve EN/TR ayna kapısı yeniden koşulmalıdır.

Cevap (25.12.2026): Soru güncelliğini yitirdi. Makale 24.12'de yeni şekillerle 32 sayfaya çıkmış, 25.12'de kullanıcının isteğiyle kısaltılarak 26 sayfaya inmiştir (K11).

## K4. İkinci yazarın biyografisi ve fonlama beyanı

Soru: İkinci yazarın derece ve yıl bilgileri ile "no specific grant" fonlama beyanının teyidi ne zaman ve kimden alınacak?

Kanıt: `paper/submission/author_biographies.tex` içinde `TODO(A13)` yorumu durur ve aynı bilgi `paper/manuscript/main.tex` biyografi bloğunda eksiktir (`raporlar/hakem_konsey_2026-10-31/gonderim_paketi_notu.md` §3 madde 1 ve 4). Kontrol listesi §0, ikinci yazarın yazılı onayı ve fonlama teyidi gelmeden yükleme yapılmayacağını söyler.

Seçenekler: (1) Bilgi ikinci yazardan istenir ve iki dosya birlikte güncellenir. (2) Biyografi derece ve yıl olmadan kısa biçimde bırakılır.

Öneri: Seçenek 1, çünkü yükleme ön koşulu zaten ikinci yazarın onayını gerektirdiği için aynı yazışmada biyografi bilgisi ve fonlama teyidi birlikte istenebilir.

Cevap:

## K5. ATEEC 2026 bildirisi kararı gelince yapılacak güncellemeler

Soru: ATEEC 2026 bildirisinin kabul ya da ret kararı geldiğinde metin ve kapılar nasıl güncellenecek?

Kanıt: Makale, kapak mektubu, `declarations.txt` §4 ve kontrol listesi bildiriyi "submitted to ATEEC 2026 / under review" diye anar, `references.bib` içindeki `sahin2026behavioral` künyesi "submitted" der (`raporlar/hakem_konsey_2026-10-31/gonderim_paketi_notu.md` §1.2 ve §3 madde 5). `scripts/bildiri_tutarlilik.py` içindeki `BILINEN_FARKLAR` listesi "submitted to ATEEC 2026" dizesini makalede arar ve dize değişirse kapı kalır.

Seçenekler: (1) Karar gelince künye, dört belgedeki ifade ve `BILINEN_FARKLAR` dizesi aynı commit'te güncellenir. (2) Karar gönderimden önce gelmezse metin olduğu gibi gönderilir ve güncelleme hakem sürecinde yapılır.

Öneri: Karar gönderimden önce gelirse seçenek 1, gelmezse seçenek 2; iki durumda da künye, dört belge ve kapı dizesi tek commit'te birlikte değiştirilmelidir, çünkü ayrı değiştirilirse bildiri kapısı kalır.

Not (25.12.2026): Dış modellerin iki üyesi künyenin "in Proc. ATEEC 2026" biçimiyle "submitted" notunun çeliştiğini yazdı. Künye, kabul beklenmeden, "submitted to ATEEC 2026; preliminary version of the present study" biçimine çevrildi (kayıt 5b2b3a2); metindeki "was submitted to ATEEC 2026" cümlesi ve kapı dizesi değişmedi.

Cevap (kullanıcı, 25.12.2026; sözü "ateec sunuldu ieee de yayınlanacak"): Seçenek 1 uygulandı (kayıt 2408542). Giriş cümlesi "was presented at ATEEC 2026", künye "in Proc. ATEEC 2026, to be published", kapak mektubu, beyanların 4. maddesi, kontrol listesi ve `scripts/bildiri_tutarlilik.py` içindeki aranan dize aynı kayıtta değişti. Bildiri kitabı yayımlanınca künyeye kitap adı, sayfa ve DOI eklenecek; derginin konferans bildirisini genişleten makaleler için kuralına gönderimden önce bakılacak (kontrol listesinde).

## K6. İddia kapısında korunan TR ifade

Soru: TR Sınırlılıklar paragrafındaki "Başarılı kaynak protokolü ise kaynağın kendi gürbüzlüğüne bağlı ikinci bir sürücü ekler." cümlesindeki "sürücü" sözcüğü "etken" ile değiştirilsin mi?

Kanıt: Cümle `paper/manuscript_tr/sections/05_tartisma.tex` satır 76'dadır; `scripts/check_manuscript_claims.py` satır 123 (F1 denetimi) tam olarak "ikinci bir sürücü ekler" dizesini arar, bu yüzden metin tek başına değişirse iddia kapısı kalır.

Seçenekler: (1) İfade olduğu gibi kalır. (2) Metin "ikinci bir etken ekler" olur ve kapı sabiti ayrı bir commit'te aynı dizeye çevrilir.

Öneri: Seçenek 2, çünkü "sürücü" İngilizce "driver" sözcüğünün çevirisi olarak Türkçe akademik metinde yabancı durur ve değişiklik iki satırlıktır; metin ile kapı sabiti aynı oturumda değiştirilip kapı zinciri WSL'den koşulmalıdır.

Cevap:

## K7. Yeni şekil dilinde (Üslup Z) veri şekillerinin 3B olup olmayacağı

Soru: Kullanıcı ikinci makale için "komple özgün ve 3 boyutlu yeni şekillerle ve figürlerle" demiştir; veri şekillerinde (benzerlik matrisi, 2x2 etkileşimi, protokol grafikleri) ölçülen değer de yükseklik ya da derinlikle çizilsin mi?

Kanıt: visio-cizici skill'inin kuralı veri grafiğinin 3B çizilmemesini ister, çünkü 3B çubuk ve derinlikli eksen değeri taşıyan uzunluğu ve açıyı izdüşümle değiştirir (`C:/Users/cagri/.claude/skills/visio-cizici/references/uc_boyut.md` satır 5 ve 11); denge kapısı da `3b_veri` yanıtını ihlal sayar. Kol C Faz 1 önizlemesi `paper/figures/onizleme_v2/pv_c_relief` bu yüzden matrisi düz bıraktı: ölçülen değer yalnız eşit hücrelerin rengi, 3B öğeler (kaide, grup sekmeleri, çerçeveler) yalnız donmuş grup tasarımını taşıyor. Çürütücü raporu (`raporlar/sekil_v2_2026-11-07/01_curutucu.md` bulgu 1) bunun kullanıcının "3 boyutlu yeni figür" beklentisini karşılamadığını yazdı. Ayrıntı `raporlar/sekil_v2_2026-11-07/01_uslup_tasarim.md` bölüm 8'dedir. Aynı işte ikinci bir onay konusu vardır: Üslup Z özgün olduğu için kataloğun ayrışma şartı onda ölçüm sınırı aranmadan okunuyor (`scripts/ayrisma.py` `OZGUN` kümesi); bu istisna da kullanıcı onayı bekliyor.

Seçenekler: (1) Kural korunur: veri şekilleri düz kalır, 3B yalnız taşıyıcı sahne, model ve tasarım bilgisinde kullanılır. (2) Üslup Z için kural gevşetilir: veri yüksekliği basılı sayının ve 2B ikizin yanında, tek dimetrik eksende gerçek uzunlukla çizilir, denge kapısının `3b_veri` maddesi bu üslupta gerekçeli muafiyete açılır (motor değişikliği gerekir). (3) Karma: makale gövdesinde veri şekilleri düz, ek dosyada ya da kapak görselinde 3B kabartma sürümleri.

Öneri: Seçenek 3, çünkü dergi okuru değeri uzunluk ve renkten doğru okumalı, kullanıcının "komple 3B" beklentisi de gövde dışındaki görsellerde ve bütün şematiklerde karşılanabilir; seçenek 2 skill kuralını bir üslup için delerek bütün kataloğun veri dürüstlüğü ilkesini zayıflatır.

Cevap (ana oturum, 08.11.2026; kullanıcının 07.11 sözü "komple özgün ve 3 boyutlu yeni şekillerle" bağlayıcı sayıldı): Seçenek 2'nin sınırlı biçimi, yalnız ikinci makale (manuscript_v2) için. Veri şekilleri 3B sahnede kurulur; ölçülen değer her zaman düz bir ikiz kodlamayla da okunur (hücre rengi, basılı sayı ya da düz yüzeyde uzunluk), yükseklik kullanılıyorsa tek dimetrik eksende gerçek uzunlukla ve ikiz kodlamayla aynı şekilde çizilir; altyazı hangi kodlamanın değer taşıdığını söyler. Denge kapısının 3b_veri maddesi Üslup Z'de bu koşula bağlı gerekçeli muafiyet alır (muafiyet kanıt dosyasına yazılır). Asıl makale ve 17 kurulu şekil değişmez. OZGUN ayrışma istisnası kabul; ayrışma raporu yine üretilir (78/78).

## K8. Çürütme zincirinde B bloğunun (V-scr+, doğruluğu eşlenmiş sıfırdan ViT-Tiny) kırpılmış çekişmeli eğitimi

Durum (09.11.2026, ana oturum): Ek ön kayıt (`raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md`, §15) tohum başına 5 saatlik duvar saati sınırını temiz ve çekişmeli aşamaların toplamı olarak koyar ve yeniden başlatma kesintisini bu süreye sayar. GPU öteki projelerle paylaşıldığı için temiz aşama beklenen 45 dakika yerine 2,3 saat sürdü; ayrıca 08.11'de konteynerin dışarıdan durdurulması ve PC'nin yeniden başlatılması ilk tohumun süresinden 2,3 saat yedi. Sonuç: iki tohumun temiz eğitimi tamamlandı ve manipülasyon eşiğini geçti (en iyi doğrulama doğruluğu 91,45 ve 91,1; eşik 88,0; `results/q1/curutme_2026-11-08/V_scrp_240{1,2}_manip.json`), ama çekişmeli eğitim süre sınırına takıldı: tohum 2401'de seçilen epok 2, tohum 2402'de 31 (`V_scrp_240{1,2}_sure_siniri.json`, durum SURE_SINIRI). Ön kayıt kuralı gereği zincir bu kırpılmış kontrol noktalarıyla devam etti; D bloğu ve çözümleme bu modelleri "kırpılmış olabilir" işaretiyle kullanacak.

Sorun: B bloğunun amacı temiz doğruluğu ResNet'e eşlenmiş bir ViT'nin benzerlik satırını ölçmekti; 2 ve 31 epokluk çekişmeli eğitim, 80 epoklu ötekilerle karşılaştırılabilir değildir. Bu hâliyle B'nin sonucu "kırpılmış model" uyarısıyla raporlanabilir ama H1'in doğruluk karıştırıcısı sorusunu (B1-03) kapatamaz.

Seçenekler: (1) Sonuç olduğu gibi raporlanır, B "yetersiz eğitim, karar yok" diye yazılır. (2) GPU boş olduğunda iki tohumun çekişmeli aşaması kayıtlı temiz kontrol noktalarından, aynı komutla ve yalnız çekişmeli aşamaya 5 saat tanıyarak yeniden koşulur; bu, ön kayıttan açık bir sapma olarak (gerekçe: paylaşımlı GPU ve kesinti, tohumun kendisi değil) ONKAYIT_SAPMALAR kaydına yazılır, kırpılmış ve tam sonuçların ikisi de raporlanır, ön kayıt gövdesi değişmez.

Öneri: Seçenek 2, çünkü kırpılma deneyin tasarımından değil ortamın yük durumundan geldi ve iki sonucu yan yana vermek hiçbir şeyi saklamaz; yalnız tam sonucu vermek ise sapmayı gizlerdi.

Cevap (kullanıcı, 03.12.2026): Seçenek 2, yeniden koşu; koşunun ofis makinesinde (ikinci makine, RTX 5060 Ti 16 GB) yapılması istendi. Temiz kontrol noktaları o makinede bulunmadığı için B orada baştan, bağımsız bir tekrar olarak koşuldu; ön kaydı sonuç görülmeden `results/q1_research/ONKAYIT_SAPMALAR.md` dosyasının 03.12.2026 bölümüne yazıldı. Sonuç: yer denetimi geçti, pilot temiz aşamayı 83 epokta kilitledi, iki tohum da manipülasyon eşiğinin altında kaldı (en iyi doğrulama 83,05 ve 81,55; eşik 88,00; `results/q1/curutme_2026-11-08/ofis_B/V_scrp_ofis_s240{1,2}_manip.json`). Kural gereği çekişmeli aşama başlamadı ve tekrar kestirim üretmedi.

Cevap (kullanıcı, 24.12.2026; sözleri "yeni eğitim başlatma" ve "gpu kullanmadan veya çok minimize kullanım hakkı vererek bütün kalan işleri planla ve sırayla bitir"): Yeni eğitim başlatılmaz; 03.12.2026'da bitmiş olan ikinci makine tekrarı bu karardan önceye aittir. Çekişmeli aşama kayıtlı temiz kontrol noktalarından yeniden koşulmaz; B bloğu kırpılmış kontrol noktalarıyla (tohum 2401 seçilen epok 2, tohum 2402 seçilen epok 31) olduğu gibi raporlanır, kırpılma ve nedeni (paylaşımlı GPU ile 08.11 kesintisi) sapma kaydına ve makalenin Sınırlılıklar bölümüne yazılır. Bu iki model G bloğunun regresyonuna da girdiği için aynı uyarı G'nin okumasına da düşülür. İleride GPU boşaldığında ana makinede, kayıtlı temiz kontrol noktalarından yeniden koşu istenirse bu yol ayrı bir sapma kaydıyla açıktır. Bu cevap 24.12.2026'da önce 03.12 kararından ve ofis tekrarından habersiz, "Seçenek 1" diye yazılmış, aynı gün düzeltilmiştir.

## K9. Başlık ile G bloğunun hükmü arasındaki gerilim

Soru: "Less a Weak Source than a Different One" başlığı değişsin mi?

Kanıt: G bloğunda benzemezlik ön kayıt kuralına göre büyük ölçüde gürbüzlük düzeyiyle açıklanır (`raporlar/curutme_2026-11-08/01_karar_tablosu.md` bölüm 8). Ön kayıt G için başlık değişikliği istemez, A bloğunun kuralı başlığı korur; başlık bildiri, kapak mektubu ve açık depo adıyla bağlıdır.

Seçenekler: (1) Başlık kalır, sınırlar özet ve gövdede yazılır. (2) Başlık daraltılır.

Cevap (kullanıcı, 24.12.2026; sözü "başlık kalsın"): Seçenek 1.

## K10. Yeni şekil takımının asıl makaleye geçmesi

Soru: Üslup H ile yeniden çizilen 19 şekil (`paper/figures_v3`) asıl makalede eski takımın yerini alsın mı?

Cevap (kullanıcı, 24.12.2026; sözü "yeni şekiller asıl makaleye geçsin"): Evet. Uygulandı (kayıt 7307c50); eski takım `paper/figures` altında değişmeden durur, `paper/manuscript_v3` arşiv kopyasıdır.

## K11. Sayfa sınırı (K3 ile bağlı)

Durum: Kullanıcı 24.12.2026'da "sayfa sınırını 32'ye çek" dedi; PDF render kapısının üst sınırı 30'dan 32'ye çekildi (kayıt 35316dc). İngilizce makale tam 32 sayfadır, Türkçe ayna 34 sayfadır ve kapı onu denetlemez. K3'teki kısaltma sorusu açıktır: yöntem bölümündeki tekrarlar kısaltılırsa yer açılır; şu hâliyle metne tek cümle eklemek kapıyı düşürebilir.

Cevap (kullanıcı, 25.12.2026; sözü "birazcık uzun olmuş, gereksiz unsurları çıkarma şansın var mı", "şekillerden feragat etmeyelim", "birleştirilebiliyorsa bu şekilde yaparak kısaltabilirsin"): Kısaltıldı. İngilizce 26 sayfa (ana metin 22. sayfada biter), Türkçe 28 sayfa; 19 şekil birleştirilerek 16 oldu, hiçbiri ek dosyaya gitmedi. Kapı sabiti 32'de bırakıldı. Dış modellerden biri hâlâ 17-19 sayfa öneriyor; kapak mektubunda uzunluk gerekçesi var.

## K12. İkinci ön kayıt ekinin kayıtlarının açık depoya eklenmesi

Soru: İkinci ekin (08.11.2026) kayıt metni, sonuç kayıtları, betikleri ve 07.11.2026 keşifsel çözümlemeleri gönderimden önce açık depoya (cnn-vit-robustness-protocols) eklensin mi?

Kanıt: Makalenin veri erişimi paragrafı (`paper/manuscript/main.tex`) ve beyanların 2. maddesi bugün bu kayıtların o sürümde olmadığını yazar. R224-SWSL kontrol noktaları CC BY-NC 4.0 lisansı nedeniyle dağıtılamaz; türetilmiş sayılar dağıtılabilir.

Seçenekler: (1) Gönderimden önce eklenir, paragraf ve beyan genişletilir. (2) Olduğu gibi gönderilir, kayıtlar hakem sürecinde eklenir.

Öneri: Seçenek 1, çünkü ikinci ekin hükümleri özete girmiştir ve hakem kayıtları görmek isteyecektir.

Cevap (kullanıcı, 25.12.2026; sözü "evet, ikinci ek kayıtlarını açık depoya ekle"): Seçenek 1. Uygulama: veri erişimi paragrafı, beyanlar, kapak mektubu ve kontrol listesi güncellendi (kayıt 5b2b3a2). Açık deponun ikinci sürümü yerelde hazır (`teslim/acik_depo/cnn-vit-robustness-protocols`, kayıt 328703c, ilk sürümün üstüne ikinci kayıt; 2.715 dosya, 89 MB). İçerik: ikinci ekin kayıt metni, sapma kayıtları, hücre tabloları, dondurulmuş betikleri, hüküm tablosu ve çözümleme çıktıları, 7 Kasım keşifsel çözümlemeleri ve üç terimli ayrışım, güncel föy, ilk iki kayıtlı aşamanın örnek bazındaki kayıtları (yaklaşık 61 MB; makale bunların depoda olduğunu söylüyordu, ilk sürümde yoktu), şekil veri ve kanıt dosyaları. Dışarıda: ikinci ekin örnek bazındaki kayıtları (160 MB), kontrol noktaları. Kullanıcı 25.12.2026'da "gönder" dedi; ikinci sürüm aynı gün gönderildi ve adresin 200 döndüğü, ikinci ek belgelerinin ve föyün (özel depodakiyle aynı özetle) erişilebildiği doğrulandı.

## K13. Yapay zekâ kullanım beyanı ile yazar katkı beyanının örtüşmesi

Soru: Teşekkür bölümündeki yapay zekâ beyanı (aracın bütün bölümlerde metnin taslağına ve revizyonuna, ayrıca çözümleme ve doğrulama betiklerine yardım ettiği) ile yazar katkı beyanındaki "Writing - original draft" ve "Software" kalemleri bugünkü hâliyle mi kalsın?

Kanıt: Dış modellerden biri (MiniMax, 25.12.2026) örtüşmenin açıklanmadığını yazdı; öteki iki üye beyanları uyumlu buldu (`raporlar/konsey_dis_2026-12-25/02_teyit_derleme.md`, T11). Derginin kuralı gereği beyana sistem atfı eklendi (kayıt 5b2b3a2); beyanın metni değiştirilmedi.

Seçenekler: (1) Olduğu gibi kalır. (2) Beyana, tasarımın, deneylerin, sonuçların ve son metnin sorumluluğunun yazarlarda olduğunu söyleyen cümleye ek olarak katkı kalemleriyle ilişkiyi açıklayan bir cümle eklenir.

Öneri: Seçenek 1, çünkü beyan sorumluluğu zaten yazarlara bağlıyor ve iki üye uyumlu buldu; hakem isterse seçenek 2 hakem yanıtında yapılır.

Cevap:

## K14. Yayın yönetmenine uzunluk ön sorusu

Soru: Dergi 20 sayfanın altını öneriyor ve daha uzun makaleleri kısaltma ya da yazılı gerekçe için geri çevirebiliyor; 26 sayfalık makale için gönderimden önce yayın yönetmenine ön soru yazılsın mı?

Kanıt: `paper/submission/pre_submission_checklist.md` içinde açık madde; kapak mektubu uzunluğu üç cümleyle gerekçelendiriyor (ana metin 22. sayfada biter, üç kayıtlı aşama, olumsuz sonuçların tam raporu, 16 şekil).

Seçenekler: (1) Ön soru yazılmaz, kapak mektubundaki gerekçeyle gönderilir. (2) Önce ön soru yazılır.

Öneri: Seçenek 1, çünkü gerekçe kapak mektubunda duruyor ve geri çevrilirse kısaltma hakem sürecinden önce yapılabilir.

Cevap:

## K15. İkinci yazarın son sürüme onayı

Durum: Kullanıcı 25.12.2026'da makaleyi okuduğunu ve danışmanının da onayladığını söyledi (sözü "hocam da onayladı"). O onay 32 sayfalık sürüme aittir; aynı gün makale kısaltıldı, içerik düzeltmeleri işlendi ve veri erişimi beyanı değişti. Kontrol listesinin 0. bölümü ikinci yazarın gönderilen sürüme yazılı onayını yükleme ön koşulu sayıyor (K4 ile birlikte: biyografi bilgisi ve fonlama teyidi).

Cevap: (bekliyor; son PDF ikinci yazara gönderilecek)
