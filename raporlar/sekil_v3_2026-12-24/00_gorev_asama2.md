# Şekiller v3, AŞAMA 2 görev çerçevesi (üst Fable'nin 24.12.2026 kararı ve sanat yönetimi notları)

Bu dosya `00_gorev_ortak.md` ile birlikte okunur. Çelişkide bu dosya geçerlidir. Kararın kaynağı üst Fable'dir (kolun iş kararı); kısıtlar öncekilerle aynıdır.

## Karar

Şematik ve veri için Üslup H. İlk görev metnindeki "önde gelen aday Üslup P" yönlendirmesi yanlıştı; yürütücünün bulduğu kayıtlar doğrulandı: kullanıcı 09.11.2026'da P şekilleri için "net konuşuyorum hiç birisini beğenmedim" dedi, kendi dört makalesinin şekillerini "bence profesyonele yakın bir dille yapıldı hepsi" diye örnek gösterdi ve 11.11.2026'da H dilinde çok panelli, kartları gerçek içerikle dolu bir şekli "gayet güzel duruyor bence bu" diye onayladı. `00_gorev_ortak.md` sanat yönetiminin 2. maddesi (çerçevesiz, tek vurgu ailesi ve griler) bu yüzden GEÇERSİZ; 1, 3 (aşağıdaki düzeltmeyle), 4, 5 ve 6. maddeler geçerli. Aşama 1 için ayrı çürütücü açılmadı; çürütücü Aşama 2 teslimatına bakacak.

## Ölçüt şekil ve okunacaklar

Bunlar salt okunur; kod yordamları `paper/figures_v3` altına kopyalanarak kullanılabilir, tez deposunda hiçbir şey değiştirilmez.

Onaylanan şekil `C:/Users/cagri/projects/tez/tez/tez/figures/visio/_cokpanel_2026-11-11/boru_hatti_cokpanel.png` dosyasıdır (açılıp bakılır; betiği ve ortak yordamları aynı klasörde `fig_boru_hatti_cokpanel.py`, `_varlik_cokpanel.py`, `kapilar_cokpanel.py`). Neden onaylandığının teşhisi ve biçim kısıtları `C:/Users/cagri/projects/tez/tez/tez_hazirlik_md_dosyalari/raporlar/visio_cokpanel_2026-11-11/BRIF.md`, `BRIF_DOKUZ.md`, `kol_cizim.md` ve `C:/Users/cagri/projects/tez/tez/tez_hazirlik_md_dosyalari/raporlar/visio_H2_2026-11-09/BRIF.md` bölüm 1 ve 2'dedir. Özü şudur: kabuk değil içerik taşınır; çok panelli kompozisyon, her kart gerçek içerikle dolu (gerçek görüntü ve büyütme, model adı çubukları, gerçek kayıttan mini grafik ve sayı, mini diyagram), paneller arasında hizalama ve numaralı bağlantı, olumsuz sonuç olduğu gibi yazılı. Reddedilenler: tek satırlık kutu dizisi, boş pastel alan, genel geçer etiket, yalnız yazıyla dolu kutu.

## Önizlemeler için sanat yönetimi notları (hepsi bağlayıcı)

Genel notlar şunlardır.

1. İki H önizlemesi doğru yönde ama soğuk ve tek tonlu duruyor: bütün kartlar aynı gri. Onaylanan şekildeki gibi kart zeminleri anlam grubuna göre yumuşak pastel tonlar alsın (ör. ViT ile ilgili kartlar çok açık camgöbeği-yeşil, CNN ile ilgili kartlar çok açık adaçayı, kayıt ve protokol kartları çok açık sıcak kum ya da şeftali, çözümleme kartları çok açık leylak ya da nötr); tonlar düşük doygunlukta ve birbirine komşu kalsın, zemin beyaz. Palete tek bir sıcak vurgu eklenir (soluk kehribar ya da kiremit; doygun turuncu değil): numaralı bağlantılar, anahtar sayı ve "dikkat" işaretleri için. Kullanıcının 07.11 sözü geçerli: cırtlak renk yok, mavi baskın değil, doygun zıt çift yok.
2. Gri baskıda ResNet-18 yeşili ile panel grisi renkle ayrışmıyor (ΔL* 1,9). Tonlardan biri değiştirilir, ΔL* en az 10 olur; işaret biçimi ikinci kanal olarak kalır.
3. Her kart bir iş görsün: boş alan kalmasın, kart içeriğine göre boyutlansın. Yalnız yazıdan oluşan kart en çok iki satır gövde taşır; fazlası mini grafik, çip, sayı ya da glif olur.
4. V-scr+ (kırpılmış çekişmeli eğitim) için önerilen çapraz çizgili işaret kabul; açıklaması lejantta "truncated AT" diye yazılır.
5. Başlıklar cümle düzeninde ve küçük harfli rozetle kalabilir (σ, ρ, ω bozulmasın); panel sağ üstünde n ya da ayar notu sürsün.

fig1_study_overview için notlar şunlardır.

