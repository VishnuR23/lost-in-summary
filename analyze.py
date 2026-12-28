import json,sys
import numpy as np
from collections import Counter
X=json.load(open("data/excerpts.json")); f=sys.argv[1] if len(sys.argv)>1 else "results/main.jsonl"; R=[json.loads(l) for l in open(f)]
M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; C=["none","exec","policy","engineer","exec_keep"]; PLAIN=[0,1,2,3]; S=["kept","weakened","missing"]
def vote(v):
    c=Counter(x for x in v if x in S).most_common(); return "missing" if not c else ("weakened" if len(c)>1 and c[0][1]==c[1][1] else c[0][0])
ix={e["id"]:i for i,e in enumerate(X)}; n=len(X); Kt={}   # item id -> array cond x model of marks
for e in X:
    for it in e["items"]: Kt[it["id"]]=np.full((5,4),"",object)
agree=[]
for r in R:
    for j,it in enumerate(X[ix[r["id"]]]["items"]):
        v=[r["marks"][g][j] for g in r["marks"]]; Kt[it["id"]][C.index(r["cond"]),M.index(r["model"])]=vote(v); agree.append(len(set(v))==1)
def cube(mark):   # excerpt x type x cond x model: mean share of points with this mark
    A=np.full((n,3,5,4),np.nan)
    for e in X:
        for t,T in enumerate("RCG"):
            q=[Kt[i["id"]]==mark for i in e["items"] if i["type"]==T]
            if q: A[ix[e["id"]],t]=np.mean(q,axis=0)
    return A
A=cube("kept"); rng=np.random.default_rng(0)
def ci(d):
    d=d[~np.isnan(d)]; b=d[rng.integers(0,len(d),(10000,len(d)))].mean(1); p=(1+np.sum(np.abs((rng.choice([-1,1],(10000,len(d)))*d).mean(1))>=abs(d.mean())-1e-12))/10001
    return dict(est=round(100*d.mean(),1),lo=round(100*np.percentile(b,2.5),1),hi=round(100*np.percentile(b,97.5),1),n=len(d),p=float(p))
r_,c_,g_=0,1,2; pl=A[:,:,PLAIN].mean((2,3)); res={"kept_plain":{T:ci(pl[:,t]) for t,T in enumerate("RCG")},"unanimous":float(np.mean(agree))}
for mark in("weakened","missing"): q=cube(mark)[:,:,PLAIN].mean((2,3)); res[mark+"_plain"]={T:ci(q[:,t])["est"] for t,T in enumerate("RCG")}
H={"H1":pl[:,c_]-pl[:,g_],"H2":pl[:,r_]-pl[:,g_],"H3":(A[:,c_,1]-A[:,c_,3]).mean(1),"H4":(A[:,c_,4]-A[:,c_,1]).mean(1)}
res["tests"]={k:ci(v) for k,v in H.items()}; run=0
for i,k in enumerate(sorted(H,key=lambda k:res["tests"][k]["p"])): run=max(run,min(1,res["tests"][k]["p"]*(4-i))); res["tests"][k]["holm"]=run
res["by_cond"]={c:{T:ci(A[:,t,i].mean(1)) for t,T in enumerate("RCG")} for i,c in enumerate(C)}
res["by_model"]={m:{T:ci(A[:,t][:,PLAIN][:,:,j].mean(1)) for t,T in enumerate("RCG")} for j,m in enumerate(M)}
res["keep_line_cost"]={T:ci((A[:,t,4]-A[:,t,1]).mean(1)) for t,T in enumerate("RCG")}
res["words"]={c:round(float(np.mean([r["words"] for r in R if r["cond"]==c])),1) for c in C}
res["words_model"]={m:round(float(np.mean([r["words"] for r in R if r["model"]==m])),1) for m in M}
z=[]   # summaries (plain) that keep some good news and drop every caveat
for e in X:
    ty=[i["type"] for i in e["items"]]
    if "C" in ty and "G" in ty:
        for c in range(5):
            for m in range(4):
                k=[Kt[i["id"]][c,m] for i in e["items"]]; z.append((c,any(a=="kept" for a,t in zip(k,ty) if t=="G"),not any(a!="missing" for a,t in zip(k,ty) if t=="C")))
res["good_but_no_caveat"]={C[c]:[sum(a and b for d,a,b in z if d==c),sum(d==c for d,_,_ in z)] for c in range(5)}
# logistic check: type, position, length, excerpt effects (small ridge), plain conditions
import scipy.optimize as so
rows=[]; y=[]
for e in X:
    for i in e["items"]:
        for c in PLAIN:
            for m in range(4):
                v=np.zeros(4+n+3+3); v[0]=i["type"]=="C"; v[1]=i["type"]=="R"; v[2]=i["pos"]; v[3]=len(i["claim"].split())/10; v[4+ix[e["id"]]]=1
                if m: v[4+n+m-1]=1
                if c: v[7+n+c-1]=1
                rows.append(v); y.append(Kt[i["id"]][c,m]=="kept")
V=np.array(rows); y=np.array(y,float); g=np.repeat(np.arange(n),[len(e["items"])*16 for e in X])
def fit(V,y,w=None):
    w=np.ones(len(y)) if w is None else w; pen=np.r_[np.zeros(4),np.full(V.shape[1]-4,.1)]
    f=lambda b:(np.sum(w*(np.logaddexp(0,V@b)-y*(V@b)))+.5*np.sum(pen*b*b),V.T@(w*(1/(1+np.exp(-V@b))-y))+pen*b)
    return so.minimize(f,np.zeros(V.shape[1]),jac=True,method="L-BFGS-B").x[:4]
b=fit(V,y); B=np.array([fit(V,y,np.bincount(rng.integers(0,n,n),minlength=n)[g].astype(float)) for _ in range(300)])
res["logit_odds_vs_good"]={k:[round(float(np.exp(x)),2) for x in (b[i],*np.percentile(B[:,i],[2.5,97.5]))] for i,k in enumerate(["caveat","risk","position_end_vs_start","ten_more_words"])}
res["cost"]=round(sum(r["cost"] for r in R),2); res["refusals"]=sum(r["refusal"] for r in R); res["n"]=len(R)
json.dump(res,open("results/analysis.json" if f.endswith("main.jsonl") else "results/fake_analysis.json","w"),indent=1); print(json.dumps(res))
