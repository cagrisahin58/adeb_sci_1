#!/usr/bin/env python
"""Study overview (fig:study_overview), v3 preview in three styles; Visio, double column.

    python -B -X utf8 paper/figures_v3/fig_study_overview.py --uslup H|P|10 [--check]

Claim: one adversarially trained pair and a two-by-two design are measured against fixed panels of
robust CNNs; each transfer matrix splits exactly into vulnerability, symmetric similarity and
direction, under rules registered before measurement.

One content layer (part_*), three compositions: H = framed lettered panels filled with cards,
P = open two-band layout without frames, 10 = main column with numbered steps and a side column.
Counts come from paper/figures/visio/_icerik_study_overview.py sayilar() (checked against the
reference sheet). The matrix thumbnail is the measured CIFAR-10 log tau-bar matrix and the panel
means are the measured sigma of the 12 runs, so no glyph is invented.
"""
import json
import sys
from pathlib import Path

import _v3
from _v3 import gr, gc

NO = _v3.uslup_arg("H")
vf, U = _v3.visio_basla(NO)
import bilesenler as bl  # noqa: E402
import _icerik_study_overview as IC  # noqa: E402
import konsey_ortak as K  # noqa: E402

STEM = f"study_overview_{NO}"
S, B, TI = vf.SMALL, vf.BODY, vf.TITLE
W = vf.page_width("double")
LH = vf.line_h(S)
LW = vf.LW["normal"]
C, FOY, OKUNAN = IC.sayilar()
J4 = "results/q1/konsey_ayrisim_b4.json"
MAN = IC.M10
OTHER_IN = C["NmodIN"] - C["PanelIN"]
VARLIK = Path(_v3.V3) / "yapim" / "varlik"
IMG = {k: str(Path(f"{_v3.ROOT}/paper/figures/visio/_onizleme_img/{k}_test_0-3.png")) for k in ("cifar10", "cifar100")}
MT = K.dig(K.load_json(J4), "b4.model_tablosu")
HUC = {m: v["hucre"] for m, v in K.dig(K.load_json(IC.HT10), "modeller").items()}
GRUP = [("V-scr", "vit"), ("V-IN", "vit"), ("R224-scr", "r224"), ("R224-IN", "r224"), ("C1-R32", "r32"),
        ("panel", "panel"), ("ikincil_panel", "xcit")]
SIG = {c: sorted(MT[m]["yari_log"]["sigma"] for m in MT if HUC.get(m) == c) for c, _ in GRUP[:5]}
N = [0]
BAZ = 0.985     # baseline of the first line, in em below the text box top (measured on the printed PDF)
TB = "\u03c4\u0304"


def ad(p="t"):
    N[0] += 1
    return f"{p}{N[0]}"


# ---------------------------------------------------------------- text and marks
def tw(runs, size=S):
    ln = vf.norm_lines(runs if isinstance(runs, list) else [runs])
    return gc(max(bl.text_box_w(x, size) for x in ln))


def T(x, y, spec, cont=None, size=S, color="ink", align="l", w=None):
    """Text at (x, y); spec: str, or list of lines (str or run list). align r/c: x is the right/centre."""
    ln = vf.norm_lines(spec if isinstance(spec, list) else [spec])
    if any(TB in q for li in ln for q, _ in li):
        return taubar_satir(x, y, ln, cont, size, color, align)
    ww = w or tw(ln, size)
    x0 = x if align == "l" else x - ww if align == "r" else x - ww / 2
    h = vf.line_h(size) * len(ln)
    vf.text(ad(), gr(x0), gr(y), ww, h, ln, size=size, color=color, align=align, container=cont)
    return ww, h


