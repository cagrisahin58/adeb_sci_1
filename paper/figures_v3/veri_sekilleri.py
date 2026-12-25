#!/usr/bin/env python
"""The v3 data figures (13), one function per build stem.

    python -B -X utf8 paper/figures_v3/veri_sekilleri.py <stem> [...]      (no stem: all)

Data come from the v1 data rules (veri() of paper/figures/charts/fig_*.py: imported read-only, each checks
its values against results/C1_REFERANS_FOYU.md) and, for the two addendum figures, straight from
results/q1/curutme_2026-11-08. Nothing here reuses v1 or v2 drawing code. Presentation patterns: kart
(source_gap_split, cells_interaction), ortak_cerceve (similarity_matrix, addendum_sigma_omega), aralikli_dizi
(attack_side, protocol_settings), cizgili_izgara (gradient_alignment, spread_clean_gap), satir_tablosu
(estimates_forest), acik_panel (protocol_sets, addendum_sensitivity), dogrudan_etiket (epsilon_sweep),
dikey_yigin (feature_degradation): none more than twice.
"""
import json
import sys
import tempfile
from pathlib import Path

import _v3
from _kart3 import *  # noqa: F401,F403
from _kart3 import D_, f

SEK = {}
PAD = 2.1                       # points between tick labels and axis name: their text boxes stay apart (QC D4)


def sekil(fn):
    SEK[fn.__name__] = fn
    return fn


# ------------------------------------------------------------------ 7
@sekil
def source_gap_split():
    D, foy, okunan = _v3.veri_v1("source_gap_split").veri()
    SF = Path("results/C1_REFERANS_FOYU.md").read_text(encoding="utf-8").splitlines()
    OZ_ = {"symmetric part": "simetrik pay ", "directional part": "yonlu pay ", "gap G": "K-a ayrintisi: D_s "}

    def foy7(k, j, nm, v):
        """The sheet line of one value, checked: the value must stand in its own cell or slot of that line."""
        if k == "in":
            n = 1930 + j
            h = [q.strip() for q in SF[n - 1].strip("|").split("|")]
            bas = [q.strip() for q in SF[1927].strip("|").split("|")]
            hc_ = h[bas.index({"symmetric part": "Simetrik pay", "directional part": "Yonlu pay", "gap G": "D_k", "share q": "q_k"}[nm])]
            ok = h[0] == str(j + 1) and hc_ == {"gap G": f"{v:.4f}", "directional part": f"{v:+.3f}"}.get(nm, f"{v:.3f}")
        else:
            q_, a_ = {"c10": (1587, 1593), "c100": (1838, 1848)}[k]
            n = q_ if nm == "share q" else a_
            bas = "(q_s: " if nm == "share q" else OZ_[nm]
            t = SF[n - 1].split(bas, 1)[1].split(")" if nm == "share q" else ";", 1)[0].split(" / ")
            ok = SF[n - 1].startswith("| K-a, simetrik oran" if nm == "share q" else "K-a ayrintisi") and t[j] == f"{v:.3f}"
        if not ok:
            raise SystemExit(f"fig7 {k} {j + 1} {nm} {v}: not at sheet line {n}")
        return n
    H, hc = 61.0, 48.0
    cv = tuval("double", H, 4, "serit")
    w = (W2 - 1 - 3) / 3
    ks, deg = [], []
    for i, (k, ad, sat, not_) in enumerate((("c10", "CIFAR-10", ["seed pair 1", "seed pair 2", "seed pair 3"], "n = 3 seed pairs"),
                                            ("c100", "CIFAR-100", ["seed pair 1", "seed pair 2", "seed pair 3"], "n = 3 seed pairs"),
                                            ("in", "ImageNetV2, descriptive", ["Singh, small", "Singh, base", "Liu, base"], "n = 3"))):
        d = D[k]
        c = kart(cv, ad, .5 + i * (w + 1.5), .5, w, hc, tint="k_coz", note=not_)
        ax = c.axes(left=19.0, right=10.5, top=12.5, bottom=9.75, grid=None)
        eksen(ax, (0, .5), (2.55, -.55), [0, .1, .2, .3, .4, .5], xl="source gap G (log units)", yt=[0, 1, 2], ylab=sat)
        ax.xaxis.labelpad = PAD
        for j in range(3):
            s, r, g = d["sym"][j], d["dir"][j], d["D"][j]
            ax.barh(j, s, .33, color=renk("sym"), lw=0, zorder=2)
            if r >= 0:
                ax.barh(j, r, .33, left=s, color=renk("dir"), lw=0, zorder=2)
            else:
                # lower than the bar under it, so that the end of the symmetric part (its value) stays in sight
                ax.barh(j, -r, .15, left=g, facecolor=P.structural["dir_acik"], edgecolor=renk("dir"), lw=.8, zorder=3)
            ax.plot([g, g], [j - .38, j + .38], color=INK, lw=1.2, zorder=5, solid_capstyle="butt")
            kucuk = j in d["payda_kucuk"]
            assert kucuk == (g <= d["delta"])
            q = f(d["q"][j], 3) + ("*" if kucuk else "")          # printed, because the stored mean of q (sheet line 1945) contains it
            cv.text(c.x + c.w - 1.5, c.y + 12.8 + (hc - 22.25) * (j + .55) / 3.1, q, fontsize=KF, color=INK if not kucuk else MUTED, ha="right", va="center")
            for nm, v in (("symmetric part", s), ("directional part", r), ("gap G", g), ("share q", d["q"][j])):
                deg.append(D_(f"{k} pair {j + 1} {nm}", v, d["path"], f"b2.F_B2.K-a.{dict(zip(('symmetric part', 'directional part', 'gap G', 'share q'), ('simetrik_pay', 'yonlu_pay', 'D', 'q')))[nm]}[{j}]", "read as stored, v1 data rule", foy7(k, j, nm, v)))
        cv.text(c.x + c.w - 1.5, c.y + 10.0, "share q", fontsize=KF, color=MUTED, ha="right", va="center")
        if k == "in":
            ax.axvline(d["delta"], color=MUTED, lw=LW, ls=(0, (3, 2)), zorder=1)
            m3, lim = sum(d["q"]) / 3, d["delta"]
            assert d["payda_kucuk"] == [2] and abs(m3 - yukle(d["path"])["b2"]["F_B2"]["K-a"]["sinama"]["ort"]) < 1e-12
            deg += [D_("in, registered limit on G", lim, d["path"], "meta.delta", "D_s <= 0.10: q_s not meaningful, K-a undecided (raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md:60)", 1926),
                    D_("in, stored mean of q, not printed", m3, d["path"], "b2.F_B2.K-a.sinama.ort", "mean of all three pairs, the starred one included; without it (1.364 + 0.682) / 2 = 1.023", 1945)]
        ks.append(c)
    cv.title_strip(ks)
    lejant(cv, 10.5)
    x = anahtar(cv, 3.0, H - 3.4, [("dikkesik", MUTED, f"registered limit on G, {f(lim)}")])
    cv.text(x + .3, H - 3.4, f"*  G at or below {f(lim)}: q not interpreted", fontsize=KF, color=INK, ha="left", va="center")
    anahtar(cv, 3.0, H - 7.8, [("kare", renk("sym"), "symmetric part"), ("kare", renk("dir"), "directional part"), ("kare", P.structural["dir_acik"], "negative directional part"),
                               ("dik", INK, "total gap G")])
    son(cv, "source_gap_split", "Most of ViT-Tiny's source gap is symmetric on both CIFAR sets.", [D[k]["path"] for k in D], deg, foy,
        "Source gap split into its two parts. Bar length gives the symmetric part and the directional part of the gap G per pair; the upright "
        "line is G, the right column the symmetric share q. A light negative part narrows the gap, so q exceeds one; the starred "
        "G lies below the registered limit, so its q is not interpreted.")




# ------------------------------------------------------------------ 8
@sekil
def similarity_matrix():
    m = _v3.veri_v1("similarity_matrix")
    D, foy, okunan, girdi = m.veri()
    import numpy as np
    from matplotlib.patches import Rectangle
    B = [-1.7, -1.1, -.85, -.7, -.55, -.2]
    H = 66.0
    cv = tuval("double", H, 4, "serit", "ortak_cerceve")
    w = (W2 - 4 - 3) / 3
    AILE = {"V-scr": "vit", "V-IN": "vit", "ViT (C100)": "vit", "transformer": "vit", "R224-scr": "r224", "R224-IN": "r224", "CNN (pair)": "cnn_cift",
            "R32": "r32", "ResNet (C100)": "r32", "panel": "panel", "secondary": "xcit"}
    ks, deg = [], []
    src = {"cifar10": "results/q1/konsey_b10_gradyan/mantel_cifar10.json", "cifar100": "results/q1/konsey_b10_gradyan/mantel_cifar100.json",
           "imagenetv2": "results/q1/konsey_b10_gradyan/mantel_imagenetv2.json"}
    for i, (k, d) in enumerate(D.items()):
        M = np.array(d["P"], float)
        n = len(M)
        assert np.nanmin(M) >= B[0] and np.nanmax(M) <= B[-1]
        c = kart(cv, d["title"], 2.0 + i * (w + 1.5), 1.5, w, 53.0, note=f"n = {n} models")
        s = 36.5
        L = w - s - 1.5
        ax = c.axes(left=L, right=1.5, top=10.5, bottom=53.0 - 10.5 - s, grid=None)
        for a in range(n):
            for b_ in range(n):
                if a != b_:
                    ax.add_patch(Rectangle((b_ - .5, a - .5), 1, 1, fc=ISI[int(np.clip(np.searchsorted(B, M[a, b_], side="right") - 1, 0, 4))], ec="none", lw=0, antialiased=False))
        ax.set_xlim(-.5, n - .5)
        ax.set_ylim(n - .5, -.5)
        for q in ax.spines.values():
            q.set_visible(False)
        ax.tick_params(length=0, pad=5, labelsize=KF)
        ax.set_xticks([])
        ys, labs = [], []
        for a, b, lab in [(a, b, l.replace("\n", " ")) for a, b, l in d["bounds"]]:
            e = AILE.get(lab)
            if e is None:
                raise SystemExit(f"unknown group {lab}")
            for r in ((-.5 - n * .036, a - .5 + .06, n * .022, b - a - .12), (a - .5 + .06, -.5 - n * .036, b - a - .12, n * .022)):
                ax.add_patch(Rectangle(r[:2], r[2], r[3], fc=renk(e), ec="none", clip_on=False))
            for v in (a, b):
                if 0 < v < n:
                    ax.axhline(v - .5, color="white", lw=LK)
                    ax.axvline(v - .5, color="white", lw=LK)
            ys.append((a + b - 1) / 2)
            labs.append(lab.replace(" (C100)", "").replace("CNN (pair)", "CNN"))
        ax.set_yticks(ys, labs)
        ks.append(c)
        o = d["order"]
        deg += [D_(f"{d['title']} {o[a]} | {o[b]}", float(M[a, b]), src[k], f"log_tau_matrisi[{o[a]}][{o[b]}]", "cell shade by bin") for a in range(n) for b in range(a)]
    cv.title_strip(ks)
    cv.card(None, "", 2.0, H - 9.5, W2 - 4, 8.0, tint="kart_beyaz", frame="none", n_exempt="key to the cell shades")
    x = anahtar(cv, 4.0, H - 5.5, [("kare", ISI[j], f"{f(B[j], 2)} to {f(B[j + 1], 2)}") for j in range(5)], 2.6)
    cv.text(x + 1.0, H - 5.5, "log similarity, darker is closer", fontsize=KF, color=MUTED, ha="left", va="center")
    cv.outer_frame()
    son(cv, "similarity_matrix", "Seeds of the scratch-trained ViT-Tiny resemble each other and not the CNN panel.", girdi, deg, foy,
        "Pairwise symmetric similarity. Cell shade gives log τ̄ (split-half) for every model pair on CIFAR-10, CIFAR-100 and "
        "ImageNetV2, in five steps near the joint quintiles, bounds rounded; the diagonal is undefined and left white. Edge strips color the model family. "
        "Seeds of the scratch-trained ViT-Tiny form a dark block, pale against the CNN panel.", sablon="ortak_satirli_katlar")


