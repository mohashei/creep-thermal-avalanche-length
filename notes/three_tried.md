# The three leading second-round proposals, first steps

25–26 November 2026. Written by Claude. A companion to `new_proposals.md` (Sections 1 to 3) and `proposals_worked.md`. Each statement is marked **exact**, **proved**, **derived** (here, checked by nobody else), **numerical**, **argued** or **open**, as in the archive.

Nobody has checked this note.

**What I read for this.** `new_proposals.md` Sections 1 to 3 in full; `cusp.c`, `lang.c`, `kmc.c` and the second round's `kmc_xi.c`; `cusp_numerics.md` Sections 1, 3 and 4. I did not reread the other notes.

## 0. Summary

**The gap is not closed.** The three first steps were run. Each criterion was fixed in `new_proposals.md` before the runs.

| # | Proposal | What was done | Outcome against its criterion | Level |
|---|---|---|---|---|
| 1 | Stops as a second scaling variable | `cusp.c` mode 0 at three curvatures and three seeds, with the stops before the largest piece recorded | The count of stops grows as $\ell^{0.19}$ to $\ell^{0.24}$ at fixed break-up. The stops **before the largest piece** grow as $\ell^{0.049\pm0.019}$ and $\ell^{0.037\pm0.003}$: below 0.05 at both levels, so **one variable**, narrowly. The mass-weighted $\rho$ of the archive grows as $\ell^{0.10\pm0.03}$ and $\ell^{0.06\pm0.02}$: **undecided** by the letter. Either way the two-history exponent exceeds $\nu$ by at most 7 % in this chain. | numerical |
| 2 | $\ell(T)$ from clusters in `kmc.c` | Finer windows, $T=0.005$ to 0.006, three seeds (two at the lowest temperature); single-site clusters separated out | Power of the length against $1/T$ at fixed window: **1.46 to 1.88, each $\pm0.12$, falling as the window grows**. The criterion's band for $\nu$ ends at 1.58 and "against" begins at 3: **for** at the largest clean window, **neither** at the two smaller ones. It excludes 5.4. It does not separate 1.2 from 2. The second round's observable was dominated by flicker at small windows. | numerical |
| 3 | Step 1 is local | The sandwich written as a proposition; Langevin ring against the rate formula, against the time step, and against the clock model at three well strengths | The proposition holds in the network model. The Langevin level agrees with the derived formula **once the time step is small**: slope 0.98 against 0.99, level within $0.25\,T$. The stored slope of 0.8 to 0.9 was a time-step artefact. Langevin minus clocks is the same to $0.2\,\sigma$ over a factor 10 in $m^2$, while the clock model itself moves by $0.7\,\sigma$. | proposition proved in the model; reduction of Langevin to it argued; numerical |

**In one sentence each.**

1. In the zero-temperature chain the stops that precede the bulk do not follow the count of stops; the worst case of the counting bound is not realised.
2. The direct reading of the length in activated dynamics gives an effective exponent of about 1.5 to 1.9 over a factor 1.2 in $T$, which is what Section 1 leaves room for and nothing like 5.4.
3. For the cusp chain in the single-site range, step 1 is not where an exponent could change: the Langevin dynamics follows the clock model with an error that does not depend on the size or the well.

## 1. Proposal 1: do the stops before the bulk follow $g$ or $N$?

### 1.1 What was run

`code/try3/p1/cusp_p1.c`: `cusp.c` with three numbers added to each avalanche record, for each of the eight $\delta$. Nothing in the dynamics is touched: the `.sum` file and the old record fields are identical to the original's on a test run.

- `R_before`: the weighted stops $\sum e^{-y/\delta}$ accumulated when the largest piece begins (the cut that starts it included).
- `cuts_before`: the number of cuts before the largest piece.
- `rho_inside`: the archive's mass-weighted $\rho$ restricted to the largest piece.

Runs: $m^2=10^{-5}$, $3\times10^{-6}$, $10^{-6}$ ($L_m=224$, 408, 707), $c=0.5$, spacings in $[0.8,1.2]$, seeds 1 to 3. Rings of 8192, 16384, 16384. About $1.4\times10^9$ hops. Avalanches with extent above a quarter of the ring are dropped, as in `ana0.py`. Analysis: `ana_p1.py`, the method of `breakup_two_var.py` (interpolate in $\delta$ to a fixed mean mass outside the largest piece).

### 1.2 Result

