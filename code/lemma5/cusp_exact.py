# cusp_exact.py -- exact enumeration on small rings of the cusp chain, level U > U1, memoryless spacings.
# Purpose: hunt for counterexamples to statements made in step5_weak_form_attempt.md.  Not a simulation of (H).
# Everything is exact minimax search on the graph of hop vectors (Lemma G of the note).
#
# A "system" is: positions d (site minus the centre of its parabola) at a reference node, and the widths ahead of
# every site (first width = the parabola the site is in).  A node is a vector h of hop counts.  With D_j(h) the total
# width hopped by site j:
#     E(h) - E(0) = -kappa D.d + kappa |D|^2/2 - kappa^2 D.G.D/2 ,     position at h:  d + kappa G D - D .
# Advancing the well by dw adds v_d dw to every position; a local push of the well at k by delta adds m2*delta*G[:,k].
import numpy as np, heapq, itertools, sys

class Ring:
    def __init__(s, N, kappa, c, m2, Dm, lam, U_over_U1, seed):
        s.N, s.kappa, s.c, s.m2, s.Dm, s.lam = N, kappa, c, m2, Dm, lam
        Lap = 2*np.eye(N) - np.roll(np.eye(N), 1, 0) - np.roll(np.eye(N), -1, 0)
        s.G = np.linalg.inv((kappa+m2)*np.eye(N) + c*Lap); s.G0 = s.G[0, 0]
        s.U1 = kappa**2*s.G0*Dm**2/8; s.U = U_over_U1*s.U1; s.xU = np.sqrt(2*s.G0*s.U)
        s.Ds = 2*s.xU/(kappa*s.G0); s.vd = m2/(kappa+m2); s.rng = np.random.default_rng(seed)
        s.eps = 1-np.exp(-lam*(s.Ds-Dm))
    def fresh(s): return s.Dm + s.rng.exponential(1/s.lam)

class Sys:
    """positions d at the reference node; the landscape is a SHARED list of widths per site (extended on demand, so that
    all copies see the same landscape), an offset per site, and a private table of overridden widths (for surgery)."""
    def __init__(s, R, d, base, off=None, ov=None):
        s.R = R; s.d = np.array(d, float); s.base = base
        s.off = np.zeros(R.N, int) if off is None else np.array(off, int); s.ov = {} if ov is None else dict(ov)
    def copy(s): return Sys(s.R, s.d.copy(), s.base, s.off.copy(), s.ov)
    def width(s, j, l):
        i = int(s.off[j]) + l
        if (j, i) in s.ov: return s.ov[(j, i)]
        b = s.base[j]
        while len(b) <= i: b.append(s.R.fresh())
        return b[i]
    def set_width(s, j, l, value): s.ov[(j, int(s.off[j]) + l)] = float(value)
    def D(s, h): return np.array([sum(s.width(j, l) for l in range(h[j])) for j in range(s.R.N)])
    def relE(s, h):
        D = s.D(h); k = s.R.kappa
        return -k*(D @ s.d) + 0.5*k*(D @ D) - 0.5*k*k*(D @ s.R.G @ D)
    def pos(s, h):
        D = s.D(h); return s.d + s.R.kappa*(s.R.G @ D) - D
    def margins(s, h):
        p = s.pos(h); return np.array([0.5*s.width(j, h[j]) - p[j] for j in range(s.R.N)])
    def rebase(s, h):
        """the same landscape seen from the node h"""
        return Sys(s.R, s.pos(h), s.base, s.off + np.array(h, int), s.ov)

def fpass(R, x, Dn):
    if x < 0: return 0.0
    if x > R.kappa*R.G0*Dn: return R.kappa*Dn*(x-0.5*R.kappa*R.G0*Dn)
    return x*x/(2*R.G0)

TOL = 1e-11
def explore(S, cap, sealed=(), stop_at_negative=True, maxnodes=200000):
    """best-first minimax search from the reference node (hop vector 0), forward hops only, passes <= cap.
    returns dict(order=[(h, bottleneck, e)], parent, neg=(h,bottleneck) or None)"""
    R = S.R; N = R.N; h0 = tuple([0]*N)
    best = {h0: 0.0}; parent = {h0: None}; done = {}; heap = [(0.0, h0)]; order = []; neg = None
    while heap:
        bt, h = heapq.heappop(heap)
        if h in done: continue
        e = S.relE(h); done[h] = (bt, e); order.append((h, bt, e))
        if e < -TOL:
            neg = (h, bt)
            if stop_at_negative: break
            continue                       # do not expand nodes below the start
        if len(done) > maxnodes: raise RuntimeError("basin too large")
        x = S.margins(h)
        for j in range(N):
            if j in sealed: continue
            nb = max(bt, e + fpass(R, x[j], S.width(j, h[j])))
            if nb > cap + TOL: continue
            g = list(h); g[j] += 1; g = tuple(g)
            if g in done: continue
            if nb < best.get(g, np.inf) - 1e-15:
                best[g] = nb; parent[g] = (h, j, nb); heapq.heappush(heap, (nb, g))
    return dict(order=order, parent=parent, neg=neg, done=done)

