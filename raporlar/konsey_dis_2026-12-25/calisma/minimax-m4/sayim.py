import re, glob

KOK = '/home/firat/projects/adeb_sci_1/'

src = open(KOK + 'paper/manuscript/main.tex', encoding='utf-8').read()
ab = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', src, re.S).group(1)
print('ham bosluk tokeni:', len(ab.split()))

t = ab
t = re.sub(r'\\eps', 'eps', t)
t = re.sub(r'\\%', '%', t)
t = re.sub(r'\\pm', '+-', t)
t = re.sub(r'\\times', 'x', t)
t = re.sub(r'\$[^$]*\$', 'X', t)
t = re.sub(r'\\[A-Za-z]+', '', t)
t = re.sub(r'[{}]', '', t)
print('sadelestirilmis token:', len(t.split()))

words = re.findall(r"[A-Za-z0-9][A-Za-z0-9\.\-\+/']*", ab.replace('\\eps', 'eps').replace('\\%', '%'))
print('kelime-benzeri:', len(words))

kw = re.search(r'\\begin\{IEEEkeywords\}(.*?)\\end\{IEEEkeywords\}', src, re.S).group(1)
print('dizin terimi sayisi:', len([k for k in kw.split(',') if k.strip()]))

bib = open(KOK + 'paper/manuscript/references.bib', encoding='utf-8').read()
keys = re.findall(r'@\w+\{([^,]+),', bib)
print('bib girdisi:', len(keys), 'benzersiz:', len(set(keys)))

dosyalar = [KOK + 'paper/manuscript/main.tex'] + sorted(glob.glob(KOK + 'paper/manuscript/sections/*.tex'))
tex = ''
for f in dosyalar:
    tex += open(f, encoding='utf-8').read()
cited = set()
for m in re.finditer(r'\\cite\w*\{([^}]*)\}', tex):
    for k in m.group(1).split(','):
        cited.add(k.strip())
print('atif yapilan anahtar:', len(cited))
print('atif yapilmayan bib girdisi:', sorted(set(keys) - cited))
print('bibde olmayan atif:', sorted(cited - set(keys)))

for pat in ['internal review', 'Internal review', 'internal audit', 'konsey', 'council', 'hakem', 'reviewer']:
    hits = []
    for f in dosyalar:
        for i, l in enumerate(open(f, encoding='utf-8').read().split('\n')):
            if pat in l:
                hits.append(f.split('/')[-1] + ':' + str(i + 1))
    print(repr(pat), '->', hits[:10])

# Sekil ve tablo sayimi (PDF metninden)
pdf = open(KOK + 'raporlar/konsey_dis_2026-12-25/calisma/minimax-m4/pdf_metin_temiz.txt', encoding='utf-8').read()
figs = re.findall(r'FIGURE (\d+)\.', pdf)
tabs = re.findall(r'TABLE (\d+)\.', pdf)
print('PDF sekil etiketleri:', sorted(set(int(x) for x in figs)), 'adet', len(set(figs)))
print('PDF tablo etiketleri:', sorted(set(int(x) for x in tabs)), 'adet', len(set(tabs)))
refs = re.findall(r'\n\[(\d+)\] ', pdf)
print('PDF kaynak etiketleri:', len(refs), 'son:', refs[-3:] if refs else None)
