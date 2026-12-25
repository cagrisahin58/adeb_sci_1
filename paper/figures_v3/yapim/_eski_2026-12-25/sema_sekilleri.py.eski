#!/usr/bin/env python
"""The six v3 schematics (Visio), one function per build stem.

    python -B -X utf8 paper/figures_v3/sema_sekilleri.py <stem> [--check]

study_overview, design_recipe, decomposition_schematic, panel_members, registry_map, prereg_chain. Data rules
are the v1 ones, imported read-only (_v3.sema_v1, _icerik_study_overview); the second addendum comes from
paper/figures_v3/veri/ek_curutme.json (_ek_veri.py).
"""
import math
from datetime import datetime, timedelta

from _sema3 import *  # noqa: F401,F403
from _sema3 import D_, _v3
import _icerik_study_overview as IC

EKJ = f"{_v3.V3}/veri/ek_curutme.json"
MANJ, J4, J2 = IC.M10, "results/q1/konsey_ayrisim_b4.json", "results/q1/konsey_ayrisim_b2.json"
TMJ = "results/q1/konsey_b4_matris/transfer_matrix.json"
VAR = Path(_v3.V3) / "yapim" / "varlik"
IMG = {k: str(Path(f"{_v3.ROOT}/paper/figures/visio/_onizleme_img/{k}_test_0-3.png")) for k in ("cifar10", "cifar100")}
GRUP = [("V-scr", "vit"), ("V-IN", "vit"), ("R224-scr", "r224"), ("R224-IN", "r224"), ("C1-R32", "r32"), ("panel", "panel"), ("ikincil_panel", "xcit")]
PAL = _v3.palet_ham()
ISI = [PAL["fills"][f"isi_{i}"][0].lstrip("#") for i in range(1, 6)]


def matris_png():
    """The measured CIFAR-10 log tau-bar matrix as a raster in the lilac ramp; returns (low, high, cells per group)."""
    import numpy as np
    from PIL import Image
    J = K.load_json(MANJ)
    huc = {m: v["hucre"] for m, v in K.dig(K.load_json(IC.HT10), "modeller").items()}
    mods, M = J["modeller_ortak"], np.array(J["log_tau_matrisi"])
    o = [i for h, _ in GRUP for i, m in enumerate(mods) if huc[m] == h]
    M = M[np.ix_(o, o)]
    ko = ~np.eye(len(o), dtype=bool)
    lo, hi = float(M[ko].min()), float(M[ko].max())
    st = np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in ISI], float)
    t = np.clip((M - lo) / (hi - lo), 0, 1)
    rgb = np.stack([np.interp(t, np.linspace(0, 1, 5), st[:, c]) for c in range(3)], -1)
    rgb[~ko] = 255
    Image.fromarray(np.kron(rgb, np.ones((60, 60, 1))).round().astype("uint8")).save(VAR / "log_tau_v3.png")
    r = np.interp(np.linspace(1, 0, 600), np.linspace(0, 1, 5), st[:, 0]), np.interp(np.linspace(1, 0, 600), np.linspace(0, 1, 5), st[:, 1]), np.interp(np.linspace(1, 0, 600), np.linspace(0, 1, 5), st[:, 2])
    Image.fromarray(np.repeat(np.stack(r, -1)[:, None, :], 60, 1).round().astype("uint8")).save(VAR / "rampa_v3.png")
    return lo, hi, [(e, sum(1 for m in huc if huc[m] == h)) for h, e in GRUP]


def yol(p):
    return str(Path(f"{_v3.ROOT}/{(VAR / p).as_posix()}"))


def matris_T_png():
    """The measured CIFAR-10 rates T(i, j) in % (row source, column target), with the white-box rates w on the diagonal."""
    import numpy as np
    from PIL import Image
    R_ = K.dig(K.load_json(TMJ), "results")
    huc = {m: v["hucre"] for m, v in K.dig(K.load_json(IC.HT10), "modeller").items()}
    mods = K.load_json(MANJ)["modeller_ortak"]
    o = [m for h, _ in GRUP for m in mods if huc[m] == h]
    M = np.array([[R_[f"{a}->{c}"]["cond_fooling"] for c in o] for a in o], float)
    lo, hi = float(M.min()), float(M.max())
    st = np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in ISI], float)
    renkle = lambda t: np.stack([np.interp(t, np.linspace(0, 1, 5), st[:, c]) for c in range(3)], -1)  # noqa: E731
    Image.fromarray(np.kron(renkle((M - lo) / (hi - lo)), np.ones((60, 60, 1))).round().astype("uint8")).save(VAR / "T_v3.png")
    Image.fromarray(np.repeat(renkle(np.linspace(0, 1, 600))[None, :, :], 75, 0).round().astype("uint8")).save(VAR / "rampa_yatay_v3.png")
    i, j = o.index("ResNet18_AT_s1001"), o.index("ViT_Tiny_AT_s2001")
    assert (i, j) == (9, 0), (i, j)
    return lo, hi, [(e, sum(1 for m in huc if huc[m] == h)) for h, e in GRUP], [float(M[i, j]), float(M[j, i]), float(M[i, i]), float(M[j, j])]


def matris(x, y, s, cont, gruplar, dosya="log_tau_v3.png"):
    vf.image(ad("im"), gr(x), gr(y), s, s, yol(dosya), container=cont, border=False)
    n = sum(c for _, c in gruplar)
    st, i = s / n, 0
    for e, c in gruplar:
        kare(x + i * st + .1, y - 1.75, c * st - .2, 1.25, vf.C[e], cont)
        kare(x - 1.75, y + i * st + .1, 1.25, c * st - .2, vf.C[e], cont)
        i += c


