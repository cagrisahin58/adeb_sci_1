#!/usr/bin/env bash
# ACIK DEPO KURUCU (2026-10-02; 2026-10-31 yeni baslik ve on kayit dosyalari)
#
# Makale gonderimi icin HERKESE ACIK, derlenmis bir depo uretir:
#   teslim/acik_depo/cnn-vit-robustness-protocols/
# Yerel kopyada .git varsa gecmis KORUNUR: calisma agaci yeniden doldurulur ve var olan
# kaydin ustune YENI bir kayit atilir (normal push ile gider). .git yoksa ilk kurulum yapilir.
#
# KULLANIM
#   bash scripts/acik_depo_kur.sh --dry-run    # hicbir sey yazmaz; ne kopyalanacagini
#                                              # boyutlariyla listeler
#   bash scripts/acik_depo_kur.sh              # depoyu kurar ve YEREL bir kayit atar
#   bash scripts/acik_depo_kur.sh --with-npz   # ikinci ekin ornek bazli npz kayitlarini da
#                                              # ekler (~160 MB). Ilk iki kayitli asamanin
#                                              # npz kayitlari (~61 MB) HER ZAMAN girer.
#
# BU BETIK HICBIR ZAMAN PUSH ETMEZ. GitHub'da depoyu acmak ve itmek kullanicinin
# isidir; komutlar betigin sonunda yorum ve ekran ciktisi olarak verilir.
#
# 2026-10-31 DEGISIKLIGI (celisik dogrulayici bulgusu 1): makalede ve gonderim
# belgelerinde verilen adres 404 donuyordu; yerel kopya 4 Ekim tarihli tek commit
# idi, README ve CITATION.cff eski basligi tasiyordu, on kayit belgeleri ve
# dondurulmus cozumleme betigi yoktu. Bu surum:
#   - yeni basligi README, CITATION.cff ve commit mesajina yazar,
#   - on kayit belgelerini, sapma kaydini, hucre tablolarini, dondurulmus betigi,
#     ek betikleri ve konsey cikti JSON'larini OZGUN YOLLARIYLA kopyalar (foy
#     kurucusu ve SHA-256 kayitlari bu yollari kullanir),
#   - bu dosyalarin tam dosya SHA-256 ozetlerini REGISTRATION_SHA256SUMS.txt'e yazar,
#   - konsey_adv_onbellek (2,3 GB cekismeli ornek onbellegi), konsey_smoke,
#     ek_loglar ve ek_regresyon dizinlerini disarida birakir (eski genel dongu
#     results/q1/* altindaki her seyi kopyaliyordu),
#   - --dry-run ile yalniz listeler.
#
# 2026-12-25 DEGISIKLIGI (kullanici karari: ikinci ekin kayitlari acik depoda):
#   - gecmisi korur (rm -rf + git init yalniz ilk kurulumda), ikinci ekin (8 Kasim 2026,
#     a65507f) kayit metni, sapma kayitlari, hucre tablolari, hukum tablosu, betikleri ve
#     cozumleme ciktilari; 7 Kasim ve 25 Aralik kesifsel betik ve ciktilari; figures_v3
#     veri, kanit ve betikleri eklendi,
#   - kayittan once gizlilik taramasi yapar: kisisel yol ya da e-posta tasiyan ve
#     dondurulmus OLMAYAN dosya surumden cikarilir, sir (anahtar) bulunursa betik durur;
#     surume giren her npz allow_pickle=False ile acilip icerigi taranir (numpy icin
#     adeb_eval konteyneri kullanilir, salt okuma, ekran karti yok),
#   - ilk iki kayitli asamanin ornek bazli kayitlari ve foy kurucusunun kucuk girdileri
#     varsayilan olarak girer (makalenin veri erisimi paragrafi bunlari vaat eder),
#   - ikinci ekin §16'sindaki 21 ozeti ve a65507f'deki kayit metnini surumde dogrular.
#
# Kapsam, makaledeki "Data and Code Availability" vaadiyle birebir:
#   analiz hatti + tablo/sekil betikleri + ornek bazinda kayitlar
#   + sabit dogrulama bolmesi indeksleri + tohumlar (README'de)
#   + on kayit belgeleri, dondurulmus betik, hucre tablolari.
# ICERMEZ: model agirliklari (~40 GB), arsivlenmis cekismeli ornekler
#   (results/q1/adv_archive, konsey_adv_onbellek), '_' ile baslayan ic sinamalar,
#   Turkce ic raporlar (.md; on kayit belgeleri, sapma kayitlari ve hukum tablosu HARIC),
#   el yazmasi kaynaklari, sekil goruntuleri (png, pdf, svg, eps, vsdx).
#
# Karar kaydi: kullanici 2026-10-02 -- adeb_sci_1 kapali kalir, yeni depo
# acilir. Ilk surum f1bcb81 (2026-11-07); sonraki surumler onun ustune eklenir.
set -eu
cd /home/firat/projects/adeb_sci_1

KURU=0
NPZ=0
for a in "$@"; do
    case "$a" in
        --dry-run) KURU=1 ;;
        --with-npz) NPZ=1 ;;
        -h|--help) sed -n '2,17p' "$0"; exit 0 ;;
        *) echo "bilinmeyen secenek: $a (gecerli: --dry-run, --with-npz)"; exit 2 ;;
    esac
done

AD=cnn-vit-robustness-protocols
OUT="teslim/acik_depo/$AD"
KOK=/home/firat/projects/adeb_sci_1
SHA=$(git rev-parse --short HEAD)
BASLIK="Less a Weak Source than a Different One: Vulnerability, Similarity and Direction in CNN-ViT Adversarial Transfer under an Architecture-by-Initialization Design"
EKSIK=0
TOPLAM=0
ADET=0
ONKAYIT_LISTESI=()
KOPYALANAN=()

# Gizlilik oruntuleri. KISISEL: dondurulmus olmayan dosyada gecerse dosya surumden cikar.
# MAKINE: yalniz raporlanir (gunluk ve .txt dosyalari icin eleme olcutudur). SIR: betik durur.
KISISEL='/home/firat|[A-Za-z]:[\\/]+Users[\\/]|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
MAKINE='/mnt/[a-z]/|/home/[a-z]|/root/|(^|[^A-Za-z])[A-Z]:[\\/]|DESKTOP-|LAPTOP-'
SIR='ghp_[A-Za-z0-9]|github_pat_|(^|[^A-Za-z])sk-[A-Za-z0-9_-]{8}|Bearer +[A-Za-z0-9._-]{8}|(token|secret|passw(or)?d|api_?key)["'"'"' ]*[:=] *["'"'"'][A-Za-z0-9_./+-]{16,}'

if [ "$KURU" = 1 ]; then
    echo "KURU KOSU: hicbir dosya yazilmaz, $OUT silinmez. Kaynak revizyon: $SHA"