6. (b) ImageNetV2 destesi boş gri kare; bitmemiş görünüyor. Depoda kullanılabilir bir ImageNetV2 görüntüsü varsa o kullanılır; yoksa görüntü uydurulmaz, deste farklı bir resimsel öğeyle (ör. "224 px" ölçü etiketli çerçeve ve sınıf sayısı) çizilir ve kart küçültülür. (b) kartlarının altındaki boşluk kapatılır.
7. (c) matris gri ölçekli ve anahtarsız: yumuşak tek tonlu sıralı renk haritası ve küçük renk çubuğu (log τ̄ aralığıyla) eklenir; kenar şeritlerinin dört renginin anahtarı tam olur.
8. (d) iki sütun düz yazı: aile adları yanında hipotez çipleri (K-a, K-b, K-c; H1, H2, H3), dondurma tarihleri (29 Eki, 30 Eki eki, 8 Kas eki) küçük tarih çipi olarak, ikinci ek için bir satır (bloklar A-G, B1-09, B1-18).
9. (e) "Panel means" ve "Contrasts" mini grafikleri eksensiz ve adsız: gerçek sayılarla küçük ama okunur hâle getirilir (σ ekseni ve değerleri, 0,936 payı etiketli). "Mantel" oku karşılaştırmayı akış gibi gösteriyor; girdi gradyanı kartı akışın dışına alınır ve "compared with" türü bir bağla bağlanır. PGD-10 oku (a) ile (b)'nin ikisinden birlikte çıkar (ortak köşeli bağ). Paneller arası bağlantılar numaralı yapılır.

fig9_cells_interaction için not şudur.

10. "interaction I(σ) = +0.260" yazısı satır adına yapışık ve ne olduğu anlaşılmıyor: etkileşim iki eğimin farkı olarak küçük bir köşeli bağla ya da sağ kenarda not kutusuyla verilir. Dolu işaretler boşlarla aynı boyda basılır. ±0,10 bandına ad yazılır. Eksenlere nicelik adı ve ölçek notu eklenir. "R32 not reported" yerine satır ω panelinden çıkarılır ya da nedeni altyazıya bırakılır.

Veri şekillerinin geneli için not şudur.

11. Aynı sunum kalıbı makalede en çok iki şekilde (skill'in sunum kalıbı kuralı); 17 şekil birbirinin kopyası gibi görünmesin. Çok panelli veri şekillerinde çift sütun genişliği çekinmeden kullanılır; uzun tek sütun kart yığınından kaçınılır.

## Aşama 2 işleri

a) 17 şeklin tamamı Üslup H ve yukarıdaki notlarla sıfırdan çizilir (numarasız kök, kendi kind genişliği), her biri kontrolcü, fig_mm_pdf, denge ve QC (ayarlı en az 90 ve bloklayıcısız; katı raporlanır) kapılarından geçer ve `paper/figures_v3` altına kurulur. Her PNG çizen ajan tarafından Read ile açılıp gözle denetlenir; gözle görülen kusur kapı geçse de düzeltilir.

b) fig5_registry_map ve fig6_prereg_chain ikinci ön kayıt ekini taşır. Veri betikle çıkarılır ve `paper/figures_v3/veri/` altına JSON olarak yazılır (kaynaklar: `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md`, `ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md`, `raporlar/curutme_2026-11-07/03_deney_zinciri.md` içindeki dondurma commit'i, `results/q1/curutme_2026-11-08/zincir_durum.tsv`, git log); her alanın kaynağı dosya ve satırla yazılır. Öteki 15 şeklin veri içeriği mevcut kurulu şekillerle aynı kalır.

c) İki yeni şekil çizilir (numarasız kökler `addendum_sigma_omega` ve `addendum_sensitivity`; etiketleri `fig:addendum_sigma_omega` ve `fig:addendum_sensitivity`). Birincisi G bloğu için σ ile ω saçılımıdır: 15 model, ortak doğru, aile içi eğimler ince çizgiyle, kırpılmış V-scr+ modelleri çapraz çizgili işaretle, ön kayıtlı artık farkı −0,021 ve aralığı, yanında küçük panelde gürbüzlüğü yakın hücre çiftlerinin σ farkları (keşifsel etiketiyle). İkincisi duyarlılık şeklidir: H1, H2, H3'ün beş koşuldaki kestirim ve %90 aralıkları ön kayıt bölgeleriyle (H doğru ve H yanlış sınır çizgileri), altında hücre düzeyinde ρ(V-scr) beş koşulda (ε = 16/255'te ±0,10 bandının dışına çıkış görünür, "exploratory, not registered" notuyla). Sayılar `results/q1/curutme_2026-11-08` altındaki dosyalardan okunur (`cozumleme_G.json`, `kesif_G_vscrp_dislanmis.json`, `kesif_ek_okumalar.json`, `B109_ayrisim_*.json`, `B118_ayrisim_son.json`, `results/q1/konsey_ayrisim_b4.json`) ve föy M14 ile tutar (`results/C1_REFERANS_FOYU.md` satır 2665-2897; M14 commit 033c51f ile depoda). Hüküm ifadeleri için `raporlar/curutme_2026-11-08/01_karar_tablosu.md` son sürümü yeniden okunur: G için yalnız "largely explained by robustness level" karşılığı kullanılır, daha güçlü ifade yazılmaz; olumsuz sonuç şekilde saklanmaz. Şekildeki −0,021 gibi her sayı dosyadan okunur; bu metindeki sayı yalnız yön göstericidir, dosyayla tutmazsa dosya geçerlidir ve fark raporlanır.

