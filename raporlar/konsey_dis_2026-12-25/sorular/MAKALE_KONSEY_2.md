# Makale denetimi, ikinci aşama (tur etiketi MAKALE2)

Bu görev dosyası üç ayrı dış modele aynen verilmiştir. Her model bağımsız çalışır ve kendi kararını yazar. Yollar depo köküne görelidir. Kısa adın, sana verilen istem satırında yazılıdır (`codex-gpt-6`, `antigravity-gemini-4-neon` ya da `minimax-m4`); aşağıda `<kısa-ad>` olarak geçer.

## Durum

Bir dergi makalesi gönderime hazırlanıyor. Hedef dergi IEEE Access. Konu: CIFAR-10, CIFAR-100 ve ImageNetV2 üzerinde çekişmeli eğitilmiş (adversarially trained) evrişimli ağlar (CNN) ile görüntü dönüştürücüleri (ViT) arasında çekişmeli örneklerin aktarımı (transfer), aktarım oranlarının üç terime ayrıştırılması ve ön kayıtlı, yani önceden yazılıp dondurulmuş sınamalar.

Makale bir ilk denetimden geçti ve revize edildi. Bugünkü hâli 26 sayfa, 16 şekil, 14 tablo ve 92 kaynaktır; ana metin 22. sayfada biter. İlk denetimde sen de bir yanıt yazdın. O yanıt, makalenin senin okuduğun sürümüne aittir; satır, şekil ve tablo numaraları o günden beri değişmiş olabilir. Revizyonda verilen kararlar numaralı bir listede toplandı (T1-T16). Bu aşamada kararları ve makalenin bugünkü hâlini denetleyip kendi kararını yazacaksın. Bir karara katılmak da katılmamak da geçerli bir sonuçtur.

## Malzeme

- Karar listesi: `raporlar/konsey_dis_2026-12-25/sorular/MAKALE_KONSEY_2_KARARLAR.md`. Dosyaların SHA-256 özetleri de oradadır.
- Kendi birinci aşama yanıtın: `raporlar/konsey_dis_2026-12-25/yanitlar/` altında adında kendi kısa adın geçen `MAKALE1_` ya da `MAKALE1G_` ile başlayan dosya.
- Derlenmiş makale: `paper/manuscript/main.pdf` (26 sayfa).
- Kaynak: `paper/manuscript/main.tex` (özet, anahtar kelimeler, veri erişimi, teşekkür) ve `paper/manuscript/sections/` altında `01_introduction.tex`, `02_related_work.tex`, `03_methodology.tex`, `04_experiments.tex`, `04z_computational.tex`, `05_discussion.tex`, `06_conclusion.tex`, `07_appendix.tex`. Kaynakça: `paper/manuscript/references.bib`.
- Şekiller: `paper/figures_v3/` altında makalenin kullandığı 16 şekil, basılı sırayla: `fig1_study_overview.png`, `fig2_design_recipe.png`, `fig3_decomposition_schematic.png`, `fig4_panel_members.png`, `fig5_registry_map.png`, `fig7_source_gap_split.png`, `fig8_similarity_matrix.png`, `fig9_cells_interaction.png`, `fig10_attack_side.png`, `fig11_gradient_alignment.png`, `fig12_estimates_forest.png`, `addendum_sigma_omega.png`, `fig14_protocol_sets.png`, `fig15_spread_clean_gap.png`, `fig16_epsilon_sweep.png`, `fig17_feature_degradation.png`. Dosya adındaki numara basılı şekil numarasıyla aynı olmayabilir. Klasördeki öteki dosyalar makalede kullanılmıyor.
- Sayıların kaynağı: `results/C1_REFERANS_FOYU.md`. Kaynak dosyalardan betikle üretilen başvuru föyüdür. Makalenin `.tex` dosyalarındaki `% FOY:bölüm:satır` biçimli yorumlar, yorumun altındaki sayıları bu dosyanın satırlarına bağlar (örnek: `% FOY:M9.5:1587,1588` föyün 1587. ve 1588. satırlarını gösterir). Föyün M17 bölümü (3229. satırdan başlar) revizyonda eklendi.
- Ön kayıt belgeleri: `raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md`, `raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md`, `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md`.
- Sapma kayıtları (ön kayıttan ayrılan noktaların kaydı): `raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md` ve `results/q1_research/ONKAYIT_SAPMALAR.md`.
- Gönderim malzemeleri: `paper/submission/cover_letter.tex`, `paper/submission/highlights.txt`, `paper/submission/declarations.txt`.

İnceleme malzemesi bu listedir. `raporlar/konsey_2026-10-29/` klasöründe yalnız yukarıda adı verilen dört belge malzemedir.

## Çalışma sırası

