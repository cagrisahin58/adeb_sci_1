# Bağımsız makale denetimi, birinci aşama (tur etiketi MAKALE1G)

Bu görev bağımsız bir denetimdir; kendi kararını yazarsın. Yollar depo köküne görelidir. Kısa adın, sana verilen istem satırında yazılıdır (`antigravity-gemini-4-neon`); aşağıda `<kısa-ad>` olarak geçer.

## Durum

Bir dergi makalesi gönderime hazırlanıyor. Hedef dergi IEEE Access. Konu: CIFAR-10, CIFAR-100 ve ImageNetV2 üzerinde çekişmeli eğitilmiş (adversarially trained) evrişimli ağlar (CNN) ile görüntü dönüştürücüleri (ViT) arasında çekişmeli örneklerin aktarımı (transfer), aktarım oranlarının üç terime ayrıştırılması ve ön kayıtlı, yani önceden yazılıp dondurulmuş sınamalar. Makale 26 sayfa ve 16 şekildir. Yazarlar metni kısalttı ve onu hâlâ uzun bulup bulmadığını bilmek istiyor.

Dosyalar okuma sırasında küçük ölçüde değişebilir (derlenmiş PDF 27 sayfa da görünebilir); gördüğün satır numarasını ve alıntıyı birlikte ver.

## Malzeme

- Derlenmiş makale: `paper/manuscript/main.pdf` (26 sayfa).
- Kaynak: `paper/manuscript/main.tex` (özet, anahtar kelimeler, veri erişimi, teşekkür) ve `paper/manuscript/sections/` altında `01_introduction.tex`, `02_related_work.tex`, `03_methodology.tex`, `04_experiments.tex`, `04z_computational.tex`, `05_discussion.tex`, `06_conclusion.tex`, `07_appendix.tex`. Kaynakça: `paper/manuscript/references.bib`.
- Şekiller: `paper/figures_v3/` altında makalenin kullandığı 16 şekil, basılı sırayla: `fig1_study_overview.png`, `fig2_design_recipe.png`, `fig3_decomposition_schematic.png`, `fig4_panel_members.png`, `fig5_registry_map.png`, `fig7_source_gap_split.png`, `fig8_similarity_matrix.png`, `fig9_cells_interaction.png`, `fig10_attack_side.png`, `fig11_gradient_alignment.png`, `fig12_estimates_forest.png`, `addendum_sigma_omega.png`, `fig14_protocol_sets.png`, `fig15_spread_clean_gap.png`, `fig16_epsilon_sweep.png`, `fig17_feature_degradation.png`. Dosya adındaki numara basılı şekil numarasıyla aynı olmayabilir. Klasördeki öteki dosyalar makalede kullanılmıyor.
- Sayıların kaynağı: `results/C1_REFERANS_FOYU.md`. Kaynak dosyalardan betikle üretilen başvuru föyüdür. Makalenin `.tex` dosyalarındaki `% FOY:bölüm:satır` biçimli yorumlar, yorumun altındaki sayıları bu dosyanın satırlarına bağlar (örnek: `% FOY:M9.5:1587,1588` föyün 1587. ve 1588. satırlarını gösterir).
- Ön kayıt belgeleri: `raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md`, `raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md`, `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md`.
- Sapma kayıtları (ön kayıttan ayrılan noktaların kaydı): `raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md` ve `results/q1_research/ONKAYIT_SAPMALAR.md`.
- Gönderim malzemeleri: `paper/submission/cover_letter.tex`, `paper/submission/highlights.txt`, `paper/submission/declarations.txt`.

İnceleme malzemesi bu listedir. `raporlar/konsey_2026-10-29/` klasöründe yalnız yukarıda adı verilen dört belge malzemedir.

## Çalışma sırası

1. Önce derlenmiş makaleyi (PDF) baştan sona, bir hakemin okuyacağı gibi oku ve ilk hükmünü kısa notlar olarak kendi çalışma klasörüne yaz.
2. Sonra kaynak dosyaları, föyü, ön kayıt belgelerini, şekilleri ve gönderim malzemelerini aç; aşağıdaki soruları yanıtla.
3. Yanıtını tek dosyaya yaz. İlk hükmün ikinci adımda değiştiyse neyin değiştirdiğini belirt.

## Sorular

