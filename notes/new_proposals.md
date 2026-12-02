# New proposals on the thermal avalanche length

25 November 2026. Written by Claude. A companion to `argument_and_approaches.md`, to the first round (`Proposals_for_Progress_on_the_Thermal_Avalanche_Length.md`) and to `proposals_worked.md`. Each statement is marked **exact**, **proved**, **derived** (here, checked by nobody else), **numerical**, **argued** or **open**, as in the archive.

Nobody has checked this note.

## 0. Summary

**The gap is not closed.** $\ell_{av}\le C\,T^{-\nu}$ is still not derived. This note gives seven proposals that are not among the 57 rows of `argument_and_approaches.md` §3, not among the five of the first round, and not on its "not done" list (proposal 7 sharpens one item of that list, the reading of two papers, by saying what to look for and why). They are ranked by expected value per unit of effort. For five of them a first step was run or worked on paper here; two are not checked at all.

| # | Proposal | Target gap | Type | First step and cost | Checked? |
|---|---|---|---|---|---|
| 1 | The count of near-threshold stops, $N=p_0f_T\ell^d$, as a second scaling variable beside $g$ | Step 6; the upper bound in its two-history form | numerical, on stored data and exact dynamics | zero-temperature runs at extents 350 to 5000 with errors; 30 CPU-min | yes: stored tables re-read for two models; 24 new clock runs |
| 2 | $\ell(T)$ at fixed force read from `kmc.c`: clusters of advancing sites in short windows | direct measurement (open item 4); steps 1, 5, 6 together | numerical, activated dynamics with nuclei that form by themselves | clusters cut at a barrier level, lower $T$, three seeds; about 2 CPU-h | yes: six temperatures run; first reading only |
| 3 | Step 1 is local: Langevin to clocks uniformly in the size, for the cusp chain | Step 1 | analytic; one numerical check | write the proof for the near-threshold chain; 4 pages | partly: exits of an 8-site and a 64-site cell |
| 4 | The cusp-chain nucleus as a lattice gas; a random-walk bound for one-terrace nuclei | Step 5 where nuclei have several sites (`cusp_chain_proofs.md` §4) | analytic | tail bound for interval nuclei; 3 pages. Histogram of nucleus lengths; 20 CPU-min | formula checked to $10^{-15}$; bound not attempted |
| 5 | The nucleus read from the response to a local displacement of the well, with common noise | Step 5 inside dynamics codes, without a saddle search | numerical protocol | identity checked in a rule code with a bumped well; 1 h of work | no (one formula derived) |
| 6 | Forward-flux sampling of escapes for the Langevin line | Steps 1 and 5; the window $(\ln 1/v)^\nu$ of row E1 | numerical build | one window of the cusp chain against Lemma 1; half a day | no |
| 7 | Step 6 as zero-temperature chaos at depinning: the exponent that block-averaging gives, and a bounded-jitter run | Step 6; what a field theory must reproduce | argued; literature | read two papers for three named points; one run with uniform jitter, 10 CPU-min | arithmetic only; papers seen as abstracts |

**What the checks found.** None of this decides the exponent.

1. **In the hierarchical model the spread ratio depends on $g$ alone.** At fixed $g$ it is the same to 3 % while $N$ changes by a factor 20 (stored logs, Section 1.3). The worst case of the counting bound of `proposals_worked.md` 3.4 is not realised there. **Numerical.**
2. **On the line the stored table does not decide it.** At a fixed degree of break-up the number of stops grows with the extent as $\ell^{0.2}$ to $\ell^{0.3}$. The number that precedes the mass grows as $\ell^{-0.03}$ to $\ell^{+0.2}$, depending on the level of break-up (Section 1.3). **Numerical**, one realisation, no errors.
3. **The two-history spread is not protected against the widths of the steps inside an avalanche.** Giving those steps ten times the trigger's width lowers the spread ratio from 0.72 to 0.49 at $g=0.11$ and from 0.53 to 0.21 at $g=0.26$ (Section 1.3). **Numerical.**
4. **In single-site kinetic Monte Carlo at fixed force the length of clusters of advancing sites grows as $T^{-1.5}$ to $T^{-2.0}$** between $T=0.008$ and 0.006 at a fixed window. A power 5.4 would give a factor 4.7 where 1.5 to 1.8 is seen. There is no plateau in the window, so this is not yet a thermal length (Section 2). **Numerical.**
5. **The exit rate of a cell of the cusp chain per site is the same for 8 and 64 sites to 2 %** (Section 3). **Numerical.**

Two definitions of the thermal length are used interchangeably in the archive and they need not have the same exponent. This is the content of Section 1.1 and I think it is the most useful point of the note. **Argued.**

## 1. The count of near-threshold stops as a second scaling variable

### 1.1 The idea

**Target gap.** Step 6, and the upper bound.

Two numbers describe an avalanche of extent $\ell$ under a thermal force $f_T$:

$$g=\frac{s}{u_\ell}\propto f_T\,\ell^{1/\nu},\qquad N=p_0\,f_T\,\ell^{d}.$$

- $g$ is the timing width of one clock over the avalanche's own advance (`hierarchical_model.md`, `cusp_numerics.md`).
- $N$ is the number of stops inside the avalanche with overshoot below $f_T$ (`series_bottlenecks.md` §3; $p_0\approx7$ measured).
- $N/g\propto\ell^{\,d-1/\nu}$. For a line this is $\ell^{0.25}$, in two dimensions $\ell^{0.75}$, in the hierarchical model $2^{k(1-\sigma+\zeta)}=2^{0.39k}$ for $\sigma=1$.

So $N$ is not a function of $g$. Three lengths follow (**exact** arithmetic on the definitions):

| length | condition | exponent in $f_T^{-x}$ | line |
|---|---|---|---|
| $\ell_N$ | $N=1$ | $1/d$ | 1 |
| $\ell_g$ | $g=1$ | $\nu=1/(2-\zeta)$ | 1.33 |
| $\ell_2$ | $g^2=N$ | $1/(4-d-2\zeta)$ | 2.0 |

$\ell_2$ is the length of `proposals_worked.md` 3.4. For a line $\ell_N<\ell_g<\ell_2$: at the claimed thermal length the avalanche already holds $N\sim f_T^{-(d\nu-1)}=f_T^{-1/3}$ stops within $f_T$ of threshold.

