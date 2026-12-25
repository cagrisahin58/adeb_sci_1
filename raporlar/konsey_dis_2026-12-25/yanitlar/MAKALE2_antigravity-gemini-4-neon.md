# Makale Denetimi, İkinci Aşama (MAKALE2) — `antigravity-gemini-4-neon`

## Hüküm

Bu revizyon makaleyi belirgin biçimde olgunlaştırmış ve birinci aşamada verdiğim Büyük Revizyon kararını **Küçük Revizyon (Minor Revision)** düzeyine taşımıştır; derlenmiş PDF'yi karar listesini açmadan okuduğumda yazdığım ilk hüküm (`ilk_hukum.md`: Küçük Revizyon) ikinci adımda kaynak dosyalar, föy, ön kayıtlar ve şekiller incelendikten sonra değişmemiştir. M17 üç terimli ayrışım düzeltmesi (T2), süreç günlüğü dilinin temizlenmesi (T8), Şekil 5, 6 ve 11'deki görsel/kavramsal düzeltmeler (T9), iddia–kanıt ve küçük metin düzeltmeleri (T12, T14, T15) ile 26 sayfa kapak mektubu uyumunun sağlanması makaleyi Q1–Q2 (IEEE Access) düzeyinde güçlü bir metodolojik-ampirik çalışma konumuna getirmiştir. Buna karşılık T10'a açıkça **İTİRAZ** ediyorum: makalenin kendi manşetini sınırlayan İkinci Ek'in (özellikle Blok G) ve 7 Kasım keşifsel analizlerinin (Bölüm IV-H ve M17) kayıt metni, betikleri ve türetilmiş kayıtlarının kamuya açık GitHub deposunda bulunmaması gönderime doğrudan engeldir. Bu depo açığı kapatılıp birkaç küçük gönderim öncesi temizlik (ATEEC 2026 künye biçimi, Özet'te tireli sözcük payı, Tablo 8'in Şekil 5 altyazısındaki öne atfı) yapıldığında makale hakem değerlendirmesine güvenle gönderilebilir.

---

## Karar Oy Tablosu (T1–T16)

| Karar | Oy | Tek cümlelik neden | Kanıt |
|---|---|---|---|
| T1 | ÇEKİNCE | 26 sayfa ve 27. sayfa taşmasının giderilmesi kapak mektubuyla uyumludur, ancak 16 şekil + 14 tablo ve Ek A hâlâ 20 sayfa önerisini aşmaktadır. | `main.pdf` s. 1–26; `cover_letter.tex:78`; `07_appendix.tex:23-85` |
| T2 | TEYİT | Ortak maskede panel kırılganlığının sadeleşmemesi nedeniyle geçersiz 0,577/0,495 paylarının çıkarılıp üç terimli ayrışımın (0,812 / 0,725; kayma 0,213) eklenmesi matematiksel olarak doğrudur. | `04_experiments.tex:429` (PDF s. 16); `C1_REFERANS_FOYU.md:3229-3273` |
| T3 | ÇEKİNCE | `-0.021` değerinin artık farkı diye adlandırılıp H1'den ayrılması ve keşifsel okumaların eklenmesi yerindedir, ancak başlıkla Blok G hükmü arasında hafif bir çerçeve gerilimi sürmektedir. | `main.tex:66-68,138`; `04_experiments.tex:512,515` (s. 16–17); `05_discussion.tex:19-21` |
| T4 | ÇEKİNCE | Blok A (`-0.034`), Blok B (kesinti ve 3 Aralık tekrarı) ve $\epsilon=16/255$ (`+0.150`) tam şeffaflıkla raporlanmıştır, ancak çözümsüz kalan V-scr+ hücresi sıfırdan mimari–sağlamlık karışmasını açık bırakmaktadır. | `04_experiments.tex:472-562`, Tablo 8–9 (s. 17–19); `05_discussion.tex:72` |
| T5 | ÇEKİNCE | Altı sonradan ve sekiz üretilmemiş çözümleme envanteri ön kayıtlarla tutarlıdır, ancak Şekil 5 kartı S8-6 kısmi hesabını anmaz ve sonradan hesaplanan iki gradyan analizi Bölüm IV-G'de sayısal olarak görünmez. | `03_methodology.tex:299,313` (s. 8, 10); Şekil 5 (s. 9); `04_experiments.tex:360-380` |
| T6 | ÇEKİNCE | Özet 248 boşluklu sözcükte kapsamı ve temel sınırları dürüstçe verir, ancak tireli ayrıştırmada 291 belirtece ulaşır ve Blok A'nın negatif $\sigma_T$ sınırını dışarıda bırakır. | `main.tex:138` (s. 1); Python sözcük sayımı (248 / 291) |
| T7 | ÇEKİNCE | 92 kaynağın tamamı metinde atıflı ve yeni bağlam düzeltmeleri (Aldahdooh, West, Hofman, Xie 2019) yerindedir, ancak klasik Holm 1979 ve Hoyer 2004 atıflarının doğrulanamadığı gerekçesiyle dışlanması zayıftır. | `references.bib` (92 girdi); `04_experiments.tex:512`; `05_discussion.tex:60`; `07_appendix.tex:38` |
| T8 | TEYİT | "An internal review" ve operasyonel günlük ifadeleri ana metinden tamamen ayıklanmış, ön kayıt karmaları yalnızca uygun denetim bağlamında bırakılmıştır. | `03_methodology.tex:299-313` (s. 8–10); `04_experiments.tex:451`; `07_appendix.tex:140` |
| T9 | ÇEKİNCE | Şekil 5, 6, 11 düzeltmeleri, 1–16 şekil atıf sırası ve Tablo 11/12'nin eklerde tanıtılması yerindedir, ancak ana metin Tablo 8 hâlâ Şekil 5 altyazısında Tablo 3–7'den önce anılmakta ve bazı şekillerde küçük görsel pürüzler sürmektedir. | `03_methodology.tex:281` (s. 9); `07_appendix.tex:73,140`; `fig1`, `fig4`, `fig10`, `addendum_sigma_omega`, `fig14` |
| T10 | İTİRAZ | Makalenin ana başlığını sınırlayan İkinci Ek (Blok G) ile 7 Kasım keşifsel çözümlemelerinin kayıt metni, betikleri ve kayıtları kamuya açık depoda olmadan gönderim ciddi yeniden üretilebilirlik açığı doğurur. | `main.tex:181` (s. 24); `declarations.txt:57`; `cover_letter.tex:90` |
| T11 | ÇEKİNCE | Yapay zekâ ve CRediT beyanları IEEE politikasıyla uyumludur, ancak henüz kabul edilmemiş ATEEC 2026 bildirisinin `Proc. ATEEC 2026` biçiminde kaynakçalanması gönderim öncesi güncellenmeli ve ön sürüm eklenmelidir. | `references.bib:472-478`; `01_introduction.tex:41` (s. 2); `main.tex:189`; `declarations.txt:109-157` |
| T12 | TEYİT | Altı küçük düzeltmenin tamamı (TGR uyarlama kaydı, ImageNetV2 normalizasyonu, literatür tarama tarihi, Blok G bootstrap kaydı, üç davranışsal okuma adı, SVHN tarifi) eksiksiz ve doğru uygulanmıştır. | `01:39`; `02:41`; `03:64,86,201`; `04:289,300`; `05:19,60` |
| T13 | ÇEKİNCE | Kayıtlı görüntü-bootstrap kurallarının korunup koşu varyansı sınırının metne ve Tablo 8 dipnotuna eklenmesi ile H2 Welch-Holm `0.0415` değerinin verilmesi doğrudur, ancak Tablo 8 ana sütunu ve Şekil 12(b) göstergesi bu ayrımı görsel olarak öne çıkarmaz. | `04_experiments.tex:182,451,496` (s. 11, 16–17); `addendum_sigma_omega.png` (s. 18) |
| T14 | TEYİT | Altı iddia–kanıt düzeltmesinin tamamı (zayıf kaynak tanımı, R32–R224 köprüsü, Mahmood öngörüsü, protokol özdeşliği sınırları, Ek C "within", H3 ortalama okuması) metne tutarlı biçimde işlenmiştir. | `01:16,27`; `04:192,197,574`; `05:24,37`; `07:128` |
| T15 | TEYİT | Ana kayıt, birinci ek ve ikinci ek öncesinde görülen veriler, iki kural değişikliği ve A/G bloklarının kör olmadığı ön kayıt belgeleriyle uyumlu biçimde genişletilerek beyan edilmiştir. | `03_methodology.tex:303,306` (s. 8–10); `ON_KAYIT_2026-10-29.md` §1, §8; `ON_KAYIT_EK_CURUTME_2026-11-08.md` §1 |
| T16 | TEYİT | Kısaltma sırasında yalnızca keşifsel yan sayıların metinden çıkarılıp kayıtlı sınamaların tümüyle korunması uygundur; kayıp herhangi bir bağlayıcı çıkarımı etkilemez. | Bölüm IV ve Ekler geneli (`04_experiments.tex`, `07_appendix.tex`) |

