# Step 6 as a problem in zero-temperature depinning: what field theory gives

29 November 2026 (UTC). Written by Claude. Nobody has checked this note. No numerics; everything here is on paper.

## 0. Summary

**Question.** Two copies of a line at zero-temperature depinning move in the same landscape. In copy 2 every threshold is shifted by an independent random amount $\delta g$. At what length do their avalanche sequences separate? Step 6 says $\delta^{-\nu}$.

**Answer in one line.** The exact identities of the depinning theory fix the exponent at $\nu$ if there is one scaling variable. The two-copy loop expansion, which is the field theory built for this question, does not contain the effect.

**Correction, 29 November, after `step6_lower_bound.md`.** Three statements of this note were too strong.

- The first version said step 6 for thermal jitter reduces to "one finite number of the depinning fixed point". It does not. Besides $\tilde\Delta''(0^+)$ it needs two hypotheses about the stationary state, (H1) "quiet trigger" and (H2) "no prepared launch" of `step6_lower_bound.md` 4.3, and for bounded jitter a third, (P). None follows from the exact identities.
- The "tree level" bullet of 4.1 does not speak for mean field. In the fully connected threshold model the two-copy rounding is smaller than linear response by the factor $(Np_0\delta)^{-1/2}$, for $\pm1$ and for Arrhenius jitter (`step6_lower_bound.md` Section 7). Every exact statement of Section 2 holds in that model. So the second scaling variable that 3.1 calls necessary for another exponent exists there: it is the number of sites within $\delta$ of threshold.
- Row 9 and Section 4.4: Rule 1 protects the first launch only. If each toppling kicks its neighbours by less than $\delta$, every site is both an alternative and a series step, and Arrhenius timing narrows too.

What survives: Section 2 (all exact statements, now proved in `step6_lower_bound.md` with one amendment), 3.1 as a conditional statement, the pair identity (confirmed in print), and the bottleneck bound for one-site bottlenecks. What the linear law needs in addition is locality: a toppling must kick a few neighbours by an amount large against $\delta$. In the creep problem that ratio is of order $T/\Gamma$.