# ------------------------------------------------------------------ 9
@sekil
def cells_interaction():
    m = _v3.veri_v1("cells_interaction")
    D, foy, okunan = m.veri()
    runs, val, cm = D["runs"], D["val"], D["cm"]
    SAT = [("V-scr", "vit", 0, "ViT-Tiny", "scratch"), ("V-IN", "vit", 1, "ViT-Tiny", "ImageNet"), ("R224-scr", "r224", 0, "ResNet-18", "scratch"),
           ("R224-IN", "r224", 1, "ResNet-18", "ImageNet"), ("C1-R32", "r32", 0, "R32", "scratch")]
    YP = [0, 1, 2.5, 3.5, 5.4]
    ort = lambda c, k: cm[c][k] if c in cm else sum(val[q][k] for q in D["r32"]) / 3  # noqa: E731
    H = 65.0
    cv = tuval("double", H, 5, "harf")
    ws = [88.0, 43.0]
    ws.append(W2 - 1 - 3 - sum(ws))
    TAN = [("sigma", "Panel similarity σ", "n = 12 runs", (-1.06, -.57), [-1, -.9, -.8, -.7, -.6], "σ, mean log similarity to the CNN panel", "k_vit"),
           ("rho", "Direction ρ", "n = 12", (-.155, .125), [-.1, 0, .1], "ρ, log scale", "k_coz"),
           ("omega", "Vulnerability ω", "n = 9", (3.84, 4.05), [3.9, 4.0], "ω = log w, w in %", "k_coz")]
    x, ks, deg = .5, [], []
    KAY = {3: (-.24, 0, .24), 2: (-.14, .14)}          # runs of a cell are staggered across the value axis only
    for (k, ad, nt, xl, xt, xlab, tint), w in zip(TAN, ws):
        c = kart(cv, ad, x, .5, w, H - 1, tint=tint, note=nt, harf="abc"[len(ks)])
        genis = k == "sigma"
        ax = c.axes(left=31.0 if genis else 4.0, right=21.5 if genis else 3.0, top=11.0, bottom=10.0, grid=None)
        eksen(ax, xl, (6.1, -.6), xt, xl=xlab, yt=YP if genis else [], ylab=[f"{a}, {b}" for *_, a, b in SAT] if genis else [])
        if k == "rho":
            ax.axvspan(-D["delta"], D["delta"], color=BANT, lw=0, zorder=.4)
            ax.axvline(0, color=MUTED, lw=LW, zorder=1)
            yazi(ax, .012, 4.25, "±0.10\nband", ha="left", c=MUTED, linespacing=1.4)
        for a, b in ((0, 1), (2, 3)):
            ax.plot([ort(SAT[a][0], k), ort(SAT[b][0], k)], [YP[a], YP[b]], color=renk(SAT[a][1]), lw=LK, zorder=2)
        for (cc, e, dolu, *_), y in zip(SAT, YP):
            if cc == "C1-R32" and k == "omega":
                continue
            ax.plot([ort(cc, k)] * 2, [y - .36, y + .36], color=INK, lw=LK, zorder=3, solid_capstyle="butt")
            isaret(ax, [val[q][k] for q in runs[cc]], [y + q for q in KAY[len(runs[cc])]], e, dolu)
            for q in runs[cc]:
                ln = m.FOY_RUN.get(q) or (1745 if q == "ResNet18_AT_s1001" else None)
                deg.append(D_(f"run {q} {k}", val[q][k], m.J4P, f"b4.model_tablosu.{q}.yari_log.{k}", "read as stored", ln))
            deg.append(D_(f"cell {cc} mean {k}", ort(cc, k), m.J4P, "; ".join(f"b4.model_tablosu.{q}.yari_log.{k}" for q in runs[cc]), "mean of the cell's runs", m.FOY_CELL.get(cc)))
        if genis:
            # each shift is the ImageNet minus scratch step of one architecture; I(sigma) is their difference
            dv, dr = cm["V-IN"][k] - cm["V-scr"][k], cm["R224-IN"][k] - cm["R224-scr"][k]
            assert abs(dv - dr - D["I"]) < 1e-9
            xb, t = -.5555, ax.get_yaxis_transform()
            cx = c.x + c.w - 20.7
            sy = lambda y: c.y + 11.0 + (H - 1 - 21.0) * (y + .6) / 6.7  # noqa: E731
            for (y0, y1), v in (((0, 1), dv), ((2.5, 3.5), dr)):
                cv.text(cx + 1.5, sy((y0 + y1) / 2), f"shift {f(v, 3, True)}", fontsize=KF, color=INK, ha="left", va="center")
                cizgi(cv, [(cx, sy(y0)), (cx + .8, sy(y0)), (cx + .8, sy(y1)), (cx, sy(y1))], MUTED)
            bx_ = cx + 18.6                                  # one bracket joins the two shifts; its tick ends at their difference
            cizgi(cv, [(bx_, sy(.5)), (bx_ + 1.0, sy(.5)), (bx_ + 1.0, sy(3.0)), (bx_, sy(3.0))], VURGU)
            cizgi(cv, [(bx_ + 1.0, sy(1.75)), (bx_, sy(1.75))], VURGU)
            cv.text(bx_ - .6, sy(1.75) - 1.8, "difference", fontsize=KF, color=VURGU, ha="right", va="center")
            cv.text(bx_ - .6, sy(1.75) + 1.8, f"I(σ) {f(D['I'], 3, True)}", fontsize=KF, color=VURGU, ha="right", va="center", fontweight="semibold")
            x0, x1 = cm["V-scr"][k], cm["R224-scr"][k]
            cy = 4.62
            ax.plot([x0, x0], [.5, cy], color=KURAL, lw=LW, zorder=.6)
            ax.plot([x1, x1], [3.0, cy], color=KURAL, lw=LW, zorder=.6)
            ax.annotate("", (x1, cy), (x0, cy), arrowprops=dict(arrowstyle="<->", color=MUTED, lw=LW, shrinkA=0, shrinkB=0, mutation_scale=5))
            yazi(ax, (x0 + x1) / 2, cy - .62, f"A(σ, scr) = {f(D['A'], 3)}", ha="center")
            deg += [D_("ViT shift", dv, m.J4P, "b4.F_B4.karsitliklar.H2.hucre_ort", "V-IN minus V-scr cell means"),
                    D_("ResNet shift", dr, m.J4P, "b4.F_B4.karsitliklar.H2.hucre_ort", "R224-IN minus R224-scr cell means")]
        x += w + 1.5
        ks.append(c)
    deg += [D_("A sigma scr (H1)", D["A"], m.J4P, "b4.F_B4.karsitliklar.H1.kestirim", "read as stored", 1526),
            D_("I sigma (H2)", D["I"], m.J4P, "b4.F_B4.karsitliklar.H2.kestirim", "read as stored", 1527),
            D_("rho band", D["delta"], m.J4P, "meta.delta", "read as stored", 1532)]
    son(cv, "cells_interaction", "ImageNet initialization moves only the ViT toward the CNN panel on similarity.", [m.J4P, m.J2P, m.HTP], deg, foy,
        "Two-by-two cells on CIFAR-10. Marks are single runs (open from scratch, filled ImageNet), upright rules cell means and joined "
        "rules one architecture, split-half on the log scale. (a) Panel similarity σ with A(σ, scr) (H1) and I(σ) (H2), the difference of "
        "the two shifts; (b) Direction ρ with the equivalence band; (c) Vulnerability ω, without R32, outside the design.")


def cizgi(cv, pts, c, lw=LW):
    from matplotlib.lines import Line2D
    q = [cv.inches(*p) for p in pts]
    cv.fig.add_artist(Line2D([a for a, _ in q], [b for _, b in q], transform=cv.fig.dpi_scale_trans, color=c, lw=lw, zorder=5))


# ------------------------------------------------------------------ 10
@sekil
def attack_side():
    m = _v3.veri_v1("attack_side")
    D, foy, okunan = m.veri()
    J = next(iter(okunan))
    SIRA = [("V-scr", "vit", 0), ("V-IN", "vit", 1), ("R224-scr", "r224", 0), ("R224-IN", "r224", 1), ("R32", "r32", 0)]
    MK = {"pgd": ("|", "PGD-10"), "mi": ("x", "momentum PGD"), "tgr": ("+", "TGR (ViT only)")}
    H = 75.0
    cv = tuval("single", H, 1, "yok", "aralikli_dizi")
    c = kart(cv, "Panel-mean log transfer by attack", .5, .5, W1 - 1, H - 1, note="n = 12 sources")
    ax = c.axes(left=21.5, right=2.5, top=10.5, bottom=16.5, grid=None)
    y, yt, yl, deg = 0.0, [], [], []
    for cell, e, dolu in SIRA:
        rows = [r for r in D["rows"] if r[1] == cell]
        y0 = y
        for r in rows:
            S, sec = D["src"][r[0]]["S_tam"], D["sel"][r[0]]
            ax.plot([min(S.values()), max(S.values())], [y, y], color=KURAL, lw=LW, zorder=1)
            for a, v in S.items():
                ax.plot([v], [y], ls="none", marker=MK[a][0], ms=5.0 if a != "pgd" else 6.0, mec=renk(e), mew=1.2, zorder=3)
                deg.append(D_(f"{r[0]} {a}", v, J, f"b5.*.kaynaklar.{r[0]}.S_tam.{a}", "read as stored", D["lines"][r[0]]))
            ax.plot([S[sec]], [y], ls="none", marker="o", ms=7.5, mfc="none", mec=INK, mew=0.8, zorder=4)
            yt.append(y)
            yl.append(f"{cell}  {r[0][-4:]}")
            y += 1
        y += .7
    eksen(ax, (2.18, 2.92), (y - .9, -.7), [2.2, 2.4, 2.6, 2.8], xl="L(m), mean over the panel (T in %)", yt=yt, ylab=yl)
    x = anahtar(cv, 2.0, H - 7.2, [(MK[a][0], INK, MK[a][1]) for a in ("pgd", "mi", "tgr")], 3.0)
    anahtar(cv, 2.0, H - 3.2, [("halka", INK, "attack kept by cross-fitted selection")])
    cv.text(W1 - 2.0, H - 3.2, f"TGR kept: {D['n_tgr']} of {D['n_vit']}", fontsize=KF, color=INK, ha="right", va="center")
    deg += [D_("ViT sources with TGR selected", D["n_tgr"], J, "secilen_tam_orneklem", "count"), D_("ViT sources", D["n_vit"], J, "kaynaklar", "count")]
    son(cv, "attack_side", "No ViT source transfers best with token gradient regularization.", list(okunan), deg, foy,
        "Transfer by attack, per source. Position gives the panel-mean log transfer L(m) of each source under PGD-10, momentum PGD and, "
        "for ViT sources, token gradient regularization (TGR); color gives the model family. Rings mark the attack kept by cross-fitted "
        "selection, and TGR is never kept.", sablon="tek_kart_veri")