# ================================================================== 1
def study_overview():
    C, FOY, _ = IC.sayilar()
    other = C["NmodIN"] - C["PanelIN"]
    lo, hi, gl = matris_png()
    MT = K.dig(K.load_json(J4), "b4.model_tablosu")
    HUC = {m: v["hucre"] for m, v in K.dig(K.load_json(IC.HT10), "modeller").items()}
    SIG = {c: {m: MT[m]["yari_log"]["sigma"] for m in MT if HUC.get(m) == c} for c, _ in GRUP[:5]}
    Q = K.dig(K.load_json(J2), "b2.F_B2.K-a.sinama.ort")
    nimg = K.dig(K.load_json(_v3.sema_v1("prereg_chain").SRC), "matrisler.B8.n_goruntu")
    vf.reset("study_overview", W, 165.0, naming_step=5, naming_kind="harf")
    L, R = .5, gf(W - .5)
    # a -------------------------------------------------------------- trained models, one card per architecture
    wa, h1 = 89.0, 47.0
    pan("pA", "a", "Trained models", L, .5, wa, h1, "one mark per run")
    x1, x2 = 34.0, 55.75
    T(L + x1, 8.75, "from scratch", "pA", color="muted")
    T(L + x2, 8.75, "ImageNet init.", "pA", color="muted")
    for i, (ent, nm, sub, tint, hc) in enumerate((("vit", "ViT-Tiny", "transformer", "k_vit", [("V-scr", "SeedVscr", 0), ("V-IN", "SeedVin", 1)]),
                                                  ("r224", "ResNet-18", "224 pipeline", "k_cnn", [("R224-scr", "SeedRscr", 0), ("R224-IN", "SeedRin", 1)]),
                                                  ("r32", "ResNet-18", "CIFAR stem", "k_cnn", [("R32", "SeedRtt", 0)]))):
        y = 13.25 + i * 10.75
        c = card(f"cA{i}", L + 2.5, y, wa - 5, 10.0, "pA", tint)
        yigin(ent, L + 4.0, y + 1.25, c)
        T(L + 15.0, y + 1.0, b(nm), c)
        T(L + 15.0, y + 1.0 + LH, sub, c, color="muted")
        for (hn, key, dolu), xc in zip(hc, (x1, x2)):
            T(L + xc, y + 1.0, b(hn), c)
            marks(ent, dolu, C[key], L + xc, y + 1.0 + LH * 1.5, c, step=2.6)
        if ent == "r32":
            T(L + x2, y + 1.0, ["seed pair with V-scr,", f"CIFAR-100: {C['SeedChunR']} + {C['SeedChunV']} runs"], c, color="muted")
    # b -------------------------------------------------------------- panels
    xb = L + wa + 1.5
    wb = R - xb
    pan("pB", "b", "Reference panels", xb, .5, wb, h1, "one sheet per CNN")
    cw = gf((wb - 5 - 3) / 3)
    for i, (nm, img, n, ek) in enumerate((("CIFAR-10", "cifar10", C["PanelCten"], "+ XCiT-S12"), ("CIFAR-100", "cifar100", C["PanelChun"], f"+ {C['SecChun']} secondary"),
                                          ("ImageNetV2", None, C["PanelIN"], f"+ {other} others"))):
        cx = xb + 2.5 + i * (cw + 1.5)
        c = card(f"cB{i}", cx, 9.25, cw, h1 - 11.25, "pB", "k_veri")
        T(cx + 1.25, 10.25, b(nm), c)
        if img:
            bl.iso_stack(ad("d"), gr(cx + 2.75), 15.0, n, 14.5, .8, 14.5, 1.0, "m_panel", axis="d", container=c, front_image=IMG[img])
        else:
            # no ImageNetV2 photograph is cleared for print: the input frame with its side, and one square per CNN
            fx, fy = gr(cx + 5.5), 15.5
            vf.rect(ad("r"), fx, fy, 13.5, 13.5, fill="FFFFFF", line=vf.C["muted"], lw=LW, rnd=0, role="container", ctype="card", container=c)
            fr = vf.SCENE[-1]["id"]
            T(fx + 6.75, fy + 2.5, [f"{nimg:,}", "images"], fr, align="c")
            ok([(fx, fy + 15.25), (fx + 13.5, fy + 15.25)], lw=LW)        # a dimension arrow, not a flow
            T(fx + 6.75, fy + 15.5, "224 px", c, color="muted", align="c")
        T(cx + 1.25, h1 - 10.75, [f"{n} robust CNNs", ek], c, color="muted")
    # links 1: both panels feed the matrices
    y2 = .5 + h1 + 8.5
    ym = .5 + h1 + 3.0
    xo = L + 20.0
    cizgi([(xo + 24, .5 + h1 + .5), (xo + 24, ym)], vf.C["arrow"], lw=LV)
    cizgi([(xb + 40, .5 + h1 + .5), (xb + 40, ym), (xo, ym)], vf.C["arrow"], lw=LV)
    ok([(xo, ym), (xo, y2 - .5)])
    numara(1, xo + 2.0, ym + .4, 4.75)
    T(xo + 7.75, ym + .75, "PGD-10, every model attacks every other", None, color="muted")
    # c -------------------------------------------------------------- matrices
    wc, h2 = 75.0, 52.0
    pan("pC", "c", "Matrices", L, y2, wc, h2, "log similarity, CIFAR-10")
    s = 36.0
    mx, my = L + 5.0, y2 + 12.0
    matris(mx, my, s, "pC", gl)
    vf.image(ad("im"), gr(mx + s + 1.5), gr(my), 2.0, s, yol("rampa_v3.png"), container="pC", border=False)
    T(mx + s + 4.0, my - .75, f"{hi:.2f}".replace("-", "−"), "pC")
    T(mx + s + 4.0, my + s - 3.5, f"{lo:.2f}".replace("-", "−"), "pC")
    xk = mx + s + 13.0
    T(wc - 2.0, my - 1.5, "models", "pC", color="muted", align="r")
    for i, (nm, n) in enumerate((("CIFAR-10", C["NmodCten"]), ("CIFAR-100", C["NmodChun"]), ("ImageNetV2", C["NmodIN"]))):
        T(xk - 1.5, my + 2.75 + i * LH, nm, "pC") if False else None
    for i, (nm, n) in enumerate((("C10", C["NmodCten"]), ("C100", C["NmodChun"]), ("IN-V2", C["NmodIN"]))):
        T(xk, my + 2.75 + i * LH, nm, "pC")
        T(wc - 2.0, my + 2.75 + i * LH, b(str(n)), "pC", align="r")
    for i, (e, nm) in enumerate((("vit", "ViT"), ("r224", "R224"), ("r32", "R32"), ("panel", "panel"), ("xcit", "secondary"))):
        yy = my + 17.0 + i * LH
        kare(gr(xk), gr(yy + 1.0), 2.0, 2.0, vf.C[e], "pC")
        T(xk + 3.25, yy, nm, "pC", color="muted")
    # d -------------------------------------------------------------- registration, with dates and names as chips
    xd = L + wc + 1.5
    wd = R - xd
    pan("pD", "d", "Registered before measurement", xd, y2, wd, h2, "frozen on")
    KAY = [("29 Oct", [("Panel", ["K-a", "K-b", "K-c"]), ("Two-by-two", ["H1", "H2", "H3"])], [("Attack side", ["B5"]), ("Masking", ["B6"])]),
           ("30 Oct", [("Replication", ["K-a", "K-b", "K-c"]), ("Gradient", ["H10", "H10k"])], None),
           ("8 Nov", [("Second addendum", ["A", "B", "C1", "C2", "D", "G"])], [("", ["B1-09", "B1-18"])])]
    y = y2 + 9.25
    for i, (tar, s1, s2) in enumerate(KAY):
        hc = 12.0 if s2 else 6.75
        c = card(f"cD{i}", xd + 2.5, y, wd - 5, hc, "pD", "k_kayit")
        cip(xd + 4.0, y + .9, tar, c, vurgu=True, w=13.5)
        for r_, sat in enumerate(x for x in (s1, s2) if x):
            xx = xd + 19.5
            for nm, cl in sat:
                yy = y + .9 + r_ * 5.6
                if nm:
                    ww, _ = T(xx, yy + .5, nm, c)
                    xx += ww + .5
                elif i == 2:
                    xx += tw("Second addendum") + .5
                for q in cl:
                    xx = cip(xx, yy, q, c) + .75
                xx += 2.0
        if i == 1:
            pass
        y += hc + 1.25
    c = card("cD3", xd + 2.5, y, wd - 5, y2 + h2 - 2.0 - y, "pD", "k_veri")
    T(xd + 4.0, y + .75, [[("Descriptive only: ", "sb"), ("ImageNetV2 panel, four nested", "r")], "conditioning sets"], c) if y2 + h2 - 2.5 - y > 9.5 else \
        T(xd + 4.0, y + 1.0, [[("Descriptive: ", "sb"), ("ImageNetV2, four conditioning sets", "r")]], c)
    # link 2
    y3 = y2 + h2 + 7.0
    ok([(xo, y2 + h2 + .5), (xo, y3 - .5)])
    numara(2, xo + 2.0, y2 + h2 + 1.0, 4.75)
    T(xo + 7.75, y2 + h2 + 1.35, "split-half estimate, log scale", None, color="muted")
    # e -------------------------------------------------------------- the analysis chain
    h3 = 42.0
    pan("pE", "e", "Exact split and contrasts", L, y3, R - L, h3, "per ordered pair, then per model")
    yc, hc = y3 + 9.25, h3 - 11.5
    ws, gaps = [28.5, 47.0, 42.5, 0], [13.5, 8.0, 8.0]
    ws[3] = gf(R - L - 5 - sum(ws) - sum(gaps))
    xs, x = [], L + 2.5
    for w_, g_ in zip(ws, gaps + [0]):
        xs.append(gr(x))
        x += w_ + g_
    ids = [card(f"cE{i}", xs[i], yc, ws[i], hc, "pE", t) for i, t in enumerate(("k_veri", "k_coz", "k_coz", "k_coz"))]
    T(xs[0] + 1.25, yc + 1, b("Input gradients"), ids[0])
    T(xs[0] + 1.25, yc + 1 + LH, "cosine c, clean", ids[0], color="muted")
    ks, ox, oy = 11.0, xs[0] + 8.0, yc + 24.5
    vf.seg(ad("k"), (ox, oy), (ox + ks * 1.15, oy), vf.C["vit"], LW, arrow=True)
    vf.seg(ad("k"), (ox, oy), (ox + ks * .75, oy - ks * .85), vf.C["r224"], LW, arrow=True)
    p = [(ox + .5 * ks * math.cos(t), oy - .5 * ks * math.sin(t)) for t in [i * math.radians(48.6) / 6 for i in range(7)]]
    cizgi(p, vf.C["muted"])
    T(xs[1] + 1.25, yc + 1, b("Exact split per pair"), ids[1])
    T(xs[1] + 1.25, yc + 1 + LH, f"log T = log w + log {TB} + ½ r", ids[1], size=B)
    for i, (sy, nm, ent) in enumerate((("w", "vulnerability of target", "vul"), (TB, "symmetric similarity", "sym"), ("r", "direction of the pair", "dir"))):
        yy = yc + 11.75 + i * 4.75
        kare(gr(xs[1] + 1.5), gr(yy + 1.0), 2.0, 2.0, vf.C[ent], ids[1])
        T(xs[1] + 4.75, yy, b(sy), ids[1])
        T(xs[1] + 8.25, yy, nm, ids[1], color="muted")
    T(xs[2] + 1.25, yc + 1, b("Panel means per model"), ids[2])
    T(xs[2] + 1.25, yc + 1 + LH, "σ, ρ and ω; here σ of 12 runs", ids[2], color="muted")
    lo_, hi_, xa, wa_ = -1.05, -.58, xs[2] + 3.0, ws[2] - 6.0
    px = lambda v: xa + (v - lo_) / (hi_ - lo_) * wa_  # noqa: E731
    for j, (cells, ent) in enumerate(((("V-scr", "V-IN"), "vit"), (("R224-scr", "R224-IN"), "r224"), (("C1-R32",), "r32"))):
        for cc in cells:
            for q_, v in enumerate(SIG[cc].values()):               # runs of a cell are staggered across the value axis only
                mark(ent, cc.endswith("IN"), px(v), yc + (11.9, 16.65, 21.35)[j] + ((q_ - (len(SIG[cc]) - 1) / 2) * 1.6 if ent != "r224" else (2 * q_ + (cc == "R224-IN") - 1.5) * 1.25), ids[2], d=1.3)
    ya = gr(yc + 24.25)
    cizgi([(xa, ya), (xa + wa_, ya)], vf.C["ink"])
    for t in (-1.0, -.8, -.6):
        cizgi([(px(t), ya), (px(t), ya + 1.0)], vf.C["ink"])
        T(px(t), ya + 1.25, f"−{abs(t):.1f}", ids[2], align="c")
    T(xs[3] + 1.25, yc + 1, b("Contrasts"), ids[3])
    T(xs[3] + 1.25, yc + 1 + LH, "source gap G", ids[3], color="muted")
    bw = ws[3] - 3.0
    kare(xs[3] + 1.5, yc + 10.5, bw * Q - .15, 3.0, vf.C["sym"], ids[3])
    kare(xs[3] + 1.5 + bw * Q + .15, yc + 10.5, bw * (1 - Q) - .15, 3.0, vf.C["dir"], ids[3])
    T(xs[3] + 1.25, yc + 14.25, [[(f"{Q:.3f}", "sb")]], ids[3], color="vurgu")
    T(xs[3] + 1.25, yc + 14.25 + LH, ["symmetric,", "rest direction"], ids[3], color="muted")
    yy = gr(yc + hc / 2)
    cizgi([(xs[0] + ws[0] + .5, yy), (xs[1] - .5, yy)], vf.C["muted"], dash=True)
    T(xs[0] + ws[0] + 7.0, yy - LH - .25, "Mantel", "pE", color="muted", align="c")
    T(xs[0] + ws[0] + 7.0, yy + .5, "against", "pE", color="muted", align="c")
    for i in (1, 2):
        ok([(xs[i] + ws[i] + .25, yy), (xs[i + 1] - .25, yy)])
        numara(i + 2, xs[i] + ws[i] + 1.5, yy - 5.75, 4.75)
        vf.SCENE[-2]["container"] = "pE"
    D = []
    for k, v in C.items():
        fl = IC.HT100 if "Chun" in k else IC.HT8 if k in ("PanelIN", "SecIN", "TransIN", "UnpairedIN", "PairsIN", "NmodIN") else IC.HT10
        fl = {"NmodCten": IC.M10, "NmodChun": IC.M100, "NmodIN": IC.M8, "PairsIN": IC.J8}.get(k, fl)
        D.append(D_(k, v, fl, "len(modeller_ortak)" if k.startswith("Nmod") else "count over modeller.<m>.{hucre, birincil_panel, ikincil_panel}", "count, equal to the sheet line in foy_karsilastirmasi"))
    D += [D_("ImageNetV2 models outside the CNN panel", other, IC.M8, "len(modeller_ortak)", "NmodIN minus PanelIN"),
          D_("ImageNetV2 images", nimg, "results/q1/konsey_zaman_cizelgesi.json", "matrisler.B8.n_goruntu", "read as stored"),
          D_("similarity range of the matrix", [lo, hi], IC.M10, "log_tau_matrisi, off-diagonal minimum and maximum", "colour bar ends"),
          D_("symmetric share of the source gap", Q, J2, "b2.F_B2.K-a.sinama.ort", "seed mean, printed with three decimals", 1587)]
    D += [D_(f"sigma {m}", v, J4, f"b4.model_tablosu.{m}.yari_log.sigma", "position on the printed axis") for c_ in SIG.values() for m, v in c_.items()]
    D += [D_(f"{k} test images", [0, 1, 2, 3], IC.GORUNTU[k][0], "b'data'[0:4]", "2x2 mosaic, pixel repetition") for k in IMG]
    E = json.loads(Path(EKJ).read_text(encoding="utf-8"))
    D += [D_("freeze dates", ["2026-10-29", "2026-10-30"], "results/q1/konsey_zaman_cizelgesi.json", "dondurma.on_kayit, dondurma.ek_on_kayit", "commit dates"),
          D_("second addendum freeze", E["dondurma"]["zaman"], EKJ, "dondurma.zaman", E["dondurma"]["kaynak"])]
    bitir("study_overview", y3 + h3 + .75, "double", "A trained pair and a two-by-two design are measured against fixed CNN panels, and every transfer rate splits exactly into "
          "vulnerability, similarity and direction under registered rules.", 5, D, FOY,
          "Study overview. (a) Trained models: open marks from scratch, filled ImageNet; (b) Reference panels: robust CNNs per data set. (c) Matrices: measured "
          "CIFAR-10 similarity, edge strips color the family; (d) Registered before measurement: tests by freeze date (2026). (e) Exact split and contrasts: "
          "from pairs to panel means to contrasts, compared with input gradients.", goruntu=4,
          gercek_goruntu=(True, "real CIFAR test images and the measured similarity matrix"), ek={"surec_zinciri": True})