Three curvatures pooled, as in `ana0.py`. Values pooled over seeds; powers fitted per seed over the four bins above 350 sites, then mean and standard error over the three seeds.

**Mass outside the largest piece = 0.3**

| extent | 90 | 181 | 362 | 714 | 1355 | 2599 | power, extents $\ge350$ |
|---|---|---|---|---|---|---|---|
| avalanches | 3390 | 3296 | 3605 | 3082 | 1555 | 398 | |
| $\delta\times10^3$ | 4.85 | 3.14 | 1.60 | 1.00 | 0.54 | 0.34 | $-0.803\pm0.013$ |
| cuts | 4.13 | 5.73 | 6.08 | 7.69 | 8.12 | 10.06 | $+0.237\pm0.019$ |
| $\rho$ (mass-weighted) | 2.06 | 2.90 | 2.70 | 3.28 | 2.96 | 3.48 | $+0.100\pm0.029$ |
| stops before the largest piece | 1.00 | 1.36 | 1.28 | 1.44 | 1.22 | 1.51 | $+0.049\pm0.019$ |

**Mass outside the largest piece = 0.5**

| extent | 90 | 181 | 362 | 714 | 1355 | 2599 | power, extents $\ge350$ |
|---|---|---|---|---|---|---|---|
| $\delta\times10^3$ | 10.2 | 5.68 | 3.47 | 1.89 | 1.18 | 0.68 | $-0.819\pm0.010$ |
| cuts | 11.8 | 14.8 | 18.3 | 20.5 | 24.3 | 26.1 | $+0.190\pm0.013$ |
| $\rho$ (mass-weighted) | 7.86 | 9.61 | 12.6 | 12.7 | 14.2 | 13.8 | $+0.060\pm0.020$ |
| stops before the largest piece | 4.12 | 4.95 | 6.15 | 6.42 | 6.25 | 6.76 | $+0.037\pm0.003$ |

- At the level 0.1 the powers are $+0.06\pm0.08$ and $-0.05\pm0.10$: no information.
- **The count is a second variable**, as the second round found: $\ell^{0.19}$ to $\ell^{0.24}$, against $d-1/\nu=0.19$ from the $\delta$ row.
- **$1/\nu=0.81\pm0.01$ for this chain** by this estimator, the same at both levels and in all seeds. So $\nu=1.23$.
- Within one curvature the power of the stops before the largest piece has no fixed sign: $-0.15$, $-0.15$ at $m^2=10^{-5}$; $-0.01$, $-0.02$ at $3\times10^{-6}$; $+0.06$, $+0.03$ at $10^{-6}$ (levels 0.3, 0.5; seeds pooled; no errors). Part of the pooled $+0.04$ may come from mixing curvatures.

### 1.3 Against the criterion

The criterion: power $a$ of $\rho$ at the levels 0.3 and 0.5, extents 350 to 5000. Below 0.05 at both: one variable. Above 0.15 at both: two. Otherwise undecided.

- The first step defined the quantity to add as the weighted stops before the largest piece. For it, $a=0.049\pm0.019$ and $0.037\pm0.003$. **One variable**, but the first is at the line.
- For the archive's mass-weighted $\rho$, $a=0.100\pm0.029$ and $0.060\pm0.020$. **Undecided** by the letter. It is below 0.15 at both levels and a quarter to a half of the count's power.
- The extents reach 2650, not 5000: the ring of 16384 at $m^2=10^{-6}$ allows 4096 and the last bin is centred at 2650.

**What it bounds (derived from the numbers; the step from $\rho$ to a spread is argued).** If the spread of the bulk at fixed $g$ shrinks as $\rho^{-1/2}\propto\ell^{-a/2}$, the two-history length has exponent $1/(1/\nu-a/2)$. With $1/\nu=0.81$: 1.27 for $a=0.05$, 1.32 for $a=0.10$, against 1.23. So for this chain definition (b) of `new_proposals.md` §1 exceeds definition (a) by **3 to 7 %** at most. The worst case of `proposals_worked.md` 3.4 (2.0, or 2.9 with the measured count) is not realised.

**Limits.** Zero temperature and extremal order, which counts side branches as if in series: a flat $\rho$ decides, a growing one would not. One chain, $c=0.5$. Extents up to 6 times $L_m$, so the largest bins are avalanches cut off by the well.

## 2. Proposal 2: the length at fixed force from clusters

### 2.1 Two changes to the design

**The window is the barrier cut.** Step 1 of the second round asked for clusters cut at a barrier level $B_{cut}$, from the pass energy of every hop. Two points.

