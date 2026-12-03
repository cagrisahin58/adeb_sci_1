#!/bin/bash
# =============================================================================
# Ofis makinesi (RTX 5060 Ti, yerel Windows, Git Bash): curutme B blogunun bagimsiz tekrari.
# Sapma kaydi: results/q1_research/ONKAYIT_SAPMALAR.md, "03.12.2026, ... B blogunun ofis
# makinesinde bagimsiz yeniden kosusu (K8, sapma)". Tarif scripts/curutme_zincir.sh B blogu ve
# at_cmd ile ayni; farklar: takma adlar V_scrp_ofis_s*, dizinler *_ofis, duvar saati siniri yok.
# Idempotent: tamamlanan adim isaret dosyasina bakarak atlanir. Devam: ayni komut.
#   bash scripts/ofis_b_tekrar.sh            (depo kokunden)
# =============================================================================
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
PY="${PY:-../.venv/Scripts/python.exe}"
export PYTHONUTF8=1
VAL=data/val_split_indices.json
MODELD=models/q1/curutme_ofis
OUT=results/q1/curutme_2026-11-08/ofis_B
LOGD=logs/curutme_2026-11-08/ofis_B
DEN="$PY scripts/curutme_denetim.py"
B_TEMIZ_BAYRAK="--trivial-augment --random-erasing 0.25 --mixup 0.8 --cutmix 1.0 --label-smoothing 0.1 --lr-warmup 10"
ESIK=88.0   # ek on kayit §6: C1 V-scr temiz dogrulama ortalamasi 83,00 + 5 (C1 loglari bu makinede yok)
PANEL="--rb-model Wong2020Fast --rb-model Engstrom2019Robustness --rb-model Carmon2019Unlabeled --rb-model Gowal2020Uncovering_28_10_extra --rb-model Sehwag2021Proxy_R18 --rb-model Addepalli2022Efficient_RN18 --rb-model Rade2021Helper_R18_ddpm"
mkdir -p "$MODELD" "$OUT" "$LOGD"
LOG="$LOGD/ofis_b.log"
say() { echo "[$(date -u +%FT%TZ)] $*" | tee -a "$LOG"; }
dur() { say "DUR: $*"; exit 1; }
gpu_kullanim() { nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1 | tr -dc '0-9'; }

say "=== ofis B tekrari basliyor (git $(git rev-parse --short HEAD), $($PY -c 'import torch,timm;print(torch.__version__, timm.__version__)')) ==="
[ -f "$OUT/B_esik.json" ] || echo "{\"esik\": $ESIK, \"kaynak\": \"ON_KAYIT_EK_CURUTME_2026-11-08.md §6 (C1 ortalama 83,00 + 5)\"}" > "$OUT/B_esik.json"

# --- 1. pilot (bos GPU'da) -> E_temiz ---------------------------------------------------
if [ ! -f "$OUT/B_pilot.json" ]; then
    u=$(gpu_kullanim); [ -n "$u" ] && [ "$u" -ge 10 ] && dur "pilot icin GPU bos degil (kullanim %$u)"
    nvidia-smi >> "$LOGD/B_pilot_nvidia_smi.txt"
    rm -rf "$MODELD/_pilot_B_s2401"; rm -f "$LOGD/B_pilot.log"
    t0=$(date +%s)
    say "BASLA pilot"
    $PY -m cli.main train clean -m vit_tiny --optimizer adamw --lr-schedule cosine -e 200 --stop-epoch 2 \
        --lr 0.001 -b 128 --seed 2401 --val-indices $VAL $B_TEMIZ_BAYRAK -o "$MODELD/_pilot_B_s2401" \
        > "$LOGD/B_pilot.log" 2>&1 || dur "pilot basarisiz ($LOGD/B_pilot.log)"
    ps_=$(( $(date +%s) - t0 ))
    $DEN epok --log "$LOGD/B_pilot.log" --pilot-epok 2 --pilot-s "$ps_" > "$OUT/B_pilot_ham.json" || dur "E_temiz hesaplanamadi"
    $PY -c "import json,sys; d=json.load(open(sys.argv[1])); d['gpu_paylasimli']=False; d['gpu_kullanim_pilot_oncesi']=sys.argv[2]; d['yer']='ofis RTX 5060 Ti'; json.dump(d,open(sys.argv[3],'w'),ensure_ascii=False)" \
        "$OUT/B_pilot_ham.json" "${u:-}" "$OUT/B_pilot.json"
    say "BITTI pilot (${ps_} s)"