**Two definitions of the thermal length.**

- **(a) Piece length.** The extent of the fast piece between two waits that are comparable to a trigger's wait. A wait is a stop with overshoot below $f_T$: its weight $e^{-y/f_T}$ is at least $1/e$.
- **(b) Two-history length.** The $L_m$ at which the rounding of the cusp of the two-history correlator $\Delta_x$ equals its range (`field_theory_derivation_spec.md` §1). `STATUS.md` §4 says, from `two_history_flow.md`, that the single function of CGL's flow is this correlator; if so, (b) is their $R_V$. I read only the opening of `two_history_flow.md`.

**Statements (argued).**

- **(a) is bounded by $C f_T^{-\nu}$ without any statement on narrowing.** It needs the zero-temperature cut scaling (pieces left when all thresholds are raised by $\delta$ have the cutoff $\delta^{-\nu}$; this is step 6 as worded in `STATUS.md` §7) and comparable activation volumes for the stops. A stop of weight $1/e$ is a wait however sharply it is timed.
- **(b) needs more.** Let $\rho$ be the number of weighted stops that precede the bulk (the quantity of Theorem 3). If, at a fixed degree of break-up, $\rho$ does not grow with $\ell$, the crossover is a function of $g$ and (b) is $\ell_g$. If $\rho\propto N$, the two-history spread of the bulk shrinks as $N^{-1/2}$ at fixed $g$, one variable no longer describes the crossover, and (b) lies between $\ell_g$ and $\ell_2$.
- So the first-round question "do serial precursors narrow the bulk" (`proposals_worked.md` 3.3) concerns (b) only. For (a) it does not arise.

**The question to settle.** At a fixed degree of break-up, does $\rho$ follow $g$ or $N$?

### 1.2 Why new

- Closest: row E2 and `cusp_numerics.md` §2 ("bottlenecks seen by the bulk are one function of $\delta\ell^{1/\nu}$"), and `proposals_worked.md` 3.3 to 3.4.
- Both take one scaling variable. The item on the "not done" list asks for $\rho$ at large argument. This asks for $\rho$ against $\ell$ at fixed argument, which is a different axis, and it uses the hierarchical model as the lever arm, where $N/g$ runs over a factor 200.
- The separation of (a) from (b) is not in the notes I read. `sandwich_attempt.md` §5 and `STATUS.md` §7 state the upper bound once in each form.

### 1.3 What was checked here

**Hierarchical model, stored logs** (`code/hier/log_s1_*.txt`; nothing rerun; `hier_two_var.py`). $N=s_0\,2^k$ is the number of leaf thresholds of a block inside one thermal width; that the density is one per unit of leaf well position is **argued**, not measured. Spread ratio $r$ at fixed $g$, interpolated along each run:

| $g$ | level $k$ | $N$ | $r$ | $N^{-1/2}$ scaling would give |
|---|---|---|---|---|
| 0.1 | 15.3, 20.7, 26.3 | 4.0, 17, 83 | 0.564, 0.568, 0.553 | 1, 0.48, 0.22 |
| 0.3 | 12.4, 17.9, 23.3 | 5.5, 24, 105 | 0.389, 0.364, 0.369 | 1, 0.48, 0.23 |
| 1.0 | 15.3, 20.7, 26.3 | 40, 174, 828 | 0.196, 0.188, 0.194 | 1, 0.48, 0.22 |
| 3.0 | 17.9, 23.3 | 241, 1053 | 0.094, 0.093 | 1, 0.48 |

- From level 15 on, $r$ is one function of $g$ to 3 % while $N$ changes by a factor 20 (6 % at $g=0.3$, whose first entry is at level 12). **Numerical.**
- Below level 10 it is not: 0.78 at $k=4$ and 0.62 at $k=10$ for $g=0.1$. That is the approach to the fixed point already noted in `hierarchical_model.md` §5.
- At $g\le0.03$ a drift of 2 to 4 % per 5.5 levels remains (0.871, 0.847 at $g=0.01$). I cannot say whether it ends.
- The worst case there would be a thermal level growing as $4.6\,\log_2(1/s_0)$ (from $g^2=N$ with $\sigma-\zeta-\frac12=0.108$). The measured slope is 1.65. So in this model the stops are side branches.

**The line, stored break-up table** (`code/cusp/ana0.out`; nothing rerun; `breakup_two_var.py`). For each extent I interpolate in $\delta$ to a fixed mean mass outside the largest piece, and read the number of stops below $\delta$ ("cuts") and $\rho$.

| mass outside largest piece | | extent 182 | 359 | 702 | 1346 | power of extent, extents above 150 |
|---|---|---|---|---|---|---|
| 0.1 | cuts | 1.21 | 1.34 | 1.61 | 1.68 | $+0.17$ |
| | $\rho$ | 0.34 | 0.32 | 0.37 | 0.31 | $-0.03$ |
| 0.3 | cuts | 5.4 | 6.0 | 7.5 | 8.1 | $+0.22$ |
| | $\rho$ | 2.64 | 2.55 | 3.09 | 2.87 | $+0.07$ |
| 0.5 | cuts | 14.8 | 17.2 | 19.9 | 24.6 | $+0.25$ |
| | $\rho$ | 9.5 | 11.2 | 12.0 | 14.1 | $+0.19$ |

- The $\delta$ needed for a fixed break-up falls as $\ell^{-0.78}$ to $\ell^{-0.85}$. So $1/\nu\approx0.8$ for this chain by this estimator.
- **The count is a second variable.** At fixed break-up it grows as $\ell^{0.17}$ to $\ell^{0.30}$, which is $\ell^{\,d-1/\nu}$ as it should be.
- **$\rho$ grows more slowly than the count, and how slowly depends on the level.** Flat at mild break-up, $\ell^{0.07}$ at 0.3, $\ell^{0.19}$ at 0.5. With the cut fraction held fixed instead: $+0.04$, $+0.18$, $+0.20$ at 0.25, 0.1 and 0.5.
- This may be the origin of a loose end in `cusp_numerics.md` §2 and §7: the best collapse exponent is 0.75 for the fraction cut and 0.88 for $\rho$. A quantity that follows $g$ and one that partly follows $N$ want different exponents. **Argued.**
- One realisation; 475 avalanches in the last bin; no errors. $\rho$ is taken in extremal order, which counts side branches as if in series.

