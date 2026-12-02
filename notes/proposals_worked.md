# The five proposals, worked: what closes, what does not

25–26 November 2026. Written by Claude. A companion to `Proposals_for_Progress_on_the_Thermal_Avalanche_Length.md` and to `MASTER.md`. Each statement is marked **exact**, **proved**, **derived** (here, checked by nobody else), **numerical**, **argued** or **open**, as in the archive.

Nobody has checked this note.

**What I read.** Of `MASTER.md`: notes 1 to 4 (to line 819) and note 38, in full. From the separate files: `series_bottlenecks.md`, `cusp_chain_proofs.md`, `cusp_numerics.md`, `nucleus_locality.md` in full; `outer_flow.md` Section 5; `literature.md` Section 3; the codes `kmc.c`, `droplet2.c`, `creep.c` and their job files and outputs. I did not read the other notes. Where I lean on one of them I say so and cite the summary row of note 1.

## 0. Summary

**The gap is not closed.** $\ell_{av}\le C\,T^{-\nu}$ is still not derived. What changed:

| # | Proposal | Outcome | Level |
|---|---|---|---|
| 1 | Matched-force rerun of `kmc.c` | Done, at matched speed. The rise of the friction with scale is gone: it **falls 7 to 12 %** from $L_m=10$ to 82 and is flat within 2 % from 40 to 163. At matched force the fall is 13 to 17 %, and 3 % from 40 to 82 (added after the second-round check, Section 8). Three disorder realisations agree. The cause of the rise is identified, and it is not quite the one proposed (Section 1). **But every stored scale lies above the thermal length, so neither the stored runs nor the rerun test the fork.** | numerical |
| 1′ | (mine) Temperature scan at fixed force | The macroscopic activation volume changes by 13 to 21 % when $T$ falls by a factor 2.33. The creep law holds with a prefactor $T^{-p}$, $p\approx1.4$ with an error between 0.4 and 0.85; $p=10$ is excluded, $p=0$ is not (Section 2.3). This is proposal 4.3 done on the chain instead of the Langevin line. | numerical |
| 1″ | (mine) The friction, integrated over $\Gamma$ | The friction at any scale integrates to a difference of forces. So it cannot exceed the macroscopic one by a factor that grows as $T\to0$, and it cannot vanish with scale unless the creep force stops depending on $\Gamma$. **Step 5, in the size-weighted harmonic form that enters the friction, is equivalent to the creep law holding in the order "$T\to0$ first".** (Section 2) | exact identity; the equivalence is derived |
| 2 | Cramér–Rao against Paley–Zygmund | The dichotomy is correct, and true for **any** network by a one-line argument. **It does not bypass step 6**: a chain of small precursors satisfies it and leaves the bulk sharp and narrowed. A counting bound does replace step 6 for one purpose: for a line it gives $\ell_{av}\lesssim T^{-2}$, which excludes $\nu/\beta$ (Section 3). | inequality and variance bound proved within the network model, sampled; the step from the bound to a length is argued |
| 3 | Local-rest orthant, sub-plateaus | The conditioning step can be made rigorous (Harris' inequality). The two quantitative claims do not follow: truncated pieces need not lie in their local basins, and the threshold $\Theta$ of a wide block grows as $\sqrt k$, so "choose $k$ large" gains nothing (Section 4). | one lemma proved; the rest open |
| 4.1 | Short-range disorder | An Ornstein–Uhlenbeck **force** is the random-field class ($\theta=1$), not $\theta=\frac13$. Run with the exact search: the nucleus is local on all three counts, as for Brownian forces (Section 5). | numerical; nuclei of two sites |
| 4.2, 5 | Random-resolution run; compound-Poisson closure; literature | Not done (Section 6). | — |

**The reading I would now give the problem** (Section 7). "Does the friction fall with scale" is not a separate question. Upward the friction is bounded exactly. Downward it is the creep law in the order "$T\to0$ first", hypothesis (H) of Section 2, which is not proved. What is left beyond (H) for the upper bound is the *fluctuation* side: how much the timing of the bulk of an avalanche can narrow. Narrowing needs precursors in series, and their number is a zero-temperature property of depinning.

## 1. Proposal 1: the rise of the friction in `kmc.c`

### 1.1 What was run

`code/cusp/kmc.c` unchanged, compiled with spacings in $[0.5,1.5]$. The stored runs are reproduced digit for digit with disorder seed 11 and noise seed 1 (checked on two of them). New runs:

- $T=0.008$: six scales, $L_m=5$ to 163, each at the eight **well speeds** of the stored runs. $L_m=163$ was queued at the five fastest speeds only. Three long runs were cut for time: $L_m=40$ and 82 at the slowest speed, and $L_m=163$ at $v=8\times10^{-5}$.
- $T=0.012$: $L_m=10,20,40$ at the two speeds of the stored $L_m=82$ pair.
- Disorder seeds 12 and 13 at one pair of speeds, four scales.
- A temperature scan at $L_m=40$ (Section 2.3).

About $1.7\times10^9$ events in all. Outputs and scripts: `code/proposals/kmc/`.

### 1.2 Result

Friction $F=\partial f/\partial\ln v$ from two speeds a factor 10 apart, $\times10^3$, block errors as in `kmc_ana.py`.

**$T=0.008$, matched well speed** (new):

| pair of speeds | $L_m=10$ | 20 | 40 | 82 | 163 | 82 over 10 |
|---|---|---|---|---|---|---|
| $2.0\times10^{-5}$, $2.0\times10^{-4}$ | $8.16\pm0.18$ | $7.54\pm0.09$ | $7.38\pm0.08$ | $7.27\pm0.13$ | | 0.89 |
| $8.0\times10^{-5}$, $8.0\times10^{-4}$ | $9.60\pm0.12$ | $9.43\pm0.11$ | $8.90\pm0.05$ | $8.79\pm0.04$ | | 0.92 |
| $3.3\times10^{-4}$, $3.3\times10^{-3}$ | $11.89\pm0.16$ | $11.35\pm0.05$ | $10.95\pm0.07$ | $10.74\pm0.02$ | $10.78\pm0.04$ | 0.90 |
| stored: fixed rate of fall of margins | 6.85 | 7.54 | 8.90 | 10.74 | | 1.57 |

- Seeds 11, 12, 13 at the third pair: 82 over 10 is 0.90, 0.92, 0.88.
- $T=0.012$ at $v=10^{-4},10^{-3}$: $9.46\pm0.15$, $8.73\pm0.13$, $8.82\pm0.07$, $8.79\pm0.09$. Ratio 0.93. Stored: 1.78.
- Fitted powers of $F$ against $L_m$: $-0.03$ to $-0.05$. CGL's exponent needs $-0.57$, a ratio of 0.30.
- **At matched force** (the same runs interpolated in $\ln v$; added after the second-round check): 82 over 10 is 0.83 to 0.87 at $f=0.105$ to 0.125, and 82 over 40 is 0.97. The friction is largest near $L_m=10$ and lower again at 5.

**Against the criterion fixed beforehand** (flat within errors, or falling as $L_m^{-0.57}$): the fall is excluded; flat holds from $L_m=40$ at $T=0.008$ and from 20 at $T=0.012$; between 10 and 40 there is an 8 to 12 % decrease that converges.

### 1.3 Why the stored runs rose

The proposals note says the force drifted because $U$ was held fixed. That is right, and the mechanism can be made exact.

- The stored runs fix $m^2v$, the rate at which margins fall. From $L_m=10$ to 82 the well speed $v$ then grows by a factor 65.
- **The force follows $v$, not $m^2v$** (numerical). At fixed $v$ the force lies below its value at $L_m=82$ by 0.002 to 0.007 at $L_m=10$, by 0.001 to 0.003 at 20 and by 0.0004 to 0.0013 at 40, and above it by 0.0004 to 0.0007 at 163 (seven speeds; the larger values at the lower speeds). The differences roughly halve with each doubling: a finite-size correction that converges.
- Of the rise of the force from 0.081 to 0.118, **86 % is the dependence on speed at fixed scale** and 14 % the dependence on scale at fixed speed. (This split is an identity; the numbers are measured.)
- The friction rises with the force at every scale, because the nucleus shrinks. So comparing scales at fixed $m^2v$ compares different forces. That is the "artificial" rise.

### 1.4 What this does to the test

**It removes it.** In the avalanche regime a trigger's barrier falls at the rate $m^2S^\ddagger v$, so the force is a function of $T\ln(1/m^2v)$ and, at fixed $v$, changes with scale by $A\,F_{el}(L_m)-2F$ per $e$-fold (`flow_with_nucleus.md`, row C5 of note 1). Measured: $+0.005$ falling to $+0.0007$ per $e$-fold, against $2F$ between 0.015 and 0.024. In the avalanche regime that would need $A\,F_{el}(L_m)$ to stay within 5 to 35 % of $2F$ from $L_m\approx14$ to 115, where $F_{el}$ itself falls by a factor of about 5. That is not credible. So:

> all scales from $L_m=20$ up, and probably 10, are **beyond** the length at which the force stops depending on the well, at both temperatures. The friction measured there is the macroscopic one, at every scale, by construction.

- The window between the nucleus (1.3 to 2.5 sites) and that length is at most about a decade. `kmc.c` cannot widen it: at $T=0.006$ the slowest run already wastes 470 events per net hop.
- **The matched-force check of the proposals note** (1.17 against 1.37, "17 % over a factor 8 in $L_m$") compares two temperatures as well as two scales. It is sound as a statement that the macroscopic activation volume depends weakly on $T$. It is not a test of scale dependence inside the avalanche regime.
- Step 2 of the proposed protocol (lower $T$ until $g<1$ at $L_m=82$) needs $T$ lower by a factor of 5 or more at the same force. That is the set-event Monte Carlo of `STATUS.md` §11, which is not built.

## 2. The friction integrated over $\Gamma$

### 2.1 An identity

For any scale $m$, temperature $T$ and speeds $v_2<v_1$:

$$\int_{\ln v_2}^{\ln v_1}\frac{\partial f(m,v,T)}{\partial\ln v}\,d\ln v=f(m,v_1,T)-f(m,v_2,T)\ \le\ f_{\max}.$$

**Exact**, and trivial: the force is bounded (by the largest pinning force plus $\eta v$).

In the rule at resolution $\Gamma$, with $\varphi_m(\Gamma)=\frac1{NW}\sum_{\rm activated}S_i/S_i^\ddagger$ the right-hand side of step 3:

$$\int_{\Gamma_1}^{\Gamma_2}\varphi_m\,d\Gamma\ \le\ f(\Gamma_1,m)-f(\Gamma_2,m),$$

with equality when $f(\cdot,m)$ has no jumps in $\Gamma$. **Exact** as an inequality ($f$ is non-increasing in $\Gamma$ by Theorem A). The equality is **numerical**: the two sides agree to 0.05 % on the ring of 16, rearrangements included (`nucleus_locality.md` 3.2).

### 2.2 Two consequences

**F1. A ceiling at every scale (exact).** Averaged over any window of $\ln v$, the friction at scale $m$ exceeds the macroscopic friction by at most

$$\frac{\langle F(m)\rangle}{\langle F_\infty\rangle}=\frac{f(m,v_1)-f(m,v_2)}{f_\infty(v_1)-f_\infty(v_2)}\ \le\ \frac{f_{\max}}{f_\infty(v_1)-f_\infty(v_2)} .$$

Over the window in which the macroscopic force halves this is $2f_{\max}/f$, a number that does not depend on $T$.

- CGL's regime has the friction between nucleus and $R_V$ larger than the macroscopic one by $(R_V/L)^{2-z}$, with $R_V/R_T$ growing without bound as $T\to0$ at fixed force. **If the scale-dependent friction is the measurable $\partial f(m,v)/\partial v$ (`STATUS.md` §2, item 3), that regime cannot exist below some temperature.** It needs no lemma on nuclei.
- This is the averaged form of the sandwich bound, without its conditions. It agrees with what version B found: once the exact relation is imposed the friction is constant above the nucleus.
- It says nothing about a friction defined otherwise. CGL's $\eta_l$ violates the exact relation in their own equations (row B1), so it is not this quantity.

**F2. A floor, given the creep law (derived).** Suppose

> **(H)** as $m\to0$ the force of the rule converges, $f(\Gamma,m)\to f_\infty(\Gamma)$, and $f_\infty(\Gamma_1)>f_\infty(\Gamma_2)$.

Then the window mean of $\varphi_m$ tends to $D=[f_\infty(\Gamma_1)-f_\infty(\Gamma_2)]/(\Gamma_2-\Gamma_1)>0$ (given the equality above). With $1/S^\ddagger\le2F_p/\Gamma$ (the third lemma of `STATUS.md` §2, item 5), at any $\Gamma$ where $\varphi_m\ge D$:

$$\text{share of the motion in activated avalanches with }S^\ddagger\le\frac2D\ \ \ge\ \frac{D\,\Gamma}{4F_p}.$$

*Proof.* Let $p$ be that share. Then $\varphi_m\le p\cdot2F_p/\Gamma+(1-p)D/2$. $\square$

- The motion is carried mostly by the largest avalanches. So a fixed share of **system-scale** avalanches has a nucleus bounded by $2/D$, whatever $m$. (This uses $\tau<2$.)
- **Conversely**, if nuclei grew as a power of the avalanche at every $\Gamma$ in the window, $\varphi_m\to0$ and $f_\infty$ would not depend on $\Gamma$ there: no creep law in this order of limits.

So step 5, in the form that enters the friction, is **equivalent to (H)**. This is a reduction, not a proof.

- (H) is the creep law with the limits taken as in step 1. It holds exactly for the cusp chain near threshold (Theorem 1) and in mean field (row C10).
- It is a statement about a force, not about saddles. It can be tested with the existing rule codes by running two values of $\Gamma$ at several $m$. The stored numbers that already bear on it: $\langle1/S^\ddagger\rangle$ is 0.401 and 0.404 at $m^2=0.02$ and 0.005 (`ana2.out`).
- It is weaker than the conjecture of `the_gap.md`: a share of avalanches, not a tail for every avalanche.

### 2.3 The macroscopic version, measured

Above the thermal length the same identity reads $F_\infty/T=$ the size-weighted mean of $1/S^\ddagger$ over thermal avalanches (**argued**, by step 4). If nuclei grew with the extent of the avalanche up to $\ell_{av}(T)$, the macroscopic activation volume $T/F_\infty$ at fixed force would grow as $T$ falls, as $\ell_{av}(T)^{2-z}$. The creep law with a barrier $U(f)$ independent of $T$ says it does not. **This needs no window of scales.**

`kmc.c`, $L_m=40$, seed 11, three to seven speeds per temperature; force interpolated in $\ln v$ (`ana_tscan.py`).

| $T$ | $S^\ddagger$ at $f=0.105$ | 0.110 | 0.115 | 0.120 |
|---|---|---|---|---|
| 0.006 | $1.05\pm0.02$ | $1.00$ ($\pm<0.01$) | $0.95\pm0.01$ | $0.91\pm0.03$ (extrapolated) |
| 0.008 | $1.06\pm0.02$ | $0.95\pm0.03$ | $0.90\pm0.01$ | $0.84\pm0.01$ |
| 0.010 | $1.00\pm0.03$ | $0.93\pm0.02$ | $0.87\pm0.02$ | $0.80\pm0.02$ |
| 0.012 | $1.01\pm0.01$ | $0.93\pm0.01$ | $0.85\pm0.01$ | $0.76\pm0.01$ |
| 0.014 | $0.93\pm0.02$ | $0.87\pm0.01$ | $0.81\pm0.01$ | $0.75\pm0.01$ |

- **Change over a factor 2.33 in $T$: $+13$ to $+21$ %** as $T$ falls, at these four forces. Growth as $\ell_{av}^{0.57}$ would give $+90$ % if $\ell_{av}\sim T^{-1.33}$ and a factor 14 if $\ell_{av}\sim T^{-5.4}$.
- At lower force the sign is the other way: near $f=0.09$ the pairs at matched speed give 1.36 at $T=0.012$ against 1.17 to 1.23 at $T=0.008$. So: $\pm15$ %, no systematic growth.
- The value, 0.75 to 1.06, is the activation volume of the exact nuclei at a comparable depth (0.76 to 0.96 at $U=0.06$, `cusp_numerics.md` §10; the barrier fitted here is 0.06 to 0.09).
- **Arrhenius.** $\ln v$ at fixed force against $1/T$ is straight to 0.05 to 0.08. Fitting $\ln v=c-U/T-p\ln T$: $p=1.47\pm0.35$, $1.57\pm0.29$, $1.41\pm0.22$, $1.27\pm0.11$ at the four forces; 0.9 to 1.7 when one end temperature is dropped. With $p$ held at 0, 2, 10 the r.m.s. residual is 0.05, 0.02, 0.31, against a statistical error of about 0.07. So the residuals do not exclude $p=0$; they exclude $p=10$, by about ten standard deviations. The errors quoted are the scatter of four blocks of one window. For independent errors of 0.07 per temperature the fit gives $\pm0.85$ on $p$.
- **Reading (argued).** By the counting of Purrello, Kolton and Jagla the prefactor is $T^{-2x+1/\alpha}$ with $x$ the exponent of the thermal length. $p\approx1.4$ gives $x$ of 0.95 to 1.2 for $\alpha$ between 1 and 2. With the wider error: $x$ below about 1.6, lower end open. This chain's $\nu$ is 1.05 to 1.33. An exponent of 5.4 would give $p\approx10$.

**Limits.** One chain, nuclei of one to two sites, a factor 2.33 in $T$, thermal avalanches at most a few nuclei long. The block errors are within one realisation. At $T=0.014$ the barrier is only $5T$. The prefactor reading rests on a counting argument made for a threshold model.

## 3. Proposal 2: the dichotomy

### 3.1 It is correct, with one constant to change

- Case 2 is right as written: $\mathbb E R^2\le\rho^2+\rho$, Paley–Zygmund gives $\frac1{20}$, and the stall is at least $s\ln\frac98=0.118\,s$ with probability at least 0.032. Sampled: 0.67 to 0.86 (`timing_checks.out`).
- Case 1: at $\rho\to\frac14$ the bound of Theorem 3 is $1-\frac14\ln5=0.598$, not above 0.60. Write $0.597\,s$.

### 3.2 It holds for any network (proved)

Let $X_1$ be the position at which the trigger fires and $X_n\ge X_1$ that of any later step; $D=X_n-X_1$. Take two thermal histories from the same state. Then $X_1^a-X_1^b$ is logistic with scale $s_1$, the trigger's width, and

$$P\big(|X_n^a-X_n^b|\ge\tfrac12s_1\big)+2\,P\big(D\ge\tfrac12s_1\big)\ \ge\ \frac2{1+e}=0.538,\qquad\mathrm{SD}(X_n)+\mathrm{SD}(D)\ \ge\ \frac\pi{\sqrt6}\,s_1 .$$

*Proof.* $X_1=X_n-D$ in each history. If $|X_n^a-X_n^b|<\frac12s_1$ and both $D$ are below $\frac12s_1$, then $|X_1^a-X_1^b|<s_1$, which has probability $1-2/(1+e)$. The second form is the triangle inequality in $L^2$. $\square$

- **Nothing is assumed about what follows the trigger**: no series structure, no equal widths, no independence, steps may go back and forth.
- So either the end of the avalanche is spread by $\frac12s_1$ with probability 0.27, or the avalanche lasts $\frac12s_1$ with probability 0.13. Better constants than the dichotomy, and its "next step" (unequal widths, parallel dependencies) is covered.
- Sampled on series, layered "all needed" and "any suffices" networks and unequal widths: the left side is 0.75 to 2.7; no violation.
- **A trade-off (derived, equal widths, one trigger).** $e^{X_n/s}=E_1+A$ with $A\ge0$ independent of $E_1$; then $D=-s\ln(\text{trigger's share})$, and Theorem 3 with Jensen gives $\mathbb E\,D\ge s\ln\big(s/\mathrm{SD}(X_n)\big)$. Narrowing by a factor $r$ costs a stall of at least $s\ln(1/r)$. It fails when a later step is narrower than the trigger (one sampled case: 0.76 against 0.79).

### 3.3 It does not bypass step 6

**Counter-example.** A chain of $k-1$ small precursors with overshoot below $f_T$, then the bulk. Sampled for $k=5,20,100$:

- the bulk fires in one piece, at $X_k$;
- its spread between histories is $s\sqrt{\psi'(k)}$: 0.47, 0.23, 0.10 of $s$;
- the "stall" is the wait between the first precursor and the bulk, $\mathbb E D=2.1$, 3.5, 5.2 $s$.

The dichotomy is satisfied by the stall, and the bulk is coherent and narrow. A stall of $s\ln k$ before the bulk is not a break-up of the bulk. For the upper bound one needs the number of precursors **in series before the bulk** not to grow too fast with the extent. That is step 6 again: the large-argument behaviour of the function $\rho(\delta\,\ell^{1/\nu})$ of `cusp_numerics.md` §2, which was measured only up to argument 0.1 to 1.

### 3.4 What does replace step 6, for a line

**Proposition (proved within the network model of `cusp_chain_proofs.md` §5; equal widths, one trigger).** Let step $k$ have weight $c_k=e^{-y_k/f_T}$. For any $\varepsilon\le1$ let $N_\varepsilon$ be the number of steps other than the trigger with $c_k\ge\varepsilon$, and $\rho_\varepsilon$ the sum of the weights below $\varepsilon$. Then for every step $n$

$$\mathrm{Var}(X_n)\ \ge\ s^2\,\frac{\big[1-\rho_\varepsilon\ln(1+1/\rho_\varepsilon)\big]^2}{1+N_\varepsilon}.$$

*Proof.* Take $K$ = the trigger and the steps with $c_k\ge\varepsilon$ in Theorem 3. The shares sum to one (Lemma 5). The shares outside $K$ sum to at most $R_\varepsilon/(E_1+R_\varepsilon)$, with $R_\varepsilon=\sum_{c_k<\varepsilon}c_kE_k$ independent of $E_1$ and of mean $\rho_\varepsilon$; its mean is at most $\rho_\varepsilon\ln(1+1/\rho_\varepsilon)$ by the estimate already used in Theorem 3. $\square$

**With the count of near-threshold stops** ($p_0\,y\,n_{\rm cov}$ steps with overshoot below $y$; measured, $p_0\approx7$): put $N=p_0f_Tn_{\rm cov}$ and $\varepsilon=1/4N$. Then

$$\mathrm{SD}(X_n)\ \ge\ \frac{0.598\,s}{\sqrt{1+N\ln4N}} .$$

- This counts **every** near-threshold stop as if it were in series before step $n$. It is the worst case.
- **Caution (from the second-round check; not verified by me).** In `ana1.out` the count at $\delta=10^{-3}$ grows as about $\ell^{1.16}$, not $\ell$. The exponent below then becomes about 2.9, still under 5.4. And the bound is on the two-history spread; the length of the piece between activated waits is a different definition (`new_proposals.md` §1).
- Sampled with all stops in series, $N=\frac14$ to 256: the true variance is $s^2/2N$ at large $N$; the bound is below it by a factor 1.8 to 10 and never violated.
- **Consequence (argued, as in `series_bottlenecks.md` §4).** A coherent avalanche of extent $\ell$ needs a spread below $u(\ell)$ in a well with $L_m=\ell$, where $s=f_T\ell^2/c$. With $N=p_0f_T\ell^d$ this fails beyond

$$\ell\ \sim\ f_T^{-1/(4-d-2\zeta)}\quad\text{(logarithm aside)}.$$

  For a line with $\zeta=1.25$ the exponent is **2.0**: above $\nu=1.33$, below $\nu/\beta=5.4$.
- So for a line, excluding $\nu/\beta$ needs comparable activation volumes for the near-threshold steps and a finite $p_0$. **It does not need the scaling form of the break-up.** Reaching $\nu$ itself does.
- In two dimensions the same count gives 2.0 against $\nu/\beta\approx1.3$: no use there.

## 4. Proposal 3: the window lemma with local rest

### 4.1 What can be proved: the conditioning

Take $M$ disjoint blocks with slabs at levels $a_j\ge0$, and the coordinates $\Xi_1,\dots,\Xi_M$ of Lemma 3. They are independent standard Gaussians, independent of $X^\perp$.

**Lemma (Harris; proved).** Given $X^\perp$, let $U$ be the set of $\Xi$ at which the state is at rest and $O=\prod_m[\Theta_m^{\rm loc},\infty)$ the set at which each block is at rest locally. Let $A$ be any event of the form "the basin contains a configuration of a fixed set". Then

$$P_0\big(A\mid X^\perp,\ \text{rest}\big)\ \le\ P_0\big(A\mid X^\perp,\ \text{local rest in every block}\big).$$

*Proof.* $U$ is an up-set (Lemma 2, part 2, coordinate by coordinate) and $U\subset O$. Local rest of block $m$ involves $\Xi_m$ only, because $G_{m'}$ vanishes on configurations that are zero on block $m'$. The basin shrinks as any $\Xi_m$ grows, so $A$ is a down-set. A Gaussian restricted to the product set $O$ is a product measure; Harris' inequality gives $\gamma_O(A\cap U)\le\gamma_O(A)\,\gamma_O(U)$. $\square$

This is the step "global rest implies an orthant constraint" done properly: the normalisation $P_0(R_\varepsilon)$ cancels, as in Corollary 2. With rest relaxed to $\Delta E\ge-\varepsilon$ on both sides the statement and its proof are unchanged. It is what the proposal needs and did not have.

**Conditional bound (proved).** If every crossing configuration $\delta$ in the basin satisfies (T): its pieces lie in the local basins and $\Delta E[\delta]\ge\sum_m\Delta E[\delta^{(m)}]-\kappa$, then crossing all $M$ slabs at rest has conditional probability at most

$$P\Big(\sum_mQ_m\,e_m\le\Gamma+\kappa\Big),\qquad e_m=\Xi_m-\Theta_m^{\rm loc}\ \text{given}\ \Xi_m\ge\Theta_m^{\rm loc},\ \text{independent}.$$

### 4.2 Why the two quantitative claims do not follow

**(a) Truncation (T) is not a check, it is the problem.** By the cut identity a piece of a collective nucleus costs more alone than attached, by the elastic energy of the cut. With hard cuts that is $c\,\sigma_a\sigma_b\approx L_\Gamma\Gamma$ for a plateau of height $u_\Gamma$. With ramps it is of order $\Gamma$ per cut, which is the whole budget. A piece that passes only with its neighbours' pull is exactly a collective nucleus, and (T) excludes it by assumption.

**(b) The threshold of a wide block is not of order one (the inequality is proved; the orders of magnitude hold under the product law of 4.1 with bounded $\theta_j$, and are argued for the stationary state).** Split a block of width $kL_\Gamma$ into $k$ sub-blocks with coordinates $\xi_j$, so $\Xi=k^{-1/2}\sum_j\xi_j$. Lowering $\Xi$ at fixed $X^\perp$ lowers every $\xi_j$ by the same amount over $\sqrt k$. Local rest of the block needs $\xi_j\ge\theta_j$ for all $j$. Hence

$$\Xi-\Theta^{\rm loc}\ \le\ \sqrt k\,\min_j(\xi_j-\theta_j)=O(k^{-1/2}),\qquad\Theta^{\rm loc}\approx\Xi\approx\sqrt k\ \mathbb E[\xi_j\mid\text{rest}] .$$

- So for a wide block $\Theta$ grows as $\sqrt k$ and the excess is of order $k^{-1/2}$, the same order as the ramp cost $\alpha$.
- Step 5 of Section 3.1 of the proposals note ("choose $k$ large enough that $\alpha$ is below the conditional mean") compares two numbers that scale the same way. The bound is exponential in $M$ only if (ramp cost) $\times\,\Theta/Q<1/e$, a condition on pure numbers that no choice of $k$ improves.
- The same holds for the sub-plateaus of Section 3.2: the window gives each one an energy of order $E_H$, which is what the ramps give back.

**(c) What this says about Problem A.** $\Theta$ can stay bounded only for a block and slab of natural aspect ratio. For anything wider it must grow, and that growth *is* the mean effect of rest of `the_gap.md` §8: $\mathbb E[\Xi\mid\text{rest}]\propto\sqrt k$ means a mean energy proportional to the width. The window then constrains nothing ($1-\rho_W(\Theta)\approx e^{-W\Theta}$). A proof has to bound the energy of a wide shape from below by a sum over natural blocks, and the localisation error of any such sum is one natural energy per cut.

**What is left of proposal 3.** The Harris lemma, and a sharper statement of why no parameter separates the scales. For flat nuclei the heuristic of the proposals note is right in outcome: a flat shape of width $\ell$ at height $H$ costs about $(\ell/\ell_H)E_H=(\ell/L_\Gamma)(H/u_\Gamma)^{4/3}\Gamma$ on average, with a fluctuation smaller by $(\ell/\ell_H)^{-1/2}$. **Argued**; not proved.

## 5. Proposal 4.1: short-range disorder

**A correction first.** A force with a finite correlation length in $u$ (Ornstein–Uhlenbeck) is the **random-field** class: $\zeta_{eq}=1$, $\theta=1$ for a line, and the condition of `outer_flow.md` 5.2 is $p(b)=o(b)$. The case $\theta=\frac13$, $p(b)=o(b^4)$, is a short-range **potential** (random bond). The proposals note asks for the second and describes the first.

**Run.** `droplet2.c` with one line changed: an independent Gaussian force in every grid cell, r.m.s. 1.58, grid 0.2, $\Gamma=1$ (`code/proposals/rf/droplet2rf.c`). The unchanged build reproduces the stored `rA_N4.out`. Exact search, same batches as `batchA.sh` and `batchB.sh`.

| ring | activated | mean $S^\ddagger$ | $\langle1/S^\ddagger\rangle$ | sites above a tenth |
|---|---|---|---|---|
| 4 | 15324 | $2.90\pm0.02$ | 0.598 | 2.11 |
| 6 | 7732 | $3.08\pm0.02$ | 0.586 | 2.17 |
| 16, window 5 | 8171 | $3.06\pm0.02$ | 0.586 | 2.15 |
| 32, window 5 | 9231 | $3.03\pm0.02$ | 0.588 | 2.15 |
| 16, window 5, $m^2=0.005$ | 3125 | $2.91\pm0.04$ | 0.600 | 2.09 |

Mean $S^\ddagger$ by avalanche size, in units of the run's mean, $x=S/\langle S^\ddagger\rangle$:

| run | $x<3$ | 3–10 | 10–30 | 30–100 | $>100$ | slope for $x>10$ |
|---|---|---|---|---|---|---|
| ring 32 | 0.77 | 1.11 | 1.06 | 1.03 | | $-0.02\pm0.02$ |
| ring 16, $m^2=0.005$ | 0.75 | 1.11 | 1.05 | 1.03 | 0.97 | $-0.03\pm0.02$ |

- **Local on the three counts of `droplet_brownian.md`:** ring size (6, 16, 32 agree to 2 %), well strength (5 %), avalanche size (no growth above $x=3$; growth as $\ell^{0.57}$ is a slope of 0.25 in $S$).
- The positive slope over all sizes (0.10) comes from the first bin, where the avalanche is hardly larger than its nucleus. The stored Brownian runs show the same when binned.
- **Weight.** Nuclei of two sites; wells of 3 to 6 sites; a window of 5. This is the first test outside Brownian forces, not a test at deep creep. The random-bond case and wider nuclei need `ms.c`.

## 6. Not done

- **4.2, two histories by random resolution.** Needs the exact search ported and driven; not attempted.
- **5.1, compound-Poisson closure.** Not attempted. A caution from rows C8 and C11 of note 1 (I did not read `driven_hierarchy.md`): the hierarchy `(M)` is solved by the event form for *any* set of events, so substituting the generating functional should return an identity, not a flow. The flow in $m$ needs the merger and conversion rules, which "do not close" for the line. I would expect the substitution to reproduce that statement.
- **5.2, the two papers.** Not read.
- **Problem A, numerical diagnostic** (proposal 3.3). Not run. By 4.2(b) the quantity to histogram is $\Theta^{\rm loc}$ against block width, and the prediction is growth as $\sqrt k$.

## 7. Where the problem stands after this

| Step | Before | Now |
|---|---|---|
| 5, as it enters the friction | conjecture | equivalent to (H): the creep force at fixed $\Gamma$ has a limit that depends on $\Gamma$ (derived). Ceiling on the friction at every scale: exact. |
| 5, for every avalanche | conjecture | unchanged. One more model (random field, exact search). |
| 6 | argued | for a line, not needed to exclude $\nu/\beta$ given equal widths and $p_0$ (variance bound proved in the network model; the step to the length argued). Needed for $\nu$. The dichotomy does not replace it. |
| the fork in `kmc.c` | "rise unexplained" | explained; the runs are above the thermal length and do not test it. |

**What I would do next, in order.**

1. **Test (H) directly.** Two values of $\Gamma$, four or five values of $m$, in `droplet2.c` and `ms.c`: does $f(\Gamma_1,m)-f(\Gamma_2,m)$ converge to a non-zero limit? Cheap, and it replaces the search for large nuclei by a measurement of a force.
2. **Precursors at large argument.** In `cusp.c` mode 0, count the bottlenecks that precede half the mass, for $\delta\,\ell^{1/\nu}$ from 1 to 30. If that number grows more slowly than the square of the argument, the bulk decorrelates at $f_T^{-\nu}$ (Section 3.3).
3. **Widen the temperature scan** to a factor 4 with a second realisation, and repeat it on the Langevin line. The prefactor exponent is the cheapest direct reading of the thermal-length exponent available.
4. **Set-event Monte Carlo** only if a test inside the window is still wanted after 1 to 3.

## 8. Errors and limits

- **Corrected after an independent check by a second instance** (`new_proposals.md` §8): the fall of the friction at matched force (13 to 17 %, against 7 to 12 % at matched speed); the error on $p$, which I understated; the entry at $T=0.006$, $f=0.120$, which is an extrapolation; and Section 1.4, which holds from $L_m=20$. I recomputed the first two from the raw runs and they stand.
- I first read the stored table as "the force is one function of $v$". It is so only to 5 %; the remainder is a finite-size term that converges. The statement in 1.3 is the corrected one.
- A job that was to wait for another never started because the wait matched its own command line. Rerun; no result affected.
- The block errors everywhere are four blocks of one window. Three seeds were run for one pair of speeds only.
- Section 2.2 is a reduction. If (H) fails, step 5 fails with it.
- The proposition of 3.4 is about the network model. That the chain's dynamics maps onto it with fixed weights is argued in `series_bottlenecks.md`, not proved.
- The variance bound of 3.4 is not a statement about typical histories. I did not convert it into a probability.

## Files

- `proposals_worked.md`: this note.
- `code/proposals/kmc/`: `jobs_*.txt`, `runs_*.out` (raw output of `kmc.c`; seeds 11 1 unless the job says otherwise; in `runs_seed.out` the first eight lines are seed 12, the last eight seed 13), `ana_grid.py`, `ana_matched.py`, `ana_tscan.py`, `ana_prefactor.py` and their `.out`.
- `code/proposals/timing/`: `timing_checks.py`, `timing_checks.out`.
- `code/proposals/rf/`: `droplet2rf.c`, `batch_rf.sh`, `ana_rf.py`, `ana_rf2.py`, `ana_rf.out`, event files `rf_*.out`.

Nothing in the archive is changed.