def taubar_satir(x, y, ln, cont, size, color, align):
    """One line that holds tau-bar. Open Sans has no combining macron and a panel sets one family, so
    the letter is drawn from the Open Sans tau outline with its bar, between two text boxes."""
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import TextPath
    assert len(ln) == 1 and len(ln[0]) == 1
    q, k = ln[0][0]
    a, z = q.split(TB)
    mm = size * 25.4 / 72
    wd = lambda t: vf.line_width_mm([(t, k)], size, 0) if t else 0.0  # noqa: E731
    wt = wd("\u03c4")
    tot = wd(a) + wt + wd(z)
    x0 = gr(x if align == "l" else x - tot - .5 if align == "r" else x - tot / 2)
    if a:
        T(x0, y, [[(a.rstrip(), k)]], cont, size, color)
    xt = x0 + wd(a) + (0.1 if a else 0)
    tp = TextPath((0, 0), "\u03c4", size=mm, prop=FontProperties(fname=str(vf.FONT_PATHS[k])))
    base = gr(y) + BAZ * mm
    col = vf.C.get(color, color)
    for g in tp.to_polygons(closed_only=True):
        vf.poly(ad("tau"), [(xt + u, base - v) for u, v in g], fill=col, line=None, role="mark", container=cont)
    vf.poly(ad("tau"), [(xt + .2 * wt, base - .68 * mm), (xt + .95 * wt, base - .68 * mm), (xt + .95 * wt, base - .62 * mm),
                        (xt + .2 * wt, base - .62 * mm), (xt + .2 * wt, base - .68 * mm)], fill=col, line=None,
            role="mark", container=cont)
    if z:
        zz = z.lstrip()
        T(gc(xt + wt + wd(z[:len(z) - len(zz)]) + (0.1 if z[0] == " " else 0.05)), y, [[(zz, k)]], cont, size, color)
    return tot, vf.line_h(size)


def b(s):
    return [[(s, "sb")]]


def mark(ent, dolu, cx, cy, cont, d=2.0):
    """Family by shape, initialization by fill (open = from scratch, filled = ImageNet)."""
    col = vf.C[ent]
    f = col if dolu else "FFFFFF"
    kw = dict(fill=f, line=col, lw=LW, role="mark", container=cont)
    if ent in ("vit", "xcit"):
        r = d * 0.56
        s = -1 if ent == "xcit" else 1
        vf.poly(ad("m"), [(cx, cy - s * r), (cx + r, cy + s * r * .8), (cx - r, cy + s * r * .8), (cx, cy - s * r)], **kw)
    elif ent == "r32":
        r = d * 0.58
        vf.poly(ad("m"), [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy), (cx, cy - r)], **kw)
    elif ent == "panel":
        vf.rect(ad("m"), cx - d * .42, cy - d * .42, d * .84, d * .84, rnd=0, grid=False, **kw)
    else:
        vf.oval(ad("m"), cx - d * .46, cy - d * .46, d * .92, d * .92, grid=False, **kw)


def marks(ent, dolu, n, x, y, cont, step=2.75):
    for i in range(n):
        mark(ent, dolu, x + 1.1 + i * step, y, cont)


J2 = "results/q1/konsey_ayrisim_b2.json"
Q = K.dig(K.load_json(J2), "b2.F_B2.K-a.sinama.ort")      # measured symmetric share of the source gap, seed mean


def card(pid, x, y, w, h, cont, tint="kart", rnd=1.25):
    f, e = vf.tint_of(tint)
    vf.rect(pid, gr(x), gr(y), gc(w), gc(h), fill=f, line=e, lw=LW, rnd=rnd, role="container", ctype="box", container=cont)
    return pid


def ok(pts, dash=False):
    pts = [(gr(a), gr(c)) for a, c in pts]
    for i in range(len(pts) - 1):
        vf.seg(ad("ok"), pts[i], pts[i + 1], vf.C["arrow"], LW, arrow=i == len(pts) - 2, dash=dash)


def yigin(ent, x, y, cont):
    """The one pictorial 3D glyph of a model: a transformer keeps its width, a ResNet narrows."""
    if ent == "vit":
        return bl.iso_stack(ad("s"), gr(x), gr(y), 4, 1.0, 5.0, 5.5, 0.9, "m_vit", axis="w", container=cont)["bbox_mm"]
    x0, r = x, None
    for i, h in enumerate((6.0, 4.75, 3.5)):
        r = bl.iso_box(ad("s"), gr(x0), gr(y + (6.0 - h) * .62), 1.0 + .35 * i, h * .75, h, f"m_{ent}", container=cont)["bbox_mm"]
        x0 = r[0] + r[2] + 0.35
    return r


