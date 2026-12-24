#!/usr/bin/env python
"""Gates and preview pages of the v3 previews. No install, no build of the paper.

    python -B -X utf8 paper/figures_v3/_kapilar_v3.py [H P]

For each style given: controller verdict, fig_mm_pdf (venue floor 8.0), denge, zenginlik, fig_qc
(adjusted and strict in one run) on a flat reading copy of the manuscript under qc/, in which the two
\\includegraphics targets are the preview stems. Then the page previews and montages of all styles.
Raw output: visio_loglari/kapilar.log; summary: qc/kapilar.json.
"""
import datetime as dt
import io
import json
import re
import subprocess
import sys
from pathlib import Path

import _v3

sys.stdout.reconfigure(encoding="utf-8")
V = str(_v3.SKILL).replace("\\", "/")
LOG = Path(_v3.V3) / "visio_loglari" / "kapilar.log"
QC = Path(_v3.V3) / "qc"
SEK = {"study_overview": ("visio", "fig1_study_overview", "double", 1, ["H", "P", "10"]),
       "cells_interaction": ("charts", "fig9_cells_interaction", "single", 9, ["H", "P", "1"])}


def kos(cmd):
    p = subprocess.run([sys.executable, "-B", "-X", "utf8"] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    with io.open(LOG, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"\n### {dt.datetime.now().isoformat(timespec='seconds')} python {' '.join(cmd)}\n{p.stdout}{p.stderr}[exit {p.returncode}]\n")
    return p.returncode, p.stdout + p.stderr


def duz_kopya(no):
    """Flat reading copy with this style's preview stems; paper/manuscript is only read."""
    ms = Path("paper/manuscript")
    t = (ms / "main.tex").read_text(encoding="utf-8")

    def ac(m):
        q = ms / (m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))
        return q.read_text(encoding="utf-8") if q.is_file() else ""
    for _ in range(3):
        t = re.sub(r"(?m)^(?!\s*%)([ \t]*)\\(?:input|InputIfFileExists)\{([^}]+)\}(?:\{\}\{\})?",
                   lambda m: ac(re.match(r"(.+)", m.group(2))), t)
    for kok, (_, v1, *_r) in SEK.items():
        t = t.replace(f"../figures/{v1}.pdf", f"{kok}_{no}.pdf")
    p = QC / f"main_duz_{no}.tex"
    _v3.yaz(p, t)
    return p


def kapilar(no):
    tex, out = duz_kopya(no), {}
    for kok, (alt, _, kind, _n, stiller) in SEK.items():
        if no not in stiller:
            continue
        s, a = f"{kok}_{no}", f"{_v3.V3}/yapim/{alt}"
        q = QC / s
        q.mkdir(exist_ok=True)
        r = {}
        mm = Path(a) / (f"{s}_mm_kontrol.json" if alt == "visio" else f"{s}.mm.json")
        k = json.loads(mm.read_text(encoding="utf-8"))
        r["kontrolcu"] = k.get("verdict")
        r["en_buyuk_sapma_mm"] = (k.get("readback") or {}).get("max_deviation_mm")
        rc, t = kos([f"{V}/motor/host/fig_mm_pdf.py", "--assets", a, "--figure", s, "--floor", "8.0", "--json-out", f"{q.as_posix()}/fig_mm_pdf.json"])
        r["fig_mm_pdf"] = [rc, [x for x in t.splitlines() if x.strip()][:8]]
        rc, t = kos([f"{V}/motor/host/denge.py", "--assets", a, "--figure", s, "--uslup", no, "--ajan", f"{a}/{s}.denge_ajan.json", "--out", f"{q.as_posix()}/denge.json"])
        d = json.loads((q / "denge.json").read_text(encoding="utf-8")) if (q / "denge.json").is_file() else {}
        r["denge"] = {"cikis": rc, **{x: d.get(x) for x in ("karar", "sonuc", "ihlaller", "eksikler", "uyarilar", "ozet_satiri", "palet", "palet_kaynagi")}, "son": t.splitlines()[-6:]}
        rc, t = kos([f"{V}/scripts/zenginlik.py", "--pdf", f"{a}/{s}.pdf", "--tablo"])
        r["zenginlik"] = [rc, t.splitlines()[-4:]]
        rc, t = kos([f"{V}/motor/host/fig_qc.py", "--assets", a, "--tex", tex.as_posix(), "--venue", _v3.VENUE, "--figure", s, "--out", f"{q.as_posix()}/qc"])
        r["qc"] = [rc, t.splitlines()[-30:]]
        out[s] = r
    return out


def altyazi(v1, tex):
    t = tex.read_text(encoding="utf-8")
    i = t.index(f"\\includegraphics", t.index(v1.split("_", 1)[1] + "_") - 120)
    c = t.index("\\caption{", i) + 9
    d, j = 1, c
    while d:
        d += {"{": 1, "}": -1}.get(t[j], 0)
        j += 1
    s = re.sub(r"\\textbf\{([^}]*)\}", r"\1", t[c:j - 1])
    s = re.sub(r"Table~?\\ref\{[^}]*\}|Figure~?\\ref\{[^}]*\}", "the cited float", s).replace("~", " ")
    s = re.sub(r"\\(sigma|rho|omega|delta)", lambda m: {"sigma": "σ", "rho": "ρ", "omega": "ω", "delta": "δ"}[m.group(1)], s)
    return re.sub(r"[\\${}^_]|\\,", " ", s)


def sayfalar():
    sys.path.insert(0, f"{V}/scripts")
    import onizleme_montaj as OM
    o, res = Path(_v3.V3) / "onizleme", {}
    for kok, (alt, v1, kind, num, stiller) in SEK.items():
        cap = altyazi(v1, QC / "main_duz_H.tex")
        pg, fg, lb = [], [], []
        for no in stiller:
            f = Path(_v3.V3) / "yapim" / alt / f"{kok}_{no}.pdf"
            lab = f"Üslup {no} ({'seçilen' if no == 'H' else 'aday'})"
            r = OM.sayfa(f, _v3.VENUE, kind, cap, lab, o / f"{kok}_{no}_sayfa.pdf", number=num)
            res[f"{kok}_{no}"] = r["ozet_satiri"]
            pg.append(o / f"{kok}_{no}_sayfa.pdf"), fg.append(f), lb.append(lab)
        m = OM.montaj(pg, lb, o / f"{kok}_montaj.pdf", figures=fg)
        res[f"{kok}_montaj"] = m
        print(kok, json.dumps(m["kompozisyon"], ensure_ascii=False))
        for p in m["ciftler"]:
            print("  ", p["a"], "/", p["b"], p["farkli_anahtarlar"], "GEÇERLİ" if p["gecerli"] else "TOKEN-ONLY")
    _v3.yaz(o / "onizleme_ozet.json", json.dumps(res, indent=1, ensure_ascii=False, default=str) + "\n")


if __name__ == "__main__":
    st = sys.argv[1:] or ["H", "P"]
    tum = {}
    for no in st:
        tum.update(kapilar(no))
    _v3.yaz(QC / "kapilar.json", json.dumps(tum, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(tum, indent=1, ensure_ascii=False))
    sayfalar()