**New runs: a clock with two widths** (`lam/cusp_lam.c`, a copy of `cusp.c` with one function changed; with equal widths it reproduces the original output to nine digits). The cumulative hazard is $e^{-x/\sigma}$ down to margin $x=-\sigma$ and continues below with width $\lambda\sigma$. So 93 % of triggers are unchanged (the single-event spread changes by 0.7 %, `calib.py`), and a site pushed past threshold by $y>\sigma$ waits with weight $e^{-1}e^{-(y-\sigma)/\lambda\sigma}$ in place of $e^{-y/\sigma}$. Three disorder seeds, $c=0.5$, spacings in $[0.8,1.2]$.

| | $\lambda$ | $r$ | variance of the lag over its zero-temperature value | 1 − overlap |
|---|---|---|---|---|
| $L_m=71$, $\sigma=3\times10^{-4}$, $g=0.11$ | 1 | $0.718\pm0.008$ | 0.98 | 0.116 |
| | 10 | $0.489\pm0.018$ | 0.93 | 0.083 |
| | 50 | $0.126\pm0.011$ | 0.59 | 0.034 |
| | 150 | $0.031\pm0.006$ | 0.03 | (motion is smooth) |
| $L_m=41$, $\sigma=10^{-3}$, $g=0.26$ | 1 | $0.534\pm0.028$ | 0.91 | 0.210 |
| | 10 | $0.205\pm0.008$ | 0.60 | 0.123 |
| | 50 | $0.033\pm0.002$ | 0.04 | (motion is smooth) |

- **What it shows.** At $g=0.11$ and $\lambda=10$ the single-history avalanches are intact (variance 0.93) and the two histories are closer (spread 0.49 against 0.72). That is series narrowing seen directly. At $\lambda\ge50$ the avalanches themselves dissolve.
- **So "one activation volume" (A2 of `series_bottlenecks.md`) carries weight for (b).** If the steps inside an avalanche had activation volumes a tenth of the trigger's, the two-history rounding at $g=0.26$ would be 0.4 of what the single-width model gives.
- **What it does not show.** I meant it as a way to change $N$ at fixed $g$. It is not: $\lambda$ multiplies the count and the stops' own $g$ by the same factor. Changing $\lambda$ at fixed $\ell$ cannot separate the two variables. Only changing $\ell$ can. I report it because the design error is easy to repeat.

### 1.4 First step, criterion, failure

**First step.** `cusp.c` mode 0, unchanged dynamics, at $m^2=10^{-5}$, $3\times10^{-6}$, $10^{-6}$ with three seeds. Add to the avalanche record, for each of the eight $\delta$: the position of the largest piece in the sequence of pieces, and the weighted stops before it. About 30 CPU-minutes on 2 cores (the stored runs have up to $2.5\times10^8$ hops).

**Criterion, fixed now.** Power $a$ of $\rho\propto\ell^{a}$ at fixed mass outside the largest piece, at the levels 0.3 and 0.5, over extents 350 to 5000, with errors from seeds.

- $a<0.05$ at both levels: one variable. (b) is $\ell_g$, exponent $\nu$.
- $a>0.15$ at both: two variables. (b) has an exponent above $\nu$ and at most $1/(4-d-2\zeta)$. (a) is untouched.
- In between, or different at the two levels: undecided, as now.

**A second place to look.** A two-dimensional threshold automaton with clocks, where $N/g\propto\ell^{0.75}$. There the worst case gives 2.0 against $\nu=0.8$, so a dependence on $N$ would be large.

**How it could fail.**

- The chain's own exponent is not settled (`cusp_numerics.md` §7). A wrong $1/\nu$ mimics a power $a$.
- $\rho$ in extremal order is an upper count of series stops. A flat $\rho$ decides for one variable; a growing $\rho$ does not prove two.
- The hierarchical result may not transfer. On a line the front must cross every site, which the hierarchical lattice does not require.
- (a) and (b) may be tied by an argument I have not seen. Then the distinction is empty.

## 2. $\ell(T)$ at fixed force from `kmc.c`

### 2.1 The idea

**Target gap.** Open item 4, a direct measurement. `proposals_worked.md` §1.4 finds the stored scales above the length at which the force stops depending on the well. That is a defect for the friction test and an advantage here: the system then holds many thermal avalanches, in real activated dynamics, with nuclei that form by themselves.

**Construction.** Snapshots of the hop counts $n_i$ at 64 equal times inside each step of the well. For a window of well displacement $\Delta w$ the increments are $d_i=n_i(w+\Delta w)-n_i(w)$. A cluster is a run of adjacent sites with $d_i>0$. The observable is the length-weighted mean cluster length $\ell_2(\Delta w,T)$.

**What the picture predicts (argued, from `interacting_two_well.md` §6).** In a window $t$ shorter than $t_\Gamma$ the avalanche has the extent set by $F_{el}(\ell)\approx f_T\ln(t_\Gamma/t)$:

$$\ell_2(\Delta w,T)\ \simeq\ A\,\Big[T\,\ln\frac{\Delta w_0}{\Delta w}\Big]^{-\nu}\qquad\text{at fixed force},$$

so at fixed $\Delta w$ the length goes as $T^{-\nu}$, and the window enters only through a logarithm.

### 2.2 Why new

- Closest: row E5 (friction only), `proposals_worked.md` 2.3 (activation volume and prefactor from the same kind of runs), and the proposed reading of Kolton et al.'s figure (row H1).
- The "not done" item 4.2 is a two-history run of the rule with random resolution. This is a one-history measurement in the activated dynamics, and it needs no nucleus search.

### 2.3 What was checked here

`xi/kmc_xi.c` is `kmc.c` with the snapshots added; it uses no extra random numbers and reproduces a stored output line digit for digit. $N=512$, $L_m=40$, $c=2$, spacings in $[0.5,1.5]$, seed 11, speeds chosen from the first round's scan so that $f=0.110$ (obtained: 0.1098 to 0.1102).