else
    # Bosaltma yalniz beklenen mutlak yolda yapilir; .git'e dokunulmaz.
    mkdir -p "$OUT"
    OUT_TAM=$(cd "$OUT" && pwd -P)
    if [ "$OUT_TAM" != "$KOK/teslim/acik_depo/$AD" ]; then
        echo "DUR: beklenmeyen cikti yolu: $OUT_TAM"; exit 3
    fi
    if [ -d "$OUT_TAM/.git" ]; then
        if [ "$(git -C "$OUT_TAM" branch --show-current)" != main ]; then
            echo "DUR: acik depo main dalinda degil"; exit 4
        fi
        if [ -n "$(git -C "$OUT_TAM" status --porcelain)" ]; then
            echo "DUR: $OUT calisma agacinda kaydedilmemis degisiklik var (yarim kalmis kosu olabilir)"; exit 4
        fi
        if git -C "$OUT_TAM" rev-parse -q --verify origin/main > /dev/null \
           && [ "$(git -C "$OUT_TAM" rev-parse HEAD)" != "$(git -C "$OUT_TAM" rev-parse origin/main)" ]; then
            echo "DUR: yerel main ile origin/main ayni degil (gonderilmemis kayit var); once o cozulmeli"; exit 4
        fi
        ONCEKI=$(git -C "$OUT_TAM" rev-parse --short HEAD)
        echo "Var olan gecmis korunuyor (son kayit $ONCEKI); calisma agaci bosaltiliyor."
    fi
    find "$OUT_TAM" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
fi

# kopyala KAYNAK HEDEF_DIZIN : KAYNAK'i depoda HEDEF_DIZIN altina kopyalar.
kopyala() {
    local src="$1" hedef="$2" b
    if [ ! -e "$src" ]; then
        echo "  ! YOK: $src"; EKSIK=$((EKSIK + 1)); return 0
    fi
    b=$(du -sb "$src" | cut -f1)
    TOPLAM=$((TOPLAM + b)); ADET=$((ADET + 1)); KOPYALANAN+=("$src")
    if [ "$KURU" = 1 ]; then
        printf '  + %-72s -> %-28s %s\n' "$src" "${hedef:-.}/" "$(du -sh "$src" | cut -f1)"
    else
        mkdir -p "$OUT/$hedef"
        cp -r "$src" "$OUT/$hedef/"
        echo "  + $src"
    fi
}
# yolunu_koru KAYNAK : depoda ayni goreli yola kopyalar.
yolunu_koru() { kopyala "$1" "$(dirname "$1")"; }
# kayitli DOSYA... : yolunu koruyarak kopyalar ve saglama listesine ekler.
kayitli() { local f; for f in "$@"; do yolunu_koru "$f"; ONKAYIT_LISTESI+=("$f"); done; }
# gunluk_ekle DOSYA... : kayit belgelerinin kanit gosterdigi gunluk/.txt dosyasini, 1 MiB'tan kucukse
# (ozel depoda git'in izledigi sinir) ve makine yolu tasimiyorsa alir; almazsa nedenini yazar.
gunluk_ekle() {
    local f n
    for f in "$@"; do
        [ -f "$f" ] || { echo "  - $f (haric: yok)"; continue; }
        n=$(grep -cIE "$KISISEL|$MAKINE" "$f" || true)
        if [ "$n" -gt 0 ]; then echo "  - $f (haric: $n satirda makine yolu)"
        elif [ "$(stat -c %s "$f")" -gt 1048576 ]; then echo "  - $f (haric: 1 MiB ustu, $(du -h "$f" | cut -f1))"
        else kayitli "$f"; fi
    done
}

echo "== ornek bazindaki kayitlar (C1 kampanyasi) =="
for d in c1_seeds c1_transfer c1_gradient c1_c2 c1_c3 c1_c4 c1_c5 c1_a3 c1_a5 \
         c1_addenda c1_drift c1_eval c1_eval_clean c1_statval c1_sweep; do
    [ -d "results/$d" ] && kopyala "results/$d" results
done
for f in results/C1_REFERANS_FOYU.md results/c1_eval_summary.json \
         results/c1_behavior_summary.json results/c1_c45_summary.json; do
    [ -f "$f" ] && kopyala "$f" results
done
# WRN-28-10 referans degerlendirmesi (epsilon taramasi ve Tablo 1 referans satiri foyde bunu okur)
[ -d results/wrn_eval ] && kopyala results/wrn_eval results

