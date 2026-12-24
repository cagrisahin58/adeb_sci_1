# Şekiller v3, ek düzeltme turu (24.12.2026; kullanıcı isteğiyle)

Kullanıcının sözü (24.12.2026, aynen): "küçük kusurları da düzelt". Bu yüzden iki tur sınırının üstünde, kullanıcı isteğiyle bir ek düzeltme turu açıldı. Takım e7426d5 ile kaydedildi. Çürütücünün ikinci okuması `03_curutucu.md` sonunda "ikinci okuma" başlığıyla durur.

## Düzeltilecekler

1. fig15_spread_clean_gap (takımın "kusurlu" notu alan tek şekli): havuz işareti (artı) özdeşlik öngörüsünün kısa çizgisiyle üst üste biniyor; işaret biçimi ya da öngörü çizgisinin biçimi değiştirilir, ikisi her çiftte ayırt edilir. Manifestine varlık kaydı girilir, QC B2-B5 bu şekilde de koşar.
2. fig13_protocol_settings: tekil çift çentikleri protokolünün renginde olur (CIFAR-100 ve CIFAR-10 L2 satırlarında Successful-source ile Unconditioned çentikleri ayırt edilir); lejanttaki aynı gri karenin iki ayrı anlamla durması giderilir; SVHN satırında neredeyse değen iki kare ayrılır. fig13 ve fig14: palet dört protokole ayrı işaret biçimi yazıyorsa çizim de onu kullanır ya da palet çizimle aynı hâle getirilir; QC gerekçesi gerçek durumla tutar.
3. fig5_registry_map: B1-18 satırına ek ön kaydın §12'sindeki "|Δ| < 0,10" koşulu ("shift below 0.10") eklenir; eşdeğerlik bandı ana kayıt kartının zemininde seçilir (ΔL* en az 10).
4. fig9_cells_interaction (a): A(σ, scr) okunun sağ ucu R32 işaretine değmez.
5. fig7_source_gap_split: eksi yönlü parçayı gösteren boş çubuk için taralı dolgu dışında bir çözüm denenir (ör. açık tonlu dolgu ve koyu kenar, ya da çubuğun yanında eksi işaretli etiket); "boş işaret yalnız sıfırdan başlatma" kuralıyla çelişmez.
6. #89A04B'nin iki ayrı şeyi kodlaması (224 piksellik ResNet-18 ve ImageNetV2 çiftlerindeki CNN'ler): ImageNetV2 çiftlerindeki CNN'lere panel ailesinden ayrı ama ResNet-18 (224) ile karışmayacak bir ton ya da işaret verilir; palete ve lejanta yazılır.
7. fig1_study_overview: (e) içindeki R32 işaretleri birbirine değmez. PNG 1 MiB sınırını aşıyor ve depoya girmiyor; görünür kalite kaybı olmadan sınırın altına indirilir (PNG çözünürlüğü ya da sıkıştırması ayarlanır; PDF değişmez).
8. addendum_sigma_omega: sol paneldeki −0,021 aralığının düzeyi (%90) o panelde de yazar.
9. Çizgi kalınlığı: beş şematikte bütün çizgiler tek kalınlıkta basılıyor ve fig_mm_pdf "cizgi.uyumlu" false yazıyor. Üslubun iki basamaklı çizgi merdiveni basım ızgarasında ayırt edilebiliyorsa uygulanır; edilemiyorsa nedeni ölçümle yazılır, zorlanmaz.

## Kurallar

Değişen her şekil kapılardan (kontrolcü, fig_mm_pdf, denge, QC ayarlı ve katı) yeniden geçer ve `paper/figures_v3` altına kurulur; her PNG Read ile açılıp gözle denetlenir. Altyazı metni mümkünse değiştirilmez, çünkü başka bir kol şu an bu altyazıları asıl makaleye ve Türkçe aynaya taşıyor; bir altyazı değişmek zorundaysa eski ve yeni metin raporda tam olarak verilir (üst Fable asıl makaleye işleyecek). `paper/manuscript_v3/derle_v3.sh` YENİDEN KOŞULMAZ (asıl bölümler taşınıyor, eşleme iki kez uygulanır); `paper/manuscript` ve `paper/manuscript_tr` altına dokunulmaz. `paper/submission/Drawing_drafts_v3` yeniden paketlenir (özetler, yol taraması 0). Ana makinede yük kuralı: ekran kartı yok, dört iş parçacığından fazla işlemci işi yok, C: sürücüsüne büyük dosya yazılmaz; yeni paralel ajan açılmaz, işler sırayla yürür. Commit, add, push yok. Öteki korunan yollar, skill klasörü ve tez deposu değişmez. Uydurma sayı yok; eklenen her koşul ya da sayı kaynağından (dosya ve satır) okunur.

## Rapor

`02_cizim.md` sonuna "Ek düzeltme turu" bölümü: dokuz maddenin her biri için kapandı ya da kapanmadı ve nedeni (madde 9 için ölçüm), değişen kökler ve güncel kapı satırları, değişen altyazılar (eski ve yeni metin tam), palet değişikliği (renk, hex, varlık, ΔL* ölçümleri), paket durumu, takıldım.