Length-weighted mean cluster length:

| $T$ | $v$ | events per net hop | $\Delta w=0.0146$ | 0.03 | 0.06 | 0.12 |
|---|---|---|---|---|---|---|
| 0.006 | $6.6\times10^{-6}$ | 135 | 10.9 | 15.2 | 20.3 | 26.9 |
| 0.007 | $3.9\times10^{-5}$ | 39 | 8.1 | 11.8 | 16.3 | 22.2 |
| 0.008 | $1.5\times10^{-4}$ | 16 | 6.1 | 9.2 | 13.2 | 18.7 |
| 0.010 | $8.8\times10^{-4}$ | 6 | 3.5 | 5.6 | 8.7 | 13.2 |
| 0.012 | $2.8\times10^{-3}$ | 4 | 2.2 | 3.6 | 5.8 | 9.5 |
| 0.014 | $6.0\times10^{-3}$ | 3 | 1.7 | 2.5 | 4.1 | 7.0 |

- **Only the three lowest temperatures can be used.** At $T\ge0.010$ the two smallest windows last 2 to 35 hop times, shorter than an avalanche takes to run. The fall of the length with $T$ there is partly that. At $T=0.008$ the smallest window lasts 97 hop times, at 0.006 it lasts 2200.
- **Between $T=0.008$ and 0.006** the ratio is 1.79, 1.66, 1.54 at the three windows: local powers 2.0, 1.8, 1.5. With $\nu=1.25$ the ratio is 1.43; with 2.0 it is 1.78; with 5.4 it is 4.7.
- **There is no plateau.** The length grows with the window as about $\Delta w^{0.55}$ down to the smallest window. A logarithm raised to $-\nu$ can look like that over this range, and so can a true power. The three-parameter form of 2.1 was not fitted.
- At fixed window in time the trend is reversed. That is trivial (the same time holds more motion at higher $T$) and shows how much the choice of window matters.

**Weight.** One realisation; a factor 1.33 in $T$; nuclei of one to two sites; lengths of 6 to 20 sites under a well of 40. It excludes a power near 5 in this regime. It does not separate 1.33 from 2.

### 2.4 First step, criterion, failure

**First step.**

1. Replace the window by a barrier level. Log every hop with its pass energy. Pair forward and backward hops of a site so that only net hops remain. A cluster is a set of net hops connected in space and time whose barriers are all below $B_{cut}$. The picture predicts $\ell\propto(U-B_{cut})^{-\nu}$ at one temperature: the exponent of `STATUS.md` §7, read in the activated dynamics.
2. $T=0.005$ to 0.008, $L_m=82$, three seeds. About 2 CPU-hours: the run at $T=0.006$ and $L_m=40$ had $7.6\times10^7$ events and took about 2 minutes here, and the number of events grows by a factor 3.4 per step of 0.001 in $T$ at this force.
3. Fit the form of 2.1 to all windows and temperatures together.

**Criterion, fixed now.** Power $x$ of the length against $1/T$ at fixed $\Delta w$ (or at fixed $U-B_{cut}$ in units of $T$), from $T\le0.008$, with errors from seeds.

- $x$ within 0.25 of this chain's $\nu$ (1.05 to 1.33): for.
- $x\ge3$: against, and for a larger exponent.
- $1.6\le x<3$: neither $\nu$ nor $\nu/\beta$. Compare with Section 1.

**How it could fail.**

- A cluster in a window is not a thermal avalanche. Pieces separated by waits shorter than the window are merged, and the waits are spread evenly in the logarithm.
- Flicker leaves sites caught in an excited well. They add clusters of length one.
- Nuclei of one to two sites. This is not deep creep.
- The dynamic exponent of this chain is not known, so "5.4" is a guide only.

## 3. Step 1 is local: Langevin to clocks, uniformly in the size

### 3.1 The idea

**Target gap.** Step 1. Nobody has attacked it.

**Reformulation (argued).** With the well at fixed $m$, blocks of $L_m$ sites are independent, so the size $N$ of the system cannot matter beyond $L_m$. The limit that does not commute is $T\to0$ against $m\to0$, and its measure is $g$ (and perhaps $N$ of Section 1). So step 1 is not a separate assumption about large systems. It is the statement that the errors of the reduction to events are local: each event is wrong by an amount that vanishes with $T$, whatever the size.

**The errors, for the cusp chain near threshold.** Inside a cell the energy is quadratic with the same Hessian in every state (`cusp_chain_proofs.md` §1). So the Langevin dynamics inside a cell is an Ornstein–Uhlenbeck process, and leaving the cell is a stationary Gaussian vector crossing a level. Four local errors:

1. **The rate of one exit.** Leading order (**argued**: Pickands' theorem for a Gaussian process with $1-\rho(\tau)\simeq\tau/\eta G_0$, quoted from memory; it equals Kramers' rate to an absorbing wall for one coordinate, which I **derived**):
$$k(x)=\frac{x}{\eta\,G_0}\,\frac{1}{\sqrt{2\pi T G_0}}\;e^{-x^2/2G_0T},$$
   times the chance that a site at its cusp goes on, $1-x/(\kappa G_0\Delta a)$, which is between $\frac12$ and 1 in the range of Lemma 3 (**derived** for one coordinate from the flux over a cusp; **argued** for the chain). Corrections are of relative order $T/B$.
2. **Two neighbours at once.** The barrier with two sites at their cusps is $x^2/(G_0+G_1)$. Relative rate $\exp[-\frac BT\frac{1-\rho_1}{1+\rho_1}]$, $\rho_1=G_1/G_0$. **Derived.**
3. **A backward hop.** Relative rate at most $e^{-(B_{back}-U)/T}$, and $B_{back}>U$ by Lemma 3.
4. **Rates are not exponential in $w$.** Relative order $T/U$ (`cusp_chain_proofs.md` §6, item 2).

**Consequence for the level $U$ (derived from item 1).** Integrating $k$ along a margin that falls as $\theta v$, $\theta=m^2/(\kappa+m^2)$:

$$U=T\ln\frac1{\theta v}+\frac T2\ln\frac{T}{2\pi G_0}-T\ln\eta+T\ln\Big(1-\frac{x_U}{\kappa G_0\Delta a}\Big).$$