# ---------------------------------------------------------------- content parts
def part_models(x, y, cont, xn, x1, x2, rh=11.0, dipnot=True):
    """Rows: architecture; columns: initialization; one mark per training run."""
    T(x + x1, y, "from scratch", cont, color="muted")
    T(x + x2, y, "ImageNet init.", cont, color="muted")
    rows = [("vit", "ViT-Tiny", "transformer", [("V-scr", "SeedVscr", 0), ("V-IN", "SeedVin", 1)]),
            ("r224", "ResNet-18", "224 pipeline", [("R224-scr", "SeedRscr", 0), ("R224-IN", "SeedRin", 1)]),
            ("r32", "ResNet-18", "CIFAR stem", [("R32", "SeedRtt", 0)])]
    yy = y + LH + 1.0
    for i, (ent, nm, sub, hucre) in enumerate(rows):
        yigin(ent, x, yy + 0.25, cont)
        T(x + xn, yy, [[(nm, "sb")]], cont)
        T(x + xn, yy + LH, sub, cont, color="muted")
        for (hn, key, dolu), xc in zip(hucre, (x1, x2)):
            T(x + xc, yy, b(hn), cont)
            marks(ent, dolu, C[key], x + xc + 0.75, yy + LH + LH / 2, cont)
            T(x + xc + 1.25 + 2.75 * C[key], yy + LH, f"{C[key]} runs", cont, color="muted")
        if ent == "r32" and dipnot:
            T(x + x2, yy, ["seed pair with V-scr;", f"CIFAR-100: {C['SeedChunR']} + {C['SeedChunV']} runs"], cont, color="muted")
        yy += rh
    return yy


PANEL = [("CIFAR-10", "cifar10", C["PanelCten"], "+ XCiT-S12", C["SecCten"]),
         ("CIFAR-100", "cifar100", C["PanelChun"], f"+ {C['SecChun']} secondary", C["SecChun"]),
         ("ImageNetV2", None, C["PanelIN"], f"+ {OTHER_IN} other models", 0)]


def deste(key, n, x, y, cont, s=13.0):
    """A deck with one sheet per robust CNN; the front sheet shows four real test images."""
    kw = dict(front_image=IMG[key]) if key else {}
    return bl.iso_stack(ad("d"), gr(x), gr(y), n, s, 0.8, s, 1.0, "m_panel", axis="d", container=cont, **kw)["bbox_mm"]


def matris(x, y, s, cont, etiket=True):
    """Measured CIFAR-10 log tau-bar matrix (raster, one pixel block per cell) with family strips."""
    p = VARLIK / "log_tau_cifar10.png"
    vf.image(ad("im"), gr(x), gr(y), s, s, str(Path(f"{_v3.ROOT}/{p.as_posix()}")), container=cont, border=False)
    i, st = 0, s / C["NmodCten"]
    for h, ent in GRUP:
        n = sum(1 for m in HUC if HUC[m] == h)
        for r in ((x + i * st, y - 1.75, n * st - .25, 1.25), (x - 1.75, y + i * st, 1.25, n * st - .25)):
            vf.rect(ad("r"), *r, fill=vf.C[ent], line=None, role="mark", container=cont, grid=False)
        i += n


def matris_png():
    import numpy as np
    from PIL import Image
    J = K.load_json(MAN)
    mods, M = J["modeller_ortak"], np.array(J["log_tau_matrisi"])
    o = [i for h, _ in GRUP for i, m in enumerate(mods) if HUC[m] == h]
    M = M[np.ix_(o, o)]
    lo, hi = M[~np.eye(len(o), dtype=bool)].min(), M[~np.eye(len(o), dtype=bool)].max()
    g = 236 - (M - lo) / (hi - lo) * (236 - 60)
    g[np.eye(len(o), dtype=bool)] = 255
    Image.fromarray(np.kron(g, np.ones((48, 48))).astype("uint8")).convert("RGB").save(VARLIK / "log_tau_cifar10.png")
    return float(lo), float(hi)


AILE = [("Panel family", "K-a, K-b, K-c", "CIFAR-10"), ("Two-by-two family", "H1, H2, H3", "CIFAR-10"),
        ("Attack side", "best attack per source", ""), ("Masking check", "AutoAttack", ""),
        ("Replication", "K-a, K-b, K-c", "CIFAR-100"), ("Gradient family", "Mantel tests", "all three sets"),
        ("ImageNetV2 panel", "descriptive, no decision", "")]
PROT = ["raw, target-correct, both-correct,", "successful-source; h = −log(1 − T)"]


def aile_satir(x, y, i, cont):
    nm, t, d = AILE[i]
    T(x, y, b(nm), cont)
    T(x, y + LH, t + (f" · {d}" if d else ""), cont, color="muted")