- A window lasting $t$ merges the pieces separated by waits shorter than $t$, that is by barriers below $T\ln(t/\tau_0)$. With $v\,t_\Gamma=s$ (the hazard reaches one when the well has moved one timing width), the cut is $U-B_{cut}=T\ln(s/\Delta w)$. So a scan of windows **is** a scan of barrier levels. **Derived.**
- With nuclei of one to two sites the pass energy of an escape is not the barrier of any one hop. Cutting on single-hop barriers would call the second hop of a two-site nucleus fast. A cut on true pass energies needs the bookkeeping of the set-event Monte Carlo, which is not built. So I did not do that step.

**Single-site clusters are flicker.** `kmc_xi4.c` adds the histogram of run lengths to the second round's `kmc_xi.c` (same dynamics: the force line is identical on a test run).

- The number of single-site runs per snapshot is 1.3 to 1.5 at the smallest window, which holds 0.2 net hops, and rises only to 2.2 when the window is 32 times longer. Those are sites caught in an excited well, not motion.
- At a window of 0.003 they carry half of the total length. The second round's observable (all runs) therefore falls towards 1 at small windows, and its steep growth with the window, $\Delta w^{0.55}$, is partly that.
- I use two observables that leave them out: the length-weighted mean over runs of two or more sites, and the decay length of the histogram between 6 and 40 sites.

**Clean windows.** A window is used when it lasts at least 450 fast-hop times and $\Delta w$ times the length is below 0.3 (little chance adjacency). At $T=0.008$ no window passes both, and at 0.007 at most one would; that is why the temperatures are lower than in the second round.

### 2.2 What was run

$N=512$, $L_m=40$, $c=2$, spacings in $[0.5,1.5]$, $W=600$, 1024 snapshots per step of the well. $T=0.005$, 0.0055, 0.006 at speeds giving $f=0.110$ (obtained: 0.1094 to 0.1100). Seeds 11, 12, 13 at $T=0.0055$ and 0.006; seeds 11 and 12 at $T=0.005$. Events per net hop: 846, 311, 139. About $1.7\times10^9$ events.

**Length-weighted mean length of runs of two or more sites** (mean over seeds, standard error; in brackets the window in fast-hop times):

| $\Delta w$ | $T=0.005$ | 0.0055 | 0.006 | power $x$, 0.005 against 0.006 |
|---|---|---|---|---|
| 0.0032 | $12.64\pm0.28$ (5818) | $10.74\pm0.05$ (1488) | $9.27\pm0.01$ (481) | $1.70\pm0.12$ |
| 0.0064 | $15.27\pm0.33$ (11636) | $13.13\pm0.08$ (2977) | $11.42\pm0.03$ (963) | $1.59\pm0.12$ |
| 0.0128 | $18.35\pm0.40$ (23273) | $15.95\pm0.12$ (5953) | $14.06\pm0.04$ (1925) | $1.46\pm0.12$ |

**Decay length of the run-length histogram:**

| $\Delta w$ | $T=0.005$ | 0.0055 | 0.006 | power $x$ |
|---|---|---|---|---|
| 0.0032 | $7.14\pm0.13$ | $5.93\pm0.10$ | $5.07\pm0.06$ | $1.88\pm0.12$ |
| 0.0064 | $8.44\pm0.17$ | $7.13\pm0.11$ | $6.14\pm0.03$ | $1.74\pm0.11$ |
| 0.0128 | $9.93\pm0.17$ | $8.60\pm0.09$ | $7.49\pm0.03$ | $1.55\pm0.10$ |

These three windows are the ones clean at all three temperatures. Windows below 0.0032 are too short at $T=0.006$ (there the power reads 1.7 to 2.5); the window 0.0256 fails the adjacency test (1.3).

**Joint fits over all clean points** (33 points; per-seed fits give the errors):

| form | mean length | decay length |
|---|---|---|
| $C\,T^{-x}\Delta w^{\,y}$ | $x=1.60\pm0.07$, $y=0.30$; residual 0.021 | $x=1.77\pm0.04$, $y=0.25$; residual 0.025 |
| $A\,[T\ln(s/\Delta w)]^{-\nu}$, $s=T/m^2S^\ddagger$ measured | $\nu=2.08\pm0.04$; residual 0.077 | $\nu=1.77\pm0.03$; residual 0.028 |
| the same with the scale of $s$ free | $\nu=1.36\pm0.06$, scale 14 times smaller; residual 0.048 | $\nu=1.48\pm0.05$, scale 2.7 times smaller; residual 0.022 |