# ================================================================== 2
def design_recipe():
    DR = _v3.sema_v1("design_recipe")
    foy, _ = DR.foy_checks()
    st, num = DR.stage, DR.num
    C = "C1-R32"
    vf.reset("design_recipe", W, 80.0, naming_step=4, naming_kind="renk")
    L, R = .5, gf(W - .5)
    cw = 42.0
    xc = [L + 24.5, L + 24.5 + cw + 1.5]
    T(xc[0] + .5, .75, "from scratch", None, color="muted")
    T(xc[1] + .5, .75, "ImageNet init.", None, color="muted")
    ep = {c: int(st(c, "temiz", "epok_bayragi")) for c in ("V-scr", "V-IN", "R224-scr", "R224-IN", C)}
    D = []

    def hucre(x, y, w, c, ent, dolu, ad_, cont_tint):
        p = card(ad("h"), x, y, w, 20.0, None, cont_tint)
        toh = DR.get(f"hucreler.{c}.tohumlar")
        T(x + 1.25, y + 1.0, b(ad_), p)
        marks(ent, dolu, len(toh), x + w - 1.5 - 2.6 * len(toh), y + 1.0 + LH / 2, p, step=2.6)
        lr = num(st(c, "temiz", "eniyileyici_lr_etkin"))
        T(x + 1.25, y + 5.25, f"seeds {toh[0]}–{toh[-1]}", p, color="muted")
        T(x + w - 1.75, y + 5.25, f"batch {st(c, 'temiz', 'batch')}", p, color="muted", align="r")
        full = cw - 3.0
        kare(x + 1.5, y + 10.0, full, 2.0, "FFFFFF", p)
        kare(x + 1.5, y + 10.0, full * ep[c] / 200, 2.0, vf.C[ent], p)
        T(x + 1.25, y + 13.0, [[(f"{ep[c]}", "sb"), (f" epochs, lr {lr}", "r")]], p)
        D.append(D_(f"{c} clean epochs, lr, seeds, batch", [ep[c], lr, toh, st(c, "temiz", "batch")], DR.SRC, f"hucreler.{c}.(tohumlar, kosular.*.temiz.epok_bayragi, batch, eniyileyici_lr_etkin)", "read as stored; bar length epochs / 200"))
    for i, (nm, sub, ent, tint, cs) in enumerate((("ViT-Tiny", "patch 16", "vit", "k_vit", ("V-scr", "V-IN")), ("ResNet-18", "7×7 stem", "r224", "k_cnn", ("R224-scr", "R224-IN")))):
        y = 5.5 + i * 21.5
        yigin(ent, L + 1.5, y, None)
        T(L, y + 7.75, b(nm), None)
        T(L, y + 7.75 + LH, [sub, "32 to 224 px"], None, color="muted")
        for j, c in enumerate(cs):
            hucre(xc[j], y, cw, c, ent, j, c, tint)
    y = 5.5 + 43.0
    yigin("r32", L + 1.5, y, None)
    T(L, y + 7.75, b("ResNet-18"), None)
    T(L, y + 7.75 + LH, ["3×3 stem", "32 px"], None, color="muted")
    hucre(xc[0], y, cw, C, "r32", 0, "R32", "k_cnn")
    p = card("r32at", xc[1], y, cw, 20.0, None, "k_veri")
    T(xc[1] + 1.25, y + 1.0, [b("Bridge recipe")[0], f"clean: {st(C, 'temiz', 'eniyileyici_eniyileyici')}, mom. {num(st(C, 'temiz', 'eniyileyici_momentum'))}",
                              f"AT: {st(C, 'AT', 'eniyileyici_eniyileyici')} {num(st(C, 'AT', 'eniyileyici_lr_etkin'))}" if True else f"AT {st(C, 'AT', 'eniyileyici_eniyileyici')} lr {num(st(C, 'AT', 'eniyileyici_lr_etkin'))}", f"batch {st(C, 'AT', 'batch')}, cap {st(C, 'AT', 'epok_bayragi')}"], p)
    q = "V-IN"
    xr, y0 = xc[1] + cw + 2.0, 5.5
    p = card("at", xr, y0, R - xr, 63.0, None, "k_kayit")
    T(xr + 1.5, y0 + 1.0, [[("Adversarial training", "sb")], "shared by the four 2×2 cells"], p)
    sat = [("attack", [f"PGD-{st(q, 'AT', 'pgd_adim')}", f"ε {st(q, 'AT', 'eps_ifade')}", f"α {st(q, 'AT', 'alpha_ifade')}"]),
           ("loss", [f"clean and adversarial, mix {num(DR.get('ortak.at_kaybi.mix_ratio'))}"]),
           ("optimizer", [f"{st(q, 'AT', 'eniyileyici_eniyileyici')}", f"lr {num(st(q, 'AT', 'eniyileyici_lr_etkin'))}", f"wd {num(st(q, 'AT', 'eniyileyici_agirlik_azaltma'))}", f"batch {st(q, 'AT', 'batch')}"]),
           ("stopping", [f"patience {st(q, 'AT', 'sabir')}", f"cap {st(q, 'AT', 'epok_tavani')} epochs", f"V-scr {st('V-scr', 'AT', 'epok_bayragi')}"])]
    for i, (nm, sr) in enumerate(sat):
        yy, xx = y0 + 11.5 + i * 12.5, xr + 1.5
        T(xx, yy, nm, p, color="muted")
        for q_ in sr:
            xx = cip(xx, yy + 4.5, q_, p, kalin=False) + 1.0
        if xx - 1.0 > R - 1.5:
            raise SystemExit(f"recipe chips overflow: {nm} {xx - R:.1f}")
    D += [D_("shared AT recipe", [s for _, r_ in sat for s in r_], DR.SRC, "hucreler.V-IN.kosular.*.AT.*; ortak.at_kaybi.mix_ratio; hucreler.V-scr.kosular.*.AT.epok_bayragi", "read as stored"),
          D_("R32 recipe", [st(C, "temiz", "eniyileyici_momentum"), st(C, "AT", "eniyileyici_lr_etkin"), st(C, "AT", "batch"), st(C, "AT", "epok_bayragi")], DR.SRC, "hucreler.C1-R32.kosular.*", "read as stored"),
          D_("ResNet-18 224 stem", "7x7", DR.R224_PY, "docstring stem", "design fact"),]
    bitir("design_recipe", 69.25, "double", "The four cells share one adversarial recipe and differ in architecture, initialization and clean stage.", 1, D, foy,
          "Architecture-by-initialization design. On CIFAR-10 the rows ViT-Tiny and ResNet-18 cross the columns from scratch and ImageNet init.; bar length gives "
          "the epochs of the clean stage, marks are the runs (open from scratch, filled ImageNet). The R32 bridge keeps its own recipe; the card on the right lists the "
          "adversarial training shared by the four cells.", sablon="tasarim_izgarasi")


