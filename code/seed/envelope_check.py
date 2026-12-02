# Counterexample hunt for the envelope lemma and a check of the algebra of its mean.
# Rigid-site threshold automaton on a ring. Site e (or a set B) is replaced by free
# sites with constant drag th_max (lower envelope) or th_low (upper envelope).
# Not a simulation of the physics; sizes are tiny.
import sys, random
def run(seed, N=5, c=1.0, m2=0.4, B=(0,), W=60.0, dw=0.01, lmin=0.6, lmax=1.4, tmin=0.5, tmax=2.5):
    rng = random.Random(seed)
    K = int((W + 60) / lmin) + 50
    start = -30.0
    a = []; th = []
    for i in range(N):
        x = start - rng.random() * lmax
        ai = []; 
        for k in range(K):
            ai.append(x); x += lmin + (lmax - lmin) * rng.random()
        a.append(ai); th.append([tmin + (tmax - tmin) * rng.random() for k in range(K)])
    z = 2.0 * c + m2
    th_low = tmin - z * lmax
    def force(u, i, w):
        return c * (u[(i - 1) % N] + u[(i + 1) % N] - 2 * u[i]) + m2 * (w - u[i])
    def relax(k, u, w, free, drag):
        # least blocked configuration above the current one
        while True:
            moved = False
            for i in range(N):
                if i in free:
                    p = (c * (u[(i - 1) % N] + u[(i + 1) % N]) + m2 * w - drag) / z
                    if p > u[i] + 1e-13:
                        u[i] = p; moved = True
                else:
                    while force(u, i, w) >= th[i][k[i]]:
                        k[i] += 1; u[i] = a[i][k[i]]; moved = True
            if not moved: return
    sys_ = {}
    for name, free, drag in (("true", (), 0.0), ("up", B, th_low), ("lo", B, tmax)):
        k = [0] * N; u = [a[i][0] for i in range(N)]
        for i in free: u[i] = -1e3
        sys_[name] = (k, u, free, drag)
    w = -25.0; nstep = int((W + 25.0) / dw)
    viol_order = viol_env = 0; ntrig = 0; sumG = 0.0; nG = 0; maxratio = 0.0
    prev = None
    for s in range(nstep):
        w += dw
        old_true = list(sys_["true"][1]); old_lo = list(sys_["lo"][1])
        for name in sys_:
            k, u, free, drag = sys_[name]; relax(k, u, w, free, drag)
        ut, uu, ul = sys_["true"][1], sys_["up"][1], sys_["lo"][1]
        if w < 5.0: continue
        for i in range(N):
            if ul[i] > ut[i] + 1e-9 or ut[i] > uu[i] + 1e-9: viol_order += 1
        G = sum(uu[i] - ul[i] for i in range(N)); sumG += G; nG += 1
        S = sum(ut[i] - old_true[i] for i in range(N))
        if S > 1e-9:
            ntrig += 1
            Genv = sum(uu[i] - old_lo[i] for i in range(N))
            if S > Genv + 1e-9: viol_env += 1
            maxratio = max(maxratio, S / Genv)
    return viol_order, viol_env, ntrig, sumG / nG, len(B) * (tmax - th_low) / m2, maxratio
if __name__ == "__main__":
    tot = [0, 0, 0]; means = []; target = None
    for B in ((0,), (0, 1), (0, 2)):
        tot = [0, 0, 0]; means = []; mr = 0.0
        for seed in range(int(sys.argv[1])):
            vo, ve, nt, mG, tg, r = run(seed, B=B)
            tot[0] += vo; tot[1] += ve; tot[2] += nt; means.append(mG); target = tg; mr = max(mr, r)
        n = len(means); mu = sum(means) / n
        se = (sum((x - mu) ** 2 for x in means) / (n * (n - 1))) ** 0.5
        print("B=%s  avalanches %d  order violations %d  envelope violations %d  max S/G %.3f  mean G %.3f +- %.3f  target %.3f"
              % (B, tot[2], tot[0], tot[1], mr, mu, se, target))
