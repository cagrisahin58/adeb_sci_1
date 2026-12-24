# Çürütme zinciri karar tablosu (08-10.11.2026 koşuları, hüküm 24.12.2026)

En önemli sonuç olumsuzdur: G bloğunda ViT ile ResNet modelleri arasındaki benzerlik farkı, modelin kendi kırılganlığı (ω = log w) hesaba katılınca −0,251'den (betimsel ham fark) −0,021'e (ön kayıtlı artık farkı) inmiştir ve ön kayıt kuralına göre benzemezlik büyük ölçüde gürbüzlük düzeyiyle açıklanır; makaledeki "similarity" cümleleri buna göre daraltılır. Bu soruyu doğrudan sınaması beklenen B bloğu karar vermemiştir, çünkü iki eşleşme koşulu da tutmamış ve iki modelin çekişmeli eğitimi paylaşımlı GPU ile kesinti yüzünden süre sınırında kesilmiştir. Büyük ön eğitim verisinin ek etkisi görülmemiş (C1 etkisiz), başlatma etkisinin ViT'ye özgü olduğu okuması ölçek satırında desteklenmemiştir (C2 ara). 2×2 sonuçları ε, adım sayısı ve kontrol noktası seçimi değişince aynı bölgede kalmış (B1-09, B1-18), ancak kural dışı ve ön kayıtsız bir okumada ε = 16/255'te sıfırdan ViT'nin yönlü terimi +0,150'ye çıkarak ±0,10 bandının dışına düşmüştür; "yönlü terim küçüktür" cümleleri bu yüzden ε = 8/255 kaydı almalıdır. Maskeleme işareti çıkmamış (D), başlık A bloğunun kuralına göre korunmuş, A'nın ikinci satırı ise aile yorumunu (CNN'e karşı dönüştürücü) kullanım dışı bırakmıştır.

Hükümler `raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md` dosyasındaki kurallarla verilmiştir ve yeni eşik konmamıştır. Sonuç dosyaları, aksi yazılmadıkça `results/q1/curutme_2026-11-08/` altındadır. Tablolarda iki aralık türü vardır ve birbirleriyle karşılaştırılamaz: A, B, C1, C2 ve G'de görüntü bootstrap'i (B = 2000) kullanılır ve tohum değişkenliğini taşımaz; B1-09 ile B1-18'de koşular üzerinden t aralığı (5 serbestlik derecesi) vardır, görüntülere ve panele koşulludur. Hiçbir blok Holm ailesine girmez. A, B, C1, D ve G ile C2'nin etkileşimi, içlerinde sapma kaydı bulunan bir adım ya da model taşıdığı için ön kaydın §15'ine göre "sapma sonrası" sonuçlardır; hükme etkileri §1 ve §12'dedir. Etkilenen cümle tablolarındaki "etki" sütunu yürütücünün okumasıdır; ön kaydın istediği değişiklik yalnız özet tablonun ilgili sütununda yazandır. Keşifsel etiketli sayılar ön kayıtta yoktur ve hiçbir hükme girmez.

## 1. Özet

| Blok | Değer (%90) | Hüküm | Ön kaydın istediği metin değişikliği | Yorum ya da kullanıcı kararı | Sapma sonrası |
|---|---|---|---|---|---|
| A (§5) | ρ_T(V-IN): +0,026 [−0,004; +0,056]<br>σ_T(V-IN) − σ_T(R224-IN): −0,034 [−0,048; −0,019] | ρ satırı eşdeğer (H doğru), σ satırı negatif (H yanlış) | başlık kalır; aile yorumu kullanılmaz | yorum: XCiT cümleleri üç üyeli değerle güncellenir | evet (S1); hükme etkisi yok |
| B (§6) | σ(V-scr+) − σ(R224-scr): −0,323 [−0,337; −0,308] | betimsel; iki eşleşme koşulu da tutmadı, karar verilmez | hüküm yazılmaz; G birincil okuma | K8 kararı: kırpılma ve iki nedeni Sınırlılıklar'a yazılır; 03.12.2026'da ikinci makinede yapılan tekrar eşiği geçemedi ve kestirim üretmedi (§4, ofis alt başlığı) | evet (S2; S3); hükme etkisi bilinmiyor |
| C1 (§7) | σ(V-IN21k) − σ(V-IN): +0,014 [+0,002; +0,026]<br>ρ(V-IN21k) − ρ(V-IN): −0,011 [−0,035; +0,013] | etkisiz (H yanlış) | tartışma cümlesi daraltılır | yorum: 05_discussion:38 | evet (S3); hükme etkisi yok |
| C2 (§8) | σ(R224-SWSL) − σ(R224-IN): +0,038 [+0,026; +0,048]<br>ölçek etkileşimi [σ(V-IN21k) − σ(V-IN)] − [σ(R224-SWSL) − σ(R224-IN)]: −0,024 [−0,039; −0,007] | ara; "başlatma etkisi ViT'ye özgü" okuması ölçek satırında desteklenmedi | ara olarak raporlanır | yorum: ViT'ye özgülük genellenmez | evet (S3); hükme etkisi yok |
| D (§9) | PGD-10 − AutoAttack, R224_SWSL_s1501 (puan, ilk 1000 görüntü): +6,60 | işaret yok (H doğru); B, C1, C2, A ve G bütün modellerle geçerli | yok | - | evet (S2; S3); hükme etkisi yok |
| G (§10) | ω-düzeltmeli artık farkı, V − R (15 model): −0,021 [−0,035; −0,011]<br>temiz CKA, ω kısmi Mantel r (K = 28): +0,231 (p 0,0058) | gürbüzlükle açıklanır (H yanlış) | "similarity" cümleleri daraltılır | yorum: aralığın sıfırı dışladığı ve ω-aile iç içeliği eklenir | evet (S2; S3); hükme etkisi yok |
| B1-09 (§11) | H1, A^σ_scr, ε = 4/255: −0,323 [−0,388; −0,258]<br>H1, A^σ_scr, ε = 16/255: −0,348 [−0,382; −0,314]<br>H1, A^σ_scr, PGD-50: −0,369 [−0,420; −0,317] | dayanıklı (H doğru); dokuz satırın dokuzu H doğru bölgesinde | yok; ε ve PGD-10 kaydı tetiklenmedi | yorum: "yönlü terim küçük" cümlelerine ε = 8/255 kaydı | hayır |
| B1-18 (§12) | H1, A^σ_scr, son kontrol noktası: −0,345 [−0,426; −0,264]<br>H1, son − seçilen (Δ): +0,020 | seçime bağlı değil (H doğru); üç satır ve üç ortak epok H doğru bölgesinde | yok; kontrol noktası kaydı gerekmez | - | hayır |

## 2. Doğrulama

Zincirin kullandığı 21 dosyanın SHA-256 özeti ön kaydın §16 tablosuyla karşılaştırılmış, hepsi aynı çıkmıştır. Nokta kestirimleri ayrıca dondurulmuş işlevler kullanılmadan, görüntü bazlı ham kayıtlardan (`per_sample_*.npz`) tam örneklem formülüyle yeniden hesaplanmıştır (betik `experiments/q1_curutme_bagimsiz_hesap.py`, çıktı `bagimsiz_hesap.json`). A, B, C1, C2, G, B1-09, B1-18 ve ara epokları kapsayan 38 nicelikte en büyük mutlak fark 0,0008'dir; D bu hesabın dışındadır. Kalan küçük fark, dondurulmuş kestiricinin bölünmüş yarı kullanmasındandır. Kod etiketleri de (`experiments/q1_curutme_cozumleme.py`, satır 152-280) ön kayıt metniyle karşılaştırılmış, kuraldan sapan bir etiket bulunmamıştır. B1-09 ile B1-18'in hazır etiketi yoktur; bu iki blokta kural bu çözümlemede uygulanmıştır.

## 3. A: üç XCiT üyeli karma dönüştürücü paneli (§5)