# ------------------------------------------------------------------ 11
@sekil
def gradient_alignment():
    m = _v3.veri_v1("gradient_alignment")
    D, foy, okunan, girdi = m.veri()
    import numpy as np
    H = 92.0
    cv = tuval("double", H, 4, "serit", "cizgili_izgara")
    w, h = (W2 - 1 - 4) / 3, (H - 1 - 9) / 2
    TIP = {"mixed": (GRIA, "+", 1), "CNN-CNN": (INK, "x", 1), "T-T": (renk("vit"), "^", 1)}
    deg, ust = [], []
    for i, (k, d) in enumerate(D.items()):
        for r, (cx, ty, rs, ad) in enumerate((("c", "t", "rs_h", d["title"]), ("cr", "tr", "rs_r", f"{d['title']}, residual"))):
            c = kart(cv, ad, .5 + i * (w + 2), .5 + r * (h + 1.5), w, h, note=f"n = {d['pairs']} pairs")
            ax = c.axes(left=13.0, right=2.0, top=9.0, bottom=9.0, grid=None)
            X, Y, T = np.asarray(d[cx]), np.asarray(d[ty]), np.asarray(d["typ"])
            px, py = np.ptp(X) * .07, np.ptp(Y) * .07
            eksen(ax, (X.min() - px, X.max() + px), (Y.min() - 1.6 * py, Y.max() + py), sol=True,
                  xl="gradient cosine c" if r == 0 else "c, main effects removed", yl=("log similarity" if r == 0 else "residual") if i == 0 else None)
            for e_, adim in ((ax.xaxis, (.2, .1)), (ax.yaxis, (.5, .2))):
                a_, b_ = e_.get_view_interval()
                st_ = next(q for q in adim if (b_ - a_) / q >= 2.0) if (b_ - a_) / adim[-1] >= 2.0 else adim[-1]
                e_.set_ticks([round(q * st_, 2) for q in range(int(np.ceil(a_ / st_ - 1e-9)), int(np.floor(b_ / st_ + 1e-9)) + 1) if q * st_ > a_ + .09 * (b_ - a_)])
                e_.set_major_formatter(lambda v, _: f(v, 1))
            for t, (col, mk, dolu) in TIP.items():
                s = T == t
                ax.plot(X[s], Y[s], ls="none", marker=mk, ms={"mixed": 2.7, "CNN-CNN": 2.3, "T-T": 3.4}[t], mfc=col, mec="white" if t == "T-T" else col, mew=.3 if t == "T-T" else .7, zorder={"mixed": 2, "CNN-CNN": 3, "T-T": 4}[t])
            ax.text(.03, .97, f"r = {f(d[rs], 3)}", transform=ax.transAxes, ha="left", va="top", fontsize=KF, color=VURGU, fontweight="semibold")
            deg.append(D_(f"{ad} Spearman r", d[rs], d["kaynak"], f"sinamalar.{'ham' if r == 0 else 'ana_etki_artik'}", "read as stored", d["foy"][0]))
            deg.append(D_(f"{ad} points", int(len(X)), d["kaynak"], "c_matrisi, log_tau_matrisi upper triangles" + (", additive model effects removed" if r else ""), "count of plotted pairs"))
            ust.append(c)
    cv.title_strip(ust)
    for j in (1, 2):
        cv.rule("v", .5 + j * (w + 2) - 1.0, 2.0, H - 9.0)
    lejant(cv, 5.5)
    anahtar(cv, 3.0, H - 3.5, [("x", INK, "CNN and CNN"), ("^", renk("vit"), "transformer and transformer"), ("+", GRIA, "mixed pair")])
    cv.text(W2 - 2.0, H - 3.5, "every permutation p is at its floor", fontsize=KF, color=MUTED, ha="right", va="center")
    son(cv, "gradient_alignment", "Input-gradient alignment rises with similarity, also after model main effects are removed.", girdi, deg, foy,
        "Input-gradient alignment against similarity. Each point is a model pair: cosine c between input gradients on clean images against "
        "log τ̄ on CIFAR-10, CIFAR-100 and ImageNetV2; the lower row removes additive model main effects from both. Panels print the "
        "Spearman r; every permutation p is at its floor (Table~\\ref{tab:mantel}).")


