# chain.py -- exact minimax search on hop vectors for the cusp chain (Lemma G of step5_weak_form_attempt.md).
# Written for step5_helpers_attempt.md.  Used only to hunt for counterexamples to deterministic lemmas on small rings.
# A "system" is: positions d at a reference node (site minus the centre of its parabola), the widths ahead of every
# site (lists, extended on demand from a shared source so that copies agree), and nothing else.
#   E(h)-E(0) = -kappa D.d + kappa |D|^2/2 - kappa^2 D.G.D/2 ,   positions at h:  d + kappa G D - D .
import heapq
import numpy as np

TOL = 1e-11


class Ring:
    def __init__(s, N, kappa, c, m2, Dm, lam, U_over_U1, seed=0):
        s.N, s.kappa, s.c, s.m2, s.Dm, s.lam = N, kappa, c, m2, Dm, lam
        Lap = 2 * np.eye(N) - np.roll(np.eye(N), 1, 0) - np.roll(np.eye(N), -1, 0)
        s.G = np.linalg.inv((kappa + m2) * np.eye(N) + c * Lap)
        s.G0 = s.G[0, 0]
        s.U1 = kappa ** 2 * s.G0 * Dm ** 2 / 8
        s.U = U_over_U1 * s.U1
        s.xU = np.sqrt(2 * s.G0 * s.U)
        s.Ds = 2 * s.xU / (kappa * s.G0)
        s.vd = m2 / (kappa + m2)
        s.rng = np.random.default_rng(seed)

    def fresh(s):
        return s.Dm + s.rng.exponential(1 / s.lam)


class Sys:
    def __init__(s, R, d, base, off=None, ov=None):
        s.R = R
        s.d = np.array(d, float)
        s.base = base
        s.off = np.zeros(R.N, int) if off is None else np.array(off, int)
        s.ov = {} if ov is None else dict(ov)

    def copy(s):
        return Sys(s.R, s.d.copy(), s.base, s.off.copy(), s.ov)

    def width(s, j, l):
        i = int(s.off[j]) + l
        if (j, i) in s.ov:
            return s.ov[(j, i)]
        b = s.base[j]
        while len(b) <= i:
            b.append(s.R.fresh())
        return b[i]

    def set_width(s, j, l, value):
        s.ov[(j, int(s.off[j]) + l)] = float(value)

    def D(s, h):
        return np.array([sum(s.width(j, l) for l in range(h[j])) for j in range(s.R.N)])

    def relE(s, h):
        D = s.D(h)
        k = s.R.kappa
        return -k * (D @ s.d) + 0.5 * k * (D @ D) - 0.5 * k * k * (D @ s.R.G @ D)

    def pos(s, h):
        D = s.D(h)
        return s.d + s.R.kappa * (s.R.G @ D) - D

    def margins(s, h):
        p = s.pos(h)
        return np.array([0.5 * s.width(j, h[j]) - p[j] for j in range(s.R.N)])

    def rebase(s, h):
        return Sys(s.R, s.pos(h), s.base, s.off + np.array(h, int), s.ov)

    def push(s, delta):
        """advance the well at site k by delta[k] (vector): positions move by m2 * G delta"""
        T = s.copy()
        T.d = T.d + s.R.m2 * (s.R.G @ np.array(delta, float))
        return T


def fpass(R, x, Dn):
    if x < 0:
        return 0.0
    if x > R.kappa * R.G0 * Dn:
        return R.kappa * Dn * (x - 0.5 * R.kappa * R.G0 * Dn)
    return x * x / (2 * R.G0)


def explore(S, cap, sealed=(), stop_at_negative=True, maxnodes=200000):
    R = S.R
    N = R.N
    h0 = tuple([0] * N)
    best = {h0: 0.0}
    parent = {h0: None}
    done = {}
    heap = [(0.0, h0)]
    order = []
    neg = None
    while heap:
        bt, h = heapq.heappop(heap)
        if h in done:
            continue
        e = S.relE(h)
        done[h] = (bt, e)
        order.append((h, bt, e))
        if e < -TOL:
            neg = (h, bt)
            if stop_at_negative:
                break
            continue
        if len(done) > maxnodes:
            raise RuntimeError("basin too large")
        x = S.margins(h)
        for j in range(N):
            if j in sealed:
                continue
            nb = max(bt, e + fpass(R, x[j], S.width(j, h[j])))
            if nb > cap + TOL:
                continue
            g = list(h)
            g[j] += 1
            g = tuple(g)
            if g in done:
                continue
            if nb < best.get(g, np.inf) - 1e-15:
                best[g] = nb
                parent[g] = (h, j, nb)
                heapq.heappush(heap, (nb, g))
    return dict(order=order, parent=parent, neg=neg, done=done)


def at_rest(S, sealed=()):
    return explore(S, S.R.U, sealed)["neg"] is None


def path_to(res, h):
    p = []
    while res["parent"][h] is not None:
        hp, j, nb = res["parent"][h]
        p.append((hp, j, nb))
        h = hp
    return p[::-1]


def lowest_escape(S, cap):
    res = explore(S, cap)
    if res["neg"] is None:
        return None
    h, bt = res["neg"]
    return bt, path_to(res, h), h


def relax(S, maxsteps=100000):
    """least node at rest ahead of the reference node; returns (hop vector, rebased system)"""
    R = S.R
    N = R.N
    tot = np.zeros(N, int)
    cur = S
    steps = 0
    while True:
        le = lowest_escape(cur, R.U)
        if le is None:
            return tuple(int(t) for t in tot), cur
        H, edges, end = le
        i0 = next(i for i, (hp, j, nb) in enumerate(edges) if nb >= H - 1e-13)
        hp, j, nb = edges[i0]
        g = list(hp)
        g[j] += 1
        tot += np.array(g)
        cur = cur.rebase(tuple(g))
        steps += 1
        if steps > maxsteps:
            raise RuntimeError("no convergence")


def size(S, h):
    return S.R.kappa / (S.R.kappa + S.R.m2) * S.D(h).sum()


def push_well(S, dw):
    T = S.copy()
    T.d = T.d + S.R.vd * dw
    return T


def next_trigger(S):
    R = S.R
    x = S.margins(tuple([0] * R.N))
    thr = np.array([min(R.xU, 0.5 * R.kappa * R.G0 * S.width(j, 0)) for j in range(R.N)])
    hi = max((x - thr).min(), 0) / R.vd + 1e-9
    lo = 0.0
    assert not at_rest(push_well(S, hi))
    for it in range(60):
        mid = 0.5 * (lo + hi)
        if at_rest(push_well(S, mid)):
            lo = mid
        else:
            hi = mid
    return lo, hi


def initial_state(R):
    N = R.N
    W = [[R.fresh()] for j in range(N)]
    d = np.array([R.rng.uniform(-0.5, 0.0) * W[j][0] for j in range(N)])
    S = Sys(R, d, W)
    h, S = relax(S)
    return S
