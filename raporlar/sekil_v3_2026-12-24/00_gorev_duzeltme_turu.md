# Şekiller v3, düzeltme turu: üst Fable'nin gözle notları (24.12.2026)

Üst Fable sekiz şekle baktı (fig1, fig5, fig6, fig9, fig12, fig13 ve iki yeni şekil): yön doğru, dil tutarlı ve ölçüt şekle yakın; Üslup H kararı kesinleşti. Tek bir düzeltme turu yapılır. Bu notlar çürütücünün bulgularıyla (`03_curutucu.md`) birlikte uygulanır.

1. fig1 (e) ve fig9: R32 işaretleri üst üste biniyor; üç koşu ayırt edilecek biçimde dikey ya da yatay küçük kaydırma (değer ekseninde değil, kategorik eksende) uygulanır.
2. fig1 (c) lejantında "second." kısaltması: "secondary" sığacak biçimde düzenlenir. fig8'deki "transf." kısaltması da açılır.
3. fig9: "difference" sözcüğü ile "I(σ) +0.260" birbirinden kopuk duruyor; iki "shift" köşeli bağı tek bir bağla birleştirilir ve sonuç onun ucuna yazılır.
4. fig13_protocol_settings takımın en zayıf şekli: sıkışık, lejant gövdeyle aynı ağırlıkta, SVHN satırındaki iki yayılım değeri (4,14 ve 3,26) neye ait olduğu yazılmadan duruyor. Şekil yeniden kurulur: gerekirse çift sütun, veri kümesi başına tek satır hizası, dört protokol doğrudan etiketli, yayılım sütununda her değerin hangi çifte ait olduğu açık, lejant küçük.
5. Makale düzeyindeki iki zenginlik FAIL'i (çok panelli şekil payı 0,684; art arda aynı adlandırma 4): şekillerin içeriği bozulmadan giderilebiliyorsa giderilir (ör. adlandırma adımı yapıya göre değiştirilerek); giderilemiyorsa nedeni raporda bırakılır.
6. epsilon_sweep içindeki WRN-28-10 serisi kalır. Karar: seri föyün "Epsilon taraması" bölümünde (`results/C1_REFERANS_FOYU.md` satır 352-364) duruyor ve föy makaleye giren sayıların tek kaynağı; kaynak dosyasının tarihi notu raporda kalır.

Düzeltme turundan sonra: değişen şekiller kapılardan yeniden geçer ve kurulur; metin kolu bitti ve `paper/manuscript` 5a37de9 commit'iyle son hâlinde, bu yüzden `paper/manuscript_v3/derle_v3.sh` son kez koşulur (WSL), main_v3 sayfa sayısı ve uyarılar raporlanır; `paper/submission/Drawing_drafts_v3` yeniden paketlenir (SHA256SUMS, yol taraması). Kısıtlar aynı: GPU yok, commit yok, korunan yollar değişmez.
