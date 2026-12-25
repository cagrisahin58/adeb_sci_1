#!/usr/bin/env python
"""Every value the merged figures carried before 25 Dec 2026 against the evidence of the new ones: python -B -X utf8 paper/figures_v3/_esleme_birlesik.py"""
import json
import sys
from pathlib import Path

import fitz

import _v3

sys.stdout.reconfigure(encoding="utf-8")
V, E = Path(_v3.V3), Path(_v3.V3) / "yapim" / "_eski_2026-12-25"


def say(x, out):
    if isinstance(x, bool) or x is None:
        return
    if isinstance(x, (int, float)):
        out.append(float(x))
    elif isinstance(x, (list, tuple)):
        for q in x:
            say(q, out)


def oku(p):
    out = []
    for d in json.loads(Path(p).read_text(encoding="utf-8"))["degerler"]:
        s = []
        say(d["deger"], s)
        out.append((d["etiket"], s))
    return out


res = {}
for yeni, eski in (("fig12_estimates_forest", ["fig12_estimates_forest", "addendum_sensitivity"]), ("fig14_protocol_sets", ["fig14_protocol_sets", "fig13_protocol_settings"]),
                   ("fig7_source_gap_split", ["fig7_source_gap_split"]), ("fig1_study_overview", ["fig1_study_overview"])):
    yn = [v for _, s in oku(V / f"{yeni}.kanit.json") for v in s]
    r = {}
    for e in eski:
        L = oku(E / f"{e}_eski_2026-12-25.kanit.json")
        T = [(k, v) for k, s in L for v in s]
        yok = [(k, v) for k, v in T if not any(abs(v - q) < 1e-9 for q in yn)]
        r[e] = {"kayit": len(L), "sayi": len(T), "eslesen": len(T) - len(yok), "eslesmeyen": yok}
    res[yeni] = {"yeni_kayit": len(oku(V / f"{yeni}.kanit.json")), "yeni_sayi": len(yn), "eski": r}
W = {}
for n in ("fig1_study_overview", "fig5_registry_map", "fig7_source_gap_split", "fig12_estimates_forest", "fig14_protocol_sets"):
    kok = n.split("_", 1)[1]
    y = V / "yapim" / ("visio" if n[:4] in ("fig1", "fig5") and n[4] == "_" else "charts") / f"{kok}.pdf"
    W[n] = {"yukseklik_mm": round(fitz.open(V / f"{n}.pdf")[0].rect.height * 25.4 / 72, 2), "kurulu_yapim_ayni": _v3.sha(y) == _v3.sha(V / f"{n}.pdf")}
_v3.yaz(V / "qc" / "esleme_birlesik_2026-12-25.json", json.dumps({"esleme": res, "boy": W}, indent=1, ensure_ascii=False) + "\n")
for k, v in res.items():
    print(k, v["yeni_kayit"], v["yeni_sayi"], {a: (b["kayit"], b["sayi"], b["eslesen"], b["eslesmeyen"][:12]) for a, b in v["eski"].items()})
print(W)