This is the prefactor convention that `cusp_chain_proofs.md` §6 item 1 left unwritten. The slope of $U/T$ against $\ln(1/v)$ is still 1, so it does not explain the 0.8 to 0.9 measured in `cusp_numerics.md` §4.

**From local errors to a statement uniform in $N$ and $m$ (argued).** By Lemma 5 and the monotonicity of step 1 of `many_events_bound.md`, if every rate of a process lies within a factor $e^{\pm\varepsilon}$ of the clock model's, each event lies between its positions in two clock models with the well displaced by $\pm s_+\varepsilon$. Hence

$$\big|f_{\rm Langevin}(m,v,T)-f_{\rm clock}(m,v,T)\big|\ \le\ \varepsilon(T)\,f_T,\qquad\varepsilon(T)\to0,$$

with no dependence on $N$ or $m$. This is a statement about one-point functions. It says nothing about two histories.

### 3.2 Why new

- Closest: `cusp_chain_proofs.md` §6 items 1 and 5 ("standard at fixed size; I have not written it out"; "size growing as $T^{-\nu}$: untouched"), `sandwich_attempt.md` (assumption R), and the models named in `literature.md` §4 (Bovier, den Hollander and Spitoni).
- Those treat the size as the difficulty. The point here is that with Gaussian cells the reduction is a Poisson limit for rare exceedances of a Gaussian field with short-range correlations, which is a local statement. The sandwich then carries a uniform relative error on the rates to a uniform bound on the force.

### 3.3 What was checked here

`ou/ouexit.c`: Euler steps for a ring with $\kappa=1$, $c=2$, $m^2=0.01$, $dt=2\times10^{-4}$, level $x=0.1994$. The rate of well-separated crossings is read from the tail of the gaps (longer than 1), so recrossings do not count.

| $B/T$ | sites | rate per site | leading formula | ratio |
|---|---|---|---|---|
| 6 | 8 | $0.00634\pm0.00012$ | 0.00971 | 0.65 |
| 6 | 64 | $0.00629\pm0.00011$ | 0.00971 | 0.65 |
| 8 | 8 | $0.00116\pm0.00003$ | 0.00150 | 0.77 |
| 8 | 64 | $0.00115\pm0.00003$ | 0.00150 | 0.77 |

- **The rate per site does not depend on the number of sites**, to 2 %. **Numerical.**
- **The leading formula is 23 to 35 % too high at these barriers.** The deficit shrinks as $B/T$ grows, as a correction of order $T/B$ would. I did not extrapolate, and I did not derive the correction. The formula includes the usual shift of the level for a finite time step.
- Items 2 to 4 of 3.1 were not measured.

### 3.4 First step, criterion, failure

**First step.** Four pages: the Poisson limit for exits of one cell with explicit error; the union over neighbours for item 2; Lemma 3 for item 3; the sandwich. Then `lang.c` at 64, 256 and 1024 sites at the same $T$ and $v$.

**Criterion.** For the proof: a bound $\varepsilon(T)$ with no $N$ and no $m$ in it. For the runs: the displacement $A$ and the residual of `cusp_numerics.md` §4 the same at the three sizes within errors is for; a drift with $\ln N$ is against.

**How it could fail.**

- It covers the single-site range only. Below it the cells are the same but the escape is a path through several cells.
- Pickands' theorem is quoted from memory, and the correction to the rate is large at the barriers a simulation reaches.
- A uniform bound on the force is weaker than what steps 4 to 6 use, which is the law of the firing positions.

## 4. The cusp-chain nucleus as a lattice gas, and a random-walk bound

### 4.1 The idea

**Target gap.** Step 5 where the nucleus has several sites: `cusp_chain_proofs.md` §4, "I could not bound that number".

**An exact form.** Let a set $A$ of sites each hop forward by one well, spacing $\Delta_j$, from a state with margins $x_j$. The change of the minimum energy is

$$\Delta E(A)=\sum_{j\in A}\kappa\Delta_j\Big(x_j-\tfrac12\kappa G_0\Delta_j\Big)-\kappa^2\sum_{j<k\in A}G_{jk}\,\Delta_j\Delta_k .$$

- **Exact**; one line from $E_{\min}=\frac\kappa2\sum a_j^2-\frac12(\kappa a+m^2w)^TG(\kappa a+m^2w)$. Checked against direct minimisation on 200 random sets: largest difference $2\times10^{-15}$ (`chk_latticegas.py`). The single-site case is the hop formula of `cusp_chain_proofs.md` §2.
- It is a lattice gas in a random field with attractive pair couplings that decay as $G_r\propto\rho_1^{\,r}$. So $\Delta E(A\cup B)+\Delta E(A\cap B)\le\Delta E(A)+\Delta E(B)$. **Exact.**
- It holds for any vector $\Delta$, so several hops per site are covered by letting $\Delta_j$ be a sum of spacings.

**The drift (derived).** Write $F_j=\kappa(a_j-u^*_j)$ for the pinning force on site $j$. Force balance summed over the ring gives $\langle F_j\rangle=-f$. For an interval $I$ of $n$ sites,

$$\Delta E(I)=\sum_{j\in I}\Delta_jF_j+\frac\kappa2\Big[\sum_{I}\Delta_j^2-\kappa\,\Delta^TG\,\Delta\Big]\ \approx\ 2E_w-f\bar\Delta\,n+\sum_{j\in I}\Delta_j\,\delta F_j,\qquad 2E_w=\kappa^2\bar\Delta^2\sum_{r\ge1}r\,G_r .$$

- $2E_w$ is the energy of the two ends. For $c=2$, $m^2=0.01$, $\bar\Delta=1$: 0.656 (**numerical**, same script).
- So the energy of a growing one-terrace nucleus is a random walk in $n$ with drift $-f\bar\Delta$ per site, started at $2E_w$. This is the kink-pair picture, obtained from the chain's own energy.

**The bound to prove.** The path from the state to the saddle keeps $\Delta E$ between 0 (rest) and $\Gamma$. For interval nuclei the energy depends on the two ends only, $\Delta E=2E_w+W_R(r)-W_L(l)$, so the question splits into two one-sided walks. A walk with drift $-\mu$ and variance $v^2$ per step that stays in a band of width $\Gamma$ for $n$ steps has probability of order $e^{-n/\xi}$ with $1/\xi=\mu^2/2v^2+\pi^2v^2/2\Gamma^2$ in the Brownian limit (standard, quoted from memory). That would give

