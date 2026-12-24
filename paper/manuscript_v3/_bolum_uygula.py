#!/usr/bin/env python3
"""Apply the v3 figure set to the copied sections (see derle_v3.sh). Only paper/manuscript_v3/sections is written.

1. every figure environment whose label has a v3 caption is rewritten: path, caption, and float width by the figure's
   kind (single: figure and \\columnwidth, double: figure* and \\textwidth);
2. govde_duzeltmeler_v3.tsv replaces body phrases that name a position the v3 figure no longer has; a phrase that is
   not found once is reported and skipped (the text is still being edited), never guessed;
3. the two addendum figures are placed after \\label{tab:addendum_blocks} and \\label{tab:addendum_sensitivity}, and one
   sentence with their references is added to the subsection \\label{sec:addendum_blocks}. If an anchor is missing the
   step prints a warning and the build goes on.
"""
import io
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = HERE / "sections"
YENI = [("fig:addendum_sigma_omega", "tab:addendum_blocks",
         "Figure~\\ref{fig:addendum_sigma_omega} shows block G model by model."),
        ("fig:addendum_sensitivity", "tab:addendum_sensitivity",
         "Figure~\\ref{fig:addendum_sensitivity} sets the estimates of blocks B1-09 and B1-18 against their registered regions.")]


def grup(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            d += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            d -= 1
            if d == 0:
                return j + 1
    raise SystemExit("unbalanced braces")


def altyazilar():
    t, out = (HERE / "altyazilar_v3.tex").read_text(encoding="utf-8"), {}
    for m in re.finditer(r"\\altyazi\{(fig:[a-z_]+)\}\{(\w+)\}\{(\w+)\}", t):
        out[m.group(1)] = (m.group(2), m.group(3), t[m.end() + 1:grup(t, m.end()) - 1])
    return out


def ortam(lab, a):
    kind, ad, cap = a
    st, w = ("*", "\\textwidth") if kind == "double" else ("", "\\columnwidth")
    return (f"\\begin{{figure{st}}}[!t]\n\\centering\n\\includegraphics[width={w}]{{../figures_v3/{ad}.pdf}}\n"
            f"\\caption{{{cap}}}\n\\label{{{lab}}}\n\\end{{figure{st}}}")


def main():
    A = altyazilar()
    if (HERE / "govde_duzeltmeler_v3.tsv").is_file():
        for ln in (HERE / "govde_duzeltmeler_v3.tsv").read_text(encoding="utf-8").splitlines()[1:]:
            if not ln.strip():
                continue
            f, eski, yeni = ln.split("\t")[:3]
            t = (S / f).read_text(encoding="utf-8")
            if t.count(eski) != 1:
                print(f"WARNING body phrase found {t.count(eski)} times in {f}, skipped: {eski[:70]}")
                continue
            io.open(S / f, "w", encoding="utf-8", newline="\n").write(t.replace(eski, yeni))
            print("body phrase replaced:", eski[:60])
    kul = set()
    for p in sorted(S.glob("*.tex")):
        t = p.read_text(encoding="utf-8")

        def deg(m):
            lab = re.search(r"\\label\{(fig:[a-z_]+)\}", m.group(0))
            if not lab or lab.group(1) not in A:
                if "../figures/" in m.group(0):
                    sys.exit(f"{p.name}: figure without a v3 version: {m.group(0)[:200]}")
                return m.group(0)
            kul.add(lab.group(1))
            return ortam(lab.group(1), A[lab.group(1)])
        t2 = re.sub(r"(?m)^\\begin\{figure\*?\}.*?^\\end\{figure\*?\}", deg, t, flags=re.S)
        if t2 != t:
            io.open(p, "w", encoding="utf-8", newline="\n").write(t2)
    p = S / "04_experiments.tex"
    t = p.read_text(encoding="utf-8")
    for lab, tab, cumle in YENI:
        if lab in kul:
            continue
        i = t.find(f"\\label{{{tab}}}")
        s0 = t.find("\\label{sec:addendum_blocks}")
        if i < 0 or s0 < 0 or lab not in A:
            print(f"WARNING {lab}: anchor {tab} or sec:addendum_blocks not in the text yet; figure not placed")
            continue
        m = re.compile(r"\\end\{table\*?\}").search(t, i)
        t = t[:m.end()] + "\n\n" + ortam(lab, A[lab]) + t[m.end():]
        r = re.compile(r"(?m)^(?!%).*\\ref\{" + re.escape(tab) + r"\}.*$").search(t, s0)       # the paragraph that cites the table
        if not r:
            print(f"WARNING {lab}: no paragraph cites {tab}; sentence not added")
            continue
        t = t[:r.end()] + " " + cumle + t[r.end():]
        kul.add(lab)
        print(f"placed {lab} after {tab}, sentence added")
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    eksik = set(A) - kul
    print("figures applied:", len(kul), "| not in the text:", sorted(eksik) or "none")


if __name__ == "__main__":
    main()
