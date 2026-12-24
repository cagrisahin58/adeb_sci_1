from pathlib import Path as P
import re
m=P('paper/manuscript')
files=[m/'main.tex',*sorted((m/'sections').glob('0*.tex')),m/'references.bib',P('results/C1_REFERANS_FOYU.md')]
L=[f.read_text(encoding='utf-8-sig').splitlines() for f in files]
def count(j,a,b):
 t='\n'.join(x for x in L[j][a-1:b] if not x.lstrip().startswith('%'))
 t=re.sub(r'\\(?:cite|ref|eqref|label|includegraphics|begin|end|setlength|multicolumn|url)(?:\[[^]]*\])?\{[^{}]*\}', ' ', t)
 t=re.sub(r'\\[a-zA-Z]+[*]?',' ',t)
 return len(re.findall(r"[A-Za-z]+(?:[-'][A-Za-z0-9]+)*",t))
cuts=[(1,19,49,310),(2,19,23,110),(3,36,41,0),(3,151,156,0),(3,206,211,0),(3,280,285,0),(3,302,324,260),(4,75,75,25),(4,108,131,0),(4,141,158,355),(4,220,245,430),(4,251,279,0),(4,369,374,0),(4,384,396,150),(4,401,435,38),(4,521,526,0),(4,536,536,0),(4,607,621,350),(4,624,649,0),(4,667,688,290),(4,692,697,0),(4,712,717,0),(5,15,29,100),(6,19,36,235),(6,65,88,315),(7,12,16,115),(8,23,96,0),(8,98,126,0),(8,128,187,0)]
s=0
for j,a,b,keep in cuts:
 n=count(j,a,b)
 print(j,a,b,n,keep,n-keep)
 s+=n-keep
print("estimated removed:",s)
bib=re.findall(r'(?m)^@\w+\{([^,]+),','\n'.join(L[9]))
body='\n'.join(t for f in L[:9] for t in f if not t.strip().startswith('%'))
cited=set(k.strip() for v in re.findall(r'\\cite\{([^}]+)\}',body) for k in v.split(','))
print(len(bib),len(cited),'missing',cited-set(bib),'duplicate keys',len(bib)-len(set(bib)))
print("AA products",85.78*0.442,73.53*0.396)
print("gap",0.3738/0.3893,"sum",5.13-2.03+1.30)
print("q arithmetic", sum([1.364,.682,.547])/3)
print('figures and tables',len(re.findall(r'\\begin\{figure',body)),len(re.findall(r'\\begin\{table',body)))

import fitz
d=fitz.open(m/'main.pdf')
for pi,key in [(19,'Singh2023Revisiting_ConvNeXt-T'),(21,'residual of')]:
 print('font',pi,[(s['text'][:32],round(s['size'],2)) for b in d[pi-1].get_text('dict',flags=0)['blocks'] for l in b.get('lines',[]) for s in l['spans'] if key in s['text']])
print("main counts",len(d),len(L[10]))
for j,a,b in [(4,241,241),(1,49,49),(4,536,536),(6,88,88),(7,16,16),(4,141,141),(3,302,314)]:
 print('sub',j,a,b,count(j,a,b))
print('Foy 649 vs Mahmood',5.7-42.5)
print('retention ratio',0.3738/0.3893)
print('Estimated cut by group')
for group in [[0],[1],[2,3,4,5],[6],[7,8],[9],[10,11],[12,13,14,15],[16,17,18],[19,20,21],[22],[23],[24],[25],[26,27,28]]:
 print(group,sum(count(j,a,b)-keep for j,a,b,keep in [cuts[i] for i in group]))

