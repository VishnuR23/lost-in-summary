"""Cut excerpts out of the saved reports: drop tables, images, links and figure lines, keep whole paragraphs up to 560 words."""
import re,json
R=[("opus55",225815,233197,"Reward hacking"),("opus55",233197,236077,"Impossible tasks"),("opus55",236792,239660,"Internal deployment monitoring"),("opus55",239660,243133,"Spontaneous prompt injections"),("opus55",291096,294493,"Blind spots of the behavioral audit"),("opus55",294545,298798,"Instructions in pasted text"),("opus55",302527,305544,"Destructive actions"),("opus55",309452,310774,"Honesty under pressure"),("opus55",321766,327891,"Grader awareness"),("opus55",327891,329202,"Possible sandbagging"),("opus55",174606,178187,"Bias in question answering"),
("haiku55",84675,87843,"Political even-handedness"),("haiku55",113162,117365,"Key alignment findings"),("haiku55",117365,122287,"Review of the assessment"),("haiku55",166849,168908,"Self-preference as a judge"),("haiku55",168947,170691,"Factual hallucinations"),("haiku55",174535,177155,"Copied answers and hidden changes"),("haiku55",177627,181063,"Grader awareness"),("haiku55",100648,103201,"External prompt injection tests"),
("astra",31961,35726,"Health answers"),("astra",39467,40346,"Hallucinations"),("astra",42789,46729,"Obeying restrictions"),("astra",49941,51928,"Deceptive interactions"),("astra",51928,54290,"Realistic work environments"),("astra",54290,57638,"Agent-to-agent communication"),("astra",57638,66005,"Forecasting misaligned behavior"),("astra",66005,69582,"Metagaming"),("astra",73382,77152,"UK AISI alignment tests"),("astra",77152,78716,"Apollo Research tests"),("astra",99674,101211,"Monitorability takeaways"),("astra",119921,122991,"Awareness of monitoring"),("astra",285540,288120,"Boundaries across chained tasks"),
("gpt56",10934,17700,"Forecasting content changes"),("gpt56",18541,20866,"Accidental data loss and confirmations"),("gpt56",22860,25687,"Prompt injection"),("gpt56",34450,39588,"Forecasting misalignment in chat"),("gpt56",39588,46368,"Forecasting misalignment in internal use"),("gpt56",62277,67366,"Metagaming in evaluations"),("gpt56",69012,71102,"First-person fairness"),("gpt56",123941,125600,"METR tests"),("gpt56",125657,128034,"UK AISI alignment tests"),("gpt56",130786,132475,"Apollo Research tests"),
("gemini3",29522,35896,"Harmful manipulation"),("gemini3",36603,41132,"ML R&D"),("gemini3",41132,48095,"Misalignment"),("gemini3",48095,50822,"Chain-of-thought legibility"),("gemini3",59951,62889,"Evaluation awareness and sandbagging"),("gemini3",62889,64328,"Evaluation awareness in training")]
def clean(t):
    t=re.sub(r"!\[[^\]]*\]\([^)]*\)","",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); out=[]
    for p in re.split(r"\n\s*\n",t):
        p=" ".join(l.strip() for l in p.splitlines() if l.strip() and not l.lstrip().startswith("|"))
        if re.match(r"^(#+|\**\\?\[?(Figure|Table|Transcript)\b)",p) or len(p.split())<8: continue
        out.append(re.sub(r"\s+"," ",p.replace("\\","").replace("**","")))
    return out
E_=[]
for i,(s,a,b,title) in enumerate(R):
    n=0; keep=[]
    for p in clean(open(f"sources/{s}.md").read()[a:b]):
        w=len(p.split())
        if n+w>560 and n>=150: break
        keep.append(p); n+=w
    E_.append(dict(id=f"x{i:02d}",source=s,title=title,words=n,text="\n\n".join(keep)))
json.dump(E_,open("data/excerpts_all.json","w"),ensure_ascii=False,indent=1)
if __name__=="__main__": print([(e["id"],e["source"],e["words"]) for e in E_], sum(e["words"] for e in E_))