# ------------------------------------------------------------------ 12
@sekil
def estimates_forest():
    """Merged on 25 Dec 2026 with addendum_sensitivity (kept below, no longer installed): every estimate and interval of both."""
    m = _v3.veri_v1("estimates_forest")
    D, foy, okunan = m.veri()
    R = {r[0]: r for k in "ab" for r in D[k]}
    EJ = CUR + "kesif_ek_okumalar.json"
    J8P = kaynak12(okunan, "ImageNetV2")
    EK2 = "raporlar/konsey_2026-10-29/ON_KAYIT_EK_CURUTME_2026-11-08.md"
    KOS = [("ε 8/255, PGD-10 (main)", "results/q1/konsey_ayrisim_b4.json", "eps8_secilen"), ("ε 4/255", CUR + "B109_ayrisim_e4.json", "eps4"),
           ("ε 16/255", CUR + "B109_ayrisim_e16.json", "eps16"), ("PGD-50", CUR + "B109_ayrisim_pgd50.json", "pgd50"), ("last checkpoint", CUR + "B118_ayrisim_son.json", "son")]
    KV = {k: yukle(p)["b4"]["F_B4"]["karsitliklar"] for _, p, k in KOS}
    HU = yukle(EJ)["a_hucre_duzeyi"]
    FS = {(j, f"H{q}"): 2803 + 3 * j + q for j in range(1, 5) for q in (1, 2, 3)}          # checked line by line below
    FR = {1: 2845, 2: 2849, 3: 2853, 4: 2857}
    SF = Path("results/C1_REFERANS_FOYU.md").read_text(encoding="utf-8").splitlines()

    def satir(n, bas, v):                                   # the named sheet line must carry the start and the value
        t = SF[n - 1]
        if not t.startswith(bas) or f"{v:+.3f}" not in t:
            raise SystemExit(f"sheet line {n}: {bas!r} {v:+.3f} not in {t[:120]!r}")
        return n
    d_ = D["delta"]
    rh, top, alt, L0, g, VX = 3.9, 8.75, 8.15, 34.0, 2.5, 11.9
    h1 = top + 6 * rh + alt
    H = .5 + 2 * h1 + 1.5 + 1.5 + 5.5
    cv = tuval("double", H, 4, "serit", "acik_panel")
    w = (W2 - 1 - L0 - 2 * g) / 3
    deg, fd, sayi = [], [], [0]

    def cizdir(ax, c, y, e, c90, c95, col=INK, mk="o", ph=rh, kalin=False, ms=3.8, yd=None, ic=None):          # ic: value printed inside the axes at this x; yd: row of the printed value when the marks stand off it
        if c95 is not None:
            ax.plot(c95, [y, y], color=col, lw=LW, zorder=3)
        ax.plot(c90, [y, y], color=col, lw=2.0, zorder=3, solid_capstyle="butt")
        if mk:
            ax.plot([e], [y], ls="none", marker=mk, ms=ms, mfc=col, mec=col, mew=.8 if mk == "|" else .4, zorder=4)
        kwt = dict(fontsize=KF, color=col if col == VURGU else INK, va="center", fontweight="semibold" if kalin else "normal")
        sayi[0] += 1
        if ic is not None:
            ax.text(ic, y + .05, f(e, 3, True), ha="center", **kwt)
            return
        cv.text(c.x + c.w - 1.9, c.y + top + ph * ((y if yd is None else yd) + .5) + .25, f(e, 3, True), ha="right", **kwt)

    # upper row: the three contrasts of the two-by-two design, one row per condition
    KK = "results/q1/konsey_kayit_kurallari.json"                 # the registered sizes of H1 and H2 from their own records
    KS = {q["kimlik"]: (n_, q) for n_, q in enumerate(yukle(KK)["sinamalar"]) if q["blok"] == "B4"}
    b1, b2 = (KS[k][1]["ongorulen_buyukluk"]["deger"] for k in ("H1", "H2"))
    assert (b1, b2) == (-.2, .1) and b1 == D["thr"]
    # two shades, two meanings: BEK a predicted size (ON_KAYIT:54 no decision criterion; ON_KAYIT_EK_CURUTME:144), BANT the equivalence band of H3 and K-b
    BEK = P.structural["dir_acik"]
    TAN = [("H1", "H1, A(σ, scr)", (-.63, -.07), [-.6, -.4, -.2], (-.63, b1), (-d_,), (-.15,)),
           ("H2", "H2, I(σ)", (-.04, .53), [0, .2, .4], (b2, .53), (d_,), (0.0,)),
           ("H3", "H3, A(ρ)", (-.14, .14), [-.1, 0, .1], (-d_, d_), (-d_, d_), (-d_, d_))]
    lab = [a for a, *_ in KOS] + ["main, logit"]
    ks = []
    for i, (k, ad, xl, xt, bolge, c1, c2) in enumerate(TAN):
        sol = L0 if i == 0 else 0
        c = kart(cv, ad, .5 + (0 if i == 0 else L0) + i * (w + g), .5, w + sol, h1, n_exempt="the six rows are conditions of one estimate")
        ax = c.axes(left=sol + 1.0, right=VX, top=top, bottom=alt, grid=None)
        eksen(ax, xl, (5.5, -.5), xt, xl="log or logit units", yt=range(6) if i == 0 else [], ylab=lab if i == 0 else [])
        ax.xaxis.labelpad = PAD
        ax.fill_between(bolge, -.5, 4.5, color=BANT if k == "H3" else BEK, lw=0, zorder=.3)
        for q in c1:                                         # main registration, first row
            ax.plot([q, q], [-.5, .5], color=VURGU, lw=LK, ls=(0, (2, 1)), zorder=1)
        for q in c2:                                         # second addendum, rows two to five
            ax.plot([q, q], [.5, 4.5], color=VURGU, lw=LK, ls=(0, (2, 1)), zorder=1)
        if k == "H3":
            ax.axvline(0, color=INK, lw=LW, zorder=1)
        ax.axhline(4.5, .02, 1, color=KURAL, lw=LW, zorder=.5)
        for j, (a, p, kk) in enumerate(KOS):
            q = KV[kk][k]
            cizdir(ax, c, j, q["kestirim"], q["ci90"], q["ci95"])
            n = satir(FS[(j, k)], "| " + ("", "eps 4/255", "eps 16/255", "PGD-50", "son kontrol noktasi")[j] + f" | {k} |", q["kestirim"]) if j else satir(1525 + int(k[1]), f"| {k}, ", q["kestirim"])
            deg.append(D_(f"{k} {a}: estimate, 90%, 95%", [q["kestirim"], *q["ci90"], *q["ci95"]], p, f"b4.F_B4.karsitliklar.{k}.kestirim, ci90, ci95", "read as stored", n))
            if j:
                fd.append((f"{k} {a}", q["kestirim"], 3))
            else:
                assert [q["kestirim"], *q["ci90"], *q["ci95"]] == [R[f"{k}, log"][3]["e"], *R[f"{k}, log"][3]["c90"], *R[f"{k}, log"][3]["c95"]]
        r = R[f"{k}, logit"]
        cizdir(ax, c, 5, r[3]["e"], r[3]["c90"], r[3]["c95"], mk="D", ms=3.5)
        deg.append(D_(f"{k} main, logit scale: estimate, 90%, 95%", [r[3]["e"], *r[3]["c90"], *r[3]["c95"]], "results/q1/konsey_ayrisim_b4.json", f"b4.duyarlilik.yari_logit.{k}.kestirim, ci90, ci95", "read as stored", r[4]))
        ks.append(c)
    deg += [D_("H1 registered size", b1, KK, f"sinamalar[{KS['H1'][0]}].ongorulen_buyukluk.deger", "read as stored; ON_KAYIT_2026-10-29.md:70", 2534),
            D_("H2 registered size", b2, KK, f"sinamalar[{KS['H2'][0]}].ongorulen_buyukluk.deger", "read as stored; ON_KAYIT_2026-10-29.md:72", 2535),
            D_("refutation limit, main registration: H1, H2 (90% interval inside), H3 (size, 95% interval off zero)", [-d_, d_], "results/q1/konsey_ayrisim_b4.json", "meta.delta", "raporlar/konsey_2026-10-29/ON_KAYIT_2026-10-29.md:70, 72, 74; first row", 2534), D_("margin delta", d_, "results/q1/konsey_ayrisim_b4.json", "meta.delta", "read as stored", 1532),
            D_("refutation limits, second addendum: H1, H2", [-.15, 0.0], EK2, "sections 11 and 12, column 'H yanlissa'", "lines 140, 141, 156, 157; rows two to five")]
    E2 = Path(EK2).read_text(encoding="utf-8")
    for q in ("| ≤ −0,20 | > −0,15 |", "| ≥ +0,10 | ≤ 0 |", "| > −0,15 |"):
        assert q in E2, q

    # lower row, left: the ViT's own directional term under the five conditions
    y2 = .5 + h1 + 1.5
    wa = 77.0
    a_ = kart(cv, "ρ(V-scr) in five conditions", .5, y2, wa, h1, note="n = 3 seeds")
    ax = a_.axes(left=L0 - 1.0, right=VX + 2.0, top=top, bottom=alt, grid=None)
    # seven text lines on the height of six rows: the interval of the 16/255 row is printed under its value, in the value column
    y0, ps = -.1, 3.5 / rh                                                  # 3.5 mm between text lines keeps the text boxes apart (QC D4)
    YA = [y0 + ps * q for q in (0, 2, 3, 5, 6)]
    KAY = [.07, 0, 0, 0, -.06]                                              # marks of the first and last row stay clear of the axes ends
    XA = (-.165, .18)
    eksen(ax, XA, (5.5, -.5), [-.1, 0, .1], xl="ρ, log units", yt=YA, ylab=["main (K-b, registered)"] + [q for q, *_ in KOS[1:]])
    ax.fill_between([-d_, d_], -.5, .32, color=BANT, lw=0, zorder=.3)
    ax.xaxis.labelpad = PAD
    for q in (-d_, d_):
        ax.plot([q, q], [-.5, .32], color=VURGU, lw=LK, ls=(0, (2, 1)), zorder=1)
        ax.plot([q, q], [YA[1] - .5, 5.5], color=MUTED, lw=LW, ls=(0, (3, 2)), zorder=.6)
    for u in ([-.5, .32], [YA[1] - .5, 5.5]):
        ax.plot([0, 0], u, color=INK, lw=LW, zorder=1)
    q16 = HU["eps16"]["hucreler"]["V-scr"]["rho"]["ci90"]
    satir_mm = lambda y_: a_.y + top + rh * (y_ + .5) + .25  # noqa: E731
    cv.text(a_.x + a_.w - 1.9, satir_mm(YA[2] + ps), f"[{f(q16[0], 3)}, {f(q16[1], 3)}]", fontsize=KF, color=VURGU, ha="right", va="center")
    kes = "exploratory, not registered"
    sol_c = a_.x + L0 - 1.0 + (-d_ - XA[0]) / (XA[1] - XA[0]) * (a_.w - (L0 - 1.0) - VX - 2.0)      # the -0.10 line, mm
    assert a_.x + 2.0 + gen(cv, kes) < sol_c - 1.0, (gen(cv, kes), sol_c)                          # the note ends before the reference lines
    cv.text(a_.x + 2.0, satir_mm(y0 + ps) - .25, kes, fontsize=KF, color=MUTED, ha="left", va="center")
    for jr, (y, (a, p, kk)) in enumerate(zip(YA, KOS)):                          # jr 0: the registered row; y: its drawn position
        q = HU[kk]["hucreler"]["V-scr"]["rho"]
        dis = abs(q["kestirim"]) > d_
        c95 = R["K-b CIFAR-10, log"][3]["c95"] if not jr else None                         # the exploratory record stores 90% intervals only
        cizdir(ax, a_, y + KAY[jr] + .14, q["kestirim"], q["ci90"], c95, col=VURGU if dis else INK, mk="|", kalin=dis, ms=4.6, yd=y)
        ys_ = [y + KAY[jr] - .24] * 3                                                                   # seeds above their interval, so both show
        for a1 in range(3):
            for a2 in range(a1):                                                            # seeds closer than 0.0005 step up, across the value axis only
                if abs(q["tohumlar"][a1] - q["tohumlar"][a2]) < 5e-4:
                    ys_[a2] -= .34
        isaret(ax, q["tohumlar"], ys_, "vit", 0, 3.6)
        if not jr:
            assert max(abs(u - v) for u, v in zip([q["kestirim"], *q["ci90"]], [R["K-b CIFAR-10, log"][3]["e"], *R["K-b CIFAR-10, log"][3]["c90"]])) < 1e-12
        n = satir(FR[jr], "| " + {1: "eps 4/255", 2: "eps 16/255", 3: "PGD-50", 4: "son kontrol noktasi"}[jr], q["kestirim"]) if jr else 1588
        deg.append(D_(f"rho V-scr {a}: estimate, 90%, seeds", [q["kestirim"], *q["ci90"], *q["tohumlar"]], EJ, f"a_hucre_duzeyi.{kk}.hucreler.V-scr.rho", "exploratory; t interval over three seeds" if jr else "registered test K-b of the main registration", n))
        fd.append((f"rho {a}", q["kestirim"], 3))
    # lower row, middle and right: K-b on two scales and two data sets; the ImageNetV2 pairs
    wb = 53.0
    wc = W2 - 1 - wa - wb - 2 * g
    ph = 6 * rh / 4
    b = kart(cv, "K-b, two data sets, two scales", .5 + wa + g, y2, wb, h1, n_exempt="three seeds per data set, as in the panel to the left")
    ax = b.axes(left=17.5, right=2.0, top=top, bottom=alt, grid=None)
    KB = ["K-b CIFAR-10, log", "K-b CIFAR-100, log", "K-b CIFAR-10, logit", "K-b CIFAR-100, logit"]
    eksen(ax, (-.63, .28), (3.5, -.5), [-.4, 0], xl="ρ, log or logit", yt=range(4), ylab=[q.replace("K-b CIFAR-", "C") for q in KB])
    ax.xaxis.labelpad = PAD
    ax.fill_between([-d_, d_], -.5, 1.5, color=BANT, lw=0, zorder=.3)
    for q in (-d_, d_):
        ax.plot([q, q], [-.5, 1.5], color=VURGU, lw=LK, ls=(0, (2, 1)), zorder=1)
    ax.axvline(0, color=INK, lw=LW, zorder=1)
    ax.axhline(1.5, color=KURAL, lw=LW, zorder=.5)
    IN = [(k, "ImageNetV2 " + k) for k in ("pair 1", "pair 2")] + [("mean", next(k for k in R if "mean" in k)), ("Liu", next(k for k in R if "Liu" in k))]
    c = kart(cv, "ImageNetV2, descriptive", b.x + wb + g, y2, wc, h1, n_exempt="one model pair per row, image bootstrap")
    cx = c.axes(left=12.0, right=VX, top=top, bottom=alt, grid=None)
    eksen(cx, (-.27, .06), (3.5, -.5), [-.2, 0], xl="A(σ), log", yt=range(4), ylab=[k for k, _ in IN])
    cx.xaxis.labelpad = PAD
    J8 = yukle(J8P)
    cx.fill_between([-.27, J8["A_sigma_IN"]["beklenti_esigi"]], 1.5, 2.5, color=BEK, lw=0, zorder=.3)
    cx.fill_between([-.27, J8["A_sigma_scr_Liu"]["beklenti_esigi"]], 2.5, 3.5, color=BEK, lw=0, zorder=.3)
    cx.axvline(0, color=INK, lw=LW, zorder=1)
    deg.append(D_("ImageNetV2 expectations, no decision", [J8["A_sigma_IN"]["beklenti_esigi"], J8["A_sigma_scr_Liu"]["beklenti_esigi"]], J8P, "A_sigma_IN.beklenti_esigi, A_sigma_scr_Liu.beklenti_esigi", "read as stored; one sheet line per value, in this order", [1938, 1939]))
    assert "(esik -0.1;" in SF[1937] and "(esik -0.2;" in SF[1938]
    for ax_, c_, L in ((ax, b, [(k, k) for k in KB]), (cx, c, IN)):
        for y, (_, key) in enumerate(L):
            r = R[key]
            cizdir(ax_, c_, y, r[3]["e"], r[3]["c90"], r[3]["c95"], col=GRI if r[2] == "desc" else INK, mk="o" if r[1] == "log" else "D", ph=ph, ms=2.4 if ax_ is ax else 3.4, ic=(-.32 if r[1] == "log" else .155) if ax_ is ax else None)
            yer_ = m.SATIR[key]
            deg.append(D_(f"{key}: estimate, 90%, 95%", [r[3]["e"], *r[3]["c90"], *r[3]["c95"]], yer_[1], f"{yer_[2]}.{yer_[3]}, {yer_[4]}, {yer_[5]}", "read as stored", r[4]))
    assert sayi[0] == 6 * 3 + 5 + 4 + 4
    cv.title_strip(ks)
    cv.title_strip([a_, b, c])
    lejant(cv, 5.0)
    x = anahtar(cv, 2.0, H - 2.8, [("bant", BEK, "predicted size"), ("bant", BANT, "equivalence band ±0.10"), ("dikkesik", VURGU, "refuted beyond"),
                                   ("cizgi", INK, "90%, thin 95% CI"), ("dikkesik", MUTED, "±0.10, reference"), ("o:^", renk("vit"), "seed"), ("|", INK, "mean")], 1.7)
    assert x < W2 - 2.0, x
    f2 = foy_dogrula(fd)
    foy = {"ana_kayit": foy, "ikinci_ek": f2}
    son(cv, "estimates_forest", "H1 and H2 keep their predicted sizes and H3 its equivalence band in every condition; the ViT's own directional term leaves the band at 16/255, on CIFAR-100 and on the logit scale.",
        [p for _, p, _ in KOS] + [EJ] + [q for q in okunan if q != KOS[0][1]], deg, foy,
        "Estimates by scale and condition. Thick and thin rules are 90% and 95% intervals. Grey shades predicted sizes; beige is the equivalence band of H3 and K-b. Refutation limits "
        "follow the main registration in the first row and the second addendum below. In ρ(V-scr) in five conditions only the first row is registered. ImageNetV2, descriptive has "
        "no decision rule.")



def ad_kisa(s):
    for a, b in (("ImageNetV2 mean $\\bar{A}^{\\sigma}_{\\mathrm{IN}}$", "IN-V2, IN mean"), ("ImageNetV2 pair ", "IN-V2, pair "), ("ImageNetV2 Liu", "IN-V2, Liu pair|"),
                 ("K-b CIFAR-100", "K-b C100"), ("K-b CIFAR-10", "K-b C10"), ("ImageNetV2", "IN-V2")):
        s = s.replace(a, b)
    import re
    s = s.split("|")[0]
    return re.sub(r"\$[^$]*\$", "", s).replace("scratch pair", "Liu pair").strip(" ,")[:19]


def kaynak12(ok_, ad):
    L = list(ok_)
    key = "b9" if "CIFAR-100" in ad else "b8" if "ImageNetV2" in ad else "ayrisim_b2" if ad.startswith("K-b") else "ayrisim_b4"
    return next(p for p in L if key in p)


