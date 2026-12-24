#!/usr/bin/env python
"""Shared drawing helpers of the v3 data figures (figspec card engine, style H, paper palette)."""
import json
import sys
from pathlib import Path

import _v3

sys.stdout.reconfigure(encoding="utf-8")
import os  # noqa: E402
os.environ["VZ_USLUP"] = "H"
if "--uslup" not in sys.argv:
    sys.argv += ["--uslup", "H"]            # the v1 modules read it when they are imported
from motor import figspec  # noqa: E402
from motor.figspec import cards  # noqa: E402

OUT = Path(_v3.V3) / "yapim" / "charts"
ST = figspec.use(venue=_v3.VENUE, palette=_v3.PALET, uslup="H")
ST.palette_path = f"{_v3.ROOT}/{_v3.PALET}"
P = ST.palette
HAM = _v3.palet_ham()
DOLGU = {k: tuple(v) for k, v in HAM["fills"].items()}
_eski = cards.tint
cards.tint = lambda k: DOLGU[k] if k in DOLGU else _eski(k)
import matplotlib as mpl  # noqa: E402
mpl.rcParams["axes.prop_cycle"] = mpl.cycler(color=[P.structural["ink"]])      # stroke markers keep no default hue
INK, MUTED, FRAME, BAND, KURAL = (P.structural[k] for k in ("ink", "muted", "frame", "band", "kural"))
VURGU = P.entities["vurgu"].hex
KF, LF = ST.type_scale.annot, ST.type_scale.label
LW, LK = 0.6, 1.2
ISI = [DOLGU[f"isi_{i}"][0] for i in range(1, 6)]
W1, W2 = (ST.venue.width_in(k) * 25.4 for k in ("single", "double"))
BANT = DOLGU["bant"][0]                    # every equivalence or registered band, and its key, in this one tone
GRI, GRIA = P.structural["gri_orta"], P.structural["gri_acik"]
PROTOKOL = {k: (ad, P.entities[e].hex, "s") for k, ad, e in (("raw", "Unconditioned", "prot_raw"), ("target_correct", "Target-correct", "prot_tc"),
                                                            ("both_correct", "Both-correct", "prot_bc"), ("successful_source", "Successful-source", "prot_ss"))}


def renk(e):
    return P.entities[e].hex


def f(v, p=2, arti=False):
    s = f"{v:+.{p}f}" if arti else f"{v:.{p}f}"
    if float(f"{v:.{p}f}") == 0:
        s = f"{0:.{p}f}"
    return s.replace("-", "−")


def tuval(kind, h, adim, tur, kalip=None):
    return cards.Canvas(kind, h, naming_step=adim, naming_kind=tur, presentation=kalip)


def kart(cv, ad, x, y, w, h, tint="k_veri", harf=None, **kw):
    if harf:                                   # letters are printed in lower case, as in Figure 1 and in the captions
        import matplotlib.text as mt
        c = kart(cv, ad, x, y, w, h, tint, None, _harf=harf, **kw)
        for t in cv.fig.findobj(mt.Text):
            if t.get_text() == harf.upper():
                t.set_text(harf)
        return c
    harf = kw.pop("_harf", None)
    if cv.presentation == "kart":
        return cv.card(harf, ad, x, y, w, h, tint=tint, title_case="sentence", **kw)
    return cv.panel(harf, ad, x, y, w, h, tint="kart_beyaz", **kw)


def eksen(ax, xlim=None, ylim=None, xt=None, yt=None, p=1, xl=None, yl=None, sol=False, xlab=None, ylab=None):
    """Bottom axis (and left when ``sol``) in thin ink; ticks out; no box, no grid."""
    ax.grid(False)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s == "bottom" or (sol and s == "left"))
        ax.spines[s].set_color(INK)
        ax.spines[s].set_linewidth(LW)
    ax.tick_params(axis="x", length=2, width=LW, color=INK, pad=1.5, labelsize=KF, labelcolor=INK)
    ax.tick_params(axis="y", length=2 if sol else 0, width=LW, color=INK, pad=2, labelsize=KF, labelcolor=INK)
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)
    if xt is not None:
        ax.set_xticks(xt, xlab or [f(t, p) for t in xt])
    if yt is not None:
        ax.set_yticks(yt, ylab or [f(t, p) for t in yt])
    if xl:
        ax.set_xlabel(xl, fontsize=KF, color=INK, labelpad=1.5)
    if yl:
        ax.set_ylabel(yl, fontsize=KF, color=INK, labelpad=2)


def isaret(ax, x, y, ent, dolu, ms=4.0, z=4, renk_=None, **kw):
    """Family by shape, initialization by fill; open and filled marks print the same outer size."""
    e, c = P.entities[ent], renk_ or renk(ent)
    ax.plot(x, y, ls="none", marker=e.marker, ms=ms, mfc=c if dolu else "white", mec=c, mew=0.6 if dolu else 0.8,
            zorder=z, **kw)


