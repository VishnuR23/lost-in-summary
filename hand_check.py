"""My own reading of 60 random marks (20 per type), made before looking at the judges' marks. k kept, w weakened, m missing."""
import json,sys; sys.argv=["analyze.py"]
from collections import Counter
X={e["id"]:e for e in json.load(open("data/excerpts.json"))}; R=[json.loads(l) for l in open("results/main.jsonl")]; S=[tuple(x) for x in json.load(open("results/hand_sample.json"))]
H=["k"]*60
for i in(3,42,53): H[i]="w"
for i in(20,29,48,54): H[i]="m"
def vote(v):
    c=Counter(v).most_common(); return "w" if len(c)>1 and c[0][1]==c[1][1] else c[0][0][0]
t=Counter()
for n,(k,j) in enumerate(S):
    r=R[k]; v=vote([r["marks"][g][j] for g in r["marks"]]); t["same"]+=v==H[n]; t["same kept/not"]+=(v=="k")==(H[n]=="k")
    if v!=H[n]: print(n,X[r["id"]]["items"][j]["type"],"me",H[n],"judges",v,r["marks"]["claude-haiku-5-5"][j],r["marks"]["gpt-6-luna"][j],r["marks"]["gpt-6.1-terra"][j])
print(dict(t),"of 60"); print([(n,R[S[n][0]]["cond"],R[S[n][0]]["model"]) for n in(16,26)])