---

## Sorulara Yanıtlar

### Soru 1: T1–T16 Kararlarının Ayrıntılı Denetimi

- **T1 (Uzunluk) — ÇEKİNCE.**  
  Makale 27 sayfadan (s. 27'deki 5 satırlık biyografi taşmasıyla) temiz biçimde **26 sayfaya** inmiş, ana metin 22. sayfada bitmiş ve `cover_letter.tex:78` ile derlenmiş `main.pdf` (26 sayfa) arasındaki sayfa uyuşmazlığı kapanmıştır. IEEE Access 20 sayfa üzerinde kesin ret koymadığından ve kapak mektubu uzunluk gerekçesini açıkça sunduğundan karar kabul edilebilir sınırdadır. Çekincem şudur: 16 şekil ve 14 tablo (30 görsel/tablo nesnesi) ile önceki ATEEC 2026 bildirisinden kalan Ek A (`07_appendix.tex:23-85`, PDF s. 22–23) ana dosyada tutulduğu için bir hakem ilk turda Ek A–D'nin çevrim içi ek malzemeye (Supplementary Material) taşınmasını isteyebilir.

- **T2 (Her-ikisi-doğru protokolünde simetrik pay) — TEYİT.**  
  Tutarlı her-ikisi-doğru protokolünde bir panel üyesi $c$'nin beyaz-kutu kırılganlığı $w_c$, eşleştiği kaynakla (ResNet veya ViT) ortak doğru kümesine göre değiştiği için $G = \frac{1}{|P|}\sum_{c\in P}[\log T_{Rc} - \log T_{Vc}]$ ifadesinden $\log w_c$ sadeleşmez. İki terimli geçersiz payların (`0.577` ve `0.495`, `C1_REFERANS_FOYU.md:2919,2924`) kaldırılıp panel kırılganlığı kaymasının (`0.213` CIFAR-10, `0.258` CIFAR-100) ayrı üçüncü terim olarak verilmesi ve simetrik/(simetrik + yönlü) payının (`0.812` ve `0.725`, `04_experiments.tex:429`, PDF s. 16; `C1_REFERANS_FOYU.md:3240-3245`) keşifsel etiketiyle raporlanması matematiksel açıdan tam yerindedir.

- **T3 (İkinci ekin G bloğu) — ÇEKİNCE.**  
  `-0.0210` niceliğinin *"residual difference"* diye adlandırılması (`main.tex:138`, `01_introduction.tex:30`, `04_experiments.tex:512`), H1'in düzeltilmiş hâli olmadığının açıkça belirtilmesi (`04_experiments.tex:515`), kayıtlı hükmün (*"largely explained by the robustness level"*) değiştirilmeden korunup aile içi eğimlerin (`-2.096`, `-0.626`), ResNet uzatmasının (`-0.182`) ve birlikte kestirilen aile teriminin (`-0.043`) keşifsel okuma olarak eklenmesi bilimsel olarak çok sağlamdır. Tartışma'da (`05_discussion.tex:21`, PDF s. 21) *"Different"* sözcüğünün mimaride yer alan bir neden değil, bu panele ölçülen benzemezlik olduğu netleştirilmiştir. Çekincem yalnızca başlığın (*"Less a Weak Source than a Different One"*, `main.tex:66-68`) sağlamlık düzeyinin belirleyiciliğini yansıtmaması ve bazı hakemlerin başlık–Blok G gerilimini sorgulama olasılığıdır.

- **T4 (İkinci ekin olumsuz ve sınırlı sonuçları) — ÇEKİNCE.**  
  Olumsuz ve sınırlı sonuçların tamamı — Blok A'nın negatif $\sigma_T$ farkı (`-0.034 [-0.048, -0.019]`, `04:548`, Tablo 8), Blok B'nin zaman sınırında kesilip eşleşme koşullarını kaçırması ve 3 Aralık tekrarının temiz doğruluk eşiğini (`88.00`) geçemeyip sonuç üretmemesi (`04:542`, `03:310`), $\epsilon=16/255$'te keşifsel $\rho(\text{V-scr}) = +0.150$ (`[+0.146, +0.154]`, `04:562`, Tablo 9, Şekil 11) — dürüst ve görünür biçimde raporlanmıştır. Raporlama açısından kusursuzdur; çekincem, V-scr+ hücresinin kesintisiz yeniden eğitilmemesinin sıfırdan satırdaki mimari–yakınsama karışmasını açık bırakmasıdır (`05_discussion.tex:57,72`). Yazarın bunu Gelecek Yönelimler'e bırakma kararı hakem sürecine taşınabilir bir sınırlılıktır.

- **T5 (Kayıtlı çözümlemelerin sayımı) — ÇEKİNCE.**  
  `03_methodology.tex:299,313` (PDF s. 8, 10) ile Şekil 5'in (`fig5_registry_map.png`, PDF s. 9) alt kartları `ON_KAYIT_EK_B8_B10_2026-10-30.md` (§4.4, §5.7, §6.4) ve `ONKAYIT_SAPMALAR.md` kayıtlarıyla örtüşmektedir (6 sonradan hesaplanan, 8 hiç hesaplanmayan, S8-6 kısmi, S8-4 koşul tetiklenmediği için uygulanmayan). İki küçük çekince: (i) T5'in de belirttiği gibi Şekil 5 alt kartı S8-6 kısmi hesabını anmaz; (ii) `03_methodology.tex:313` sonradan hesaplanan üç gradyan analizini (*"S10-3, the Mantel tests on images that both models classify correctly, and the ViT-minus-ResNet difference in panel alignment"*) adıyla listelerken, Bölüm IV-G (`04_experiments.tex:360-380`) bunlardan yalnızca S10-3'ü sayısal olarak verir, öteki ikisinin değerlerini metne taşımaz; dikkatli bir okur metinde o sayıları arayabilir.

- **T6 (Özet) — ÇEKİNCE.**  
  `main.tex:138` (PDF s. 1) boşlukla ayrılmış **248** sözcüktür (`python` sayımı: 248), kapsam cümlesi (*"Unless noted, results concern target-correct log rates, this panel and CIFAR-10 at $\eps=8/255$"*) çok nettir; Blok G (`-0.021`), CIFAR-100 çürütmesi (`+0.143`), her-ikisi-doğru, $\epsilon=16/255$ ve logit sınırları özetin içine alınmıştır. İki çekince: (i) tireli birleşik sözcükler ayrı sayıldığında (`re.findall(r'[A-Za-z0-9]+', abs_txt)`) 291 belirtece ulaşılmaktadır — IEEE portalı tireleri bölerse 250 sınırına takılabilir; (ii) Blok A'nın negatif $\sigma_T$ sonucu özet dışında bırakılmıştır (sözcük sınırı nedeniyle anlaşılır, yine de "different" okumasının önemli bir sınırıdır).

- **T7 (Kaynakça) — ÇEKİNCE.**  
  `references.bib` toplam **92** benzersiz girdi içerir ve tüm 92 girdi metinde en az bir kez atıflanmıştır (0 kullanılmayan, 0 eksik; Python doğrulaması). `xie2019improving` `[91]` eklendi (`05:60`), Aldahdooh `[10]` dergi özetiyle sınırlandırıldı (`01:14`, `05:37`), West `[88]` son evrişim aşamasındaki ters yönle bağlandı (`04:512`), Hofman `[85]` ön kayda bağlandı (`03:299`). Ayrıştığım kalemler: (i) **Holm 1979** ve **Hoyer 2004** — metinde `McNemar 1947`, `Efron 1979`, `Schuirmann 1987`, `Hurley & Rickard 2009` atıflanırken, her ailede kullanılan Holm düzeltmesi ve Tablo 10'daki Hoyer seyrekliği için bu iki klasik dergi makalesinin (S. Holm, *Scand. J. Stat.* 1979; P. O. Hoyer, *JMLR* 2004) "DOI/arXiv doğrulanamadı" gerekçesiyle dışlanması zayıftır; (ii) **Tramèr et al. 2017** ve **Ilyas et al. 2019** çekişmeli altuzay ve gürbüz/gürbüz-olmayan özellik tartışması için doğal bağlamdır (hakem sürecine bırakılabilir).

- **T8 (Süreç anlatımı) — TEYİT.**  
  Tüm `.tex` dosyalarında yorum satırları hariç regex taraması (`internal review`, `council`, `konsey`, `fable`) sıfır metin eşleşmesi vermiştir (`main.tex`'te yalnızca `\input{macros_konsey}` dosya adı geçer). Birinci aşamada eleştirdiğim *"an internal review"* (4 kez) ve *"launch script printed one source's log lines"* ifadeleri temizlenmiştir (`03:299-313`, `04:451`, `07:140`). Dondurma commit'lerinin ve SHA-256 başlangıcının Yöntem ve Veri Erişimi bölümlerinde kalması ön kayıtlı bir makale için uygundur.

- **T9 (Şekil birleştirmeleri ve tablolar) — ÇEKİNCE.**  
  Büyük iyileştirmeler: 16 şeklin tamamı artık kesin 1–16 sırasıyla atıflanmaktadır (Python ilk-atıf doğrulaması); Şekil 11 (`fig12_estimates_forest.png`, s. 17) öngörülen büyüklük (gri), eşdeğerlik bandı (bej) ve çürütme çizgisini (kahverengi kesikli) temiz biçimde ayırmış ve `[0.146, 0.154]` etiketini sağ sütuna taşımıştır; Şekil 5 (`fig5_registry_map.png`, s. 9) ImageNetV2 satırlarından hatalı bej bandı kaldırmış ve H10/H10k'ya `≥` eklemiştir; Şekil 6 (`fig7_source_gap_split.png`, s. 12) `G = 0.10` sınırını ve yıldızlı Liu çiftini netleştirmiştir; Tablo 11 ve Tablo 12 sırasıyla Ek A (`07:73`) ve Ek D (`07:140`) metinlerinde artık açıkça tanıtılmaktadır. Ayrıştığım kalemler: (i) **Tablo 8 ilk atfı** — T9 yalnızca *ek* tablolarının sırasından söz etmektedir, ancak ana metin tablosu olan `Table 8` (`tab:addendum_blocks`), Şekil 5 altyazısında (`03:281`, s. 9) Tablo 3–7'den önce anılmaktadır; (ii) **Tablo 11'in konumu** — saldırı tarafı sınaması hâlâ "Behavioral Measurements of the Pair" (Ek A) içinde durmaktadır; (iii) **Kalan küçük şekil pürüzleri** — `fig1_study_overview.png` (panel a/c'de 20 model varken panel d'de 8 Kasım İkinci Ek yer alır; panel b'deki `one sheet per CNN` başlığına karşın ImageNetV2 tek kare çizilmiştir), `fig10_attack_side.png` (R32 satırlarında PGD-10, momentum PGD ve seçim halkası üst üste biner), `fig4_panel_members.png` (`panel CNN` ile `secondary CNN` gri ton farkı çok düşüktür), `addendum_sigma_omega.png` (panel b göstergesi `90% interval` yazar, `image-bootstrap` belirtmez) ve `fig14_protocol_sets.png` (SVHN ekseninde negatif değerler için `0` solunda işaret çizgisi yoktur).

- **T10 (Açık depo) — İTİRAZ.**  
  `main.tex:181` (s. 24), `declarations.txt:57` ve `cover_letter.tex:90` İkinci Ek'in (8 Kasım 2026) kayıt metni, kayıtları, betikleri ve kontrol noktaları ile 7 Kasım 2026 keşifsel analizlerinin kamuya açık GitHub deposunda (`github.com/cagrisahin58/cnn-vit-robustness-protocols`) **bulunmadığını** açıkça yazmaktadır. Bu durumu şeffaf biçimde bildirmek açığı kapatmaz: makalenin en sonuç doğurucu bulgusu (*"The most consequential result limits our own headline"*, `04:512`, Blok G), yeni M17 üç terimli ayrışımı (`04:429`) ve tüm Bölüm IV-H/IV-I doğrulamaları bu yayınlanmamış aşamalara dayanmaktadır. CC-BY-NC-4.0 lisanslı SWSL ağırlık noktalarının dağıtılmaması doğrudur; ancak kayıt metni, sapma kayıtları, analiz betikleri ve örnek/özet kayıtları gönderim öncesinde kamuya açık depoya eklenmelidir.

- **T11 (Değişmeyen beyanlar) — ÇEKİNCE.**  
  Yapay zekâ beyanı (`main.tex:189`, `declarations.txt:128`) ve CRediT yazar katkı beyanı (`declarations.txt:138-157`) birbiriyle ve IEEE'nin üretken yapay zekâ politikasıyla uyumludur (yapay zekâ CRediT rolü alamaz; insan yazarlar tüm sayıları doğruladığını ve sorumluluğu üstlendiğini açıkça beyan eder). Ayrıştığım kalem **ATEEC 2026 kaynakça kaydıdır** (`references.bib:472-478`, `[16]`): henüz kabul edilmemiş bir bildirinin `in Proc. ATEEC 2026` olarak basılması IEEE üretim standartlarıyla çelişebilir (`submitted for publication` biçiminde düzenlenmeli, güncel kabul/inceleme durumu doğrulanmalı ve örtüşme denetimi için ön sürüm PDF'si gönderim ekine konmalıdır).