echo "== results/q1 (konsey disi) =="
for p in results/q1/*; do
    b=$(basename "$p")
    case "$b" in
        adv_archive|_*|konsey_*|curutme_*|ek_loglar|ek_regresyon)
            echo "  - results/q1/$b (haric)"; continue ;;
    esac
    kopyala "$p" results/q1
done

echo "== on kayit belgeleri, sapma kaydi, hucre tablolari (zorunlu) =="
for f in raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md \
         raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md \
         raporlar/konsey_2026-10-29/hucre_tablosu.json \
         raporlar/konsey_2026-10-29/hucre_tablosu_b8.json \
         raporlar/konsey_2026-10-29/hucre_tablosu_b9.json \
         raporlar/konsey_2026-10-29/hucre_tablosu_a10.json \
         results/q1_research/ONKAYIT_SAPMALAR.md; do
    yolunu_koru "$f"; ONKAYIT_LISTESI+=("$f")
done

echo "== dondurulmus cozumleme betigi, ek betikler, foy kurucusu (zorunlu) =="
for f in experiments/q1_konsey_ayrisim.py experiments/q1_ek_transfer_matrix.py \
         experiments/q1_ek_ayrisim.py experiments/q1_ek_gradyan_kosinus.py \
         experiments/q1_ek_masa.py experiments/c1_c3_transfer_matrix.py \
         tests/test_q1_ek.py scripts/build_reference_sheet.py; do
    yolunu_koru "$f"; ONKAYIT_LISTESI+=("$f")
done

echo "== konsey cikti JSON'lari (zorunlu) =="
KONSEY_JSON=(results/q1/konsey_ayrisim_b2.json results/q1/konsey_ayrisim_b4.json
             results/q1/konsey_ayrisim_b5.json results/q1/konsey_b6_maskeleme.json
             results/q1/konsey_b9_c100/b9_dondurulmus_b2.json
             results/q1/konsey_b9_c100/b9_sarmalayici_b2.json
             results/q1/konsey_b9_c100/b9_sarmalayici_b2.json.sarmalayici.json
             results/q1/konsey_b8_imagenetv2/b8_betimsel.json
             results/q1/konsey_b8_imagenetv2/b8_dondurulmus_b2.json
             results/q1/konsey_b10_gradyan/b10_aile.json)
KONSEY_JSON+=(results/q1/konsey_b10_gradyan/mantel_*.json)
KONSEY_JSON+=(results/q1/konsey_b10_gradyan/*/kosinus_ozet.json)
KONSEY_JSON+=(results/q1/konsey_ek_masa/*.json)
for f in "${KONSEY_JSON[@]}"; do
    yolunu_koru "$f"; ONKAYIT_LISTESI+=("$f")
done

echo "== ikinci ek (8 Kasim 2026, a65507f): kayit, sapma, hucre tablolari, hukum tablosu (zorunlu) =="
EK2=raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md
kayitli "$EK2" raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md \
        raporlar/konsey_2026-10-29/DONDURMA_2026-11-08.txt \
        raporlar/konsey_2026-10-29/hucre_tablosu_curutme.json \
        raporlar/konsey_2026-10-29/hucre_tablosu_curutme_ofis.json \
        raporlar/curutme_2026-11-08/01_karar_tablosu.md raporlar/curutme_2026-11-08/01_karar_tablosu.json

echo "== ikinci ek: betikler (zorunlu) =="
# konsey_b6_maskeleme.py ikinci ekin §16 tablosundadir. ek_zincir_komutlari.sh sapma kaydinda anilir.
kayitli experiments/q1_curutme_*.py scripts/curutme_*.py scripts/curutme_zincir.sh \
        scripts/konsey_tam_zincir.sh scripts/konsey_b6_maskeleme.py scripts/ek_zincir_komutlari.sh
echo "== kesifsel cozumleme betikleri (7 Kasim ve 25 Aralik 2026) =="
kayitli experiments/q1_kesif_uc_terimli_ayrisim.py arsiv/b2_yardimci/_curutme_*.py

echo "== kesifsel ciktilar (results/q1/curutme_2026-11-07) =="
kayitli results/q1/curutme_2026-11-07/*.json
echo "== ikinci ek ciktilari (results/q1/curutme_2026-11-08; json, tsv, csv, tamam$([ "$NPZ" = 1 ] && echo ', npz')) =="
C2=results/q1/curutme_2026-11-08
mapfile -t C2_CIKTI < <(find "$C2" -type f \( -name '*.json' -o -name '*.tsv' -o -name '*.csv' -o -name '*.tamam' \) | sort)
kayitli "${C2_CIKTI[@]}"
C2_NPZ_ADET=$(find "$C2" -name '*.npz' | wc -l)
C2_NPZ_MB=$(find "$C2" -name '*.npz' -printf '%s\n' | awk '{t+=$1} END{printf "%.0f", t/1e6}')
if [ "$NPZ" = 1 ]; then
    while IFS= read -r f; do yolunu_koru "$f" > /dev/null; done < <(find "$C2" -name '*.npz' | sort)
    echo "  + $C2/**/*.npz ($C2_NPZ_ADET dosya, $C2_NPZ_MB MB)"
else
    echo "  - $C2/**/*.npz (haric: $C2_NPZ_ADET dosya, $C2_NPZ_MB MB; --with-npz ile eklenir)"
fi
echo "== ikinci ek: kayit belgelerinin kanit gosterdigi gunlukler =="
L2=logs/curutme_2026-11-08
C2_GUNLUK=("$C2/indirme_sha256.txt" "$C2/_duman/yukleyici_hizi.txt" "$C2/_duman/regresyon_ozet.md" "$C2"/_duman/regresyon_*.txt
           "$C2/_duman/duman_B_s2401.log" "$C2/_duman/duman_C1_mini_temiz.log" "$C2/_duman/duman_C2_mini_temiz.log")
gunluk_ekle "${C2_GUNLUK[@]}" "$L2/zincir.log" "$L2/A.log" "$L2/B1-09.log" \
    "$L2"/B_V_scrp_s240{1,2}_{temiz,at}.log "$L2"/C1_V_IN21k_s250{1,2}_at.log "$L2"/C2_R224_SWSL_s150{1,2}_at.log \
    "$L2/ofis_B/konsol.log"
while IFS= read -r f; do
    case " ${C2_GUNLUK[*]} " in *" $f "*) ;; *) echo "  - $f (haric: kayit belgelerinde anilmiyor)" ;; esac
done < <(find "$C2" -type f \( -name '*.log' -o -name '*.txt' -o -name '*.md' \) | sort)

# Icerigi degistirilemeyen dosyalar: makine yolu tasisalar da surumde kalir, yalniz raporlanir.
DONDURULMUS=(raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md
             "$EK2" raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md raporlar/konsey_2026-10-29/DONDURMA_2026-11-08.txt
             raporlar/konsey_2026-10-29/hucre_tablosu*.json results/q1_research/ONKAYIT_SAPMALAR.md results/C1_REFERANS_FOYU.md)
# Ikinci ekin §16 tablosundaki 21 dosya da dondurulmustur ("ozet  yol" satirlari).
EK2_OZET=$(sed -nE 's/^\| `([^`]+)` \|[^|]*\| `([0-9a-f]{64})` \|$/\2  \1/p' "$EK2")
mapfile -t -O "${#DONDURULMUS[@]}" DONDURULMUS < <(printf '%s\n' "$EK2_OZET" | cut -c67-)

echo "== konsey kayit dizinleri (ilk iki kayitli asama; ornek bazli npz dahil) =="
for d in konsey_b2_panel konsey_b4_matris konsey_b5_saldiri konsey_b6_aa \
         konsey_b8_imagenetv2 konsey_b9_c100 konsey_b10_gradyan; do
    kopyala "results/q1/$d" results/q1
done
# konsey_masa: yalniz ciktilar; _dogrulayici alt dizini ic sinamadir ('_' kurali)
for f in results/q1/konsey_masa/*.json; do yolunu_koru "$f"; done
for f in results/q1/konsey_sentez_r_tau_masa.json results/q1/konsey_pilot_zaman*.json; do yolunu_koru "$f"; done
echo "  - results/q1/konsey_adv_onbellek, konsey_smoke, _konsey_sahte, konsey_masa/_dogrulayici (haric)"

echo "== sekil kanitlarinin ve foy kurucusunun okudugu kucuk girdiler (ilk iki asama) =="
kayitli results/q1/konsey_kayit_kurallari.json results/q1/konsey_zaman_cizelgesi.json results/q1/konsey_b3_tarif.json \
        results/q1/konsey_b3_defter.tsv results/q1/konsey_zincir_durum.tsv logs/konsey_zincir.log \
        results/q1/ek_loglar/ek_zincir_1.log results/q1/ek_loglar/ek_zincir_2.log results/q1/ek_loglar/regresyon_gpu200.txt \
        results/q1/ek_regresyon/gpu_n200/karsilastirma_ozgun_catal.json \
        results/q1/ek_regresyon/gpu_n200/karsilastirma_ozgun_onb_catal_onb.json \
        raporlar/konsey_2026-10-29/_ek_denetim/dis/rb/in_*.json \
        arsiv/b2_yardimci/_m12_ek_masa.py arsiv/b2_yardimci/_m13_{kayit,ortak,tarif,zaman}.py
yolunu_koru paper/figures_v3/palettes/adeb_v3.yaml

echo "== kod =="
for d in src cli; do [ -d "$d" ] && kopyala "$d" .; done
for f in scripts/generate_journal_figs_c1.py \
         scripts/fig_protokol_kumeleri_veri.py scripts/q1_e3_figur.py \
         scripts/verify_manuscript_numbers.py scripts/check_manuscript_claims.py \
         scripts/fig_yayilim_temiz_fark_veri.py scripts/q1_havuz_analiz_hepsi.sh \
         scripts/dis_veri_mahmood.py scripts/q1_havuz_indir.py \
         scripts/q1_son_kontrol_noktasi_run.sh scripts/q1_temiz_ve_havuz_run.sh; do
    [ -f "$f" ] && kopyala "$f" scripts
done
for f in experiments/*.py; do
    case "$f" in
        experiments/q1_konsey_ayrisim.py|experiments/q1_ek_*.py|experiments/c1_c3_transfer_matrix.py) ;;
        experiments/q1_curutme_*.py|experiments/q1_kesif_uc_terimli_ayrisim.py) ;;
        *) kopyala "$f" experiments ;;
    esac
done
kopyala paper/figures/fig_protocol_sets.py paper/figures
kopyala paper/figures/fig_yayilim_temiz_fark.py paper/figures
echo "== makale sekilleri (figures_v3): veri, kanit ve betikler; goruntu dosyalari haric =="
for f in paper/figures_v3/veri/*.json paper/figures_v3/*.kanit.json paper/figures_v3/*.py; do yolunu_koru "$f"; done
echo "== veri bolmeleri, bagimliliklar =="
for f in data/val_split_indices*.json; do kopyala "$f" data; done
kopyala requirements.txt .
if [ "$KURU" = 1 ]; then
    echo "  + configs/ (okunabilen dosyalar; okunamayanlar atlanir)"
    find configs -type f ! -readable | sed 's/^/  - okunamadi, atlanacak: /'
    echo "  - results/q1/dis_veri/mahmood2021.pdf (telif; silinecek)"
    echo "  - results/**/*.md (ic raporlar; C1_REFERANS_FOYU.md ve ONKAYIT_SAPMALAR.md HARIC, silinecek)"
    echo "== gizlilik on taramasi (kaynaklarda; kisisel yol ya da e-posta) =="
    grep -rIlE --exclude-dir=__pycache__ "$KISISEL" "${KOPYALANAN[@]}" | sort -u | while IFS= read -r f; do
        case " ${DONDURULMUS[*]} " in
            *" $f "*) echo "  ! $f (dondurulmus: kalacak, raporlanacak)" ;;
            *) echo "  - $f (surumden cikarilacak)" ;;
        esac
    done || true
