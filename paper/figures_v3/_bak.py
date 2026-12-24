"""Contact sheet for eye checks: python _bak.py <out> <stem>... ; print-scale at 200 dpi."""
import sys
from pathlib import Path
from PIL import Image
o, st = sys.argv[1], sys.argv[2:]
h = Path(__file__).resolve().parent / "yapim"
ims = []
for s in st:
    p = next(q for q in (h / "charts" / f"{s}.png", h / "visio" / f"{s}.png") if q.is_file())
    i = Image.open(p).convert("RGB")
    ims.append(i.resize((i.width * 220 // 600, i.height * 220 // 600), Image.LANCZOS))
W = max(i.width for i in ims) + 20
rows, y, x, rh = [], 0, 0, 0
pos = []
for i in ims:
    if x + i.width > W:
        y, x, rh = y + rh + 25, 0, 0
    pos.append((x, y)); x += i.width + 25; rh = max(rh, i.height)
c = Image.new("RGB", (W, y + rh), "white")
for i, p in zip(ims, pos):
    c.paste(i, p)
c.save(o)