# ------------------------------------------------------------------ 13
@sekil
def protocol_settings():
    D, foy = _v3.veri_v1("protocol_settings").veri()
    H = 85.0
    cv = tuval("double", H, 4, "serit", "aralikli_dizi")
    wa = 122.0
    a = kart(cv, "Asymmetry under four protocols", .5, .5, wa, H - 7.5, note="one row per setting", n_exempt="pairs per setting are named beside the rows")
    b = kart(cv, "Spread over the protocols", wa + 5.0, .5, W2 - wa - 5.5, H - 7.5, n_exempt="pairs per setting are named beside the rows")
    AD = {"C10_Linf": "CIFAR-10 L∞", "C100_Linf": "CIFAR-100 L∞", "SVHN_Linf": "SVHN L∞", "C10_L2": "CIFAR-10 L2"}
    ax = a.axes(left=23.0, right=2.0, top=10.0, bottom=9.5, grid=None)
    bx = b.axes(left=2.0, right=19.0, top=10.0, bottom=9.5, grid=None)
    ek = [f"{AD[k].replace('∞', '-inf')}\n{d['n']} seed pairs" for k, d in D.items()]
    eksen(ax, (-6.5, 23.5), (3.55, -.55), [0, 5, 10, 15, 20], p=0, xl="CNN to ViT minus ViT to CNN (points)", yt=range(4), ylab=ek)
    eksen(bx, (0, 17), (3.55, -.55), [0, 5, 10, 15], p=0, xl="range (points)", yt=[])
    for t in ax.get_yticklabels():
        t.set_linespacing(1.4)
    ax.axvline(0, color=INK, lw=LW, zorder=1)
    UST = {"raw": -1, "target_correct": -1, "both_correct": 1, "successful_source": 1}         # name above or below its mark
    deg = []
    for i, (k, d) in enumerate(D.items()):
        for z in (ax, bx):
            if i:
                z.axhline(i - .5, color=KURAL, lw=LW, zorder=.5)
        iki = d["n"] < 3
        for p, (nm, col, mk) in PROTOKOL.items():
            r = d["rows"][p]
            # ticks take the protocol's colour and lie on the side of its name
            if iki:                                                     # pair 1 above, pair 2 below, as in the right panel
                ys = [i - .1, i + .1]
            else:                                                       # ticks closer than 0.15 points are staggered across the value axis only
                ys, on = [0] * len(r["values"]), None
                for n_ in sorted(range(len(ys)), key=lambda q: r["values"][q]):
                    yakin = on is not None and r["values"][n_] - r["values"][on] < .15
                    ys[n_] = i + UST[p] * (.10 if yakin and ys[on] != i + UST[p] * .10 else .13)
                    on = n_
            ax.plot(r["values"], ys, ls="none", marker="|", ms=5 if iki else 3, mec=col, mew=.9, zorder=3)
            if iki:
                yer = sum(r["values"]) / len(r["values"])
            else:
                yer = r["mean"]
                ax.plot([yer - r["sd"], yer + r["sd"]], [i] * 2, color=INK, lw=LW, zorder=2)
                ax.plot([yer], [i], ls="none", marker=mk, ms=5.0, mfc=col, mec=INK, mew=.5, zorder=4)
                deg.append(D_(f"{d['label']} {p} mean, SD", [r["mean"], r["sd"]], d["path"], f"protocols.{p}.diff.mean, std", "mean and SD over seed pairs"))
            ha, x = "center", yer
            if iki and p != "successful_source":                       # the SVHN values lie within two points: names go left and right of the zero line
                ha, x = ("left", .35) if p == "raw" else ("right", -.4)
            elif iki:
                ha, x = "left", min(r["values"]) - .4
            elif k == "C10_L2" and p == "target_correct":              # clear of the zero line
                ha, x = "left", .4
            ax.text(x, i + UST[p] * .34, nm, ha=ha, va="center", fontsize=KF, color=INK)
            deg.append(D_(f"{d['label']} {p} seed pairs", r["values"], d["path"], f"protocols.{p}.diff.values", "read as stored"))
        S = list(d["spread"])
        if iki:                                                         # two pairs: each value stands on its own line with its pair's name
            for n_, v in enumerate(S):
                y = i + (-.2, .2)[n_]
                bx.plot([0, v], [y, y], color=KURAL, lw=LW, zorder=1)
                bx.plot([v], [y], ls="none", marker="|", ms=5, mec=INK, mew=1.0, zorder=3)
                bx.text(1.05, y, f"{f(v)} pair {n_ + 1}", transform=bx.get_yaxis_transform(), ha="left", va="center", fontsize=KF, color=INK)
        else:
            m = sum(S) / len(S)
            bx.plot([0, m], [i, i], color=KURAL, lw=LW, zorder=1)
            bx.plot(S, [i + .2] * len(S), ls="none", marker="|", ms=4, mec=INK, mew=.7, zorder=3)
            bx.plot([m], [i], ls="none", marker="s", ms=5.0, mfc=GRI, mec=INK, mew=.5, zorder=4)
            bx.text(1.05, i, f"{f(m)} mean", transform=bx.get_yaxis_transform(), ha="left", va="center", fontsize=KF, color=INK)
        deg.append(D_(f"{d['label']} spread", S, d["path"], "protocol_spread_pp.values", "per pair, read as stored; printed: mean of three pairs, SVHN per pair", 163))
    cv.title_strip([a, b])
    lejant(cv, 5.0)
    anahtar(cv, 3.0, H - 3.2, [("|", INK, "one seed pair"), ("s", GRI, "mean of three pairs"), ("cizgi", INK, "± SD"), ("|", INK, "SVHN: pair 1 above, pair 2 below")], 5.0)
    son(cv, "protocol_settings", "The measured transfer asymmetry depends on the conditioning protocol in every setting.", sorted({d["path"] for d in D.values()}), deg, foy,
        "Protocol by setting. Position gives the transfer asymmetry (CNN→ViT minus ViT→CNN, points) of the ResNet-18 and ViT-Tiny pair under "
        "four conditioning protocols (PGD-10, full test sets): squares are means over three seed pairs with SD, ticks single pairs. Spread over the "
        "protocols is computed per pair and averaged over three pairs; SVHN has two pairs, no mean.")


# ------------------------------------------------------------------ 14
@sekil
def protocol_sets():
    """Merged on 25 Dec 2026 with protocol_settings (kept above, no longer installed): every value of both, on shared protocol rows."""
    m = _v3.veri_v1("protocol_sets")
    MASK = m.MASK
    with tempfile.NamedTemporaryFile("w", suffix=".tex", delete=False) as t:        # only the lookup of a table the text no longer has is skipped
        t.write("\\label{tab:protocol_masks}")
    m.TEX, m.MASK = t.name, {}
    d, k, foy1 = m.veri()
    S_, foy2 = _v3.veri_v1("protocol_settings").veri()
    A, P_ = d["ayrisim"], d["protokoller"]
    AC = {"raw": "every test image", "target_correct": "target right on clean", "both_correct": "source right as well",
          "successful_source": "own attack succeeds as well"}
    ph, ps, top, alt, lj = 9.6, 1.0, 13.0, 8.25, 5.0            # row pitch, spread row in pitches, mm above and below the axes, key strip
    ax_h = ph * (4 + ps)
    hc = top + ax_h + alt
    H = .5 + hc + 1.5 + lj + .5
    cv = tuval("double", H, 4, "serit", "acik_panel")
    g, wa = 2.5, 47.5
    LIM = {"C10_Linf": (-1.0, 22.6), "C100_Linf": (-1.0, 21.2), "SVHN_Linf": (-1.9, 10.7), "C10_L2": (-1.0, 18.4)}
    olc = (W2 - 1 - wa - 4 * g - 4 * 2.0) / sum(b_ - a_ for a_, b_ in LIM.values())      # one scale (mm per point) for the four panels
    a = kart(cv, "Conditioning sets", .5, .5, wa, hc, n_exempt="set sizes are printed on the bars")
    cv.text(a.x + 2.0, a.y + 10.0, "CIFAR-10", fontsize=KF, color=MUTED, ha="left", va="center")
    yl = (4 + ps - .5, -.5)
    ax = a.axes(left=2.0, right=5.5, top=top, bottom=alt, grid=None)
    eksen(ax, (0, 10000), yl, [0, 5000, 10000], xlab=["0", "5,000", "10,000"], xl="test images kept, N", yt=[])
    ax.xaxis.labelpad = PAD
    ty = lambda y: a.y + top + ph * (y + .5)  # noqa: E731
    x0, x1 = a.x + 2.0, a.x + a.w - 2.0
    deg, PR = [], list(PROTOKOL)
    CIFT = [805, 806, 807]                                              # sheet lines of the three CIFAR-10 seed pairs, checked below
    SF = Path("results/C1_REFERANS_FOYU.md").read_text(encoding="utf-8").splitlines()
    for n_, ln_ in enumerate(CIFT):
        t_ = SF[ln_ - 1]
        assert t_.startswith(f"| cift {n_ + 1} |") and all(f"{P_[p]['asimetri_tohum_degerleri'][n_]:+.2f}" in t_ for p in PR) and f"{S_['C10_Linf']['spread'][n_]:.2f}" in t_, t_
    for j, (p, (ad, col, mk)) in enumerate(PROTOKOL.items()):
        q = P_[p]
        n1, n2 = q["n_CNN_to_ViT"], q["n_ViT_to_CNN"]
        cv.text(x0, ty(j - .33), ad, fontsize=KF, color=INK, ha="left", va="center", fontweight="semibold")
        cv.text(x1, ty(j - .33), f"{n1:,}" + (f", {n2:,}" if n1 != n2 else ""), fontsize=KF, color=INK, ha="right", va="center")
        cv.text(x0, ty(j + .04), AC[p], fontsize=KF, color=MUTED, ha="left", va="center")
        ax.barh(j + .262, n1, .13, color=col, lw=0, zorder=2)
        if n1 != n2:
            ax.barh(j + .402, n2, .13, color=col, lw=0, zorder=2)
        deg += [D_(f"{p} N", [n1, n2], m.DATA, f"protokoller.{p}.n_CNN_to_ViT, n_ViT_to_CNN", "mean over seed pairs", m.FOY_ROW[p][0]),
                D_(f"{p} asymmetry mean, SD", [q["asimetri_ort"], q["asimetri_sd"]], m.DATA, f"protokoller.{p}.asimetri_ort, asimetri_sd", "read as stored", m.FOY_ROW[p][0]),
                D_(f"{p} asymmetry seed pairs", list(q["asimetri_tohum_degerleri"]), m.DATA, f"protokoller.{p}.asimetri_tohum_degerleri", "read as stored", CIFT)]
    ys = 4 + (ps - 1) / 2                                     # the spread row
    cv.text(x0, ty(ys - .17), "Spread over the protocols", fontsize=KF, color=INK, ha="left", va="center", fontweight="semibold")
    cv.text(x0, ty(ys + .2), "largest minus smallest", fontsize=KF, color=MUTED, ha="left", va="center")
    def tohum_yeri(v, p):
        """(note, sheet lines) of the seed-pair values of a three-pair setting: the lines that print all of them, else none."""
        yz = " / ".join(f"{q:.2f}" for q in v)
        L_ = [n_ for n_, t_ in enumerate(SF, 1) if yz in t_ and "both_correct_paired" not in t_]      # the paired difference is another quantity
        if L_:
            return "read as stored; the sheet prints the three values", L_
        return f"read as stored; not printed in the sheet (which gives mean and SD, line {p}); source is this file and key path", None
    SAT = {"raw": 159, "target_correct": 160, "both_correct": 161, "successful_source": 162}
    AD = {"C10_Linf": ("CIFAR-10", "L-inf"), "C100_Linf": ("CIFAR-100", "L-inf"), "SVHN_Linf": ("SVHN", "L-inf"), "C10_L2": ("CIFAR-10, L2", "")}
    ks, xx, sayi = [a], a.x + wa + g, 0
    for i, (kk, s) in enumerate(S_.items()):
        ilk, iki = i == 0, s["n"] < 3
        lo, hi = LIM[kk]
        w = 2.0 + olc * (hi - lo)
        c = kart(cv, AD[kk][0], xx, .5, w, hc, n_exempt="the number of seed pairs is printed below the title")
        cv.text(c.x + 2.0, c.y + 10.0, (AD[kk][1] + ", " if AD[kk][1] else "") + f"{s['n']} pairs", fontsize=KF, color=MUTED, ha="left", va="center")
        bx = c.axes(left=1.0, right=1.0, top=top, bottom=alt, grid=None)
        eksen(bx, (lo, hi), yl, [0, 5] if iki else [q for q in (0, 5, 10, 15, 20) if q < hi], p=0, xl="points", yt=[])
        bx.xaxis.labelpad = PAD
        bx.axvline(0, color=INK, lw=LW, zorder=1)
        bx.axhline(3.5, .01, .99, color=KURAL, lw=LW, zorder=.5)
        mm = lambda v: c.x + 1.0 + (v - lo) * olc  # noqa: E731,B023

        def cent(v, y, ms=3.6):                                         # ticks closer than 0.35 points step down, across the value axis only
            on, alt_ = None, 0
            for q in sorted(v):
                alt_ = alt_ + 1 if on is not None and q - on < .35 else 0
                bx.plot([q], [y + .05 * (alt_ % 3)], ls="none", marker="|", ms=ms, mec=INK, mew=.7, zorder=3)  # noqa: B023
                on = q
        for j, p in enumerate(PR):
            col, r = PROTOKOL[p][1], s["rows"][p]
            v = r["values"]
            if iki:                                                     # pair 1 above, pair 2 below; no mean of two
                bx.plot(v, [j - .13, j + .13], ls="none", marker="|", ms=5.5, mec=col, mew=1.4, zorder=3)
                for n_, q in enumerate(v):
                    cv.text(mm(9.7), ty(j + (-.19, .19)[n_]), f(q), fontsize=KF, color=INK, ha="right", va="center")
            else:
                me, sd = r["mean"], r["sd"]
                bx.plot([me - sd, me + sd], [j, j], color=INK, lw=LW, zorder=3)
                cent(v, j + .24)
                bx.plot([me], [j], ls="none", marker="s", ms=5.0, mfc=col, mec=INK, mew=.5, zorder=4)
                sol = me > 11.5                                         # the value stands beside its mark, clear of the SD rule
                yaz = f(me)
                if ilk:
                    q = P_[p]
                    assert abs(q["asimetri_ort"] - me) < .006 and abs(q["asimetri_sd"] - sd) < .006
                    yaz += f" ± {f(sd)}"
                kay = max(sd * olc, max(abs(q - me) for q in v) * olc, .9) + 1.6
                cv.text(mm(me) + (-kay if sol else kay), ty(j), yaz, fontsize=KF, color=INK, ha="right" if sol else "left", va="center")
                deg.append(D_(f"{s['label']} {p} mean, SD", [me, sd], s["path"], f"protocols.{p}.diff.mean, std", "mean and SD over seed pairs", SAT[p]))
            nt_, fl_ = ("read as stored", CIFT if ilk else SAT[p]) if ilk or iki else tohum_yeri(v, SAT[p])
            deg.append(D_(f"{s['label']} {p} seed pairs", v, s["path"], f"protocols.{p}.diff.values", nt_, fl_))
            sayi += len(v) + (0 if iki else 2)
        if ilk:                                                         # steps between neighbouring protocols, printed at their joining rules
            for a_, b_, key, ln, *_ in m.STEPS:
                ja, jb = sorted((PR.index(a_), PR.index(b_)))
                pa, pb = [P_[PR[q]]["asimetri_ort"] for q in (ja, jb)]
                bx.plot([pa, pa, pb, pb], [ja + .45, ja + .55, ja + .55, jb - .14], color=MUTED, lw=LW, zorder=1)
                sag = max(pa, pb) < 15
                cv.text(mm(max(pa, pb)) + 1.9 if sag else mm(min(pa, pb)) - 1.7, ty(ja + .55), f(abs(A[key])), fontsize=KF, color=MUTED, ha="left" if sag else "right", va="center")
                deg.append(D_(key, A[key], m.DATA, f"ayrisim.{key}", "step between two protocols", ln))
        S = list(s["spread"])
        if iki:
            for n_, v in enumerate(S):
                y = ys + (-.2, .2)[n_]
                bx.plot([0, v], [y, y], color=KURAL, lw=LK, zorder=1)
                bx.plot([v], [y], ls="none", marker="|", ms=5, mec=INK, mew=1.0, zorder=3)
                cv.text(mm(9.7), ty(y), f(v), fontsize=KF, color=INK, ha="right", va="center")
        else:
            me = sum(S) / len(S)
            bx.plot([0, me], [ys, ys], color=KURAL, lw=LK, zorder=1)
            cent(S, ys + .24)
            bx.plot([me], [ys], ls="none", marker="s", ms=5.0, mfc=GRI, mec=INK, mew=.5, zorder=4)
            cv.text(mm(max(S)) + 1.6, ty(ys), f(me), fontsize=KF, color=INK, ha="left", va="center")
        sayi += len(S)
        nt_, fl_ = ("per pair, read as stored; printed: mean of three pairs (sheet line 163), SVHN per pair", CIFT if ilk else 163)
        if not (ilk or iki):
            nt_, fl_ = tohum_yeri(S, 163)
            nt_ = "per pair, " + nt_ + "; printed in the figure: their mean"
        deg.append(D_(f"{s['label']} spread", S, s["path"], "protocol_spread_pp.values", nt_, fl_))
        ks.append(c)
        xx += w + g
    assert sayi == 3 * 4 * 5 + 8 + 3 * 3 + 2, sayi
    cv.title_strip(ks)
    lejant(cv, lj)
    anahtar(cv, 2.0, H - 2.8, [("s", GRI, "mean of three pairs"), ("cizgi", INK, "± SD"), ("|", INK, "one pair (SVHN: 1 above, 2 below)")], 4.0)
    cv.text(W2 - 2.5, H - 2.8, "asymmetry: CNN to ViT minus ViT to CNN", fontsize=KF, color=INK, ha="right", va="center")
    foy = {"kumeler": foy1, "ayarlar": foy2}
    son(cv, "protocol_sets", "Four nested evaluation sets give four different asymmetries for the same attacks, in every setting.", [m.DATA, m.SRC] + sorted({s["path"] for s in S_.values()}), deg, foy,
        "Conditioning sets and measured asymmetry. Conditioning sets: images each protocol keeps (upper bar CNN→ViT), each set inside the one above. CIFAR-10, CIFAR-100, SVHN "
        "and CIFAR-10, L2: transfer asymmetry on the same rows and scale; squares are means over three pairs with SD, ticks single pairs, grey rules steps, the first the identity "
        "term of Equation~\\eqref{eq:raw_identity}. Last row: spread.")



