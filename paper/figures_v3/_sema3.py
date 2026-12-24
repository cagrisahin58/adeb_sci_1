#!/usr/bin/env python
"""Shared drawing helpers of the v3 schematics (Visio engine, style H, paper palette)."""
import json
import sys
from pathlib import Path

import _v3
from _v3 import gr, gc

sys.stdout.reconfigure(encoding="utf-8")
vf, U = _v3.visio_basla("H")
import bilesenler as bl  # noqa: E402
import konsey_ortak as K  # noqa: E402

S, B, TI = vf.SMALL, vf.BODY, vf.TITLE
W, W1 = vf.page_width("double"), vf.page_width("single")
LH = vf.line_h(S)
LW, LV = vf.LW["normal"], vf.LW["vurgu"]     # two printable steps: 0.4 and 0.6 pt print alike on the 120 dpi lattice, 1.2 pt prints apart
OUT = Path(vf.OUT_DIR)
N = [0]
BAZ = 0.985     # baseline of the first line, in em below the text box top (measured on the printed PDF)
TB = "\u03c4\u0304"
D_ = _v3.deger


def ad(p="t"):
    N[0] += 1
    return f"{p}{N[0]}"


def gf(v):
    return int(v / 0.25 + 1e-9) * 0.25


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
    elif ent == "cnn_cift":
        import math
        vf.poly(ad("m"), [(cx + d * .54 * math.sin(t), cy - d * .54 * math.cos(t)) for t in [i * 2 * math.pi / 5 for i in range(6)]], **kw)
    elif ent == "panel":
        vf.rect(ad("m"), cx - d * .42, cy - d * .42, d * .84, d * .84, rnd=0, grid=False, **kw)
    else:
        vf.oval(ad("m"), cx - d * .46, cy - d * .46, d * .92, d * .92, grid=False, **kw)


def marks(ent, dolu, n, x, y, cont, step=2.75):
    for i in range(n):
        mark(ent, dolu, x + 1.1 + i * step, y, cont)


def card(pid, x, y, w, h, cont, tint="kart", rnd=1.25):
    f, e = vf.tint_of(tint)
    vf.rect(pid, gr(x), gr(y), gc(w), gc(h), fill=f, line=e, lw=LW, rnd=rnd, role="container", ctype="box", container=cont)
    return pid


def ok(pts, dash=False, lw=None):
    pts = [(gr(a), gr(c)) for a, c in pts]
    for i in range(len(pts) - 1):
        vf.seg(ad("ok"), pts[i], pts[i + 1], vf.C["arrow"], lw or LV, arrow=i == len(pts) - 2, dash=dash)


def yigin(ent, x, y, cont):
    """The one pictorial 3D glyph of a model: a transformer keeps its width, a ResNet narrows."""
    if ent == "vit":
        return bl.iso_stack(ad("s"), gr(x), gr(y), 4, 1.0, 5.0, 5.5, 0.9, "m_vit", axis="w", container=cont)["bbox_mm"]
    x0, r = x, None
    for i, h in enumerate((6.0, 4.75, 3.5)):
        r = bl.iso_box(ad("s"), gr(x0), gr(y + (6.0 - h) * .62), 1.0 + .35 * i, h * .75, h, f"m_{ent}", container=cont)["bbox_mm"]
        x0 = r[0] + r[2] + 0.35
    return r



def cip(x, y, s, cont, tint=None, vurgu=False, w=None, kalin=True):
    """A small name chip (hypothesis, block, date); returns its right edge."""
    t = [[(s, "sb" if kalin else "r")]]
    ti = tw(t)
    ww = max(w or 0, gc(ti + 1.0))
    f, e = vf.tint_of(tint) if tint else ("FFFFFF", vf.C["vurgu"] if vurgu else vf.C["frame"])
    p = ad("cip")
    vf.rect(p, gr(x), gr(y), ww, 5.0, fill=f, line=e, lw=LW, rnd=0.75, role="container", ctype="pill", container=cont)
    T(gr(x) + gf((ww - ti) / 2), gr(y) + 0.5, t, p, color="vurgu" if vurgu else "ink", w=ti)
    return gr(x) + ww


