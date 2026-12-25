import fitz, glob, os, re

KOK = '/home/firat/projects/adeb_sci_1/'
# 1) Sekil PDF'lerinde en kucuk yazi boyutu (pt; sekil sayfasi 1:1 basildigi varsayilir)
for f in sorted(glob.glob(KOK + 'paper/figures_v3/*.pdf')):
    ad = os.path.basename(f)
    if ad.startswith('_') or ad.startswith('addendum_sensitivity'):
        continue
    d = fitz.open(f)
    p = d[0]
    olcumler = []
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l.get('spans', []):
                if s['text'].strip():
                    olcumler.append(round(s['size'], 2))
    if olcumler:
        olcumler.sort()
        print(f'{ad:34s} sayfa {p.rect.width:6.1f}x{p.rect.height:6.1f} pt  min {olcumler[0]:5.2f}  p10 {olcumler[len(olcumler)//10]:5.2f}  medyan {olcumler[len(olcumler)//2]:5.2f}  n {len(olcumler)}')
    else:
        print(f'{ad:34s} metin yok (sekil metni egrilerden olusuyor olabilir)')

# 2) Govde metni sozcuk sayimi (yorum, tablo ve sekil bloklari haric)
import io
def govde(yol):
    t = open(yol, encoding='utf-8').read()
    t = re.sub(r'(?m)^\s*%.*$', '', t)
    t = re.sub(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', ' ', t, flags=re.S)
    t = re.sub(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}', ' ', t, flags=re.S)
    t = re.sub(r'\\begin\{tabular\}.*?\\end\{tabular\}', ' ', t, flags=re.S)
    t = re.sub(r'\\cite\w*\{[^}]*\}', ' ', t)
    t = re.sub(r'\\ref\{[^}]*\}', ' ', t)
    t = re.sub(r'\\label\{[^}]*\}', ' ', t)
    t = re.sub(r'\\[A-Za-z]+\*?', ' ', t)
    t = re.sub(r'[{}$&\\~^_#]', ' ', t)
    return len(t.split())

toplam = 0
for ad in ['01_introduction', '02_related_work', '03_methodology', '04_experiments', '04z_computational', '05_discussion', '06_conclusion', '07_appendix']:
    n = govde(KOK + f'paper/manuscript/sections/{ad}.tex')
    toplam += n
    print(f'{ad:22s} {n}')
print('toplam', toplam)