def ad_en(s):
    return gen(None, s) * 72 / 25.4 * 1.12 + 5


# ------------------------------------------------------------------ 15
@sekil
def spread_clean_gap():
    r = _v3.veri_v1("spread_clean_gap").veri()
    d, foy = r[0], r[-1]
    J = "results/q1/fig_yayilim_temiz_fark_veri.json"
    G = {"CIFAR-10 Linf, RobustBench havuzu": ("RobustBench pool", renk("havuz"), "o", 1), "CIFAR-10 Linf, AT cifti": ("CIFAR-10 pair", renk("cift"), "o", 1),
         "CIFAR-10 L2, AT cifti": ("CIFAR-10, L2", renk("cift"), "p", 1), "CIFAR-100 Linf, AT cifti": ("CIFAR-100", renk("cift"), "s", 1),
         "SVHN Linf, AT cifti": ("SVHN", renk("cift"), "D", 1), "CIFAR-10 Linf, WRN-28-10 referansiyla": ("with WRN-28-10", renk("wrn_cift"), "v", 1),
         "CIFAR-10 Linf, son kontrol noktasi": ("last checkpoint", renk("cift"), "*", 1), "CIFAR-10 Linf, standart egitimli modeller": ("standard training", renk("cift"), "x", 1)}
    cv = tuval("double", 68.0, 4, "serit", "cizgili_izgara")
    w = (W2 - 1 - 4) / 2
    H = 68.0
    N, ks, deg = d["noktalar"], [], []
    for i, (key, ad, yl, yt, lab) in enumerate((("yayilim_uc", "Three-protocol spread", (-1, 23), [0, 5, 10, 15, 20], "spread (points)"),
                                                ("bas_kaynak_eksi_bc_asimetri", "Successful-source minus both-correct", (-40, 24), [-30, -20, -10, 0, 10, 20], "difference (points)"))):
        c = kart(cv, ad, .5 + i * (w + 4), .5, w, H - 12.0, note=f"n = {len(N)} pairs")
        ax = c.axes(left=12.0, right=2.0, top=9.5, bottom=10.0, grid=None)
        eksen(ax, (-1, 24), yl, [0, 5, 10, 15, 20], yt, p=0, sol=True, xl="clean-accuracy gap of the pair (points)", yl=lab)
        if i == 1:
            ax.axhline(0, color=INK, lw=LW, zorder=1)
        for g, (nm, col, mk, dolu) in G.items():
            pts = [n for n in N if n["grup"] == g]
            if i == 0:
                for n in pts:
                    ax.plot([n["temiz_fark_mutlak"]] * 2, [n["ozdeslik_ongorusu_mutlak"], n[key]], color=KURAL, lw=LW, zorder=1.5)
                ax.plot([n["temiz_fark_mutlak"] for n in pts], [n["ozdeslik_ongorusu_mutlak"] for n in pts], ls="none", marker="_", ms=6.5, mec=VURGU if False else MUTED, mew=.7, zorder=2)
            ax.plot([n["temiz_fark_mutlak"] for n in pts], [n[key] for n in pts], ls="none", marker=mk, ms={"*": 6.4}.get(mk, 2.8 if g.endswith("havuzu") else 3.8), mfc=col, mec="white" if mk not in "x+" else col, mew=.3 if mk not in "x+" else .8, zorder=2.6 if mk == "*" else 3 + (col == renk("cift")))
        ks.append(c)
    for j, n in enumerate(N):
        for key in ("temiz_fark_mutlak", "yayilim_uc", "ozdeslik_ongorusu_mutlak", "bas_kaynak_eksi_bc_asimetri"):
            deg.append(D_(f"point {j} {n['grup']} {key}", n[key], J, f"noktalar[{j}].{key}", "read as stored"))
    cv.title_strip(ks)
    cv.rule("v", .5 + w + 2, 2.0, H - 12.0)
    it = [(("" if v[3] else "o:") + v[2], v[1], v[0]) for v in G.values()]
    lejant(cv, 9.5)
    anahtar(cv, 3.0, H - 7.5, it[1:5] + [("_", MUTED, "identity prediction at p = 1, left panel")], 5.0)
    anahtar(cv, 3.0, H - 3.2, [it[0]] + it[5:], 5.0)
    son(cv, "spread_clean_gap", "Protocol spread grows with the clean-accuracy gap of the pair; successful-source conditioning adds a term of either sign.", [J], deg, foy,
        "Protocol spread against the clean-accuracy gap. Each mark is one of 60 model pairs. Three-protocol spread: unconditioned, "
        "target-correct and both-correct, with the identity prediction of Equation~\\eqref{eq:raw_identity} as a short dash joined to its pair. "
        "Successful-source minus both-correct: the term the first panel leaves out; no line is fitted, as pairs share models.")


# ------------------------------------------------------------------ 16
@sekil
def epsilon_sweep():
    D, girdi, foy = _v3.veri_v1("epsilon_sweep").veri()
    H = 56.0
    cv = tuval("single", H, 1, "yok", "dogrudan_etiket")
    c = kart(cv, "Robust accuracy under PGD-10", .5, .5, W1 - 1, H - 1, note="n = 3 seed pairs")
    ax = c.axes(left=11.0, right=26.5, top=9.5, bottom=10.5, grid=None)
    eksen(ax, (-.25, 4.25), (0, 100), [0, 1, 2, 3, 4], [0, 25, 50, 75, 100], p=0, sol=True, xl="PGD-10 budget ε (L-infinity)", yl="accuracy (%)",
          xlab=["clean", "2/255", "4/255", "8/255", "16/255"])
    deg = []
    for k, e, ad in (("wrn", "panel", "WRN-28-10"), ("resnet18", "r32", "ResNet-18"), ("vit_tiny", "vit", "ViT-Tiny")):
        d = D[k]
        col = "#8A8F8E" if k == "wrn" else renk(e)
        ax.plot(range(5), d["mean"], color=col, lw=LK, zorder=2)
        if "sd" in d:
            for i, (v, s) in enumerate(zip(d["mean"], d["sd"])):
                ax.plot([i, i], [v - s, v + s], color=INK, lw=LW, zorder=3)
        isaret(ax, range(5), d["mean"], e, k == "wrn", 4.4, renk_=col)
        y = d["mean"][-1]
        ax.annotate(f"{ad} {f(y, 1)}%", (4.05, y), xytext=(6, 0), textcoords="offset points", ha="left", va="center",
                    fontsize=KF, color=INK, linespacing=1.4)
        for i, v in enumerate(d["mean"]):
            src = "results/wrn_eval/wrn_eval_summary.json" if k == "wrn" else [p for p in girdi if k in p][0]
            deg.append(D_(f"{ad} budget {i}", [v] + ([d["sd"][i]] if "sd" in d else []), src, f"budget column {i}", f"single model, read from this file; equal to the reference sheet, line {360 + i}" if k == "wrn" else "mean and SD over the three seed files in kaynaklar", 360 + i))
            if k != "wrn":
                deg[-1] = _v3.cok_kaynak(deg[-1], [p for p in girdi if k in p])
    son(cv, "epsilon_sweep", "ViT-Tiny stays under ResNet-18 at every budget.", girdi, deg, foy,
        "Robust accuracy under PGD-10. Lines give accuracy against the budget ε on the CIFAR-10 test set, mean and SD over three seed pairs "
        "with bars narrower than most marks; clean is zero budget and WRN-28-10 is a single robust RobustBench model. This evaluation differs "
        "from Table~\\ref{tab:main_results} by at most 0.08 points at 8/255.", sablon="tek_kart_veri")