def numara(k, x, y, d=5.0):
    """A numbered link: a filled circle in the one warm accent."""
    p = ad("no")
    vf.oval(p, gr(x), gr(y), d, d, fill=vf.C["vurgu"], line=None, role="container", ctype="badge")
    vf.text(ad(), gr(x), gr(y), d, d, [[(str(k), "sb")]], size=S, color="FFFFFF", align="c", valign="m", container=p)


def cizgi(pts, c=None, dash=False, lw=None):
    for i in range(len(pts) - 1):
        vf.seg(ad("ln"), pts[i], pts[i + 1], c or vf.C["frame"], lw or LW, dash=dash)


def kare(x, y, w, h, c, cont, cizgi_=None):
    vf.rect(ad("r"), x, y, w, h, fill=c, line=cizgi_, lw=LW, rnd=0, role="mark", container=cont, grid=False)


def pan(pid, letter, title, x, y, w, h, note=None):
    """A lettered panel of style H; solid hairline, sentence case, lowercase letter (or a letterless strip)."""
    if letter:
        vf.panel(pid, letter, title, gr(x), gr(y), gc(w), gc(h))
        low = {pid + "_title": title, pid + "_letter": letter}
        for i, t in low.items():
            vf.IDS[i]["lines"] = [[(t, vf.IDS[i]["lines"][0][0][1])]]
            vf.IDS[i]["ls"] = 0.0
    else:
        bl.panel(pid, title, gr(x), gr(y), gc(w), gc(h), naming="strip")
        vf.IDS[pid + "_title"]["lines"] = [[(title, vf.IDS[pid + "_title"]["lines"][0][0][1])]]
        vf.IDS[pid + "_title"]["ls"] = 0.0
    vf.IDS[pid].update(fill=None, line=vf.C["frame"], lw=LW, dash=False, rnd=2.0)
    if note:
        T(x + w - 2.5, y + 3.25, note, pid, color="muted", align="r", w=tw(note) + .5)


def bitir(stem, h, kind, mesaj, npan, deg, foy, altyazi, sablon="yontem_semasi", goruntu=0, ek=None, muaf=None, **ajan):
    n = len(altyazi.split())
    if n > 60:
        raise SystemExit(f"{stem}: caption {n} words")
    vf.PAGE_H = vf.snap_page(gc(h))
    rep = vf.run()
    iss = (rep.get("preflight") or {}).get("issues") or []
    png = OUT / f"{stem}.png"
    if png.stat().st_size > 1024 * 1024:                    # the repository keeps no file over 1 MiB; the vector files are untouched
        import fitz
        from PIL import Image
        with fitz.open(str(OUT / f"{stem}.pdf")) as doc:              # a clean render of the same PDF at 450 dpi, no colour reduction
            x = doc[0].get_pixmap(dpi=450)
        Image.frombytes("RGB", (x.width, x.height), x.samples).save(png, optimize=True, dpi=(450, 450))
        print(f"{stem}.png: 450 dpi, {png.stat().st_size} bytes")
    if rep["verdict"] != "PASS":
        print(stem, rep["verdict"], len(iss), f"h={h}")
        for i in iss[:40]:
            for q_ in __import__("re").findall(r"text (t\d+)", i):
                print("   ", q_, vf.IDS[q_]["lines"], vf.IDS[q_].get("x"), vf.IDS[q_].get("w"))
            print("  -", i[:200])
        return
    vf.write_fig_manifest(mesaj, kind=kind, panels=npan, n_exempt_reason=muaf or "a design schematic prints its counts in place")
    mp = OUT / f"{stem}.fig.json"
    m = json.loads(mp.read_text(encoding="utf-8"))
    m.update(sablon=sablon, altyazi_taslagi=altyazi, **(ek or {}))
    m["entities"] = _v3.varliklar(stem, OUT)
    _v3.yaz(mp, json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    _v3.kanit(stem, OUT, "H", deg, foy, f"{_v3.V3}/sema_sekilleri.py {stem}")
    _v3.ajan(stem, OUT, goruntu, **ajan)
    print(f"PASS {stem} h={h} caption {n} words evidence {len(deg)}")
