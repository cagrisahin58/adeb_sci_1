#!/usr/bin/env python
"""Build paper/submission/Drawing_drafts_v3 from the installed v3 figures (adapted from ../figures_v2/_paket_v2.py).

    python -B -X utf8 paper/figures_v3/_paket_v3.py

Schematics: the Visio draft (only when the build PDF is byte-identical to the installed PDF; author fields emptied
in the package copy, every other member unchanged), manifest and evidence. Data figures: the vector drawing (.svg),
manifest, millimetre check and evidence.
"""
import hashlib
import io
import json
import shutil
import sys
import zipfile
from pathlib import Path

import _v3  # noqa: F401  (sets the environment)
from _hepsi_v3 import AD, SIRA, yer

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures_v2"))
from _paket_v2 import AUTHOR_RE, TITLE, authors_of  # noqa: E402,F401

HERE = Path("paper/figures_v3")
PKG = Path("paper/submission/Drawing_drafts_v3")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def blank(src, dst):
    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, "w") as zo:
        for i in zi.infolist():
            d = zi.read(i.filename)
            if i.filename == "docProps/core.xml":
                d = AUTHOR_RE.sub(lambda m: (m.group(1) + m.group(3)) if m.group(1) else (m.group(4) + m.group(6)), d.decode("utf-8")).encode("utf-8")
            zo.writestr(i, d, compress_type=i.compress_type)
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(dst) as b:
        assert a.namelist() == b.namelist()
        assert all(a.read(n) == b.read(n) for n in a.namelist() if n != "docProps/core.xml")


def main():
    if PKG.exists():
        shutil.rmtree(PKG)
    for d in ("visio", "charts", "evidence"):
        (PKG / d).mkdir(parents=True)
    rows, au = [], {}
    nums = {}
    aux = Path("paper/manuscript/main.aux").read_text(encoding="utf-8", errors="replace")
    import re
    for s in AD:
        m = re.search(r"\\newlabel\{fig:" + s + r"\}\{\{(\d+)\}", aux)
        if not m:
            sys.exit(f"fig:{s} has no number in paper/manuscript/main.aux")
        nums[s] = int(m.group(1))
    assert sorted(nums.values()) == list(range(1, 17)), nums          # 16 figures since the merge of 25 Dec 2026
    for s, name in sorted(AD.items(), key=lambda k: nums[k[0]]):
        y = HERE / "yapim" / yer(s)
        if sha(y / f"{s}.pdf") != sha(HERE / f"{name}.pdf"):
            sys.exit(f"{name}: build PDF differs from the installed PDF")
        if s in SIRA[:6]:
            dst = PKG / "visio" / f"{name}.vsdx"
            blank(y / f"{s}.vsdx", dst)
            assert not any(authors_of(dst))
            au[name] = authors_of(y / f"{s}.vsdx")
            rows.append((nums[s], f"visio/{name}.vsdx", "Visio drawing"))
            ek = [(".fig.json", "figure manifest"), (".kanit.json", "evidence file")]
        else:
            shutil.copyfile(HERE / f"{name}.svg", PKG / "charts" / f"{name}.svg")
            rows.append((nums[s], f"charts/{name}.svg", "vector drawing"))
            ek = [(".fig.json", "figure manifest"), (".mm.json", "millimetre check"), (".kanit.json", "evidence file")]
        for e, w in ek:
            kl = "charts" if s not in SIRA[:6] and e != ".kanit.json" else "evidence"
            shutil.copyfile(HERE / f"{name}{e}", PKG / kl / f"{name}{e}")
            rows.append((nums[s], f"{kl}/{name}{e}", w))
    _v3.yaz(PKG / "SHA256SUMS.txt", "".join(f"{sha(PKG / r)}  {r}\n" for _, r, _w in rows))
    tab = "\n".join(f"| Figure {n} | {r} | {w} | {sha(PKG / r)} |" for n, r, w in rows)
    _v3.yaz(PKG / "README.md", f"""# Drawing drafts (figure set v3)

This supplementary package holds the drawing files of figure set v3 of the manuscript "{TITLE}".
The five schematics (visio/) were drawn in Microsoft Visio as vector shapes; the coordinates were read back from
Visio by a millimetre controller before export, and the PDF exported with each draft is byte-identical to the
installed figure. The eleven data figures (charts/) were drawn by a script from the result files on a millimetre
card layout; charts/ gives the vector drawing, the manifest and the millimetre check of each. File names keep the build order of the set, in which three figures were later merged into others (numbers 6 and 13 are
not used); the table gives the number each figure has in the built
manuscript. Manifests are .fig.json files (size, panels, colours); evidence/ holds the evidence file of every figure
(.kanit.json: printed values with source file and key) and the manifests of the schematics. For double-blind review the author fields of the
document properties (docProps/core.xml) were emptied in these .vsdx copies; every other part is byte-identical to
the draft. Figure 1 embeds four test images each of CIFAR-10 and CIFAR-100; no image was generated or edited, and
no ImageNetV2 image is reproduced.

| Figure | File | Content | SHA-256 |
| --- | --- | --- | --- |
{tab}

SHA256SUMS.txt lists the same digests (`sha256sum -c SHA256SUMS.txt`).
""")
    print("files", sum(p.is_file() for p in PKG.rglob("*")), nums)
    print("authors in build drafts", json.dumps(au, ensure_ascii=False))


if __name__ == "__main__":
    main()