# ================================================================== 3
def decomposition_schematic():
    lo, hi, gl, wd = matris_T_png()
    Q = K.dig(K.load_json(J2), "b2.F_B2.K-a.sinama.ort")
    vf.reset("decomposition_schematic", W, 60.0, naming_step=2, naming_kind="akis")
    L, R = .5, gf(W - .5)
    ws, g = [42.5, 43.0, 33.5, 0], 10.0
    ws[3] = gf(R - L - sum(ws) - 3 * g)
    xs = [gr(L + sum(ws[:i]) + i * g) for i in range(4)]
    H = 47.0
    ids = [card(f"c{i}", xs[i], .5, ws[i], H, None, t) for i, t in enumerate(("k_veri", "k_coz", "k_coz", "k_coz"))]
    bas = ["Transfer rates T, w", "Exact split of log T(i, j)", "Panel means", "Source gap G"]
    for i, t in enumerate(bas):
        T(xs[i] + 1.5, 1.5, b(t), ids[i])
    # 1: the measured rates, w on the diagonal; the marked cells are R32 seed 1001 (i) and V-scr seed 2001 (j)
    s = 26.0
    mx, my = xs[0] + 6.5, 12.0
    T(xs[0] + 1.5, 1.5 + LH, "source i (row), target j", ids[0], color="muted")
    matris(mx, my, s, ids[0], gl, "T_v3.png")
    n = sum(c for _, c in gl)
    u = s / n
    i, j = 9, 0
    for a, b_, e in ((i, j, "vurgu"), (j, i, "vurgu"), (i, i, "ink"), (j, j, "ink")):
        vf.rect(ad("s"), mx + b_ * u - .15, my + a * u - .15, u + .3, u + .3, fill=None, line=vf.C[e], lw=1.2, rnd=0, role="deco", grid=False)
    T(xs[0] + 1.75, 38.25, [[("w", "sb"), (" on the diagonal", "r")]], ids[0])
    ta_, tb_ = f"{lo:.1f}", f"{hi:.1f}%"
    T(xs[0] + 1.75, 42.25, ta_, ids[0])
    xr_ = xs[0] + 1.75 + tw(ta_) + .75
    vf.image(ad("im"), gr(xr_), 43.25, 16.0, 2.0, yol("rampa_yatay_v3.png"), container=ids[0], border=False)
    T(gr(xr_) + 16.75, 42.25, tb_, ids[0])
    T(mx + s + .5, my - .5 + u * j, [[("j", "i")]], ids[0], color="muted")
    T(mx + s + .5, my - 1.0 + u * i, [[("i", "i")]], ids[0], color="muted")
    # 2: three terms with their definitions
    for k, (sy, nm, ta, ent) in enumerate((("log w(j)", "vulnerability", ["white-box rate of j"], "vul"), (f"log {TB}(i, j)", "similarity", ["½ log[T(i, j) T(j, i)", "/ w(i) w(j)]"], "sym"),
                                           ("½ r(i, j)", "direction", ["r = log[T(i, j) w(i)", "/ T(j, i) w(j)]"], "dir"))):
        y = [6.75, 17.25, 31.75][k]
        kare(gr(xs[1] + 1.5), y + .5, 1.25, [8.0, 12.0, 12.0][k], vf.C[ent], ids[1])
        T(xs[1] + 4.0, y, b(("+ " if k else "") + sy) if TB not in sy else [[("+ " + sy, "sb")]], ids[1])
        T(xs[1] + ws[1] - 1.5, y, nm, ids[1], color="vurgu", align="r") if False else None
        T(xs[1] + 4.0, y + LH, ta, ids[1], color="muted")
        T(xs[1] + ws[1] - 1.5, y, nm, ids[1], align="r")
    # 3: means over the panel
    for k, (sy, nm, ta, ent) in enumerate((("σ(m)", "similarity", ["mean over c in P", f"of log {TB}(m, c)"], "sym"), ("ρ(m)", "direction", ["mean over c in P", "of r(c, m)"], "dir"))):
        y = 6.75 + k * 19.5
        T(xs[2] + 1.5, y, b(sy), ids[2])
        T(xs[2] + ws[2] - 1.5, y, nm, ids[2], align="r")
        for q in range(7):
            kare(gr(xs[2] + 1.75) + q * 4.0, y + 4.75, 3.25, 2.25, vf.C[ent], ids[2])
        T(xs[2] + 1.5, y + 7.75, ta[0], ids[2], color="muted")
        T(xs[2] + 1.5, y + 7.75 + LH, ta[1], ids[2], color="muted")
    # 4: the gap as the measured bar
    x, w = xs[3] + 1.5, ws[3] - 3.0
    T(x, 6.75, "R minus V", ids[3], color="muted")
    kare(x, 12.0, w * Q - .15, 5.0, vf.C["sym"], ids[3])
    kare(x + w * Q + .15, 12.0, w * (1 - Q) - .15, 5.0, vf.C["dir"], ids[3])
    T(x, 18.0, [[(f"{Q:.3f}", "sb"), (" of the gap, CIFAR-10", "r")]], ids[3], color="vurgu") if tw([[(f"{Q:.3f}", "sb"), (" of the gap, CIFAR-10", "r")]]) < w else T(x, 18.0, [[(f"share {Q:.3f}", "sb")]], ids[3], color="vurgu")
    kare(gr(x), 24.5, 1.25, 8.0, vf.C["sym"], ids[3])
    T(x + 2.5, 24.0, [[("symmetric", "sb")], "σ(R) − σ(V)"], ids[3])
    kare(gr(x), 34.5, 1.25, 8.0, vf.C["dir"], ids[3])
    T(x + 2.5, 34.0, [[("directional", "sb")], "−½[ρ(R) − ρ(V)]"], ids[3])
    for i, lab in enumerate((["per", "pair"], ["panel", "mean"], ["R minus", "V"])):
        xa, xb = xs[i] + ws[i], xs[i + 1]
        ok([(xa + .5, 24.0), (xb - .5, 24.0)])
        T((xa + xb) / 2, 15.0, lab[0], None, color="muted", align="c") if False else None
        numara(i + 1, (xa + xb) / 2 - 2.5, 17.5, 4.75)
        T((xa + xb) / 2, 25.0, lab if max(tw(q) for q in lab) <= g - .5 else ["R − V"], None, color="muted", align="c")
        vf.note_naming(f"akis{i}", "flow")
    D = [D_("symmetric share of the source gap", Q, J2, "b2.F_B2.K-a.sinama.ort", "bar proportion and printed share", 1587),
         D_("matrix of rates, smallest and largest cell", [lo, hi], TMJ, "results.<source>-><target>.cond_fooling", "colour bar ends, in %; marked cells are ResNet18_AT_s1001 and ViT_Tiny_AT_s2001"),
         D_("marked cells T(i, j), T(j, i), w(i), w(j)", wd, TMJ, "results.<source>-><target>.cond_fooling", "colour only"),
         D_("definitions", "log T = log w + log tau-bar + r/2", "paper/manuscript/sections/03_methodology.tex", "Section 3, decomposition equations", "symbolic, no measured number")]
    F = K.Foy()
    F.kontrol("K-a mean share", Q, 1587, "| K-a, simetrik oran", 3)
    bitir("decomposition_schematic", H + 1.0, "double", "Each pair splits exactly into vulnerability, similarity and direction, and panel means carry the split to the source gap.", 4, D, F.bitir(),
          "Decomposition used throughout. Cell shade gives the measured CIFAR-10 rates. Numbered steps: (1) per pair, the marked cells and diagonal rates w split log T exactly into "
          "vulnerability, similarity and direction; (2) panel means give σ and ρ; (3) R minus V splits the source gap G, bar length its measured CIFAR-10 "
          "share. The seven boxes stand for panel members.", goruntu=2,
          gercek_goruntu=(True, "the measured CIFAR-10 matrix of transfer rates and the colour bar of its shades"), ek={"surec_zinciri": True, "denge_muafiyet": {"ic_ice_derinlik": "four flat cards carry one formula each, a third frame adds none"}})