fi

if [ "$KURU" = 0 ]; then
    mkdir -p "$OUT/configs" "$OUT/paper/figures/final"
    # Mahmood ve ark. makalesinin PDF'i (telif) depoya girmez; programla okunmus metin ve JSON'lar girer.
    rm -f "$OUT/results/q1/dis_veri/mahmood2021.pdf"
    # Turkce ic raporlar (C*_RAPORU.md, E*_RAPORU.md ...) disarida; referans foyu ve sapma kaydi kalir.
    find "$OUT/results" -name '*.md' ! -name 'C1_REFERANS_FOYU.md' ! -name 'ONKAYIT_SAPMALAR.md' \
        -print -delete | sed 's/^/  - ic rapor silindi: /'
    # configs: root:root sahipli, okunamayan dosyalar (ornegin cifar10_trades_v3.yaml,
    # makalede kullanilmayan TRADES denemesi) atlanir ve adlari yazilir.
    ( cd configs && find . -type f -readable -exec cp --parents {} "../$OUT/configs/" \; )
    find configs -type f ! -readable | sed 's/^/  - okunamadi, atlandi: /'
    touch "$OUT/paper/figures/final/.gitkeep"

    # Referans foyu kurucusu depo kokunu betigin konumundan bulsun
    # (orijinal: /workspace ya da ~/projects/adeb_sci_1).
    sed -i 's|^ROOT = .*|ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))|' \
        "$OUT/scripts/build_reference_sheet.py"
    grep -n '^ROOT = ' "$OUT/scripts/build_reference_sheet.py"
    # Ayni sey Path tabanli dort betik icin: /workspace ya da ~/projects/adeb_sci_1 yerine depo koku.
    for f in fig_protokol_kumeleri_veri.py q1_e3_figur.py verify_manuscript_numbers.py generate_journal_figs_c1.py; do
        sed -i -E 's|^ROOT = Path\("/workspace"\) if Path\("/workspace/results"\)\.is_dir\(\) else Path\.home\(\) / "projects/adeb_sci_1"$|ROOT = Path(__file__).resolve().parents[1]|' "$OUT/scripts/$f"
        grep -n '^ROOT = ' "$OUT/scripts/$f"
    done

    find "$OUT" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
    find "$OUT" -name '*.pyc' -delete 2>/dev/null || true

    echo "== gizlilik ve temizlik taramasi =="
    TARAMA=/tmp/acik_depo_tarama.txt; : > "$TARAMA"
    # tara ETIKET SECENEK ORUNTU : satirlari TARAMA dosyasina yazar, ozetini basar.
    tara() {
        local n k
        ( cd "$OUT" && grep -rnI$2 --exclude-dir=.git -- "$3" . || true ) | sed 's|^\./||' > /tmp/acik_depo_tarama_$$.txt
        n=$(wc -l < /tmp/acik_depo_tarama_$$.txt); k=$(cut -d: -f1 /tmp/acik_depo_tarama_$$.txt | sort -u | wc -l)
        { echo "### $1: $n satir, $k dosya"; cut -c1-300 /tmp/acik_depo_tarama_$$.txt; } >> "$TARAMA"
        printf '  %-44s %6s satir %5s dosya\n' "$1" "$n" "$k"
        rm -f /tmp/acik_depo_tarama_$$.txt
    }
    tara "kisisel yol ya da e-posta" E "$KISISEL"
    tara "makine yolu ya da makine adi (raporlanir)" E "$MAKINE"
    tara "sir kalibi (anahtar, belirtec)" iE "$SIR"
    tara "makine adi $(hostname) (Firat University haric)" iP "\\b$(hostname)\\b(?!('?a|[ .]*Univ))"
    tara "yazar adi ya da hesap adi" iE 'cagri[ ._-]?sahin|sahin58|[\\/]cagri([^a-z]|$)'
    tara "ham: cagri (Turkce sozcuk dahil)" i 'cagri'
    tara "ham: token (ViT belirtecleri dahil)" i 'token'
    tara "ham: ghp_, sk-, Bearer" E 'ghp_|sk-|Bearer '
    echo "  ayrintili liste: $TARAMA"
    if ( cd "$OUT" && grep -rqIiE --exclude-dir=.git -- "$SIR" . ); then
        ( cd "$OUT" && grep -rnIiE --exclude-dir=.git -- "$SIR" . | cut -c1-120 ); echo "DUR: sir kalibi bulundu; kayit atilmadi."; exit 5
    fi
    while IFS= read -r f; do
        case " ${DONDURULMUS[*]} " in
            *" $f "*) echo "  ! $f: kisisel yol ya da e-posta tasiyor, dondurulmus oldugu icin KALDI" ;;
            *) echo "  - CIKARILDI $f: $(grep -oIE "$KISISEL" "$OUT/$f" | sort -u | head -3 | tr '\n' ' ')"; rm -f "$OUT/$f" ;;
        esac
    done < <(cd "$OUT" && grep -rIlE --exclude-dir=.git -- "$KISISEL" . | sed 's|^\./||' | sort)
    echo "== npz icerik taramasi (tek is parcacigi, allow_pickle=False) =="
    NPZ_RAPOR=/tmp/acik_depo_npz.txt
    if ! docker exec -i -e CUDA_VISIBLE_DEVICES= -e OMP_NUM_THREADS=1 -e OPENBLAS_NUM_THREADS=1 -e PYTHONDONTWRITEBYTECODE=1 \
            -w "/workspace/$OUT" adeb_eval python - > "$NPZ_RAPOR" <<'PY'
