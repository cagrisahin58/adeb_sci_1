# -*- coding: utf-8 -*-
"""Curutme zinciri kestirimlerinin bagimsiz yeniden hesabi (24.12.2026; denetim, sonuc degildir).

Dondurulmus islevler KULLANILMAZ: aktarim oranlari per_sample_*.npz kayitlarindan dogrudan okunur ve tam orneklem
(bolunmus yari olmadan) log formulu uygulanir. Kayitli deger dondurulmus bolunmus yari kestiricisinden geldigi icin
kucuk fark beklenir. Yalniz CPU. Kosum (depo kokunden):
  CUDA_VISIBLE_DEVICES= python -B experiments/q1_curutme_bagimsiz_hesap.py
Cikti: results/q1/curutme_2026-11-08/bagimsiz_hesap.json
"""
import glob
import io
import json
import os
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
os.chdir(KOK)
K = "results/q1/curutme_2026-11-08/"
HT = json.loads(Path("raporlar/konsey_2026-10-29/hucre_tablosu_curutme.json").read_text(encoding="utf-8"))["modeller"]
CNN = [a for a, v in HT.items() if v.get("birincil_panel")]
XC = [a for a, v in HT.items() if v.get("ayna_panel")]
SATIR = []


def yukle(d):
    P = {}
    for f in glob.glob(K + d + "/per_sample_*.npz"):
        a, b = os.path.basename(f)[len("per_sample_"):-4].split("_to_")
        z = np.load(f)
        tc = z["target_clean_correct"]
        P[a, b] = (z["target_adv_wrong"] & tc).sum() / tc.sum()
        P["tc", b] = 100 * tc.mean()
    return P


def sr(P, m, panel):
    s, r = [], []
    for c in panel:
        if c != m:
            a, b = np.log(P[m, c] / P[c, c]), np.log(P[c, m] / P[m, m])
            s.append((a + b) / 2)
            r.append(b - a)
    return float(np.mean(s)), float(np.mean(r))


def uyeler(h):
    return [a for a, v in HT.items() if v["hucre"] == h]


def huc(P, h, panel, i):
    return float(np.mean([sr(P, a, panel)[i] for a in uyeler(h)]))


def kayitli(p, yol):
    x = json.loads(Path(K + p).read_text(encoding="utf-8"))
    for k in yol.split("."):
        x = x[k]
    return x


def yaz(ad, deger, p, yol):
    v = kayitli(p, yol)
    SATIR.append({"nicelik": ad, "bagimsiz": float(deger), "kayitli": v, "mutlak_fark": abs(float(deger) - v), "kaynak_dosya": K + p, "anahtar_yolu": yol})