H doğru bölgesi: ρ_T(V-IN) ≤ +0,10 ve %90 aralığı ±0,10 içinde (eşdeğer); σ farkı ≥ 0 ya da %90 aralığı 0'ı kesiyor ve nokta ≥ −0,05 (ayna). H yanlış bölgesi: ρ_T(V-IN) ≥ +0,15 ve %90 aralığı +0,10'u dışlıyor (yönlü zayıf); σ farkı < 0 ve %90 aralığı 0'ı dışlıyor (negatif).

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| ρ_T(V-IN) | birincil | +0,026 | [−0,004; +0,056] | [−0,009; +0,061] | `cozumleme_A.json` | `sonuc.tum_modeller.blok_sonucu.rho_T_V_IN` |
| σ_T(V-IN) − σ_T(R224-IN) | birincil | −0,034 | [−0,048; −0,019] | [−0,050; −0,017] | `cozumleme_A.json` | `sonuc.tum_modeller.blok_sonucu.sigma_T_fark_VIN_eksi_R224IN` |
| ρ_T(V-scr) | ikincil, betimsel | +0,213 | [+0,173; +0,255] | [+0,165; +0,261] | `cozumleme_A.json` | `sonuc.tum_modeller.blok_sonucu.ikincil_sifirdan.rho_T_V_scr` |
| σ_T(V-scr) − σ_T(R224-scr) | ikincil, betimsel | −0,313 | [−0,330; −0,295] | [−0,334; −0,292] | `cozumleme_A.json` | `sonuc.tum_modeller.blok_sonucu.ikincil_sifirdan.sigma_T_fark_Vscr_eksi_R224scr` |
| ρ_T(R224-scr) | betimsel, karşılaştırma | +0,097 | - | - | `cozumleme_A.json` | `sonuc.tum_modeller.hucreler.R224-scr.rho` |
| ρ_T(R224-IN) | betimsel, karşılaştırma | +0,095 | - | - | `cozumleme_A.json` | `sonuc.tum_modeller.hucreler.R224-IN.rho` |
| ρ_T(V-IN), 28 modelli matris | ikincil | +0,026 | [−0,004; +0,056] | [−0,009; +0,061] | `cozumleme_A_d28.json` | `sonuc.tum_modeller.blok_sonucu.rho_T_V_IN` |
| σ_T(V-IN) − σ_T(R224-IN), 28 modelli matris | ikincil | −0,034 | [−0,048; −0,019] | [−0,050; −0,017] | `cozumleme_A_d28.json` | `sonuc.tum_modeller.blok_sonucu.sigma_T_fark_VIN_eksi_R224IN` |

ρ_T(V-IN) eşdeğerdir: kestirim +0,10'un altında, %90 aralığı ±0,10 içindedir. Kural bu durumda başlığı değiştirmez. σ_T farkı ise negatiftir, yani ImageNet başlatmalı ViT hücre ortalamasında dönüştürücü paneline ResNet'ten daha uzaktır; ayna simetrisi beklentisi tutmamıştır. "Different" cümlesi kalır, aile yorumu kullanılmaz. σ satırının tek XCiT'li panelde de H yanlış bölgesinde olduğu ön kayıttan önce biliniyordu (§1, satır 11), dolayısıyla bu satır yeni bir sürpriz ya da körlemesine bir sınama olarak sunulamaz. Betimsel sıfırdan satırında ρ_T(V-scr) +0,213'tür. Aynı panele karşı ResNet hücreleri de sıfırda değildir (R224-scr +0,097, R224-IN +0,095), dolayısıyla sıfırdan ViT'nin yönlü zayıflığı sıfıra göre değil, ResNet'e göre okunduğunda yaklaşık +0,12'dir. Makalede ρ_T(V-scr) tek başına verilirse bu karşılaştırma da yazılmalıdır. 28 modelli yineleme aynı hücreleri kullandığı için aynı sayıları verir ve bağımsız tekrar sayılmaz.

σ_T farkının işareti tohum düzeyinde kırılgandır. V-IN tohumları −0,808 ve −0,883, R224-IN tohumları −0,817 ve −0,806'dır; V_IN_s2101 bir ResNet tohumundan panele daha yakındır. Fark üç XCiT'in her birinde ayrı ayrı da negatiftir, ancak hücre başına iki koşudan kurulan keşifsel t aralığı sıfırı içerir. Ön kayıttaki görüntü bootstrap aralığı tohum değişkenliğini taşımadığı için bu belirsizliği göstermez; hüküm kurala göre negatif kalır.

Aşağıdaki okumalar keşifseldir, ön kayıtta yoktur ve hüküm için kullanılmamıştır (`kesif_ek_okumalar.json`, betik `experiments/q1_curutme_kesif_ek.py`).

| Keşifsel okuma | Kestirim | %90 | Aralık türü | Not | Anahtar yolu |
|---|---|---|---|---|---|
| σ_T(V-IN) − σ_T(R224-IN), koşular üzerinden | −0,034 | [−0,145; +0,078] | koşular üzerinden t aralığı (birleşik varyans) | - | `d_tohum_duzeyi.A.sigma_T_farki_kosular_uzerinden_t.kestirim` |
| σ_T(V_IN_s2101) | −0,808 | - | aralık yok | - | `d_tohum_duzeyi.A.tohumlar.V-IN.sigma.V_IN_s2101` |
| σ_T(V_IN_s2102) | −0,883 | - | aralık yok | - | `d_tohum_duzeyi.A.tohumlar.V-IN.sigma.V_IN_s2102` |
| σ_T(R224_IN_s1301) | −0,817 | - | aralık yok | - | `d_tohum_duzeyi.A.tohumlar.R224-IN.sigma.R224_IN_s1301` |
| σ_T(R224_IN_s1302) | −0,806 | - | aralık yok | - | `d_tohum_duzeyi.A.tohumlar.R224-IN.sigma.R224_IN_s1302` |
| σ_T farkı, yalnız XCiT-S12 | −0,029 | - | aralık yok | - | `d_tohum_duzeyi.A.sigma_T_farki_tek_panel_uyesiyle.degerler.Debenedetti2022Light_XCiT-S12` |
| σ_T farkı, yalnız XCiT-M12 | −0,026 | - | aralık yok | - | `d_tohum_duzeyi.A.sigma_T_farki_tek_panel_uyesiyle.degerler.Debenedetti2022Light_XCiT-M12` |
| σ_T farkı, yalnız XCiT-L12 | −0,046 | - | aralık yok | - | `d_tohum_duzeyi.A.sigma_T_farki_tek_panel_uyesiyle.degerler.Debenedetti2022Light_XCiT-L12` |

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `main.tex:72` | Less a Weak Source than a Different One | değişmez; kural eşdeğer sonuçta başlığı korur |
| `main.tex:133` | A small directional term holds only on CIFAR-10, the log scale and a CNN panel | V-scr için geçerli kalır (ρ_T(V-scr) sıfırdan uzak); V-IN'in dönüştürücü panelinde eşdeğer olduğu ayrı söylenmeli |
| `sections/01_introduction.tex:42` | against a single transformer reference the scratch-trained ViT is a directionally weaker source | tek üye yerine üç üyeli panel değeri |
| `sections/03_methodology.tex:189` | the ImageNet pre-trained XCiT-S12 is a secondary panel | üç üyeli ayna paneli ve büyüyen matris eklenmeli |
| `sections/05_discussion.tex:83` | belong to the families or to these small models | aile yorumu ima ediyor; σ satırı ve G ile birlikte gözden geçirilmeli |
| `sections/04_experiments.tex:189` | XCiT-S12: $q_s$ 0.899, 0.825, 0.842 | üç üyeli panel satırı eklenebilir |
| `sections/04_experiments.tex:241` | Against the XCiT-S12 as a secondary panel both $\sigma$ contrasts keep their signs | üç üyeli panelin σ farkları eklenebilir |
| `sections/04_experiments.tex:509` | Against a single transformer reference, without an interval, the ViT is a directionally weak source. | artık üç üye ve aralık var; cümle güncellenmeli |
| `sections/04_experiments.tex:511` | the directional term is small only on the log scale, against a CNN panel and on CIFAR-10 | yalnız sıfırdan ViT için doğru; hücre adı yazılmalı |
| `sections/05_discussion.tex:19` | against the CNN panel and on CIFAR-10 | aynı daraltma |
| `sections/05_discussion.tex:21` | Similarity to the target family then accounts for most of a source's transfer deficit into it | aile yorumu; σ satırı negatif olduğu için bu biçimiyle kullanılamaz |
| `sections/05_discussion.tex:69` | the directional term is about $+0.20$ for the scratch ViT against the secondary XCiT panel | üç üyeli değerle güncellenmesi önerilir |
| `sections/06_conclusion.tex:14` | The directional term is small only on the log scale, against a CNN panel and on CIFAR-10. | aynı daraltma |

## 4. B: V-scr+ (§6), kırpılmış çekişmeli eğitim

