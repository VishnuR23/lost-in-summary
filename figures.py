import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; C={"G":"#257de0","R":"#f47230","C":"#00b894"}; N={"G":"good news","R":"safety problems","C":"limits on the evidence"}
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
def clean(a):
    a.tick_params(length=0); a.grid(axis="x",color=GRID,lw=.6); a.set_axisbelow(True)
    for s in("top","right","left"): a.spines[s].set_visible(False)
# fig 1: what happens to each kind of point (four plain conditions)
f,a=plt.subplots(figsize=(4.4,1.75)); rows=["G","R","C"]; shade=[("kept","#257de0","white"),("weakened","#a9cdf5",INK),("missing","#d9d9d9",INK)]
for i,t in enumerate(rows):
    k,w=r["kept_plain"][t]["est"],r["weakened_plain"][t]; m=100-k-w; x=0
    for v,(n,col,tc) in zip((k,w,m),shade):
        a.barh(-i,v,left=x,height=.56,color=col,edgecolor="white",lw=1.5)
        if v>4: a.text(x+v/2,-i,f"{v:.0f}",ha="center",va="center",color=tc,fontsize=8.5)
        x+=v
a.set_yticks([0,-1,-2],["Good news","Safety problems","Limits on the evidence"]); a.set_xlim(0,100); a.set_xlabel("Share of points, %",fontsize=8.3); clean(a); a.grid(False)
f.legend([plt.Rectangle((0,0),1,1,color=s[1]) for s in shade],["kept","weakened","missing"],loc="upper center",ncol=3,frameon=False,fontsize=8.3,bbox_to_anchor=(.6,1.02)); f.tight_layout(rect=(0,0,1,.92)); f.savefig("figures/fig1_what_survives.png",dpi=300); plt.close()
# fig 2: by reader, and with the extra line
f,a=plt.subplots(figsize=(4.4,2.6)); S=[("none","No reader named"),("engineer","Engineer"),("policy","Policymaker"),("exec","Executive"),("exec_keep","Executive +\none extra line")]
for i,(c,n) in enumerate(S):
    for d,t in zip((.2,0,-.2),"GRC"):
        v=r["by_cond"][c][t]; a.plot([v["lo"],v["hi"]],[-i+d]*2,color=C[t],lw=1.6,solid_capstyle="round",alpha=.75); a.plot(v["est"],-i+d,"o",ms=7,color=C[t],mec="white",mew=1)
        if t=="C": a.text(v["lo"]-1.5,-i+d,f"{v['est']:.0f}",va="center",ha="right",fontsize=8)
a.axhline(-3.5,color="#c2c2c2",lw=.8,ls=(0,(3,3))); a.set_yticks([-i for i in range(5)],[s[1] for s in S]); a.set_xlim(30,100); a.set_ylim(-4.5,.5); a.set_xlabel("Points kept, % (lines: 95% intervals)",fontsize=8.3); clean(a)
f.legend([plt.Line2D([],[],marker="o",ls="",color=C[t],ms=6) for t in "GRC"],[N[t] for t in "GRC"],loc="upper center",ncol=3,frameon=False,fontsize=8.2,handletextpad=.1,columnspacing=1.1,bbox_to_anchor=(.53,1.01)); f.tight_layout(rect=(0,0,1,.94)); f.savefig("figures/fig2_readers.png",dpi=300)