B = "sonuc.tum_modeller.blok_sonucu."
A = yukle("A_matris")
s = lambda h: huc(A, h, XC, 0)
yaz("A rho_T(V-IN)", huc(A, "V-IN", XC, 1), "cozumleme_A.json", B + "rho_T_V_IN.kestirim")
yaz("A sigma_T farki IN", s("V-IN") - s("R224-IN"), "cozumleme_A.json", B + "sigma_T_fark_VIN_eksi_R224IN.kestirim")
yaz("A rho_T(V-scr)", huc(A, "V-scr", XC, 1), "cozumleme_A.json", B + "ikincil_sifirdan.rho_T_V_scr.kestirim")
yaz("A sigma_T farki scr", s("V-scr") - s("R224-scr"), "cozumleme_A.json", B + "ikincil_sifirdan.sigma_T_fark_Vscr_eksi_R224scr.kestirim")
D = yukle("D_matris")
s = lambda h: huc(D, h, CNN, 0)
r = lambda h: huc(D, h, CNN, 1)
w = lambda h: np.mean([100 * D[a, a] for a in uyeler(h)])
tc = lambda h: np.mean([D["tc", a] for a in uyeler(h)])
yaz("B sigma farki", s("V-scr+") - s("R224-scr"), "cozumleme_B.json", B + "sigma_fark_Vscrp_eksi_R224scr.kestirim")
yaz("B rho farki", r("V-scr+") - r("R224-scr"), "cozumleme_B.json", B + "rho_fark_Vscrp_eksi_R224scr.kestirim")
yaz("B sigma(V-scr+) - sigma(V-scr)", s("V-scr+") - s("V-scr"), "cozumleme_B.json", B + "sigma_fark_Vscrp_eksi_Vscr.kestirim")
yaz("B temiz fark (puan)", tc("V-scr+") - tc("R224-scr"), "cozumleme_B.json", B + "eslesme.temiz_fark_puan")
yaz("B w farki (puan)", w("V-scr+") - w("R224-scr"), "cozumleme_B.json", B + "eslesme.w_fark_puan")
yaz("C1 sigma farki", s("V-IN21k") - s("V-IN"), "cozumleme_C1.json", B + "sigma_fark_VIN21k_eksi_VIN.kestirim")
yaz("C1 rho farki", r("V-IN21k") - r("V-IN"), "cozumleme_C1.json", B + "rho_fark_VIN21k_eksi_VIN.kestirim")
yaz("C2 sigma farki", s("R224-SWSL") - s("R224-IN"), "cozumleme_C2.json", B + "sigma_fark_SWSL_eksi_R224IN.kestirim")
yaz("C2 olcek etkilesimi", s("V-IN21k") - s("V-IN") - s("R224-SWSL") + s("R224-IN"), "cozumleme_C2.json", B + "olcek_etkilesimi.kestirim")
g = [(np.log(100 * D[a, a]), sr(D, a, CNN)[0], v["hucre"][0] == "V") for a, v in HT.items()
     if v["hucre"] in ("V-scr", "V-scr+", "V-IN", "V-IN21k", "R224-scr", "R224-IN", "R224-SWSL")]
x, y, f = (np.array(q) for q in zip(*g))
e = y - np.polyval(np.polyfit(x, y, 1), x)
yaz("G artik farki", e[f].mean() - e[~f].mean(), "cozumleme_G.json", B + "artik_fark_V_eksi_R")
for d, p in (("B109_e4", "B109_ayrisim_e4.json"), ("B109_e16", "B109_ayrisim_e16.json"), ("B109_pgd50", "B109_ayrisim_pgd50.json"), ("B118_son", "B118_ayrisim_son.json")):
    P = yukle(d)
    s1, r1 = (lambda h: huc(P, h, CNN, 0)), (lambda h: huc(P, h, CNN, 1))
    F = "b4.F_B4.karsitliklar."
    yaz(d + " H1", s1("V-scr") - s1("R224-scr"), p, F + "H1.kestirim")
    yaz(d + " H2", s1("V-IN") - s1("V-scr") - s1("R224-IN") + s1("R224-scr"), p, F + "H2.kestirim")
    yaz(d + " H3", 0.5 * (r1("V-scr") - r1("R224-scr") + r1("V-IN") - r1("R224-IN")), p, F + "H3.kestirim")
P = yukle("B118_ara")
for m in ("V_IN_s2101", "V_IN_s2102", "R224_IN_s1301", "R224_IN_s1302"):
    for ep in (10, 20, 30):
        yaz(f"B118 ara {m} epok {ep} sigma", sr(P, f"{m}_e{ep:03d}", CNN)[0], "cozumleme_B118.json", f"{B}yorunge.{m}.epoklar.{ep}.sigma")
en = max(q["mutlak_fark"] for q in SATIR)
out = {"aciklama": "Bağımsız yeniden hesap: ham per_sample kayıtlarından, dondurulmuş işlevler olmadan, tam örneklem log formülüyle. Denetimdir, sonuç kaynağı değildir.",
       "betik": "experiments/q1_curutme_bagimsiz_hesap.py", "nicelik_sayisi": len(SATIR), "en_buyuk_mutlak_fark": en, "satirlar": SATIR}
with io.open(K + "bagimsiz_hesap.json", "w", encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
    fh.write("\n")
print("nicelik", len(SATIR), "en buyuk mutlak fark", en, max(SATIR, key=lambda q: q["mutlak_fark"])["nicelik"])