H doğru bölgesi: iki eşleşme koşulu tutar ve σ farkı ≤ −0,20 (H_mimari). H yanlış bölgesi: iki eşleşme koşulu tutar ve σ farkı > −0,15 (H_yakınsama).

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| σ(V-scr+) − σ(R224-scr) | birincil; burada betimsel | −0,323 | [−0,337; −0,308] | [−0,340; −0,306] | `cozumleme_B.json` | `sonuc.tum_modeller.blok_sonucu.sigma_fark_Vscrp_eksi_R224scr` |
| ρ(V-scr+) − ρ(R224-scr) | ikincil | +0,056 | [+0,027; +0,086] | [+0,021; +0,090] | `cozumleme_B.json` | `sonuc.tum_modeller.blok_sonucu.rho_fark_Vscrp_eksi_R224scr` |
| σ(V-scr+) − σ(V-scr) | ikincil | +0,042 | [+0,028; +0,055] | [+0,025; +0,057] | `cozumleme_B.json` | `sonuc.tum_modeller.blok_sonucu.sigma_fark_Vscrp_eksi_Vscr` |
| temiz doğruluk farkı, V-scr+ − R224-scr (puan) | eşleşme koşulu, \|·\| ≤ 6 | −11,48 | - | - | `cozumleme_B.json` | `sonuc.tum_modeller.blok_sonucu.eslesme.temiz_fark_puan` |
| w farkı, V-scr+ − R224-scr (puan) | eşleşme koşulu, \|·\| ≤ 2 | +7,47 | - | - | `cozumleme_B.json` | `sonuc.tum_modeller.blok_sonucu.eslesme.w_fark_puan` |
| yalnız tohum 2402: temiz fark (puan) | türetilmiş, kural dışı | −6,92 | - | - | `cozumleme_B.json` | +1,0 × `sonuc.tum_modeller.hucreler.V-scr+.model.V_scrp_s2402.temiz`; −1,0 × `sonuc.tum_modeller.hucreler.R224-scr.temiz` |
| yalnız tohum 2402: w farkı (puan) | türetilmiş, kural dışı | +5,61 | - | - | `cozumleme_B.json` | +1,0 × `sonuc.tum_modeller.hucreler.V-scr+.model.V_scrp_s2402.w`; −1,0 × `sonuc.tum_modeller.hucreler.R224-scr.w` |
| yalnız tohum 2401: temiz fark (puan) | türetilmiş, kural dışı | −16,05 | - | - | `cozumleme_B.json` | +1,0 × `sonuc.tum_modeller.hucreler.V-scr+.model.V_scrp_s2401.temiz`; −1,0 × `sonuc.tum_modeller.hucreler.R224-scr.temiz` |
| yalnız tohum 2401: w farkı (puan) | türetilmiş, kural dışı | +9,34 | - | - | `cozumleme_B.json` | +1,0 × `sonuc.tum_modeller.hucreler.V-scr+.model.V_scrp_s2401.w`; −1,0 × `sonuc.tum_modeller.hucreler.R224-scr.w` |

İki eşleşme koşulu da tutmamıştır, bu yüzden B betimseldir ve doğruluk karıştırıcısı sorusu G'ye geçer. `cozumleme_B.json` içindeki `etiket_bilgi_icin` alanı H_mimari yazar; bu alan yalnız bilgidir ve destek olarak kullanılamaz. Kırpılmanın Sınırlılıklar'a yazılması ön kaydın değil, kullanıcının K8 kararının gereğidir.

Kırpılmanın etkisi (K8 kararı) ayrı okunmalıdır. İki tohum da temiz aşamayı 200 epokla bitirmiş ve manipülasyon eşiğini geçmiştir (doğrulama 91,45 ve 91,10; eşik 88,00; `V_scrp_s2401_manip.json`, `V_scrp_s2402_manip.json`). Çekişmeli aşamada tohum 2401 yalnız 2 epok, tohum 2402 34 epok koşabilmiştir (`V_scrp_s2401_sure_siniri.json`, `V_scrp_s2402_sure_siniri.json`). Kırpılmanın iki nedeni vardır: paylaşımlı GPU ve kesinti. Tohum 2401'in süresinin 8411 saniyesi 08.11'deki kesintiye gitmiş, çekişmeli aşamaya betikteki 600 saniyelik taban süre kalmıştır (`zincir.log:36-37` ve `:57-58`; taban `scripts/curutme_zincir.sh:297`). Bu tohumun temiz doğruluğu ve w'si ikinci epoğun değerleridir ve yakınsamış bir modeli temsil etmez. Tohum 2402'de kesinti yoktur; onu sınıra taşıyan paylaşımlı GPU'dur. Günlük saatine göre bu tohumun 19742 saniyesinin 4466'sı GPU belleği beklemekle geçmiş (temiz aşama öncesi 2520 s, AT öncesi 1946 s; `zincir.log:60-65`, `:68-73`), temiz aşama 5827 s, AT 9449 s sürmüştür. AT bütçesini ilk bekleme azaltmıştır; ikincisi betikte bütçeden düşülmediği için AT'yi kısaltmamıştır.

08.11 kesintisi eşleşmenin tutmamasını tek başına açıklamaz: kesintiye uğramayan tohum 2402 de iki eşiği aşar (temiz fark −6,92, w farkı +5,61 puan). Süre sınırının etkisi ise bilinmiyor, çünkü bu tohum da 34. epokta, sabır sayacı 3/20 iken kesilmiştir (`B_V_scrp_s2402_at.log:105-114`). Seçilen epoğu 31'dir ve B3 hücrelerinin seçilen epok aralığının (16 ile 38, föy 1452-1457) içindedir, fakat bu, eğitimin tamamlandığını göstermez. İki tohum tam eğitilseydi eşleşmenin tutup tutmayacağı eldeki dosyalardan çıkarılamaz. `D_maskeleme.json` içindeki 69,9 ve 80,3 temiz doğrulukları ilk 1000 görüntüdendir; eşleşme koşulu tam test kümesindeki 69,68 ve 78,81 ile hesaplanmıştır.

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `main.tex:133` | a contrast confounded with its lower clean accuracy | kalır; B karıştırıcıyı ayırmadı |
| `sections/01_introduction.tex:42` | it moves with a lower clean accuracy of the ViT, which this design cannot separate from architecture | kalır; ayırma denemesinin sonuç vermediği eklenmeli |
| `sections/04_experiments.tex:245` | The design cannot separate one alternative explanation of H1. | B burada betimsel ve kırpılmış olarak anılmalı |
| `sections/01_introduction.tex:19` | Six new runs, two per cell | ek zincirin altı koşusu (V-scr+, V-IN21k, R224-SWSL) anılmalı |
| `sections/04_experiments.tex:223` | only the scratch-trained ViT stands apart on clean accuracy | V-scr+ hücresi de ayrı durur; eklenirse cümle değişir |
| `sections/03_methodology.tex:108` | is flagged as possibly truncated, and no run is excluded on its results | iki V-scr+ koşusu tavan değil süre sınırı nedeniyle işaretli; ek kural anılmalı |
| `sections/03_methodology.tex:295` | an addendum (CIFAR-100, ImageNetV2, gradient alignment) on 30 October 2026 | ikinci ek (08.11.2026) ve sapma kaydı eklenmeli |
| `sections/03_methodology.tex:295` | The addendum has none | ilk ek için doğru kalır; ikinci ekin sapmaları ayrıca beyan edilmeli |
| `sections/04_experiments.tex:220` | every run stopped early, well before the 80-epoch cap | yalnız ilk altı koşu için doğru; V-scr+ koşuları süre sınırında kesildi |
| `sections/05_discussion.tex:61` | a less converged solution and an architectural dissimilarity cannot be told apart | kalır; kırpılma cümlesinin yeri burasıdır |
| `sections/06_conclusion.tex:12` | a contrast that also carries the ViT's lower clean accuracy | kalır |

### Ofis makinesindeki bağımsız tekrar, betimsel, SAPMA SONRASI (K8, 03.12.2026)

Kullanıcının 03.12.2026 tarihli K8 seçimi üzerine B, ikinci bir makinede (RTX 5060 Ti 16 GB, yerel Windows 11) baştan ve bağımsız olarak yinelenmiştir. Koşu, sonucu görülmeden `results/q1_research/ONKAYIT_SAPMALAR.md` dosyasına yazılmış bir sapma kaydına bağlıdır. Yer denetimi geçmiştir (49 panel hücresi, en büyük mutlak fark 0,21 puan, ortalama 0,06 puan, örnek uyumu en az 0,9924). Boş GPU'daki pilotta epok 75,3 s sürmüş, E_temiz 83 olarak kilitlenmiştir (ana makinede 200).

