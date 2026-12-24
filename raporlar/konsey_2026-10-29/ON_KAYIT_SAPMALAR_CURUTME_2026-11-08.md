# Sapma kaydı: çürütme zinciri ek ön kaydı (08.11.2026)

Bu dosya, dondurulmuş `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md` ekinin (dondurma commit'i a65507f, 2026-11-08 17:51:23 +0300) §15'inde istenen sapma kaydıdır. Ek dondurulduğu için ona dokunulmamış, kayıt 24.12.2026'da ayrı bir dosyaya yazılmıştır. Kayıtlar zincirin kendi izlerinden çıkarılmıştır: `results/q1/curutme_2026-11-08/zincir_durum.tsv` (aşağıda "tsv"), `logs/curutme_2026-11-08/zincir.log` (aşağıda "zincir.log") ve aynı klasördeki adım günlükleri. Saatler UTC'dir. Zincirin iki yeniden başlatması vardır (08.11 ve 09.11); günlüklerde üçüncü bir yeniden başlatma izi yoktur.

Ekin §16'sında özeti verilen 21 dosya 24.12.2026'da yeniden denetlenmiş, hepsinin SHA-256 değeri aynı çıkmıştır. Kod düzeltmesi nedeniyle yeniden koşulan blok yoktur.

## 1. Sapmalar

| No | Tarih (UTC) | Blok | Ne oldu | Etkisi | Kanıt |
|---|---|---|---|---|---|
| S1 | 2026-11-08 16:23:19 | A | A:matris adımı 3600 s sınırına takıldı (çıkış kodu 124) ve ön kayıtta tanımlandığı gibi bir kez yinelendi; yineleme 17:03:21'de başladı, 17:07:50'de bitti. | Sonuca etkisi görülmedi: bitmiş hücreler `--skip-existing` ile korundu, eksikler aynı ayarla tamamlandı. Yavaşlamanın nedeni bilinmiyor; zaman aşımı anında boş GPU belleği 8842 MiB idi, yani GPU başka işlerle paylaşılıyordu. | tsv:6-7; zincir.log:17-20, 24-25; A.log:3, 466 |
| S2 | 2026-11-08 17:09:35 ile 19:29:46 arası | B, tohum 2401 | Konteyner kod 137 ile durdu, PC yeniden başlatıldı, zincir 19:29:46'da yeniden açıldı. Kesinti 8411 s sürdü ve ön kayıt gereği tohumun 18000 s'lik süresine sayıldı. Çekişmeli aşamaya betiğin 600 s'lik taban süresi kaldı; aşama 2. epokta kesildi (seçilen epok 2). | Bu, §15'te sapma sayılan durumdur (kesintinin bir tohumun AT aşamasını kırpması). V_scrp_s2401 yakınsamış bir model değildir; bu modeli kullanan sonuçlar (B, D, G) §4'te işaretlenmiştir. | zincir.log:35-37, 46, 51-52, 57-59; tsv:12, 16, 18; `V_scrp_s2401_sure_siniri.json`; `B_V_scrp_s2401_at.log`:15-19 |
| S3 | 2026-11-08 ve 2026-11-09 | B, C1; aynı modeller üzerinden C2'nin etkileşimi, D ve G | Tohum sınırı metinde temiz ve AT aşamalarının toplamı için yazılmıştır. Dondurulmuş betik AT'nin kalan süresini GPU beklemesinden önce hesaplar, kalan süre 600 s'nin altındaysa 600 s verir. Bu yüzden üç tohumun toplam süresi (günlük saatine göre) sınırı aştı: V_scrp_s2401 19301 s ve V_scrp_s2402 19742 s (sınır 18000 s), V_IN21k_s2501 14534 s (sınır 13320 s). | V-scr+ tohumlarında aşım AT'yi kısaltmadı, uzattı. V_IN21k_s2501 sınır kesin uygulansaydı yaklaşık 37. epokta kesilirdi (süreden orantıyla kestirim); seçilen epoğu 22 olduğundan seçilen kontrol noktası değişmezdi. | `scripts/curutme_zincir.sh`:295-299; zincir.log:35, 57-58, 60, 73-74, 76, 90-91; `C1_V_IN21k_s2501_at.log`:78-79, 141 |

S3 için karar: betiğin davranışı dondurma anında betikte yazılıydı, bu yüzden "sapma değil" okuması da mümkündür. Metindeki sınır aşıldığı için daha katı okuma seçilmiş ve sapma olarak yazılmıştır; hiçbir hüküm bu seçime bağlı değildir.

Süreler günlük saat damgalarından hesaplanmıştır ve 09.11'de 00:49'dan sonrası için yaklaşıktır. Bu saatten sonra 60 saniyelik bekçi yoklamaları günlükte 59 saniye görünmekte (zincir.log:68-69), 9653 saniyelik zaman aşımı da günlük saatine göre 9449 saniyede dolmaktadır (zincir.log:73-74). Günlük saatinin yaklaşık %2 yavaş ilerlemesinin nedeni bilinmiyor; bu fark sınırın aşıldığı sonucunu değiştirmez.

## 2. Önceden yazılmış sonuçlar (sapma değildir)

| Tarih (UTC) | Blok | Ne oldu | Etkisi | Kanıt |
|---|---|---|---|---|
| 2026-11-09 03:59:33 | B, tohum 2402 | Tohum sınırı doldu; AT 34. epoktan sonra kesildi, seçilen epok 31, "kırpılmış olabilir" işareti yazıldı. Bu tohumda kesinti yoktur; sınırın dolmasında paylaşımlı GPU'nun payı vardır (süre dökümü aşağıdadır). | §15'e göre sınırın dolması önceden yazılmış sonuçtur; koşu dışlanmaz. Sabır sayacı dolmamıştı, dolayısıyla daha uzun eğitimin sonucu bilinmiyor. | zincir.log:73-75; tsv:21; `V_scrp_s2402_sure_siniri.json`; `B_V_scrp_s2402_at.log`:105-114 |
| 2026-11-08 22:30:29 | B, tohum 2401 | Aynı tohumda sınırın dolmasının kendisi önceden yazılmış sonuçtur; sapma olan, kırpmanın kesintiden doğmasıdır (S2). | S2 ile birlikte okunur. | zincir.log:58-59; tsv:18 |
| 2026-11-08 21:59:29 ve 2026-11-09 00:49:38 | B | Manipülasyon denetimi iki tohumda da geçti (91,45 ve 91,10; eşik 88,00). | İki tohumun AT aşaması başladı. | tsv:17, 20; `V_scrp_s2401_manip.json`; `V_scrp_s2402_manip.json` |
| 2026-11-09 | C1, C2 | AT çöküş kuralı dört koşuda da tetiklenmedi; dört koşu erken durdurmayla bitti (42, 40, 46 ve 36 epok). | Yeniden eğitim gerekmedi. | tsv:26, 29, 34, 37; `C1_V_IN21k_s2501_at.log`:141; `C1_V_IN21k_s2502_at.log`:135; `C2_R224_SWSL_s1501_at.log`:153; `C2_R224_SWSL_s1502_at.log`:123 |

Kırpılmanın iki nedeni vardır: paylaşımlı GPU ve kesinti. Aşağıdaki süreler `_baslangic_epoch.txt` ile zincir.log saatlerinden hesaplanmıştır; 09.11 00:49'dan sonrası için yaklaşıktır.

| Kalem (s) | Tohum 2401 | Tohum 2402 | Kanıt |
|---|---|---|---|
| Kesintiden önceki temiz koşu | 47 | 0 | zincir.log:35-36 |
| 08.11 kesintisi | 8411 | 0 | zincir.log:36-37 |
| Temiz aşama öncesi GPU belleği beklemesi | 1861 | 2520 | zincir.log:47-51; 60-65 |
| Temiz aşama | 7122 | 5827 | zincir.log:51-52; 65-66 |
| AT öncesi GPU belleği beklemesi | 1260 | 1946 | zincir.log:54-57; 68-73 |
| AT aşaması | 600 | 9449 | zincir.log:57-58; 73-74 |
| Toplam | 19301 | 19742 | sınır 18000 |

Tohum 2402'de GPU belleği beklemesi toplam 4466 s'dir. Bunun ilk 2520 saniyesi AT bütçesini azaltmıştır; AT öncesindeki 1946 s betikte bütçeden düşülmediği için (S3) AT'yi kısaltmamıştır. Temiz aşama da pilotun öngördüğünden 2,0 kat uzun sürmüştür. Bekleme ve yavaşlama olmasaydı eğitimin nerede duracağı bilinmiyor.

## 3. Sonucu değiştirmeyen kayıtlar

| Tarih (UTC) | Blok | Ne oldu | Etkisi | Kanıt |
|---|---|---|---|---|
| 2026-11-08 17:08:48 | B | Pilot paylaşımlı GPU'da koşmadı (`gpu_paylasimli: false`, öncesinde kullanım %0). Epok süresi 14,3 s ölçüldü, E_temiz 200 olarak kilitlendi. | Paylaşımlı pilot sapması oluşmadı ve temiz tarif 200 epokla uygulandı. Gerçek temiz aşamalar epok başına 35,6 s (tohum 2401) ve 29,1 s (tohum 2402) sürdü, yani pilottan 2,0 ile 2,5 kat yavaştı; bu, ekin §14'ünde beyan edilen paylaşımlı GPU sınırlılığıdır. | `B_pilot.json`; zincir.log:32-34; `B_V_scrp_s2401_temiz.log`:510; `B_V_scrp_s2402_temiz.log`:484 |
| 2026-11-08 19:29:46 | B, tohum 2401 | İlk yeniden başlatma. Temiz aşama kayıtlı 1. epoktan sürdürüldü ve 200 epoğa tamamlandı. | Temiz aşama tamdır; bölünmüş koşunun kesintisiz koşuyla aynı olup olmadığı sınanmadı. | zincir.log:36-37; `B_V_scrp_s2401_temiz.log`:24, 41, 510 |
| 2026-11-09 17:05 ile 22:30:05 arası | B1-09 | PC kapatıldı, zincir PGD-50 adımında kesildi ve 22:30:05'te ikinci kez yeniden başlatıldı. ε = 4/255 ve ε = 16/255 matrislerinin bütün hücreleri mevcut bulunup atlandı; PGD-50'de 20 kaynağın 10'u önce, 10'u sonra hesaplandı. | Tohum süresi yoktur, sonuca etkisi görülmedi. Kapanmanın tam saati bilinmiyor; son yazılan hücre dosyasının zamanı 17:05:17'dir. | zincir.log:160-162, 179-184; tsv:60, 68-71; `B1-09.log`:1041, 1062-1084, 1110-1123 |
| 2026-12-24 | B | Kullanıcı K8 kararıyla yeni eğitim başlatılmamasını istedi. Kırpılmış iki V-scr+ koşusu yinelenmedi. | Ön kayıt akışından ayrılış yoktur; B kırpılmış durumuyla raporlanır. İleride yapılacak bir yeniden koşu ayrı bir sapma kaydı gerektirir. | `BEKLEYEN_KARARLAR.md`, K8 ve cevabı |
| 2026-12-24 | G | Ön kayıtlı olmayan, keşifsel bir yineleme yapıldı: G, iki V-scr+ modeli dışlanarak yeniden hesaplandı (yalnız CPU). | Ön kayıtlı hüküm değişmez; çıktı `KESIFSEL_ON_KAYITLI_DEGIL` alanını taşır ve hüküm için kullanılmaz. | `results/q1/curutme_2026-11-08/kesif_G_vscrp_dislanmis.json` |

## 4. Sapma sonrası sayılan sonuçlar

§15 ayrılışı içeren her sonucun işaretlenmesini ister ve etkisiz sapmalar için istisna tanımaz. Aşağıdaki tablo işareti ve ayrı olarak hükme etkisini verir.

| Blok | Sapma sonrası | Kayıt | İşaretin kapsamı | Hükme etkisi | Dayanak |
|---|---|---|---|---|---|
| A | evet | S1 | 22 modelli birincil sonuç ve aynı hücreleri kullanan 28 modelli yineleme | yok | Aynı komut yinelendi, bitmiş hücreler korundu (A.log:3, 466); ham kayıtlardan bağımsız hesap tutuyor (`results/q1/curutme_2026-11-08/bagimsiz_hesap.json`). |
| B | evet | S2, S3 | bütün nicelikler | bilinmiyor | Blok zaten betimseldir; süre sınırının eşleşme koşullarına etkisi ölçülmedi. |
| C1 | evet | S3 | V_IN21k_s2501 modelini içeren iki nicelik | yok | Seçilen epok 22; sınır kesin uygulansaydı kesilme yaklaşık 37. epokta olurdu. |
| C2 | evet | S3 | yalnız ölçek etkileşimi; σ(R224-SWSL) − σ(R224-IN) etkilenmez | yok | C1 ile aynı: V_IN21k_s2501'in seçilen kontrol noktası değişmezdi. |
| D | evet | S2, S3 | V_scrp_s2401, V_scrp_s2402 ve V_IN21k_s2501 maskeleme satırları; 28 modelli Mantel sınaması | yok | Üç modelin farkı 3,70, 3,80 ve 2,90 puan, eşik 10 puan (`D_maskeleme.json`). |
| G | evet | S2, S3 | regresyon, temiz CKA ve PGD CKA Mantel sınamaları | yok | V-scr+ çıkarılınca artık farkı aynı bölgede kalıyor (`kesif_G_vscrp_dislanmis.json`, keşifsel); V_IN21k_s2501 için C1 dayanağı geçerli. |
| B1-09 | hayır | - | - | - | 09.11 yeniden başlatması tohum süresine girmez, zaman aşımı yinelemesi yoktur. |
| B1-18 | hayır | - | - | - | Sapma kaydı yoktur. |

## 5. Kanıt dosyalarının durumu

Bu kayıtta anılan bazı günlükler git'te izlenmez, çünkü 1 MiB sınırının üstündedir: `B_V_scrp_s2401_temiz.log`, `B_V_scrp_s2402_temiz.log`, `B_V_scrp_s2402_at.log`, `C1_*.log` ve `C2_*.log`. Bunlar yalnız çalışma kopyasında, `logs/curutme_2026-11-08/` altındadır.