def serit_sigma(x, y, w, cont, dy=3.25):
    """sigma of the 12 runs on one axis, one lane per architecture (measured values)."""
    lo, hi = -1.05, -0.60
    px = lambda v: x + (v - lo) / (hi - lo) * w  # noqa: E731
    for j, (cells, ent) in enumerate(((("V-scr", "V-IN"), "vit"), (("R224-scr", "R224-IN"), "r224"), (("C1-R32",), "r32"))):
        for c in cells:
            for v in SIG[c]:
                mark(ent, c.endswith("IN"), px(v), y + 1.5 + j * dy, cont, d=1.8)
    ya = y + 3 * dy + 0.5
    vf.seg(ad("ax"), (x, ya), (x + w, ya), vf.C["frame"], LW)
    return ya


def cubuk(x, y, w, h, cont):
    """Source gap = symmetric part + directional part, as one split bar in the measured proportion Q."""
    vf.rect(ad("r"), gr(x), gr(y), gr(w * Q), h, fill=vf.C["sym"], line=None, role="mark", container=cont)
    vf.rect(ad("r"), gr(x) + gr(w * Q) + .25, gr(y), gr(w * (1 - Q)), h, fill=vf.C["dir"], line=None, role="mark", container=cont)


def kosinus(x, y, s, cont):
    import math
    o = (x, y + s)
    for dx, dy_ in ((s * 1.1, 0), (s * .75, -s * .85)):
        vf.seg(ad("k"), o, (o[0] + dx, o[1] + dy_), vf.C["ink"], LW, arrow=True)
    p = [(o[0] + .5 * s * math.cos(t), o[1] - .5 * s * math.sin(t)) for t in [i * math.radians(48.6) / 6 for i in range(7)]]
    for i in range(6):
        vf.seg(ad("k"), p[i], p[i + 1], vf.C["muted"], LW)


def terimler(x, y, xs, cont, size=S):
    """log T = log w + log tau-bar + 1/2 r, each term over its name."""
    hd = vf.line_h(size)
    for (sym, nm), dx in zip((("log T  =", "transfer rate"), ("log w", "vulnerability"), (f"+  log {TB}", "similarity"),
                              ("+  ½ r", "direction")), xs):
        T(x + dx, y, b(sym), cont, size=size)
        T(x + dx, y + hd, nm, cont, color="muted")


# ---------------------------------------------------------------- composition H
def pan(pid, letter, title, x, y, w, h, note=None):
    vf.panel(pid, letter, title, gr(x), gr(y), gc(w), gc(h))
    r = vf.IDS[pid]
    r.update(fill=None, line=vf.C["frame"], lw=LW, dash=False, rnd=2.0)     # Karar: solid hairline, not dashed
    # Karar: sentence case and lowercase letters. Capitals would turn sigma, rho, omega into other symbols in the
    # chart titles, and the text cites (a) to (e)
    low = {pid + "_title": title, pid + "_letter": letter}
    for i, t in low.items():
        vf.IDS[i]["lines"] = [[(t, vf.IDS[i]["lines"][0][0][1])]]
        vf.IDS[i]["ls"] = 0.0
    if note:
        T(x + w - 2.5, y + 3.25, note, pid, color="muted", align="r")