| Tohum | En iyi temiz doğrulama (%) | Eşik | Temiz epok | Durum | Kaynak dosya |
|---|---|---|---|---|---|
| 2401 | 83,05 | 88,00 | 83 | KALDI | `ofis_B/V_scrp_ofis_s2401_manip.json` |
| 2402 | 81,55 | 88,00 | 83 | KALDI | `ofis_B/V_scrp_ofis_s2402_manip.json` |

İki tohum da manipülasyon eşiğini geçememiş, kural gereği çekişmeli aşama başlamamıştır. Bu yüzden tekrar kestirim üretmemiştir; yukarıdaki tabloyu ve B'nin betimsel hükmünü değiştirmez, doğruluk karıştırıcısı sorusu üzerine bir şey söylemez. Bu tablonun ilk hâli 03.12 kaydından habersiz yazılmıştır.

## 5. C1: ImageNet-21k başlatma (§7)

H doğru bölgesi: σ farkı ≥ +0,05 ve ρ farkı ≤ −0,05 (doz-yanıt). H yanlış bölgesi: iki farkın ikisi de mutlak değerce < 0,05 (etkisiz).

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| σ(V-IN21k) − σ(V-IN) | birincil | +0,014 | [+0,002; +0,026] | [−0,000; +0,029] | `cozumleme_C1.json` | `sonuc.tum_modeller.blok_sonucu.sigma_fark_VIN21k_eksi_VIN` |
| ρ(V-IN21k) − ρ(V-IN) | birincil | −0,011 | [−0,035; +0,013] | [−0,040; +0,017] | `cozumleme_C1.json` | `sonuc.tum_modeller.blok_sonucu.rho_fark_VIN21k_eksi_VIN` |

İki fark da mutlak değerce 0,05'in altındadır; hüküm etkisizdir. σ farkının %90 aralığı sıfırı dışlasa da kural büyüklüğe bakar ve bu büyüklük eşiğin altındadır. Tartışmadaki, ön eğitim ölçeğini aktarım yönünün tersine dönmesine aday gösteren cümleler daraltılmalıdır. Sonuç ViT-Tiny ve iki tohum içindir; normalizasyon ile ön eğitim tarifi de değiştiğinden yalnız veri ölçeğine atfedilemez.

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `sections/05_discussion.tex:38` | Their models are pre-trained at scale, and in our design ImageNet initialization both moves the ViT toward the CNN panel | ölçek açıklaması daraltılmalı; bu boyutta IN-21k ek etki vermedi |
| `sections/05_discussion.tex:38` | Whether pre-training, scale or both reverse the direction remains open. | daraltılmalı: veri ölçeğinin ViT-Tiny'de etkisi görülmedi, büyük modeller açık kalır |

## 6. C2: IG-1B yarı zayıf gözetimli ResNet-18 başlatma (§8)

H doğru bölgesi: |σ farkı| ≤ 0,05 ve etkileşim > 0. H yanlış bölgesi: σ farkı ≥ +0,10.

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| σ(R224-SWSL) − σ(R224-IN) | birincil | +0,038 | [+0,026; +0,048] | [+0,024; +0,050] | `cozumleme_C2.json` | `sonuc.tum_modeller.blok_sonucu.sigma_fark_SWSL_eksi_R224IN` |
| ölçek etkileşimi [σ(V-IN21k) − σ(V-IN)] − [σ(R224-SWSL) − σ(R224-IN)] | birincil kuralın ikinci koşulu; betimsel | −0,024 | [−0,039; −0,007] | [−0,043; −0,004] | `cozumleme_C2.json` | `sonuc.tum_modeller.blok_sonucu.olcek_etkilesimi` |

Birinci satır H doğru bölgesindedir, fakat ikinci koşul sağlanmamıştır: etkileşim pozitif değil negatiftir ve görüntü bootstrap'inin %95 aralığı sıfırı dışlar. Kuralın "diğer durumlar" kolu işler ve hüküm "ara" olur. Nokta kestiriminde ResNet'in kazancı ViT'ninkinden büyüktür; bu yön makalenin ImageNet-1k satırındaki bulguyla uyuşmaz, ama tersini de kanıtlamaz. Etkileşimin büyüklüğü (−0,024) iki V-IN tohumu arasındaki 0,074'lük farkın içindedir ve koşular üzerinden kurulan keşifsel t aralığı sıfırı içerir. Ön eğitim verileri eşleşmediği için etkileşim zaten betimseldir.

Aşağıdaki okumalar keşifseldir, ön kayıtta yoktur ve hüküm için kullanılmamıştır (`kesif_ek_okumalar.json`, betik `experiments/q1_curutme_kesif_ek.py`).

| Keşifsel okuma | Kestirim | %90 | Aralık türü | Not | Anahtar yolu |
|---|---|---|---|---|---|
| ölçek etkileşimi, koşular üzerinden | −0,024 | [−0,116; +0,068] | koşular üzerinden t aralığı (birleşik varyans) | - | `d_tohum_duzeyi.C2.olcek_etkilesimi_kosular_uzerinden_t.kestirim` |
| σ(R224-SWSL) − σ(R224-IN), koşular üzerinden | +0,038 | [−0,028; +0,103] | koşular üzerinden t aralığı (birleşik varyans) | - | `d_tohum_duzeyi.C2.sigma_farki_SWSL_eksi_R224IN_kosular_uzerinden_t.kestirim` |
| tohumlar arası σ farkı, V-IN21k | +0,015 | - | aralık yok | - | `d_tohum_duzeyi.C2.tohumlar_arasi_fark.V-IN21k` |
| tohumlar arası σ farkı, V-IN | +0,074 | - | aralık yok | - | `d_tohum_duzeyi.C2.tohumlar_arasi_fark.V-IN` |
| tohumlar arası σ farkı, R224-SWSL | +0,039 | - | aralık yok | - | `d_tohum_duzeyi.C2.tohumlar_arasi_fark.R224-SWSL` |
| tohumlar arası σ farkı, R224-IN | +0,014 | - | aralık yok | - | `d_tohum_duzeyi.C2.tohumlar_arasi_fark.R224-IN` |

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `main.tex:133` | ImageNet initialization narrows it more for the ViT ($+0.260$) | ImageNet-1k için kalır; "büyük ön eğitim" diye genellenmez |
| `sections/01_introduction.tex:32` | ImageNet initialization raises the ViT's panel similarity more than the ResNet's | aynı |
| `sections/04_experiments.tex:227` | ImageNet initialization narrows that difference more for the ViT than for the ResNet | aynı |
| `sections/05_discussion.tex:19` | ImageNet initialization removes more of it for the ViT than for the ResNet | ölçek satırında tutmadığı eklenmeli |
| `sections/06_conclusion.tex:12` | ImageNet initialization removes more of the dissimilarity for the ViT than for the ResNet | aynı |

## 7. D: maskeleme denetimi ve gradyan kosinüsü (§9)

H doğru bölgesi: yeni altı modelin hiçbirinde fark 10 puanı aşmaz. H yanlış bölgesi: farkı 10 puanı aşan model var; ayrı raporlanır ve dışlanarak yinelenir.

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| PGD-10 − AutoAttack, V_scrp_s2401 (puan, ilk 1000 görüntü) | birincil | +3,70 | - | - | `D_maskeleme.json` | `modeller.V_scrp_s2401.fark_puan` |
| PGD-10 − AutoAttack, V_scrp_s2402 (puan, ilk 1000 görüntü) | birincil | +3,80 | - | - | `D_maskeleme.json` | `modeller.V_scrp_s2402.fark_puan` |
| PGD-10 − AutoAttack, V_IN21k_s2501 (puan, ilk 1000 görüntü) | birincil | +2,90 | - | - | `D_maskeleme.json` | `modeller.V_IN21k_s2501.fark_puan` |
| PGD-10 − AutoAttack, V_IN21k_s2502 (puan, ilk 1000 görüntü) | birincil | +2,80 | - | - | `D_maskeleme.json` | `modeller.V_IN21k_s2502.fark_puan` |
| PGD-10 − AutoAttack, R224_SWSL_s1501 (puan, ilk 1000 görüntü) | birincil | +6,60 | - | - | `D_maskeleme.json` | `modeller.R224_SWSL_s1501.fark_puan` |
| PGD-10 − AutoAttack, R224_SWSL_s1502 (puan, ilk 1000 görüntü) | birincil | +4,40 | - | - | `D_maskeleme.json` | `modeller.R224_SWSL_s1502.fark_puan` |
| girdi gradyanı kosinüsü, ham Mantel r (K = 28) | yineleme | +0,905 (tek yönlü p 0,0001) | - | - | `mantel_cifar10.json` | `sinamalar.ham.istatistik` |
| girdi gradyanı kosinüsü, ana etki artığı r (K = 28) | yineleme | +0,947 (tek yönlü p 0,0001) | - | - | `mantel_cifar10.json` | `sinamalar.ana_etki_artik.istatistik` |
| girdi gradyanı kosinüsü, ω kısmi Mantel r (K = 28) | yineleme | +0,844 (tek yönlü p 0,0001) | - | - | `mantel_cifar10.json` | `sinamalar.kismi_omega.istatistik` |

