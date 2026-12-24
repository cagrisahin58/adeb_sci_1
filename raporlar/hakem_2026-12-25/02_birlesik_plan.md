# Birleşik revizyon planı (ana oturum, 25.12.2026)

Bu plan üç bağımsız okumanın bulgularını birleştirir ve bağlayıcıdır: iç hakem (`raporlar/hakem_2026-12-25/01_hakem_ve_kisaltma_plani.md`), dış model konseyi birinci aşama (`raporlar/konsey_dis_2026-12-25/01_derleme.md`; üye yanıtları `yanitlar/MAKALE1_codex-gpt-6.md` ve `yanitlar/MAKALE1_minimax-m4.md`; Gemini oturum sorunu nedeniyle eksik) ve kaynakça denetimi (`raporlar/atif_2026-12-25/rapor.md`, `onerilen_yeni.bib`). Üç okumanın kararı da "büyük revizyon"dur; ana sayılar ham kayıttan yeniden hesaplanmış ve tutmuştur. Aşağıda "01:", "03:", "04:", "05:", "06:", "07:", "04z:" önekleri `paper/manuscript/sections/` altındaki dosyaları, "main:" `paper/manuscript/main.tex` dosyasını gösterir; satır numaraları 25.12.2026 02:30 sürümüne aittir ve kayabilir, alıntıyla bulunmalıdır.

## 1. Kullanıcı kararları (bağlayıcı, aynen)

"birazcık uzun olmuş, gereksiz unsurları çıkarma şansın var mı? bölüm, ya da paragraf ya da paragraflardaki cümleler. akademik üslubu bozmadan." "şekilleri ek dosyaya atmak yerine metinleri kısaltmayı zorluyorum. şekillerden feragat etmeyelim." "şekillerden bazıları birbirini temsil edebiliyorsa ya da birleştirilebiliyorsa bu şekilde yaparak kısaltabilirsin." Başlık değişmez (24.12.2026). Kaynakça için: künye ve atıf-bağlam doğru olmalı, güncellik sorgulanmalı, güncel çalışmalar eklenmeli.

