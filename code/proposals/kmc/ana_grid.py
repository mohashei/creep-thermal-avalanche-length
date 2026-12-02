# Force f(m,v) on the grid of scales and well speeds; friction between neighbouring speeds; collapse test.
import numpy as np, sys
rows=[]
for fn in sys.argv[1:]:
    for l in open(fn):
        h=l.split()
        if len(h)<20 or h[0]!="N": continue
        d={h[i]:h[i+1] for i in (0,2,4,6,8,10)}; Y=np.array([float(x) for x in h[13:17]]); rest={h[i]:float(h[i+1]) for i in range(17,len(h),2)}
        m2=float(d["m2"]); th=rest["th"]; v=float(d["rdot"])/th
        f=m2*(1-th)*(-Y)      # force per block
        rows.append(dict(N=int(d["N"]),m2=m2,T=float(d["T"]),rdot=float(d["rdot"]),v=v,f=f.mean(),fse=f.std(ddof=1)/2,fb=f,L=np.sqrt(2/m2),
                         waste=(rest["events"]-(rest["forward"]-rest["backward"]))/max(rest["forward"]-rest["backward"],1),ev=rest["events"],G0=rest["G0"]))
# de-duplicate (same T,m2,rdot)
seen={}; 
for r in rows: seen[(r["T"],r["m2"],round(np.log(r["rdot"]),6))]=r
rows=list(seen.values())
for T in sorted({r["T"] for r in rows}):
    R=[r for r in rows if r["T"]==T]
    Ls=sorted({r["L"] for r in R}); vs=sorted({round(np.log10(r["v"]),3) for r in R})
    print(f"\n=== T = {T} : force f(L_m, v)   (rows: well speed v; columns: L_m) ===")
    print("   v      "+"".join(f"  L={L:6.1f}       " for L in Ls))
    tab={}
    for lv in vs:
        line=f"{10**lv:9.3e}"
        for L in Ls:
            m=[r for r in R if r["L"]==L and abs(np.log10(r["v"])-lv)<2e-3]
            if m: line+=f"  {m[0]['f']:.4f}+-{m[0]['fse']:.4f}"; tab[(lv,L)]=m[0]
            else: line+="        --       "
        print(line)
    print(f"--- friction F = df/dln v between neighbouring speeds at fixed L_m (block s.e.), listed at the geometric-mean speed and mean force ---")
    for L in Ls:
        rr=sorted([r for r in R if r["L"]==L],key=lambda r:r["v"])
        out=[]
        for a,b in zip(rr[:-1],rr[1:]):
            Fb=(b["fb"]-a["fb"])/np.log(b["v"]/a["v"]); out.append(f"v={np.sqrt(a['v']*b['v']):.2e} f={(a['f']+b['f'])/2:.4f} F={Fb.mean():.5f}+-{Fb.std(ddof=1)/2:.5f} T/F={T/Fb.mean():.2f}")
        print(f"L_m={L:6.1f}: "+" | ".join(out))
    print("--- spread of f across scales at fixed v:  (max-min over L_m>=20), and f(L)-f(L=82) ---")
    for lv in vs:
        ff={L:tab[(lv,L)]["f"] for L in Ls if (lv,L) in tab}
        big=[ff[L] for L in ff if L>=19]
        ref=ff.get(min(ff,key=lambda L:abs(L-82)))
        print(f"{10**lv:9.3e}  "+"  ".join(f"L={L:.0f}:{ff[L]-ref:+.4f}" for L in sorted(ff))+(f"   spread(L>=20)={max(big)-min(big):.4f}" if len(big)>1 else ""))