Altı yeni modelin hiçbiri 10 puanlık eşiği aşmamıştır; en büyük fark 6,60 puanla R224_SWSL_s1501'dedir. Bu yüzden öteki blokların dışlamalı ikinci sürümü gerekmemiştir. Girdi gradyanı kosinüsünün Mantel sınaması 28 modelle yinelendiğinde ω kısmi ilişkisi 0,844 olmuştur; 20 modelli önceki değer 0,936'dır (föy 1996). İlişki yüksek kalmış, büyüklüğü azalmıştır.

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `main.tex:133` | AutoAttack flags no new model for masking | geçerli kalır |
| `main.tex:133` | Spearman 0.893--0.944 net of additive model effects | 20 modelli kayıtlı değer kalır; 28 modelli yineleme eklenebilir |
| `sections/01_introduction.tex:32` | the registered AutoAttack rule flags none of the new models | geçerli kalır; model sayısı değişirse güncellenir |
| `sections/04_experiments.tex:339` | PGD-10 exceeds AutoAttack accuracy by $3.20$ to $7.40$ points | ilk altı model içindir; ikinci altı modelin aralığı eklenir |
| `sections/04_experiments.tex:447` | Partial Mantel tests that control for both models' log vulnerability give $0.936$ | 28 modelde 0,844; ilişki yüksek kalır, değer değişir |
| `sections/04_experiments.tex:253` | which covers the six new runs only | ikinci altı koşunun maskeleme sütunları eklenirse değişir |
| `sections/03_methodology.tex:189` | the CIFAR-10 matrix has 20 models | yeni matris 28 modellidir |
| `sections/04_experiments.tex:454` | Exploratory analyses that remove or respect this split leave the association high. | 28 modelli yineleme eklenebilir |
| `sections/06_conclusion.tex:12` | the registered AutoAttack rule flags none of the six new models | on iki yeni modele genişletilebilir |

## 8. G: gürbüzlük düzeyine göre düzeltilmiş benzerlik (§10)

H doğru bölgesi: artık farkı ≤ −0,15 VE kısmi Mantel pozitif (r > 0, p < 0,05): indirgenmez. H yanlış bölgesi: artık farkı > −0,05 YA DA kısmi Mantel sıfıra yakın (p ≥ 0,05 ve |r| < 0,10): büyük ölçüde gürbüzlükle açıklanır.

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| ω-düzeltmeli artık farkı, V − R (15 model) | birincil | −0,021 | [−0,035; −0,011] | [−0,038; −0,008] | `cozumleme_G.json` | `sonuc.tum_modeller.blok_sonucu.artik_fark_V_eksi_R`; aralık `sonuc.tum_modeller.blok_sonucu.artik_fark_V_eksi_R_bootstrap` |
| temiz CKA, ω kısmi Mantel r (K = 28) | birincil | +0,231 (tek yönlü p 0,0058) | - | - | `cozumleme_G.json` | `sonuc.tum_modeller.blok_sonucu.mantel.kismi_omega.istatistik` |
| PGD CKA, ω kısmi Mantel r (K = 28) | ikincil | +0,232 (tek yönlü p 0,0043) | - | - | `cozumleme_G_pgdcka.json` | `sonuc.tum_modeller.blok_sonucu.mantel.kismi_omega.istatistik` |
| σ ~ ω eğimi (15 model) | betimsel | −2,073 | - | - | `cozumleme_G.json` | `sonuc.tum_modeller.blok_sonucu.egim` |
| KEŞİFSEL: artık farkı, V-scr+ dışlanmış (13 model) | KEŞİFSEL, ön kayıtlı değil | −0,022 | [−0,037; −0,010] | [−0,041; −0,008] | `kesif_G_vscrp_dislanmis.json` | `sonuc_vscrp_dislanmis.artik_fark_V_eksi_R`; aralık `sonuc_vscrp_dislanmis.artik_fark_V_eksi_R_bootstrap` |
| KEŞİFSEL: temiz CKA ω kısmi Mantel r, V-scr+ dışlanmış (K = 26) | KEŞİFSEL, ön kayıtlı değil | +0,171 (tek yönlü p 0,0621) | - | - | `kesif_G_vscrp_dislanmis.json` | `sonuc_vscrp_dislanmis.mantel_cka_temiz.kismi_omega.istatistik` |
| KEŞİFSEL: PGD CKA ω kısmi Mantel r, V-scr+ dışlanmış (K = 26) | KEŞİFSEL, ön kayıtlı değil | +0,169 (tek yönlü p 0,0587) | - | - | `kesif_G_vscrp_dislanmis.json` | `sonuc_vscrp_dislanmis.mantel_cka_pgd.kismi_omega.istatistik` |
| KEŞİFSEL: σ ~ ω eğimi, V-scr+ dışlanmış | KEŞİFSEL, ön kayıtlı değil | −2,174 | - | - | `kesif_G_vscrp_dislanmis.json` | `sonuc_vscrp_dislanmis.egim` |
| KEŞİFSEL: aile terimli modelde V − R katsayısı (15 model) | KEŞİFSEL, kural dışı | −0,043 | - | - | `kesif_G_vscrp_dislanmis.json` | `ek_tani_aile_terimi.tum_15_model.aile_terimli_model.aile_katsayisi_V_eksi_R` |
| ham σ farkı, V − R (15 model) | KEŞİFSEL, betimsel | −0,251 | - | - | `kesif_G_vscrp_dislanmis.json` | `ek_tani_aile_terimi.tum_15_model.ham_sigma_farki_V_eksi_R` |

Kural satır satır şöyle uygulanmıştır. "İndirgenmez" kolu iki koşulu birlikte ister; artık farkı −0,021 olduğundan ≤ −0,15 koşulu sağlanmaz ve bu kol kapanır. "Gürbüzlükle açıklanır" kolu iki koşuldan birini yeterli sayar; artık farkı −0,05'in üstünde olduğu için bu kol açılır. Kısmi Mantel sıfıra yakın değildir, yani ikinci koşul sağlanmaz, ama "ya da" bağı nedeniyle gerekmez. Kodun `gurbuzlukle_aciklanir` etiketi kuralla tutmaktadır. PGD CKA'nın kısmi Mantel değeri de pozitiftir; hüküm CKA'ya dayanmaz, çünkü kararı açan artık farkı iki dosyada aynıdır.

B'nin eşleşme koşulları tutmadığı için bu sonuç, doğruluk karıştırıcısı sorusunun (B1-03) birincil okumasıdır. Makalede kullanılacak ifade kayıtlı olandır: benzemezlik büyük ölçüde gürbüzlük düzeyiyle açıklanır. Artık farkı küçüktür, fakat sıfır değildir; %90 ve %95 aralıkları sıfırı dışlar. Hüküm, simetrik terimin ölçülen büyüklüğünü ya da simetrik olduğunu değiştirmez, yalnız yorumunu daraltır.

Bu küme gürbüzlük ile aileyi birbirinden ayırmaya elverişli değildir. V modellerinin ω aralığı 3,876 ile 4,065, R modellerininki 3,806 ile 3,899 arasındadır; dokuz V modelinin yedisi R aralığının dışındadır ve ortak eğimi büyük ölçüde V modelleri belirler (aile içi eğim V'de −2,10, R'de −0,63). V modellerinin yalnız R modellerine çizilen doğruya göre artığı −0,18'dir, ancak bu değer R aralığının dışına uzatmadır. Gürbüzlüğü ve temiz doğruluğu yakın hücrelerde fark sürer: V-IN − R224-scr −0,095, V-IN21k − R224-scr −0,081. Bu çiftler B'nin iki eşleşme eşiğini de karşılar; ortak eğimle ω farkından beklenen pay yalnız −0,032 ve −0,024'tür. Aynı eşikleri karşılayan öteki iki çiftte (V-IN ve V-IN21k ile R224-IN) fark −0,104 ve −0,090, beklenen pay −0,069 ve −0,061'dir. Eşleşen hücrelerin hepsi ImageNet başlatmalı ViT'dir; sıfırdan ViT için böyle bir çift yoktur ve H1'in karıştırıcısı bu okumayla çözülmez.