| # | Statement | Status |
|---|---|---|
| 1 | Lowering every threshold by $\delta$ is the same as moving the well by $\delta/m^2$. A force has dimension $1/\nu=2-\zeta$ with no correction. | exact (standard) |
| 2 | **Sandwich.** For $|g|\le1$ copy 2 at $w$ lies between copy 1 at $w\mp\delta/m^2$. Hence $D\le\Delta(0)-\Delta(2\delta/m^2)+2N\delta^2$, and outside the set copy 1 sweeps in that window the copies agree site by site. | proved here (Section 2.2) |
| 3 | **Linear response.** $D=\chi\,\langle|g|\rangle\,\delta/m^2$ as $\delta\to0$ at fixed size. The amplitude is exact and does not depend on $N$. | derived; exact for single-site triggers |
| 4 | For $\pm1$ jitter, $D_{22'}\le\chi\,\delta/m^2$ at every $\delta$. Jitter can do less than linear response, never more. | derived (Efron–Stein, leading order in $\delta$) |
| 5 | If the two-copy correlator depends on $\delta$ and $L$ through one variable, that variable is $\delta L^{1/\nu}$. Any other exponent needs a second relevant variable. | follows from 1 to 3 |
| 6 | **The layer is solved by shocks.** $\Delta_{11}(0)-\Delta_{12}(u)=\chi\,\langle|u-\delta g/m^2|\rangle_g$. For thermal jitter the kernel is logistic with scale $s$. There is no matching problem. | derived, small $\delta L^{1/\nu}$ |
| 7 | **Pair identity.** The density of pairs of avalanches a distance $W$ apart, weighted by $S_1S_2$, is $N^2-N\Delta''(W)/m^4$. | derived for jump models; a known result, quoted from memory |
| 8 | The chance that an avalanche of extent $\ell$ has a bottleneck for its bulk within $\delta$ is at most $C\,\delta\,\ell^{1/\nu}$, with $C$ fixed by $\tilde\Delta''(0^+)$. This replaces the "no clustering" assumption of `series_bottlenecks.md`. | derived, one approximate step |
| 9 | With Arrhenius jitter, alternative triggers do not narrow the timing of the first launch (Rule 1). Below $\delta^{-\nu}$ step 6 then needs 8 and the hypotheses (H1), (H2) of `step6_lower_bound.md`. | derived, given (A1) to (A3); corrected, see below |
| 10 | Above $\delta^{-\nu}$ avalanches are cut. | argued (standard scaling) |
| 11 | The one-loop two-copy flow does not contain 3. It gives a jitter weaker by a power of the block size. | derived here at leading order; unchecked |
| 12 | For jitter with a bounded early side, one more statement is needed: how many sites can launch the same large avalanche. | open |

**Where step 6 stands after this.** It moves from "argued" to "derived on paper, conditional". The conditions are in Section 6. It is not proved.

## 1. The problem

**Premise of step 6** (taken as given; it is steps 4 and 5): above $L_\Gamma$ the line is a threshold model at zero temperature, and temperature shifts each threshold independently by a force of size $\delta\sim T/S^\ddagger$.

**Model.** $N=L^d$ sites. Site $i$ sits in a well at position $u_i$. The force on it is

$$f_i=c\sum_{j\sim i}(u_j-u_i)+m^2(w-u_i).$$

It topples to its next well when $f_i\ge\theta_{i,k}$, the threshold of its current well. Thresholds are independent with a smooth density. All motion is by topplings. The well position $w$ is raised slowly; the line starts far behind.

- Copy 1 has thresholds $\theta$. Copy 2 has $\theta-\delta g_{i,k}$, with $g$ independent of everything and of each other. Positive $g$ means an earlier toppling.
- For the cusp chain replace $m^2$ by $m^2\kappa/(\kappa+m^2)$ in the shifts below; the two agree as $m\to0$.

**Quantities.**

- $\bar u=N^{-1}\sum_iu_i$, and $\Delta(W)=m^4N\,\mathrm{Cov}\big(\bar u(w)-w,\ \bar u(w+W)-w-W\big)$.
- $\chi=|\Delta'(0^+)|$, the cusp.
- $D=\tfrac12m^4N\,\big\langle(\bar u_1(w)-\bar u_2(w))^2\big\rangle$. It equals $\tfrac12(\Delta_{11}+\Delta_{22})(0)-\Delta_{12}(0)$ up to the squared mean difference. $D_{22'}$ is the same for two copies jittered independently.
- $a=\delta/m^2$, the window. $\lambda=\delta\,m^{-(2-\zeta)}=\delta L_m^{1/\nu}$, with $L_m=1/m$.

**Facts used.**

- (F1) The state at $w$ is the least configuration with no site over threshold. Blocked configurations are closed under site-by-site minimum, so the least one exists and does not depend on the order of topplings.
- (F2) With $\rho$ the number of avalanches per unit $w$ and $S$ the total displacement of one: $\rho\langle S\rangle=N$, $\ \chi=m^4\langle S^2\rangle/2\langle S\rangle$, and $\langle S\rangle=1/(p_0m^2)$ with $p_0$ the density of sites at zero distance from threshold (assumption A4).
- (F3) Scaling: $\Delta(W)=m^{4-d-2\zeta}\tilde\Delta(Wm^\zeta)$.

## 2. Exact statements

### 2.1 A uniform shift is a displacement of the well

$f_i(u;w)+\delta=f_i(u;w+a)$. So copy 1 with all thresholds lowered by $\delta$ is copy 1 at $w+a$. **Exact.**

### 2.2 Sandwich

Let $Z(w)$ be the set of blocked configurations of copy 1 and $Z_2(w)$ that of copy 2. If $|g|\le1$, then by 2.1

$$Z(w+a)\subset Z_2(w)\subset Z(w-a),$$

and taking least elements,

$$u_1(w-a)\ \le\ u_2(w)\ \le\ u_1(w+a)\qquad\text{at every site.}$$

**Proved.** Two consequences:

- **(a) Bound.** $|\bar u_2-\bar u_1|(w)\le\bar u_1(w+a)-\bar u_1(w-a)$, so
$$D\ \le\ \Delta(0)-\Delta(2a)+2N\delta^2\ \le\ 2\chi\,\delta/m^2+2N\delta^2 .$$
For one correlated volume, in scaled form: $\tilde D\le\tilde\Delta(0)-\tilde\Delta(2\lambda)+2\lambda^2$. The copies cannot separate at scale $L$ before $\lambda\sim1$. This is the zero-temperature form of the archive's sandwich, and here it is exact.
- **(b) Site by site.** If copy 1 does not move site $i$ while the well goes from $w-a$ to $w+a$, then $u_{2,i}(w)=u_{1,i}(w)$. The copies are identical outside the set copy 1 sweeps in the window. That set has density of order $\lambda$ (from the avalanche law; **scaling**). So a window many well spacings wide is harmless: motion is intermittent, and a given site is untouched with probability $1-O(\lambda)$.

For Arrhenius jitter $g$ is unbounded on the early side with tail $e^{-g}$. Truncating at the largest of the thresholds involved turns $\delta$ into $\delta\ln(1/\delta)$ in (a). **Argued.**

### 2.3 Linear response

Fix the landscape, the size and a finite stretch of $w$. Finitely many topplings occur, and generically every stable site has a non-zero distance to threshold and every toppled site a non-zero overshoot. So for $\delta$ below some $\delta_0$ of that sample, copy 2 makes the same topplings, avalanche by avalanche. Avalanche $s$ starts at $w_s-\delta g_s/m^2$, where $g_s$ belongs to its trigger.

- Between $w_s$ and the shifted time the copies differ by $S_s/N$ in $\bar u$. Averaging over $w$ with (F2):
$$D=\chi\,\frac{\langle S^2|g_s|\rangle}{\langle S^2\rangle}\,\frac{\delta}{m^2}=\chi\,\langle|g|\rangle\,\frac{\delta}{m^2}\qquad(\delta\to0).$$
- The second equality is exact: $S_s$ is fixed by the landscape, and the trigger's jitter is independent of the landscape.
- For two jittered copies, $D_{22'}=\chi\,\langle|g-g'|\rangle\,\delta/m^2$.

**Derived.** The exchange of $\delta\to0$ with the average is controlled by 2.2(a); I have not written out the remainder.

The point of the formula is what is absent from it. The shift of an avalanche is the shift of **one** threshold. It is not an average over the $N$ sites of the block.

### 2.4 An upper bound at every $\delta$

Take $g=\pm1$. Efron–Stein: the variance of $\bar u_2$ over the jitter is at most a quarter of the sum, over thresholds, of the mean squared change when one sign is flipped. One flip matters only if that threshold is within $\delta$ of deciding an avalanche, which has probability $2p_0\delta$, and then $\bar u$ changes by $S/N$. With (F2),

$$D_{22'}\ \le\ \tfrac12p_0\,\delta\,m^4\langle S^2\rangle=\chi\,\delta/m^2 .$$

This is the linear-response value of 2.3. **Derived**, to leading order in $\delta$.

- So linear response is an upper bound for all $\delta$, tighter than 2.2(a).
- Equality holds when each large avalanche is decided by one threshold. A narrower timing means the dependence sits in joint effects of many thresholds. That is the precise sense of "narrowing".

## 3. What these force

### 3.1 The exponent

In scaled variables 2.3 reads $\tilde D=\tilde\chi\,\langle|g|\rangle\,\lambda$. Suppose $\tilde D$ depends on $\delta$ and $L$ through one variable $\delta L^{y}$, in a range that includes $\delta\to0$ at fixed $L$. Then $y=2-\zeta=1/\nu$ and the scaling function starts linearly with a known slope. With 2.2(a) it is bounded by $\tilde\Delta(0)-\tilde\Delta(2\lambda)+2\lambda^2$. **Follows from Section 2.**

Candidates for the growth of the jitter of a block of size $L$, relative to the scale $L^\zeta$, for a line ($\zeta=1.25$):

| Picture | Exponent of $L$ | Break-up length |
|---|---|---|
| the trigger's threshold alone | $2-\zeta=0.75$ | $\delta^{-\nu}=\delta^{-1.33}$ |
| average over the $L^d$ sites | $2-\zeta-d/2=0.25$ | $\delta^{-4}$ |
| what CGL's result needs | $z-\zeta\approx0.18$ | $\delta^{-\nu/\beta}$ |
| average over the swept volume $L^{d+\zeta}$ | $(4-d-3\zeta)/2=-0.38$ | never |

Only the first is compatible with 2.3 under one-variable scaling. The others need the limits $\delta\to0$ and $L\to\infty$ not to commute.

### 3.2 The layer, solved by shocks

For $\lambda\ll1$ and $|u|$ small against $L^\zeta$,

$$\Delta_{11}(0)-\Delta_{12}(u)=\chi\,\big\langle|u-\delta g/m^2|\big\rangle_g .$$

The cusp is rounded by the law of the jitter itself, scaled by $\delta/m^2$. **Derived** (same argument as 2.3).

- **Thermal jitter.** $g=-\ln E$ with $E$ a unit exponential. For two thermal histories the kernel is the law of $s\ln(E/E')$: logistic, density $\tfrac1{4s}\,\mathrm{sech}^2(u/2s)$, with $s=T/(m^2S^\ddagger)$. Then $\hat T=\Delta_s(0)-\Delta_x(0)=2\ln2\ \chi\,s$.
- **No matching problem.** In the equilibrium thermal layer the density of degenerate pairs has to be matched to the outer solution, and that is open for an interface (`field_theory_derivation_spec.md`, R3). Here the width of the layer is fixed by 2.3.
- **A rough comparison.** The table in `two_history_flow.md` §7 has $\hat T/\Delta_x(0)=0.098$ at $\lambda^*=0.10$. The formula gives $1.39\,\lambda^*$ times $\chi\times$(half-width)$/\Delta(0)$, a number of order one that I have not evaluated. Not a test.

## 4. Why the copies stay together below $\delta^{-\nu}$

### 4.1 Jitter as seeds

Raise $\delta$ from zero at fixed $w$. Copy 2 changes by discrete events: an avalanche is launched when a threshold with $g>0$ drops to the force on its site, or the latest avalanche of a trigger with $g<0$ is undone.

- Events come at rate $Np_0\langle|g|\rangle$ per unit $\delta$. Their sizes follow the avalanche law of the jittered landscape, which is in the same class.
- With $X=\bar u_2-\bar u_1$ and $J$ the next jump,
$$\frac{dD}{d\delta}=\frac{\chi\langle|g|\rangle}{m^2}+m^4N\times(\text{rate})\times\langle X\,J\rangle .$$
- **Tree level.** In the Brownian force model avalanches launched from different seeds are independent and add (quoted from memory, Le Doussal and Wiese). The second term vanishes and $D$ is linear in $\delta$ without limit, as it must be: in that model $\Delta(0)-\Delta(W)=\sigma|W|$ never saturates. **Corrected:** this holds for seeds that act independently. It is not a statement about mean field. In the fully connected threshold model the jitters do not act as independent seeds and $D$ is smaller by $(Np_0\delta)^{-1/2}$ (`step6_lower_bound.md` Section 7).
- **One particle.** For one particle in a Brownian force with jitter $\delta G(u)$ smooth on the scale $\delta^2/\sigma$, first passage gives $D=\sigma\langle|G|\rangle\delta/m^2$. **Derived.**
- **Beyond tree level** the second term is the interaction between avalanches. It has two parts: a later avalanche cut short (4.2), and an avalanche launched early by another site (4.4).

### 4.2 The pair identity

For a model in which all motion is by jumps, the variance of the displacement in a window is $2N[\Delta(0)-\Delta(W)]/m^4$. Writing it as a sum over avalanches and differentiating twice,

$$\rho_2(W)\,\langle S_1S_2\rangle_W=N^2-\frac{N\,\Delta''(W)}{m^4}.$$

The left side is the density of pairs of avalanches a distance $W$ apart, weighted by their sizes. **Derived**; I believe this is the relation of Thiery, Le Doussal and Wiese (2016), which I have not reread.

- For one correlated volume the right side is $N^2[1-\tilde\Delta''(\tilde W)]$.
- At the one-loop fixed point $\tilde\Delta''(0^+)$ is finite and positive: with $\tilde\Delta\propto y$, $y-\ln y=1+u^2/2$, one finds $y=1-|u|+u^2/3+\dots$. So large avalanches at short separation are **fewer** than independent ones.
- For a Brownian force $\Delta''=0$ and the avalanches are independent, as they should be.

### 4.3 Bottlenecks for the bulk

`series_bottlenecks.md` §4 shows that a bottleneck for the bulk within $\delta$ is a place where the avalanche would be cut if all thresholds were raised by $\delta$, and then assumes that large avalanches do not cluster. The identity removes the assumption.

- At a bottleneck one site $j$ carries an overshoot $y<\delta$ and nothing else is unstable.
- Raise $\theta_j$ by slightly more than $y$. The avalanche stops there, and the rest goes when the well has advanced by less than $a$. The sample now holds two avalanches less than $a$ apart, the second triggered by a site the first left within $\delta$ of threshold.
- The change of one threshold by less than $\delta$ costs a factor close to one in probability. Both descriptions are the same event, "site $j$ exactly at threshold when all else has stopped", approached from its two sides.
- So the number of bottlenecks within $\delta$ with both parts larger than $S_*$ is at most $a\,[N^2-N\Delta''(0^+)/m^4]/S_*^2$ per unit $w$. Per avalanche of extent $\ell$, in a block of that size:
$$P(\text{bulk bottleneck within }\delta)\ \le\ C\,[1-\tilde\Delta''(0^+)]\ \delta\,\ell^{1/\nu}.$$

**Derived**, with one approximate step: the change of measure assumes a single unstable site at the bottleneck and ignores events falling inside the window, which are second order.

- A small first part followed by a large second is also series. Its count is the chance that the site which triggers a large avalanche was last disturbed less than $a$ earlier. Sites are disturbed mainly by large avalanches, so this is again of order $\delta\ell^{1/\nu}$. **Argued**, from (A4) and the avalanche law.

### 4.4 Alternative triggers

A large avalanche could also be set off early by another of its sites. How much that matters depends on the law of the jitter.

- **Arrhenius jitter.** The first of several alternatives has the same law as one of them, shifted (Rule 1 of `series_bottlenecks.md`, exact). The mean moves; the width does not. The kernel of 3.2 is unchanged however many alternatives there are.
- **Bounded jitter.** The first of $n$ alternatives is sharper. One needs the mean number of sites, within $\delta$ of threshold, whose toppling would launch the same bulk. Counting the rate of large avalanches gives about $L^{2-\zeta}$ such sites in a block at a typical time, so $\delta L^{1/\nu}$ of them within $\delta$. In a critical branching tree these are the sites on the spine, about $\sqrt S$ of them, which gives the same count. **Argued; open** as a derivation (Section 6).

### 4.5 Above $\delta^{-\nu}$

Raising all thresholds by $\delta$ is a displacement of the well by $-a$ (2.1). For $\delta\ell^{1/\nu}\gg1$ the state at $w-a$ lies several events of scale $\ell$ behind and is nearly independent of what will happen at $w$. A kick there launches an avalanche of extent $\ell$ only with the unconditional probability, which is small. So the avalanche is cut, into pieces of size $\delta^{-\nu}$. **Argued**; this is the usual meaning of $\nu$, with the dimension of the force exact.

## 5. The two-copy loop expansion

Le Doussal (2006) studies two copies in correlated landscapes with the functional renormalisation group. I know the paper through an automated summary of its text. His one-loop equation for the mutual correlator is the one I derived independently:

$$\partial_l\tilde\Delta_{12}=(4-d-2\zeta)\tilde\Delta_{12}+\zeta u\tilde\Delta_{12}'-\tfrac12\Big[\big(\tilde\Delta_{12}(u)-\tilde\Delta_{11}(0)\big)^2\Big]'' .$$

- **Layer.** With $\hat T=\tilde\Delta_{11}(0)-\tilde\Delta_{12}(0)$, the leading order gives $\tilde\Delta_{12}=\tilde\Delta_{11}(0)-\sqrt{\hat T^2+\tilde\chi^2u^2}$. Read as a rounding kernel this is $p(e)=\omega^2/2(\omega^2+e^2)^{3/2}$ with $\omega=\hat T/\tilde\chi$: one universal shape, where 3.2 has the law of $g$. **Derived.**
- **The flow of $\hat T$ is not fixed at leading order.** The term $\hat T\tilde\Delta_{12}''(0)$ cancels $\tilde\chi^2$. The paper calls this layer delicate and gives no closed exponent.
- **What the equation can give.** The area between the two correlators obeys $\partial_l\tilde A=(4-d-3\zeta)\tilde A+{}$source. Without a source it decays at depinning; the eigenvalue is the paper's $-\mu_{\rm dep}$. With the jitter fed in as a white source of strength $\delta^2$ the area grows as $\delta^2L^{4-d-2\zeta}$, and with the layer shape $D\sim\chi\,\delta/(m^2\sqrt{N_m})$ up to a logarithm, $N_m=m^{-d}$. **Derived here at leading order; unchecked.**
- **Comparison.** Either way the result is smaller than 2.3 by a power of the block size. For one particle ($N_m=1$) the second version agrees with the exact result of 4.1 up to the logarithm.
- **Why.** The closure keeps the mean response of a block to a force on one of its sites, which is $1/N$ of the uniform response. Section 2.3 needs the second moment of that response, and it is carried by one site per event. That is a four-point function inside the layer, where Balents and Le Doussal found no small parameter. It is the same failure as in `two_history_flow.md` §6: Gaussian jitter in place of rare flips.
- The paper flags the point itself for depinning: a small change of disorder can cause a large forward jump, so chaos may be entangled with avalanche statistics.

So the loop expansion in the mutual correlator is not the route. The field theory that carries step 6 is the one-copy theory: the exactness of the response (2.1), the cusp relations (F2, 4.2), and the fixed-point function.

## 6. What is still open

1. **Step 6 for thermal jitter** rests on: (A1) to (A3) of `series_bottlenecks.md`; a finite density of sites at threshold (A4); the change of measure in 4.3; $\tilde\Delta''(0^+)$ finite at the depinning fixed point (one loop: yes; I recall it is finite at two loops and in measurements, not rechecked); and the cut above $\delta^{-\nu}$ (4.5). **Corrected:** it also rests on (H1) and (H2) of `step6_lower_bound.md` 4.3, which are new hypotheses about the stationary state, and on kicks between neighbours being large against $\delta$. None is proved.
2. **A lower bound on $D$ uniform in $L$.** Section 2 gives upper bounds at every $\delta$ and the exact value as $\delta\to0$. A proof that $\tilde D\ge c\lambda$ for $\lambda\le\lambda_0$ at all $L$ is missing. It is equivalent to the Efron–Stein bound of 2.4 being attained up to a constant.
3. **The two-seed function** (4.4): the joint law of the avalanches launched from two sites at the same moment. Needed for bounded jitter; not needed for Arrhenius jitter. At tree level the seeds are independent. The one-loop correction has not been computed. It is the analogue of $\Delta''$ for simultaneous rather than successive avalanches.
4. **The setting.** Everything is for a threshold model with single-site triggers and independent jitter of one size. Whether the creeping line above $L_\Gamma$ is such a model is steps 4 and 5, untouched here. If activation volumes grow with scale, $\delta$ falls with scale and the exponent changes (`series_bottlenecks.md` §5).

## 7. Errors and limits

- Nothing here was computed numerically or checked by anyone.
- 2.3 and 2.4 are leading order in $\delta$; the remainders are not bounded.
- 4.3 is an inequality between densities with an approximate change of measure. The constant $C$ is not evaluated.
- Section 5 is my reading of a one-loop equation in a regime its author calls delicate. The statement that it misses 2.3 does not depend on the details: the equation is built from $\delta^2$, and its eigenvalues are of order $4-d$, while 2.3 is linear in $|\delta|$ with eigenvalue $2-\zeta$.
- The Brownian-force statements in 4.1 and the reference in 4.2 are from memory.
- The candidates in 3.1 use $\zeta=1.25$, $z=1.43$.
- Labels: $\hat T$ here is the archive's equal-time heating; $D$ is the same quantity for a jittered and an unjittered copy.

## 8. Sources

- Archive: `series_bottlenecks.md`, `two_history_flow.md`, `argument_and_approaches.md`, `field_theory_derivation_spec.md`, `sandwich_attempt.md`.
- P. Le Doussal, "Chaos and residual correlations in pinned disordered systems", arXiv:cond-mat/0505679 (through an automated summary).
- O. Duemmer and P. Le Doussal, "Chaos in the thermal regime for pinned manifolds via functional RG", arXiv:0709.1378 (abstract only).
- A. A. Middleton, P. Le Doussal, K. J. Wiese, arXiv:cond-mat/0606160 (abstract only).
