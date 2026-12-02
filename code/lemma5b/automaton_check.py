# automaton_check.py -- own counterexample hunt for Lemmas 2, 3 and Theorem E' of seed_conditional_bounds.md (task A).
# Threshold automaton on a ring.  Checks, by exact enumeration on small rings:
#  (1) forces of the least blocked configuration lie in [th_low, th_max)   (gives existence of a finite mean)
#  (2) envelope order u^- <= u <= u^+ and S <= G_B, for B of one, two (adjacent / apart) and three sites
#  (3) product structure: with everything else fixed, the pair (e,j) sits in wells (k,l) exactly when
#      theta_{e,k} > f^e_{kl} and theta_{j,l} > f^j_{kl}  (the claim (iii) in the proof of Theorem E')
# Not a simulation of the physics.
import sys, random

def make(seed, N, K, lmin, lmax, tmin, tmax, start):
    rng = random.Random(seed); a = []; th = []
    for i in range(N):
        x = start - rng.random()*lmax; ai = []
        for k in range(K):
            ai.append(x); x += lmin + (lmax - lmin)*rng.random()
        a.append(ai); th.append([tmin + (tmax - tmin)*rng.random() for k in range(K)])
    return a, th

def force(u, i, w, N, c, m2):
    return c*(u[(i-1) % N] + u[(i+1) % N] - 2*u[i]) + m2*(w - u[i])

def relax(k, u, w, a, th, N, c, m2, free=(), drag=0.0):
    z = 2*c + m2
    while True:
        moved = False
        for i in range(N):
            if i in free:
                p = (c*(u[(i-1) % N] + u[(i+1) % N]) + m2*w - drag)/z
                if p > u[i] + 1e-13: u[i] = p; moved = True
            else:
                while force(u, i, w, N, c, m2) >= th[i][k[i]]:
                    k[i] += 1; u[i] = a[i][k[i]]; moved = True
        if not moved: return

def state(w, a, th, N, c, m2, free=(), drag=0.0):
    k = [0]*N; u = [a[i][0] for i in range(N)]
    for i in free: u[i] = -1e3
    relax(k, u, w, a, th, N, c, m2, free, drag)
    return k, u

def run(seed, N=5, c=1.0, m2=0.4, lmin=0.6, lmax=1.4, tmin=0.5, tmax=2.5):
    a, th = make(seed, N, 400, lmin, lmax, tmin, tmax, -40.0)
    z = 2*c + m2; th_low = tmin - z*lmax
    out = dict(force_viol=0, order_viol=0, env_viol=0, aval=0, prod_ok=0, prod_bad=0, maxratio=0.0)
    rng = random.Random(1000 + seed)
    Bs = [(0,), (0, 1), (0, 2), (0, 1, 2)]
    for B in Bs:
        systems = {}
        for name, free, drag in (("t", (), 0.0), ("up", B, th_low), ("lo", B, tmax)):
            k = [0]*N; u = [a[i][0] for i in range(N)]
            for i in free: u[i] = -1e3
            systems[name] = (k, u, free, drag)
        w = -20.0
        while w < 40.0:
            w += 0.02
            old_t = list(systems["t"][1]); old_lo = list(systems["lo"][1])
            for name in systems:
                k, u, free, drag = systems[name]; relax(k, u, w, a, th, N, c, m2, free, drag)
            if w < 5.0: continue
            ut, uu, ul = systems["t"][1], systems["up"][1], systems["lo"][1]
            for i in range(N):
                f = force(ut, i, w, N, c, m2)
                if f < th_low - 1e-9 or f >= tmax: out["force_viol"] += 1
                if ul[i] > ut[i] + 1e-9 or ut[i] > uu[i] + 1e-9: out["order_viol"] += 1
            S = sum(ut[i] - old_t[i] for i in range(N))
            if S > 1e-9:
                out["aval"] += 1
                G = sum(uu[i] - old_lo[i] for i in range(N))
                if S > G + 1e-9: out["env_viol"] += 1
                out["maxratio"] = max(out["maxratio"], S/G)
    # (3) product structure at a few well positions
    for w in (6.0, 13.0, 21.0, 30.0):
        for (e, j) in ((0, 1), (0, 2)):
            k0, u0 = state(w, a, th, N, c, m2)
            ke, lj = k0[e], k0[j]
            fe = force(u0, e, w, N, c, m2); fj = force(u0, j, w, N, c, m2)
            se, sj = th[e][ke], th[j][lj]
            for te in (fe - 0.4, fe - 1e-6, fe + 1e-6, fe + 0.3, fe + 1.5, tmin, tmax):
                for tj in (fj - 0.4, fj - 1e-6, fj + 1e-6, fj + 0.3, fj + 1.5, tmin, tmax):
                    th[e][ke], th[j][lj] = te, tj
                    k1, u1 = state(w, a, th, N, c, m2)
                    same = (k1[e], k1[j]) == (ke, lj)
                    pred = (te > fe) and (tj > fj)
                    if same == pred and (not pred or k1 == k0): out["prod_ok"] += 1
                    else: out["prod_bad"] += 1
            th[e][ke], th[j][lj] = se, sj
    return out

if __name__ == "__main__":
    tot = None
    for seed in range(int(sys.argv[1])):
        o = run(seed)
        if tot is None: tot = o
        else:
            for key in o: tot[key] = max(tot[key], o[key]) if key == "maxratio" else tot[key] + o[key]
    print(tot)
