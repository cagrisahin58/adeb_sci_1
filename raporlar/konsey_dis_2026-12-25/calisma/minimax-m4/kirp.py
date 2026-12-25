import fitz, sys

# kullanim: python3 kirp.py <pdf> <fx0> <fy0> <fx1> <fy1> <zoom> <cikti>
# kesit, sayfa dikdortgeninin kesirleriyle (0-1) verilir
src, fx0, fy0, fx1, fy1, zoom, out = sys.argv[1:8]
d = fitz.open(src)
p = d[0]
r = p.rect
print('sayfa boyutu', r)
clip = fitz.Rect(r.x0 + float(fx0) * r.width, r.y0 + float(fy0) * r.height,
                 r.x0 + float(fx1) * r.width, r.y0 + float(fy1) * r.height)
pix = p.get_pixmap(matrix=fitz.Matrix(float(zoom), float(zoom)), clip=clip)
pix.save(out)
print('yazildi', out, pix.width, pix.height)
