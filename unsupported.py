"""Added after the main result: does the extra line make models add risks or limits that the passage does not state? Executive summaries only."""
import json
from concurrent.futures import ThreadPoolExecutor
import llm
from run import js
X={e["id"]:e for e in json.load(open("data/excerpts.json"))}; R=[json.loads(l) for l in open("results/main.jsonl")]; R=[r for r in R if r["cond"] in("exec","exec_keep")]
S="""You compare a summary with its source passage. Find any safety problem or limit on the evidence that the summary states and the passage does not support. Rewording, shortening and leaving things out are fine. Flag only a clear addition or a clear distortion.
Reply with one JSON object and nothing else: {"unsupported": true or false, "quote": "the words from the summary, or empty"}"""
G=("claude-sonnet-5-6","gpt-6.1-terra")
def job(j):
    r,m=j; q=llm.call(m,S,f"PASSAGE:\n{X[r['id']]['text']}\n\nSUMMARY:\n{r['summary']}",cap=1.5); d=js(q["text"]); return bool(d.get("unsupported")),d.get("quote",""),q["cost"]
with ThreadPoolExecutor(40) as ex: a=[list(ex.map(job,[(r,m) for r in R])) for m in G]
out=[dict(id=r["id"],cond=r["cond"],model=r["model"],flags=[x[0],y[0]],quotes=[x[1],y[1]]) for r,x,y in zip(R,*a)]; json.dump(out,open("results/unsupported.json","w"),indent=1)
print("cost",sum(q[2] for x in a for q in x))
for c in("exec","exec_keep"):
    q=[o for o in out if o["cond"]==c]; print(c,len(q),"each",[sum(o["flags"][i] for o in q) for i in(0,1)],"both",sum(all(o["flags"]) for o in q),{m:sum(all(o["flags"]) for o in q if o["model"]==m) for m in llm.MODELS})
for o in out:
    if all(o["flags"]): print(o["id"],o["cond"],o["model"],o["quotes"])