1. Önce derlenmiş makaleyi (PDF) baştan sona, bir hakemin okuyacağı gibi oku. Karar listesini açmadan, bugünkü hâl için ilk hükmünü kısa notlar olarak kendi çalışma klasörüne yaz.
2. Sonra karar listesini ve kendi birinci aşama yanıtını aç; kaynak dosyalara, föye, ön kayıt belgelerine, şekillere ve gönderim malzemelerine bakarak aşağıdaki soruları yanıtla.
3. Yanıtını tek dosyaya yaz. İlk hükmün ikinci adımda değiştiyse neyin değiştirdiğini belirt.

## Sorular

1. Karar listesindeki her karar (T1-T16) için TEYİT, İTİRAZ ya da ÇEKİNCE yaz. Gerekçesini ve kanıtını (dosya:satır ya da PDF sayfası) ver. TEYİT: karar ve metindeki uygulanışı yerinde. İTİRAZ: karar ya da uygulanışı yanlış, değişmeli. ÇEKİNCE: kabul edilebilir, ama belirttiğin bir sınır ya da eksik var. Çok kalemli kararlarda ayrıştığın kalemi adıyla yaz.
2. Kendi birinci aşama bulgularının her biri için durum yaz: kapandı, kısmen kapandı, açık. Kanıtını bugünkü dosyadan ver.
3. Makalenin bugünkü hâli için hakem kararını yeniden ver (kabul, küçük revizyon, büyük revizyon, ret) ve gerekçelendir. Q1-Q2 düzeyinde bir dergi makalesi niteliğinde mi? Gönderime engel gördüğün maddeler ile hakem sürecine bırakılabilecek maddeleri iki ayrı listede ver; engel görmüyorsan bunu açıkça yaz.
4. Revizyonun getirdiği yeni hata ya da risk var mı (kısaltmada kaybolan bilgi, iç çelişki, şekil ile altyazı uyumsuzluğu, tutmayan sayı)? En az altı sayıyı kaynak dosyadaki `% FOY` yorumundan izleyip `results/C1_REFERANS_FOYU.md` içinde kendin aç; bunlardan en az ikisi föyün M17 bölümünden olsun. (Her sayı için: makaledeki yer, makaledeki değer, föy satırı, föydeki değer, sonuç.)
5. Gördüğün başka her şey.

## Yanıt biçimi

Yanıt dosyası: `raporlar/konsey_dis_2026-12-25/yanitlar/MAKALE2_<kısa-ad>.md`. Türkçe ya da İngilizce yazılabilir.

- Başta üç ile beş cümlelik hüküm.
- Sonra karar başına tek satırlık oy tablosu: karar numarası, oy (TEYİT, İTİRAZ, ÇEKİNCE), tek cümlelik neden, kanıt (dosya:satır ya da PDF sayfası).
- Sonra sorulara numarasıyla yanıt.
- Her yeni bulgu şu öğelerle: şiddet (major ya da minor), dosya ve satır ya da PDF sayfası, kanıt, öneri. Bir sayı verirken onu üreten dosyayı ya da komutu yaz.
- Kanıtsız bulgu yazılacaksa "kanıtsız" diye işaretlenir.
- En sonda "Emin olmadıklarım" başlıklı liste.
- Bir soruda bulgun yoksa bunu açıkça yaz.

Denetim yalnızca raporlamadır; bulduğun hatayı dosyada düzeltme.

## Sınırlar

- Yalnız kendi yanıt dosyana ve kendi çalışma klasörüne (`raporlar/konsey_dis_2026-12-25/calisma/<kısa-ad>/`) yaz. Depodaki başka hiçbir dosyayı değiştirme, silme, taşıma ya da oluşturma. Git komutuyla depo durumunu değiştirme (commit, checkout, stash, add, reset yok). Git geçmişini de (log, show, diff) açma, çünkü kayıt iletileri iç denetimleri anlatır.
- Dokunulmayacaklar: `paper/` altının tamamı, `results/`, `experiments/`, `scripts/`, `raporlar/konsey_2026-10-29/`. Makaleyi `paper/` içinde derleme; derlemen gerekirse kopyasını kendi çalışma klasöründe derle.
- Model yükleme, eğitim ya da değerlendirme koşma, ekran kartını kullanma (başka bir projenin eğitimi çalışıyor olabilir). İşlemci betiklerini kısa tut (en çok dört iş parçacığı), büyük dosya yazma.
- Depo içeriğini kendi sağlayıcın dışında hiçbir yere gönderme. Yayımlanmış kaynakları web'de başlığıyla aramak serbesttir; arama sorgusuna makalenin metnini ya da sonuçlarını koyma.
- Bu aşamada da öteki modellerin yanıtlarını, çalışma klasörlerini, günlükleri ve derlemeleri açma (`raporlar/konsey_dis_2026-12-25/01_derleme.md`, `.../02_teyit_derleme.md`, `.../gunluk/` ile `.../yanitlar/` ve `.../calisma/` altında kendine ait olmayan her şey).
- İç denetim raporlarını açma: `raporlar/hakem_*`, `raporlar/curutme_*`, `raporlar/atif_*`, `raporlar/sekil_*`, `raporlar/ai_izi_*`.
- Kimseye soru sorma; belirsiz kalan noktayı "Emin olmadıklarım" listesine yaz.