# ================================================================== 4
def panel_members():
    PM = _v3.sema_v1("panel_members")
    cnt = PM.check_counts()
    foy = PM.foy_checks()
    vf.reset("panel_members", W, 80.0, naming_step=4, naming_kind="serit")
    L, R = .5, gf(W - .5)
    rh = 5.0
    H = 9.0 + 5.0 + rh * len(PM.CIF) + 2.5
    wa = 82.0
    pan("p1", None, "CIFAR-10 and CIFAR-100", L, .5, wa, H, None)
    xk = [L + 53.5, L + 64.0, L + 75.0]
    for x, s in zip(xk, ("C10", "C100", "R18")):
        T(x + 1.0, 8.5, s, "p1", color="muted", align="c")
    D = []

    def rol(ent_t, role, x, y, cont):
        e = "xcit" if role == "secondary" else "panel"
        if ent_t:
            mark("vit" if False else "xcit", True, x, y, cont, 2.6)
        else:
            vf.rect(ad("m"), x - 1.1, y - 1.1, 2.2, 2.2, fill=vf.C[e], line=vf.C["muted"], lw=LW, rnd=0, role="mark", container=cont, grid=False)
    onceki = None
    for i, r in enumerate(PM.CIF):
        y = 13.0 + i * rh
        grup = (r["c10"], r["c100"])
        if i % 2 == 0:
            f_ = PAL["fills"]["k_veri"][0].lstrip("#")
            vf.rect(f"z{i}", L + 1.5, gr(y), wa - 3.0, rh, fill=f_, line=None, rnd=0, role="container", ctype="band", container="p1")
        c = f"z{i}" if i % 2 == 0 else "p1"
        T(L + 2.5, y + .5, b(r["id"]) if r["r18"] else r["id"], c)
        tr = "transformer" in str(r["aile"]).lower() or "XCiT" in r["id"]
        for ds, x in (("c10", xk[0]), ("c100", xk[1])):
            if r[ds]:
                rol(tr, r[ds], x + 1.0, y + rh / 2, c)
        if r["r18"]:
            vf.oval(ad("m"), xk[2] + .4, y + rh / 2 - .6, 1.2, 1.2, fill=vf.C["ink"], line=None, role="mark", container=c, grid=False)
        D.append(D_(f"{r['id']} role", [r["c10"], r["c100"], r["r18"]], IC.HT10 if r["c10"] else IC.HT100, "; ".join(r["keys"]), "design fact: birincil_panel, ikincil_panel; r18 from a10_panel.json"))
    xb = L + wa + 1.5
    wb = R - xb
    pan("p2", None, "ImageNetV2, descriptive", xb, .5, wb, H, None)
    c1 = card("cp", xb + 2.5, 9.0, 43.0, H - 11.0, "p2", "k_veri")
    T(xb + 4.0, 10.0, b("CNN panel"), c1)
    for i, r in enumerate(PM.INP):
        y = 14.75 + i * 5.75
        rol("XCiT" in r["id"], r["role"], xb + 5.25, y + LH / 2, c1)
        T(xb + 7.5, y, r["id"].replace("Debenedetti2022Light", "Debenedetti").replace("Robustness", "Rob.") if tw(r["id"]) > 32 else r["id"], c1)
        D.append(D_(f"ImageNetV2 {r['id']}", r["role"], IC.HT8, f"modeller.{r['key']}", "design fact"))
    yk = 14.75 + len(PM.INP) * 5.75 + 2.5
    T(xb + 4.0, yk, b("Counts"), c1)
    for i, (nm, k10) in enumerate((("CIFAR-10", ("PanelCten", "SecCten")), ("CIFAR-100", ("PanelChun", "SecChun")), ("ImageNetV2", ("PanelIN", "SecIN")))):
        T(xb + 4.0, yk + 5.0 + i * 5.0, nm, c1, color="muted")
        T(xb + 42.5, yk + 5.0 + i * 5.0, [[(str(cnt[k10[0]]), "sb"), (f" + {cnt[k10[1]]}", "r")]], c1, align="r")
        D.append(D_(f"{nm} primary, secondary", [cnt[k10[0]], cnt[k10[1]]], {"CIFAR-10": IC.HT10, "CIFAR-100": IC.HT100, "ImageNetV2": IC.HT8}[nm], "count of drawn rows", "equal to the sheet counts"))
    xg = xb + 47.0
    wg = R - 2.5 - xg
    y = 9.0
    for g_ in PM.GROUPS:
        hg = 6.0 + 5.0 * len(g_["lines"]) + .5
        c = card(ad("g"), xg, y, wg, hg, "p2", "k_vit")
        T(xg + 1.5, y + 1.0, b(g_["head"]), c)
        for j, ln in enumerate(g_["lines"]):
            yy = y + 5.5 + 5.0 * j
            tr_ini = "scr" not in str(ln["satir"])
            if ln["cnn"]:
                mark("cnn_cift", tr_ini, xg + 2.75, yy + LH / 2, c, 2.3)
            mark("vit", tr_ini if ln["satir"] else True, xg + 5.75, yy + LH / 2, c, 2.3)
            T(xg + 8.0, yy, ln["label"], c)
            D.append(D_(f"pair {ln['label']}", [ln["cnn"], ln["tr"]], IC.J8 if ln["cnn"] else IC.HT8, "b2.F_B2.K-a.ciftler" if ln["cnn"] else f"modeller.{ln['tr']}", "design fact"))
        y += hg + 1.5
    y += .25
    for ln in (("panel", "s", "panel CNN"), ("w", "s", "secondary CNN"), ("xcit", "v", "XCiT, secondary"), ("cnn_cift", "p", "CNN of a pair"), ("vit", "^", "transformer")):
        yy = y
        if ln[1] == "s":
            vf.rect(ad("m"), xg + 1.65, yy + 1.0, 2.2, 2.2, fill=vf.C["panel"] if ln[0] == "panel" else vf.C["xcit"], line=vf.C["muted"], lw=LW, rnd=0, role="mark", container="p2", grid=False)
        else:
            mark(ln[0], True, xg + 2.75, yy + LH / 2, "p2", 2.4)
        T(xg + 5.25, yy, ln[2], "p2", color="muted")
        y += LH
    if y + LH < H - 1:
        vf.oval(ad("m"), xg + 2.15, y + LH / 2 - .6, 1.2, 1.2, fill=vf.C["ink"], line=None, role="mark", container="p2", grid=False)
        T(xg + 5.25, y, "R18: ResNet-18 variant", "p2", color="muted")
    bitir("panel_members", H + 1.25, "double", "Fixed reference panels: every member is named with its role.", 2, D, foy,
          "Reference panel members. CIFAR-10 and CIFAR-100: RobustBench identifiers with their role in the C10 and C100 columns; bold names with a dot in R18 are "
          "ResNet-18 variants. ImageNetV2, descriptive: the CNN panel with XCiT-S12 as secondary, and the same-recipe pairs of a CNN and a transformer; filled pair "
          "marks are ImageNet-initialized, open ones from scratch.", sablon="tablodan_sekle", ek={"denge_muafiyet": {"yazi_kutusu_alani": "a member list is a table of identifiers", "karakter_cm2": "a member list is a table of identifiers"}})


