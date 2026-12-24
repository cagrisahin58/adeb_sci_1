# Sayı denetimi (ikinci adım)

Yöntem: `paper/manuscript/sections/*.tex` ve `main.tex` içindeki `% FOY:<bölüm>:<satır>`
yorumlarından başlayıp `results/C1_REFERANS_FOYU.md` satırlarını tek tek açtım.
Kabuk erişimi verilmediği için betik çalıştırmadım; satırlar okunarak karşılaştırıldı.

## Denetlenen kümeler (hepsi tutuyor)

| Föy satırı | Nicelik | Makaledeki yer |
|---|---|---|
| 16-17 | Tablo I: AA 37.93±0.14 / 29.14±0.40 | Tablo 1, PDF s. 12 |
| 28-29, 43-45 | Koşullu yanıltma, her-ikisi-doğru, McNemar sınırları | IV-A |
| 53-56, 159-164, 185 | Dört protokol asimetrileri, N, yayılım, SVHN | Şekil 16, IV-J |
| 361-364 | Epsilon taraması | Ek A, Şekil 18 |
| 390 | Toplamsal ayrıştırma (+5.13 / −2.03 / +4.41) | IV-B |
| 868-871 | Standart eğitimli hedeflerde p (0.8774; 1.58 puan) | IV-J |
| 1006-1007 | Havuz eğimleri (+0.872; +0.559) | IV-J |
| 1038-1039, 1073-1075 | 60 nokta eğimleri, özdeşlik sapması (1.09; 0.13; 57/60) | IV-J |
| 1157, 1161 | p en küçük 0.989014; artık 0.41 puan | IV-J |
| 1452-1472 | 2x2 koşuları, AT epokları, maskeleme farkları, manipülasyon denetimi | Tablo 5, IV-D |
| 1496-1513 | Hücre ortalamaları ve koşu satırları | Tablo 5 |
| 1526-1536, 1545-1555 | H1-H3 ve duyarlılıklar | Tablo 6 |
| 1561-1578 | S1-S7, S4 çiftleri | IV-D, Tablo 2 |
| 1587-1606 | K-a, K-b, K-c ve duyarlılıklar | Tablo 4 |
| 1620-1629, 1648-1655 | G_PGD, G_best, korunma, TGR farkları | Tablo 7 |
| 1666-1673 | B6 maskeleme (3.20-7.40) | IV-E |
| 1703-1722 | Tablo 2 üç ayarı, görüntü bootstrap SD | Tablo 2 |
| 1745-1751 | Havuz sigma/rho | Tablo 3 |
| 1764-1771 | |g| 0.0044, ölçek karşılaştırmaları | IV-J |
| 1838-1860 | CIFAR-100 K-a/K-b/K-c ve duyarlılıklar | Tablo 4 |
| 1930-1947 | ImageNetV2 çiftleri, dondurulmuş betik çıktısı, Hodge | Tablo 8, IV-F |
| 1970-1990, 1996-2001, 2009-2011 | Gradyan ailesi, kısmi Mantel, çift tipi ortalamaları | Tablo 9 |
| 2088-2114 | Hiyerarşik bootstrap ve karar karşılaştırması | IV-C, Tablo 4 |
| 2131-2133, 2171-2176, 2200-2202 | S10-3, aile içi permutasyon, R18-R50 | IV-G |
| 2290-2291 | 2q−1 | Tablo 4 |
| 2688-2704 | Blok A | Tablo 10 |
| 2714-2725 | Blok B | Tablo 10, IV-I |
| 2742-2745 | Blok C1, C2 | Tablo 10 |
| 2763-2776 | Blok D ve 28 modelli gradyan | IV-I |
| 2791-2798 | Blok G | Tablo 10, IV-I |
| 2807-2828 | B1-09, B1-18 | Tablo 11 |
| 2841-2857 | Bütçelere göre hücre rho değerleri | Tablo 11, IV-I |
| 2871-2893 | Blok G keşifsel okumaları | IV-I |
| 2911-2940 | Her-ikisi-doğru (iki tanım) | IV-H |
| 2953-2967 | Ölçek ailesi ve h ölçeği | IV-H |
| 3001-3009 | AA w ile q 0.866, H3 +0.045 | V-D |
| 3054-3057, 3081-3093 | Dolaşım, gürültü, serbest eğim; temiz doğruluk doğrusu | IV-D |
| 3114-3117, 3143-3145 | z değerleri, Welch-Holm p | IV-D |
| 3205-3221 | İkinci makinedeki tekrar | IV-I, IV-K |

## Bulgu

Tek uyuşmazlık yok. İzlenemeyen tek sayı grubu: `03_methodology.tex:308`'deki G öz testi
(−0.029 [−0.045; −0.016], dokuz model); değer `ON_KAYIT_EK_CURUTME_2026-11-08.md` satır 127 ve
174'te bulundu, föyde karşılığı yok. A'nın −0.029'u föy 2891'de var.

## Kendi hesaplarım

- Gövde metni sözcük sayıları (yorum satırları, tablo ve şekil blokları hariç):
  01: 1514; 02: 1189; 03: 3586; 04: 6676; 04z: 331; 05: 2420; 06: 447; 07: 1090; toplam 17.253.
- Şekil 17 verisi (`paper/figures_v3/fig15_spread_clean_gap.kanit.json`): 60 nokta;
  |yayilim_uc − ozdeslik_ongorusu_mutlak| en büyük 1.09, ortalama 0.139; sağ panelde
  |bas_kaynak_eksi_bc_asimetri| < 0.01 olan 5 noktanın hepsi "standart egitimli modeller" grubunda.
  Not: makalenin 0.13'ü farklı bir nicelik (özdeşlik öngörüsü ile ölçülen ham−tc farkı, föy 1073).
- Şekil 17 veri dosyasının kendi föy karşılaştırması: 48 karşılaştırma, 0 uyuşmazlık.