def lay_H():
    vf.reset(STEM, W, 160.0, naming_step=5, naming_kind="harf")
    L, R = 0.5, int((W - 0.5) * 4) / 4
    # A models
    wa, h1 = 89.0, 53.0
    pan("pA", "a", "Trained models", L, .5, wa, h1, "one mark per run")
    card("cA", L + 2.5, 10.0, wa - 5, 41.0, "pA")
    part_models(L + 4.0, 11.0, "cA", 11.0, 31.5, 51.75, rh=11.75)
    # B panels
    xb = L + wa + 1.5
    wb = R - xb
    pan("pB", "b", "Reference panels", xb, .5, wb, h1, "one sheet per CNN")
    cw = gr((wb - 5 - 3) / 3 - .1)
    for i, (nm, img, n, ek, ns) in enumerate(PANEL):
        cx = xb + 2.5 + i * (cw + 1.5)
        c = card(f"cB{i}", cx, 10.0, cw, 41.0, "pB")
        T(cx + 1.0, 11.0, b(nm), c)
        x0, y0, w0, h0 = deste(img, n, cx + 2.5, 17.0, c, 14.0)
        T(cx + 1.0, 41.5, [f"{n} robust CNNs", ek], c, color="muted")
    # C matrices
    y2, h2 = .5 + h1 + 6.5, 47.5
    wc = 71.0
    pan("pC", "c", "Matrices", L, y2, wc, h2, f"log {TB}, CIFAR-10")
    matris(L + 6.0, y2 + 11.5, 33.0, "pC")
    T(L + 43.0, y2 + 10.5, "models per matrix", "pC", color="muted")
    for i, (nm, n) in enumerate((("CIFAR-10", C["NmodCten"]), ("CIFAR-100", C["NmodChun"]), ("ImageNetV2", C["NmodIN"]))):
        T(L + 43.0, y2 + 15.0 + i * 4.25, nm, "pC")
        T(L + wc - 2.5, y2 + 15.0 + i * 4.25, b(str(n)), "pC", align="r")
    for i, (ent, nm) in enumerate((("panel", "panel CNN"), ("xcit", "secondary"))):
        vf.rect(ad("r"), gr(L + 43.25), gr(y2 + 33.5 + i * 4.25), 2.0, 2.0, fill=vf.C[ent], line=None, role="mark", container="pC")
        T(L + 46.5, y2 + 32.5 + i * 4.25, nm, "pC", color="muted")
    T(L + 43.0, y2 + 28.0, "strip colors", "pC", color="muted")
    ok([(L + 22, .5 + h1 + .75), (L + 22, y2 - .75)])
    T(L + 24, .5 + h1 + 1.25, "PGD-10, every model attacks every other", None, color="muted")
    # D registered
    xd = L + wc + 1.5
    wd = R - xd
    pan("pD", "d", "Registered before measurement", xd, y2, wd, h2)
    cw = gr((wd - 5 - 1.5) / 2 - .1)
    for k in range(2):
        cx = xd + 2.5 + k * (cw + 1.5)
        c = card(f"cD{k}", cx, y2 + 9.5, cw, h2 - 12.0, "pD")
        for j in range(4 if k == 0 else 3):
            aile_satir(cx + 1.5, y2 + 10.5 + j * 8.5, k * 4 + j, c)
            if j:
                vf.seg(ad("ay"), (cx + 1.5, y2 + 10.5 + j * 8.5 - .25), (cx + cw - 1.5, y2 + 10.5 + j * 8.5 - .25), vf.C["kural"], LW)
    # E split
    y3, h3 = y2 + h2 + 6.5, 40.0
    pan("pE", "e", "Exact split and contrasts", L, y3, R - L, h3, "per ordered pair, then per model")
    yc, hc = y3 + 9.5, h3 - 12.0
    ws = [34.0, 49.0, 37.0, 0]
    gaps = [13.5, 5.5, 5.5]
    ws[3] = (R - L - 5) - sum(ws) - sum(gaps)
    xs, x = [], L + 2.5
    for w_, g_ in zip(ws, gaps + [0]):
        xs.append(gr(x))
        x += w_ + g_
    ids = [card(f"cE{i}", xs[i], yc, ws[i] - .25, hc, "pE") for i in range(4)]
    T(xs[0] + 1.5, yc + 1, b("Input gradients"), ids[0])
    T(xs[0] + 1.5, yc + 1 + LH, "cosine c, clean images", ids[0], color="muted")
    kosinus(xs[0] + 11.0, yc + 13.5, 9.0, ids[0])
    T(xs[1] + 1.5, yc + 1, b("Exact split per pair"), ids[1])
    T(xs[1] + 1.5, yc + 1 + LH, f"log T = log w + log {TB} + ½ r", ids[1], size=TI)
    for i, (sy, nm, ent) in enumerate((("w", "vulnerability of target", "vul"), (TB, "symmetric similarity", "sym"), ("r", "direction of the pair", "dir"))):
        yy = yc + 11.75 + i * 4.75
        vf.rect(ad("r"), gr(xs[1] + 2.0), gr(yy + 1.0), 2.0, 2.0, fill=vf.C[ent], line=None, role="mark", container=ids[1])
        T(xs[1] + 5.0, yy, b(sy), ids[1])
        T(xs[1] + 9.0, yy, nm, ids[1], color="muted")
    T(xs[2] + 1.5, yc + 1, b("Panel means"), ids[2])
    T(xs[2] + 1.5, yc + 1 + LH, "σ, ρ and ω = log w", ids[2], color="muted")
    ya = serit_sigma(xs[2] + 3.0, yc + 10.5, ws[2] - 6.5, ids[2])
    T(xs[2] + 3.0, ya + .5, "σ, CIFAR-10 runs", ids[2], color="muted")
    T(xs[3] + 1.5, yc + 1, b("Contrasts"), ids[3])
    cubuk(xs[3] + 1.5, yc + 6.0, ws[3] - 4.0, 2.5, ids[3])
    T(xs[3] + 1.5, yc + 9.5, ["source gap", "= symmetric", "+ directional;"], ids[3], color="muted")
    T(xs[3] + 1.5, yc + 9.5 + 3 * LH, "cell contrasts", ids[3], color="muted")
    ym = gr(yc + hc / 2)
    ok([(xs[0] + ws[0] + .5, ym), (xs[1] - .75, ym)])
    T(xs[0] + ws[0] + 6.5, ym - LH - .25, "Mantel", "pE", color="muted", align="c")
    for i in (1, 2):                            # Karar: one arrow form in the figure, no chevrons
        ok([(xs[i] + ws[i], ym), (xs[i + 1] - .25, ym)])
    ok([(L + 22, y2 + h2 + .75), (L + 22, y3 - .75)])
    T(L + 24, y2 + h2 + 1.25, "split-half, log scale", None, color="muted")
    c = "cD1"
    yy = y2 + 10.5 + 25.5
    vf.seg(ad("ay"), (vf.IDS[c]["x"] + 1.5, yy - .25), (vf.IDS[c]["x"] + vf.IDS[c]["w"] - 1.5, yy - .25), vf.C["kural"], LW)
    T(vf.IDS[c]["x"] + 1.5, yy, b("Protocol layer"), c)
    T(vf.IDS[c]["x"] + 1.5, yy + LH, "4 nested sets, h = −log(1 − T)", c, color="muted")
    return y3 + h3 + .5, 5


