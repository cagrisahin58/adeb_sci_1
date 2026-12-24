import re,io,sys,os,subprocess,shutil
sys.stdout.reconfigure(encoding='utf-8')
SRC='b/paper/manuscript/sections'; 
import importlib.util
def words(t):
    t=re.sub(r'~?\\cite\{[^}]*\}','',t); t=re.sub(r'\$[^$]*\$',' M ',t); t=re.sub(r'\\ref\{[^}]*\}|\\eqref\{[^}]*\}','R',t); t=re.sub(r'\\[a-zA-Z@]+\*?',' ',t); t=re.sub(r'[{}~\\]',' ',t)
    return len([w for w in t.split() if re.search(r'\w',w)])
def sents(p):
    m=[];tmp=re.sub(r'\$[^$]*\$',lambda x:x.group(0).replace('. ','.\x00'),p)
    tmp=re.sub(r'(et al\.|Fig\.|vs\.|i\.e\.) ',lambda x:x.group(0)[:-1]+'\x01',tmp)
    return [s.replace('\x00',' ').replace('\x01',' ') for s in re.split(r'(?<=[.?!}]) (?=[A-Z$\\])',tmp)]
# (file,line,words to remove) 999=whole paragraph
A={'01_introduction':{19:95,29:55,34:45,40:45,45:105,49:20,51:20},
'02_related_work':{19:20,23:30,39:45,47:50,55:35},
'03_methodology':{28:28,148:40,178:15,221:45,233:12,258:20,275:45,302:35,305:25,308:30,312:60},
'04_experiments':{19:20,57:20,67:35,71:20,75:45,141:40,144:45,147:15,151:30,158:35,220:20,226:55,231:25,236:20,241:35,245:35,333:40,339:25,384:25,387:20,393:15,444:30,454:45,503:25,506:15,509:20,512:25,515:15,517:999,536:30,599:35,602:30,607:55,611:25,615:20,618:15,621:40,667:35,671:15,674:25,685:20,688:20},
'04z_computational':{19:45,29:25},
'05_discussion':{19:150,21:55,24:90,26:60,36:105,41:30,49:60,53:25,65:130,74:80,80:55,88:25},
'06_conclusion':{12:125,14:75,16:0},
'07_appendix':{40:15,84:15,103:15,111:35,118:10,126:10}}
B={'01_introduction':{12:15,14:15,16:25,19:30,29:15,34:25,40:10},
'02_related_work':{19:29,21:30,23:35,35:35,39:45,47:25,55:55},
'03_methodology':{57:10,68:35,85:20,98:35,110:20,120:40,171:15,178:15,180:10,195:40,203:50,221:15,255:10,258:20,270:60,275:40,302:35,305:60,308:50,312:30,314:15},
'04_experiments':{54:30,67:15,71:25,75:35,147:35,151:15,154:20,158:35,220:15,231:35,241:55,245:40,336:20,384:25,396:30,447:20,454:70,509:35,512:30,599:20,602:55,607:55,611:30,615:35,618:20,621:40,667:20,671:25,674:30,678:30,685:40,688:20},
'04z_computational':{15:40,19:15,29:10},
'05_discussion':{19:30,24:30,36:15,41:40,49:25,65:50,74:50,80:45,88:35},
'06_conclusion':{12:25,14:20}}
figA=['fig:addendum_sensitivity','fig:estimates_forest']
figB=['fig:prereg_chain','fig:panel_members','fig:attack_side','fig:spread_clean_gap','tab:reduced_panel','tab:external_pool','fig:epsilon_sweep','tab:gradient','tab:spatial','fig:feature_degradation']
figC=['fig:protocol_settings','fig:source_gap_split','tab:simple_effects','fig:similarity_matrix','fig:cells_interaction']
def build(name,plans,figs,appsup=False,scale={},extra=None):
    d=name+'/paper'; shutil.rmtree(name,ignore_errors=True); shutil.copytree('b/paper',d)
    tot=0
    for f in sorted(os.listdir(SRC)):
        k=f[:-4]; L=io.open(os.path.join(SRC,f),encoding='utf-8').read().split('\n')
        want={}
        for p in plans:
            for ln,w in p.get(k,{}).items(): want[ln]=want.get(ln,0)+w
        for ln,w in want.items():
            s=L[ln-1]; n0=words(s)
            if w>=n0: L[ln-1]=''; tot+=n0; continue
            S=sents(s); got=0
            # greedily drop sentences closest to need (subset sum small)
            import itertools
            best=(9e9,())
            c=[words(x) for x in S]
            for r in range(0,min(len(S),6)+1):
                for comb in itertools.combinations(range(1,len(S)),r):
                    e=abs(sum(c[i] for i in comb)-w)
                    if e<best[0]: best=(e,comb)
            L[ln-1]=' '.join(x for i,x in enumerate(S) if i not in best[1]); tot+=sum(c[i] for i in best[1])
        t='\n'.join(L)
        for fg in figs:
            t=re.sub(r'\\begin\{(figure\*?|table\*?)\}(?:(?!\\end\{\1\}).)*?\\label\{'+re.escape(fg)+r'\}.*?\\end\{\1\}','',t,flags=re.S)
        if k=='07_appendix' and appsup:
            i=t.index(r'\section{Behavioral'); j=t.index(r'\section{Checkpoint'); t=t[:i]+t[j:]
        for a,h in scale.items(): t=t.replace(r'\includegraphics[width=\textwidth]{../figures_v3/'+a+'.pdf}',r'\includegraphics[width=\textwidth,height=%scm]{../figures_v3/%s.pdf}'%(h,a))
        if extra: t=extra(k,t)
        io.open(d+'/manuscript/sections/'+f,'w',encoding='utf-8',newline='\n').write(t)
    cwd=os.getcwd(); os.chdir(d+'/manuscript')
    for _ in range(2): subprocess.run(['pdflatex','-interaction=nonstopmode','main.tex'],capture_output=True)
    os.chdir(cwd)
    import fitz
    D=fitz.open(d+'/manuscript/main.pdf'); 
    app=[i for i,p in enumerate(D,1) if re.search(r'^APPENDIX',p.get_text(),re.M)]
    dat=[i for i,p in enumerate(D,1) if 'DATA AND CODE' in p.get_text()]
    ref=[i for i,p in enumerate(D,1) if re.search(r'^REFERENCES',p.get_text(),re.M)]
    last=D[-1]; ys=[b[3] for b in last.get_text('blocks') if b[3]<730]
    print(name,'words removed',tot,'pages',len(D),'appendix starts',app[:1],'data',dat,'refs',ref,'last page text words',len(last.get_text().split()))
if __name__=='__main__':
    build('t0',[],[])
    build('tAtext',[A],[])
    build('tA',[A],figA)
    build('tAB',[A,B],figA+figB,appsup=True,scale={'fig5_registry_map':10.5,'fig1_study_overview':12.5})
    build('tABC',[A,B],figA+figB+figC,appsup=True,scale={'fig5_registry_map':10.5,'fig1_study_overview':12.5})
