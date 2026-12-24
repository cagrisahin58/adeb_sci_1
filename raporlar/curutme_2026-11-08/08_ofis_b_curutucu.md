# Ofis B tekrarı çürütücü raporu (24.12.2026)

Bu dosya, 03.12.2026 tarihli ofis B tekrarının kayıtlara, föye, makaleye ve gönderim malzemelerine işlenmesini okuyan bağımsız çürütücünün (opus-curutucu, salt okur, tek okuma) raporunu taşır. Çürütücü dosya değiştirmemiş, raporu son mesajında döndürmüş, kaydı kolun yöneticisi yapmıştır. Satır numaraları çürütücünün okuduğu andaki (düzeltme turundan önceki) dosyalara aittir.

## 1. Hüküm

Hüküm "düzeltilmeli" olmuştur. Sayıların, tarihlerin ve sürümlerin hepsi kaynağında çıkmış, yanlış rakam bulunmamıştır. Bir major eksik ve altı minor bulgu yazılmıştır.

| No | Şiddet | Yer | Bulgu | Önerilen düzeltme |
|---|---|---|---|---|
| 1 | major | `paper/manuscript/sections/04_experiments.tex:606`, `03_methodology.tex:311`; TR karşılıkları | Ana makinedeki iki koşunun aynı eşiği geçtiği (91,45 ve 91,10; 200 epok; föy M14.2 satır 2724-2725) makalede yazmıyor ve eşik ilk kez burada, tanımsız geçiyor; okur özgün koşuların da eşik altında kaldığını sanabilir. 83 epokun nedeni de yazılmamış: sayı, ekin §6'sındaki kayıtlı temiz aşama süre bütçesinden çıkar; 03.12 kaydı yalnız tohum başına 5 saatlik sınırı kaldırmış, bu bütçeyi korumuştur. "Süre sınırı uygulanmadı" ile 83 epok yan yana çelişki gibi okunuyor. | Eşiğin tanımı, özgün koşuların eşiği geçtiği ve 83'ün kayıtlı bütçeden çıktığı eklensin; farkın nedeni olarak epok sayısı gösterilmesin. |
| 2 | minor | föy M16 girişi, `01_karar_tablosu.md:108`, json `ofis_tekrari` | 03.12 kaydı ve ek §15 koşu sonrası çıktıların "sapma sonrası" diye işaretlenmesini ister; M16'da ve karar tablosunun ofis bölümünde işaret yok. | "SAPMA SONRASI (K8, 03.12.2026)" üç yere |
| 3 | minor | `paper/submission/cover_letter.tex:68`, `declarations.txt:78-86` | Mektup "and three deviations" ile bitiyor, tekrarın sapma olduğunu söylemiyor; beyan "recorded separately" diyor, makale "a further, separate deviation". | ifadeler eşitlensin |
| 4 | minor | `04_experiments.tex:606`, `05_discussion.tex:65`, mektup, beyan, TR | "independent repeat": tekrar aynı iki tohumu, aynı kodu ve tarifi kullanıyor; bağımsız olan baştan eğitim ve ayrı makine. | "from scratch, with the same two seeds" |
| 5 | minor | `BEKLEYEN_KARARLAR.md:101`, `01_karar_tablosu.json:512` | "Ana makinede yeniden koşu yok": kullanıcının "yeni eğitim başlatma" sözü makine ayrımı yapmıyor; metin kararı daraltıyor. | "Yeni eğitim başlatılmaz; 03.12'de bitmiş tekrar bundan önceye aittir" |
| 6 | minor | `ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md:73` | "koşunun başlangıcı 10:13:45 UTC" pilotun başlangıcıdır; yer denetiminin koşu saati belgeli değildir. | cümle buna göre düzeltilsin |
| 7 | minor | `04z_computational.tex:15`, TR `04z_hesaplama.tex` | "all registered blocks ran on an RTX 5090": aynı alt bölüm B tekrarının RTX 5060 Ti'de koştuğunu söylüyor. | "except the repeat of block B described below" |

## 2. Doğrulananlar

49 hücre, 0,21 ve 0,06 puan, 0,9924, 75,3 s, 83 ve 200 epok, 83,05 ve 81,55, 88,00, donanım ve yazılım sürümleri JSON dosyaları, 03.12 kaydı ve föy M16 ile aynıdır; makaledeki FOY yorumu (3205, 3207, 3216, 3217, 3221) doğru satırları göstermektedir. Föyün ilk 3177 satırında yalnız 2572. satır değişmiştir; M13, M14 ve M15 başlıkları yerindedir (2377, 2665, 2898) ve `paper` altında 2572'ye atıf yoktur. M16 sayıları dosyadan okumaktadır; betik farkı yalnız eklemedir, M14 ve M15 koduna dokunulmamıştır. Ön kaydın yazar tarihleri 12:54:13 ve 12:57:32 (+0300), pilot 13:13:45 (+0300) tarihlidir; ikinci kayıt ölçüte dokunmamıştır. B her yerde betimsel ve hükümsüzdür; tekrarın H1'i ya da karıştırıcı sorusunu desteklediği veya çürüttüğü ima edilmemekte, başarısızlığa kanıtsız neden yazılmamakta, çekişmeli aşamanın koşmadığı açıkça söylenmektedir. 24.12 kaydındaki "yinelenmedi" cümlesi düzeltilmiş ve ilk hâlin 03.12 kaydından habersiz yazıldığı belirtilmiştir; S1-S3 ve K2-K7 değişmemiş, kullanıcının tırnaktaki sözleri harfiyen aynıdır. Karar tablosunun json'u geçerlidir ve md ile aynı şeyi söylemektedir. Dört bölüm dosyası çifti iki dilde aynı içeriği taşımaktadır. Özet, başlık ve `highlights.txt` değişmemiş, beyanda yalnız 3. madde değişmiştir. EN 32, TR 34, mektup 2 sayfadır; tanımsız atıf yoktur; paragraf taşması yalnız EN `main.tex:146` satırındaki eski 9,27 pt'dir. Korunan yollarda izlenen değişiklik yoktur. `scripts/kapilar.sh` çürütücünün koşusunda on kapıdan geçmiştir (render 32 sayfa).

## 3. Bakılamayanlar

Yer denetiminin gerçek koşu saati belgeli değildir; git yazar tarihleri de yerel saate dayanır, dışarıdan onaylı değildir. Kullanıcının 03.12.2026 seçimi yalnız kayıtlardan bilinmektedir, özgün sözü depoda yoktur. Föy betiği koşulmamış, M16 değerleri JSON'larla karşılaştırılmıştır. EN günlüğündeki sayfa çıktısı sırasındaki taşma uyarılarının HEAD derlemesinde de bulunup bulunmadığı karşılaştırılmamıştır.
