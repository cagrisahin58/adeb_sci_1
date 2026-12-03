"""Yer denetimi: ofis makinesinde uretilen panel<->panel hucreleri ile B4 (ana makine) hucrelerinin karsilastirmasi.

Olcut (ONKAYIT_SAPMALAR.md, 03.12.2026, sonuc gorulmeden yazildi): hedef-dogru transfer orani
T = mean(target_adv_wrong | target_clean_correct), hucre basina |fark| <= 1.0 puan ve 49 hucre
ortalamasinda <= 0.3 puan -> GECER.
Kullanim: python yer_denetimi.py <yeni_dizin> <b4_dizin> <cikti_json>
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

PANEL = ["Wong2020Fast", "Engstrom2019Robustness", "Carmon2019Unlabeled", "Gowal2020Uncovering_28_10_extra",
         "Sehwag2021Proxy_R18", "Addepalli2022Efficient_RN18", "Rade2021Helper_R18_ddpm"]
yeni, eski, cikti = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])

satirlar = []
for s, t in itertools.product(PANEL, PANEL):
    f = f"per_sample_{s}_to_{t}.npz"
    a, b = np.load(yeni / f), np.load(eski / f)
    T = lambda d: 100.0 * d["target_adv_wrong"][d["target_clean_correct"]].mean()
    ham = lambda d: 100.0 * d["target_adv_wrong"].mean()
    satirlar.append({
        "kaynak": s, "hedef": t,
        "T_ofis": float(T(a)), "T_ana": float(T(b)), "fark_puan": float(T(a) - T(b)),
        "ham_fark_puan": float(ham(a) - ham(b)),
        "uyum_target_adv_wrong": float((a["target_adv_wrong"] == b["target_adv_wrong"]).mean()),
        "uyum_target_clean_correct": float((a["target_clean_correct"] == b["target_clean_correct"]).mean()),
        "uyum_source_adv_wrong": float((a["source_adv_wrong"] == b["source_adv_wrong"]).mean()),
    })
mutlak = np.abs([r["fark_puan"] for r in satirlar])
ozet = {
    "olcut": "hucre basina |fark| <= 1.0 puan VE ortalama |fark| <= 0.3 puan",
    "n_hucre": len(satirlar),
    "en_buyuk_mutlak_fark_puan": float(mutlak.max()),
    "ortalama_mutlak_fark_puan": float(mutlak.mean()),
    "en_dusuk_ornek_uyumu": float(min(r["uyum_target_adv_wrong"] for r in satirlar)),
    "ortalama_ornek_uyumu": float(np.mean([r["uyum_target_adv_wrong"] for r in satirlar])),
}
ozet["sonuc"] = "GECER" if (ozet["en_buyuk_mutlak_fark_puan"] <= 1.0 and ozet["ortalama_mutlak_fark_puan"] <= 0.3) else "GECMEZ"
cikti.parent.mkdir(parents=True, exist_ok=True)
cikti.write_text(json.dumps({"ozet": ozet, "hucreler": satirlar}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ozet, ensure_ascii=False, indent=1))
for r in sorted(satirlar, key=lambda r: -abs(r["fark_puan"]))[:5]:
    print(f'{r["kaynak"]} -> {r["hedef"]}: ofis {r["T_ofis"]:.2f} ana {r["T_ana"]:.2f} fark {r["fark_puan"]:+.2f} uyum {r["uyum_target_adv_wrong"]:.4f}')