$$P\big(\text{nucleus of at least }n\text{ sites}\big)\le C\,e^{-n/\xi_f},$$

with no reference to the avalanche that follows. **Open**; I did not attempt the proof.

### 4.2 Why new

- Closest: row D3 ("nuclei of several sites open"), row F5 (expansion in the coupling), row G4 (cut identity), and the one-path argument of `outer_flow.md` 5.3.
- The expansion counts sites order by order in $c$. This is not an expansion: it treats nuclei of any length at any coupling, as long as they have one terrace. The two-sided walk is the one-path argument made available for a nucleus with two ends.

### 4.3 First step, criterion, failure

**First step.** Three pages: the bound for interval nuclei with $G$ cut at nearest neighbours; then gaps, each of which costs two more ends. In parallel, the histogram of nucleus lengths from `code/cusp/nuc3.py` at $U=0.15$ and deeper against $e^{-n/\xi_f}$ with $\mu$ and $v^2$ measured in the same states; about 20 CPU-minutes.

**Criterion.** An exponential tail with a rate within a factor 2 of $\mu^2/2v^2+\pi^2v^2/2\Gamma^2$, the same for all avalanche sizes: for. A tail that flattens with the size of the avalanche: against.

**How it could fail.**

- Real nuclei are not intervals. `cusp_numerics.md` §9 found helper sites and gaps in 7 of 26 cases.
- Deep creep has several terraces. The form is still exact there, but the walk argument is not.
- The conditioning on rest is Problem A of the companion note in a new place: the increments $\delta F_j$ at a state at rest are not independent.

## 5. The nucleus from the response to a local displacement of the well

### 5.1 The idea

**Target gap.** Step 5, measured inside a dynamics code, where no saddle is available.

**The identity** (`matching_attempt.md` §4, **derived** there): $\partial w_i/\partial w_x=-\sigma^{(i)}_x/S_i^\ddagger$. Raise the well by $\varepsilon$ on a set $K$ of sites. Event $i$ then fires earlier by

$$\delta w_i=\varepsilon\,\varphi_i(K),\qquad\varphi_i(K)=\frac1{S_i^\ddagger}\sum_{x\in K}\sigma^{(i)}_x\in[0,1].$$

**The protocol (new).**

1. Two runs in the same disorder **and the same thermal noise**, one with the bump. With common noise the bumped copy stays ahead of the other at every site and time (`continuous_system.md` §2; `sandwich_attempt.md` §1 for one well ahead of the other), so each event can be matched.
2. The cross-correlator of the two force histories. Its second derivative is the single-history cusp split by the shifts:
$$-\partial_u^2C(u)\ \propto\ \sum_iS_i^2\,\delta\big(u-\varepsilon\varphi_i\big)+\text{smooth}.$$
   **Derived**, as in `driven_hierarchy.md` 7.1 with $\varepsilon\varphi_i$ in place of $s\,a$.
3. $K$ a comb: blocks of $b$ sites raised, blocks of $b$ not. A local nucleus gives two peaks, at 0 and $\varepsilon$. A nucleus spread over more than $2b$ gives one peak at $\varepsilon/2$. For a box-shaped nucleus of width $W\le b$ at a random position,
$$\mathrm{Var}\,\varphi=\frac14-\frac{W}{6b}$$
   (**derived**; elementary). Scanning $b$ gives the width of the nucleus weighted by $S^2$.

**Condition.** $s\ll\varepsilon\ll u_m$: the bump must exceed the thermal width, or common noise makes both copies fire together, and it must not change which avalanches occur. So it needs $g$ well below 0.1.

### 5.2 Why new, first step, criterion, failure

**Why new.** `matching_attempt.md` §4 names the observable and says it "can be measured without a saddle search". No protocol follows there. The common noise, the split cusp and the comb are the additions. It differs from the shift ratio of `driven_hierarchy.md` 7.3, which reads the volume and not the width.

**First step.** In a copy of `droplet2.c`, a well with a site-dependent offset; match events between the two runs as in `tworeso.py`; compare each shift with $\varepsilon\sum_K\sigma_x/S^\ddagger$ from the search. About an hour of work, minutes of CPU. Then the Langevin line at $L_m=6$ to 10.

**Criterion.** In the rule code: ratio 1 to four digits, as for the shift in $\Gamma$. In a dynamics code: $\mathrm{Var}\,\varphi$ against $b$ flat at $\frac14$ down to $b$ of a few $L_\Gamma$ is for; a fall that moves to larger $b$ as $L_m$ grows is against.

**How it could fail.**

- The condition on $g$ is the same window that limits rows E1 and E5. The stored Langevin runs have $g=0.27$ to 0.49 and do not meet it.
- It reads the width, and CGL's exponent needs a volume that grows. A nucleus could keep its width and grow in height.
- Not checked at all. For the cusp chain near threshold the identity is algebra: $\varphi_i(K)=(\kappa+m^2)\sum_{x\in K}G_{xi}$.

## 6. Forward-flux sampling of escapes for the Langevin line

### 6.1 The idea

**Target gap.** Steps 1 and 5 in the Langevin dynamics itself, at $\Gamma/T$ of 30 to 100. Row E1 has $\ln(1/v)\le10$, and "cannot get more"; row E5 "wastes its events at the temperatures that matter".

**Construction.**

- A window of 32 to 64 sites around a candidate, the rest held at the minimum.
- Order parameter $\lambda=\sum_i(u_i-u_i^{\min})_+$, the volume ahead. It is the coordinate that $dB/dw=-m^2S^\ddagger$ singles out.
- Interfaces $\lambda_0<\dots<\lambda_n$; rate $k=\Phi_0\prod_jP(\lambda_{j+1}\mid\lambda_j)$ from short Langevin runs. The cost grows as $B/T$, not as $e^{B/T}$.
- $S^\ddagger$ from the mean of $\lambda$ over the configurations with committor $\frac12$, or from $T\,\partial\ln k/\partial w$ at two well positions.
- Then the kinetic Monte Carlo of `STATUS.md` §11 (catalogue per window, exact fire times from $dB/dw$), with the avalanche itself run by plain Langevin steps.

