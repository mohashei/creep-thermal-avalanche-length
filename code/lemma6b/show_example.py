#!/usr/bin/env python3
"""Prints the T5 example of hunt.py (seed 1, trial 24) in full: the avalanches of the
copy with the trigger kicked, inside the window.  Deterministic; not a simulation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hunt import Land, setthr, INF

rng = np.random.default_rng(1)
for trial in range(25):
    N = int(rng.integers(2, 7)); L = Land(rng, N); m2 = L.m2
    delta = float(rng.uniform(0.01, 0.12)); wmax = 12.0
    try:
        ev = L.events(L.th, wmax)
    except RuntimeError:
        continue
    if len(ev) < 8: continue
    if max(e[4].max() for e in ev) > L.K - 8: continue
    idx = int(rng.integers(3, len(ev) - 2)); ws, t, k, nstar, nss = ev[idx]
    x = float(rng.uniform(0.02, 0.3))
    t2 = int(rng.integers(0, N)); w2 = float(rng.uniform(2.0, wmax - 1.0))
    n_true = L.relax(L.th, w2); k2 = int(n_true[t2] + rng.integers(-1, 2))
    if 0 <= k2 < L.K - 8: _ = float(rng.uniform(0.02, 0.6))
    if N >= 2:
        w3 = float(rng.uniform(2.0, wmax - 1.0)); s1, s2 = rng.choice(N, size=2, replace=False)
print("trial", trial, "N", N, "c %.4f m2 %.4f delta %.4f" % (L.c, m2, delta))
print("trigger site", t, "well", k, "w_s %.4f" % ws, " window start %.4f" % (ws - 2 * delta / m2))
wp = ws - 2 * delta / m2
th_ki = setthr(L.th, (t, k), -INF)
print("state before A (true):", nstar.tolist(), " after:", nss.tolist())
print("kicked copy at w':    ", L.relax(th_ki, wp).tolist(), " frozen copy at w':", L.relax(setthr(L.th, (t, k), INF), wp).tolist())
for q in L.events(th_ki, ws + 1e-9, wmin=wp):
    print("  kicked copy, avalanche at w=%.4f triggered at site %d well %d:" % (q[0], q[1], q[2]), q[3].tolist(), "->", q[4].tolist())
print("true copy avalanches in the window:")
for q in ev:
    if wp <= q[0] <= ws + 1e-12:
        print("  w=%.4f site %d well %d:" % (q[0], q[1], q[2]), q[3].tolist(), "->", q[4].tolist())
n = L.relax(th_ki, wp)
for i in range(N):
    print("  site %d after early launch: distance to threshold %.4f" % (i, L.th[i, n[i]] - L.force(n, wp, i)))
