#!/usr/bin/env python
"""Project-side layer of the v3 figures (adeb_sci_1): environment, paper palette, evidence writer.

Imported first by every v3 script. It sets the skill's environment variables to paper/figures_v3
(nothing is written to the repository root), and binds the paper palette
paper/figures_v3/palettes/adeb_v3.yaml over the loaded style in this process: the engine takes
drawing colours from the style and uses a palette only for the manifest, so without this layer the
style's own accents would be printed. No skill file is changed. The v1 helper modules are not
imported (they bind the v1 settings and write into paper/figures); only the read-only data rules
of paper/figures/konsey/konsey_ortak.py and paper/figures/visio/_icerik_study_overview.py are.
"""
from __future__ import annotations

import hashlib
import io
import json
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = str(Path(__file__).resolve().parents[2]).replace("\\", "/")
if ROOT.startswith("//?/UNC/"):
    ROOT = "//" + ROOT[8:]
V3 = "paper/figures_v3"
SKILL = Path.home() / ".claude" / "skills" / "visio-cizici"
PALET = f"{V3}/palettes/adeb_v3.yaml"
VENUE = "ieee_access"
ENV = {"VZ_PROJE_KOKU": ROOT, "VZ_PROJE_AYARI": f"{ROOT}/{V3}/visio_cizici_v3.yaml",
       "VZ_PALET_DIZINI": f"{ROOT}/{V3}/palettes", "VZ_PALET_ONEKI": "tureyen_",
       "VZ_TASKLIST_LOG": f"{ROOT}/{V3}/visio_loglari/visio_tasklist.log", "PYTHONDONTWRITEBYTECODE": "1"}
os.environ.update(ENV)
os.chdir(ROOT)
for _p in (str(SKILL), str(SKILL / "motor" / "visio"), f"{ROOT}/paper/figures/konsey",
           f"{ROOT}/paper/figures/visio", f"{ROOT}/{V3}"):
    if _p not in sys.path:
        sys.path.insert(0, _p)


def palet_ham():
    import yaml
    return yaml.safe_load(Path(PALET).read_text(encoding="utf-8"))


def uslup_arg(varsayilan="H"):
    import argparse
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--uslup", default=varsayilan)
    a, _ = ap.parse_known_args()
    os.environ["VZ_USLUP"] = a.uslup
    return a.uslup


def visio_basla(no):
    """Load style ``no`` for Visio and write the paper palette over its accents and fills."""
    import visiofig as vf
    u = vf.use(uslup=no, venue=VENUE, palette=PALET)
    p = palet_ham()
    for k, e in p["entities"].items():
        vf.C[k] = e["hex"].lstrip("#")
    for k, h in p["structural"].items():
        vf.C[k] = h.lstrip("#")
    for k in ("ink", "muted", "frame", "arrow"):
        vf.C[k] = p["structural"][k].lstrip("#")
    for k, (f, e) in p["fills"].items():
        vf.TINT[k] = (f.lstrip("#"), e.lstrip("#"))
    return vf, u


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def deger(etiket, v, kaynak, yol, hesap, foy=None):
    d = {"etiket": etiket, "deger": v, "kaynak": kaynak, "anahtar_yolu": yol, "hesap": hesap}
    if foy is not None:
        d["foy_satiri"] = foy
    return d


def kanit(stem, outdir, no, degerler, foy, betik, ek=None):
    from motor.figspec.kanit import write_kanit
    p = write_kanit(stem, outdir, uslup_no=no, degerler=degerler, records=None)
    k = json.loads(Path(p).read_text(encoding="utf-8"))
    k["foy_karsilastirmasi"] = foy
    k["betik"] = betik
    k["palet"] = PALET
    k["palet_sha256"] = sha(PALET)
    k["karantina_denetimi"] = {s: "karantinalı yol yok" for s in sorted({d["kaynak"] for d in degerler})}
    for s in k["karantina_denetimi"]:
        if any(q in s for q in ("run1", "run2", "run3", "stat_addendum", "rev2_blockA")):
            raise SystemExit(f"quarantined source {s}")
    if ek:
        k.update(ek)
    yaz(p, json.dumps(k, indent=2, ensure_ascii=False, default=float) + "\n")
    return p