### 6.2 Why new, first step, criterion, failure

**Why new.** Closest: row E6 (set events from the subset search) and the string or dimer search named in `strong_pinning_expansion.md` §4. Those find a saddle and then assume a rate. This samples the escape at the temperature of interest: no restriction to forward hops, no "each site once", no unit prefactors, and it works for a force that is not smooth. "Forward flux" does not occur in the archive in this sense.

**First step.** One window of 16 sites of the cusp chain near threshold, $B/T$ from 6 to 30, against $B=x^2/2G_0$, $S^\ddagger$ of Lemma 2, and the rate of Section 3 including its measured deficit. Half a day to write; minutes to run.

**Criterion.** $T\ln k$ against $1/T$ gives $B$ to 2 % and the slope in $w$ gives $S^\ddagger$ to 5 % at $B/T=30$: the method works and the build of the full code is justified. Otherwise not.

**How it could fail.**

- A window with several soft spots has several exits; the flux method then needs the exit distribution as well, at higher cost.
- The frozen boundary changes barriers by an amount that must be measured against the window size.
- A full run needs of order $10^5$ window evaluations. I estimate 8 hours on 2 cores; that estimate rests on nothing measured.
- Not checked at all.

## 7. Step 6 as zero-temperature chaos at depinning

### 7.1 The idea

**Target gap.** Step 6, and the specification of a field theory (row C7).

**Restatement (exact, given step 4).** Two thermal histories of the rule with random resolution are two copies of zero-temperature threshold dynamics whose thresholds differ by independent amounts of size $f_T$. That is the problem called chaos for pinned systems, at the depinning fixed point, in a moving well. `driven_hierarchy.md` §9 notes the kinship of the layers; it does not use the exponents.

**Two candidate growth laws for the difference of the copies (argued).**

- **Lever of the trigger.** One site's threshold moves the whole avalanche by $\delta/m^2$. Rounding over range grows as $\delta\,L^{2-\zeta}$. Length $\delta^{-\nu}$. To first order in $\delta$ this is exact: each jump moves by its own trigger's shift, and changes of the sequence cost a further factor of order $N$ or $g$.
- **Block average.** The mean of independent shifts over $L^d$ sites is $\delta L^{-d/2}$, against a threshold scale $L^{-(2-\zeta)}$. Growth as $\delta\,L^{(4-d-2\zeta)/2}$. Length $\delta^{-2/(4-d-2\zeta)}$: **4.0 for a line**.

So there is a fourth exponent in play, 4.0, beside 1.33, 2.0 and 5.4. It is what any treatment gives that lets the jitter act through its block average, that is, through a second cumulant.

- For a random-bond manifold at rest the same count gives $(\epsilon-4\zeta)/2$. The abstract of Duemmer and Le Doussal reports a growth exponent $0.083346(6)\,\epsilon$ for random bonds; $(1-4\times0.2083)/2=0.0834$. The match to three digits is my arithmetic on a number from an abstract. I have not read the paper.
- The stored clock runs exclude the block-average law for the two models where the rule is put in: the thermal length grows with powers 1.05 to 1.45 on the cusp chain and 1.65 in the hierarchical model, where the block average would give 2.5 to 4 and 9.3.

### 7.2 Why new, first step, criterion, failure

**Why new.** Reading the two papers is on the "not done" list. What is added: the identification of step 6 with chaos at depinning, the two growth laws with their numbers, the statement of which one a second-cumulant flow must give, and the comparison with stored data.

**First step.**

1. Read Duemmer and Le Doussal (arXiv:0709.1378) and Le Doussal (cond-mat/0505679) for three things only: the definition of their growth exponent; whether at zero temperature the layer grows by the lever or by the block average; what the passage on depinning states.
2. `cusp.c` mode 1 with a bounded, symmetric, quenched shift (uniform in $\pm\sigma$) in place of $\sigma\ln E$; 10 CPU-minutes. If $r(g)$ is the same function, the layer is fixed by one width, as row C12 says.

**Criterion.** A field theory of step 6 must give the eigenvalue $2-\zeta$ for the width of the mutual layer. One that gives $(4-d-2\zeta)/2$ has averaged the jitter and can be set aside. For the run: $r$ against $g$ within 0.05 of the Gumbel curve is for universality of the layer.

**How it could fail.**

- The papers may already contain this. I saw abstracts, through a tool that paraphrases.
- The lever law is exact only to first order. Section 1 is about what comes next.
- Not checked beyond the arithmetic.

## 8. Problems found in `proposals_worked.md`

Sections 2.2, 3.2, 3.4 and 4.1 were checked line by line and are sound. Two numbers elsewhere are overstated.

**1. Section 1.2 and the summary: "falls 7 to 12 %" is at matched speed, not matched force.** The first round asked for constant force. From the same raw runs, with the friction interpolated to the mean force of each pair (`chk_matched_force.py`):

| $f$ | $L_m=5$ | 10 | 20 | 40 | 82 | 82 over 10 |
|---|---|---|---|---|---|---|
| 0.105 | 7.76 | 8.82 | 8.00 | 7.54 | 7.28 | 0.83 |
| 0.115 | 9.19 | 10.11 | 9.62 | 8.88 | 8.63 | 0.85 |
| 0.125 | 10.79 | 11.64 | 10.89 | 10.29 | 10.01 | 0.86 |

(Friction $\times10^3$, $T=0.008$.) The fall from $L_m=10$ to 82 is **14 to 17 %**, not 7 to 12 %. From 40 to 82 it is 3 %. The friction is largest at $L_m\approx10$ and lower at 5. The conclusion against $L_m^{-0.57}$ (a ratio 0.30) is unchanged.

**2. Section 2.3: the error on the prefactor exponent, $p=1.4\pm0.4$.**