# Cikti satirlari: CIKAR<TAB>yol<TAB>neden ; son satir OZET.
# Dize dizileri ve uye adlari '/home/', 'Users', '@', 'cagri' icin; ham baytlar (dosya ve acilmis
# uyeler) ayni oruntuler icin taranir. Ikili veride tek basina '@' rastgele bayttir (0x40); orada
# e-posta kalibi aranir.
import os, re, zipfile
import numpy as np
METIN = re.compile(r"/home/|users|@|cagri", re.I)
HAM = re.compile(rb"/home/|Users|[Cc][Aa][Gg][Rr][Ii]|[A-Za-z0-9._%+-]{2,}@[A-Za-z0-9-]{2,}\.[A-Za-z]{2,}")
n = dizi = dize = cikan = 0
for kok, dl, fl in os.walk("."):
    dl[:] = sorted(x for x in dl if x != ".git")
    for ad in sorted(fl):
        if not ad.endswith(".npz"):
            continue
        p = os.path.relpath(os.path.join(kok, ad), "."); n += 1; neden = []
        try:
            with np.load(p, allow_pickle=False) as z:
                for k in z.files:
                    a = z[k]; dizi += 1
                    if METIN.search(k): neden.append(f"uye adi {k}")
                    if a.dtype.kind in "SU" or a.dtype.names:
                        dize += 1
                        t = " ".join(map(str, a.ravel().tolist())) + " ".join(a.dtype.names or ())
                        m = METIN.search(t)
                        if m: neden.append(f"dize dizisi {k}: {t[max(0, m.start() - 20):m.end() + 40]!r}")
            for b in [open(p, "rb").read()] + [zipfile.ZipFile(p).read(u) for u in zipfile.ZipFile(p).namelist()]:
                m = HAM.search(b)
                if m: neden.append(f"ham bayt {m.group()[:40]!r}")
        except Exception as e:
            neden.append(f"acilamadi: {type(e).__name__}: {str(e)[:80]}")
        if neden:
            cikan += 1; print("CIKAR", p, "; ".join(neden)[:300], sep="\t")
