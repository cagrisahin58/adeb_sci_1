#!/usr/bin/env python
"""Gate and install the v3 figures: python -B -X utf8 paper/figures_v3/_hepsi_v3.py kapi|kur|qc [stem ...]

kapi: controller verdict, fig_mm_pdf (floor 8.0), denge. kur: motor/visio/install.py under the manuscript name.
qc: fig_qc on a flat reading copy of paper/manuscript_v3 (after derle_v3.sh). Results: qc/ozet_v3.json, raw log
visio_loglari/kapilar_v3.log, one ilerleme.tsv line per figure and step.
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
SIRA = ["study_overview", "design_recipe", "decomposition_schematic", "panel_members", "registry_map", "prereg_chain", "source_gap_split", "similarity_matrix",
        "cells_interaction", "attack_side", "gradient_alignment", "estimates_forest", "protocol_settings", "protocol_sets", "spread_clean_gap", "epsilon_sweep", "feature_degradation"]
YENI = ["addendum_sigma_omega", "addendum_sensitivity"]
# merged into another figure on 25 Dec 2026; their installed files stay in place and are no longer redrawn or packaged:
CIKAN = {"prereg_chain": "registry_map", "protocol_settings": "protocol_sets", "addendum_sensitivity": "estimates_forest"}
AD = {**{s: f"fig{i}_{s}" for i, s in enumerate(SIRA, 1)}, **{s: s for s in YENI}}
AD = {k: v for k, v in AD.items() if k not in CIKAN}
DUZ = "paper/figures_v3/qc/main_v3_duz_2026-12-25.tex"      # reading copy with 16 figures and the caption drafts (_duz_birlesik.py)
QC, OZ = Path(_v3.V3) / "qc", Path(_v3.V3) / "qc" / "ozet_v3.json"
os_env = None


def kos(cmd):
    p = subprocess.run([sys.executable, "-B", "-X", "utf8"] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    with io.open(Path(_v3.V3) / "visio_loglari" / "kapilar_v3.log", "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"\n### {dt.datetime.now().isoformat(timespec='seconds')} python {' '.join(cmd)}\n{p.stdout}{p.stderr}[exit {p.returncode}]\n")
    return p.returncode, p.stdout + p.stderr


def yer(s):
    return "visio" if s in SIRA[:6] else "charts"


def tsv(s, adim, durum, not_):
    with io.open("raporlar/hakem_2026-12-25/sekil_ilerleme.tsv", "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{dt.datetime.now():%Y-%m-%d %H:%M}\t{s}: {adim}\t{durum}\t{not_}\n")


def main():
    is_, L = sys.argv[1], sys.argv[2:] or list(AD)
    oz = json.loads(OZ.read_text(encoding="utf-8")) if OZ.is_file() else {}
    if is_ == "kapi":
        _v3.yaz(QC / "ESLEME.md", "# Kurulum eşlemesi (şekil v3, Üslup H)\n\n| yapım kökü | makaledeki ad |\n| --- | --- |\n" + "".join(f"| {a} | {b} |\n" for a, b in AD.items()))
    for s in L:
        a, r = f"{_v3.V3}/yapim/{yer(s)}", oz.setdefault(s, {})
        q = QC / s
        q.mkdir(exist_ok=True)
        if is_ == "kapi":
            mm = Path(a) / (f"{s}_mm_kontrol.json" if yer(s) == "visio" else f"{s}.mm.json")
            r["kontrolcu"] = json.loads(mm.read_text(encoding="utf-8")).get("verdict")
            rc, t = kos([f"{V}/motor/host/fig_mm_pdf.py", "--assets", a, "--figure", s, "--floor", "8.0", "--json-out", f"{q.as_posix()}/fig_mm_pdf.json"])
            r["fig_mm_pdf"] = "PASS" if rc == 0 else "FAIL " + " ".join(x.strip() for x in t.splitlines() if x.strip().startswith("-"))[:300]
            rc, t = kos([f"{V}/motor/host/denge.py", "--assets", a, "--figure", s, "--uslup", "H", "--ajan", f"{a}/{s}.denge_ajan.json", "--out", f"{q.as_posix()}/denge.json"])
            d = json.loads((q / "denge.json").read_text(encoding="utf-8"))
            r["denge"], r["ozet"] = d.get("sonuc"), d.get("ozet_satiri")
            r["denge_neden"] = [str(x)[:160] for x in (d.get("ihlaller") or []) + (d.get("eksikler") or [])]
            tsv(s, "kapi", "bitti", f"{r['kontrolcu']}, fig_mm_pdf {r['fig_mm_pdf'][:4]}, denge {r['denge']}")
            print(s, r["kontrolcu"], r["fig_mm_pdf"][:200], r["denge"], r["denge_neden"])
        elif is_ == "kur":
            rc, t = kos([f"{V}/motor/visio/install.py", s, "--as", AD[s], "--hedef", _v3.V3, "--yeniden"])
            r["kurulum"] = "kuruldu" if rc == 0 else "RED " + t.strip().splitlines()[-1][:250]
            tsv(s, "kurulum", r["kurulum"][:8], AD[s])
            print(s, r["kurulum"])
        elif is_ == "qc":
            rc, t = kos([f"{V}/motor/host/fig_qc.py", "--assets", _v3.V3, "--tex", DUZ, "--venue", _v3.VENUE, "--figure", AD[s], "--out", f"{q.as_posix()}/qc"])
            m = re.search(re.escape(AD[s]) + r"\s+([\d.]+)\s+([\d.]+)\s+(\S+)\s+(\S+)\s+(.*)", t)
            md = (q / "qc" / "report.md").read_text(encoding="utf-8") if (q / "qc" / "report.md").is_file() else ""
            k = re.search(r"\| " + re.escape(AD[s]) + r" \| [\d.]+ \| [\d.]+ \| [^|]+ \| (\w+) \| (\w+) \| ([^|]*)", md)
            r["qc"] = [float(m.group(1)), float(m.group(2)), m.group(4)] if m else ["?", "?", t[-300:]]
            r["qc_kati_karar"], r["qc_bloklayici"] = (k.group(2), k.group(3).strip()) if k else ("?", "?")
            bol = md.split("-- kati:")[-1]
            r["qc_kati_kayip"] = [x.group(1).strip() + " " + x.group(2) for x in re.finditer(r"\| ([A-F]\d) [^|]*\| ([\d.]+/\d+) \| (?:WARN|FAIL|BLOCK)", bol)]
            tsv(s, "qc", r["qc"][2] if m else "?", f"ayarli {r['qc'][0]}, kati {r['qc'][1]} {r['qc_kati_karar']}")
            print(AD[s], r["qc"], r["qc_kati_karar"], r["qc_bloklayici"], r["qc_kati_kayip"])
        _v3.yaz(OZ, json.dumps(oz, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
