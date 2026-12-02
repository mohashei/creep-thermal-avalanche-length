# q3_assoc.py -- Q3: is P_0( . | rest) positively associated?  Exhaustive, exact (integer energies).
# Two-valued cell costs, each cell independently 'lo' or 'hi' with probability 1/2.
# A landscape is a bit vector (bit=1 means the cell has its high value), so "increasing in X" = increasing in the bits.
import sys, itertools
sys.path.insert(0, '/home/claude/work/hard')
from grid import *
from fractions import Fraction as Fr

def rest_set(N, ncell, lo, hi, chalf, Gam, bonds, anchor):
    """returns list of landscapes (tuples of bits, site-major) at rest, and all landscapes"""
    nb = N * ncell; R = []
    for bits in itertools.product((0, 1), repeat=nb):
        X = [[(hi[k] if bits[i * ncell + k] else lo[k]) for k in range(ncell)] for i in range(N)]
        if at_rest(Sys(X, bonds, chalf, anchor), Gam): R.append(bits)
    return R, nb

def cov_single(R, nb):
    """covariances of single-cell increasing events {bit a = 1},{bit b = 1} under the uniform law on R"""
    n = len(R); out = {}
    for a in range(nb):
        for b in range(a + 1, nb):
            pa = Fr(sum(r[a] for r in R), n); pb = Fr(sum(r[b] for r in R), n); pab = Fr(sum(r[a] & r[b] for r in R), n)
            out[(a, b)] = pab - pa * pb
    return out

def upsets(nb):
    """all increasing subsets of {0,1}^nb as bit masks over the 2^nb points (nb<=5)"""
    pts = list(range(1 << nb))
    up = [0] * (1 << nb)            # up[x] = mask of all points >= x
    for x in pts:
        m = 0
        for y in pts:
            if (x & y) == x: m |= 1 << y
        up[x] = m
    res = set([0]); frontier = [0]
    # generate by closing under union with principal up-sets
    while frontier:
        new = []
        for s in frontier:
            for x in pts:
                t = s | up[x]
                if t not in res: res.add(t); new.append(t)
        frontier = new
    return sorted(res)

def worst_pair_all_upsets(R, nb):
    """most negative covariance over all pairs of increasing events (nb<=5). returns (cov, A, B)"""
    Rm = 0
    for r in R:
        x = sum(r[i] << i for i in range(nb)); Rm |= 1 << x
    n = bin(Rm).count('1'); U = upsets(nb)
    cnt = [bin(u & Rm).count('1') for u in U]
    worst = (Fr(0), None, None)
    for ia in range(len(U)):
        ca = cnt[ia]
        if ca == 0 or ca == n: continue
        for ib in range(ia + 1, len(U)):
            cb = cnt[ib]
            if cb == 0 or cb == n: continue
            cab = bin(U[ia] & U[ib] & Rm).count('1')
            d = cab * n - ca * cb
            if d < worst[0] * n * n: worst = (Fr(d, n * n), U[ia], U[ib])
    return worst, len(U)

if __name__ == '__main__':
    print("=== Example 1: one site, two cells (frozen neighbours).  dE(1)=X0+c, dE(2)=X0+X1+4c ===")
    # c/2 * anchor(2) * d^2 = c d^2 with chalf=1/2 -> use integers: chalf=1, anchor=2 -> 2 d^2
    lo = [0, -20]; hi = [10, 20]; Gam = 5
    R, nb = rest_set(1, 2, lo, hi, 1, Gam, [], [2])
    print("cells lo/hi:", lo, hi, " Gamma =", Gam, " elastic 2 d^2")
    print("landscapes at rest (bit0 = first cell high, bit1 = second cell high):", R)
    print("covariances of single-cell events:", {k: str(v) for k, v in cov_single(R, nb).items()})
    print("=== Example 2: two sites, one cell each, one bond, frozen outer neighbours ===")
    # dE(1,0)=X0+c, dE(0,1)=X1+c, dE(1,1)=X0+X1+c  (c = 2*chalf).  lo=-3, hi=20, c=4, Gamma=5:
    # both low: dE(1,0)=1 (inside the band), dE(1,1)=-2 (escape); one high: no escape.  rest = "not both low".
    lo = [-3]; hi = [20]; Gam = 5; chalf = 2
    R, nb = rest_set(2, 1, lo, hi, chalf, Gam, [(0, 1)], [1, 1])
    print("lo/hi:", lo, hi, "c/2 =", chalf, "Gamma =", Gam, "rest:", R, "cov:", {k: str(v) for k, v in cov_single(R, nb).items()})
    print("=== Scan: ring of 3 sites, 2 cells per site (64 landscapes); and 2 sites x 2 cells with all increasing events ===")
    import random
    random.seed(1)
    nneg = 0; ntot = 0; worst = (Fr(0), None); nneg_sp = 0
    for trial in range(300):
        lo = [random.randint(-6, 2), random.randint(-6, 2)]; hi = [lo[0] + random.randint(1, 12), lo[1] + random.randint(1, 12)]
        chalf = random.randint(0, 3); Gam = random.randint(1, 8)
        R, nb = rest_set(3, 2, lo, hi, chalf, Gam, ring_bonds(3), [0, 0, 0])
        if len(R) < 2 or len(R) == 64: continue
        cv = cov_single(R, nb); ntot += 1; m = min(cv.values())
        if m < 0: nneg += 1
        if min(v for (a, b), v in cv.items() if a // 2 != b // 2) < 0: nneg_sp += 1
        if m < worst[0]: worst = (m, (lo, hi, chalf, Gam, len(R), min(cv, key=cv.get)))
    print("ring of 3, 2 cells: parameter sets with a non-trivial rest set:", ntot, "; with a negatively correlated pair of single-cell events:", nneg, "; with such a pair on two different sites:", nneg_sp)
    print("most negative covariance:", worst[0], "=", float(worst[0]), "at (lo,hi,c/2,Gamma,|R|,cells)", worst[1])
    nneg = 0; ntot = 0; nneg_single = 0
    for trial in range(120):
        lo = [random.randint(-6, 2), random.randint(-6, 2)]; hi = [lo[0] + random.randint(1, 12), lo[1] + random.randint(1, 12)]
        chalf = random.randint(0, 3); Gam = random.randint(1, 8)
        R, nb = rest_set(2, 2, lo, hi, chalf, Gam, [(0, 1)], [1, 1])
        if len(R) < 2 or len(R) == 16: continue
        ntot += 1
        w, nU = worst_pair_all_upsets(R, nb)
        if w[0] < 0: nneg += 1
        if min(cov_single(R, nb).values()) < 0: nneg_single += 1
    print("2 sites x 2 cells, all", nU, "increasing events: parameter sets", ntot, "; some pair of increasing events negatively correlated:", nneg, "; already for single cells:", nneg_single)
    # is the rest set closed under meet?
    def closed_meet(R):
        S = set(R)
        return all(tuple(a & b for a, b in zip(x, y)) in S for x in R for y in R)
    lo = [0, -20]; hi = [10, 20]
    R, nb = rest_set(1, 2, lo, hi, 1, 5, [], [2]); print("Example 1: rest set closed under cell-wise minimum?", closed_meet(R))
