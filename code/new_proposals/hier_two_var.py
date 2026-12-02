# Re-reading of the stored logs of the hierarchical model (archive code/hier/log_s1_*.txt, paths as arguments):
# is the spread ratio r a function of g alone, or does it also depend on N = s0 * 2^k,
# the number of leaf thresholds of a block that lie within the thermal width?  Nothing is rerun.
import sys, re, numpy as np
runs={}
for fn in sys.argv[1:]:
    s0=float(re.search(r'_(1e-\d)\.txt',fn).group(1)); L=[]
    for l in open(fn):
        m=re.match(r'k=\s*(\d+) th=\S+ njump=\s*\d+ u=\s*([\d.]+) f=\S+ \| g=(\S+) r=([\d.]+)\((\d+)%\) q=([\d.]+) rho=([\d.]+)',l)
        if m: L.append([int(m.group(1)),float(m.group(2)),float(m.group(3)),float(m.group(4)),float(m.group(5)),float(m.group(7))])
    runs[s0]=np.array(L)
print("s0 values:",sorted(runs))
print("\nspread ratio r and overlap rho at fixed g, interpolated in ln g along each run; k = level (log2 of block size); N = s0*2^k")
for g in (0.01,0.03,0.1,0.3,1.0,3.0):
    print(f"g = {g}")
    base=None
    for s0 in sorted(runs,reverse=True):
        A=runs[s0]; lg=np.log(A[:,2])
        if not (lg[0]<np.log(g)<lg[-1]): continue
        k=np.interp(np.log(g),lg,A[:,0]); r=np.interp(np.log(g),lg,A[:,3]); rho=np.interp(np.log(g),lg,A[:,5]); er=np.interp(np.log(g),lg,A[:,4])
        N=s0*2**k
        if base is None: base=(r,N)
        print(f"   s0={s0:7.0e}  k={k:5.1f}  N={N:9.2f}  r={r:.3f} (+-{er:.0f}%)  rho={rho:.4f}   r/r_first={r/base[0]:.2f}   (N/N_first)^-1/2={np.sqrt(base[1]/N):.2f}")
