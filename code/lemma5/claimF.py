# claimF.py -- exact enumeration: does a search that also allows backward hops (staying ahead of the start node)
# ever find lower ground when the forward-only search finds none?   (Claim F of the note: it does not.)
import sys
sys.path.insert(0, '/home/claude/work/lemma5')
from cusp_exact import *

def explore_undirected(S, cap, maxnodes=200000):
    """minimax search from node 0 over nodes >= 0, forward AND backward hops, passes <= cap. returns lowest negative node or None."""
    R = S.R; N = R.N; h0 = tuple([0]*N)
    best = {h0: 0.0}; done = {}; heap = [(0.0, h0)]
    while heap:
        bt, h = heapq.heappop(heap)
        if h in done: continue
        e = S.relE(h); done[h] = (bt, e)
        if e < -TOL: return h, bt
        if len(done) > maxnodes: raise RuntimeError("too large")
        x = S.margins(h)
        for j in range(N):
            # forward hop of j
            nb = max(bt, e + fpass(R, x[j], S.width(j, h[j])))
            if nb <= cap + TOL:
                g = list(h); g[j] += 1; g = tuple(g)
                if g not in done and nb < best.get(g, np.inf) - 1e-15: best[g] = nb; heapq.heappush(heap, (nb, g))
            # backward hop of j (stay ahead of the start): the pair pass of (g, h) with g = h - e_j, seen from g
            if h[j] > 0:
                g = list(h); g[j] -= 1; g = tuple(g)
                if g in done: continue
                eg = S.relE(g); xg = S.margins(g)[j]
                nb = max(bt, eg + fpass(R, xg, S.width(j, g[j])))
                if nb <= cap + TOL and nb < best.get(g, np.inf) - 1e-15: best[g] = nb; heapq.heappush(heap, (nb, g))
    return None

if __name__ == "__main__":
    nseed = int(sys.argv[1]); agree = disagree = 0; rest_cases = 0; near = 0
    for seed in range(nseed):
        for (N, c, m2, lam, ratio) in ((4, 0.5, 0.2, 0.5, 2.0), (5, 0.15, 0.1, 0.5, 3.5), (5, 2.0, 0.1, 0.3, 3.0), (4, 1.0, 0.3, 0.2, 3.9)):
            R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed)
            # (i) random configurations (valid: positions below the first cusp)
            W = [[R.fresh() for l in range(4)] for j in range(N)]
            d = np.array([R.rng.uniform(-0.5, 0.5)*W[j][0] - R.rng.uniform(0, 0.5) for j in range(N)])
            S = Sys(R, d, W)
            f = explore(S, R.U)["neg"] is None; u = explore_undirected(S, R.U) is None
            agree += (f == u); disagree += (f != u); rest_cases += f
            # (ii) states at rest taken just before a trigger of the forward-only rule (where an extra escape would show)
            h, S1 = relax(S.copy()); lo, hi = next_trigger(S1); Sb = push_well(S1, lo*(1-1e-7))
            f = explore(Sb, R.U)["neg"] is None; u = explore_undirected(Sb, R.U) is None
            agree += (f == u); disagree += (f != u); rest_cases += f; near += 1
            if f != u: print("DISAGREE", seed, N, c, ratio)
    print("forward-only against undirected search: agree in %d cases, disagree in %d; %d of the cases were at rest (forward-only), %d taken just before a trigger" % (agree, disagree, rest_cases, near))