- **The form predicted by the picture, with the measured timing width and no free scale, fits the decay length as well as a plain power law** (residual 0.028 against 0.025), with $\nu=1.77\pm0.03$. **For the mean length it fits 3.7 times worse**, with $\nu=2.08$: no one $\nu$ gives both its growth with the window ($\Delta w^{0.30}$) and its growth with $1/T$. Freeing the scale lowers $\nu$ to 1.4 to 1.5 but needs a timing width 3 to 14 times smaller than the measured one.
- The power against $1/T$ **falls as the window grows**, in both observables. Taking the two halves of the range separately (0.005 against 0.0055, 0.0055 against 0.006) gives the same trend, so it is not the short windows at $T=0.006$ alone.
- The second round's observable (all runs) gives 1.81, 1.72, 1.57 at the same windows: close to these, although half its weight at the smallest window is flicker.

### 2.3 Against the criterion

The criterion: power $x$ of the length against $1/T$ at fixed $\Delta w$, with errors from seeds. Within 0.25 of this chain's $\nu$ (1.05 to 1.33, so up to 1.58): for. At least 3: against. Between 1.6 and 3: neither.

- At $\Delta w=0.0128$: $1.46\pm0.12$ and $1.55\pm0.10$. **For.**
- At 0.0064: $1.59\pm0.12$ (on the line) and $1.74\pm0.11$. At 0.0032: $1.70\pm0.12$ and $1.88\pm0.12$. **Neither**, by 1 to 2.5 standard errors.
- The "against" line at 3 is more than nine standard errors away at every window, and 5.4 further still.
- The criterion says to compare "neither" with Section 1. Section 1 allows at most 7 % above $\nu$ for the two-history length in the $c=0.5$ chain, and a cluster in a window is a single-history object in any case. So I do not read the excess over 1.3 as narrowing. More likely the window is not a clean barrier cut: the fit of the predicted form fails, and the power drifts with the window. **Argued.**

**Limits.** A factor 1.2 in $T$. Lengths of 5 to 18 sites under a well of 40. Nuclei of one to two sites. The power falls as the window grows, so there is no single number. $L_m=40$ was shown to be above the thermal length at $T=0.008$ only; at $T=0.005$ I did not check.

## 3. Proposal 3: step 1 for the cusp chain

### 3.1 The sandwich as a proposition

**Setting.** The network model of `cusp_chain_proofs.md` §5: a step $k$, once enabled at well position $P_k$, fires at the $X_k$ with $\Lambda_k(X_k)-\Lambda_k(P_k)=E_k$, $E_k$ unit exponentials, $\Lambda_k'=h_k$. In the clock model $h_k(w)=s_k^{-1}e^{(w-w_k)/s_k}$ with $s_-\le s_k\le s_+$.

**Proposition (proved in this model).** Let a second process have the same steps and the same enabling rules, with hazards $\tilde h_k$ such that $e^{-\varepsilon}h_k(w)\le\tilde h_k(w)\le e^{\varepsilon}h_k(w)$ for all $k$ and $w$. Use the same $E_k$. Then every event satisfies $|\tilde X_k-X_k|\le s_+\varepsilon$. Hence the mean lags differ by at most $s_+\varepsilon$ and

$$\big|\tilde f-f_{\rm clock}\big|\ \le\ \varepsilon\,m^2s_+=\varepsilon\,\max_k f_{T,k},$$

for every ring size and every $m$. The difference of two histories is moved by at most $2s_+\varepsilon$.

*Proof.* $e^{\varepsilon}h_k(w)=h_k(w+s_k\varepsilon)$: multiplying a hazard by $e^{\varepsilon}$ is advancing that step's own clock by $s_k\varepsilon\le s_+\varepsilon$. Firing positions are non-decreasing in every hazard's delay (the monotonicity behind Theorem 2), so $\tilde X_k$ lies between the positions in the two models with every clock moved by $\mp s_+\varepsilon$. Moving every clock by the same amount $a$ moves every event by exactly $a$. $\square$

- The second round said the sandwich "says nothing about two histories". With the same exponentials it does: the bound is pathwise.
- **What it needs from the Langevin dynamics (argued, not proved):** (i) leaving a cell is a step with a hazard, to relative error $\varepsilon(T)$, for every step whose barrier is above $U-KT$; (ii) a step with a lower barrier fires within $e^{-K}s$ of being enabled in both models; (iii) two neighbours leaving together are rarer by $\exp[-\frac BT\frac{1-\rho_1}{1+\rho_1}]$ (derived in the second round). Each is a statement about one cell and its neighbours. None refers to the size.
- **Scope.** Forward-only steps. Below the single-site range the escape is a path through several cells with returns, and the monotonicity used here is not available.

