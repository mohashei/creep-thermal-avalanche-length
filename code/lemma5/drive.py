# drive.py -- drive a small ring with the exact rule at level U > U1 and test, case by case, statements of the note.
# Exact enumeration to hunt for counterexamples; the numbers printed are counts of cases, not estimates of anything.
import sys
sys.path.insert(0, '/home/claude/work/lemma5')
from cusp_exact import *
import collections

def automaton_relax(S, thr):
    """threshold automaton: site j hops when margin <= thr(width). returns hop vector (abelian)"""
    R = S.R; N = R.N; h = [0]*N
    while True:
        x = S.margins(tuple(h)); moved = False
        for j in range(N):
            if x[j] <= thr(S.width(j, h[j])):
                h[j] += 1; moved = True; break
        if not moved: return tuple(h)

def run(N, c, m2, lam, ratio, seed, ntrig, verbose=False):
    R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed)
    thrT = lambda D: min(R.xU, 0.5*R.kappa*R.G0*D); thrX = lambda D: R.xU
    S0 = initial_state(R)                         # common start, at rest at level U
    S = S0.copy(); z = tuple([0]*N)
    tot = np.zeros(N, int); w = 0.0               # hop vector and well position relative to S0
    hT = np.array(automaton_relax(S0, thrT)); hX = np.array(automaton_relax(S0, thrX))
    st = collections.Counter(); rec = []; examples = {}
    for t in range(ntrig):
        lo, hi = next_trigger(S); Sb = push_well(S, lo); Sa = push_well(S, hi)
        # --- check: sandwich by the two automata, half way to the next trigger (away from ties), from the common start
        T0 = push_well(S0, w + 0.5*lo); hT = np.array(automaton_relax(T0.rebase(tuple(hT)), thrT)) + hT; hX = np.array(automaton_relax(T0.rebase(tuple(hX)), thrX)) + hX
        if not ((hT <= tot).all() and (tot <= hX).all()): st["SANDWICH_FAIL"] += 1
        else: st["sandwich_ok"] += 1
        if (hT < tot).any(): st["sandwich: state strictly ahead of the lower automaton"] += 1
        if (tot < hX).any(): st["sandwich: state strictly behind the upper automaton"] += 1
        w += hi
        kind, k, helpers, H, topw, edges, end = classify(Sa, R)
        h, Snew = relax(Sa); Sz = size(Sa, h); tot += np.array(h)
        long_top = topw > R.Ds
        typ = "b" if kind == "b" else ("simple" if (long_top and not helpers) else ("L+helpers" if long_top else ("S" if not helpers else "S+helpers")))
        st[typ] += 1; st["motion_"+typ] += Sz
        # --- check: kind (b) moves the state inside its own basin, by short hops only
        if kind == "b":
            ok = (tuple(h) == tuple(end)) and all(Sa.width(j, l) <= R.Ds + 1e-12 for j in range(N) for l in range(h[j]))
            st["b_inside_basin_ok" if ok else "B_FAIL"] += 1
        # --- check: nucleus below the avalanche, hop vector by hop vector
        hp, kk, nb = edges[[i for i, e in enumerate(edges) if e[2] >= H-1e-13][0]]; g = np.array(hp); g[kk] += 1
        st["nucleus_below_avalanche_ok" if (g <= np.array(h)).all() else "NUC_FAIL"] += 1
        # --- check: in-band hops are short (Lemma 6.2) and S^ddagger formula ingredients
        if kind == "a" and any(wd > R.Ds + 1e-12 for (_, wd) in helpers): st["LEMMA62_FAIL"] += 1
        # --- Lemma 2.1 on the state just before the trigger
        res = explore(Sb, R.U, stop_at_negative=False)
        hopping = sorted({j for (hh, bt, e) in res["order"] for j in range(N) if hh[j] > 0})
        for j in range(N):
            if Sb.width(j, 0) <= R.Ds: continue
            rs = explore(Sb, R.U, sealed=(j,), stop_at_negative=False)
            th = 2*max(Sb.pos(hh)[j] + np.sqrt(max(2*R.G0*(R.U-e), 0)) for (hh, bt, e) in rs["order"])
            if th < R.Ds: continue
            Tp = Sb.copy(); Tp.set_width(j, 0, th*(1+1e-9)+1e-9); Tm = Sb.copy(); Tm.set_width(j, 0, th*(1-1e-9)-1e-9)
            if Tm.width(j, 0) <= R.Ds: continue
            good = at_rest(Tp) and not at_rest(Tm)
            st["lemma21_ok" if good else "LEMMA21_FAIL"] += 1
            if abs(th - 2*(Sb.d[j]+R.xU)) > 1e-9: st["sites_with_helpers(Theta>0)"] += 1
            else: st["sites_without_helpers"] += 1
        # --- surgery on triggers of kind (a) with helpers and a long top hop
        if typ == "L+helpers":
            J = [j for j in hopping if j != k]
            S1 = Sb.copy()
            for j in J: S1.set_width(j, 0, max(R.Ds, 2*(Sb.d[j]+R.xU)) + 1e-6)
            rest1 = at_rest(S1)
            dk = 2*(Sb.d[k]+R.xU)
            if not rest1: st["SEAL_BREAKS_REST"] += 1
            elif dk <= R.Ds: st["surgery: compact trigger would cross a short parabola"] += 1
            else:
                S2 = S1.copy(); S2.set_width(k, 0, dk*(1+1e-10))
                S3 = S1.copy(); S3.set_width(k, 0, dk*(1-1e-10))
                r2 = at_rest(S2); r3 = at_rest(S3)
                if not (r2 and not r3): st["SURGERY_NOT_ON_SURFACE"] += 1
                else:
                    kd, k3, hl3, H3, tw3, e3, end3 = classify(S3, R)
                    if not (kd == "a" and k3 == k and not hl3): st["SURGERY_NOT_SIMPLE"] += 1
                    h3, _ = relax(S3); Sz3 = size(S3, h3)
                    lograt = sum(-R.lam*(S1.width(j, 0)-Sb.width(j, 0)) for j in J) + R.lam*(Sb.width(k, 0)-dk)
                    Theta = Sb.margins(z)[k]-R.xU
                    rec.append((Sz, Sz3, len(J), len(helpers), lograt, Theta, sum(h), sum(h3)))
                    st["surgery_done"] += 1
                    if verbose and (Sz3 < 0.2*Sz or Sz3 > 5*Sz) and len(examples) < 4:
                        examples[t] = dict(top=k, helpers=helpers, sealed=J, S=Sz, S_after=Sz3, hops=tuple(h), hops_after=tuple(h3),
                                           d=np.round(Sb.d, 4), first_widths=np.round([Sb.width(j, 0) for j in range(N)], 4),
                                           new_first_widths=np.round([S3.width(j, 0) for j in range(N)], 4))
            # sealing only (no shortening): pass rises; the direct trigger would need the well to advance by Theta/v_d
        # --- non-monotonicity of rest in one width: lengthen or shorten the first width of a site that hops in the basin
        for j in hopping:
            w0 = Sb.width(j, 0)
            for f in (0.02, 0.05, 0.1, 0.2):
                for sgn in (+1, -1):
                    w1 = w0 + sgn*f
                    if w1 <= max(R.Dm, 2*Sb.d[j]) or w1 > R.Ds: continue
                    Tt = Sb.copy(); Tt.set_width(j, 0, w1)
                    if not at_rest(Tt):
                        st["rest lost by %s a short width" % ("lengthening" if sgn > 0 else "shortening")] += 1
                        if ("nm", sgn) not in examples:
                            examples[("nm", sgn)] = dict(site=j, d=np.round(Sb.d, 4), first_widths=np.round([Sb.width(i, 0) for i in range(N)], 4), new_width=round(w1, 4))
                    else: st["rest kept after %s a short width" % ("lengthening" if sgn > 0 else "shortening")] += 1
        S = Snew
    return R, st, rec, examples

