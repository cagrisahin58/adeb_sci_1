# -*- coding: utf-8 -*-
"""Curutme zinciri icin KESIFSEL ek okumalar (24.12.2026). ON KAYITLI DEGILDIR, hicbir hukmu degistirmez.

Karar tablosunun celisik dogrulamasinda (raporlar/curutme_2026-11-08/02_curutucu.md, bulgu 1, 2 ve 7) istenen
okumalari kaynak dosyalardan uretir. Dondurulmus islevler experiments/q1_curutme_cozumleme.py uzerinden (o da
experiments/q1_konsey_ayrisim.py'yi sha256 denetimiyle yukler) importla kullanilir; dosyalar degistirilmez.
Yalniz CPU. Kosum (depo kokunden): CUDA_VISIBLE_DEVICES= python -B experiments/q1_curutme_kesif_ek.py

  a_hucre_duzeyi     bes kosulda 2x2 hucrelerinin rho ve sigma ortalamasi, tohum degerleri; V-scr icin tohum t araligi
  b_G_kumesi         G'nin 15 modelinde omega araliklari, aile ici egimler, V'nin yalniz R dogrusuna gore artigi
  c_yakin_ciftler    ImageNet baslatmali V hucreleri ile R224 hucreleri arasinda farklar ve B'nin eslesme esikleri
  d_tohum_duzeyi     A ve C2 icin tohum degerleri ve kosular uzerinden t araligi
"""
import hashlib
import importlib.util
import io
import json
from pathlib import Path

import numpy as np
from scipy import stats

KOK = Path(__file__).resolve().parents[1]
K = "results/q1/curutme_2026-11-08/"
B4 = "results/q1/konsey_ayrisim_b4.json"
CIKTI = K + "kesif_ek_okumalar.json"
KOSULLAR = [("eps8_secilen", "ε = 8/255, PGD-10, seçilen kontrol noktası", B4), ("eps4", "ε = 4/255", K + "B109_ayrisim_e4.json"),
            ("eps16", "ε = 16/255", K + "B109_ayrisim_e16.json"), ("pgd50", "PGD-50", K + "B109_ayrisim_pgd50.json"),
            ("son", "son kontrol noktası", K + "B118_ayrisim_son.json")]
HUCRELER = ["V-scr", "V-IN", "R224-scr", "R224-IN"]
BANT = 0.10
ESIK_TEMIZ, ESIK_W = 6.0, 2.0  # on kayit §6, eslesme kosullari
KULLANILAN = set()


def oku(p):
    KULLANILAN.add(p)
    return json.loads((KOK / p).read_text(encoding="utf-8"))


def sha(p):
    return hashlib.sha256((KOK / p).read_bytes()).hexdigest()


