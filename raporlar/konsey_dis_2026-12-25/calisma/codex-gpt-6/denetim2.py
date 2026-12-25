from pathlib import Path
import re,hashlib
w=Path(__file__).resolve().parent
base=w.parents[1]
m=Path("paper/manuscript")
k=Path("raporlar/konsey_2026-10-29")
s={a:m/'sections'/(a+'_'+b+'.tex') for a,b in zip('01 02 03 04 04z 05 06 07'.split(),'introduction related_work methodology experiments computational discussion conclusion appendix'.split())}
s.update(dict(main=m/'main.tex',bib=m/'references.bib',F=Path('results/C1_REFERANS_FOYU.md'),O=k/'ON_KAYIT_2026-10-29.md',E=k/'ON_KAYIT_EK_B8_B10_2026-10-30.md',B=k/'ON_KAYIT_EK_CURUTME_2026-11-08.md',S=k/'ON_KAYIT_SAPMALAR_CURUTME_2026-11-08.md',D=Path('results/q1_research/ONKAYIT_SAPMALAR.md'),old=base/'yanitlar/MAKALE1_codex-gpt-6.md',K=base/'sorular/MAKALE_KONSEY_2_KARARLAR.md'))
for a,b in zip('cl hi de'.split(),'cover_letter.tex highlights.txt declarations.txt'.split()):s[a]=Path('paper/submission')/b
def read(a):return s[a].read_text(encoding='utf-8-sig')
for f,v in re.findall(r'\| \x60([^\x60]+)\x60 \| \x60([a-f0-9]{64})\x60',read("K")):print(f,hashlib.sha256(Path(f).read_bytes()).hexdigest()==v)
tex='\n'.join(read(a) for a in 'main 01 02 03 04 04z 05 06 07'.split())
tex=re.sub(r'(?<!\\)%.*','',tex)
c=[x.strip() for t in re.findall(r'\\cite\{([^}]+)\}',tex) for x in t.split(',')]
b=re.findall(r'@\w+\s*\{\s*([^,\s]+),',read('bib'))
print(len(b),len(set(b)),len(set(c)),set(b)-set(c),set(c)-set(b))
print(len(re.search(r'\\begin{abstract}(.*?)\\end{abstract}',tex,re.S)[1].split()))

import fitz, statistics
d=fitz.open(m/'main.pdf')
print(len(d),len(re.findall(r'\\begin{figure\*?}',tex)),len(re.findall(r'\\begin{table\*?}',tex)))
print('PDF refs',re.findall(r'^\[(\d+)\]', '\n'.join(p.get_text() for p in [d[i] for i in (23,24,25)]),re.M)[-1:])
print('AI',[(a,i) for a in 'main 01 02 03 04 04z 05 06 07 bib'.split() for i,l in enumerate(read(a).splitlines(),1) if re.search(r'claude|anthropic',l.split('%')[0],re.I)])
F=read('F').splitlines()
def row(i):return [a.strip() for a in F[i-1].strip('|').split('|')]
for i in (3254,3259):
 g,sy,di,sh,q=([float(a) for a in row(n)[2].split(';')] for n in range(i,i+5))
 print(i,'sum residuals', [round(a-b-c-d,5) for a,b,c,d in zip(g,sy,di,sh)],'mean q',statistics.mean(q))
print('growth contribution',float(row(3272)[4])/float(row(3272)[1]))
for i in (963,959,974,981):
 r=row(i)
 print(i,r[0],'raw - tc',round(float(r[1])-float(r[2]),3),'spread',r[6])
for i in range(1909,1923):
 r=row(i)
 clean,raw,acc,wbox=map(float,r[6:10])
 strict=round(clean*20)-round(clean*20*wbox/100)
 if strict!=round(acc*20):print('F',i,r[0],clean,acc,wbox,'n clean',round(clean*20),'n strict',strict,'strict %',strict/20,'attack %',acc)
print('abs change of gap',float(row(1620)[1])-float(row(1622)[1]),'ratio',float(row(1622)[1])/float(row(1620)[1]))
print('seed contrasts', (float(row(2234)[3])+float(row(2235)[3]))/2)
print('protocol spread, delta',float(row(53)[3].split('$')[0])-float(row(54)[3].split('$')[0]))
print('3-way shares',[(i,round(float(row(i)[3]) / (float(row(i)[3])+float(row(i)[4])),6)) for i in [3241,3244]])
print('sample SD',float(row(2049)[-1]))
for i in (110,111,114,135):print('main',i,read('main').splitlines()[i-1])
for i in (180,181,428,453,510,542,545,550,561):print('04',i,read('04').splitlines()[i-1])