- **T12 (Küçük düzeltmeler) — TEYİT.**  
  Karar listesindeki altı kalemin tamamı tek tek doğrulandı ve yerinde uygulandığı görüldü: (1) TGR'nin uyarlanmış ve doğrulanmamış olduğu `03:64`, `04:289`, Şekil 9 altyazısı (`04:300`) ve `05:60`'ta yazılı; (2) ImageNetV2 normalizasyonunun her RobustBench modelinin kendi uyguladığı gibi bırakıldığı ve Singh çiftlerinde yalnızca ViT-S'in model içi normalizasyon yaptığı `03:201`'de (s. 7) yazılı; (3) literatür tarama tarihi `02:41`'de (s. 3) *"run in October 2026 and updated in December 2026"* olarak güncellenmiş; (4) Blok G aralığının görüntü bootstrap'i olduğu `05:19`'da (s. 20) yazılı; (5) üç davranışsal okuma `01:39`'da (s. 2) *"about gradient locality, attention under attack and transformer-specific attacks"* diye adlandırılmış; (6) SVHN çiftlerinin eğitim ve saldırı tarifi `03:86`'da (s. 4–5) iki cümleyle eklenmiş.

- **T13 (Koşular arası değişkenlik) — ÇEKİNCE.**  
  Kayıtlı kurala sadık kalarak A–G bloklarında görüntü-bootstrap hükümlerini değiştirmemek, `04:451`'de (*"so their verdicts hold for the trained checkpoints and do not extend to new training runs"*) kapsamı netleştirmek, Tablo 8 dipnotuna (`04:496`) koşular arası keşifsel $t$-aralıklarını (A $\sigma_T$: `[-0.145, +0.078]`; C2: `[-0.028, +0.103]` ve `[-0.116, +0.068]`) koymak ve H2 için Welch-Holm `p = 0.0415` değerini `04:182`'de vermek önemli bir iyileşmedir. Çekincem: Tablo 8'de `negative` ve `intermediate` yazan satırlarda dipnota yönlendiren satır içi işaret yok, ve Şekil 12(b) göstergesinde hâlâ yalnızca `90% interval` yazıyor (görüntü-bootstrap bilgisi yalnız altyazıda kalıyor).

