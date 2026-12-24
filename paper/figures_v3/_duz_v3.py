#!/usr/bin/env python
"""Flat reading copy of paper/manuscript_v3/main_v3.tex for fig_qc: python -B -X utf8 paper/figures_v3/_duz_v3.py"""
import re
from pathlib import Path

import _v3

ms = Path("paper/manuscript_v3")
t = (ms / "main_v3.tex").read_text(encoding="utf-8")


def ac(m):
    q = ms / (m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))
    return q.read_text(encoding="utf-8") if q.is_file() else ""


for _ in range(3):
    t = re.sub(r"(?m)^(?!\s*%)[ \t]*\\(?:input|InputIfFileExists)\{([^}]+)\}(?:\{\}\{\})?", ac, t)
_v3.yaz(Path(_v3.V3) / "qc" / "main_v3_duz.tex", t)
print(len(t), t.count("\\begin{figure"), len(re.findall(r"figures_v3/", t)))