# ================================================================== 5
def registry_map():
    RM = _v3.sema_v1("registry_map")
    foy, _ = RM.foy_checks()
    E = json.loads(Path(EKJ).read_text(encoding="utf-8"))
    rows = RM.rows()
    fams = []
    for r in rows:
        if r[0]:
            fams.append([r[0], r[1], []])
        fams[-1][2].append(r)
    vf.reset("registry_map", W, 175.0, naming_step=4, naming_kind="serit")
    L, R = .5, gf(W - .5)
    X = dict(fam=3.0, id=33.5, q=45.0, ax=95.0, lim=126.0, fal=139.0)
    aw = 30.0
    sc = lambda v: X["ax"] + (v + .4) / 1.4 * aw  # noqa: E731
    rh, D = 4.25, []
    bant_ = PAL["fills"]["bant"][0].lstrip("#")

    def eksen_satir(y, c, ong, yan, bant, ozel=None):
        yl = y + 2.25
        cizgi([(X["ax"], yl), (X["ax"] + aw, yl)], vf.C["frame"])
        cizgi([(sc(0), yl - .8), (sc(0), yl + .8)], vf.C["muted"])
        if bant:
            vf.rect(ad("bn"), sc(-bant), yl - .7, sc(bant) - sc(-bant), 1.4, fill=bant_, line=None, rnd=0, role="mark", container=c, grid=False)
        if ong is not None:
            vf.poly(ad("m"), [(sc(ong), yl - 1.2), (sc(ong) + 1.2, yl), (sc(ong), yl + 1.2), (sc(ong) - 1.2, yl), (sc(ong), yl - 1.2)], fill=vf.C["ink"], line=None, role="mark", container=c)
        if yan is not None:                                   # drawn last and taller than the diamond, so equal values both show
            cizgi([(sc(yan), yl - 1.75), (sc(yan), yl + 1.75)], vf.C["vurgu"], lw=LV)

    def blok(pid, title, note, y, famlar, tint):
        h = 7.5 + sum(max(len(f_[2]), 2 if f_[1] else 1) * rh + 2.5 for f_ in famlar) + .5
        pan(pid, None, title, L, y, R - L, h, note)
        yy = y + 7.5
        for f_ in famlar:
            hf = max(len(f_[2]), 2 if f_[1] else 1) * rh + 2.0
            c = card(ad("f"), L + 1.5, yy, R - L - 3.0, hf, pid, tint, rnd=.75)
            T(X["fam"], yy + 1.0, b(f_[0]), c)
            if f_[1]:
                T(X["fam"], yy + 1.0 + LH, f_[1], c, color="muted")
            for j, r in enumerate(f_[2]):
                yr = yy + .5 + j * rh
                if r["id"]:
                    T(X["id"], yr + .5, b(r["id"]), c)
                T(X["q"], yr + .5, r["q"], c)
                if r["eks"]:
                    eksen_satir(yr, c, *r["eks"])
                if r["lim"]:
                    T(X["fal"] - 2.0, yr + .5, r["lim"], c, align="r")
                if r["fal"]:
                    T(X["fal"], yr + .5, r["fal"], c, color="muted")
            yy += hf + .5
        return h

    def v1sat(r):
        fam, holm, i, q, pred, band, fals, lim, txt = r
        q = q.replace("A\u0304", "A").replace("\u0100", "A").replace("AσIN, mean of the IN pairs", "A(σ, IN), mean of IN pairs")
        q = q.replace("Aσscr, ViT − ResNet", "A(σ, scr), ViT − ResNet").replace("Iσ, init. × architecture", "I(σ), init. × architecture").replace("Aρ, architecture on ρ", "A(ρ), architecture on ρ") \
            .replace("Aσscr,Liu, Liu scratch pair", "A(σ, scr), Liu pair").replace("ĀσIN, mean of the IN pairs", "A(σ, IN), mean of IN pairs").replace("\u0100", "A")
        ek = (pred[1] if pred else None, fals, .1 if band else None)
        D.append(D_(f"{i} {q}", [pred, band, fals, lim, txt], RM.SRC if hasattr(RM, "SRC") else "results/q1/konsey_kayit_kurallari.json", f"sinamalar[{i}]", "read by the v1 rule rows()"))
        if i == "B6":
            lim = "flag if > 10 pt"
        return dict(id=i.replace("–", "-"), q={"as the CIFAR-10 panel": "as CIFAR-10"}.get(q, q), eks=ek if any(e is not None for e in ek) else None, lim=lim, fal=txt.replace(" †", "*").replace("flagged models out, H1–H3 rerun", "flagged out, H1–H3 rerun").replace("95% CI excludes 0, |mean| > 0.1", "CI95 off 0, |mean| > 0.1").replace("95% CI excludes 0, |est.| > 0.1", "CI95 off 0, |est.| > 0.1"))
    ana = [[f_[0], f_[1], [v1sat(r) for r in f_[2]]] for f_ in fams[:4]]
    son2 = ana[-2:]                                  # two one-row families share a card: bold and muted line name their own row
    ana = ana[:-2] + [["attack side, no Holm", "masking rule", son2[0][2] + son2[1][2]]]
    ek1 = [[f_[0], f_[1], [v1sat(r) for r in f_[2]]] for f_ in fams[4:]]
    TXT = {"A": ("±0.10", "≥ 0.15, CI90 above 0.10"), "B": ("≤ −0.20", "> −0.15, if matched"), "C1": ("≥ 0.05", "both below 0.05 in size"), "C2": ("±0.05", "≥ 0.10"), "D": ("no flag", "flagged model set apart"),
           "G": ("≤ −0.15", "> −0.05, or"), "B1-09": ("same", "one condition refutes"), "B1-18": ("same", "H1 > −0.15")}
    GR = [("Blocks, no Holm", ["A", "B", "C1", "C2", "D", "G", "B1-09", "B1-18"])]
    ek2 = []
    for nm, bs in GR:
        ss = []
        for k in bs:
            q = E["bloklar"][k]
            o, y_, t = q["ongoru"], q["curutme"], q["tur"]
            eks = (None, y_, o[1]) if t == "band" else (o, y_, None) if t in ("le", "ge") else None
            ss.append(dict(id=k, q=q["nicelik"].replace("masking check, new models", "masking check").replace("ε 4, 16, PGD-50", "ε 4/255, 16/255, PGD-50"), eks=eks, lim=TXT[k][0], fal=TXT[k][1]))
            D.append(D_(f"block {k}", [q["nicelik"], o, y_, TXT[k]], EKJ, f"bloklar.{k}", q["kaynak"]))
            for m_, w_ in enumerate(q["ek_kosullar"]):
                if k == "B1-18":                              # same test, one more limit: printed in its own row
                    ss[-1]["lim"] += ", " + w_["ongoru"]
                    D.append(D_(f"block {k}, further condition", w_["ongoru"], EKJ, f"bloklar.{k}.ek_kosullar[{m_}]", w_["kaynak"]))
                    continue
                ss.append(dict(id="", q=w_["nicelik"], eks=None, lim=w_["ongoru"], fal=w_["curutme"]))
                D.append(D_(f"block {k}, further condition {m_ + 1}", [w_["nicelik"], w_["ongoru"], w_["curutme"]], EKJ, f"bloklar.{k}.ek_kosullar[{m_}]", w_["kaynak"]))
        ek2.append([nm, "", ss])
    T(X["id"], .5, "test", None, color="muted")
    T(X["q"], .5, "quantity", None, color="muted")
    T(X["fal"] - 2.0, .5, "predicted", None, color="muted", align="r")
    T(X["fal"], .5, "refuted if", None, color="muted")
    for t in (0, .4, .8):
        T(sc(t), .5, f"{t:g}", None, color="muted", align="c")
    y = 4.5
    y += blok("p1", "Main registration", "frozen 29 Oct 2026", y, ana, "k_kayit") + 1.0
    y += blok("p2", "Addendum", "frozen 30 Oct 2026", y, ek1, "k_veri") + 1.0
    y += blok("p3", "Second addendum", "frozen 8 Nov 2026", y, ek2, "k_coz") + 1.0
    vf.poly(ad("m"), [(3.5, y + .9), (4.7, y + 2.1), (3.5, y + 3.3), (2.3, y + 2.1), (3.5, y + .9)], fill=vf.C["ink"], line=None, role="mark")
    T(6.0, y, "predicted size", None)
    cizgi([(33.0, y + .7), (33.0, y + 3.5)], vf.C["vurgu"], lw=LV)
    T(34.5, y, "refuting value", None)
    vf.rect(ad("bn"), 62.0, y + 1.4, 5.0, 1.4, fill=bant_, line=None, rnd=0, role="mark", grid=False)
    T(68.5, y, "equivalence band", None)
    T(101.0, y, "* or a significant reversed sign", None, color="muted")
    y += LH + 1.0
    D.append(D_("second freeze", E["dondurma"]["commit"][:7], EKJ, "dondurma.commit", "not printed here; " + E["dondurma"]["kaynak"]))
    bitir("registry_map", y, "double", "Every test carried its predicted size and its refuting value before the runs it concerns.", 3, D, foy,
          "Registered tests and decision rules. Rows give the test, its quantity, the predicted size (diamond) and the refuting value (upright line) on the row's own "
          "scale, and the refutation rule; shaded stretches are equivalence bands; unnamed rows add a condition to the test above. Main registration, "
          "Addendum and Second addendum follow the freeze dates (2026); ImageNetV2 rows are descriptive.", sablon="tablodan_sekle")