fi
E_TEMIZ=$($PY -c "import json; print(json.load(open('$OUT/B_pilot.json'))['E_temiz'])")
say "E_temiz = $E_TEMIZ"

# --- 2. tohumlar: temiz -> manipulasyon denetimi -> AT ------------------------------------
for s in 2401 2402; do
    t=V_scrp_ofis_s$s
    cdir="$MODELD/$t/vit_tiny/clean"; adir="$MODELD/$t/vit_tiny/adv/adversarial_training"
    if [ -f "$adir/TRAINING_COMPLETE" ] || [ -f "$MODELD/$t/MANIP_KALDI" ]; then say "ATLA $t"; continue; fi
    if [ ! -f "$cdir/TRAINING_COMPLETE" ]; then
        say "BASLA $t temiz (E_temiz $E_TEMIZ)"; nvidia-smi >> "$LOGD/${t}_nvidia_smi.txt"
        $PY -m cli.main train clean -m vit_tiny --optimizer adamw --lr-schedule cosine -e "$E_TEMIZ" --lr 0.001 -b 128 \
            --seed $s --val-indices $VAL $B_TEMIZ_BAYRAK -o "$MODELD/$t" --resume >> "$LOGD/${t}_temiz.log" 2>&1 \
            || dur "$t temiz basarisiz"
        [ -f "$cdir/TRAINING_COMPLETE" ] || dur "$t temiz TRAINING_COMPLETE yok"
        say "BITTI $t temiz"
    fi
    if [ ! -f "$OUT/${t}_manip.json" ] || ! grep -q GECTI "$OUT/${t}_manip.json"; then
        $DEN manip --temiz-dir "$cdir" --esik "$ESIK" | tee "$OUT/${t}_manip.json"; rc=${PIPESTATUS[0]}
        if [ "$rc" -eq 3 ]; then touch "$MODELD/$t/MANIP_KALDI"; say "MANIP KALDI $t: AT baslamaz (on kayit)"; continue; fi
        [ "$rc" -eq 0 ] || dur "$t manipulasyon denetimi hesaplanamadi (rc=$rc)"
    fi
    say "BASLA $t AT (B3 tarifi, sinirsiz)"; nvidia-smi >> "$LOGD/${t}_nvidia_smi.txt"
    $PY -m cli.main train adversarial -m vit_tiny -d adversarial_training -p "$cdir/best.pth" --optimizer adamw \
        -e 100 --stop-epoch 80 --lr 0.001 -b 64 --patience 20 --val-indices $VAL --save-every 10 --seed $s \
        -o "$MODELD/$t" --resume >> "$LOGD/${t}_at.log" 2>&1 || dur "$t AT basarisiz"
    [ -f "$adir/TRAINING_COMPLETE" ] || dur "$t AT TRAINING_COMPLETE yok"
    say "BITTI $t AT"
done

# --- 3. matris: yeni hucreler x birincil panel (dondurulmus c1_c3, B4 bayraklari) --------
if [ ! -f "$OUT/matris/transfer_matrix.json" ]; then
    MOD=""
    for s in 2401 2402; do
        t=V_scrp_ofis_s$s; p="$MODELD/$t/vit_tiny/adv/adversarial_training/best.pth"
        [ -f "$p" ] && MOD="$MOD --model $t:vit_tiny:$p"
    done
    [ -n "$MOD" ] || dur "matris icin model yok"
    say "BASLA matris"
    $PY experiments/c1_c3_transfer_matrix.py --dataset cifar10 --n-samples 10000 --seed 42 $MOD $PANEL \
        --out-dir "$OUT/matris" >> "$LOGD/matris.log" 2>&1 || dur "matris basarisiz"
    say "BITTI matris"
fi

# --- 4. cozumleme: B4 hucreleri + yeni hucreler ------------------------------------------
$PY experiments/q1_curutme_cozumleme.py --blok B --matris-dizini results/q1/konsey_b4_matris \
    --matris-dizini "$OUT/matris" --hucre-tablosu raporlar/konsey_2026-10-29/hucre_tablosu_curutme_ofis.json \
    --cikti "$OUT/cozumleme_B_ofis.json" >> "$LOGD/cozumleme.log" 2>&1 || dur "cozumleme basarisiz"
say "=== ofis B tekrari bitti: $OUT/cozumleme_B_ofis.json ==="