Ana oturumun bundan çıkardığı kurallar: hiçbir şekil ek dosyaya gitmez ya da karşılıksız silinmez; şekil sayısı yalnız birleştirmeyle azalır. Ana gövdeden çıkan tablo ve ayrıntı paragrafları ayrı bir ek dosyaya değil makalenin eklerine taşınır (PDF'te ve kapıların kapsamında kalır). Yaş nedeniyle kaynak çıkarılmaz; 2015 öncesi sekiz girdi özgün kaynaktır ve kalır. Hedef: toplam PDF yaklaşık 25-26 sayfa, kaynakçanın sonuna kadar ana gövde yaklaşık 22 sayfa. Dergi kesin sınır koymaz, 20 sayfanın altını önerir ve uzun gönderimde kısaltma ya da yazılı gerekçe isteyebilir; kapak mektubuna kısa bir uzunluk gerekçesi yazılır.

## 2. İçerik düzeltmeleri (hepsi zorunlu; kısaltmadan önce gelir)

D1. Her-ikisi-doğru protokolündeki simetrik pay (01:29, 04:512, föy M15.1; TR karşılıkları). 0,577 (CIFAR-100'de 0,495) payı, panel üyesinin w'si koşullama kümesiyle değiştiğinde geçerli olmayan iki terimli özdeşlikle hesaplanmıştır; "most of the growth is directional" cümlesi yanlıştır. Kanıt ve doğru sayılar hakem raporu M1'de, betik `raporlar/hakem_2026-12-25/hakem_re2.py`. Yapılacak: üç terimli ayrışımı (simetrik, yönlü, panel kırılganlığı kayması) kaynak kayıtlardan hesaplayan yeni bir keşifsel betik ve sonuç dosyası; föyde M15.1'deki pay satırları satır sayısı değişmeden "pay tanımı bu protokolde geçersiz, bkz. yeni bölüm" notunu alır ve doğru değerler föyün sonuna (Sabit dizgeler'den önce) yeni bölüm olarak eklenir; makalede ya üç terim ve doğru paylar (simetrik/(simetrik + yönlü) 0,812 ve 0,725; artışın dökümü) keşifsel etiketiyle verilir ya da pay bu protokolde hiç verilmez. ρ ve H3'ün bu protokoldeki değerleri (+0,188; +0,100) doğrudur ve kalır. Özetteki "leaves the margin under both-correct conditioning" ifadesi doğrudur ve kalır.

D2. G bloğundaki −0,021'in adı ve okuması (main:137, 01:34, 04:599-602, 05:19). "Vulnerability-adjusted difference" yerine "residual difference" (ortak doğrunun artıklarının aile ortalamaları farkı). Bu değer H1'in (−0,364; iki hücre) düzeltilmiş hâli gibi sunulmaz; G 15 modeli karşılaştırır. IV-I'de tek yerde ve kısa: gruplanmış artık farkı aile ile ω ilişkiliyken küçülmüş bir ölçüdür; birlikte kestirilen aile terimi −0,043'tür (föy 2798), aile içi eğimler ve yalnız ResNet doğrusuna göre −0,182 uzatması föy M14.8'dedir; 15 model gürbüzlük ile aileyi ayıramaz. Kayıtlı hüküm ifadesi ("largely explained by robustness level") ve kayıtlı kural değişmez.

D3. Şekil 7 (source_gap_split): "floor for q" yanlıştır, eşik q'ya değil G'ye konur; "not set" denen q (0,547) dipnottaki 0,864 ortalamasına girmektedir. Şekil yazısı, altyazı ve dipnot tutarlı hâle getirilir (şekil kolu çizer, metin kolu altyazı ve dipnotu düzeltir; hangi değerin ortalamaya girdiği föyden doğrulanır).

D4. 04:241 "This bridge … is what H1 tests" yanlıştır; köprü S1 çözümlemesidir.

D5. 05:41 Mahmood ve ark. için −0,59 puan ölçüm değil, p = 1 varsayımıyla öngörüdür; öyle yazılır.

D6. 04:671-685 protokol özdeşliğinin kapsamı kendi içinde tutarsızdır ve 04:671'de iki ayrı modelin değeri tek cümlede birleşmiştir; düzeltilir.

D7. 03:302-314 kayıt öncesinde görülen veri "birinci tohum"dan fazladır; görülenlerin tam listesi tek cümlede verilir (ön kayıt belgelerinin §1'lerinden).

D8. 07:122 "below 0.18 to 1.83" yanlıştır (0,22 ve 0,48 aralığın içindedir).

D9. 04:54 "exact" denen çarpımlar 37,91 ve 29,12 verir, 37,93 ve 29,14 değil; "exact" sözü yuvarlama notuyla düzeltilir.

D10. SVHN deneyinin yöntemi (saldırı bütçesi, eğitim, seçim kuralı) III-A ya da III-C'ye iki cümleyle girer; sayılar föyden.

D11. Küçükler: 05:24 "zayıf kaynak daha güçlü saldırıdan kazanmalı" çıkarımı yumuşatılır; "weak source" teriminin iki anlamı (asimetri görünümü ve kaynağa içkin katkı) bir kez tanımlanır ve ρ'nun kaynağa içkin katkıyı sınırlamadığı açık yazılır (01:16-29, 05:24); 03:275 yöntem bölümündeki sonuç cümlesi çıkar; Tablo 8'de yinelenen Liu satırı (04:430, 04:432) teke iner; Tablo 9, Şekil 8 ve 11 altyazılarında τ̄ çizgisinin harfe binmesi düzeltilir; Tablo 1'in son sütunu daraltılır; "leakage ablation" tanımlanır ya da ifade değişir; 03:308'deki iki −0,029 değerinin kaynak yorumu denetlenir; H2 için Welch-Holm p değeri (0,0415) havuzlanmış değerin (0,0009) yanında görünür kalır; Şekil 5 ve 6'daki B2-B10 kodları ya metinde tanımlanır ya da şekilden sadeleştirilir.

D12. Özet ve başlık kanıttan geniş okunuyor (iki dış üye, major). Başlık değişmez. Özet: −0,021 için D2 adlandırması; kapsam (hedef-doğru oranlar, log ölçek, CNN paneli, CIFAR-10, ε = 8/255) tek cümlede; Tartışma'da başlıktaki "Different" sözünün G hükmüyle birlikte nasıl okunacağına tek cümlelik yanıt.

D13. Gönderim malzemeleri: `highlights.txt` madde 5, Ek B'nin kanıt saymadığı karşılaştırmayı yapıyor, düzeltilir; `pre_submission_checklist.md` satır 40'taki "without a hard page limit" ifadesi derginin 20 sayfa önerisi ve 2026 kontrol listesindeki iade kuralıyla değiştirilir; kapak mektubuna uzunluk gerekçesi eklenir; şekil, tablo, kaynak ve sayfa sayıları güncellenir.

Bu turda yapılmayacaklar (kullanıcı kararı bekliyor): açık depoya ikinci ekin kayıtlarının eklenmesi (K12; üç okuma da istiyor), ATEEC bildirisinin durum ifadesi (K5), yapay zekâ beyanı ile CRediT arasındaki gerilim (kullanıcıya bildirilecek), V-scr+ hücresinin yeniden koşulması.

## 3. Kaynakça

K1. Uymayan üç atıf cümlesi düzeltilir: `pinto2022impartial` (02:23), `tramer2020adaptive` (02:55), `zhang2023tgr` (05:74; özgün katsayılar 0,25 ve 0,75, makalede hepsi için 0,5 kullanıldı). Kısmen uyan üçü (`zhao2025revisiting` 02:55, `hurley2009comparing` 07:40, `chen2023understanding` 02:39) rapordaki önerilen cümlelerle düzeltilir.

K2. Atıfsız kullanılan yöntemler atıf alır: TrivialAugment (`muller2021trivialaugment`, 03:120), TOST (`schuirmann1987comparison`, 03:270). Dış üyenin önerdiği yöntem kaynaklarından makalede adıyla kullanılıp atıfsız kalanlar (Holm, McNemar, bootstrap, Hoyer) yalnız DOI'si doğrulanırsa eklenir.

K3. Yeni kaynaklar `raporlar/atif_2026-12-25/onerilen_yeni.bib` içinden, her biri belirli bir cümleye bağlanarak: `hwang2024similarity` ve `maho2023choose` (02:39; ayrışımın en yakın komşuları; bizim ayrışımdan farkı tek cümleyle), `aldahdooh2026adversarial` (01:14, 05:41; ölçtüğümüz yönün tersini bulan çalışma; çelişki açıkça yazılır), `west2026adversarial` ve `klause2025exploring` (04:599 çevresi; CKA ile aktarım ilişkisinin tutarsız bulunduğu çalışmalar), `wang2024revisiting` (05:41), `bartoldson2024adversarial` (02:19), `hofman2023preregistration` (03:302). Hakemin önerdiği arXiv 2310.11597 ("transmissibility" ve "receivability") ve dış üyenin önerdiği iki NeurIPS çalışması yalnız kimliği doğrulanır ve bir cümleyi gerçekten destekler ya da sınırlarsa eklenir. Dış üyenin önerdiği Bai 2022, "A Fourier perspective" (yanlış yazarlarla) ve Aldahdooh 2021 girdileri doğrulanamadı, eklenmez.

K4. Metinde hiç anılmayan 14 girdi `references.bib` dosyasından silinir (liste raporda). Kaynak sayısı net olarak kabaca aynı kalır.

## 4. Şekil birleştirmeleri (19 şekilden 16'ya; sözleşme)

Etiketler ve dosya adları metin ile şekil kolları arasında sözleşmedir.

Ş1. `fig:estimates_forest` + `fig:addendum_sensitivity` → tek şekil, etiketi `fig:estimates_forest`, dosyası `paper/figures_v3/fig12_estimates_forest` (yerinde yenilenir). İçerik: H1, H2, H3 kestirimleri ve aralıkları ana koşulda (log), logit ölçekte ve dört duyarlılık koşulunda (ε 4/255, ε 16/255, PGD-50, son kontrol noktası), kayıtlı bölgeler ve çürütme sınırlarıyla; K-b yönlü terimi CIFAR-10 ve CIFAR-100'de log ve logit; ρ(V-scr) beş koşulda "exploratory, not registered" etiketiyle (ilk satır K-b, registered); ImageNetV2 betimsel σ karşıtlıkları. Ortam yeri bugünkü `fig:estimates_forest` konumudur (IV-H sonu); `fig:addendum_sensitivity` ortamı silinir, atıfları `fig:estimates_forest` olur. Tablo 11 kalır (kestirimlerin sayısal kaynağı).

Ş2. `fig:registry_map` + `fig:prereg_chain` → tek şekil, etiketi `fig:registry_map`, dosyası `fig5_registry_map`. Üstte ince zaman bandı (üç dondurma, koşu aralıkları, kayıt kimlikleri), ortada ana kayıt ve birinci ekin sınama satırları (bugünkü kayıt haritası, daha okunur), altta tek şerit: sonradan eklenenler, üretilmeyen kayıtlı çözümlemeler ve sapmalar (S1-S3 ve 3 Aralık tekrarı). İkinci ekin kural satırları şekilden çıkar, çünkü Tablo 10 aynı kuralları hükümleriyle taşır; şekilde ikinci ek tek satırla Tablo 10'a gönderir. `fig:prereg_chain` ortamı silinir, atıfları (03:302, 03:305, 04z:29) `fig:registry_map` olur; "besides the matrices in Figure 6" türü ifadeler metne açılır.

Ş3. `fig:protocol_settings` + `fig:protocol_sets` → tek şekil, etiketi `fig:protocol_sets`, dosyası `fig14_protocol_sets`. İç içe dört koşullama kümesi (CIFAR-10) ile dört ayarda dört protokolün asimetrisi ve yayılım aynı şekilde. `fig:protocol_settings` ortamı silinir. `fig:spread_clean_gap` ayrı kalır.

Ş4. `fig:study_overview` (fig1): (e) paneli çıkar (içeriği `fig:decomposition_schematic` ile aynı); (a)-(d) kalır, şekil kısalır. Metindeki "(e)" atıfları Şekil 3'e döner.

Ş5. `fig:source_gap_split` (fig7): D3 düzeltmesi.

Birleşen şekillerin altyazı taslakları (İngilizce, iki ile dört cümle, şekildeki adları harfiyen anan) şekil kolunca `paper/figures_v3/altyazi_birlesik_2026-12-25.md` dosyasına yazılır; metin kolu bunları iki dile işler.

## 5. Metin kısaltması

Hakem raporunun kesim listesinden: Kademe A'nın tamamı (A1 ve A2 hariç; o iki şekil Ş1 ile birleşiyor) ve Kademe B'nin metin kalemleri (B10-B15). Şekil taşıyan kalemler (B1, B2, B5'in şekilleri, B6, B7, C1-C4) uygulanmaz. Tablolar: Tablo 3, Tablo 7 ve Tablo 15 ile Ek A'nın tabloları eklerde kalır ya da eklere taşınır (ana gövdeden çıkar, PDF'te kalır); Tablo 10'da Tablo 11 ile yinelenen H1 satırları çıkar, hüküm satırları kalır. Kapsam kaydının en az tekrarı: özet (kısa), 05:19 (tam biçim), 05:74 (sınırlılık), sonuçta tek cümle; girişte tek cümle. Yönlü terimin sonuç olarak söylendiği her cümlede ε = 8/255 kaydı kalır. V-scr+ öyküsü tam hâliyle yalnız 04:607'de, sapma beyanı 03:312'de kalır.

Kesilemeyecekler: ön kayıtlı her sınamanın sonucu ve kararı; S1-S7; Ek C (tutmayan kayıtlı öngörüler); G hükmü ve "A ve G kör değildi" beyanı; üç sapma ve 3 Aralık tekrarı; üretilmeyen çözümlemeler paragrafı; eski kontrol noktası çifti beyanı (03:88); ATEEC paragrafı; veri erişimi, teşekkür ve yapay zekâ beyanı; Sınırlılıklar'ın içeriği (yinelenmesi azaltılır).

## 6. Sıra

Önce içerik düzeltmeleri ve föy, sonra kısaltma ve kaynakça, sonra birleşik şekillerin altyazıları, sonra Türkçe ayna, kapılar ve derleme; ardından üslup ve yapay zekâ izi denetimi, şekil denetimi ve dış konseyin teyit turu.
