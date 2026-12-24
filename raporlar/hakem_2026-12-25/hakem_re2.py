src=open('re.py').read().split("logit=lambda")[0]
exec(src)
def run(P,R32,V,label):
    for mode in("tc","bc","half"):
        rows=[]
        for r,v in zip(R32,V):
            def parts(i,c):
                e=(g(i,i)[0]&g(c,c)[0]) if mode!="tc" else None; ew=e if mode=="bc" else None
                return np.mean([[np.log(T(i,c,b,e)),np.log(T(c,i,b,e)),np.log(T(i,i,a,ew)),np.log(T(c,c,a,ew))] for a,b in((ev,od),(od,ev))],0)
            pr=np.array([parts(r,c) for c in P]).mean(0); pv=np.array([parts(v,c) for c in P]).mean(0)
            s=lambda p:.5*(p[0]+p[1]-p[2]-p[3]); rh=lambda p:p[1]-p[0]-p[2]+p[3]
            G=pr[0]-pv[0]; a=s(pr)-s(pv); d=-.5*(rh(pr)-rh(pv)); w=pr[3]-pv[3]
            rows.append([G,a,d,w,a/G,a/(a+d),rh(pv)])
        rows=np.array(rows); print(label,mode,"G,sym,dir,panelw,sym/G,sym/(sym+dir),rhoV"); print(rows.round(3)); print("  mean",rows.mean(0).round(3))
run(P,C["R32"],C["V-scr"],"C10")
c=load(R+"konsey_b9_c100/matris"); names=sorted({a for a,b in c}); print(len(c),names)
import json
t=json.load(open("//wsl.localhost/Ubuntu-22.04/home/firat/projects/adeb_sci_1/raporlar/konsey_2026-10-29/hucre_tablosu_b9.json",encoding="utf-8"))["modeller"]
fs=c; D.clear()
P1=[k for k,v in t.items() if v.get("birincil_panel")]; print(P1)
Rs=sorted(k for k,v in t.items() if "R" in v["hucre"] and not v.get("birincil_panel") and "ResNet18" in k); Vs=sorted(k for k in t if "ViT" in k)
print(Rs,Vs); run(P1,Rs,Vs,"C100")