Aşağıdaki okumalar keşifseldir, ön kayıtta yoktur ve hüküm için kullanılmamıştır (`kesif_ek_okumalar.json`, betik `experiments/q1_curutme_kesif_ek.py`).

| Keşifsel okuma | Kestirim | %90 | Aralık türü | Not | Anahtar yolu |
|---|---|---|---|---|---|
| σ(V-IN) − σ(R224-scr) | −0,095 | [−0,107; −0,083] | görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz | iki eşleşme eşiği tutuyor; temiz fark −2,30, w farkı +0,78 puan; ω farkından ortak eğimle beklenen −0,032 | `c_yakin_ciftler.ciftler.V-IN - R224-scr.sigma_farki` |
| σ(V-IN) − σ(R224-IN) | −0,104 | [−0,117; −0,093] | görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz | iki eşleşme eşiği tutuyor; temiz fark −2,57, w farkı +1,64 puan; ω farkından ortak eğimle beklenen −0,069 | `c_yakin_ciftler.ciftler.V-IN - R224-IN.sigma_farki` |
| σ(V-IN) − σ(R224-SWSL) | −0,142 | [−0,155; −0,130] | görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz | w eşiği tutmuyor; temiz fark −0,63, w farkı +4,24 puan; ω farkından ortak eğimle beklenen −0,184 | `c_yakin_ciftler.ciftler.V-IN - R224-SWSL.sigma_farki` |
| σ(V-IN21k) − σ(R224-scr) | −0,081 | [−0,093; −0,069] | görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz | iki eşleşme eşiği tutuyor; temiz fark −2,20, w farkı +0,57 puan; ω farkından ortak eğimle beklenen −0,024 | `c_yakin_ciftler.ciftler.V-IN21k - R224-scr.sigma_farki` |
| σ(V-IN21k) − σ(R224-IN) | −0,090 | [−0,102; −0,079] | görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz | iki eşleşme eşiği tutuyor; temiz fark −2,47, w farkı +1,44 puan; ω farkından ortak eğimle beklenen −0,061 | `c_yakin_ciftler.ciftler.V-IN21k - R224-IN.sigma_farki` |
| σ(V-IN21k) − σ(R224-SWSL) | −0,128 | [−0,140; −0,116] | görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz | w eşiği tutmuyor; temiz fark −0,53, w farkı +4,04 puan; ω farkından ortak eğimle beklenen −0,177 | `c_yakin_ciftler.ciftler.V-IN21k - R224-SWSL.sigma_farki` |
| aile içi eğim, V | −2,096 | - | aralık yok | - | `b_G_kumesi.tum_15_model.egim_V` |
| aile içi eğim, R | −0,626 | - | aralık yok | - | `b_G_kumesi.tum_15_model.egim_R` |
| V artığı, yalnız R doğrusuna göre | −0,182 | - | aralık yok | dokuz V modelinin yedisi R modellerinin ω aralığının dışında; uzatmadır | `b_G_kumesi.tum_15_model.V_artigi_yalniz_R_dogrusuna_gore` |