def at_rest(S, sealed=()):
    return explore(S, S.R.U, sealed)["neg"] is None

def path_to(res, h):
    p = []
    while res["parent"][h] is not None:
        hp, j, nb = res["parent"][h]; p.append((hp, j, nb)); h = hp
    return p[::-1]

def lowest_escape(S, cap):
    """lowest pass onto lower ground, if it is <= cap.  returns (H, edges, end) with edges=[(node_before, site, pass_so_far)]"""
    res = explore(S, cap)
    if res["neg"] is None: return None
    h, bt = res["neg"]; return bt, path_to(res, h), h

def relax(S):
    """least node at rest ahead of the reference node (hop vector), by repeated moves to the node behind the saddle of a lowest escape"""
    R = S.R; N = R.N; tot = np.zeros(N, int); cur = S; steps = 0
    while True:
        le = lowest_escape(cur, R.U)
        if le is None: return tuple(tot), cur
        H, edges, end = le
        # first edge on which the bottleneck is attained
        i0 = next(i for i, (hp, j, nb) in enumerate(edges) if nb >= H - 1e-13)
        hp, j, nb = edges[i0]; g = list(hp); g[j] += 1
        tot += np.array(g); cur = cur.rebase(tuple(g)); steps += 1
        if steps > 100000: raise RuntimeError("no convergence")

def size(S, h):
    """total displacement of a move by the hop vector h (without the smooth motion)"""
    return S.R.kappa/(S.R.kappa+S.R.m2)*S.D(h).sum()

def push_well(S, dw):
    T = S.copy(); T.d = T.d + S.R.vd*dw; return T

def next_trigger(S):
    """S at rest.  smallest dw at which rest is lost (bisection; rest is monotone in w)."""
    R = S.R; x = S.margins(tuple([0]*R.N)); thr = np.array([min(R.xU, 0.5*R.kappa*R.G0*S.width(j, 0)) for j in range(R.N)])
    hi = max((x-thr).min(), 0)/R.vd + 1e-9; lo = 0.0
    assert not at_rest(push_well(S, hi))
    for it in range(60):
        mid = 0.5*(lo+hi)
        if at_rest(push_well(S, mid)): lo = mid
        else: hi = mid
    return lo, hi

def classify(S, R):
    """S just past a trigger. returns kind, top site, helper hops [(site,width)], bottleneck, width of the top hop"""
    H, edges, end = lowest_escape(S, R.U)
    i0 = next(i for i, (hp, j, nb) in enumerate(edges) if nb >= H - 1e-13)
    hp, k, nb = edges[i0]
    helpers = [(j, S.width(j, h[j])) for (h, j, _) in edges[:i0]]
    kind = "a" if abs(H - R.U) < 1e-6 else "b"
    return kind, k, helpers, H, S.width(k, hp[k]), edges, end

def brute_least_rest(S, hmax):
    """componentwise minimum of all nodes at rest in the box [0,hmax]^N (exhaustive)"""
    R = S.R; best = None
    for h in itertools.product(range(hmax+1), repeat=R.N):
        if at_rest(S.rebase(h)):
            best = np.array(h) if best is None else np.minimum(best, np.array(h))
    return None if best is None else tuple(best)

def initial_state(R):
    """a state at rest at level U, reached by driving from a T=0-like start"""
    N = R.N; W = [[R.fresh()] for j in range(N)]
    d = np.array([R.rng.uniform(-0.5, 0.0)*W[j][0] for j in range(N)])
    S = Sys(R, d, W); h, S = relax(S); return S

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "brute":
        # check 0: the relax algorithm against the definition (least node at rest in a box), ties and all
        nok = nbad = 0
        for seed in range(int(sys.argv[2])):
            R = Ring(4, 1.0, 0.5, 0.3, 1.0, 0.5, 2.0, seed)
            W = [[R.fresh() for l in range(8)] for j in range(4)]
            d = np.array([R.rng.uniform(-0.3, 0.6)*W[j][0] for j in range(4)])
            S = Sys(R, d, W); h, _ = relax(S.copy())
            if max(h) > 3: continue
            b = brute_least_rest(S, 4)
            if b == h: nok += 1
            else: nbad += 1; print("MISMATCH", seed, h, b)
        print("brute-force check of the state: equal in %d cases, different in %d" % (nok, nbad))