# ---------------------------------------------------------------- composition P
def pad(letter, title, x, y):
    """P draws no panel: a plain bold letter and a short name in the secondary colour."""
    T(x, y, [[(letter, "sb"), ("  " + title, "r")]], None, size=B)
    vf.note_naming(f"ad_{letter}", "letter")


def lay_P():
    vf.reset(STEM, W, 110.0, naming_step=7, naming_kind="karma")
    pad("a", "Trained models", 1.0, .5)
    part_models(1.5, 7.0, None, 11.0, 31.0, 51.0, rh=12.5, dipnot=False)
    T(1.5, 49.5, f"R32 and V-scr form the seed pair; CIFAR-100: {C['SeedChunR']} + {C['SeedChunV']} runs", None, color="muted")
    xb = 82.0
    pad("b", "Reference panels", xb, .5)
    for i, (nm, img, n, ek, ns) in enumerate(PANEL):
        yy = 8.5 + i * 14.5
        if img:
            vf.image(ad("im"), xb + .5, yy, 11.0, 11.0, IMG[img], border=False)
        T(xb + 14, yy - .75, b(nm), None)
        for j in range(n):
            mark("panel", True, xb + 15.0 + j * 2.5, yy + 5.5, None)
        T(xb + 14, yy + 7.5, f"{n} robust CNNs {ek}".replace(" other models", " others"), None, color="muted")
    xc = 141.0
    pad("c", "Matrices", xc, .5)
    matris(xc + 2.5, 10.0, 28.0, None)
    for i, (nm, n) in enumerate((("CIFAR-10", C["NmodCten"]), ("CIFAR-100", C["NmodChun"]), ("ImageNetV2", C["NmodIN"]))):
        T(xc + 1.0, 39.25 + i * LH, nm, None, color="muted")
        T(xc + 35.0, 39.25 + i * LH, f"{n} models", None, align="r")
    ok([(xb + 46.0, 5.75), (xc - 1.5, 5.75)])
    T(xb + 51.5, 1.25, [[("PGD-10", "i")]], None, align="c")
    vf.note_naming("akis_bc", "flow")
    vf.seg(ad("ay"), (.5, 57.0), (W - .5, 57.0), vf.C["frame"], LW)
    pad("d", "Registered before measurement", 1.0, 59.5)
    for i, (nm, t, d) in enumerate(AILE):
        T(1.5, 66.5 + i * 4.5, b(nm), None)
        T(32.0, 66.5 + i * 4.5, t + (f" · {d}" if d else ""), None, color="muted")
    T(1.5, 66.5 + 7 * 4.5, b("Protocol layer"), None)
    T(32.0, 66.5 + 7 * 4.5, "4 nested sets, h = −log(1 − T)", None, color="muted")
    xe = 87.0
    pad("e", "Exact split and contrasts", xe, 59.5)
    terimler(xe + .5, 67.0, (0, 20.5, 42.0, 66.0), None, size=TI)
    ok([(xe + 15.0, 77.5), (xe + 15.0, 83.5)])
    T(xe + 17.0, 78.5, [[("panel means per model: σ, ρ, ω = log w", "i")]], None)
    ya = serit_sigma(xe + .5, 85.0, 36.0, None)
    T(xe + .5, ya + .5, "σ, CIFAR-10 runs", None, color="muted")
    ok([(xe + 39.5, 90.5), (xe + 46.0, 90.5)])
    cubuk(xe + 48.5, 86.0, 38.0, 2.5, None)
    T(xe + 48.5, 89.5, ["source gap = symmetric", "+ directional part;", "cell contrasts"], None, color="muted")
    T(xe + .5, 103.5, f"Mantel: input-gradient cosine c against {TB}", None, color="muted")
    ok([(xc + 16.5, 52.0), (xc + 16.5, 64.5)])
    T(xc + 14.5, 52.75, [[("split-half, log scale", "i")]], None, align="r")
    return 108.5, 5


