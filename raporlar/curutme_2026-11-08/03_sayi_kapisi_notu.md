# Sayı kapısı notu (`scripts/verify_manuscript_numbers.py`, 24.12.2026)

Kapı, sayıların listesini elle tutmaz; metindeki `% FOY:<bölüm>:<satır>` yorumlarından türetir. Örnek: `% FOY:M14.5:2791 ; M14.6:2814 ; M14.7:2849 (açıklama)`. Bölümler `;`, satırlar `,`, aralıklar `-` ile ayrılır; parantez içi okunmaz.
Yorum, paragrafın hemen üstünde durur. Kapsadığı blok sonraki FOY yorumunda ya da boş satırda biter (tablo ve şekil ortamı boş satırda bitmez). Hiçbir bloğa girmeyen sayı GRUPSUZ hatası verir.
Bloktaki her ondalık ve iki ya da daha çok basamaklı her tamsayı, işaretiyle birlikte atfedilen satırlarda bulunmalıdır. Föydeki değerin yuvarlanmış hâli geçer, föyden daha çok basamak geçmez. Bölüm etiketi denetlenmez, satır numarası denetlenir; tablo başlığı değil, değerin kendi satırı yazılır.
`kestirim [alt, üst]` üçlüsü tek bir föy satırında birlikte olmalıdır; M14 tabloları böyledir. "Excludes zero" gibi ifadeler aynı cümledeki aralığa göre denetlenir; cümlede aralık yoksa `% YON: [a; b] FOY:M14.x:satır` gerekir.
`% KAYNAK:` yalnız yorumda açıkça yazılmış değerleri kapsar ve değer adı verilen belgede de geçmelidir. Bu ek için dosya adı tam yazılır (`ON_KAYIT_EK_CURUTME_2026-11-08.md`, `ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md`); yalnız `ON_KAYIT` yazılırsa 29.10 belgesi okunur.
M14'ten sayı eklemek için betikte ya da kapı sabitlerinde değişiklik gerekmez. Sabitler yalnız manşet sayısı (H1-H3, K-a/K-b/K-c, korunma oranı, B6, B8, B10) değişirse ya da föyde olmayan yeni bir tasarım sabiti (`SABITLER`) girerse güncellenir.
Özetteki her sayı kendiliğinden kaleme dönüşür; hem föyde hem gövdede aynı işaretle geçmelidir. Föy yalnız betikle üretilir; yeniden üretimde M14 satırları kayarsa atıflar da güncellenir.
Kopya denetimi, manşete üç birimden yakın sayıları bozuk kopya sayar. PGD-50'nin H2 değeri (+0,262) manşetteki +0,260'a yakındır; kendi satırı (2814) atfedilmezse kapı kalır.
Geçici kopyada sınandı: M14.5, M14.6 ve M14.7 atıflı örnek paragraf geçti, 2814 atfı çıkarılınca kapı kaldı, sapma kaydına KAYNAK atfı geçti. Deneme için `--en-dizin <dizin>` kullanılabilir.
Koşu: `docker exec -e CUDA_VISIBLE_DEVICES= -w /workspace adeb_eval python -B scripts/verify_manuscript_numbers.py`; ardından `test_verify_manuscript_numbers.py` ve `check_manuscript_claims.py`. TR aynası varsayılan olarak yalnız bilgidir (`--tr-zorunlu` ile kapıya girer).
