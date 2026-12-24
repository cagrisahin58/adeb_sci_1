import numpy as np,glob,os,re,itertools
from scipy import stats
R="//wsl.localhost/Ubuntu-22.04/home/firat/projects/adeb_sci_1/results/q1/"
def load(d):
    o={}
    for f in glob.glob(d+"/per_sample_*.npz"):
        a,b=os.path.basename(f)[11:-4].split("_to_")
        o[(a,b)]=f
    return o
fs=load(R+"curutme_2026-11-08/D_matris")
if len(fs)<784:
    for d in ("konsey_b2_panel","konsey_b4_matris","curutme_2026-11-08/A_matris"):
        for k,v in load(R+d).items(): fs.setdefault(k,v)
print(len(fs)); z=np.load(next(iter(fs.values()))); print({k:(z[k].shape,z[k].dtype) for k in z.files})
P=["Wong2020Fast","Engstrom2019Robustness","Carmon2019Unlabeled","Gowal2020Uncovering_28_10_extra","Sehwag2021Proxy_R18","Addepalli2022Efficient_RN18","Rade2021Helper_R18_ddpm"]
C={"V-scr":["ViT_Tiny_AT_s200%d"%i for i in(1,2,3)],"R32":["ResNet18_AT_s100%d"%i for i in(1,2,3)],"V-IN":["V_IN_s2101","V_IN_s2102"],"R224-scr":["R224_scr_s1201","R224_scr_s1202"],"R224-IN":["R224_IN_s1301","R224_IN_s1302"],"V-scr+":["V_scrp_s2401","V_scrp_s2402"],"V-IN21k":["V_IN21k_s2501","V_IN21k_s2502"],"SWSL":["R224_SWSL_s1501","R224_SWSL_s1502"]}
M=[m for v in C.values() for m in v]
def key(z,opts):
    for o in opts:
        if o in z.files: return z[o].astype(bool)
    raise KeyError(z.files)
D={}
def g(i,j):
    if (i,j) not in D:
        z=np.load(fs[(i,j)]); D[(i,j)]=(~key(z,["target_clean_wrong"]) if "target_clean_wrong" in z.files else key(z,["target_clean_correct"]), key(z,["target_adv_wrong"]))
    return D[(i,j)]
def T(i,j,idx,extra=None):
    c,w=g(i,j); c=c[idx]; w=w[idx]
    if extra is not None: c=c&extra[idx]
    return 100*(c&w).sum()/c.sum()
n=len(g(M[0],M[0])[0]); ev=np.arange(0,n,2); od=np.arange(1,n,2); al=np.arange(n)
def lt(i,j,sc=np.log,bc=False):
    e=None
    if bc: e=g(i,i)[0]&g(j,j)[0]
    out=[]
    for a,b in((ev,od),(od,ev)):
        Tij,Tji=sc(T(i,j,b,e)),sc(T(j,i,b,e)); wi,wj=sc(T(i,i,a,e)),sc(T(j,j,a,e))
        out.append((.5*(Tij+Tji-wi-wj),Tij-Tji-wj+wi))
    return np.mean(out,0)
def sr(m,**k):
    v=np.array([lt(c,m,**k) for c in P]); return v[:,0].mean(),v[:,1].mean()
logit=lambda x: np.log(x/100/(1-x/100))
for name,k in (("log",{}),("logit",{"sc":logit}),("both-correct",{"bc":True})):
    s={m:sr(m,**k) for m in M}
    cs={c:np.mean([s[m] for m in v],0) for c,v in C.items()}
    q=[]
    for a,b in zip(C["R32"],C["V-scr"]):
        S_=s[a][0]-s[b][0]; G=S_-.5*(s[a][1]-s[b][1]); q.append((round(S_/G,3),round(G,3)))
    print(name,"q",q,round(np.mean([x[0] for x in q]),4))
    print("  rho V-scr",[round(s[m][1],3) for m in C["V-scr"]],round(cs["V-scr"][1],4))
    H1=cs["V-scr"][0]-cs["R224-scr"][0]; H2=cs["V-IN"][0]-cs["V-scr"][0]-cs["R224-IN"][0]+cs["R224-scr"][0]
    H3=.5*(cs["V-scr"][1]-cs["R224-scr"][1]+cs["V-IN"][1]-cs["R224-IN"][1]); print("  H1 H2 H3",H1.round(4),H2.round(4),H3.round(4))
    if name=="log":
        S0=s
        four=["V-scr","V-IN","R224-scr","R224-IN"]
        sp=np.sqrt(sum(((np.array([s[m][0] for m in C[c]])-cs[c][0])**2).sum() for c in four)/5); h=stats.t.ppf(.95,5)*sp*np.sqrt(1/3+1/2); print("  H1 90%",H1-h,H1+h,"sd",sp)
        for c in cs: print("  ",c,cs[c].round(3))
om={m:np.log(T(m,m,al)) for m in M}
s=S0
V=[m for c in("V-scr","V-scr+","V-IN","V-IN21k") for m in C[c]]; Rr=[m for c in("R224-scr","R224-IN","SWSL") for m in C[c]]
x=np.array([om[m] for m in V+Rr]); y=np.array([s[m][0] for m in V+Rr]); f=np.r_[np.ones(len(V)),np.zeros(len(Rr))]
b=np.polyfit(x,y,1); r=y-np.polyval(b,x); print("G slope",b[0],"resid diff",r[f==1].mean()-r[f==0].mean(),"raw",y[f==1].mean()-y[f==0].mean())
X=np.c_[np.ones_like(x),x,f]; be,ss,_,_=np.linalg.lstsq(X,y,rcond=None); res=y-X@be; s2=res@res/(len(y)-3); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X))); print("ANCOVA slope,family",be[1:],"se",se[1:],"t",be[2]/se[2],"p",2*stats.t.sf(abs(be[2]/se[2]),len(y)-3), "VIF",1/(1-np.corrcoef(x,f)[0,1]**2))
# arithmetic part: use log T-based similarity w/o own w:  sigma+omega/2
y2=y+x/2; b2=np.polyfit(x,y2,1); r2=y2-np.polyval(b2,x); print("sigma+omega/2 raw diff",y2[f==1].mean()-y2[f==0].mean(),"slope",b2[0],"resid",r2[f==1].mean()-r2[f==0].mean())
# simulation: known family effect of raw size but no omega effect -> what residual would result
y3=np.where(f==1,-.25,0.); b3=np.polyfit(x,y3,1); r3=y3-np.polyval(b3,x); print("pure family effect -0.25 => pooled residual",r3[f==1].mean()-r3[f==0].mean())
y4=np.where(f==1,-.25,0.); 