# ================================================================== 6
def prereg_chain():
    PC = _v3.sema_v1("prereg_chain")
    PC.foy_checks()
    mx, get = PC.mx, PC.get
    E = json.loads(Path(EKJ).read_text(encoding="utf-8"))
    s3, s8, sp, sn = PC.seen_sizes()
    sekp, sek = PC.seen_by_supplement()
    sha_, shn = PC.body_sha()
    Z = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).replace(tzinfo=None) + timedelta(hours=3)  # noqa: E731
    d1, d2, d3 = Z(get("dondurma.on_kayit.utc")), Z(get("dondurma.ek_on_kayit.utc")), Z(E["dondurma"]["zaman"][:19]) - timedelta(hours=3)
    son = lambda L_: max(Z(a["bitis_utc"]) for a in L_ if a.get("bitis_utc"))  # noqa: E731
    k1 = (Z(get("B2.baslangic_utc")), son(PC.D["konsey_zinciri"]))
    k2 = (min(Z(a["baslangic_utc"]) for a in PC.D["ek_zincir"]), son(PC.D["ek_zincir"]))
    k3 = (Z(E["zincir"]["ilk_baslangic_utc"]), Z(E["zincir"]["bitis_utc"]))
    assert d1 < k1[0] and d2 < k2[0] and d3 < k3[0], (d1, k1, d2, k2, d3, k3)
    vf.reset("prereg_chain", W, 100.0, naming_step=2, naming_kind="akis")
    L, R = .5, gf(W - .5)
    t0, t1 = datetime(2026, 10, 29), datetime(2026, 11, 11)
    xa, xe = 22.0, R - 2.0
    px = lambda t: xa + (t - t0).total_seconds() / (t1 - t0).total_seconds() * (xe - xa)  # noqa: E731
    p = card("zaman", L, .5, R - L, 26.0, None, "k_veri")
    T(L + 1.5, 7.0, b("frozen"), p)
    T(L + 1.5, 13.75, b("run"), p)
    ya = 20.5
    cizgi([(xa, ya), (xe, ya)], vf.C["ink"], lw=LV)
    t = t0
    while t < t1:
        cizgi([(px(t), ya - .8), (px(t), ya)], vf.C["ink"])
        if t.day % 2 == 1 and t.month == 10 or t.month == 11 and t.day % 2 == 0:
            T(px(t), ya + .75, f"{t.day} {'Oct' if t.month == 10 else 'Nov'}", p, color="muted", align="c")
        t += timedelta(days=1)
    for (a, e_), tint, lab in ((k1, "k_kayit", "B2–B6"), (k2, "k_veri", "B8–B10"), (k3, "k_coz", "A–G, B1")):
        vf.rect(ad("kos"), px(a), 14.0, px(e_) - px(a), 3.5, fill=vf.C["kosu"] if lab == "B2–B6" else PAL["fills"][tint][1].lstrip("#"), line=vf.C["muted"], lw=LW, rnd=.5, role="mark", container=p, grid=False)
    T(px(k2[1]) + 1.0, 13.75, "B2–B6, then B8–B10", p, color="muted")
    T(px(k3[0]) - 1.0, 13.75, "A, B, C, D, G, B1-09, B1-18", p, color="muted", align="r")
    don = [(d1, get("dondurma.on_kayit.commit")[:7]), (d2, get("dondurma.ek_on_kayit.commit")[:7]), (d3, E["dondurma"]["commit"][:7])]
    for i, (d, c) in enumerate(don):
        cizgi([(px(d), 11.75), (px(d), ya)], vf.C["vurgu"])
        q = ad("no")
        vf.oval(q, gr(px(d) - 2.375), 7.0, 4.75, 4.75, fill=vf.C["vurgu"], line=None, role="container", ctype="badge", container=p)
        vf.text(ad(), gr(px(d) - 2.375), 7.0, 4.75, 4.75, [[(str(i + 1), "sb")]], size=S, color="FFFFFF", align="c", valign="m", container=q)
    T(px(d2) + 3.5, 7.25, f"{don[0][1]} and {don[1][1]}", p, color="muted")
    T(px(d3) + 3.5, 7.25, don[2][1], p, color="muted")
    # cards
    yc = 30.0
    g = 5.5
    ws = [30.5, 45.0, 41.0, 0]
    ws[3] = gf(R - L - sum(ws) - 3 * g)
    xs = [gr(L + sum(ws[:i]) + i * g) for i in range(4)]
    runs = sorted({a["takma_ad"] for a in get("B3_asamalari")})
    hrs = get("egitim_suresi.defter_toplam_sure_sa")
    ds = ("cifar10", "cifar100", "imagenetv2")
    ICE = [("Seen beforehand", "k_veri", [("", f"{s3} pair matrices,"), ("", "both CIFAR sets"), ("", f"{s8} pool matrix"), ("", "derived values"), ("", "before 3: all"), ("", "earlier results")]),
           ("Main registration", "k_kayit", [("B2", f"{mx('B2', 'model_sayisi')} models, {mx('B2', 'hucre_sayisi')} cells"), ("B3", f"{len(runs)} runs, {hrs:.1f} h training"),
                                             ("B4", f"{mx('B4', 'model_sayisi')} models, {mx('B4', 'hucre_sayisi')} cells"), ("B5", f"MI {mx('B5-MI', 'hucre_sayisi')}, TGR {mx('B5-TGR', 'hucre_sayisi')} cells"),
                                             ("B6", f"AutoAttack, {mx('B6-AA', 'model_sayisi')} models"),
                                             ("", f"B2, B4, B5: {mx('B2', 'n_goruntu'):,} images"), ("", f"B6: {mx('B6-AA', 'n_goruntu'):,}; B5: {mx('B5-MI', 'model_sayisi')} models")]),
           ("Addendum", "k_veri", [("B9", f"{mx('B9', 'model_sayisi')} models, {mx('B9', 'hucre_sayisi')} cells"), ("B8", f"{mx('B8', 'model_sayisi')} models, ε {mx('B8', 'eps_x255'):g}/255"),
                                   ("B10", "Mantel " + "/".join(str(mx(f"B10-{d}", "model_sayisi")) for d in ds)), ("", "B10: " + "/".join(str(mx(f"B10-{d}", "cift_sayisi")) for d in ds) + " pairs"),
                                   ("", f"images: {mx('B9', 'n_goruntu'):,}, B8 {mx('B8', 'n_goruntu'):,}"), ("", "after B2 ran,"), ("", "B2 ρ values seen")]),
           ("Second addendum", "k_coz", [("A", "XCiT panel"), ("B", "stronger scratch ViT"), ("C1, C2", "pre-training size"), ("D", "masking check"), ("G", "robustness level"), ("B1-09", "budget, steps"), ("B1-18", "last checkpoint")])]
    RH = 6.5
    H = 6.0 + 7 * RH + 1.0
    for q_ in ("B2", "B4", "B5-MI", "B5-TGR", "B9"):
        assert mx(q_, "n_goruntu") == mx("B2", "n_goruntu")
    assert mx("B5-TGR", "model_sayisi") == mx("B5-MI", "model_sayisi")
    for i, (nm, tint, ln) in enumerate(ICE):
        c = card(f"k{i}", xs[i], yc, ws[i], H, None, tint)
        T(xs[i] + 1.5, yc + 1.0, b(nm), c)
        for j, (k, s) in enumerate(ln):
            yy = yc + 6.0 + j * RH
            xx = xs[i] + 1.5
            if k:
                cip(xx, yy, k, c, w=12.0 if i == 3 else 9.0)
                xx += 13.0 if i == 3 else 10.0
            T(xx, yy + .5, s, c, color="muted" if not k else "ink")
        if i == 0:                                 # the matrices seen beforehand, as small grids
            for (nn, yg) in ((3, yc + 12.25), (8, yc + 25.25)):
                u, gx = 4.5 / nn, xs[0] + ws[0] - 6.0
                for a_ in range(nn):
                    for b_ in range(nn):
                        if a_ != b_ or nn == 3:
                            kare(gx + b_ * u, yg + a_ * u, u - .15, u - .15, ISI[(a_ * 3 + b_ * 2) % 3] if False else vf.C["frame"], c)
        if i:
            ok([(xs[i] - g + .5, yc + 14.0), (xs[i] - .5, yc + 14.0)])
            numara(i, xs[i] - g / 2 - 2.375, yc + 7.5, 4.75)
            vf.note_naming(f"akis{i}", "flow")
    cizgi([(px(d1), 27.0), (px(d1), 30.0)], vf.C["vurgu"]) if False else None
    y2 = yc + H + 1.5
    kap = {k: ", ".join(v["kapsam"]) for k, v in E["sapmalar"].items()}
    sap = f"S1 rerun ({kap['S1']}), S2 interrupted AT ({kap['S2']}), S3 time limit ({kap['S3']})"
    w2 = gf(R - L - 1.5 - tw(sap) - 8.5)
    c = card("ek1", L, y2, w2, 10.0, None, "k_vurgu")
    T(L + 1.5, y2 + 1.0, [[("Added after the fact", "sb")], "hierarchical bootstrap (§7), S10-3 (add. §12)"], c)
    c = card("ek2", L + w2 + 1.5, y2, gf(R - L - w2 - 1.5), 10.0, None, "k_vurgu")
    T(L + w2 + 3.0, y2 + 1.0, [[("Deviations of the second addendum", "sb")], sap], c)
    for xx_, c_ in ((L + w2 - 5.0, "ek1"), (R - 5.0, "ek2")):          # a warning mark: outside the registrations
        vf.poly(ad("dk"), [(xx_, y2 + 1.5), (xx_ + 2.0, y2 + 5.0), (xx_ - 2.0, y2 + 5.0), (xx_, y2 + 1.5)], fill=vf.C["vurgu"], line=None, role="mark", container=c_)
    D = [D_("freeze times", [str(d1), str(d2)], PC.SRC, "dondurma.on_kayit.utc, dondurma.ek_on_kayit.utc", "local time, UTC+3"), D_("second freeze", str(d3), EKJ, "dondurma.zaman", E["dondurma"]["kaynak"]),
         D_("run spans", [str(q) for k in (k1, k2) for q in k], PC.SRC, "B2, konsey_zinciri, ek_zincir", "first start to last end"), D_("run span, second addendum", [str(q) for q in k3], EKJ, "zincir", E["zincir"]["kaynak"]),
         D_("seen matrices", [s3, s8], sp, f"line {sn}", "design fact"), D_("second addendum saw A and G probe values", True, "raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md", "section 1, lines 5-15", "design fact"), D_("supplement saw B2 rho", True, sekp, str({k: v["satir"] for k, v in sek.items()}), "design fact"),
         D_("blocks B2 to B10", [s for i in (1, 2) for _, s in ICE[i][2]], PC.SRC, "matrisler.<block>.*, B3_asamalari, egitim_suresi", "checked against sheet M13.3"),
         D_("deviations and their blocks", kap, EKJ, "sapmalar.<S>.kapsam", "; ".join(v["kaynak"] for v in E["sapmalar"].values())), D_("registration digest", sha_, "results/C1_REFERANS_FOYU.md", f"line {shn}", "not printed")]
    bitir("prereg_chain", y2 + 11.0, "double", "Each registration was frozen before the runs it concerns, and what was seen, added or deviated from is named.", 5, D, PC.FOY.bitir(),
          "Pre-registration chain. The time axis (2026, UTC+3) sets three freezes, numbered with their commits, against the runs that followed; every freeze precedes its "
          "own runs. The cards list what was seen beforehand and what each freeze fixed. Added after the fact and Deviations of the second addendum name analyses and "
          "departures outside the registrations.", ek={"surec_zinciri": True, "denge_muafiyet": {"ic_ice_derinlik": "chips inside cards carry the content, a third frame adds none"}})


if __name__ == "__main__":
    F = {f_.__name__: f_ for f_ in (study_overview, design_recipe, decomposition_schematic, panel_members, registry_map, prereg_chain)}
    ad_ = [a for a in sys.argv[1:] if a in F]
    if len(ad_) != 1:
        raise SystemExit("one stem per process (the engine keeps one scene): " + ", ".join(F))
    F[ad_[0]]()
