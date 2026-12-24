#!/usr/bin/env python
"""Which numbers of the two addendum figures stand (to three decimals) in the reference sheet: qc/foy_tarama.json.

    python -B -X utf8 paper/figures_v3/_foy_tarama.py
Section M14 is searched first, then the whole sheet; a number found in neither is listed with its source."""
import json
import re
from pathlib import Path

import _v3

F = Path("results/C1_REFERANS_FOYU.md").read_text(encoding="utf-8").splitlines()
i0 = next(i for i, s in enumerate(F) if s.startswith("## M14"))
i1 = next((i for i in range(i0 + 1, len(F)) if F[i].startswith("## ")), len(F))
SAY = [(i + 1, [float(x) for x in re.findall(r"[-+]?\d+\.\d+", s)]) for i, s in enumerate(F)]


def duz(x):
    return sum((duz(y) for y in x), []) if isinstance(x, list) else [x] if isinstance(x, float) else []


out = {}
for k in ("addendum_sigma_omega", "addendum_sensitivity"):
    r = {"toplam": 0, "m14": 0, "foyun_baska_yeri": 0, "foyde_yok": []}
    for e in json.loads(Path(f"{_v3.V3}/{k}.kanit.json").read_text(encoding="utf-8"))["degerler"]:
        for x in duz(e["deger"]):
            L = [n for n, v in SAY if any(abs(x - y) <= .00051 for y in v)]
            r["toplam"] += 1
            if any(i0 < n <= i1 for n in L):
                r["m14"] += 1
            elif L:
                r["foyun_baska_yeri"] += 1
            else:
                r["foyde_yok"].append([e["etiket"], round(x, 4), e["kaynak"]])
    out[k] = r
_v3.yaz(f"{_v3.V3}/qc/foy_tarama.json", json.dumps({"yontem": "value match to 0.00051 in any sheet line; a match shows presence, not identity", "m14_satirlari": [i0 + 1, i1], **out}, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(out, ensure_ascii=False))
