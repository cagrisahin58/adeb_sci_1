#!/usr/bin/env python
"""Two-by-two design (fig:cells_interaction), v3 preview in three styles; card engine, single column.

    python -B -X utf8 paper/figures_v3/fig_cells_v3.py --uslup H|P|1

Claim: ImageNet initialization moves the ViT toward the CNN panel on similarity sigma, while the two
ResNet-18 cells coincide; rho and omega move far less.

Form: shared rows. Each row is one cell of the design, every run is a mark, a short vertical rule is
the cell mean, and the two means of one architecture are joined: a tilted line is an initialization
effect, an upright line is none. H puts the claim (sigma) in the large card and the two controls
under it; P sets the three terms side by side on one set of row names; 1 stacks lettered panels with
a column of means.

Data rule: veri() of paper/figures/charts/fig_cells_interaction.py, imported read-only (reads
results/q1/konsey_ayrisim_b4.json and b2, checks 60+ values against results/C1_REFERANS_FOYU.md).
"""
import importlib.util
import sys
from pathlib import Path

import _v3

NO = _v3.uslup_arg("H")
STEM = f"cells_interaction_{NO}"
OUT = Path(_v3.V3) / "yapim" / "charts"
_k = f"{_v3.ROOT}/paper/figures/konsey"
while _k in sys.path:                       # the v1 module puts it first itself; its own name is shadowed otherwise
    sys.path.remove(_k)
_sp = importlib.util.spec_from_file_location("v1_cells", f"{_v3.ROOT}/paper/figures/charts/fig_cells_interaction.py")
V1 = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(V1)

from motor import figspec  # noqa: E402
from motor.figspec import cards  # noqa: E402

D, FOY, OKUNAN = V1.veri()
RUNS, VAL, CM, DELTA = D["runs"], D["val"], D["cm"], D["delta"]
SATIR = [("V-scr", "vit", 0, "ViT-Tiny, scratch"), ("V-IN", "vit", 1, "ViT-Tiny, ImageNet"),
         ("R224-scr", "r224", 0, "ResNet-18, scratch"), ("R224-IN", "r224", 1, "ResNet-18, ImageNet"),
         ("C1-R32", "r32", 0, "R32, scratch")]
YP = {"V-scr": 0, "V-IN": 1, "R224-scr": 2.4, "R224-IN": 3.4, "C1-R32": 4.8}
LIM = {"sigma": (-1.06, -0.58), "rho": (-0.155, 0.125), "omega": (3.84, 4.05)}
TICK = {"sigma": [-1.0, -0.9, -0.8, -0.7, -0.6], "rho": [-0.1, 0, 0.1], "omega": [3.9, 4.0]}
ALAN = {"H": "single", "P": "single", "1": "single"}[NO]


