# grid.py -- tiny exact tools for the rule at level Gamma on a height grid (heights in grid steps).
# Written 28 Nov 2026 for hard_questions.md.  Pure Python, exact when the inputs are integers or Fractions.
#
# A system is: N sites; bonds = list of (i,j) pairs (elastic energy (c/2)(d_i-d_j)^2 each);
# anchor[i] = number of bonds of site i to a frozen neighbour held at height 0 (energy (c/2) d_i^2 each);
# X[i][k] = energy cost of moving site i from height k to k+1 with all elastic terms removed
#           (cell force times grid step; includes gap and well terms). len(X[i]) = highest allowed height of site i.
# dE(d) = sum_i sum_{k<d_i} X[i][k] + (c/2) sum_bonds (d_i-d_j)^2 + (c/2) sum_i anchor[i] d_i^2 .
from collections import deque
import heapq

def ring_bonds(N):
    if N == 1: return []
    if N == 2: return [(0, 1)]
    return [(i, (i + 1) % N) for i in range(N)]

def chain_bonds(N):
    return [(i, i + 1) for i in range(N - 1)]

class Sys:
    def __init__(self, X, bonds, chalf, anchor=None):
        self.X = [list(x) for x in X]; self.N = len(X); self.bonds = list(bonds); self.chalf = chalf
        self.anchor = list(anchor) if anchor is not None else [0] * self.N
        self.cum = []
        for x in self.X:
            c = [0]
            for v in x: c.append(c[-1] + v)
            self.cum.append(c)
        self.nb = [[] for _ in range(self.N)]
        for (i, j) in self.bonds:
            self.nb[i].append(j); self.nb[j].append(i)
    def E(self, d):
        e = 0
        for i in range(self.N): e += self.cum[i][d[i]] + self.chalf * self.anchor[i] * d[i] * d[i]
        for (i, j) in self.bonds: e += self.chalf * (d[i] - d[j]) ** 2
        return e
    def step(self, d, i, s):
        """energy change for moving site i by s = +1 or -1 from configuration d"""
        k = d[i]
        e = self.X[i][k] if s > 0 else -self.X[i][k - 1]
        # elastic: (c/2)[(k+s-x)^2-(k-x)^2] = (c/2)(2s(k-x)+1)
        for j in self.nb[i]: e += self.chalf * (2 * s * (k - d[j]) + 1)
        e += self.chalf * self.anchor[i] * (2 * s * k + 1)
        return e

def basin(sys, Gam, caps=None, start=None):
    """All configurations reachable from start (default 0) by single steps inside 0<=d_i<=caps[i] with dE<=Gam.
       Returns dict config -> energy (energies measured from the start)."""
    N = sys.N
    caps = [len(sys.X[i]) if caps is None or caps[i] is None else min(caps[i], len(sys.X[i])) for i in range(N)]
    s0 = tuple([0] * N) if start is None else tuple(start)
    seen = {s0: 0}; dq = deque([s0])
    while dq:
        d = dq.popleft(); e = seen[d]
        for i in range(N):
            for s in (1, -1):
                k = d[i] + s
                if k < (0 if start is None else start[i]) or k > caps[i]: continue
                e2 = e + sys.step(d, i, s)
                if e2 > Gam: continue
                d2 = d[:i] + (k,) + d[i + 1:]
                if d2 not in seen:
                    seen[d2] = e2; dq.append(d2)
    return seen

def at_rest(sys, Gam, caps=None, start=None):
    b = basin(sys, Gam, caps, start)
    return all(e >= 0 for e in b.values())

def lowest_pass(sys, caps=None, hmax=None):
    """Minimax search from 0: returns (pass height, saddle configuration, end configuration) of the lowest path
       from 0 to a configuration of negative energy, or None if there is none inside the box."""
    N = sys.N
    caps = [len(sys.X[i]) if caps is None or caps[i] is None else min(caps[i], len(sys.X[i])) for i in range(N)]
    s0 = tuple([0] * N)
    best = {s0: (0, s0)}; en = {s0: 0}
    hp = [(0, 0, s0)]; closed = set()
    while hp:
        key, e, d = heapq.heappop(hp)
        if d in closed: continue
        closed.add(d)
        if hmax is not None and key > hmax: return None
        if e < 0: return (key, best[d][1], d)
        for i in range(N):
            for s in (1, -1):
                k = d[i] + s
                if k < 0 or k > caps[i]: continue
                d2 = d[:i] + (k,) + d[i + 1:]
                if d2 in closed: continue
                e2 = e + sys.step(d, i, s)
                if e2 > key: nk, sad = e2, d2
                else: nk, sad = key, best[d][1]
                if d2 not in best or nk < best[d2][0]:
                    best[d2] = (nk, sad); en[d2] = e2
                    heapq.heappush(hp, (nk, e2, d2))
    return None
