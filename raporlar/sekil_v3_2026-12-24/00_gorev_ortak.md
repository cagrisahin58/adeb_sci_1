# Şekiller v3, ortak görev çerçevesi (24.12.2026)

Bu dosya Şekiller v3 kolunda çalışan bütün ajanların ortak bağlamıdır. Ajanlar sohbeti görmez; burada yazanlar bağlayıcıdır.

## Bağlam

Depo WSL Ubuntu-22.04 içinde `/home/firat/projects/adeb_sci_1` (dal q1); Windows yolu `\\wsl.localhost\Ubuntu-22.04\home\firat\projects\adeb_sci_1` (Git Bash'te `//wsl.localhost/...` ve `MSYS_NO_PATHCONV=1`). Makale CIFAR-10'da CNN ile ViT çekişmeli gürbüzlük ve aktarım karşılaştırmasıdır; hedef dergi IEEE Access (iki sütun). Asıl metin `paper/manuscript` (EN), ayna `paper/manuscript_tr` (TR). Özgün şekil takımı `paper/figures` (17 şekil, visio-cizici Üslup 8 şematik ve Üslup 7 veri), ikinci takım `paper/figures_v2` ve `paper/manuscript_v2` (aynı 17 şekil, özgün Üslup Z "kum ve taş maketi"). Çizim aracı visio-cizici skill'idir, kökü `C:\Users\cagri\.claude\skills\visio-cizici`. Skill Windows Python ile (`python`) koşar; latexmk ve depo kapıları yalnız WSL'den koşar (`wsl.exe -d Ubuntu-22.04 -- bash -lc "..."`; PATH'te `/home/firat/.local/bin`). Bash heredoc Türkçe karakteri ve ters bölüyü bozar: betik Write ile dosyaya yazılır, sonra koşulur; dosyalar `newline="\n"` ile yazılır. Önceki turun ortam dersleri (UNC yolu, VZ_PROJE_KOKU, DPI, kurulum, derleme hattı) `raporlar/sekil_v2_2026-11-07/02_faz2_cizim.md` dosyasında, özellikle DEVIR bölümündedir; altyapı dersleri alınır, görsel dil ALINMAZ.

## Kullanıcının sözleri (bağlayıcı; tarih sırasıyla, aynen)

- 29.10.2026, başka makalesi (histopatoloji, visio-cizici Üslup H) için: "Tamam, çok beğendim." Aynı gün başka bir makale için: "şekilleri hiç beğenmedim"; genel kısıt: "amatör amatör basit çizimler yapma", "ne çok basit görünsün ne de profesyonelleşeceğiz derken magazin dergisine dönüşsün".
- 07.11.2026, bu makalenin özgün şekilleri (`paper/figures`) için: "komple özgün ve 3 boyutlu yeni şekillerle ve figürlerle bizi kendine hayran bırak ... şekillerde şaşırt beni, aşırı cırtlak renklerden de kaçın, bu çalışmada biraz maviye ve zıt renklere fazla odaklanmışsın. Daha smooth olmalı".
- 08.11.2026, tezinin Üslup H şekilleri için: "çok kötü, daha profesyonel çizim; gören herkes profesyonel bir çizim ustasına çizdirmişsiniz desin." Bu itiraz üzerine Üslup P (yayın illüstrasyonu) kuruldu, kullanıcı önizlemeyi görüp "devam et" dedi.
- 09.11.2026, bu makalenin Üslup Z şekilleri (`paper/figures_v2`) için: "çoğunda sahne gösterimi yapmışsın, sahne gösterimini azalt biraz."
- 24.12.2026, düzleştirilmiş Üslup Z takımı (`paper/manuscript_v2/main_v2.pdf`) için: "makaledeki şekilleri de beğenmedim, visio çizici seçeneğin var, yeni ve sıfırdan bir gözle uygun profesyonellikte çizimleri de düzelt."

## Sanat yönetimi (bağlayıcı; şekil içeriği ve sayılar değişmez, görsel dil sıfırdan)

1. İki takım da reddedildi. Üslup Z'nin dili (dimetrik sahne, kaide, patlatılmış gövde, kum ve taş paleti, bej kart zemini) ve özgün takımın dili (doygun mavi-turuncu-yeşil karşıtlığı, seaborn gri çizim alanı, renkli panel başlığı) kullanılmaz; `paper/figures_v2/_z2.py` ve `z_*.py` betiklerinin çizim kodu yeniden kullanılmaz. Bu betiklerden ve `paper/figures` altındaki betiklerden yalnız veri okuma kısmı (hangi föy satırı, hangi JSON anahtarı; `*.kanit.json`) alınabilir.
2. Önde gelen aday Üslup P'dir, çünkü kullanıcının en son onayladığı yön odur: çerçevesiz kompozisyon, şekil içinde büyük harfli başlık yok, tek ince çizgi kalınlığı, dik açılı ok, tek vurgu ailesi ve griler, kutu yerine resimsel öğe, beyaz zemin. Yine de skill'in seçim protokolü dürüstçe uygulanır (şematik ve veri için ayrı gerekçe); P seçilmezse nedeni yazılır. Üslup Z ile 8+7 birleşimi aday değildir.
3. Palet bu makale için yeniden kurulur: beyaz zemin; yumuşak, orta ve düşük doygunlukta, birbirine komşu tonlar (zıt tamamlayıcı çift yok); mavi baskın olmaz; bej ya da toprak tek tonluluğu da olmaz (o Üslup Z'ydi). İki model ailesi (CNN ve ViT) ile başlatma (sıfırdan ve ImageNet) gri baskıda da ayrışır: ikinci kanal işaret biçimi ve dolu/boş işarettir. Bir renk makale boyunca tek bir varlığı kodlar. Palet dosyaya yazılır, renk körlüğü ve gri ton ayrışması ölçülüp raporlanır.
4. Veri grafikleri düzdür (3B yok). 3B yalnız şematiklerde, gerçekten üç boyutlu olan resimsel öğede (katman yığını, yama ızgarası, tensör), tek paralel izdüşümle ve seyrek kullanılır; sahne, zemin plakası, kaide yok.
5. Her şekil baştan düşünülür: taşıdığı iddia nedir, o iddiayı en iyi hangi biçim gösterir (`references/veri_gosterimi.md`), tek sütun mu çift sütun mu olmalı. Mevcut kompozisyonu boyamak yetmez. Şekil etiketleri (`fig:...`) ve şeklin taşıdığı sayılar korunur; birleştirme ya da bölme gerekiyorsa gerekçesiyle önerilir, kendiliğinden uygulanmaz.
6. Profesyonellik ölçütü basım boyunda bakınca şudur: yazılar hizalı ve tek merdivende, çakışma ve sıkışma yok, çizgi kalınlıkları tutarlı, boşluklar dengeli, gereksiz kutu ve süs yok, her öğe bir iş görüyor. Her PNG Read ile açılıp bakılır; kapıların PASS demesi yetmez.

## Kısıtlar

- GPU kullanılmaz (başka projenin eğitimi çalışıyor); konteyner ya da GPU isteyen görüntü paneli üretilmez, mevcut görüntü dosyaları kullanılır. Başka projelerin konteyner ve tmux oturumlarına dokunulmaz. Başkasının açtığı Visio penceresi kapatılmaz.
- Değişmeyecekler: `paper/figures` (kök, visio/, charts/, final/, konsey/), `paper/figures_v2`, `paper/manuscript`, `paper/manuscript_tr`, `paper/manuscript_v2`, `paper/bildiri`, `paper/submission/Drawing_drafts` ve `Drawing_drafts_v2`, `results/`, `experiments/`, `scripts/`, `raporlar/konsey_2026-10-29`. Skill klasöründe (`C:\Users\cagri\.claude\skills\visio-cizici` ve `C:\Users\cagri\projects\cc_duzen`) değişiklik gerekiyorsa yapılmaz; "takildim" alanına yazılır.
- Yeni dosyalar yalnız `paper/figures_v3/` ve `raporlar/sekil_v3_2026-12-24/` altına yazılır. `paper/manuscript_v3/` bu aşamada (AŞAMA 1) açılmaz.
- Çizilen her sayı bir dosyadan okunur ve kanıt dosyasına kaynağıyla yazılır; karantinalı kaynak (run1, run2, run3, C1 öncesi) kullanılmaz; geçerli kaynaklar `results/C1_REFERANS_FOYU.md`, `results/c1_*`, `results/q1/*`. Pikselden sayı tahmini yok. PASS almayan şey PASS diye yazılmaz.
- git commit, add, push yapılmaz. Soru sorulmaz; belirsizlikte en makul okuma seçilir ve "Karar: ... çünkü ..." diye yazılır.
- Türkçe rapor düz paragraf ve tablolarla yazılır; koyu etiketle açılan paragraf, uzun tire ve gereksiz madde yığını yok.
- Dış servise e-posta ya da kullanıcı bilgisi gönderilmez.
