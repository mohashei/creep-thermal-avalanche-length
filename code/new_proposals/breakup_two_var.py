# Re-reading of the stored zero-temperature break-up table (archive code/cusp/ana0.out, path as argument).
# Question: at a fixed degree of break-up (fixed mean mass outside the largest piece), how do
#   cuts = number of stops with overshoot below delta      and
#   rho  = mass-weighted number of exp(-y/delta)-weighted stops BEFORE a unit of mass (the quantity of Theorem 3)
# depend on the extent of the avalanche?   Nothing is rerun.
import sys, re, numpy as np
blocks=[]; cur=None
for l in open(sys.argv[1]):
    m=re.match(r'extent\s+([\d.]+) \((\d+) avalanches, mean hops (\d+)\)',l)
    if m: cur=dict(l=float(m.group(1)),hops=float(m.group(3)),rows=[]); blocks.append(cur); continue
    m=re.match(r'\s+delta (\S+)\s+arg\s+(\S+)\s+cut (\S+)\s+outside (\S+)\s+rho (\S+)\s+cuts\s+(\S+)',l)
    if m and cur is not None: cur['rows'].append([float(x) for x in m.groups()])
    if l.strip().startswith('roughness exponent from avalanche mass'): cur=None
for b in blocks: b['rows']=np.array(b['rows'])
def at(b,col,target,what):
    r=b['rows']; y=r[:,col]
    for i in range(len(y)-1):
        if y[i]<target<=y[i+1]:
            t=(target-y[i])/(y[i+1]-y[i]); return np.exp(np.log(r[i,what])+t*(np.log(r[i+1,what])-np.log(r[i,what])))
    return np.nan
L=np.array([b['l'] for b in blocks])
print("extent:                    "+" ".join(f"{x:8.0f}" for x in L))
for name,col,targets in (("mass outside largest piece",3,(0.1,0.2,0.3,0.5)),("fraction cut",2,(0.1,0.25,0.5))):
    for tg in targets:
        d=np.array([at(b,col,tg,0) for b in blocks]); rho=np.array([at(b,col,tg,4) for b in blocks]); cuts=np.array([at(b,col,tg,5) for b in blocks])
        print(f"{name} = {tg}")
        print("   delta needed:           "+" ".join(f"{x:8.5f}" for x in d))
        print("   cuts (stops below delta):"+" ".join(f"{x:8.2f}" for x in cuts))
        print("   rho (before the mass):  "+" ".join(f"{x:8.2f}" for x in rho))
        ok=np.isfinite(d)&(L>40)
        if ok.sum()>2:
            pd=np.polyfit(np.log(L[ok]),np.log(d[ok]),1)[0]; pc=np.polyfit(np.log(L[ok]),np.log(cuts[ok]),1)[0]; pr=np.polyfit(np.log(L[ok]),np.log(rho[ok]),1)[0]
            big=np.isfinite(d)&(L>150); prb=np.polyfit(np.log(L[big]),np.log(rho[big]),1)[0] if big.sum()>2 else np.nan; pcb=np.polyfit(np.log(L[big]),np.log(cuts[big]),1)[0] if big.sum()>2 else np.nan
            print(f"   powers of the extent (extents > 40): delta {pd:+.2f}, cuts {pc:+.2f}, rho {pr:+.2f};   extents > 150: cuts {pcb:+.2f}, rho {prb:+.2f}")