def fmt(v, p):
    return (f"{v:.{p}f}" if v else "0").replace("-", "−")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ST = figspec.use(venue=_v3.VENUE, palette=_v3.PALET, uslup=NO)
    ST.palette_path = f"{_v3.ROOT}/{_v3.PALET}"
    U, P = ST.uslup, ST.palette
    st = P.structural
    INK, MUTED, FRAME, BAND = (st[k] for k in ("ink", "muted", "frame", "band"))
    LW = 0.6
    small = ST.type_scale.annot
    fills, _old = _v3.palet_ham()["fills"], cards.tint
    cards.tint = lambda k: tuple(fills[k]) if k in fills else _old(k)      # paper palette over the style's bluish card
    r32 = D["r32"]

    def mean(c, k):
        return CM[c][k] if c in CM else sum(VAL[m][k] for m in r32) / len(r32)

    def ciz(ax, k, ad="uzun", ms=3.9):
        """One term over the five rows; R32 has no omega in the reference sheet and is left empty."""
        ax.set_xlim(*LIM[k])
        ax.set_ylim(5.4, -0.6)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color(INK)
        ax.spines["bottom"].set_linewidth(LW)
        ax.tick_params(axis="x", length=2, width=LW, color=INK, pad=1.5, labelsize=small)
        ax.tick_params(axis="y", length=0, pad=2, labelsize=small)
        ax.set_xticks(TICK[k], [fmt(t, 1) for t in TICK[k]])
        ax.set_yticks([YP[c] for c, *_ in SATIR], [({"uzun": u, "kisa": c.replace("C1-", "")}.get(ad, "")) for c, _, _, u in SATIR])
        if k == "rho":
            ax.axvspan(-DELTA, DELTA, color=BAND if NO != "H" else "#E4E8E6", lw=0, zorder=0.5)
            ax.axvline(0, color=MUTED, lw=LW, zorder=1)
        for a, b_ in (("V-scr", "V-IN"), ("R224-scr", "R224-IN")):
            ax.plot([mean(a, k), mean(b_, k)], [YP[a], YP[b_]], color=P.entities[SATIR[YPi(a)][1]].hex, lw=1.2, zorder=2,
                    solid_capstyle="butt")
        for c, ent, dolu, _ in SATIR:
            if c == "C1-R32" and k == "omega":
                ax.text(LIM[k][0] + .03 * (LIM[k][1] - LIM[k][0]), YP[c], "not given" if NO == "P" else "not reported", fontsize=small, color=MUTED, va="center")
                continue
            e = P.entities[ent]
            ax.plot([mean(c, k)] * 2, [YP[c] - .36, YP[c] + .36], color=INK, lw=1.2, zorder=3, solid_capstyle="butt")
            ax.plot([VAL[m][k] for m in RUNS[c]], [YP[c]] * len(RUNS[c]), ls="none", marker=e.marker, ms=ms,
                    mfc=e.hex if dolu else "white", mec="white" if dolu else e.hex, mew=0.6 if dolu else 0.8, zorder=4)

    def YPi(c):
        return [s[0] for s in SATIR].index(c)

    def kontrast(ax):
        """H1 and H2 in place: the scratch gap as a dimension line on the V-scr row, the interaction as text."""
        x0, x1 = mean("V-scr", "sigma"), mean("R224-scr", "sigma")
        ax.annotate("", (x1, 0), (x0 + .03, 0), arrowprops=dict(arrowstyle="-", color=MUTED, lw=LW, shrinkA=0, shrinkB=0))
        ax.plot([x1, x1], [-.3, YP["R224-scr"] - .5], color=MUTED, lw=LW, zorder=1)
        ax.text((x0 + x1) / 2 + .03, -.32, f"A(σ, scr) = {fmt(D['A'], 3)}", ha="center", va="bottom", fontsize=small, color=INK)
        ax.text(-1.05, 2.9, f"interaction\nI(σ) = +{D['I']:.3f}", ha="left", va="center", fontsize=small, color=INK, linespacing=1.45)

    W = ST.venue.width_in("single") * 25.4
    n_all = "n = 12 runs"
    if NO == "H":
        H = 80.5
        cv = cards.Canvas("single", H, naming_step=4, naming_kind="serit")
        a = cv.card(None, "Panel similarity σ", .5, .5, W - 1, 42.0, tint="kart", note=n_all, title_case="sentence")
        ax = a.axes(left=31.5, right=3.0, top=10.5, bottom=6.0, grid=None)
        ciz(ax, "sigma")
        kontrast(ax)
        w2 = (W - 1 - 1.5) / 2
        c1 = cv.card(None, "Direction ρ", .5, 44.0, w2, 36.0, tint="kart", note="n = 12", title_case="sentence")
        a1 = c1.axes(left=14.0, right=2.5, top=8.5, bottom=6.0, grid=None)
        ciz(a1, "rho", "kisa", 3.6)
        c2 = cv.card(None, "Vulnerability ω", .5 + w2 + 1.5, 44.0, w2, 36.0, tint="kart", note="n = 9", title_case="sentence")
        a2 = c2.axes(left=14.0, right=2.5, top=8.5, bottom=6.0, grid=None)
        ciz(a2, "omega", "kisa", 3.6)
        cv.title_strip([a])
        cv.title_strip([c1, c2])
    elif NO == "P":
        H = 52.0
        cv = cards.Canvas("single", H, naming_step=1, naming_kind="yok")
        p = cv.card(None, "", .5, .5, W - 1, H - 1, n_exempt="every run is drawn as one mark", tint="white", frame="none")
        x0, gap = 30.5, 3.0
        w = (W - 1 - x0 - 2.5 - 2 * gap) / 3
        for i, (k, t, s) in enumerate((("sigma", "σ", "similarity"), ("rho", "ρ", "direction"), ("omega", "ω", "log w, w in %"))):
            lx = x0 + i * (w + gap)
            ax = p.axes(left=lx, right=W - 1 - lx - w, top=11.5, bottom=11.0, grid=None)
            ciz(ax, k, "uzun" if i == 0 else "", 3.6)
            ax.set_xticks(TICK[k][::2] if k == "sigma" else TICK[k], [fmt(t_, 1) for t_ in (TICK[k][::2] if k == "sigma" else TICK[k])])
            cv.text(.5 + lx, 4.0, t, fontsize=ST.type_scale.label, fontweight="bold", color=INK, ha="left", va="center")
            cv.text(.5 + lx, 8.0, s, fontsize=small, color=MUTED, ha="left", va="center")
        cv.text(1.5, 48.5, f"A(σ, scr) = {fmt(D['A'], 3)}     I(σ) = +{D['I']:.3f}     ρ band ±{DELTA:.2f}", fontsize=small,
                color=INK, ha="left", va="center")
    else:
        H = 112.5
        cv = cards.Canvas("single", H, naming_step=5, naming_kind="harf")
        for i, (k, t, n) in enumerate((("sigma", "Panel similarity σ", 12), ("rho", "Direction ρ", 12), ("omega", "Vulnerability ω = log w", 9))):
            c = cv.card("ABC"[i], t, .5, .5 + i * 37.5, W - 1, 36.0, tint="white", note=f"n = {n} runs", frame="none")
            ax = c.axes(left=30.5, right=14.5, top=9.5, bottom=6.5, grid=None)
            ciz(ax, k)
            for cc, *_ in SATIR:
                if cc == "C1-R32" and k == "omega":
                    continue
                yy = c.y + 9.5 + (36.0 - 16.0) * (YP[cc] + .6) / 6.0
                cv.text(c.x + c.w - 1.5, yy, fmt(mean(cc, k), 3), fontsize=small, color=INK, ha="right", va="center")
            if k == "sigma":
                kontrast(ax)
    cv.save(STEM, OUT, message="ImageNet initialization moves only the ViT toward the CNN panel on similarity; the "
            "ResNet-18 cells coincide.", sources=[V1.J4P, V1.J2P, V1.HTP])
    import json
    mp = OUT / f"{STEM}.fig.json"
    m = json.loads(mp.read_text(encoding="utf-8"))
    m["sablon"] = "ortak_satirli_katlar"
    _v3.yaz(mp, json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    deg = []
    for c, *_ in SATIR:
        for k in ("sigma", "rho", "omega"):
            if c == "C1-R32" and k == "omega":
                continue
            for m_ in RUNS[c]:
                ln = V1.FOY_RUN.get(m_) or (1745 if m_ == "ResNet18_AT_s1001" else None)
                deg.append(_v3.deger(f"run {m_} {k}", VAL[m_][k], V1.J4P, f"b4.model_tablosu.{m_}.yari_log.{k}", "read as stored", ln))
            deg.append(_v3.deger(f"cell {c} mean {k}", mean(c, k), V1.J4P, "; ".join(f"b4.model_tablosu.{m_}.yari_log.{k}" for m_ in RUNS[c]),
                                 "mean of the cell's runs", V1.FOY_CELL.get(c)))
    deg += [_v3.deger("A sigma scr (H1)", D["A"], V1.J4P, "b4.F_B4.karsitliklar.H1.kestirim", "read as stored", 1526),
            _v3.deger("I sigma (H2)", D["I"], V1.J4P, "b4.F_B4.karsitliklar.H2.kestirim", "read as stored", 1527),
            _v3.deger("rho band", DELTA, V1.J4P, "meta.delta", "read as stored", 1532)]
    _v3.kanit(STEM, OUT, NO, deg, FOY, f"{_v3.V3}/fig_cells_v3.py --uslup {NO}", {"okunan_anahtarlar": OKUNAN})
    _v3.ajan(STEM, OUT, 0, dogrudan_etiket=(True, "rows name the cells, no legend needed"))
    print("PASS", STEM, H)


if __name__ == "__main__":
    main()