So for this chain step 1 reduces to a local estimate, and the non-uniformity that the archive feared in "size growing as $T^{-\nu}$" has nowhere to enter: an error of $\varepsilon$ on the rates moves every event by at most $s_+\varepsilon$ however many events there are.

### 3.2 The rate formula against the Langevin ring: the time step

`lang.c` unchanged, ring of 64, $m^2=0.01$, $c=0.5$, $T=10^{-3}$, the stored geometry. At $T=0$ it reproduces the exact trace to 0.033. The level is read as in `ana1.py` from the displacement of the trace.

The second round's formula (leading rate, hazard one at the level):

$$\frac UT=\ln\frac1{\theta v}+\frac12\ln\frac{T}{2\pi G_0}-\ln\eta+\ln\Big(1-\frac{x_U}{\kappa G_0\Delta a}\Big)\ =\ 9.53\ (v=10^{-4}),\quad 11.81\ (v=10^{-5}).$$

| time step | 0.1 | 0.05 | 0.02 | 0.01 | 0.005 | 0.002 | formula |
|---|---|---|---|---|---|---|---|
| $U/T$ at $v=10^{-4}$ | 7.06, 6.84 | 7.91, 7.87 | 8.80, 8.49 | 8.95, 8.92 | 9.30 | 9.32 | 9.53 |
| $U/T$ at $v=10^{-5}$ | 8.39 | 9.60 | 10.73 | 11.22 | | | 11.81 |
| slope against $\ln(1/v)$ | 0.58 | 0.73 | 0.84 | 0.98 | | | 0.99 |

(Two noise seeds where two numbers are given.)

- **The level depends strongly on the time step and converges below 0.005.** The archive's stored values at these parameters are 8.08 and 9.82 (slope 0.78 in its table). They sit between the steps 0.05 and 0.02. The time step of the stored runs is not recorded.
- **The loose end of `cusp_numerics.md` §4 is a time-step artefact.** "The slope is 0.8 to 0.9 where the leading-order prediction is 1": at a step of 0.01 it is 0.98 against 0.99.
- **Why (derived).** Near the cusp the quasi-stationary density falls to zero over the length $\sigma=G_0T/x_U=0.0055$. An Euler step has spread $\sqrt{2T\,dt}$, which is 0.014 at $dt=0.1$ and 0.0045 at $dt=0.01$. The dynamics sees the cusp correctly only when $\sqrt{2T\,dt}\ll\sigma$, that is

$$dt\ \ll\ \frac{\eta\,G_0}{4\,U/T}\approx0.015\ \text{here}.$$

  The step must shrink as the barrier grows. At fixed step the error grows with $U/T$, which lowers the slope.
- **The level.** Steps of 0.005 and 0.002 give $U/T=9.31$. With the standard correction for a discretely watched wall, $0.5826\sqrt{2T\,dt}$, which is valid at these steps, 9.52. The clock model's own shift against zero temperature is $+0.03\,\sigma$ (Section 3.3). **So the Langevin ring sits within $0.25\,T$ of the formula, prefactor included** (0.25 without the correction for the step, 0.04 with it).
- This checks item 1 of `new_proposals.md` 3.1 in the ring itself. It does not check the correction of order $T/B$ that the second round's exit-rate runs found (23 to 35 % at $B/T=6$ to 8, for $c=2$); at $c=0.5$ and $B/T=9.5$ it is at most 0.25 in the logarithm.

### 3.3 Langevin minus clocks, across sizes and well strengths

Same $T=10^{-3}$, same step 0.02, same margin rate $\theta v=9.90\times10^{-7}$. The level from the difference of mean lags, Langevin against exact zero temperature, same disorder. The clock model (`cusp.c` mode 1, $\sigma=0.00546$, three seeds, larger rings) gives its own shift against zero temperature.

