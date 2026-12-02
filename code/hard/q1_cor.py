# q1_cor.py -- exhaustive checks, on a ring of 3 sites with heights 0..H, of consequences of the projection lemma
# that are new in hard_questions.md (Section Q1.3):
#  (a) B_q implies q <= state;  (b) {state = q} = A_q and B_q (by-product; the main test of this is the coordinator's);
#  (c) through any configuration r at rest ahead of a configuration u at rest: for d in basin(u), min(d,r) in basin(u), max(d,r) in basin(r),
#      and energies split subadditively;  (d) at a trigger, a lowest escaping saddle lies below the next state, site by site.
import sys, itertools, random
sys.path.insert(0, '/home/claude/work/hard')
from grid import *

def run(seed, N=3, H=4, Gam=1.0, c=0.3, mu=0.35, s=1.0, m2=0.05, nw=40, dw=0.25):
    rnd = random.Random(seed)
    X0 = [[rnd.gauss(mu, s) + m2 * (k + 0.5) for k in range(H)] for i in range(N)]
    bonds = ring_bonds(N); allq = list(itertools.product(range(H + 1), repeat=N))
    zero = tuple([0] * N); top = [H] * N
    res = dict(a=0, a_bad=0, b=0, b_bad=0, c=0, c_bad=0, d=0, d_bad=0, lat_bad=0)
    prev_state = None; prev_w = None
    for iw in range(nw):
        w = iw * dw
        X = [[X0[i][k] - m2 * w for k in range(H)] for i in range(N)]
        sysm = Sys(X, bonds, c / 2.0)
        rest = {q: at_rest(sysm, Gam, top, q) for q in allq}
        R = [q for q in allq if rest[q]]
        if not R: break
        state = tuple(min(q[i] for q in R) for i in range(N))
        if not rest[state]: res['lat_bad'] += 1
        # B_q for every q
        def Bq(q):
            for qp in itertools.product(*[range(q[i] + 1) for i in range(N)]):
                if qp != q and at_rest(sysm, Gam, list(q), qp): return False
            return True
        if iw % 8 == 0:
            for q in allq:
                b = Bq(q)
                if b:
                    res['a'] += 1
                    if any(q[i] > state[i] for i in range(N)): res['a_bad'] += 1
                res['b'] += 1
                if (rest[q] and b) != (q == state): res['b_bad'] += 1
            # (c) pairs u <= r, both at rest
            for u in R:
                bu = basin(sysm, Gam, top, u)
                for r in R:
                    if r == u or any(r[i] < u[i] for i in range(N)): continue
                    br = basin(sysm, Gam, top, r)
                    for d, e in bu.items():
                        lo = tuple(min(d[i], r[i]) for i in range(N)); hi = tuple(max(d[i], r[i]) for i in range(N))
                        res['c'] += 1
                        if lo not in bu or hi not in br or bu[lo] + br[hi] > e + 1e-9: res['c_bad'] += 1
        # (d) trigger between the previous well position and this one
        if prev_state is not None and state != prev_state:
            # shift the system to the previous state and search for the lowest escaping pass at the present w
            Xs = [[X[i][k] for k in range(prev_state[i], H)] for i in range(N)]
            # elastic linear terms of the base configuration: handled by building the system on absolute heights instead
            best = None
            # minimax over absolute configurations ahead of prev_state (small box: do it by brute force Dijkstra on the absolute system)
            import heapq
            E0 = sysm.E(prev_state); hp = [(0.0, 0.0, prev_state, prev_state)]; closed = set(); found = None
            bestk = {prev_state: 0.0}
            while hp:
                key, e, d, sad = heapq.heappop(hp)
                if d in closed: continue
                closed.add(d)
                if e < -1e-12: found = (key, sad, d); break
                for i in range(N):
                    for sgn in (1, -1):
                        k = d[i] + sgn
                        if k < prev_state[i] or k > H: continue
                        d2 = d[:i] + (k,) + d[i + 1:]
                        if d2 in closed: continue
                        e2 = sysm.E(d2) - E0
                        nk, sd2 = (e2, d2) if e2 > key else (key, sad)
                        if d2 not in bestk or nk < bestk[d2]:
                            bestk[d2] = nk; heapq.heappush(hp, (nk, e2, d2, sd2))
            if found is not None and found[0] <= Gam:
                res['d'] += 1
                if any(found[1][i] > state[i] for i in range(N)): res['d_bad'] += 1
        prev_state = state; prev_w = w
    return res

if __name__ == '__main__':
    tot = None
    for seed in range(12):
        r = run(seed)
        tot = r if tot is None else {k: tot[k] + r[k] for k in r}
    print("ring of 3, heights 0..4, 12 landscapes, 40 well positions each")
    print("meet of all configurations at rest not at rest:", tot['lat_bad'])
    print("(a) configurations with B_q: %d ; of these not behind the state: %d" % (tot['a'], tot['a_bad']))
    print("(b) configurations tested for {state=q} = A_q and B_q: %d ; failures: %d" % (tot['b'], tot['b_bad']))
    print("(c) triples (u at rest, r at rest ahead, d in basin of u): %d ; failures: %d" % (tot['c'], tot['c_bad']))
    print("(d) state changes with an escaping pass at or below Gamma: %d ; lowest saddle not below the next state: %d" % (tot['d'], tot['d_bad']))