if __name__ == "__main__":
    N, c, m2, lam, ratio, seed, ntrig = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    R, st, rec, ex = run(N, c, m2, lam, ratio, seed, ntrig, verbose=True)
    print("N=%d c=%g m2=%g lam*Dm=%g U=%.2f U1: G0=%.4f kappa*G0=%.4f x_U=%.4f Ds=%.4f eps=%.4f  (4U1 limit ok: %s)" % (N, c, m2, lam, ratio, R.G0, R.kappa*R.G0, R.xU, R.Ds, R.eps, ratio <= 4))
    for key in sorted(st, key=str): print("   %-60s %s" % (key, (round(st[key], 3) if isinstance(st[key], float) else st[key])))
    if rec:
        r = np.array(rec)
        print("   surgery (seal every site that hops in the basin, pull the cusp of the top site back): %d cases" % len(r))
        print("      ratio S_after/S: min %.3f, quartiles %.3f %.3f %.3f, max %.3f ; cases below 0.2: %d ; above 5: %d" % ((r[:, 1]/r[:, 0]).min(), *np.percentile(r[:, 1]/r[:, 0], [25, 50, 75]), (r[:, 1]/r[:, 0]).max(), (r[:, 1] < 0.2*r[:, 0]).sum(), (r[:, 1] > 5*r[:, 0]).sum()))
        print("      sum of S %.2f ; sum of S_after %.2f ; sealed sites per case: mean %.2f max %d ; log density ratio: mean %.3f min %.3f" % (r[:, 0].sum(), r[:, 1].sum(), r[:, 2].mean(), r[:, 2].max(), r[:, 4].mean(), r[:, 4].min()))
        print("      margin deficit Theta of the top site: mean %.4f max %.4f ; delay Theta/v_d of the sealed-only pass: mean %.2f (mean advance of each site in that time: the same number)" % (r[:, 5].mean(), r[:, 5].max(), r[:, 5].mean()/R.vd))
    for key in ex: print("   example", key, ex[key])