d) Kanıt kaynakları: fig1, 2, 3, 4, 6 ve 16 için Aşama 1 raporunda "geçerli sınıfın dışında" denen kaynaklar tek tek listelenir. Tasarım olgusu taşıyan belgeler (ön kayıt, hücre tablosu, tarif JSON'u) kaynak olabilir; ölçülmüş sayı yalnız föyden, `results/c1_*` ya da `results/q1/*` altından gelir; karantinalı yol (run1, run2, run3, C1 öncesi) çıkarsa o sayı geçerli kaynaktan yeniden okunur, yoksa şekilden çıkarılır ve raporlanır.

e) Altyazılar: her şeklin altyazı taslağı (2 ile 4 cümle, dergi sözcük sınırı içinde, kalın kısa giriş, şekildeki adları harfiyen anar, hangi kodlamanın değer taşıdığını söyler). Üçüncü makale kopyası `paper/manuscript_v3`: `paper/manuscript_v2`'deki derleme hattı örnek alınır (`derle_v2.sh`, `_altyazi_uret.py`, `_bolum_uygula.py`, `govde_duzeltmeler_v2.tsv`, `main_v2.tex`); bölümleri derleme anında `../manuscript`'ten kopyalayan ve v3 altyazılarını uygulayan `derle_v3.sh` ile `main_v3.pdf` üretilir (WSL'den latexmk; tanımsız atıf ve taşma yok; sayfa sayısı raporlanır). Metin kolu şu an `paper/manuscript` altını değiştiriyor; derleme o andaki metni alır, son derlemeyi üst Fable yineler. `paper/manuscript` altına hiçbir şey yazılmaz.

f) Yeni iki şeklin v3 gövdesine yerleşimi: metin kolu `04_experiments.tex` içine `\label{sec:addendum_blocks}` alt bölümünü ve `\label{tab:addendum_blocks}` ile `\label{tab:addendum_sensitivity}` tablolarını ekleyecek. İşin sonunda bu etiketler `paper/manuscript/sections/04_experiments.tex` içinde varsa, v3 hattında iki yeni şekil ortamını ilgili tablonun ardına çapa ile yerleştiren ve o alt bölümde birer atıf cümlesi ekleyen adım kurulur ve derlenir; etiketler henüz yoksa adım hazır ve sınanmış bırakılır (çapa bulunamazsa derleme durmaz, uyarı yazar) ve raporlanır.

g) Drawing drafts paketi: `paper/submission/Drawing_drafts_v3` (skill'in `references/venue.md` bölüm 7 kuralı; yol taraması 0; vsdx yazar alanı raporlanır).

h) Çürütücüyü kol yöneticisi açar; yürütücü açmaz.

## Kısıtlar (yinelenenler)

GPU yok; `paper/figures`, `paper/figures_v2`, `paper/manuscript`, `paper/manuscript_tr`, `paper/manuscript_v2`, `paper/bildiri`, `Drawing_drafts` ve `Drawing_drafts_v2`, `results/`, `experiments/`, `scripts/`, `raporlar/konsey_2026-10-29`, skill klasörü ve tez deposu değişmez; commit yok; soru yok; uydurma sayı ve görüntü yok. Yeni yazılabilecek yerler: `paper/figures_v3/`, `paper/manuscript_v3/`, `paper/submission/Drawing_drafts_v3/`, `raporlar/sekil_v3_2026-12-24/`. Uzun iş: `raporlar/sekil_v3_2026-12-24/ilerleme.tsv` her şekilden sonra güncellenir; yürütücünün bağlamı dolarsa kaldığı yerden sürülecek biçimde devir notu (`raporlar/sekil_v3_2026-12-24/DEVIR_asama2.md`) bırakır. Skill sahibine not (ISARET özeti ve SKILL.md'de P'nin reddi) raporda bırakılır; skill değiştirilmez.

## Rapor

`raporlar/sekil_v3_2026-12-24/02_cizim.md`: şekil başına tek satırlık tablo (kök, kurulum adı, genişlik türü, kontrolcü, fig_mm_pdf, denge, QC ayarlı ve katı, BLOCK nedeni), main_v3 sayfa sayısı ve derleme uyarıları, yeni şekillerin yerleşim durumu, Drawing_drafts_v3 dosya sayısı ve yol taraması, gözle görülen ve çözülemeyen kusurlar, palet son hâli (renk, hex, varlık, ölçümler), kanıt kaynakları listesi (iş d), kararlar, açık sorunlar, git durumu farkı, takıldım.