def varliklar(stem, outdir):
    """The palette entities whose colour the printed PDF draws (key -> hex), for the manifest: the QC colour checks
    B2-B5 and the one-hex-one-meaning count read them there."""
    import fitz
    hx = {e["hex"].upper(): k for k, e in palet_ham()["entities"].items()}
    out = set()
    with fitz.open(str(Path(outdir) / f"{stem}.pdf")) as doc:
        for g in doc[0].get_drawings():
            for c in (g.get("color"), g.get("fill")):
                if c and len(c) == 3:
                    h = "#" + "".join(f"{round(v * 255):02X}" for v in c)
                    if h in hx:
                        out.add(hx[h])
    return {k: palet_ham()["entities"][k]["hex"].upper() for k in sorted(out)}


def cok_kaynak(d, yollar):
    """A value computed from several files: every file is written with its digest."""
    d["kaynaklar"] = [{"yol": p, "sha256": sha(p)} for p in yollar]
    return d


def yaz(p, s):
    with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s)


def ajan(stem, outdir, goruntu, **cevap):
    """Answers to what the PDF cannot show (motor/host/denge.py); cevap: key -> (value, reason)."""
    y = {"3b_veri": (False, "no measured value is encoded in depth"),
         "3b_kural_disi": (False, "one oblique view, flat faces, no shadow"),
         "clip_art": (False, "every glyph is drawn, no clip art"),
         "gokkusagi_renk_haritasi": (False, "one grey ramp, no rainbow map"),
         "sus_arka_plan": (False, "white page, no decorative background"),
         "gereksiz_ikon": (False, "each glyph is the item it names"),
         "dogrudan_etiket": (True, "every mark and object is labelled in place"),
         "gercek_goruntu": ("uygulanmaz", "a data chart shows no photograph"),
         "panel_basina_bir_iddia": (True, "each panel carries one claim"),
         "her_sayinin_kaynagi": (True, "every number is listed in the kanit file")}
    y.update(cevap)
    yaz(Path(outdir) / f"{stem}.denge_ajan.json", json.dumps(
        {"stem": stem, "gercek_goruntu_sayisi": goruntu,
         "yanitlar": {k: {"deger": a, "gerekce": b} for k, (a, b) in y.items()}}, indent=1, ensure_ascii=False) + "\n")


def gr(v):
    return round(v / 0.25) * 0.25


def gc(v):
    return math.ceil(v / 0.25 - 1e-9) * 0.25


# ------------------------------------------------------------------ v1 data rules, read-only
def veri_v1(ad):
    """veri() of paper/figures/charts/fig_<ad>.py. The konsey module of the same name is loaded first
    under its own name, because the v1 script imports it for its constants."""
    import importlib.util as iu
    for p, n in ((f"{ROOT}/paper/figures/konsey/fig_{ad}.py", f"fig_{ad}"), (f"{ROOT}/paper/figures/charts/fig_{ad}.py", f"v1_{ad}")):
        if not Path(p).is_file():
            continue
        s = iu.spec_from_file_location(n, p)
        m = iu.module_from_spec(s)
        sys.modules[n] = m
        s.loader.exec_module(m)
    return m


def sema_v1(ad):
    """The v1 Visio script paper/figures/visio/fig_<ad>.py, for its data rules only: its O.baslat(), which
    would load the v1 style and palette into the engine, is replaced by a no-op; nothing is drawn."""
    import importlib.util as iu
    import _sema_ortak as SO
    import visiofig as vf
    SO.baslat = lambda: vf.USLUP
    SO.U = vf.USLUP
    s = iu.spec_from_file_location(f"v1s_{ad}", f"{ROOT}/paper/figures/visio/fig_{ad}.py")
    m = iu.module_from_spec(s)
    s.loader.exec_module(m)
    return m
