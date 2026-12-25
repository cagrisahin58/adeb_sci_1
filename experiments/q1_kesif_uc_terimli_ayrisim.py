# -*- coding: utf-8 -*-
"""KESIFSEL (on kayitli degil): kaynak aciginin uc terimli ayrisimi.

Neden: experiments/q1_konsey_ayrisim.py'deki iki terimli ozdeslik G = (sigma_R - sigma_V) - (rho_R - rho_V)/2, panel uyesinin
beyaz kutu orani w_c'nin iki kaynak icin ayni olmasina dayanir. Hedef-dogru protokolde bu dogrudur. T ve w ciftin ortak temiz-dogru
maskesinde hesaplaninca (tutarli her-ikisi-dogru) w_c ese gore degisir ve sadelesmez; acik uc terime ayrilir:

  G = ort_c [log T_Rc - log T_Vc] = simetrik + yonlu + panel_kaymasi
  simetrik      = ort_c [log tau_Rc - log tau_Vc] = sigma_R - sigma_V
  yonlu         = ort_c [r_Rc - r_Vc] / 2 = -(rho_R - rho_V) / 2
  panel_kaymasi = ort_c [log w_c(maske R,c) - log w_c(maske V,c)]

Protokoller: hedef_dogru (T ve w hedefin temiz-dogru maskesinde; panel_kaymasi = 0), her_ikisi_dogru (T ve w ortak maskede),
kayit_tanimli (T ortak maskede, w hedef-dogru; panel_kaymasi = 0). Log olcek, bolunmus yari (w cift, T tek indeksli ve tersi).
Girdiler yalniz ornek bazli kayitlardir; dondurulmus betikler ice aktarilmaz ve degistirilmez. GPU kullanmaz.

Kosu: docker exec -e CUDA_VISIBLE_DEVICES= -w /workspace adeb_eval python -B experiments/q1_kesif_uc_terimli_ayrisim.py
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
CIKTI = KOK / "results/q1/curutme_2026-11-07/uc_terimli_ayrisim.json"
VERI = {"cifar10": ("results/q1/konsey_b4_matris", "raporlar/konsey_2026-10-29/hucre_tablosu.json"),
        "cifar100": ("results/q1/konsey_b9_c100/matris", "raporlar/konsey_2026-10-29/hucre_tablosu_b9.json")}
PROTOKOL = ("hedef_dogru", "her_ikisi_dogru", "kayit_tanimli")
KARSILASTIRMA = "results/q1/curutme_2026-11-07/her_ikisi_tutarli.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class Kayit:
    """(kaynak, hedef) -> (hedefin temiz-dogru maskesi, hedefin cekismeli ornekte yanilma maskesi)."""

    def __init__(self, dizin):
        self.dizin, self.h, self.ozet = Path(dizin), {}, {}

    def __call__(self, s, t):
        if (s, t) not in self.h:
            f = self.dizin / f"per_sample_{s}_to_{t}.npz"
            z = np.load(f)
            self.h[(s, t)] = (z["target_clean_correct"].astype(bool), z["target_adv_wrong"].astype(bool))
            self.ozet[f.name] = sha(f)
        return self.h[(s, t)]


def cift(K, i, c, protokol):
    """Iki yarinin ortalamasi: log T_ic, log T_ci, log w_i, log w_c (oranlar yuzde)."""
    tc_i, aw_i = K(i, i)
    tc_c, aw_c = K(c, c)
    aw_ic, aw_ci = K(i, c)[1], K(c, i)[1]
    ortak = tc_i & tc_c
    if protokol == "hedef_dogru":
        m_ic, m_ci, m_i, m_c = tc_c, tc_i, tc_i, tc_c
    elif protokol == "her_ikisi_dogru":
        m_ic = m_ci = m_i = m_c = ortak
    else:
        m_ic, m_ci, m_i, m_c = ortak, ortak, tc_i, tc_c
    tek = np.arange(tc_i.size) % 2 == 1
    out = []
    for w_yari, T_yari in ((~tek, tek), (tek, ~tek)):
        out.append([np.log(100.0 * a[m & y].mean()) for a, m, y in
                    ((aw_ic, m_ic, T_yari), (aw_ci, m_ci, T_yari), (aw_i, m_i, w_yari), (aw_c, m_c, w_yari))])
    return np.mean(out, axis=0)


def model(K, m, panel, protokol):
    x = np.array([cift(K, m, c, protokol) for c in panel if c != m])
    T_mc, T_cm, w_m, w_c = x.T
    return {"S": float(T_mc.mean()), "sigma": float((0.5 * (T_mc + T_cm - w_m - w_c)).mean()),
            "rho": float((T_cm - T_mc - w_m + w_c).mean()), "panel_log_w": float(w_c.mean())}


def coz(dizin, tablo):
    K = Kayit(KOK / dizin)
    t = json.loads((KOK / tablo).read_text(encoding="utf-8"))
    panel = [a for a, v in t["modeller"].items() if v.get("birincil_panel")]
    ciftler = [tuple(c) for c in t["b2_tohum_ciftleri"]]
    out = {"panel": panel, "tohum_ciftleri": [list(c) for c in ciftler]}
    for p in PROTOKOL:
        s = {a: [] for a in ("G", "simetrik", "yonlu", "panel_kaymasi", "simetrik_bolu_simetrik_arti_yonlu", "simetrik_bolu_G", "rho_V")}
        for R, V in ciftler:
            r, v = model(K, R, panel, p), model(K, V, panel, p)
            G, sim = r["S"] - v["S"], r["sigma"] - v["sigma"]
            yon, kay = -0.5 * (r["rho"] - v["rho"]), r["panel_log_w"] - v["panel_log_w"]
            assert abs(G - sim - yon - kay) < 1e-9, (p, R, V)
            for a, d in zip(s, (G, sim, yon, kay, sim / (sim + yon), sim / G, v["rho"])):
                s[a].append(float(d))
        out[p] = {a: {"tohumlar": d, "ortalama": float(np.mean(d))} for a, d in s.items()}
    art = {a: out["her_ikisi_dogru"][a]["ortalama"] - out["hedef_dogru"][a]["ortalama"]
           for a in ("G", "simetrik", "yonlu", "panel_kaymasi")}
    out["artis_her_ikisi_dogru_eksi_hedef_dogru"] = art
    out["artis_payi"] = {a: art[a] / art["G"] for a in ("simetrik", "yonlu", "panel_kaymasi")}
    out["girdi_sha256"] = hashlib.sha256("".join(f"{k}{K.ozet[k]}" for k in sorted(K.ozet)).encode()).hexdigest()
    out["girdi_dosya_sayisi"] = len(K.ozet)
    return out


def main():
    veri = {"KESIFSEL_ON_KAYITLI_DEGIL": True,
            "tarih": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "neden": "Iki terimli pay (simetrik / G) her-ikisi-dogru protokolunde gecersizdir: panel uyesinin w'si ortak maskede ese gore "
                     "degisir ve sadelesmez. raporlar/hakem_2026-12-25/01_hakem_ve_kisaltma_plani.md M1.",
            "tanimlar": {"G": "ort_c [log T_Rc - log T_Vc]", "simetrik": "sigma_R - sigma_V", "yonlu": "-(rho_R - rho_V) / 2",
                         "panel_kaymasi": "ort_c [log w_c (R ile ortak maske) - log w_c (V ile ortak maske)]",
                         "ozdeslik": "G = simetrik + yonlu + panel_kaymasi",
                         "protokoller": {"hedef_dogru": "T ve w hedefin temiz-dogru maskesinde", "her_ikisi_dogru": "T ve w ciftin ortak "
                                         "temiz-dogru maskesinde", "kayit_tanimli": "T ortak maskede, w hedef-dogru"},
                         "kestirici": "log olcek, oranlar yuzde, bolunmus yari (w cift, T tek indeksli ve tersi), yedi uyeli birincil panel; "
                                      "ortalamalar uc tohum cifti uzerinden"},
            "girdiler": {k: list(v) for k, v in VERI.items()}}
    for k, v in VERI.items():
        veri[k] = coz(*v)
    eski = json.loads((KOK / KARSILASTIRMA).read_text(encoding="utf-8"))
    veri["denetim"] = {"dosya": KARSILASTIRMA, "en_buyuk_mutlak_fark": {
        k: {"G": float(np.abs(np.array(veri[k]["her_ikisi_dogru"]["G"]["tohumlar"]) - np.array(eski[k]["G"])).max()),
            "rho_V": float(np.abs(np.array(veri[k]["her_ikisi_dogru"]["rho_V"]["tohumlar"]) - np.array(eski[k]["K-b"]["degerler"])).max())}
        for k in VERI}}
    veri["meta"] = {"betik": str(Path(__file__).resolve().relative_to(KOK)), "betik_sha256": sha(__file__)}
    CIKTI.write_text(json.dumps(veri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k in VERI:
        for p in PROTOKOL:
            print(k, p, {a: round(d["ortalama"], 4) for a, d in veri[k][p].items()})
        print(k, "artis", {a: round(d, 4) for a, d in veri[k]["artis_her_ikisi_dogru_eksi_hedef_dogru"].items()},
              "pay", {a: round(d, 3) for a, d in veri[k]["artis_payi"].items()})
    print("denetim", veri["denetim"])


if __name__ == "__main__":
    main()