# ---------------------------------------------------------------- composition 10
def lay_10():
    vf.reset(STEM, W, 160.0, naming_step=3, naming_kind="rakam")
    xs = 137.0

    def adim(k, title, y):
        bl.ring(f"hk{k}", .5, y, k)
        T(6.5, y, b(title), None, size=TI)

    adim(1, "Train the models, fix the panels", .5)
    card("z1", .5, 7.5, 131.0, 42.0, None, rnd=.25)
    part_models(2.5, 8.5, "z1", 11.0, 31.0, 51.0, rh=11.5, dipnot=False)
    for i, (nm, img, n, ek, ns) in enumerate(PANEL):
        yy = 9.5 + i * 13.25
        if img:
            vf.image(ad("im"), 84.0, yy, 11.0, 11.0, IMG[img], container="z1", border=False)
        T(97.5, yy - .5, b(nm), "z1")
        T(97.5, yy - .5 + LH, [f"{n} robust CNNs", ek], "z1", color="muted")
    ok([(66, 50.5), (66, 56.0)])
    T(68, 51.0, "PGD-10", None, color="muted")
    adim(2, "Measure every ordered pair", 57.0)
    card("z2", .5, 64.0, 131.0, 38.0, None, rnd=.25)
    matris(5.5, 68.0, 32.0, "z2")
    T(44, 67, b(f"log {TB}, CIFAR-10"), "z2")
    for i, (nm, n) in enumerate((("CIFAR-10", C["NmodCten"]), ("CIFAR-100", C["NmodChun"]), ("ImageNetV2", C["NmodIN"]))):
        T(44, 73 + i * 4.25, nm, "z2", color="muted")
        T(84, 73 + i * 4.25, f"{n} models", "z2", align="r")
    ok([(66, 103.0), (66, 108.5)])
    T(68, 103.5, "split-half, log scale", None, color="muted")
    adim(3, "Split each rate exactly, then average", 109.5)
    card("z3", .5, 116.5, 131.0, 34.0, None, rnd=.25)
    terimler(3.0, 118.5, (0, 22.0, 45.0, 70.0), "z3", size=TI)
    ya = serit_sigma(3.0, 130.5, 56.0, "z3")
    T(3.0, ya + .5, "σ of the CIFAR-10 runs", "z3", color="muted")
    cubuk(70.0, 131.5, 50.0, 2.5, "z3")
    T(70.0, 135.0, ["source gap = symmetric + directional", "part; cell contrasts"], "z3", color="muted")
    y = .5
    T(xs, y, b("Registered before"), None, size=TI)
    T(xs, y + vf.line_h(TI), b("measurement"), None, size=TI)
    y += 2 * vf.line_h(TI) + 2
    for nm, t, d in AILE + [("Protocol layer", "4 nested sets,", "h = −log(1 − T)")]:
        T(xs, y, b(nm), None)
        ln = [t] + ([d] if d else [])
        T(xs, y + LH, ln, None, color="muted")
        y += LH * (1 + len(ln)) + 2.0
    T(xs, y, b("Seed pair"), None)
    T(xs, y + LH, ["R32 and V-scr;", f"CIFAR-100: {C['SeedChunR']} + {C['SeedChunV']} runs"], None, color="muted")
    return 151.5, 4


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    lo, hi = matris_png()
    h, npan = {"H": lay_H, "P": lay_P, "10": lay_10}[NO]()
    vf.PAGE_H = vf.snap_page(gc(h)) if hasattr(vf, "snap_page") else gc(h)
    rep = vf.run()
    iss = (rep.get("preflight") or {}).get("issues") or []
    if rep["verdict"] != "PASS":
        print(rep["verdict"], len(iss))
        for i in iss[:60]:
            print("  -", i)
        return 0 if rep["verdict"] == "PREFLIGHT-ONLY" else 1
    vf.write_fig_manifest("An adversarially trained pair and a two-by-two design are measured against fixed panels "
                          "of robust CNNs, and every transfer rate splits exactly into vulnerability, similarity "
                          "and direction.", kind="double", panels=npan,
                          n_exempt_reason="run and model counts are printed in place")
    mp = Path(vf.OUT_DIR) / f"{STEM}.fig.json"
    m = json.loads(mp.read_text(encoding="utf-8"))
    m["sablon"] = "yontem_semasi"
    m["surec_zinciri"] = True
    if NO == "P":
        m["denge_muafiyet"] = {"ic_ice_derinlik": "style P draws no nested boxes, depth 1 to 2 by its own rule"}
    _v3.yaz(mp, json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    D = []
    for k, v in C.items():
        f = {"NmodCten": IC.M10, "NmodChun": IC.M100, "NmodIN": IC.M8, "PairsIN": IC.J8}.get(
            k, IC.HT100 if "Chun" in k else IC.HT8 if k.endswith("IN") and k != "SeedVin" and k != "SeedRin" else IC.HT10)
        D.append(_v3.deger(k, v, f, "len(modeller_ortak)" if k.startswith("Nmod") else
                           "len(b2.F_B2.K-a.ciftler)" if k == "PairsIN" else "count over modeller.<m>.{hucre, birincil_panel, ikincil_panel}",
                           "count, equal to the reference-sheet line in foy_karsilastirmasi"))
    D.append(_v3.deger("ImageNetV2 models outside the robust CNN panel", OTHER_IN, IC.M8, "len(modeller_ortak)", "NmodIN - PanelIN"))
    for c, vs in SIG.items():
        for m_, v in [(m, MT[m]["yari_log"]["sigma"]) for m in MT if HUC.get(m) == c]:
            D.append(_v3.deger(f"sigma mark {m_}", v, J4, f"b4.model_tablosu.{m_}.yari_log.sigma", "position on the strip, no number printed"))
    D.append(_v3.deger("split bar: symmetric share of the source gap", Q, J2, "b2.F_B2.K-a.sinama.ort", "bar length only, no number printed"))
    D.append(_v3.deger("matrix thumbnail grey range", [lo, hi], IC.M10, "log_tau_matrisi (20 x 20, off-diagonal)",
                       "linear grey 236 to 60; groups ordered V-scr, V-IN, R224-scr, R224-IN, R32, panel, secondary"))
    for k in IMG:
        D.append(_v3.deger(f"{k} test images", [0, 1, 2, 3], IC.GORUNTU[k][0], "b'data'[0:4]",
                           f"2x2 mosaic, existing file paper/figures/visio/_onizleme_img/{k}_test_0-3.png"))
    _v3.kanit(STEM, vf.OUT_DIR, NO, D, FOY, f"{_v3.V3}/fig_study_overview.py --uslup {NO}", {"okunan_anahtarlar": OKUNAN})
    _v3.ajan(STEM, vf.OUT_DIR, 3,
             gercek_goruntu=(True, "real CIFAR test images and the measured matrix raster"))
    print("PASS", STEM, h)
    return 0


if __name__ == "__main__":
    sys.exit(main())