Regresyona ve Mantel'e çekişmeli eğitimi kırpılmış iki V-scr+ modeli de girmiştir. Bu yüzden ön kayıtlı olmayan, keşifsel bir yineleme yapılmıştır (`kesif_G_vscrp_dislanmis.json`): iki model çıkarılınca artık farkı −0,022 olur ve aynı bölgede kalır; hüküm kırpılmış modellere dayanmaz. Buna karşılık temiz CKA'nın kısmi Mantel değeri 0,171'e iner ve tek yönlü p 0,062 olur, yani G'nin "H doğru" yönündeki tek parçası kırpılmış modeller olmadan 0,05 eşiğini geçmez. Artık farkının aile terimi içermeyen bir doğrudan hesaplanması, ω aileyle birlikte değiştiğinde farkı küçültür; aile terimi eklenen keşifsel modelde katsayı −0,043'tür ve bu değer de −0,05'in üstündedir. Yorum için iki not daha gerekir. σ tanımı gereği −ω/2 terimini taşır, bu yüzden σ ile ω arasındaki ilişkinin bir kısmı aritmetiktir; bulunan −2,073 eğimi bu paydan belirgin biçimde büyüktür. Dokuz modelli −0,029 değerinin ön kayıttan önce görüldüğü (§1, satır 11) hüküm okunurken belirtilmelidir.

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `main.tex:133` | the scratch-trained ViT is less similar to the panel than the ResNet | daraltılmalı (§10): benzemezlik büyük ölçüde gürbüzlük düzeyiyle açıklanır |
| `sections/01_introduction.tex:28` | a share of $0.936$ of ViT-Tiny's panel source gap relative to ResNet-18 is symmetric | ölçüm kalır; yorumuna G hükmü eklenmeli |
| `sections/01_introduction.tex:32` | the ViT is less similar to the panel than the ResNet ($\Asig{scr} = -0.364$) | daraltılmalı |
| `sections/03_methodology.tex:269` | attributes the ViT's weak-source appearance to a symmetric, architectural dissimilarity | kayıtlı manşet; yanına G hükmü yazılmalı |
| `sections/04_experiments.tex:144` | ViT-Tiny's weak-source appearance against CNNs is carried by its dissimilarity to them | daraltılmalı |
| `sections/04_experiments.tex:227` | the ViT is less similar to the CNN panel than the ResNet ($\Asig{scr} = -0.364$ | yanına G sonucu yazılmalı |
| `sections/04_experiments.tex:245` | so it points to a dissimilarity beyond accuracy only under pooled variances | G ile birlikte yeniden yazılmalı |
| `sections/04_experiments.tex:511` | the symmetric dissimilarity holds on both CIFAR datasets and on every scale and panel tested | ölçüm kalır, yorum daraltılmalı |
| `sections/05_discussion.tex:19` | looks like a weak source mostly because it is unlike the panel | en çok etkilenen cümle; G hükmüyle birlikte yazılmalı |
| `sections/05_discussion.tex:21` | reflects dissimilarity along with vulnerability | ω ile ailenin bu kümede iç içe olduğu eklenmeli |
| `sections/05_discussion.tex:61` | the ImageNet-initialized ViT, close to the ResNet cells in clean accuracy, stays less similar to the panel only in an unregistered comparison | G sonucu eklenmeli |
| `sections/04_experiments.tex:223` | only the scratch-trained ViT stands apart on clean accuracy | ω ile benzerliğin birlikte değiştiği eklenebilir |
| `sections/05_discussion.tex:23` | Nor is it known which component carries the dissimilarity | bileşen sorusundan önce gürbüzlük düzeyi anılmalı |
| `sections/05_discussion.tex:33` | and then most of the ViT's source deficit is symmetric | ölçüm kalır; yorumuna G hükmü eklenmeli |
| `sections/05_discussion.tex:83` | would show whether the dissimilarity and its response to initialization belong to the families | gürbüzlük düzeyi de ayrılması gereken etken olarak yazılmalı |
| `sections/06_conclusion.tex:12` | the ViT is less similar to the panel than the ResNet | daraltılmalı |
| `sections/03_methodology.tex:298` | Data seen before registration are not tests | A ve G sınama değerlerinin ikinci ekten önce görüldüğü eklenmeli |
| `main.tex:72` | Less a Weak Source than a Different One | ön kayıt G için başlık değişikliği öngörmez; "different" sözcüğünün taşıdığı anlam üst karar gerektirir |

ImageNetV2 bölümündeki `sections/04_experiments.tex:390` cümlesi (Singh çiftlerinde benzerliğin doğruluk ya da kırılganlıktan okunamayacağı) G'den doğrudan etkilenmez, çünkü G yalnız CIFAR-10 modelleriyle kurulmuştur; o panel betimseldir ve G'yi çürütmek için kullanılamaz.

## 9. B1-09: saldırı gücü ve ε (§11)

H doğru bölgesi: üç koşulun hepsinde H1 ≤ −0,20; H2 ≥ +0,10; H3 %90 aralığı ±0,10 içinde. H yanlış bölgesi: herhangi bir koşulda H1 > −0,15; H2 ≤ 0; ya da H3 %95 aralığı 0'ı dışlar ve |kestirim| > 0,10.

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| H1, A^σ_scr, ε = 4/255 | birincil | −0,323 | [−0,388; −0,258] | [−0,406; −0,241] | `B109_ayrisim_e4.json` | `b4.F_B4.karsitliklar.H1` |
| H2, I^σ, ε = 4/255 | birincil | +0,249 | [+0,153; +0,346] | [+0,127; +0,372] | `B109_ayrisim_e4.json` | `b4.F_B4.karsitliklar.H2` |
| H3, A^ρ, ε = 4/255 | birincil | +0,032 | [−0,004; +0,067] | [−0,013; +0,077] | `B109_ayrisim_e4.json` | `b4.F_B4.karsitliklar.H3` |
| H1, A^σ_scr, ε = 16/255 | birincil | −0,348 | [−0,382; −0,314] | [−0,391; −0,304] | `B109_ayrisim_e16.json` | `b4.F_B4.karsitliklar.H1` |
| H2, I^σ, ε = 16/255 | birincil | +0,248 | [+0,198; +0,298] | [+0,184; +0,312] | `B109_ayrisim_e16.json` | `b4.F_B4.karsitliklar.H2` |
| H3, A^ρ, ε = 16/255 | birincil | +0,027 | [+0,016; +0,038] | [+0,013; +0,041] | `B109_ayrisim_e16.json` | `b4.F_B4.karsitliklar.H3` |
| H1, A^σ_scr, PGD-50 | birincil | −0,369 | [−0,420; −0,317] | [−0,435; −0,303] | `B109_ayrisim_pgd50.json` | `b4.F_B4.karsitliklar.H1` |
| H2, I^σ, PGD-50 | birincil | +0,262 | [+0,186; +0,339] | [+0,165; +0,360] | `B109_ayrisim_pgd50.json` | `b4.F_B4.karsitliklar.H2` |
| H3, A^ρ, PGD-50 | birincil | +0,028 | [+0,005; +0,052] | [−0,002; +0,059] | `B109_ayrisim_pgd50.json` | `b4.F_B4.karsitliklar.H3` |

Dokuz satırın dokuzu H doğru bölgesindedir. Bu nedenle ön kaydın koşullu olarak istediği "at ε = 8/255 under PGD-10" kaydı tetiklenmemiştir. Sonuç H1, H2 ve H3 için dayanıklıdır.

Buna karşılık hücre düzeyinde olumsuz bir okuma vardır. Sıfırdan ViT'nin yönlü terimi ε = 16/255'te +0,150'dir ve üç tohumdan kurulan %90 t aralığı [+0,146; +0,154] ±0,10 bandının tümüyle dışındadır; ε = 8/255'te +0,012, ε = 4/255'te −0,021, PGD-50'de +0,064'tir. H3 bunu göstermez, çünkü iki başlatma satırının ortalamasıdır ve ε = 16/255'te V-IN +0,009, ResNet hücreleri +0,054 ile +0,050'dir. Bu okuma kural dışıdır ve ön kayıtta yoktur; hükmü ve tetiklenmeyen kaydı değiştirmez. Yine de "yönlü terim küçüktür" diyen sekiz cümle ε'a da koşulludur ve ε = 8/255 kaydı almalıdır.

Aşağıdaki okumalar keşifseldir, ön kayıtta yoktur ve hüküm için kullanılmamıştır (`kesif_ek_okumalar.json`, betik `experiments/q1_curutme_kesif_ek.py`).

| Keşifsel okuma | Kestirim | %90 | Aralık türü | Not | Anahtar yolu |
|---|---|---|---|---|---|
| ρ(V-scr), ε = 8/255, seçilen | +0,012 | [−0,007; +0,031] | tohumlar üzerinden t aralığı | - | `a_hucre_duzeyi.eps8_secilen.hucreler.V-scr.rho.kestirim` |
| ρ(V-scr), ε = 4/255 | −0,021 | [−0,054; +0,012] | tohumlar üzerinden t aralığı | - | `a_hucre_duzeyi.eps4.hucreler.V-scr.rho.kestirim` |
| ρ(V-scr), ε = 16/255 | +0,150 | [+0,146; +0,154] | tohumlar üzerinden t aralığı | - | `a_hucre_duzeyi.eps16.hucreler.V-scr.rho.kestirim` |
| ρ(V-scr), PGD-50 | +0,064 | [+0,051; +0,078] | tohumlar üzerinden t aralığı | - | `a_hucre_duzeyi.pgd50.hucreler.V-scr.rho.kestirim` |
| ρ(V-IN), ε = 16/255 | +0,009 | - | aralık yok | - | `a_hucre_duzeyi.eps16.hucreler.V-IN.rho.kestirim` |
| ρ(R224-scr), ε = 16/255 | +0,054 | - | aralık yok | - | `a_hucre_duzeyi.eps16.hucreler.R224-scr.rho.kestirim` |
| ρ(R224-IN), ε = 16/255 | +0,050 | - | aralık yok | - | `a_hucre_duzeyi.eps16.hucreler.R224-IN.rho.kestirim` |

Makalede ayrıca düzeltilmesi gereken bir cümle vardır: Sınırlılıklar'da daha çok adımlı saldırının koşulmadığı yazılıdır ve PGD-50 matrisi bu ifadeyi yanlış duruma getirmiştir.

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `sections/05_discussion.tex:69` | attacks with input diversity, more steps or the self-ensemble of Naseer et al. | "more steps" artık yanlış: PGD-50 koştu; cümleden çıkarılmalı |
| `sections/03_methodology.tex:66` | This PGD-10 is used for training, white-box evaluation and every transfer matrix. | yeni üç matris farklı ayarlıdır; istisna yazılmalı |
| `main.tex:133` | A small directional term holds only on CIFAR-10, the log scale and a CNN panel | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/01_introduction.tex:28` | lies within the registered equivalence bound of $\pm0.10$ | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/01_introduction.tex:42` | The small directional term is a finding on the log scale, against a CNN panel and on CIFAR-10 | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/04_experiments.tex:144` | On this panel, on CIFAR-10 and on the log scale, then | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/04_experiments.tex:511` | the directional term is small only on the log scale, against a CNN panel and on CIFAR-10 | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/05_discussion.tex:19` | is small and independent of architecture only on the log scale, against the CNN panel and on CIFAR-10 | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/05_discussion.tex:33` | against the panel the ViT's directional term is equivalent to zero on the log scale | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/06_conclusion.tex:14` | The directional term is small only on the log scale, against a CNN panel and on CIFAR-10. | keşifsel okuma: ε = 16/255'te ρ(V-scr) bandın dışında; ε = 8/255 kaydı eklenmeli |
| `sections/04_experiments.tex:231` | The H1 estimate holds under every registered sensitivity. | ε ve adım sayısı duyarlılığı eklenebilir |

## 10. B1-18: kontrol noktası seçimi (§12)

H doğru bölgesi: H1 ≤ −0,20 ve |Δ| < 0,10; H2 ≥ +0,10; H3 eşdeğer (±0,10); her ortak epokta σ(V-IN) − σ(R224-IN) ≤ 0. H yanlış bölgesi: H1 > −0,15; H2 ≤ 0; H3 %95 aralığı 0'ı dışlar ve |kestirim| > 0,10; herhangi bir ortak epokta fark ≥ +0,05.

| Nicelik | Rol | Kestirim | %90 | %95 | Kaynak dosya | Anahtar yolu |
|---|---|---|---|---|---|---|
| H1, A^σ_scr, son kontrol noktası | birincil | −0,345 | [−0,426; −0,264] | [−0,448; −0,241] | `B118_ayrisim_son.json` | `b4.F_B4.karsitliklar.H1` |
| H2, I^σ, son kontrol noktası | birincil | +0,212 | [+0,092; +0,332] | [+0,059; +0,366] | `B118_ayrisim_son.json` | `b4.F_B4.karsitliklar.H2` |
| H3, A^ρ, son kontrol noktası | birincil | +0,041 | [+0,018; +0,064] | [+0,011; +0,071] | `B118_ayrisim_son.json` | `b4.F_B4.karsitliklar.H3` |
| H1, son − seçilen (Δ) | birincil | +0,020 | - | - | `B118_ayrisim_son.json` | +1,0 × `b4.F_B4.karsitliklar.H1.kestirim`; −1,0 × `b4.F_B4.karsitliklar.H1.kestirim` (`results/q1/konsey_ayrisim_b4.json`) |
| σ(V-IN) − σ(R224-IN), epok 10 | betimsel | −0,131 | - | - | `cozumleme_B118.json` | +0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.V_IN_s2101.epoklar.10.sigma`; +0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.V_IN_s2102.epoklar.10.sigma`; −0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.R224_IN_s1301.epoklar.10.sigma`; −0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.R224_IN_s1302.epoklar.10.sigma` |
| σ(V-IN) − σ(R224-IN), epok 20 | betimsel | −0,063 | - | - | `cozumleme_B118.json` | +0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.V_IN_s2101.epoklar.20.sigma`; +0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.V_IN_s2102.epoklar.20.sigma`; −0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.R224_IN_s1301.epoklar.20.sigma`; −0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.R224_IN_s1302.epoklar.20.sigma` |
| σ(V-IN) − σ(R224-IN), epok 30 | betimsel | −0,098 | - | - | `cozumleme_B118.json` | +0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.V_IN_s2101.epoklar.30.sigma`; +0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.V_IN_s2102.epoklar.30.sigma`; −0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.R224_IN_s1301.epoklar.30.sigma`; −0,5 × `sonuc.tum_modeller.blok_sonucu.yorunge.R224_IN_s1302.epoklar.30.sigma` |

Son kontrol noktasında üç satır da H doğru bölgesindedir, seçilen değerden fark 0,10'un altındadır ve ortak üç epokta σ(V-IN) − σ(R224-IN) sıfırın altındadır. "At the selected checkpoint" kaydı gerekmez. Epok farkları iki hücrenin ikişer koşusunun ortalamasından türetilmiştir, aralık taşımaz ve betimseldir.

Aşağıdaki okumalar keşifseldir, ön kayıtta yoktur ve hüküm için kullanılmamıştır (`kesif_ek_okumalar.json`, betik `experiments/q1_curutme_kesif_ek.py`).

| Keşifsel okuma | Kestirim | %90 | Aralık türü | Not | Anahtar yolu |
|---|---|---|---|---|---|
| ρ(V-scr), son kontrol noktası | +0,028 | [−0,012; +0,068] | tohumlar üzerinden t aralığı | - | `a_hucre_duzeyi.son.hucreler.V-scr.rho.kestirim` |

| Dosya:satır | Alıntı | Etki (yürütücünün okuması) |
|---|---|---|
| `sections/04_experiments.tex:231` | The H1 estimate holds under every registered sensitivity. | son kontrol noktası değeri eklenebilir |
| `sections/05_discussion.tex:46` | Clean accuracies and the checkpoint-selection rule belong in the same report | değişmez |
| `sections/07_appendix.tex:106` | At their last checkpoints, twenty epochs after the selected ones | 2×2'nin son kontrol noktası sonucu buraya eklenebilir |

## 11. Şekiller ve tablolar

| Şekil | Gereken iş | Blok |
|---|---|---|
| fig4_panel_members | XCiT-M12 ve L12 ayna paneli üyesi olarak | A |
| fig12_estimates_forest | A satırları | A |
| fig1_study_overview | ikinci panel | A |
| fig9_cells_interaction | V-scr+ hücresi, kırpılmış işaretiyle | B |
| fig2_design_recipe | yeni hücre ve temiz tarif | B |
| fig9_cells_interaction | V-IN21k hücresi | C1 |
| fig2_design_recipe | yeni hücre sütunu | C1 |
| fig9_cells_interaction | R224-SWSL hücresi | C2 |
| fig2_design_recipe | yeni hücre sütunu | C2 |
| fig11_gradient_alignment | CIFAR-10 paneli 28 modelle | D |
| fig8_similarity_matrix | 28 model | D |
| yeni şekil | σ ile ω saçılımı, ortak doğru ve aile artıkları, V-scr+ açık işaretle | G |
| fig9_cells_interaction | altyazıda ω bağımlılığı | G |
| fig3_decomposition_schematic | içerik değişmez, altyazı kontrolü | G |
| fig12_estimates_forest | üç koşul satırları ya da yeni ek tablosu | B1-09 |
| fig12_estimates_forest | son kontrol noktası satırları ya da yeni ek tablosu | B1-18 |

Öncelik sırası için öneri şudur: önce G için yeni bir σ-ω saçılım şekli, çünkü daraltılacak cümlelerin kanıtı odur; ardından H1, H2 ve H3'ün dört yeni koşuldaki değerlerini veren tek bir ek tablosu; son olarak A, B, C1 ve C2'yi hücre bazında toplayan bir tablo. `fig5_registry_map` ile `fig6_prereg_chain` ikinci ek ön kaydı (dondurma a65507f) içermediği için güncellenmelidir. Bu harita yalnız `paper/manuscript` içindir; Türkçe ayna (`paper/manuscript_tr`) ve ikinci sürüm (`paper/manuscript_v2`) taranmamıştır.

## 12. Sapma sonrası işaretler

| Blok | Sapma kaydı | Kapsam | Hükme etkisi | Dayanak |
|---|---|---|---|---|
| A | S1 (değerlendirme adımının zaman aşımıyla yinelenmesi) | bütün nicelikler (22 ve 28 modelli) | hükme etkisi yok | aynı komut yinelendi, bitmiş hücreler korundu (A.log:3 ve 466); hedef maskeleri tutarlı ve ham kayıtlardan yeniden hesap tutuyor (bagimsiz_hesap.json) |
| B | S2 (08.11 kesintisinin V_scrp_s2401 AT aşamasını kırpması); S3 (tohum süre sınırının aşılması) | bütün nicelikler | hükme etkisi bilinmiyor | eşleşmenin tutmamasında süre sınırının payı ölçülmedi; blok zaten betimseldir |
| C1 | S3 (tohum süre sınırının aşılması) | V_IN21k_s2501 modelini içeren iki nicelik | hükme etkisi yok | seçilen epok 22; sınır kesin uygulansaydı kesilme yaklaşık 37. epokta olurdu (C1_V_IN21k_s2501_at.log:78-79, 141) |
| C2 | S3 (tohum süre sınırının aşılması) | yalnız ölçek etkileşimi (V-IN21k hücresi üzerinden); σ(R224-SWSL) − σ(R224-IN) etkilenmez | hükme etkisi yok | C1 ile aynı kanıt: seçilen kontrol noktası değişmezdi |
| D | S2 (08.11 kesintisinin V_scrp_s2401 AT aşamasını kırpması); S3 (tohum süre sınırının aşılması) | V_scrp_s2401, V_scrp_s2402 ve V_IN21k_s2501 maskeleme satırları ile 28 modelli Mantel | hükme etkisi yok | üç modelin farkı 3,70, 3,80 ve 2,90 puandır, eşik 10 puandır; kural hepsinde işaret vermez |
| G | S2 (08.11 kesintisinin V_scrp_s2401 AT aşamasını kırpması); S3 (tohum süre sınırının aşılması) | regresyon ve Mantel (V-scr+ ve V_IN21k_s2501 modelleri) | hükme etkisi yok | V-scr+ çıkarılınca artık farkı aynı bölgede kalır (kesif_G_vscrp_dislanmis.json); V_IN21k_s2501 için C1 kanıtı geçerlidir |
| B1-09 | yok | - | - | sapma kaydı yok; 09.11 yeniden başlatması tohum süresine girmez |
| B1-18 | yok | - | - | sapma kaydı yok |

## 13. Açık kalanlar

V-scr+ tam eğitilseydi B'nin eşleşme koşullarının tutup tutmayacağı bilinmiyor. İkinci makinedeki 03.12.2026 tekrarı da bu soruyu yanıtlamamıştır: iki tohumun temiz aşaması 83 epokta 83,05 ve 81,55 ile 88,00 eşiğinin altında kalmış, çekişmeli aşama koşulmamış ve kestirim çıkmamıştır (§4; föy M16); hüküm değişmez. G'nin hükmü tohum değişkenliğini taşımayan aralıklarla verilmiştir; başka tohumlarda artık farkının nerede kalacağı ölçülmemiştir. Girdi çeşitlendirmeli saldırılar ve TGR uyarlamasının doğrulaması koşulmamıştır. Sayılar `results/C1_REFERANS_FOYU.md` dosyasının M14 bölümündedir; makaleye oradan taşınır. Sapmalar `raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md` dosyasındadır.