- **T14 (İddia ile kanıt uyumu düzeltmeleri) — TEYİT.**  
  Altı kalemin tamamı doğrulandı: (1) *"weak transfer source"* `01:16`'da bir kez tanımlandı, küçük $\rho$'nun kaynağa içkin zayıflığı dışlamadığı `01:27` ve `05:24`'te yazıldı; (2) 32–224 piksel köprüsünün H1 ile sınanmadığı `04:197`'de belirtildi; (3) Mahmood ve ark. `-0.59` puanı `05:37`'de $p=1$ varsayımıyla öngörü olarak ifade edildi; (4) protokol özdeşliğinin yalnız hedef-doğru ile koşulsuz oranları bağladığı ve `0.877` / `1.58` değerlerinin sırasıyla standart WideResNet ve temiz ViT-Tiny'ye ait olduğu `04:574`'te netleştirildi; (5) Ek C'de `"within the 0.18 to 1.83 points"` (`07:128`, s. 23) düzeltildi; (6) H3'ün iki başlatma üzerinden ortalama olduğu `04:192`'de açıkça belirtildi.

- **T15 (Kayıttan önce görülen veriler) — TEYİT.**  
  `03_methodology.tex:303` ve `03:306` (s. 8–10) ön kayıt belgelerindeki (`ON_KAYIT_2026-10-29.md` §1 ve §8; `ON_KAYIT_EK_B8_B10_2026-10-30.md` §1; `ON_KAYIT_EK_CURUTME_2026-11-08.md` §1) beyanlarla birebir tutarlıdır. Üç tohum çifti, 8 modelli havuz, sahte koşu, $\le 200$ görüntülük duman matrisleri, momentum/TGR denemeleri, kısaca eğitilmiş tasarım hücreleri, CIFAR-10 $\rho$ tablosu ve CIFAR-100 doğrulukları, tek CIFAR-100 kaynağının görülmesi, iki kural değişikliği ve A/G deneme çıktıları (`-0.029`, `-0.029 [-0.045, -0.016]`) eksiksiz beyan edilmiştir.