# ------------------------------------------------------------------ 17
@sekil
def feature_degradation():
    D, girdi, foy = _v3.veri_v1("feature_degradation").veri()
    T = "results/c1_c4/c4_entropy_tost.json"
    H = 98.0
    cv = tuval("single", H, 4, "serit", "dikey_yigin")
    X = list(range(1, 13))
    v = renk("vit")
    hs, y, ks, deg = [28.0, 27.0, 36.0], .5, [], []
    for i, (ad, h) in enumerate(zip(("Entropy change", "Attention displacement", "Block-output cosine"), hs)):
        c = kart(cv, ad, .5, y, W1 - 1, h, note="n = 3 runs")
        ax = c.axes(left=13.0, right=18.5, top=8.5, bottom=2.5 if i < 2 else 9.0, grid=None)
        if i == 0:
            eksen(ax, (.4, 12.6), (-.065, .065), X, [-.05, 0, .05], p=2, sol=True, yl="nat")
            ax.axhspan(-D["marj"], D["marj"], color=BANT, lw=0, zorder=.3)
            ax.axhline(0, color=MUTED, lw=LW, zorder=1)
            for x_, d, ci in zip(X, D["dlt"], D["ga90"]):
                ax.plot([x_] * 2, ci, color=v, lw=LK, zorder=3)
                isaret(ax, [x_], [d["mean"]], "vit", 0, 3.4)
                deg.append(D_(f"entropy change layer {x_}", [d["mean"]] + list(ci), T, f"layer {x_}: mean, 90% TOST interval", "read as stored"))
            ax.annotate("±0.05\nmargin", (12.6, 0), xytext=(4, 0), textcoords="offset points", fontsize=KF, color=MUTED, va="center", linespacing=1.4)
        elif i == 1:
            eksen(ax, (.4, 12.6), (-.006, .1), X, [0, .05, .1], p=2, sol=True, yl="TV")
            ax.plot(X, [d["mean"] for d in D["tv"]], color=v, lw=LK, zorder=2)
            for x_, d in zip(X, D["tv"]):
                ax.plot([x_] * 2, [d["mean"] - d["sd"], d["mean"] + d["sd"]], color=v, lw=LW, zorder=2)
                isaret(ax, [x_], [d["mean"]], "vit", 0, 3.4)
                deg.append(D_(f"TV layer {x_}", [d["mean"], d["sd"]], girdi[0], f"layer {x_}, mean and SD over pair1 to pair3", "mean and SD over the files in kaynaklar"))
                deg[-1] = _v3.cok_kaynak(deg[-1], girdi)
            ax.annotate("CLS\nattention", (12.6, .085), xytext=(4, 0), textcoords="offset points", fontsize=KF, color=MUTED, va="center", linespacing=1.4)
        else:
            eksen(ax, (.4, 12.6), (.954, 1.002), X, [.96, .98, 1.0], p=2, sol=True, yl="cosine", xlab=[str(q) for q in X], xl="ViT-Tiny block")
            for key, col, mk, ls, lab, dy in (("cos_block_token_mean", INK, None, "-", "patch mean", 3), ("cos_block_output", GRI, None, (0, (4, 1.5)), "all tokens", -2), ("cos_block_cls", v, "^", "-", "CLS token", 0)):
                ax.plot(X, [d["mean"] for d in D["cos"][key]], color=col, lw=LK, ls=ls, zorder=2)
                for x_, d in zip(X, D["cos"][key]):
                    ax.plot([x_] * 2, [d["mean"] - d["sd"], d["mean"] + d["sd"]], color=col, lw=LW, zorder=2)
                    deg.append(D_(f"{key} block {x_}", [d["mean"], d["sd"]], girdi[0], f"{key}[{x_ - 1}], mean and SD over pair1 to pair3", "mean and SD over the files in kaynaklar"))
                    deg[-1] = _v3.cok_kaynak(deg[-1], girdi)
                if mk:
                    ax.plot(X, [d["mean"] for d in D["cos"][key]], ls="none", marker=mk, ms=3.0, mfc="white", mec=col, mew=.8, zorder=3)
                ax.annotate(lab, (12.6, D["cos"][key][-1]["mean"]), xytext=(4, dy), textcoords="offset points", fontsize=KF, color=INK, va="center")
        ks.append(c)
        y += h + 2.0
    cv.stack(ks)
    cv.title_strip(ks)
    deg.append(D_("TOST margin", D["marj"], T, "margin", "read as stored", 1113))
    son(cv, "feature_degradation", "Under attack the ViT's attention entropy stays put while attention moves and the CLS output degrades.", list(girdi) + [T], deg, foy,
        "Feature degradation of ViT-Tiny under its own PGD-10. Panels share the block axis, means over three runs. Entropy change: CLS attention "
        "entropy with 90% intervals of the run-level TOST inside the shaded ±0.05-nat margin; Attention displacement: total variation of CLS "
        "attention. Block-output cosine: CLS token, patch-token mean and all tokens; both with SD.", sablon="ortak_satirli_katlar")


# ------------------------------------------------------------------ addendum 1
CUR = "results/q1/curutme_2026-11-08/"
ETK = (("V-scr", 4.0, -1.05, "right"), ("V-scr+", 4.01, -.868, "left"), ("V-scr+", 4.066, -.985, "center"), ("V-IN", 3.944, -.755, "left"), ("V-IN", 3.866, -.712, "right"),
       ("V-IN21k", 3.889, -.768, "right"), ("R224-scr", 3.909, -.622, "left"), ("R224-IN", 3.852, -.572, "left"), ("R224-SWSL", 3.796, -.66, "left"))