def sarmalayici():
    s = importlib.util.spec_from_file_location("curutme_cozumleme", KOK / "experiments/q1_curutme_cozumleme.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def t_araligi(v):
    v = np.asarray(v, float)
    n = len(v)
    y = float(stats.t.ppf(0.95, n - 1) * v.std(ddof=1) / np.sqrt(n))
    return {"ci90": [float(v.mean() - y), float(v.mean() + y)], "df": n - 1, "aralik_turu": "tohumlar üzerinden t aralığı"}


def bolum_a():
    out = {}
    for ad, etiket, p in KOSULLAR:
        D = oku(p)["b4"]["F_B4"]["degerler"]
        h = {}
        for c in HUCRELER:
            h[c] = {}
            for q in ("rho", "sigma"):
                v = D[q][c]
                x = {"kestirim": float(np.mean(v)), "tohumlar": v, "kaynak_dosya": p, "anahtar_yolu": f"b4.F_B4.degerler.{q}.{c}"}
                if c == "V-scr":
                    x.update(t_araligi(v))
                if q == "rho":
                    x["bant_disinda"] = abs(x["kestirim"]) > BANT
                h[c][q] = x
        out[ad] = {"etiket": etiket, "hucreler": h}
    return out


def dogru(x, y):
    b, a = np.polyfit(x, y, 1)
    return float(b), float(a)


def bolum_b():
    p = K + "cozumleme_G.json"
    S = oku(p)["sonuc"]["tum_modeller"]
    H, G = S["hucreler"], S["blok_sonucu"]
    r = [(m, c, v["omega"], v["sigma"]) for c in G["hucreler"] for m, v in H[c]["model"].items()]
    out = {"kaynak_dosya": p, "anahtar_yolu": "sonuc.tum_modeller.hucreler.<hucre>.model.<model>.{omega,sigma}",
           "ortak_egim": G["egim"], "artik_fark_on_kayitli": G["artik_fark_V_eksi_R"],
           "artik_fark_ci90": G["artik_fark_V_eksi_R_bootstrap"]["ci90"], "artik_fark_ci95": G["artik_fark_V_eksi_R_bootstrap"]["ci95"]}
    for et, dis in (("tum_15_model", ()), ("vscrp_haric_13_model", ("V-scr+",))):
        A = {}
        for f in "VR":
            q = [x for x in r if x[1].startswith(f) and x[1] not in dis]
            x, y = np.array([z[2] for z in q]), np.array([z[3] for z in q])
            b, a = dogru(x, y)
            A[f] = (x, y, b, a)
        (xv, yv, bv, _), (xr, yr, br, ar) = A["V"], A["R"]
        e = yv - (ar + br * xv)
        merkez = lambda z: z - z.mean()
        ici = float((merkez(xv) @ merkez(yv) + merkez(xr) @ merkez(yr)) / (merkez(xv) @ merkez(xv) + merkez(xr) @ merkez(xr)))
        out[et] = {"n_V": len(xv), "n_R": len(xr), "omega_araligi_V": [float(xv.min()), float(xv.max())],
                   "omega_araligi_R": [float(xr.min()), float(xr.max())], "egim_V": bv, "egim_R": br, "ortak_aile_ici_egim": ici,
                   "V_artigi_yalniz_R_dogrusuna_gore": float(e.mean()), "R_omega_araligi_disinda_kalan_V_modeli": int((xv > xr.max()).sum()),
                   "not": "V modellerinin çoğu R modellerinin ω aralığının dışındadır; R doğrusuna göre artık bir uzatmadır."}
    return out


def yukle(cz, dizin, panel_alani):
    dm = cz.dondurulmus()
    tp = "raporlar/konsey_2026-10-29/hucre_tablosu_curutme.json"
    tablo = oku(tp)
    M = dm.Matris()
    M.ekle(str(KOK / dizin))
    panel = [x for x, v in tablo["modeller"].items() if v.get(panel_alani) and x in M.modeller()]
    return dm, tablo, cz.Olcum(M, panel, 2000, cz.TOHUM), panel


def bolum_c(cz):
    _, tablo, O, _ = yukle(cz, K + "D_matris", "birincil_panel")
    adlar = ["V-IN", "V-IN21k", "R224-scr", "R224-IN", "R224-SWSL"]
    h = {c: cz.hucre_ozeti(O, tablo, c) for c in adlar}
    J = oku(K + "cozumleme_B.json")["sonuc"]["tum_modeller"]["hucreler"]
    egim = oku(K + "cozumleme_G.json")["sonuc"]["tum_modeller"]["blok_sonucu"]["egim"]
    for c in adlar:  # yeniden hesap kayitli hucre degerleriyle ayni olmali
        for q in ("sigma", "omega", "w", "temiz"):
            assert abs(h[c][q] - J[c][q]) < 1e-9, (c, q)
    out = {}
    for v in ("V-IN", "V-IN21k"):
        for r in ("R224-scr", "R224-IN", "R224-SWSL"):
            f = cz.fark(h, [(1, v), (-1, r)], "sigma")
            dt, dw, do = (h[v][q] - h[r][q] for q in ("temiz", "w", "omega"))
            out[f"{v} - {r}"] = {"sigma_farki": f["kestirim"], "ci90": f["ci90"], "ci95": f["ci95"],
                                 "aralik_turu": "görüntü bootstrap (B = 2000); tohum değişkenliğini taşımaz",
                                 "temiz_fark_puan": dt, "w_fark_puan": dw, "omega_farki": do,
                                 "ortak_egimle_beklenen_sigma_farki": egim * do,
                                 "temiz_esigi_tutuyor": abs(dt) <= ESIK_TEMIZ, "w_esigi_tutuyor": abs(dw) <= ESIK_W,
                                 "iki_esik_tutuyor": abs(dt) <= ESIK_TEMIZ and abs(dw) <= ESIK_W,
                                 "kaynak_dosya": K + "cozumleme_B.json",
                                 "anahtar_yolu": f"sonuc.tum_modeller.hucreler.{{{v},{r}}}.{{sigma,temiz,w,omega}}"}
    return {"esikler": {"temiz_puan": ESIK_TEMIZ, "w_puan": ESIK_W, "kaynak": "ön kayıt eki §6"},
            "not": "Bütün ImageNet başlatmalı V hücreleri ile bütün R224 hücreleri verilmiştir; seçme yapılmamıştır. Aralıklar dondurulmuş "
                   "bootstrap işleviyle, on kayitli bloklarla ayni tohum ve agirlikla uretilmistir. Eşleşen hücreler sıfırdan ViT'yi içermez.",
            "ciftler": out}


def bolum_d(cz):
    dm, tablo, O, panel = yukle(cz, K + "A_matris", "ayna_panel")
    H = oku(K + "cozumleme_A.json")["sonuc"]["tum_modeller"]["hucreler"]
    A = {"kaynak_dosya": K + "cozumleme_A.json", "anahtar_yolu": "sonuc.tum_modeller.hucreler.<hucre>.model.<model>.{sigma,rho}",
         "tohumlar": {c: {q: {m: v[q] for m, v in H[c]["model"].items()} for q in ("sigma", "rho")} for c in HUCRELER}}
    say = lambda J, q, hs: {c: [v[q] for v in J[c]["model"].values()] for c in hs}
    k = dm.karsitlik(say(H, "sigma", ["V-IN", "R224-IN"]), {"V-IN": 1.0, "R224-IN": -1.0}, ["V-IN", "R224-IN"])
    A["sigma_T_farki_kosular_uzerinden_t"] = {q: k[q] for q in ("kestirim", "ci90", "ci95", "df")}
    uye = {}
    for x in panel:
        s = {m: float(dm.model_duzeyi(O.g, m, [x], "log", "yari")["sigma"]) for c in ("V-IN", "R224-IN") for m in H[c]["model"]}
        uye[x] = float(np.mean([s[m] for m in H["V-IN"]["model"]]) - np.mean([s[m] for m in H["R224-IN"]["model"]]))
    A["sigma_T_farki_tek_panel_uyesiyle"] = {"degerler": uye, "kaynak_dosya": K + "A_matris/per_sample_*.npz",
                                             "anahtar_yolu": "dondurulmuş model_duzeyi, panel = [üye]"}
    H = oku(K + "cozumleme_C2.json")["sonuc"]["tum_modeller"]["hucreler"]
    hs = ["V-IN21k", "V-IN", "R224-SWSL", "R224-IN"]
    d = say(H, "sigma", hs)
    C = {"kaynak_dosya": K + "cozumleme_C2.json", "anahtar_yolu": "sonuc.tum_modeller.hucreler.<hucre>.model.<model>.sigma",
         "tohumlar": {c: {m: v["sigma"] for m, v in H[c]["model"].items()} for c in hs},
         "tohumlar_arasi_fark": {c: float(max(v) - min(v)) for c, v in d.items()}}
    for ad, kat in (("sigma_farki_SWSL_eksi_R224IN", {"R224-SWSL": 1.0, "R224-IN": -1.0}),
                    ("olcek_etkilesimi", {"V-IN21k": 1.0, "V-IN": -1.0, "R224-SWSL": -1.0, "R224-IN": 1.0})):
        k = dm.karsitlik(d, kat, hs)
        C[ad + "_kosular_uzerinden_t"] = {q: k[q] for q in ("kestirim", "ci90", "ci95", "df")}
    return {"A": A, "C2": C, "not": "t aralıkları birleşik varyanslıdır, hücre başına iki koşuya dayanır ve ön kayıtta yoktur."}


def main():
    cz = sarmalayici()
    out = {"KESIFSEL_ON_KAYITLI_DEGIL": True,
           "aciklama": "Çürütme zinciri karar tablosunun çelişik doğrulamasından doğan ek okumalar. Kural dışıdır, hiçbir hükmü değiştirmez.",
           "uretildi_tarih": "2026-12-24", "betik": "experiments/q1_curutme_kesif_ek.py",
           "a_hucre_duzeyi": bolum_a(), "b_G_kumesi": bolum_b(), "c_yakin_ciftler": bolum_c(cz), "d_tohum_duzeyi": bolum_d(cz)}
    out["meta"] = {"betik_sha256": sha(out["betik"]), "dondurulmus_betik_sha256": cz.DONDURULMUS_SHA, "girdi_sha256": {p: sha(p) for p in sorted(KULLANILAN)}}
    with io.open(KOK / CIKTI, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("yazildi", CIKTI)


if __name__ == "__main__":
    main()