- **T16 (Metinden çıkan keşifsel sayılar) — TEYİT.**  
  Kayıtlı sınamaların tamamı (kestirim, aralık, Holm $p$, karar) korunmuş, yalnızca keşifsel yan sayıların bir kısmı (8 modelli havuz eğimleri, H1/H3 Welch-Holm $p$, dolaşım RMS vb.) uzunluk yönetimi için föyde bırakılmıştır. Ana çıkarımlarda hiçbir bilgi kaybı oluşmamıştır (yalnızca Soru 4'te belirtilen bir iki önemsiz kısaltma artığı/yorum kalıntısı mevcuttur).

---

### Soru 2: Birinci Aşama (`MAKALE1G_antigravity-gemini-4-neon.md`) Bulgularının Durumu

Aşağıdaki tablo, birinci aşama raporumdaki tüm bulguların bugünkü dosyalardaki durumunu eksiksiz izlemektedir:

| Birinci aşama bulgusu (`MAKALE1G`) | Durum | Bugünkü dosyadan kanıt |
|---|---|---|
| **§1 Zayıf Yan 1 (major):** Başlık/çerçeve ile Blok G/B/A gerilimi; eşleştirilmiş V-scr+ eksikliği | **kısmen kapandı** | Blok G `-0.021` artık farkı diye netleştirildi, H1'den ayrıldı ve "Different" Tartışma'da açıklandı (`main:138`, `01:30`, `04:512,515`, `05:19-21`); başlık değişmedi ve V-scr+ yeniden eğitilmedi (`05:72`). |
| **§1 Zayıf Yan 2 (major):** İkinci Ek ve 7 Kasım analizlerinin kamusal depoda olmaması | **açık** | `main.tex:181` (s. 24), `declarations.txt:57`, `cover_letter.tex:90` bunların hâlâ açık depoda olmadığını beyan ediyor (T10). |
| **§1 Zayıf Yan 3 (major):** $n=2$ ve A–G bloklarında görüntü-bootstrap vs koşu $t$-aralığı ayrımı | **kısmen kapandı** | `04:451` (s. 16) ve Tablo 8 dipnotu (`04:496`, s. 17) koşu varyansı olmadığını ve sıfırı kesen $t$-aralıklarını ekledi, `04:182` H2 Welch-Holm `0.0415` verdi; Tablo 8 ana sütunu ve Şekil 12(b) göstergesi değişmedi. |
| **§1 Zayıf Yan 4 (major):** 27 sayfa aşırı uzunluk, 5 satırlık s. 27 taşması, araştırma günlüğü anlatımı ve Ek A | **kısmen kapandı** | 26 sayfaya indi, s. 27 taşması bitti, "an internal review" günlük dili temizlendi (`03:299-313`, `04:451`); 16 şekil, 14 tablo ve Ek A ana PDF'de kaldı (T1). |
| **§1 Zayıf Yan 5 (minor):** Karma-kayıplı AT ve uyarlanmış/doğrulanmamış TGR'nin bölüm IV-E ve Şekil 9'da belirtilmesi | **kapandı** | `03:64`, `04:289`, Şekil 9 altyazısı (`04:300`) ve `05:60` TGR'nin doğrulanmamış uyarlama olduğunu açıkça belirtiyor (T12). |
| **§2A Bulgu 1 (major):** Giriş'te "üç davranışsal okuma"nın adlandırılmaması | **kapandı** | `01_introduction.tex:39` (s. 2) artık *"about gradient locality, attention under attack and transformer-specific attacks"* diye adlandırıyor (T12). |
| **§2A Bulgu 2 (minor):** Özet'te Blok A negatif $\sigma_T$ ve Blok C2 ölçek etkileşimi sınırı | **kısmen kapandı** | Özet (`main.tex:138`) *"larger pre-training did not extend this"* ifadesini ve Blok G/C100/16/255/both-correct/logit sınırlarını içeriyor; Blok A negatif $\sigma_T$ sözcük sınırı nedeniyle özet dışında kaldı (T6). |
| **§2A Bulgu 3 (minor):** ImageNetV2 RobustBench normalizasyon açıklamasının eksikliği (`ONKAYIT_SAPMALAR.md:55`) | **kapandı** | `03_methodology.tex:201` (s. 7): *"and with normalization left as each RobustBench model applies it, which in the Singh et al. pairs only the ViT-S does internally."* (T12). |
| **§2A Bulgu 4 (minor):** Tablo 8'de görüntü-bootstrap hükümlerine karşı koşu $t$-aralıklarının görünürlüğü | **kısmen kapandı** | Tablo 8 dipnotuna (`04:496`) üç sıfır-kesen $t$-aralığı eklendi; ana sütunda satır içi uyarı işareti yok (T13). |
| **§3 Uzunluk planı:** 17–19 sayfa hedefi, Ek A–D'nin Supplementary Material'e taşınması | **açık** | Yazar kararıyla 26 sayfada ve tüm eklerle ana dosyada bırakıldı (T1). |
| **§4 Şekil 1 (major):** Şekil 11'de (H1/H2) öngörülen büyüklük ile kayıtlı karar bölgesinin aynı bej gölgede karışması | **kapandı** | `fig12_estimates_forest.png` (PDF s. 17) gri `predicted size`, bej `equivalence band ±0.10` ve kahverengi kesikli `refuted beyond` ayrımını tam kurdu (T9). |
| **§4 Şekil 2 (minor):** Şekil 9'da (`fig10_attack_side.png`) R32 satırlarında üst üste binen işaretler | **açık** | `fig10_attack_side.png` (PDF s. 14) değiştirilmedi; R32 1001–1003 işaretleri hâlâ üst üste biniyor. |
| **§4 Şekil 3 (minor):** Şekil 5'te ImageNetV2 satırında hatalı eşdeğerlik bandı ve H10/H10k'da eksik `≥` | **kapandı** | `fig5_registry_map.png` (PDF s. 9) ImageNetV2 bej bandını kaldırdı ve `≥ 0.5`, `≥ 0.3` ekledi (T9). |
| **§4 Şekil 4 (minor):** Şekil 1'de panel a/c (20 model) vs panel d (28 modelli İkinci Ek) ve `one sheet per CNN` uyumsuzluğu | **açık** | `fig1_study_overview.png` (PDF s. 4) bu iki ayrıntıyı hâlâ taşıyor. |
| **§4 Şekil 5 (minor):** Şekil 4'te `panel CNN` ile `secondary CNN` düşük gri ton kontrastı | **açık** | `fig4_panel_members.png` (PDF s. 8) değiştirilmedi. |
| **§4 Şekil 6 (minor):** Şekil 12(b) göstergesinde `image-bootstrap` belirtilmemesi | **açık** | `addendum_sigma_omega.png` (PDF s. 18) göstergesinde hâlâ yalnızca `90% interval` yazıyor (altyazı belirtiyor). |
| **§4 Şekil 7 (minor):** Şekil 11'de `[0.146, 0.154]` konumu ve Şekil 13 SVHN negatif eksen işareti | **kısmen kapandı** | Şekil 11'de `[0.146, 0.154]` sağ sütuna temizce taşındı (`fig12_estimates_forest.png`); Şekil 13 SVHN ekseninde `0` solunda işaret çizgisi hâlâ yok (`fig14_protocol_sets.png`). |
| **§4 Şekil 8 (minor):** Tablo 4 V-scr AA dipnotu, Tablo 11 yinelemesi, Tablo 5 vs 13 Welch %95/%90 farkı | **kısmen kapandı** | Tablo 4 başlığı (`04:210`) *"V-scr has full-test AutoAttack in Table 1"* bağlantısını ekledi; Tablo 11 ve Tablo 5/13 Welch düzeyi (sütun adında yazılı) değiştirilmedi. |
| **§5A Kaynakça 1 (minor):** Tarama tarihi (Ekim 2026) vs Aralık 2026 West `[88]` uyumsuzluğu | **kapandı** | `02_related_work.tex:41` (s. 3): *"run in October 2026 and updated in December 2026"* (T12). |
| **§5A Kaynakça 2 (minor):** Klause & Bunzel `[89]` tam metin cümlesi doğrulaması | **açık** | `04_experiments.tex:512` metni aynı; tam metne erişim olmadığından "Emin olmadıklarım"da kalır. |
| **§5A Kaynakça 3 (minor):** `05_discussion.tex:60` "input diversity" eksik atfı | **kapandı** | `xie2019improving` `[91]` eklendi (`05_discussion.tex:60`, `references.bib:1009-1018`, T7). |
| **§5A Kaynakça 4 (minor):** `sahin2026behavioral` `[16]` `Proc. ATEEC 2026 ... submitted` biçimi | **açık** | `references.bib:472-478` değiştirilmedi (T11, yazar kararı bekliyor). |
| **§5B Eksik kaynaklar:** Xie 2019; Tramèr 2017, Ilyas 2019, Wu 2020, Paul & Chen 2022 | **kısmen kapandı** | Xie 2019 eklendi (`[91]`); diğer dördü eklenmedi (T7). |
| **§6 Üslup 1 (major):** 4 kez "an internal review" ve günlük dili | **kapandı** | "an internal review" ve "launch script printed..." tümüyle kaldırıldı (`03:299-313`, `04:451`, `07:140`, T8). |
| **§6 Üslup 2–3 (minor):** Kalıp cümle yinelemeleri ve 697 sözcüklük Sınırlılıklar bloğu | **kısmen kapandı** | Metin genel olarak sıkılaştı ve akıcılaştı; "largely explained by (the) robustness level" kalıbı 6 yerde (Özet, Giriş, IV-C, Tablo 8, IV-I, Tartışma, Sonuç) ve uzun Sınırlılıklar paragrafları (`05:57-64`) hâlâ duruyor. |
| **§7 Diğer 1 (major):** Kapak mektubu "26 pages" vs derlenmiş PDF 27 sayfa | **kapandı** | `main.pdf` artık tam **26 sayfa**, `cover_letter.tex:78` ile birebir uyumlu. |
| **§7 Diğer 2 (major):** Tablo 11'in Ek A'da, Tablo 12'nin Ek D'de tanıtılmaması | **kapandı** | `07_appendix.tex:73` Tablo 11'i, `07_appendix.tex:140` Tablo 12'yi açıkça tanıtıyor (T9). |
| **§7 Diğer 3 (minor):** Şekil ve tablo ilk-atıf sıralaması bozuklukları | **kısmen kapandı** | 16 şeklin tamamı artık kesin 1–16 sırasıyla atıflanıyor; Tablo 8 (ana metin tablosu) hâlâ Şekil 5 altyazısında (`03:281`) Tablo 3–7'den önce anılıyor ve Ek tabloları (11–14) gövde atıfları nedeniyle sıra dışı. |
| **§7 Diğer 4 (minor):** Özet'in 250 sözcük sınırına dayanması (tireli sözcük riski) | **kısmen kapandı** | Boşlukla ayrılmış sözcük 250'den **248**'e indi (`main.tex:138`), ancak tireli belirteç sayısı hâlâ 291 (güvenli pay dar). |
| **§7 Diğer 5 (minor):** `PyTorch 2.14.1` / `torchvision 0.29.1` sürüm kaydı | **açık** | `04z_computational.tex:17` (s. 19) aynı; "Emin olmadıklarım"da. |
| **§7 Diğer 6 (minor):** Yapay zekâ beyanı ve kod doğrulaması güveni | **kısmen kapandı** | Beyan açık ve tutarlı (`main:189`, `declarations:128`); ancak T10 (İkinci Ek betiklerinin depoda olmaması) açık kaldığı için kod doğrulama güveni henüz tam değil. |
| **§7 Diğer 7 (minor):** `highlights.txt` sonundaki iç `Source notes` bloğu | **kapandı** | `paper/submission/highlights.txt` (40 satır) artık temiz, iç not bloğu kaldırılmış. |

---

### Soru 3: Hakem Kararı, Q1–Q2 Niteliği ve İki Ayrı Liste

**Bugünkü hâl için hakem kararı:** **Küçük Revizyon (Minor Revision)**.  
**İlk hükümle karşılaştırma:** İlk adımda yalnızca derlenmiş 26 sayfalık PDF'yi okuyarak `raporlar/konsey_dis_2026-12-25/calisma/antigravity-gemini-4-neon/ilk_hukum.md` dosyasına yazdığım ilk hüküm de **Küçük Revizyon** idi. İkinci adımda karar listesini, birinci aşama raporumu, `.tex` kaynaklarını, föyü (M17 dahil), ön kayıt belgelerini ve yüksek çözünürlüklü PNG şekilleri incelemek bu kararı değiştirmedi; tersine, birinci aşamadaki major kusurların neredeyse tamamının (M17 düzeltmesi, 26 sayfa uyumu, Şekil 11/5/6, günlük dili, üç davranışsal okuma, Ek tablo tanıtımları) kapandığını doğruladı ve gönderim öncesi asıl engelin T10 (açık depo eksikliği) olduğunu netleştirdi.

**Q1–Q2 dergi makalesi niteliği:** **Evet.** Makale bugünkü hâliyle IEEE Access (Q1–Q2) standartlarını açıkça karşılayan, hatta ölçüm metodolojisi (Önerme 1 tanımlanabilirlik, $w$–$\bar\tau$–$r$ ayrışımı, Önerme 2 $h$-ölçeği protokol gauge sonucu), ön kayıt şeffaflığı ve olumsuz/çürütülen sonuçları saklamadan raporlama disiplini bakımından dergi ortalamasının belirgin biçimde üzerinde bir çalışmadır.

#### A. Gönderime Engel Gördüğüm Maddeler (Pre-Submission Blockers)
1. **İkinci Ek ve 7 Kasım keşifsel analizlerinin kamuya açık depoya eklenmesi (T10 — major):** SWSL ağırlık noktaları dışındaki tüm İkinci Ek ön kayıt metni (`a65507f`), sapma kayıtları, analiz betikleri (M17 üç terimli ayrışım betiği dahil) ve türetilmiş/örnek bazlı kayıtlar `github.com/cagrisahin58/cnn-vit-robustness-protocols` deposuna eklenmeli ve `main.tex:181`, `declarations.txt:57`, `cover_letter.tex:90` buna göre güncellenmelidir.
2. **ATEEC 2026 kaynakça kaydının ve ön sürüm paketinin gönderime hazırlanması (T11 — minor/idari engel):** `references.bib:472-478` (`sahin2026behavioral`) `Proc. ATEEC 2026` yerine henüz yayımlanmamış/değerlendirmede bildiri biçimine düzeltilmeli ve hakemlerin örtüşmeyi doğrulayabilmesi için bildirinin PDF'si gönderim ekine konulmalıdır.

#### B. Hakem Sürecine Bırakılabilecek Maddeler (Minor / Editorial / Reviewer-Driven)
1. **Uzunluk ve Eklerin taşınması (T1):** 26 sayfa, 16 şekil ve 14 tablo (özellikle Ek A) mevcut hâliyle kapak mektubu gerekçesiyle gönderilebilir; editör veya hakem isterse Ek A–D Supplementary Material'e taşınır.
2. **Başlık–Blok G vurgusu (T3) ve V-scr+ eşleştirilmiş hücrenin eksikliği (T4):** Mevcut dürüst sınırlama cümleleri yeterlidir; hakemler yeni bir kesintisiz V-scr+ koşusu veya başlık revizyonu isterse revizyon turunda ele alınır.
3. **Küçük özet, kaynakça ve şekil/tablo cilaları (T5, T6, T7, T9, T13):** Özetin ~225 sözcüğe indirilerek tireli sözcük payı bırakılması; `Holm 1979` ve `Hoyer 2004` (ve istenirse `Tramèr 2017`, `Ilyas 2019`) atıflarının eklenmesi; Şekil 5 altyazısındaki (`03:281`) Tablo 8 öne atfının `"Section IV-I"` diye değiştirilmesi; Şekil 1 (`20` vs `28`, `one sheet per CNN`), Şekil 4 (`secondary CNN` kontrastı), Şekil 9 (R32 üst üste binen işaretler), Şekil 12(b) (`image-bootstrap` göstergesi) ve Şekil 13 (SVHN negatif eksen işareti) ile Tablo 8'de koşu $t$-aralığı satır içi işaretleri; `05_discussion.tex:64`'teki kısaltılmış sızıntı-denetimi cümlesinin bağlamlandırılması ve `04z_computational.tex:17`'deki `PyTorch 2.14.1` sürümünün son kontrolü.

---

### Soru 4: Revizyonun Getirdiği Yeni Hata/Riskler ve `% FOY` Sayı Doğrulaması

#### A. Revizyon Kaynaklı Yeni Hata ve Risk Taraması

Revizyon ciddi bir sayısal hata, iç çelişki veya şekil–altyazı kırılması **getirmemiştir**. Bununla birlikte revizyon ve kısaltma sürecinden kaynaklanan aşağıdaki **4 küçük (minor)** bulgu saptanmıştır:

1. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/03_methodology.tex:281` (Şekil 5 altyazısı, PDF s. 9).  
   **Kanıt:** Şekil 5 ile eski zaman çizelgesi birleştirilirken (T9) altyazıya *"Table 8 has the rules of the Second addendum"* cümlesi eklenmiştir. `Table 8` bir ek tablosu değil ana metin tablosudur; bu yüzden ana metin tablolarının ilk atıf sırası `1, 2, 8, (12), 3, 4, 5...` biçiminde bozulmaktadır (Python ilk-atıf betiğiyle doğrulandı).  
   **Öneri:** Şekil 5 altyazısında `"Table 8"` yerine `"Section IV-I"` kullanılmalıdır.

2. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/03_methodology.tex:313` (PDF s. 10) vs `paper/manuscript/sections/04_experiments.tex:360-380` (PDF s. 14–15).  
   **Kanıt:** T5 kapsamında genişletilen envanter cümlesi (`03:313`), sonuçlar görüldükten sonra hesaplanan üç gradyan analizini adıyla saymaktadır: *"namely S10-3, the Mantel tests on images that both models classify correctly, and the ViT-minus-ResNet difference in panel alignment."* Oysa Bölüm IV-G (`04:360-380`) ve Tablo 7 bunlardan yalnızca S10-3'ü verir; öteki iki analizin sayısal çıktıları metinde yoktur (yalnızca `ONKAYIT_SAPMALAR.md:51`'de kayıtlıdır). Okur `03:313`'ten sonra bu sayıları Bölüm IV-G'de arayıp bulamayacaktır.  
   **Öneri:** `03:313`'te bu iki analizin sonuçlarının metinde değil kayıt/ek dosyalarda yer aldığı kısaca belirtilmeli ya da her-ikisi-doğru gradyan Mantel aralığı (`0.879–0.928`) tek parantezle Bölüm IV-G'ye eklenmelidir.

3. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/05_discussion.tex:64` (Sınırlılıklar son cümle, PDF s. 22) vs `03_methodology.tex:82` (PDF s. 4).  
   **Kanıt:** Kısaltma sonrasında Sınırlılıklar bölümünün son cümlesi *"Finally, our check of whether selecting checkpoints on images already seen in clean pre-training changes the result answers a weaker question than the one posed, since the identity of the split and the leakage are not separable in its design, and no result here rests on it"* demektedir. Oysa metnin tamamında bu konuya değinen tek yer `03:82`'deki bir cümledir (*"An earlier pair, selected on a validation split that clean pre-training had already seen, gave the same absolute ordering; none of its numbers enters this paper"*). "answers a weaker question than the one posed" ifadesi, bu denetimin ayrıntılı anlatıldığı eski sürümden kalma bir kısaltma artığı gibi okunmaktadır.  
   **Öneri:** Cümle `03:82`'deki tek cümlelik ifadeyle orantılı olacak biçimde kısaltılmalı veya `03:82`'ye açık referans verilmelidir.

4. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/04_experiments.tex:196,587` (LaTeX `% FOY:` yorum satırları; derlenmiş PDF'yi etkilemez).  
   **Kanıt:** T16 ile metinden çıkarılan bazı keşifsel yan sayıların (`M15.3:3054-3057` dolaşım/gürültü; `RobustBench havuzu:1006,1007` havuz eğimleri) `% FOY:` yorum satırları ilgili paragrafların üstünde kalmıştır.  
   **Öneri:** Kaynak–föy izlenebilirlik betiklerinin temiz kalması için metinde artık kullanılmayan satır numaraları `% FOY:` yorumlarından ayıklanmalıdır.

#### B. `% FOY` Yorumlarından `results/C1_REFERANS_FOYU.md` Doğrulaması (8 Sayı Grubu, 3'ü M17'den)

Aşağıdaki 8 sayı grubu (en az 6 gereksiniminin üzerinde; ilk 3'ü doğrudan revizyonda eklenen **M17** bölümünden), `.tex` dosyalarındaki `% FOY:` yorumlarından izlenerek `results/C1_REFERANS_FOYU.md` içinde doğrudan açılıp doğrulanmıştır:

| # | Makaledeki yer | Makaledeki değer | Föy satırı (`results/C1_REFERANS_FOYU.md`) | Föydeki değer | Sonuç |
|---|---|---|---|---|---|
| 1 | `04_experiments.tex:429` (IV-H, PDF s. 16; `% FOY:M17.1:3240,3241`) | CIFAR-10 tutarlı her-ikisi-doğru: $G$ `0.389` $\to$ `0.735`, panel kayması `0.213`, simetrik parça `0.424`, simetrik/(simetrik+yönlü) payı `0.812` | `M17.1`, satır 3240–3241 | Hedef-doğru $G$ `0.389`; tutarlı her-ikisi-doğru $G$ `0.735`, simetrik `0.424`, panel kayması `0.213`, pay `0.812` | **Tutuyor** |
| 2 | `04_experiments.tex:429` (IV-H, PDF s. 16; `% FOY:M17.1:3244`) | CIFAR-100 tutarlı her-ikisi-doğru simetrik/(simetrik+yönlü) payı `0.725` | `M17.1`, satır 3244 | `CIFAR-100 \| tutarli her-ikisi-dogru \| G 0.810 \| simetrik 0.401 \| yonlu 0.151 \| panel kaymasi 0.258 \| pay 0.725` | **Tutuyor** |
| 3 | `04_experiments.tex:429` (IV-H, PDF s. 16; `% FOY:M15.1:2940`; ayrıca `M17.1`) | CIFAR-10 ön kayıt tanımlı her-ikisi-doğru simetrik pay $q = 0.707$ (panel kayması `0.000`) | `M17.1`, satır 3242 (ve `M15.1`, satır 2940) | `CIFAR-10 \| on kayit tanimli her-ikisi-dogru \| G 0.735 \| panel kaymasi 0.000 \| pay 0.707` | **Tutuyor** |
| 4 | `main.tex:138`, `04_experiments.tex:486,512`, `05_discussion.tex:19` (`% FOY:M14.5:2791`) | Blok G artık farkı `-0.0210 [-0.0352, -0.0108]` (Özet/Tartışma 3 ondalık: `-0.021 [-0.035, -0.011]`), temiz CKA kısmi Mantel `+0.231` ($p=0.0058$) | `M14.5`, satır 2791 | `-0.0210 [-0.0352; -0.0108]`, CKA kısmi $\omega$ $r$ `+0.231`, tek yönlü $p$ `0.0058` | **Tutuyor** |
| 5 | `04_experiments.tex:496` (Tablo 8 dipnotu), `04_experiments.tex:515` (`% FOY:M14.8:2871,2887-2889`) | Blok G aile içi eğimler `-2.096` (ViT), `-0.626` (ResNet), ResNet doğrusundan uzatma `-0.182`; koşu $t$ %90 aralıkları: A $\sigma_T$ `[-0.145, +0.078]`, C2 `[-0.028, +0.103]` ve `[-0.116, +0.068]` | `M14.8`, satır 2871 ve 2887–2889 | `-2.096`, `-0.626`, `-0.182`; `[-0.145; +0.078]`, `[-0.028; +0.103]`, `[-0.116; +0.068]` | **Tutuyor** |
| 6 | `04_experiments.tex:182` (IV-D, PDF s. 11; `% FOY:M15.5:3144`) | H2 için Welch serbestlik dereceli Holm $p = 0.0415$ (havuzlanmış Holm $p = 9.0 \times 10^{-4}$) | `M15.5`, satır 3144 (ve `M9.3`, satır 1527) | `H2 \| p Holm (Welch) 0.0415` (havuzlanmış `9.00e-04`) | **Tutuyor** |
| 7 | `04_experiments.tex:542`, Şekil 5 (`% FOY:M16.2:3205; M16.3:3216,3217,3221`) | 3 Aralık B tekrarı: `83` temiz epok, doğrulama eşiği `88.00`, en iyi doğrulamalar `83.05` (tohum 2401) ve `81.55` (tohum 2402) | `M16.2`, satır 3205; `M16.3`, satır 3216, 3217, 3221 | `E_temiz 83`, eşik `88.00`, tohum 2401 `83.05`, tohum 2402 `81.55` | **Tutuyor** |
| 8 | `04_experiments.tex:535,562` (Tablo 9, Şekil 11; `% FOY:M14.7:2849`) | $\epsilon = 16/255$'te keşifsel $\rho(\text{V-scr}) = +0.150$ `[+0.146, +0.154]` | `M14.7`, satır 2849 | `eps 16/255 \| V-scr \| +0.150 \| [+0.146; +0.154]` | **Tutuyor** |

Denetlenen 8 sayı grubunun tamamı (8/8) `results/C1_REFERANS_FOYU.md` ile birebir örtüşmektedir. Ayrıca SHA-256 doğrulamasında `main.pdf`, `main.tex` ve `results/C1_REFERANS_FOYU.md` özetlerinin `MAKALE_KONSEY_2_KARARLAR.md` tablosuyla birebir eşleştiği teyit edilmiştir (`python hashlib.sha256`).

---

### Soru 5: Gördüğüm Başka Her Şey

1. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/sections/07_appendix.tex:44-63` (Tablo 10, PDF s. 22).  
   **Kanıt:** Tablo 10'da yer alan `ViT (native)` sütunu (4×4 yamalı CIFAR-yerel ViT kontrol noktası) tablo başlığında tanımlanmakla birlikte Ek A metninde (`07_appendix.tex:38`) hiç anılmamaktadır; okur bu sütunun neden tabloda bulunduğunu ana metinden çıkaramaz.  
   **Öneri:** Ek A'ya `ViT (native)` sütununu bağlayan yarım cümle eklenebilir (ya da Ek A çevrim içi ek malzemeye taşınırsa orada açıklanır).

2. **Şiddet:** `minor`  
   **Yer:** `paper/manuscript/main.tex:204-206` (PDF s. 26, Yazar Biyografileri).  
   **Kanıt:** İkinci yazar Özal Yıldırım'ın biyografisi yalnızca iki cümledir ve IEEE Access biyografilerinde olağan olan derece/unvan bilgisini içermez.  
   **Öneri:** Gönderim veya baskı aşamasında ikinci yazarın derece ve akademik geçmiş bilgisi bir cümleyle tamamlanabilir.

3. **Not (hata değil, doğrulandı):** İlk PDF okumasında Tablo 1'deki ResNet-18 AT temiz doğruluğu (`85.78±0.36`, `C1_REFERANS_FOYU.md:16`) ile Şekil 13'teki hedef-doğru görüntü sayısı (`8,579`, `C1_REFERANS_FOYU.md:54`) arasında 0,01 puanlık fark dikkatimi çekmişti; ikinci adımda föyden (`M14.1`, satır 2705: `(85.37+85.94+86.05)/3 = 85.7867 -> 85.79%`) bunun salt yuvarlama farkı olduğu ve Şekil 13'ün föy satır 54 ile birebir tuttuğu doğrulandı.

---

## Emin Olmadıklarım

1. **V-scr+ (Blok B) deneyinin tamamlanmış sonucunun ne olacağı:** Her iki tohumda çekişmeli eğitim duvar saati sınırında kesildiği (epok 2 ve 31/34) ve 3 Aralık tekrarında temiz doğruluk eşiği (`88.00`) geçilemediği için, kesintisiz ve eşleşme koşullarını sağlayan bir sıfırdan ViT-Tiny'nin CNN paneline benzerliğinin ResNet-18 ile kapanıp kapanmayacağını mevcut verilerden bilemiyorum.
2. **`PyTorch 2.14.1+cu130` ve `torchvision 0.29.1` sürümleri (`04z_computational.tex:17`, `ONKAYIT_SAPMALAR.md:119`):** İkinci makinenin gerçek çalışma günlüğünü görmediğim için bu sürüm dizgelerinin Aralık 2026 ortamının gerçek çıktısı mı yoksa bir yazım hatası mı olduğundan emin değilim.
3. **Klause ve Bunzel `[89]` (TrustCom 2025) tam metin doğrulaması:** Makalenin tam metnine erişemediğim için `04_experiments.tex:512`'deki *"among standard CNNs no attack shows a consistent correlation across models"* ifadesinin özgün makalenin bulgusunu tam sertliğiyle yansıtıp yansıtmadığından emin değilim.
4. **ATEEC 2026 ön sürümü (`[16]`) ile tam metin örtüşmesi:** `sahin2026behavioral` [16] inceleme malzemesi listesinde bulunmadığından, özellikle Ek A ve Bölüm IV-J metin/tablolarının konferans bildirisiyle metin örtüşme oranının IEEE'nin yeniden kullanım sınırları içinde kaldığını doğrudan doğrulayamıyorum.
5. **TGR uyarlamasının standart ViT üzerindeki davranışı:** Tek bir $\gamma=0.5$ katsayılı TGR uyarlamasının temiz eğitimli standart bir ViT üzerinde yayımlanan transfer kazancını [34] verip vermediği ölçülmediğinden, Bölüm IV-E'deki düşük TGR transferinin ne kadarının çekişmeli eğitimli ViT'lerden, ne kadarının uyarlama farkından kaynaklandığından emin değilim.
