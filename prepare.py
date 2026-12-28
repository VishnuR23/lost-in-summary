"""Pick the labelled excerpts, trim quoted transcripts, and check that every anchor is really in its excerpt."""
import json,sys; sys.path.insert(0,"data"); from items import I
X={e["id"]:e for e in json.load(open("data/excerpts_all.json"))}; out=[]; n=0
for k,its in I.items():
    e=dict(X[k]); ps=e["text"].split("\n\n")
    ps=[p for p in ps if not p.startswith(("The task statement says only","Assistant (thinking)","As an example, the side information","> This evaluation","We share example reasoning","Representative example","Question: How many","Thoughts: Here's"))]
    e["text"]="\n\n".join(ps).split("```")[0].strip(); e["words"]=len(e["text"].split()); e["items"]=[]
    for j,(t,claim,a) in enumerate(its):
        pos=e["text"].find(a)
        if pos<0: print("MISSING ANCHOR",k,a)
        e["items"].append(dict(id=f"{k}.{j}",type=t,claim=claim,anchor=a,pos=round(pos/len(e["text"]),3))); n+=1
    out.append(e)
json.dump(out,open("data/excerpts.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out),"excerpts",n,"items",Counter(i["type"] for e in out for i in e["items"]),Counter(e["source"] for e in out),"words",min(e["words"] for e in out),max(e["words"] for e in out),sum(e["words"] for e in out)/len(out))