| ring | $m^2$ | $L_m$ | $g$ | Langevin: $\theta\,\overline{(Y_T-Y_0)}$ | clocks: shift, in $\sigma$ | Langevin minus clocks |
|---|---|---|---|---|---|---|
| 64 | 0.01 | 7.1 | 0.31 | 0.1010, 0.0994 | $+0.033\pm0.007$ | 0.1000 |
| 256 | 0.01 | 7.1 | 0.31 | 0.0994 | | 0.0992 |
| 128 | 0.003 | 12.9 | 0.53 | 0.0980 | $-0.269\pm0.004$ | 0.0995 |
| 256 | 0.001 | 22.4 | 0.82 | 0.0954 | $-0.664\pm0.003$ | 0.0990 |

- **Ring size:** 64 against 256 at the same well, 0.1002 (mean of two) against 0.0994. Within the scatter of the two noise seeds.
- **Well strength:** the raw level falls by 0.0048, which is $0.9\,\sigma$, from $L_m=7$ to 22. **All of it is the clock model's own dependence on $g$.** After subtracting it the level is 0.0990 to 0.1000: constant to $0.2\,\sigma$, which is the scatter of single runs.
- This is the statement of 3.1 seen directly: $|f_{\rm Langevin}-f_{\rm clock}|$ is the same small multiple of $f_T$ at every $m$ and $N$ tried, while $f_{\rm clock}$ itself moves.
- At $m^2=0.001$ the trace cannot be matched in shape ($g=0.8$; the residual exceeds the r.m.s. of the trace), so only the mean lag is used there.

**Limits.** One disorder seed and one noise seed per Langevin run, except the reference. A step of 0.02, at which the absolute level is still $0.6\,T$ low; the comparison across $m$ assumes that offset is the same at each $m$, which it should be since it is a property of one cell. A factor 10 in $m^2$, $g$ from 0.3 to 0.8, single-site range only.

## 4. What this does to the picture

| Item | Before | Now |
|---|---|---|
| Step 1, cusp chain, single-site range | "standard at fixed size; size growing as $T^{-\nu}$ untouched" | reduced to a local rate estimate by a proposition; Langevin follows clocks uniformly in $m$ and $N$ where tested |
| Langevin check of the rule | slope 0.8 to 0.9, unexplained | time step; 0.98 at a small step; level within $0.25\,T$ of the formula |
| Step 6, two-history form | worst case 2.0 to 2.9 for a line | in this chain at most 7 % above $\nu$ |
| Direct length in activated dynamics | powers 1.5 to 2.0, one seed, contaminated | 1.46 to 1.88, each $\pm0.12$, falling as the window grows with flicker removed; still not a thermal length |

**What I would do next.**

1. Rerun the Langevin checks of the archive that rest on `lang.c` with $dt\le\eta G_0T/4U$. For the Langevin **line** (`creep.c`) the force is smooth and the same argument does not apply as it stands; I did not test it.
2. Proposal 1 on a longer ring at $m^2=10^{-6}$ and $3\times10^{-7}$, analysed one curvature at a time, to remove the mixing.
3. Proposal 2 needs a wider range of $T$ more than better statistics. That is the set-event Monte Carlo again.
4. The local estimate (i) of 3.1 with an explicit $\varepsilon(T)$: Gaussian level crossing in a ring, uniform in $N$.

## 5. Errors and limits

- My first cluster runs used 4096 snapshots per well step. The snapshot analysis then cost more than the dynamics, and I stopped them. A first queue at $L_m=82$ was also abandoned once I saw that no window is clean at $T\ge0.007$. Nothing from either is used.
- I first fitted the dependence on the time step by a straight line in $\sqrt{dt}$, which gave a level 0.5 above the formula. The dependence is not linear at the larger steps; the two smallest steps agree and are what I quote.
- The third seed at $T=0.005$ was cut for time. The error there is from two seeds, and it dominates the error of every power quoted in Section 2.
- Proposal 1's criterion named "$\rho$" without saying which. I report both and say which passes.
- The proposition of 3.1 is about a model. Items (i) to (iii) are what a proof for the Langevin chain still has to supply.

## Files

- `three_tried.md`: this note.
- `code/try3/p1/`: `cusp_p1.c`, `jobs_p1.txt`, `z_m*_s*.sum` and `.av`, `ana_p1.py`, `ana_p1.out`.
- `code/try3/p2/`: `kmc_xi4.c`, job scripts, `y_L40_T*_s*.out`, `ana_p2.py`, `ana_p2.out`.
- `code/try3/p3/`: job scripts, Langevin traces `L_*` and `M_*`, zero-temperature traces `z*.tr`, clock runs `c0_*`, `c1_*`, `ana_p3.py`, `ana_p3b.py` and outputs.

Nothing in the archive or in the earlier notes is changed.
