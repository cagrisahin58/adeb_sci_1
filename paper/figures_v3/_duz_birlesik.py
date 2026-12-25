#!/usr/bin/env python
"""Flat reading copy for fig_qc after the merge of 25 Dec 2026: python -B -X utf8 paper/figures_v3/_duz_birlesik.py

Starts from the last flat copy (qc/main_v3_duz.tex), drops the three float environments whose figures were merged and writes the caption
drafts of altyazi_birlesik_2026-12-25.md (without the bracketed sheet notes) into the five redrawn ones. The manuscript is not touched.
"""
import re
import sys
from pathlib import Path

import _v3
from _hepsi_v3 import AD, CIKAN, DUZ

V = Path(_v3.V3)
t = (V / "qc" / "main_v3_duz.tex").read_text(encoding="utf-8")
md = (V / "altyazi_birlesik_2026-12-25.md").read_text(encoding="utf-8")
ORT = re.compile(r"\\begin\{(figure\*?)\}.*?\\end\{\1\}", re.S)
KAP = {}
for m in re.finditer(r"^## .*?`fig:(\w+)`, dosya `(\w+)`.*?\n\n(\*\*.+?)\n", md, re.M):
    s = re.sub(r"\s*\[föy [^\]]*\]", "", m.group(3))
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s, count=1).replace("%", r"\%")
    KAP[m.group(1)] = s
assert len(KAP) == 5, list(KAP)
if "makale" in sys.argv:                                   # the captions now in paper/manuscript (read only) instead of the drafts
    M = "".join(q.read_text(encoding="utf-8") for q in sorted(Path("paper/manuscript/sections").glob("*.tex")))
    for k in KAP:
        b = next(m.group(0) for m in ORT.finditer(M) if f"\\label{{fig:{k}}}" in m.group(0))
        i = b.index("\\caption{") + 9
        d, j = 1, i
        while d:
            d += {"{": 1, "}": -1}.get(b[j], 0) if b[j - 1] != "\\" else 0
            j += 1
        KAP[k] = b[i:j - 1]


def yer(m):
    b = m.group(0)
    lab = re.search(r"\\label\{fig:(\w+)\}", b)
    lab = lab.group(1) if lab else ""
    if lab in CIKAN:
        return ""
    if lab in KAP:
        i = b.index("\\caption{") + 9
        d, j = 1, i
        while d:
            d += {"{": 1, "}": -1}.get(b[j], 0) if b[j - 1] != "\\" else 0
            j += 1
        b = b[:i] + KAP[lab] + b[j - 1:]
    return b


t = ORT.sub(yer, t)
for a, b in CIKAN.items():
    t = t.replace(f"fig:{a}}}", f"fig:{b}}}")
_v3.yaz(DUZ, t)
n = len(re.findall(r"includegraphics[^\n]*figures_v3/", t))
print("figures", n, "expected", len(AD), {k: len(v.split()) for k, v in KAP.items()})
assert n == len(AD) == 16