print(f"OZET\t{n} npz tarandi, {dizi} dizi, {dize} dize turunde; bulgulu ya da acilamayan {cikan}")
PY
    then echo "DUR: npz taramasi calismadi (adeb_eval konteyneri acik mi?)"; exit 7; fi
    grep -q '^OZET' "$NPZ_RAPOR" || { echo "DUR: npz taramasi tamamlanmadi"; exit 7; }
    grep '^OZET' "$NPZ_RAPOR" | cut -f2 | sed 's/^/  /'
    while IFS=$'\t' read -r _ f neden; do
        echo "  - CIKARILDI $f: $neden"; rm -f "$OUT/$f"
    done < <(grep '^CIKAR' "$NPZ_RAPOR" || true)
    find "$OUT" -type f -size +50M ! -path "$OUT/.git/*" | while IFS= read -r f; do
        echo "  - CIKARILDI (50 MB ustu): $f"; rm -f "$f"
    done
    echo "  5 MB ustu dosya: $(find "$OUT" -type f -size +5M ! -path "$OUT/.git/*" | wc -l)"
    find "$OUT" -type f -size +5M ! -path "$OUT/.git/*" -printf '    %s %p\n'
    echo "== ikinci ekin dondurulmus dosyalari =="
    if ! ( cd "$OUT" && printf '%s\n' "$EK2_OZET" | sha256sum -c --quiet ); then echo "DUR: §16 ozetleri tutmuyor"; exit 6; fi
    echo "  §16 tablosu: $(printf '%s\n' "$EK2_OZET" | wc -l) dosyanin ozeti surumde tutuyor"
    if git show "a65507f:$EK2" | cmp - "$OUT/$EK2"; then echo "  kayit metni a65507f kaydindakiyle bayt bayt ayni"
    else echo "DUR: kayit metni a65507f kaydindan farkli"; exit 6; fi
fi

if [ "$EKSIK" -gt 0 ]; then
    echo
    echo "EKSIK DOSYA: $EKSIK (yukarida '! YOK' satirlari)."
    if [ "$KURU" = 0 ]; then
        echo "Zorunlu dosyalar eksikken depo commit edilmez; $OUT yarim kaldi."
        exit 1
    fi
fi

NPZ_NOTU="The per-sample \`.npz\` records of the main registration and of the first addendum (\`results/q1/konsey_*\`), and those of the analyses that precede them, are in this repository."
if [ "$NPZ" = 1 ]; then
    NPZ_NOTU="$NPZ_NOTU So are those of the second addendum (\`results/q1/curutme_2026-11-08/\`)."
    NPZ_YOK=""
else
    NPZ_NOTU="$NPZ_NOTU Those of the second addendum ($C2_NPZ_ADET files, about $C2_NPZ_MB MB) are not; they are available from the authors on request. Its analysis outputs and aggregated transfer matrices are included."
    NPZ_YOK="- The per-sample \`.npz\` records of the second addendum; available from the authors on request."
fi

if [ "$KURU" = 1 ]; then
    echo
    echo "== yazilacak ust dosyalar =="
    echo "  README.md (baslik: $BASLIK)"
    echo "  CITATION.cff (ayni baslik, ozet)"
    echo "  LICENSE (MIT), .gitignore"
    echo "  REGISTRATION_SHA256SUMS.txt (${#ONKAYIT_LISTESI[@]} dosyanin tam dosya SHA-256 ozeti)"
    echo
    echo "KURU KOSU OZETI"
    echo "  kaynak revizyon : $SHA"
    echo "  kopyalanacak oge: $ADET (dizinler tek oge sayilir)"
    echo "  tahmini boyut   : $(numfmt --to=iec "$TOPLAM" 2>/dev/null || echo "$TOPLAM bayt")"
    echo "  eksik           : $EKSIK"
    echo "  npz             : ilk iki asama dahil; ikinci ek $([ "$NPZ" = 1 ] && echo dahil || echo 'haric (--with-npz ile eklenir)')"
    echo "Gercek kosu: bash scripts/acik_depo_kur.sh$([ "$NPZ" = 1 ] && echo ' --with-npz')"
    exit 0
fi

echo "== REGISTRATION_SHA256SUMS.txt =="
{
    echo "# Full-file SHA-256 digests of the registration documents, the deviation logs,"
    echo "# the cell tables, the verdict table, the frozen analysis script, the addendum"
    echo "# scripts, the council-round outputs, the exploratory outputs of 7 November 2026"
    echo "# and the outputs of the second addendum, computed when this release was built"
    echo "# (source revision $SHA)."
    echo "# The registration texts define their own frozen-body digest (the document up to"
    echo "# its freeze appendix); those digests are recorded inside the documents and in"
    echo "# results/C1_REFERANS_FOYU.md, sections M9.8 and M10.6. The full-file digest of the"
    echo "# second addendum is recorded in raporlar/konsey_2026-10-29/DONDURMA_2026-11-08.txt."
    # taramada surumden cikarilan dosya listeye girmez
    ( cd "$OUT" && for f in "${ONKAYIT_LISTESI[@]}"; do if [ -f "$f" ]; then sha256sum "$f"; fi; done )
} > "$OUT/REGISTRATION_SHA256SUMS.txt"
grep -c -v '^#' "$OUT/REGISTRATION_SHA256SUMS.txt" | sed 's/^/  ozet satiri: /'

echo "== README / LICENSE / CITATION =="
cat > "$OUT/README.md" <<EOF
# cnn-vit-robustness-protocols

Code, evaluation records, pre-registration documents and verification scripts for

> C. Sahin and O. Yildirim, "$BASLIK", submitted to IEEE Access, 2026.

## Summary

Adversarially trained vision transformers (ViTs) look like weak transfer
sources against CNNs, but
two models cannot split this asymmetry between source and target. The paper
factors transfer rates into target vulnerability, symmetric similarity and
directional residual, averaged over seven robust ResNet-family CNNs (the
panel), and tests registered predictions with two or three runs per cell
(brackets: 90% intervals over runs, given images and panel). Unless noted,
results concern target-correct log rates, this panel and CIFAR-10 at
eps = 8/255.

Of ViT-Tiny's source gap to ResNet-18, 0.936 [0.925, 0.948] is symmetric, and
the ViT's directional term (+0.012) is equivalent to zero within +/-0.10. In an
architecture-by-initialization design, the scratch-trained ViT is less similar
to the panel than the ResNet (-0.364 [-0.415, -0.314]), but it is also less
accurate and more vulnerable. Across the 224-pixel models, the residual
ViT-ResNet difference after a common vulnerability fit is -0.021. By the
registered rule, the dissimilarity is largely explained by robustness level.
ImageNet-1k initialization raises the ViT's similarity more (+0.260);
larger pre-training did not extend this. Averaged over initialization,
architecture leaves
the directional term within +/-0.10 (+0.003). Under each source's best attack,
0.960 of the gap remains.

On CIFAR-100 (own panel), the symmetric share (0.840) replicates, but
directional equivalence is refuted (+0.143). The directional term exceeds the
margin under both-correct conditioning and at eps = 16/255 (exploratory), and
is strongly negative in logits. On an ImageNetV2 panel (eps = 4/255),
transformers in two same-recipe pairs are descriptively less similar to CNNs
(-0.142), and on three datasets input-gradient cosine tracks similarity
(Spearman 0.893 to 0.944 net of model effects).

All numbers are taken from \`results/C1_REFERANS_FOYU.md\`, which
\`scripts/build_reference_sheet.py\` generates from the records.

## Pre-registration

| Path | Content |
|---|---|
| \`raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md\` | Main registration (panel tests, two-by-two design, attack side, masking), frozen on 29 October 2026 before any of the new runs |
| \`raporlar/konsey_2026-10-29/ON_KAYIT_EK_B8_B10_2026-10-30.md\` | First addendum (CIFAR-100, ImageNetV2, gradient alignment), frozen on 30 October 2026 before any of its matrices was computed |
| \`raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md\` | Second addendum (blocks A, B, C1, C2, D, G, B1-09, B1-18), frozen on 8 November 2026 (commit a65507f) before any of its full runs. Its section 1 lists what had already been seen, including trial values for blocks A and G; its section 16 lists the digests of 21 files, all of which are in this repository |
| \`raporlar/konsey_2026-10-29/DONDURMA_2026-11-08.txt\` | Freeze record of the second addendum (digest and commit) |
| \`raporlar/konsey_2026-10-29/ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md\` | Deviation record of the second addendum (S1 to S3, and the repeat of block B on a second machine) |
| \`results/q1_research/ONKAYIT_SAPMALAR.md\` | Deviation log of the main registration and the first addendum, including the pre-run digests of the addendum scripts and the entry of 3 December 2026 written before the repeat of block B |
| \`raporlar/curutme_2026-11-08/01_karar_tablosu.md\`, \`.json\` | Verdict table of the second addendum: every estimate with its interval, source file, key path and verdict under the registered rule. The manuscript line numbers it quotes refer to an earlier draft |
| \`raporlar/konsey_2026-10-29/hucre_tablosu*.json\` | Cell tables (which checkpoint fills which design cell) whose digests the analysis outputs record |
| \`experiments/q1_konsey_ayrisim.py\` | The frozen analysis script |
| \`experiments/q1_ek_ayrisim.py\`, \`experiments/q1_ek_gradyan_kosinus.py\`, \`experiments/q1_ek_transfer_matrix.py\` | Scripts of the first addendum, digests recorded before their first run |
| \`experiments/q1_curutme_transfer_matrix.py\`, \`experiments/q1_curutme_cka.py\`, \`experiments/q1_curutme_cozumleme.py\`, \`scripts/curutme_*.py\`, \`scripts/curutme_zincir.sh\` | Scripts of the second addendum, frozen with it |
| \`experiments/q1_curutme_bagimsiz_hesap.py\`, \`experiments/q1_curutme_kesif_ek.py\` | Independent recomputation of the second addendum's estimates, and its exploratory readings; both written after the results |
| \`experiments/q1_ek_masa.py\`, \`arsiv/b2_yardimci/_curutme_*.py\`, \`experiments/q1_kesif_uc_terimli_ayrisim.py\` | Exploratory and sensitivity analyses computed after the results of the first two stages |
| \`arsiv/b2_yardimci/_m12_ek_masa.py\`, \`arsiv/b2_yardimci/_m13_*.py\` | Scripts that collected the post-hoc summary, the training recipe, the registry of rules and the timeline read by the reference sheet |
| \`REGISTRATION_SHA256SUMS.txt\` | Full-file digests at release time |

The registration documents are written in Turkish. In the development
repository they were committed at freezing (main registration: commit
e32f2ce, 29 October 2026; first addendum: commit 7325419, 30 October 2026;
second addendum: commit a65507f, 8 November 2026).

## Results of the second addendum

The verdicts follow the rules written in the addendum. Brackets are 90%
bootstrap intervals over test images, which do not carry variation between
training runs, unless stated otherwise. Against a panel of three XCiT
transformers (A), the directional term of the ImageNet-initialized ViT is
equivalent to zero (+0.026 [-0.004, 0.056]), but its similarity contrast to the
ResNet is negative (-0.034 [-0.048, -0.019]), so the expected mirror symmetry
did not hold. The block that was meant to separate architecture from accuracy
(B) gives no verdict: both matching conditions failed, and the adversarial
stage of its two runs was cut by the time limit, one of them after its second
epoch. Its estimate (-0.323 [-0.337, -0.308]) is descriptive only. A repeat on a
second machine on 3 December 2026 stopped at the clean stage, where validation
accuracies of 83.05% and 81.55% stayed below the 88.00% threshold, and it
produced no estimate. Larger pre-training had no effect of the registered size
on the ViT (C1: +0.014 in similarity, -0.011 in the directional term), and the
reading that the initialization effect is specific to the ViT was not supported
at that scale (C2: interaction -0.024 [-0.039, -0.007]). No new model was
flagged for gradient masking (D: largest PGD-10 minus AutoAttack difference 6.60
points, threshold 10). After a common fit on vulnerability (G), the ViT-ResNet
difference in similarity is -0.021 [-0.035, -0.011], inside the region
registered against the hypothesis; the dissimilarity is therefore read as
largely explained by robustness level, although the interval excludes zero and
vulnerability and family overlap in this set of models. The two-by-two contrasts
stayed in their registered regions at eps = 4/255 and 16/255, under PGD-50 (B1-09)
and at the last checkpoint (B1-18). In an exploratory reading outside the rules,
the directional term of the scratch-trained ViT rises to +0.150 [0.146, 0.154]
(interval over three runs) at eps = 16/255, beyond the +/-0.10 margin. Blocks A, B,
C1, D and G and the interaction of C2 carry a recorded deviation; the verdict
table states its effect on each verdict.

The residual difference of block G is stored in
\`results/q1/curutme_2026-11-08/cozumleme_G.json\` under
\`sonuc.tum_modeller.blok_sonucu.artik_fark_V_eksi_R\`. The point estimate can be
recomputed from the same file: fit \`sigma\` on \`omega\` over the 15 models listed
under \`sonuc.tum_modeller.hucreler.<cell>.model\` for the cells V-scr, V-scr+,
V-IN, V-IN21k, R224-scr, R224-IN and R224-SWSL, and subtract the mean residual
of the R cells from that of the V cells. Its interval needs the per-sample
records.

## Layout

| Path | Content |
|---|---|
| \`results/c1_*\` | CIFAR-10 campaign: per-sample clean/robust flags for every test image, model and seed; transfer, gradient, attention and depth-profile records; aggregated summaries |
| \`results/q1/konsey_*\` | Council round (main registration and first addendum): panel decomposition (\`konsey_ayrisim_b2.json\`), two-by-two design (\`b4\`), attack side (\`b5\`), masking (\`konsey_b6_maskeleme.json\`), CIFAR-100 (\`konsey_b9_c100/\`), ImageNetV2 (\`konsey_b8_imagenetv2/\`), gradient alignment (\`konsey_b10_gradyan/\`), post-hoc analyses (\`konsey_ek_masa/\`). The per-sample records are in \`konsey_b2_panel/\`, \`konsey_b4_matris/\`, \`konsey_b5_saldiri/\`, \`konsey_b6_aa/\` and the \`matris/\` subdirectories |
| \`results/q1/curutme_2026-11-08/\` | Second addendum: analysis outputs per block (\`cozumleme_*.json\`, \`B109_*\`, \`B118_*\`, \`D_*\`, \`G/\`), transfer matrices in aggregated form, chain status, the repeat on the second machine (\`ofis_B/\`) and the test runs made before freezing (\`_duman/\`, not results) |
| \`results/q1/curutme_2026-11-07/\` | Exploratory protocol, scale and inference analyses of 7 November 2026, and the later three-term split (\`uc_terimli_ayrisim.json\`) |
| \`results/q1/\` (other) | CIFAR-100 and SVHN replications of the protocol comparison, the L2 check, the checkpoint-selection ablation, pool fits and the machine-read Mahmood et al. (2021) tables |
| \`results/C1_REFERANS_FOYU.md\` | Generated reference sheet. Every number in the paper is taken from this file. Sections M14 to M17 hold the second addendum, the exploratory analyses, the repeat of block B and the three-term split |
| \`logs/\` | The chain log of the council round, and the logs cited in the deviation record of the second addendum that are small and free of machine paths |
| \`src/analysis/protokoller.py\` | The single definition of the four conditioning protocols |
| \`scripts/build_reference_sheet.py\` | Regenerates the reference sheet from the records |
| \`experiments/\` | Evaluation and analysis drivers (matrix computation needs the checkpoints) |
| \`src/\`, \`cli/\`, \`configs/\` | Training, attack and evaluation code |
| \`paper/figures_v3/\` | Data (\`veri/\`), provenance files (\`*.kanit.json\`) and scripts of the current figures |
| \`data/val_split_indices*.json\` | The fixed validation split (seed 777), excluded from every training stage |

$NPZ_NOTU

The scripts in \`paper/figures_v3/\` do not run on their own: they call a
drawing engine, a layout and checking tool that the authors use locally and
that is not part of this repository, and one helper module that holds a local
path is left out. The provenance files document the figures without it. For
every number drawn in a figure they give the source file, the key path and the
digest of the source.

Seeds: ResNet-18 runs 1001, 1002, 1003; ViT-Tiny runs 2001, 2002, 2003;
validation split 777; AutoAttack and analysis sampling 42. The seeds of the
other cells are in the cell tables.

The reference sheet and some record keys are labelled in Turkish. Key terms:
\`temiz\` clean, \`gurbuz\` robust, \`ham\` raw (unconditioned), \`hedef dogru\`
target-correct, \`her ikisi dogru\` both-correct, \`basarili kaynak\`
successful-source, \`kosum\` training run, \`cift\` run pair, \`tohum\` seed,
\`yayilim\` spread, \`ozdeslik\` identity, \`secim\` checkpoint selection,
\`on kayit\` pre-registration, \`ek\` addendum, \`sapma\` deviation,
\`hucre tablosu\` cell table, \`dondurulmus\` frozen, \`sarmalayici\` wrapper,
\`curutme\` refutation (the name of the second addendum's round), \`hukum\`
verdict, \`artik\` residual, \`kesifsel\` exploratory, \`betimsel\` descriptive,
\`kirpilmis\` truncated, \`ofis\` the second machine.

## Reproduce the numbers

\`\`\`bash
pip install -r requirements.txt    # numpy, scipy, pandas and matplotlib suffice for the analysis
sha256sum -c <(grep -v '^#' REGISTRATION_SHA256SUMS.txt)
# panel decomposition from the per-sample records with the frozen script (CPU, seconds)
python experiments/q1_konsey_ayrisim.py --mod b2 --matris-dizini results/q1/konsey_b2_panel \\
    --hucre-tablosu raporlar/konsey_2026-10-29/hucre_tablosu.json --cikti /tmp/b2.json
# reference sheet from the records and stored outputs; overwrites the file in place
python scripts/build_reference_sheet.py
git diff --stat results/C1_REFERANS_FOYU.md
\`\`\`

What was checked on a copy of this release (Python 3.12, numpy 1.26.4, scipy
1.14.1, CPU only):

- Main registration and first addendum: the frozen script, run on the per-sample
  records, reproduces the stored outputs of the CIFAR-10 panel (\`b2\`), the
  two-by-two design (\`b4\`), the attack side (\`b5\`), CIFAR-100 (\`b9\`) and
  ImageNetV2 (\`b8\`) exactly, apart from the time stamp. The calls for the
  other blocks take the matrix directories and the cell table named in the
  \`meta\` field of each output.
- Reference sheet: 124 of its 130 sections are rebuilt identically. Six are not.
  M8.5 (in part), M8.13, M8.14 and M13.1 read training logs or internal planning
  notes that are not in this repository; the rebuilt sheet says "ARTEFAKT YOK"
  (artefact missing) there. M13.2 and M13.3 are rebuilt with the same values;
  only their notes on whether cited lines of the sheet have moved differ. The
  sheet shipped here is the complete one, so restore it with \`git checkout\` after a trial.
- Exploratory analyses of 7 November 2026 and the three-term split: the scripts
  \`arsiv/b2_yardimci/_curutme_*.py\` and
  \`experiments/q1_kesif_uc_terimli_ayrisim.py\` reproduce the six files in
  \`results/q1/curutme_2026-11-07/\` exactly, apart from the time stamp.
- Second addendum: sections M14 and M16 are rebuilt from the stored analysis
  outputs. Those outputs cannot be recomputed from this repository, because their
  per-sample records are not in it; the exception is the point estimate of block
  G described above.

\`scripts/verify_manuscript_numbers.py\` and \`scripts/check_manuscript_claims.py\`
check the numbers and claims in the manuscript against these records. They
expect the manuscript sources under \`paper/manuscript/\`, which are not part of
this repository; they are included so that the checks can be rerun once the
paper is published.

## Not included

- Trained checkpoints; available from the authors on request. Checkpoints
  initialized from the semi-weakly supervised (SWSL) ResNet-18 weights are not
  distributed, because those weights carry a non-commercial license.
- The archived adversarial examples used by the calibration runs, the council
  round and the second addendum; available from the authors on request.
$NPZ_YOK
- The text layer of Mahmood et al. (2021), from which
  \`experiments/q1_mahmood2021_tablolar.py\` reads the tables. The extracted
  tables are included; \`scripts/dis_veri_mahmood.py\` regenerates the text from
  the public PDF.
- Logs with machine paths, the larger training logs, and the launcher script of
  the first addendum (\`scripts/ek_zincir_komutlari.sh\`), which holds a local path.

## Release history

- 7 November 2026, first release: main registration, first addendum, their
  deviation log and outputs, the CIFAR-10 campaign records and the analysis code.
- $(LC_ALL=C date '+%-d %B %Y'), second release: the second addendum with its freeze record,
  deviation record, cell tables, scripts, verdict table and analysis outputs;
  the repeat of block B on a second machine (3 December 2026); the exploratory
  analyses of 7 November 2026 and the three-term split; the per-sample records of
  the main registration and the first addendum; the current reference sheet with
  its generator and small inputs; data and provenance files of the current figures.
  The text layer of Mahmood et al. (2021) was removed.

## License

Code is released under the MIT License (see \`LICENSE\`). The evaluation
records and the generated reference sheet are released under CC BY 4.0.

## Citation

See \`CITATION.cff\`.
EOF

cat > "$OUT/LICENSE" <<'EOF'
MIT License

Copyright (c) 2026 Cagri Sahin, Ozal Yildirim

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF

cat > "$OUT/CITATION.cff" <<EOF
cff-version: 1.2.0
message: "If you use this code or these records, please cite the paper below."
title: "cnn-vit-robustness-protocols"
abstract: "Code, per-sample evaluation records, pre-registration documents and verification scripts for the paper '$BASLIK'. The paper factors log target-correct transfer rates between adversarially trained models into target vulnerability, symmetric similarity and a directional residual against a fixed panel of seven robust CNNs, and tests registered predictions in an architecture-by-initialization design on CIFAR-10. A first addendum covers CIFAR-100, ImageNetV2 and gradient alignment; a second addendum covers a transformer panel, a stronger clean recipe, larger pre-training, similarity adjusted for vulnerability, other attack budgets and the last checkpoint."
authors:
  - family-names: Sahin
    given-names: Cagri
    affiliation: "Mus Alparslan University"
  - family-names: Yildirim
    given-names: Ozal
    affiliation: "Firat University"
year: 2026
repository-code: "https://github.com/cagrisahin58/$AD"
license: MIT
preferred-citation:
  type: unpublished
  title: "$BASLIK"
  authors:
    - family-names: Sahin
      given-names: Cagri
    - family-names: Yildirim
      given-names: Ozal
  year: 2026
  notes: "Submitted to IEEE Access."
EOF

cat > "$OUT/.gitignore" <<'EOF'
__pycache__/
*.pyc
.DS_Store
paper/figures/final/*.png
paper/figures/final/*.pdf
EOF

echo "== kalan mutlak yol / makine yolu =="
grep -rn -E '/home/firat|/workspace|adeb_sci_1' "$OUT" --include='*.py' --include='*.sh' --include='*.yaml' \
    | cut -c1-160 | head -20 || true

echo "== git (YEREL; push YOK) =="
if [ -d "$OUT/.git" ]; then
    # Yazar kimligi ilk surumdekiyle ayni; yeni kimlik uydurulmaz.
    GN=$(git -C "$OUT" log -1 --format=%an); GE=$(git -C "$OUT" log -1 --format=%ae)
    git -C "$OUT" add -A
    git -C "$OUT" -c user.name="$GN" -c user.email="$GE" -c commit.gpgsign=false commit -q \
        -m "Second release: second pre-registration addendum, its deviation records, verdict table and outputs" \
        -m "Adds the second addendum (registration text, deviation records, cell tables, scripts, verdict table and analysis outputs; frozen in the private working repository at commit a65507f, 8 November 2026), the repeat of block B on a second machine (3 December 2026), the exploratory analyses of 7 November 2026 and the three-term split, the current reference sheet with its generator and small inputs, the per-sample .npz records of the main registration and the first addendum, and the data and provenance files of the current figures. README, CITATION.cff and REGISTRATION_SHA256SUMS.txt are updated. Per-sample .npz records of the second addendum $([ "$NPZ" = 1 ] && echo 'are included' || echo 'are available on request')." \
        -m "Snapshot of the private working repository at revision $SHA."
    echo "  $ONCEKI..$(git -C "$OUT" rev-parse --short HEAD): $(git -C "$OUT" diff --shortstat "$ONCEKI" HEAD)"
    for t in A M D R; do
        printf '  %s: %s dosya\n' "$t" "$(git -C "$OUT" diff --name-only --diff-filter=$t "$ONCEKI" HEAD | wc -l)"
    done
    git -C "$OUT" diff --name-only --diff-filter=D "$ONCEKI" HEAD | sed 's/^/  silinen: /'
else
    GN=$(git config user.name); GE=$(git config user.email)
    git -C "$OUT" init -q -b main
    git -C "$OUT" config user.name "$GN"; git -C "$OUT" config user.email "$GE"
    git -C "$OUT" add -A
    git -C "$OUT" -c commit.gpgsign=false commit -q \
        -m "Initial release: analysis pipeline, per-sample records, pre-registration documents and verification scripts" \
        -m "Accompanies the manuscript '$BASLIK' (IEEE Access submission). Snapshot of the private working repository at revision $SHA; the registration documents were committed there at freezing (e32f2ce, 7325419, a65507f)."
fi
git -C "$OUT" log --format='%h %an <%ae> %s' -1
git -C "$OUT" log --format=%B -1 | grep -c 'Co-Authored' || true

BOYUT=$(du -sh --exclude=.git "$OUT" | cut -f1)
DOSYA=$(find "$OUT" -type f -not -path '*/.git/*' | wc -l)
echo
echo "DEPO  : $OUT"
echo "BOYUT : $BOYUT"
echo "DOSYA : $DOSYA"
echo
echo "BU BETIK PUSH ETMEZ. Kullanici onayindan sonra (zorla push GEREKMEZ, gecmis korunur):"
echo "  git -C $KOK/$OUT push origin main"
echo "  curl -s -o /dev/null -w '%{http_code}\n' https://github.com/cagrisahin58/$AD   # 200 beklenir"
echo "Ilk kurulumsa once: GitHub'da bos depo ac, sonra git remote add origin https://github.com/cagrisahin58/$AD.git"