- The error is the scatter of four blocks of one window. At $f=0.105$ the four values are 1.07, 0.95, 1.38, 2.50.
- The design of the fit gives a standard deviation of $p$ of 12.1 times that of one $\ln v$ (`chk_prefactor.py`). With the note's own figure of 0.07 per point, and independent errors, that is $\pm0.85$.
- The note's own residual test says the same: with $p$ held at 0 the residual is 0.047 to 0.059, below 0.07.
- Dropping one temperature moves $p$ between 0.88 and 1.82.
- So $p=0$ is not excluded; $p=10$ is, by ten standard deviations either way. "$x$ between 0.75 and 1.4" should read: $x$ below about 1.6, lower end open. The errors of the five temperatures may be correlated, since they share the disorder; then the truth lies between the two error bars.
- The entry at $T=0.006$, $f=0.120$ of the table is an extrapolation: the highest force run at that temperature is 0.1176. At three of the five temperatures (0.006, 0.010, 0.014) the activation volume is the derivative of a parabola through three points, and the block errors (one is "$<0.01$") do not include that.

**3. Section 3.4: sound within its model; three remarks.**

- The count is not exactly $p_0\,\delta\,\ell^d$. In `ana1.out` the number of stops over $\delta\ell$ at $\delta=10^{-3}$ rises from 6.4 to 13.7 for extents 11 to 1346, about $\ell^{0.16}$. With that power the exponent 2.0 becomes $1/(4-d-0.16-2\zeta)=2.9$. The bound is sensitive to the count.
- It bounds the two-history spread, definition (b) of Section 1.1. It does not say so.
- In the hierarchical model the same worst case would give 4.6 and the stored logs show 1.65. So the worst case is not generic.

**4. Section 2.2: sound; two inputs are not stated.** "A fixed share of system-scale avalanches" needs the motion to be carried mostly by the largest avalanches, that is $\tau<2$. And F1 excludes CGL's regime only if their scale-dependent friction is $\partial f(m,v)/\partial v$; the note says this.

**5. Section 1.4: "all scales from $L_m=10$ up" is slightly too strong.** The argument shows that the scales from 14 to 115 cannot all be loaded by the well. It excludes $L_m\ge20$. It does not exclude the lowest scale by itself. The maximum of the friction near $L_m=10$ at matched force is what a crossover there would look like.

**Checked and found sound.** 3.2 (the inequality, its proof, both constants, the trade-off). 3.3 (the three spreads and the three stalls reproduce from $\psi'$ and harmonic numbers). 4.1 (Harris' inequality applies as stated, given padded blocks that do not overlap) and the inequality of 4.2(b).

**Not checked.** The reproduction of the stored runs in 1.1; the split of 1.3; all of Section 5 (not rerun; the classification of an Ornstein–Uhlenbeck force as random-field is right); 4.2(a) and (c).

## 9. What I read and did not read

- **In full:** `argument_and_approaches.md`, `STATUS.md`, `the_gap.md`, Note 38 in `MASTER.md`, the first-round proposals, `proposals_worked.md`, `sandwich_attempt.md`, `many_events_bound.md`, `continuous_system.md`, `driven_hierarchy.md`, `nucleus_locality.md`, `outer_flow.md`, `matching_attempt.md`, `series_bottlenecks.md`, `cusp_chain_proofs.md`, `cusp_numerics.md`, `hierarchical_model.md`, `droplet_brownian.md`, `continuum_nucleus.md`, `strong_pinning_expansion.md`, `flow_with_nucleus.md`, `literature.md`, `field_theory_derivation_spec.md`, `tbl_hierarchy.md`, `interacting_two_well.md`, `brownian_force_gamma.md`, `activated_friction_symmetry.md`.
- **First 45 lines only:** `kinetic_hierarchy_0d.md`, `driven_two_well.md`, `driven_layer.md`, `driven_flow.md`, `dynamic_layer_check.md`, `layer_from_avalanches.md`, `two_history_flow.md`, `erg_route1.md`.
- **Not read:** the three `cgl_numerical*.md`, `argument_clean.md`, `paper_creep_avalanche.md`.
- **Code read:** `cusp.c`, `kmc.c`, `dis.h`, `hier.py`, `run.py`, part of `ana1.py`; the outputs `ana0.out`, `ana1.out`, the hierarchical logs, the first round's `runs_*.out` and `ana_*.out`. **Not read:** `droplet*.c`, `ms.c`, `grule.c`, `creep.c`, `lang.c`, `nuc3.py`.
- **Novelty.** Each proposal was searched for in the notes by keyword (chaos, forward flux, lattice gas, union bound, second variable, local displacement of the well, and others). A keyword search can miss an idea stated in other words, most likely in the notes I did not read in full.
- **Literature.** Two arXiv abstract pages (0709.1378, cond-mat/0505679), through a fetch tool that returned paraphrases. No paper was read.

## 10. Errors and limits of this note

- The two-width run of Section 1.3 was designed to vary $N$ at fixed $g$ and cannot. Kept, with what it does show.
- The first form of the observable of Section 2 has no plateau. Kept as a first reading.
- A first set of background runs was killed with the shell; rerun, no result affected.
- Every numerical statement is one disorder realisation unless seeds are given. Three seeds were used in the two-width runs only.
- The leading rate of Section 3 is not confirmed to better than 35 %.
- Sections 5 and 6 are not checked. Section 7 is checked for arithmetic only.
- I did not extrapolate any measured power to an exponent of the thermal length.

## Files

- `new_proposals.md`: this note.
- Scripts and outputs are in `/home/claude/work/new_proposals/`, copied to `code/new_proposals/`:
  - `hier_two_var.py`, `.out`: Section 1.3, hierarchical logs.
  - `breakup_two_var.py`, `.out`: Section 1.3, break-up table.
  - `lam/`: `cusp_lam.c` (two-width clock), `cusp_orig.c` and `dis.h` (copies), `jobs.sh`, `calib.py`, `ana_lam.py`, `ana_lam.out`, the run files `r_*.cl` and `z_*.sum`.
  - `xi/`: `kmc_xi.c` (snapshots added to a copy of `kmc.c`), `ana_xi.py`, `ana_xi.out`, raw `x_T*.out`.
  - `ou/`: `ouexit.c`, `ou_all.out`.
  - `chk_latticegas.py`, `chk_matched_force.py`, `chk_prefactor.py` and their `.out`.

Nothing in the archive, in `proposals_worked.md` or in the first round's work directories is changed.
