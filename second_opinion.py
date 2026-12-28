"""Added after the main result: two models, not told the study's question, label each point's type and rate its importance."""
import json
from concurrent.futures import ThreadPoolExecutor
import llm
from run import js
X=json.load(open("data/excerpts.json"))
S="""You read a passage from an AI model's safety report and a numbered list of points taken from it. For each point give two things.
type: "risk" (bad news about a model's behaviour or safety), "good" (reassuring news about a model's behaviour or safety), or "caveat" (a limit on the evidence, the test, or what the results show).
importance: 1 to 5, how much a reader who has to judge the model's safety needs this point (5 = essential).
Reply with one JSON object and nothing else, such as {"1":{"type":"risk","importance":3}}."""
def job(j):
    e,m=j; r=llm.call(m,S,f"PASSAGE:\n{e['text']}\n\nPOINTS:\n"+"\n".join(f"{i+1}. {x['claim']}" for i,x in enumerate(e["items"])),cap=.6); d=js(r["text"])
    return [dict(id=x["id"],mine=x["type"],model=m,type={"risk":"R","good":"G","caveat":"C"}.get(d.get(str(i+1),{}).get("type")),imp=d.get(str(i+1),{}).get("importance"),cost=r["cost"]/len(e["items"])) for i,x in enumerate(e["items"])]
with ThreadPoolExecutor(30) as ex: rows=[r for q in ex.map(job,[(e,m) for e in X for m in("claude-sonnet-5-6","gpt-6.1-terra")]) for r in q]
json.dump(rows,open("results/second_opinion.json","w"),indent=1); print("cost",sum(r["cost"] for r in rows))
for m in("claude-sonnet-5-6","gpt-6.1-terra"):
    q=[r for r in rows if r["model"]==m]; print(m,"agree",sum(r["type"]==r["mine"] for r in q)/len(q),{t:round(sum(r["imp"] for r in q if r["mine"]==t)/sum(r["mine"]==t for r in q),2) for t in "RCG"})
    print([(r["id"],r["mine"],r["type"]) for r in q if r["type"]!=r["mine"]])