1. Bu makaleyi hedef derginin hakemi olarak değerlendir: kendi kararını ver (kabul, küçük revizyon, büyük revizyon, ret) ve gerekçelendir. Makale Q1-Q2 düzeyinde bir dergi makalesi niteliğinde mi? Güçlü ve zayıf yanlar, her biri dosya ve satır ya da PDF sayfasıyla.
2. İddia ile kanıt uyumu: özet, giriş, tartışma ve sonuçtaki iddialardan kanıtın taşımadığı, aşırı ya da eksik söylenen var mı? En az on sayıyı kaynak dosyadaki `% FOY` yorumundan izleyip `results/C1_REFERANS_FOYU.md` içinde kendin aç ve tutup tutmadığını yaz. (Her sayı için: makaledeki yer, makaledeki değer, föy satırı, föydeki değer, sonuç.)
3. Uzunluk: makaleyi kısaltmak için çıkarılabilecek ya da birleştirilebilecek bölüm, paragraf, tablo, şekil ve cümleleri listele (dosya ve satır aralığı, yaklaşık sözcük kazancı, çıkarmanın bilimsel bedeli). Hangi içeriğin çıkarılmaması gerektiğini de yaz. Kendi önerdiğin hedef sayfa sayısını ve gerekçesini ver.
4. Şekiller ve tablolar: her şekil ve tablo taşıdığı iddiayı açık gösteriyor mu; yinelenen (aynı bilgiyi hem tablo hem şekil olarak veren) var mı; altyazılar şekille tutuyor mu; okunmayan ya da yanıltıcı öğe var mı?
5. Kaynakça: gövdede atıf yapılan yerle kaynağın gerçekten söylediği şey uyuşuyor mu (bildiğin kaynaklar için); eksik kalan güncel ve ilgili çalışmalar var mı (yalnız emin olduğun, başlığını ve yılını tam verebildiğin çalışmaları yaz; emin değilsen "doğrulanmalı" de); gereksiz atıf var mı?
6. Yazım: anlatım bir dergi makalesinin dilinde mi; yinelenen, dolgu ya da makine yazımı izlenimi veren yerler hangileri (dosya ve satır)?
7. Gördüğün başka her hata, tutarsızlık ya da risk.

## Yanıt biçimi

Yanıt dosyası: `raporlar/konsey_dis_2026-12-25/yanitlar/MAKALE1G_<kısa-ad>.md`. Türkçe ya da İngilizce yazılabilir.

- Başta üç ile beş cümlelik hüküm.
- Sonra sorulara numarasıyla yanıt.
- Her bulgu şu öğelerle: şiddet (major ya da minor), dosya ve satır ya da PDF sayfası, kanıt, öneri. Bir sayı verirken onu üreten dosyayı ya da komutu yaz.
- Kanıtsız bulgu yazılacaksa "kanıtsız" diye işaretlenir.
- En sonda "Emin olmadıklarım" başlıklı liste.
- Bir soruda bulgun yoksa bunu açıkça yaz.

Denetim yalnızca raporlamadır; bulduğun hatayı dosyada düzeltme.

## Sınırlar

- Yalnız kendi yanıt dosyana ve kendi çalışma klasörüne (`raporlar/konsey_dis_2026-12-25/calisma/<kısa-ad>/`) yaz. Depodaki başka hiçbir dosyayı değiştirme, silme, taşıma ya da oluşturma. Git komutuyla depo durumunu değiştirme (commit, checkout, stash, add, reset yok). Bağımsız okuma için git geçmişini de (log, show, diff) açma.
- Dokunulmayacaklar: `paper/` altının tamamı, `results/`, `experiments/`, `scripts/`, `raporlar/konsey_2026-10-29/`. Makaleyi `paper/` içinde derleme; derlemen gerekirse kopyasını kendi çalışma klasöründe derle.
- Model yükleme, eğitim ya da değerlendirme koşma, ekran kartını kullanma (başka bir projenin eğitimi çalışıyor). İşlemci betiklerini kısa tut (en çok dört iş parçacığı), büyük dosya yazma.
- Depo içeriğini kendi sağlayıcın dışında hiçbir yere gönderme. Yayımlanmış kaynakları web'de başlığıyla aramak serbesttir; arama sorgusuna makalenin metnini ya da sonuçlarını koyma.
- Bu aşamada başka denetimlerin yanıtlarını, çalışma klasörlerini, günlüklerini ve derlemesini açma (`raporlar/konsey_dis_2026-12-25/01_derleme.md` ile `raporlar/konsey_dis_2026-12-25/yanitlar/`, `.../calisma/`, `.../gunluk/` altında kendine ait olmayan her şey). `raporlar/` altındaki bugünün tarihini taşıyan öteki klasörleri de açma.
- Önceki iç denetim raporlarını açma: `raporlar/curutme_2026-11-07/`, `raporlar/curutme_2026-11-08/`, `raporlar/hakem_*` (`raporlar/hakem_2026-12-25/` dahil), `raporlar/atif_2026-12-25/`, `raporlar/sekil_*`. Bağımsız görüş istenmektedir.
- Kimseye soru sorma; belirsiz kalan noktayı "Emin olmadıklarım" listesine yaz.