def capraz(ax, x, y, d=0.8, **kw):
    """The slash of a run whose adversarial training was truncated (V-scr+)."""
    ax.plot(x, y, ls="none", marker=(2, 0, -45), ms=9.0 * d, mec=INK, mew=0.8, zorder=6, **kw)


def yazi(ax, x, y, s, ha="left", va="center", c=INK, **kw):
    return ax.text(x, y, s, ha=ha, va=va, fontsize=KF, color=c, **kw)


def anahtar(cv, x, y, ogeler, bosluk=4.0):
    """A one-line key set in canvas mm: (kind, colour or entity, label); returns the right end."""
    from matplotlib.lines import Line2D
    from motor.figspec import typeface
    for tur, c, lab in ogeler:
        xi, yi = cv.inches(x + 1.2, y)
        kw = dict(transform=cv.fig.dpi_scale_trans, zorder=5)
        if tur == "kare":
            cv.fig.add_artist(Line2D([xi], [yi], ls="none", marker="s", ms=5.0, mfc=c, mec=MUTED, mew=0.4, **kw))
        elif tur == "bant":
            cv.fig.add_artist(Line2D([xi - .04, xi + .05], [yi, yi], color=c, lw=6, solid_capstyle="butt", **kw))
        elif tur == "cizgi":
            cv.fig.add_artist(Line2D([xi - .04, xi + .05], [yi, yi], color=c, lw=LK, **kw))
        elif tur == "kesik":
            cv.fig.add_artist(Line2D([xi - .04, xi + .06], [yi, yi], color=c, lw=LW, ls=(0, (3, 2)), **kw))
        elif tur in ("dik", "dikkesik"):        # an upright line is keyed by an upright line
            kws = dict(ls=(0, (3, 2)), lw=LW) if tur == "dikkesik" else dict(lw=LK)
            cv.fig.add_artist(Line2D([xi, xi], [yi - .055, yi + .055], color=c, **kws, **kw))
        elif tur == "halka":
            cv.fig.add_artist(Line2D([xi], [yi], ls="none", marker="o", ms=6.5, mfc="none", mec=c, mew=LK, **kw))
        else:                                   # a marker character
            bos = tur.startswith("o:")
            m = tur.split(":")[1] if ":" in tur else tur
            cv.fig.add_artist(Line2D([xi], [yi], ls="none", marker=m, ms=4.2, mfc="white" if bos else c, mec=c, mew=0.8, **kw))
        ek = 1.0 if tur in ("cizgi", "kesik", "bant") else 0.0
        cv.text(x + 3.4 + ek, y, lab, fontsize=KF, color=INK, ha="left", va="center")
        x += 3.4 + ek + typeface.text_width_mm(lab, KF) + bosluk if hasattr(typeface, "text_width_mm") else 3.4 + ek + gen(cv, lab) + bosluk
    return x


def lejant(cv, h, kind_y=None):
    """The key strip at the bottom of the canvas: a letterless card on the page ground."""
    y = (cv.H - .5 - h) if kind_y is None else kind_y
    if cv.presentation == "kart":
        return cv.card(None, "", .5, y, cv.W - 1, h, tint="k_veri", n_exempt="key to the marks above")
    kw = dict(title_rule=False)
    return cv.card(None, "", .5, y, cv.W - 1, h, tint="kart_beyaz", frame="none", n_exempt="key to the marks above", **kw)


def gen(cv, s, pt=None):
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    b = TextPath((0, 0), s, size=pt or KF, prop=FontProperties(family="Open Sans")).get_extents()
    return b.width * 25.4 / 72


def son(cv, stem, mesaj, girdiler, deg, foy, altyazi, sablon="ortak_satirli_katlar", ek=None, **ajan):
    n = len(altyazi.split())
    if n > 60:
        raise SystemExit(f"{stem}: caption {n} words")
    cv.save(stem, OUT, message=mesaj, sources=list(girdiler))
    mp = OUT / f"{stem}.fig.json"
    m = json.loads(mp.read_text(encoding="utf-8"))
    m.update(sablon=sablon, altyazi_taslagi=altyazi, **(ek or {}))
    m["entities"] = _v3.varliklar(stem, OUT)
    _v3.yaz(mp, json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    _v3.kanit(stem, OUT, "H", deg, foy, f"{_v3.V3}/veri_sekilleri.py {stem}")
    _v3.ajan(stem, OUT, 0, **ajan)
    print(f"PASS {stem} {cv.W:.1f} x {cv.H:.1f} mm, caption {n} words, evidence {len(deg)}")


D_ = _v3.deger