def yukle(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


@sekil
def addendum_sigma_omega():
    import numpy as np
    GJ, KJ, EJ = CUR + "cozumleme_G.json", CUR + "kesif_G_vscrp_dislanmis.json", CUR + "kesif_ek_okumalar.json"
    G, KS, E = yukle(GJ)["sonuc"]["tum_modeller"], yukle(KJ), yukle(EJ)
    B = G["blok_sonucu"]
    H = 80.0
    cv = tuval("double", H, 5, "harf", "ortak_cerceve")
    wa = 104.0
    a = kart(cv, "Similarity against vulnerability", 2.0, 1.5, wa, H - 3, note=f"n = {B['n_model']} models", harf="a")
    b = kart(cv, "ViT minus ResNet cells", wa + 4.0, 1.5, W2 - wa - 6.0, H - 3, note="exploratory", harf="b", n_exempt="cell pairs drawn from the same models")
    ax = a.axes(left=12.0, right=3.0, top=10.0, bottom=10.0, grid=None)
    eksen(ax, (3.79, 4.085), (-1.13, -.49), [3.8, 3.9, 4.0], [-1.1, -1.0, -.9, -.8, -.7, -.6], sol=True, xl="vulnerability ω = log w (w in %)", yl="panel similarity σ")
    HC = {"V-scr": ("vit", 0), "V-scr+": ("vit", 0), "V-IN": ("vit", 1), "V-IN21k": ("vit", 1), "R224-scr": ("r224", 0), "R224-IN": ("r224", 1), "R224-SWSL": ("r224", 1)}
    deg, fam = [], {"vit": [], "r224": []}
    eg, ke = B["egim"], B["kesisim"]
    X = np.array([3.80, 4.075])
    ax.plot(X, ke + eg * X, color=INK, lw=LK, zorder=2)
    for h, (e, dolu) in HC.items():
        for md, q in G["hucreler"][h]["model"].items():
            fam[e].append((q["omega"], q["sigma"]))
            ax.plot([q["omega"]] * 2, [q["sigma"], ke + eg * q["omega"]], color=KURAL, lw=LW, zorder=1)
            isaret(ax, [q["omega"]], [q["sigma"]], e, dolu, 5.0)
            if h in ("V-IN21k", "R224-SWSL"):
                ax.plot([q["omega"]], [q["sigma"]], ls="none", marker=P.entities[e].marker, ms=5.2, mfc="none", mec=INK, mew=.9, zorder=5)
            if h == "V-scr+":
                capraz(ax, [q["omega"]], [q["sigma"]])
            deg.append(D_(f"{md} omega, sigma", [q["omega"], q["sigma"]], GJ, f"sonuc.tum_modeller.hucreler.{h}.model.{md}.omega, sigma", "read as stored", 2787))
    assert sum(map(len, fam.values())) == B["n_model"]
    tum = E["b_G_kumesi"]["tum_15_model"]
    for e, key in (("vit", "egim_V"), ("r224", "egim_R")):
        q = np.array(fam[e])
        s = float(np.polyfit(q[:, 0], q[:, 1], 1)[0])
        assert abs(s - tum[key]) < 1e-6, (s, tum[key])
        xx = np.array([q[:, 0].min() - .008, q[:, 0].max() + .008])
        ax.plot(xx, q[:, 1].mean() + s * (xx - q[:, 0].mean()), color=renk(e), lw=LW, ls=(0, (4, 2)), zorder=1.8)
        deg.append(D_(f"within-family slope {e}", tum[key], EJ, f"b_G_kumesi.tum_15_model.{key}", "read as stored; line through the family mean", 2865))
    ort = {h: np.mean([[q["omega"], q["sigma"]] for q in G["hucreler"][h]["model"].values()], axis=0) for h in HC}
    for h, dx, dy, ha in ETK:
        ax.text(dx, dy, h, ha=ha, va="center", fontsize=KF, color=INK)
    r, ci = B["artik_fark_V_eksi_R"], B["artik_fark_V_eksi_R_bootstrap"]["ci90"]
    ft = KS["ek_tani_aile_terimi"]["tum_15_model"]["aile_terimli_model"]["aile_katsayisi_V_eksi_R"]
    ax.text(.03, .465, f"registered residual gap, V − R:\n{f(r, 3)} [{f(ci[0], 3)}, {f(ci[1], 3)}], 90%\nexploratory family term: {f(ft, 3)}", transform=ax.transAxes,
            ha="left", va="top", fontsize=KF, color=INK, linespacing=1.45)
    deg += [D_("common slope, intercept", [eg, ke], GJ, "sonuc.tum_modeller.blok_sonucu.egim, kesisim", "read as stored", 2787),
            D_("residual gap V - R and 90% interval", [r] + list(ci), GJ, "sonuc.tum_modeller.blok_sonucu.artik_fark_V_eksi_R(_bootstrap.ci90)", "read as stored", 2787),
            D_("family coefficient", ft, KJ, "ek_tani_aile_terimi.tum_15_model.aile_terimli_model.aile_katsayisi_V_eksi_R", "exploratory")]
    C = E["c_yakin_ciftler"]["ciftler"]
    bx = b.axes(left=31.0, right=3.0, top=10.0, bottom=21.0, grid=None)
    n = len(C)
    eksen(bx, (-.2, .02), (n - .4, -.6), [-.2, -.1, 0], xl="difference in σ", yt=range(n), ylab=[k.replace(" - ", " − ") for k in C])
    for t in bx.get_yticklabels():
        t.set_linespacing(1.4)
    bx.axvline(0, color=INK, lw=LW, zorder=1)
    for j, (k, q) in enumerate(C.items()):
        es, c9 = q["sigma_farki"], q["ci90"]
        ex = beklenen(q)
        tut = eslesir(q)
        col = INK if tut else GRI
        bx.plot(c9, [j, j], color=col, lw=2.0, solid_capstyle="butt", zorder=2)
        bx.plot([es], [j], ls="none", marker="o", ms=4.4, mfc=col, mec=col, mew=.8, zorder=3)
        bx.plot([ex] * 2, [j - .3, j + .3], color=MUTED, lw=LK, zorder=2)
        deg += [D_(f"{k} sigma difference, 90%", [es] + list(c9), EJ, f"c_yakin_ciftler.ciftler.{k}.sigma_farki", "exploratory, image bootstrap", 2865),
                D_(f"{k} expected from omega", ex, EJ, f"c_yakin_ciftler.ciftler.{k}", "common slope times the omega difference", 2865)]
    x = b.x + 1.0
    anahtar(cv, x, H - 11.0, [("dik", MUTED, "expected from ω alone"), ("cizgi", INK, "90% interval")], 3.0)
    anahtar(cv, x, H - 7.0, [("o", INK, "accuracy and w matched"), ("o", GRI, "w not matched")], 3.0)
    anahtar(cv, a.x + 13.0, a.y + a.h - 13.0, [("cizgi", INK, "common line"), ("kesik", MUTED, "within family")], 3.0)
    capraz_anahtar(cv, a.x + 12.8, a.y + a.h - 21.0)
    koyu_anahtar(cv, a.x + 13.0, a.y + a.h - 17.0)
    cv.outer_frame()
    foyk = foy_dogrula([("artik farki", r, 3), ("egim V", tum["egim_V"], 3), ("egim R", tum["egim_R"], 3)])
    son(cv, "addendum_sigma_omega", "Dissimilarity to the CNN panel is largely explained by robustness level; in this set robustness and family are entangled.", [GJ, KJ, EJ], deg, foyk,
        "Similarity against robustness level (block G). (a) Position gives σ and ω of 15 CIFAR-10 models with the common line; V-scr+ is slashed (truncated "
        "AT). The registered residual gap is small, so dissimilarity is largely explained by robustness level; it still excludes zero, and families "
        "barely overlap in ω. (b) ViT minus ResNet cells: exploratory differences with 90% image-bootstrap intervals.", sablon="ortak_satirli_katlar")


def beklenen(q):
    for k, v in q.items():
        if "beklenen" in k:
            return v["kestirim"] if isinstance(v, dict) else v
    raise SystemExit(f"no expected value in {list(q)}")


def eslesir(q):
    for k, v in q.items():
        if "esik" in k and isinstance(v, bool):
            return v
        if "esik" in k and isinstance(v, dict):
            return all(x for x in v.values() if isinstance(x, bool))
    raise SystemExit(f"no matching flag in {list(q)}")


def koyu_anahtar(cv, x, y):
    from matplotlib.lines import Line2D
    for i, e in enumerate(("r224", "vit")):
        xi, yi = cv.inches(x + 1.2 + 2.4 * i, y)
        cv.fig.add_artist(Line2D([xi], [yi], marker=P.entities[e].marker, ms=4.6, mfc=renk(e), mec=INK, mew=.9, ls="none", transform=cv.fig.dpi_scale_trans, zorder=5))
    cv.text(x + 6.0, y, "ink edge: larger pre-training", fontsize=KF, color=INK, ha="left", va="center")


def capraz_anahtar(cv, x, y):
    from matplotlib.lines import Line2D
    xi, yi = cv.inches(x + 1.2, y)
    kw = dict(transform=cv.fig.dpi_scale_trans, zorder=5, ls="none")
    cv.fig.add_artist(Line2D([xi], [yi], marker="^", ms=5, mfc="white", mec=renk("vit"), mew=.8, **kw))
    cv.fig.add_artist(Line2D([xi], [yi], marker=(2, 0, -45), ms=7.2, mec=INK, mew=.8, **kw))
    cv.text(x + 3.8, y, "truncated AT", fontsize=KF, color=INK, ha="left", va="center")


def foy_dogrula(ogeler):
    """Every (name, value, decimals) must be printed in section M14 of the reference sheet."""
    F = Path("results/C1_REFERANS_FOYU.md").read_text(encoding="utf-8").splitlines()
    i = next(k for k, s in enumerate(F) if s.startswith("## M14"))
    j = next((k for k in range(i + 1, len(F)) if F[k].startswith("## ")), len(F))
    out = []
    for ad, v, p in ogeler:
        s = f"{v:+.{p}f}"
        ln = [k + 1 for k in range(i, j) if s in F[k]]
        if not ln:
            raise SystemExit(f"{ad} {s} not in sheet section M14")
        out.append({"ad": ad, "deger": v, "foy_metni": s, "foy_satirlari": ln[:6]})
    return {"karsilastirma_sayisi": len(out), "uyusmayan": 0, "sonuc": "TAMAM", "foy": "results/C1_REFERANS_FOYU.md", "foy_sha256": _v3.sha("results/C1_REFERANS_FOYU.md"), "ayrinti": out}


# ------------------------------------------------------------------ addendum 2
@sekil
def addendum_sensitivity():
    KOS = [("ε 8/255, PGD-10 (main)", "results/q1/konsey_ayrisim_b4.json", "eps8_secilen"), ("ε 4/255", CUR + "B109_ayrisim_e4.json", "eps4"),
           ("ε 16/255", CUR + "B109_ayrisim_e16.json", "eps16"), ("PGD-50", CUR + "B109_ayrisim_pgd50.json", "pgd50"), ("last checkpoint", CUR + "B118_ayrisim_son.json", "son")]
    EJ = CUR + "kesif_ek_okumalar.json"
    KV = {k: yukle(p)["b4"]["F_B4"]["karsitliklar"] for _, p, k in KOS}
    HU = yukle(EJ)["a_hucre_duzeyi"]
    H = 92.0
    cv = tuval("double", H, 4, "serit", "acik_panel")
    L0, g = 33.0, 3.0
    w = (W2 - 1 - L0 - 2 * g) / 3
    TAN = [("H1", "H1, A(σ, scr)", (-.46, -.08), [-.4, -.3, -.2, -.1], (-.46, -.20), -.20, -.15), ("H2", "H2, I(σ)", (-.03, .43), [0, .1, .2, .3, .4], (.10, .43), .10, 0.0),
           ("H3", "H3, A(ρ)", (-.13, .13), [-.1, 0, .1], (-.10, .10), None, None)]
    deg, ks, fd = [], [], []
    h1 = 45.0
    for i, (k, ad, xl, xt, bolge, dogru, yanlis) in enumerate(TAN):
        sol = L0 if i == 0 else 0
        c = kart(cv, ad, .5 + (0 if i == 0 else L0) + i * (w + g), .5, w + sol, h1, n_exempt="the five conditions are the rows")
        ax = c.axes(left=sol + 1.5, right=2.5, top=9.5, bottom=8.0, grid=None)
        eksen(ax, xl, (4.55, -.55), xt, yt=range(5) if i == 0 else [], ylab=[a for a, *_ in KOS] if i == 0 else [])
        ax.axvspan(*bolge, color=BANT, lw=0, zorder=.3)
        if yanlis is not None:
            ax.axvline(yanlis, color=VURGU, lw=LW, ls=(0, (3, 2)), zorder=1)
        ax.axvline(0, color=INK, lw=LW, zorder=1) if k == "H3" else None
        for j, (a, p, kk) in enumerate(KOS):
            q = KV[kk][k]
            e, ci = q["kestirim"], q["ci90"]
            ax.plot(ci, [j, j], color=INK, lw=2.0, solid_capstyle="butt", zorder=3)
            ax.plot([e], [j], ls="none", marker="o", ms=4.8, mfc=INK, mec=INK, zorder=4)
            deg.append(D_(f"{k} {a}", [e] + list(ci), p, f"b4.F_B4.karsitliklar.{k}.kestirim, ci90", "read as stored", 2803 if j else 1525 + int(k[1])))
            if j:
                fd.append((f"{k} {a}", e, 3))
        ks.append(c)
    c = kart(cv, "Direction ρ of the scratch-trained ViT (V-scr)", .5, h1 + 3.0, W2 - 1, H - h1 - 10.5, note="row 1 registered; rows 2 to 5 exploratory; n = 3 seeds")
    ax = c.axes(left=L0 + 1.5, right=38.0, top=9.0, bottom=9.0, grid=None)
    eksen(ax, (-.13, .17), (4.55, -.55), [-.1, -.05, 0, .05, .1, .15], p=2, xl="ρ(V-scr), log scale", yt=range(5), ylab=[a for a, *_ in KOS])
    ax.fill_between([-.1, .1], -.5, .5, color=BANT, lw=0, zorder=.3)          # the band is a registered region only for K-b, the first row
    for q in (-.1, .1):
        ax.plot([q, q], [.5, 4.5], color=MUTED, lw=LW, ls=(0, (3, 2)), zorder=.6)
    yazi(ax, .106, 0, "K-b, registered")
    yazi(ax, .106, 1, "not registered", c=MUTED)
    ax.axvline(0, color=INK, lw=LW, zorder=1)
    for j, (a, p, kk) in enumerate(KOS):
        q = HU[kk]["hucreler"]["V-scr"]["rho"]
        dis = abs(q["kestirim"]) > .1
        ax.plot(q["ci90"], [j, j], color=VURGU if dis else INK, lw=2.0, solid_capstyle="butt", zorder=3)
        isaret(ax, q["tohumlar"], [j] * 3, "vit", 0, 4.4)
        ax.text(1.02, j, f"{f(q['kestirim'], 3, True)} [{f(q['ci90'][0], 3)}, {f(q['ci90'][1], 3)}]", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=KF,
                color=VURGU if dis else INK, fontweight="semibold" if dis else "normal")
        deg.append(D_(f"rho V-scr {a}", [q["kestirim"]] + list(q["ci90"]) + list(q["tohumlar"]), EJ, f"a_hucre_duzeyi.{kk}.hucreler.V-scr.rho", "registered test K-b of the main registration" if not j else "exploratory; t interval over three seeds", 1588 if not j else 2835))
        fd.append((f"rho {a}", q["kestirim"], 3))
    cv.title_strip(ks)
    cv.title_strip([c])
    lejant(cv, 5.5)
    anahtar(cv, 3.0, H - 3.5, [("bant", BANT, "registered region (H1 to H3, K-b)"), ("dikkesik", VURGU, "refuted beyond"), ("dikkesik", MUTED, "±0.10, reference only"),
                               ("cizgi", INK, "90% interval"), ("o:^", renk("vit"), "one seed")], 3.0)
    son(cv, "addendum_sensitivity", "H1, H2 and H3 hold under four further conditions, while the ViT's own directional term leaves the band at 16/255.",
        [p for _, p, _ in KOS] + [EJ], deg, foy_dogrula(fd),
        "Sensitivity to budget, attack steps and checkpoint (B1-09, B1-18). Upper row: estimates with 90% intervals of H1, H2 and H3 in five conditions "
        "against the registered regions. Lower panel: Direction ρ of V-scr, seeds as triangles; the first row is the registered test K-b, the others are "
        "exploratory, and at ε 16/255 ρ lies outside ±0.10.")


if __name__ == "__main__":
    ad = [a for a in sys.argv[1:] if a in SEK] or list(SEK)
    if "--yalniz-kanit" in sys.argv:            # rewrite the evidence file only; PDF, PNG and manifest of the build stay as they are
        def son(cv, stem, mesaj, girdiler, deg, foy, *a, **k):  # noqa: F811
            _v3.kanit(stem, OUT, "H", deg, foy, f"{_v3.V3}/veri_sekilleri.py {stem}")
            print(f"EVIDENCE {stem} {len(deg)}, without sheet line: {sum('foy_satiri' not in q for q in deg)}")
    import traceback
    kot = []
    for a in ad:
        try:
            SEK[a]()
        except BaseException as e:
            kot.append(a)
            print("FAIL", a, "".join(traceback.format_exception(e)[-3:])[-1500:])
    sys.exit(1 if kot else 0)
