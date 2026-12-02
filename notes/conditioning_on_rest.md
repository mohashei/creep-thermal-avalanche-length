# The conditioning on rest, exactly

28 November 2026. Written by Claude. Follows `friction_identity_tested.md` and the companion note *The block step* (Note 38). Each statement is marked **exact**, **proved**, **derived**, **numerical**, **argued** or **open**. Nobody has checked this note.

## 0. Summary

| Statement | Status |
|---|---|
| **Projection lemma.** If $r$ is at rest and $x\le r$ has a way out, then $x$ has a way out that stays inside the box between $x$ and $r$ | proved (Section 2) |
| The configurations at rest are closed under the site-wise minimum; rest at $w$ implies rest at every earlier $w$; the state at $w$ is the least configuration at rest ahead of the starting one | proved on the grid (Section 3). These are parts of Theorem A; the proofs are given because the next line needs them in this form |
| **Factorisation.** "The state is $q$" is the intersection of two events: "$q$ is at rest", which involves only the landscape ahead of $q$, and an event that involves only the landscape behind $q$ | proved (Section 4) |
| **Law ahead of the state.** Given the state at a fixed well position, and everything behind it, the landscape ahead is fresh landscape conditioned on one event: this configuration is at rest. The history enters in no other way | proved for independent cells; for Brownian forces on a grid the same holds for the increments ahead, given the force levels at the state (Section 4) |
| The state enters that event only through $N$ numbers, the net elastic and well force on each site | exact (Section 5.1) |
| Law at a trigger: the same law, restricted to a lowest pass at exactly $\Gamma$ and weighted by $m^2S^\ddagger$ | derived (Section 5.3) |
| The lowering of the force by $\Gamma$ is $m^2$ times the mean advance produced by applying the rule once to fresh landscape ahead of the zero-temperature state | exact on the grid (Section 5.4) |
| Cusp chain near threshold: given the positions of the sites in their wells, the forward margins are independent, each the remaining half-spacing given survival. The density of sites near threshold is bounded by twice the hazard rate of the spacing law | proved; checked for exponential and uniform spacings (Section 5.5) |
| Test: redraw the whole landscape ahead of the state, keep the draws that leave it at rest, run the dynamics again from the start | numerical: 94 506 such draws in six runs, the same trajectory every time (Section 6) |
| Test: the landscape ahead of the state against a redrawn one conditioned on rest | numerical: 32 paired comparisons on two rings, the largest difference 1.5 standard errors (Section 6) |
| A proof that nuclei are local | **not here.** This note removes one unknown from Problem A; it does not solve it (Section 5.2) |

**In one sentence.** Given the state, what lies ahead of it is fresh landscape conditioned on rest and on nothing else. The state itself still carries the history, through the $N$ local forces of Section 5.1.

## 1. Setting

As in `the_gap.md`, with heights on a grid, which is the setting of all the numerical work.

- Sites $i=1,\dots,N$ on a ring. Heights $u_i=k_i\,a$ with $k_i$ an integer and $a$ the grid step. A **cell** $(i,l)$ is the stretch of site $i$ between heights $la$ and $(l+1)a$, and carries a force $F_i(l)$.
- Energy at well position $w$:
$$E_w(k)=\sum_i\Big[\frac c2\,(u_{i+1}-u_i)^2+\frac{m^2}2\,(u_i-w)^2-a\sum_{l<k_i}F_i(l)\Big].$$
- **Order.** $k\le k'$ means $k_i\le k'_i$ at every site. $k\wedge k'$ and $k\vee k'$ are the site-wise minimum and maximum. The **box** $[x,r]$ is the set of $k$ with $x\le k\le r$.
- **Path.** A sequence of configurations in which consecutive ones are equal or differ by one grid step at one site.
- **Way out of $x$** (at level $\Gamma$, well position $w$): a path $p_0=x,p_1,\dots,p_n$ with $p_t\ge x$ and $E(p_t)\le E(x)+\Gamma$ for all $t$, and $E(p_n)<E(x)$.
- **At rest:** no way out.
- **Disorder.** *Random field:* the $F_i(l)$ are independent. *Brownian force:* $F_i(l)=F_i(l-1)+\eta_i(l)$ with independent increments $\eta_i(l)$.

One property of the energy is used (**exact**): it is submodular,
$$E(k\wedge k')+E(k\vee k')\le E(k)+E(k').$$
The site terms are equal on the two sides. For each bond it is the standard inequality for a convex function of the height difference.

If $p$ is a path and $r$ a configuration, then $p\wedge r$ and $p\vee r$ are paths: a step of $p$ at site $i$ changes them by the same step or not at all.

## 2. The projection lemma

**Lemma 1 (projection; proved).** Let $r$ be at rest and $x\le r$. If $p$ is a way out of $x$, then an initial piece of the path $p\wedge r$ is a way out of $x$. In particular $x$ has a way out inside the box $[x,r]$.

*Proof.* Put $p^-_t=p_t\wedge r$ and $p^+_t=p_t\vee r$. Then $p^-_0=x$, $p^+_0=r$, $x\le p^-_t\le r$, $p^+_t\ge r$, and by submodularity
$$E(p^-_t)+E(p^+_t)\le E(p_t)+E(r).\tag{1}$$
Let $\tau$ be the first $t$ at which $E(p^+_t)<E(r)$ or $E(p^+_t)>E(r)+\Gamma$, if there is one.

- For $t<\tau$ we have $E(p^+_t)\ge E(r)$, so by (1) $E(p^-_t)\le E(p_t)\le E(x)+\Gamma$.
- If there is no such $\tau$, this holds for all $t$, and $E(p^-_n)\le E(p_n)<E(x)$. So $p^-$ is a way out.
- $E(p^+_\tau)<E(r)$ cannot happen: $p^+_0,\dots,p^+_\tau$ would be a path ahead of $r$ that stays within $\Gamma$ of $E(r)$ and ends lower, a way out of $r$.
- If $E(p^+_\tau)>E(r)+\Gamma$, then by (1) $E(p^-_\tau)<E(p_\tau)-\Gamma\le E(x)$. So $p^-_0,\dots,p^-_\tau$ is a way out.

In every case the way out lies in $[x,r]$. $\square$

No genericity is needed: the inequality in the last case is strict as it stands. The proof uses submodularity, the definition of rest, and nothing about the disorder.

## 3. Three consequences

These are contained in Theorem A of `continuous_system.md`. I did not find its proof in the notes I read, so I give the three statements in the form used below, with proofs for the grid.

**Lemma 2 (lattice; proved).** If $r$ and $r'$ are at rest, so is $r\wedge r'$.

*Proof.* Let $y=r\wedge r'$ and suppose $p$ is a way out of $y$. By Lemma 1 with $r$, an initial piece $p'$ of $p\wedge r$ is a way out of $y$, and $p'\le r$. By Lemma 1 with $r'$, an initial piece of $p'\wedge r'$ is a way out of $y$. But $y\le p'_t\wedge r'\le r\wedge r'=y$, so this path never leaves $y$ and cannot end lower. $\square$

Hence, among the configurations at rest ahead of a given $x$, there is a least one. Write $R_w(x)$ for it. (That some configuration ahead is at rest follows from the well term, which makes the energy grow far ahead.)

**Lemma 3 (earlier well positions; proved).** If $k$ is at rest at $w$, it is at rest at every $w'<w$.

*Proof.* For $p\ge x$,
$$E_{w'}(p)-E_{w'}(x)=E_w(p)-E_w(x)+m^2(w-w')\,a\sum_i(p_i-x_i)\ \ge\ E_w(p)-E_w(x).$$
So along any path ahead of $x$ all heights relative to $E(x)$ are lower at $w$ than at $w'$. A way out at $w'$ is a way out at $w$. $\square$

**Proposition 4 (the state; proved).** Move the well through positions $w_0<w_1<\dots$ and let the state follow the rule, $s_0=R_{w_0}(x_0)$, $s_n=R_{w_n}(s_{n-1})$. Then $s_n=R_{w_n}(x_0)$.

*Proof.* By induction. Let $C=R_{w_n}(x_0)$. It is at rest at $w_n$, hence at $w_{n-1}$ (Lemma 3), and ahead of $x_0$, so $C\ge R_{w_{n-1}}(x_0)=s_{n-1}$. So $C$ is at rest at $w_n$ and ahead of $s_{n-1}$, which gives $s_n\le C$. And $s_n$ is at rest at $w_n$ and ahead of $x_0$, which gives $s_n\ge C$. $\square$

The same argument shows that any configuration $c$ with $x_0\le c\le R_w(x_0)$ has $R_w(c)=R_w(x_0)$.

## 4. The factorisation

Fix the well position $w$, the starting configuration $x_0$ and a configuration $q\ge x_0$.

- $A_q$: the event that $q$ is at rest at $w$.
- $B_q$: the event that there is no $q'$ with $x_0\le q'\le q$, $q'\ne q$, that has no way out inside the box $[q',q]$.

**Theorem 5 (factorisation; proved).**
$$\{R_w(x_0)=q\}=A_q\cap B_q .$$
$A_q$ is determined by the cells ahead of $q$, that is $(i,l)$ with $l\ge q_i$. $B_q$ is determined by the cells behind $q$, that is $(i,l)$ with $x_{0,i}\le l<q_i$.

*Proof.* *Which cells.* For $k\ge q$, $E(k)-E(q)$ is an elastic and well part, fixed by $k$, $q$ and $w$, minus $a\sum_i\sum_{q_i\le l<k_i}F_i(l)$. So whether $q$ has a way out is decided by cells ahead of $q$. For $k$ in a box $[q',q]$, $E(k)-E(q')$ involves cells with $q'_i\le l<k_i\le q_i$ only.

*Left to right.* If $R_w(x_0)=q$ then $q$ is at rest. Suppose some $q'$ in $[x_0,q]$, $q'\ne q$, had no way out inside $[q',q]$. By Lemma 1 with $r=q$ it would have no way out at all. It would then be at rest, ahead of $x_0$, and not ahead of $q$, against the definition of $q$ as the least.

*Right to left.* Let $q$ be at rest and let $B_q$ hold. Take any $q''$ at rest ahead of $x_0$. By Lemma 2, $q''\wedge q$ is at rest, so it has no way out, in particular none inside $[q''\wedge q,\,q]$. It lies in $[x_0,q]$. By $B_q$ it equals $q$. So $q''\ge q$, and $q$ is the least. $\square$

**Corollary 6 (the law ahead of the state; proved).** Let the cell forces be independent, start from a fixed $x_0$, and let $s(w)$ be the state at well position $w$. Then, conditionally on $s(w)=q$ and on all cells behind $q$, the cells ahead of $q$ have their prior law conditioned on $A_q$:
$$P\big(\text{cells ahead}\in\cdot\ \big|\ s(w)=q,\ \text{cells behind}\big)=P_0\big(\ \cdot\ \big|\ q\text{ is at rest at }w\big).$$

*Proof.* By Proposition 4, $s(w)=R_w(x_0)$. By Theorem 5 the event $s(w)=q$ is $A_q\cap B_q$, with $B_q$ a function of the cells behind and $A_q$ of the cells ahead. The two sets of cells are independent. $\square$

**Brownian forces on the grid.** $A_q$ then depends on the levels $\phi_i=F_i(q_i-1)$ and on the increments $\eta_i(l)$, $l\ge q_i$. The same proof gives: conditionally on $s(w)=q$ and on everything behind, the increments ahead are fresh, conditioned on $A_q$ at the given levels $\phi$. **Proved.**

**Zero temperature.** At $\Gamma=0$, $A_q$ says that no single forward step lowers the energy. That is one inequality on the first cell ahead of each site. The corollary is then the familiar fact that at zero temperature the line has not looked ahead.

**Three remarks on what is and is not claimed.**

1. The conditioning is at a fixed well position. It is not the law at the moment of a trigger; for that see 5.3.
2. Continuous heights. The proofs of Sections 2 to 4 use paths and submodularity only and carry over as statements about events (`hard_questions.md`, 1.1 and 1.5). The statement of Corollary 6 does not: for a Brownian force rest has probability zero under the free law, so "conditioned on rest" needs a limit. **Open.**
3. Windowed searches. The statement is about the rule. A code that searches a window of sites is a different rule, and Lemma 1 does not obviously hold for it.

**Checked independently.** The subagent's note `hard_questions.md` (Section 1) went through Lemma 1 and its consequences, including ties, and found no hole. It adds: the proofs hold for continuous heights as statements about events; the conditional law then exists only as a limit, except when the landscape is discrete data, as in the cusp chain; a lowest way out lies below the next state site by site, so $S^\ddagger\le S$; and the lemma holds for rules that mix several classes of paths with different bands.

**What was known.** `brownian_force_gamma.md` (4.3) argues the one-particle case from the strong Markov property. Statement 3 of `nucleus_locality.md` (fresh landscape) is about cells the search has not looked at; Corollary 6 is about all cells ahead, including those the history has looked at. The companion note works under the free law conditioned on rest and asks for control "for a stationary state"; Corollary 6 says that this is the law in the state, at fixed $w$ and on a grid.

## 5. What it gives

### 5.1 The state enters through $N$ numbers (exact)

Ahead of $q$, with $\delta=k-q\ge0$,
$$E(q+\delta)-E(q)=\sum_i\Big[\frac{c\,a^2}2(\delta_{i+1}-\delta_i)^2+\frac{m^2a^2}2\delta_i^2+a\,\gamma_i\,\delta_i-a\sum_{l=q_i}^{q_i+\delta_i-1}F_i(l)\Big],\qquad\gamma_i=c\,(2u_i-u_{i+1}-u_{i-1})+m^2(u_i-w).$$
So $A_q$ depends on $q$ and $w$ only through $\gamma=(\gamma_i)$, the net restoring force that elasticity and the well exert on each site. The stationary state is described by the law of $\gamma$ together with fresh cells conditioned on $A(\gamma)$. On a grid $\gamma$ replaces the statement "the shape of the line drops out", which holds for continuous heights.

### 5.2 Problem A

Problem A of the companion note asks that the threshold $\Theta$ of the window theorem stay bounded "for a stationary state". After Corollary 6 the measure in question is known: fresh cells conditioned on $A(\gamma)$.

- **What is settled.** There is no further dependence on the history to control. The reweighting of the landscape by $\bar\Phi(\Theta)$, which the companion note calls plausible, is exact for the state at fixed $w$.
- **What is not.** Whether $\Theta$ is tight under that measure, uniformly in $N$ and $m$. And the law of $\gamma$, which is set by the landscape behind and is not explicit.
- **Harris.** Rest is a decreasing event in the forces $F$. For any event $D$ that is increasing in $F$, Corollary 6 and the Harris inequality give $P(D\mid\text{state},\text{behind})\le P_0(D)$. This is now a statement about the true state. The companion note's remark still applies: for "the basin reaches far" the right-hand side is close to one.

### 5.3 The law at a trigger (derived)

Fix the state $q$ at $w$ and the cells ahead. Let $\tau$ be the well position at which $q$ stops being at rest; by Lemma 3 it is at rest exactly for $w<\tau$. Then $A_q$ at $w$ is the event $\tau>w$, and by Corollary 6

- the chance that this state triggers in $[w,w+dw]$ is the hazard of $\tau$ under the fresh law;
- at a trigger of kind (a), the height $B$ of the lowest pass onto lower ground falls at the rate $m^2S^\ddagger$ (Lemma 2 of `sandwich_attempt.md`), so the trigger falls in $[w,w+dw]$ when $\Gamma<B\le\Gamma+m^2S^\ddagger dw$. The law of the landscape ahead at such a trigger is therefore the fresh law, given $\gamma$, restricted to $B=\Gamma$ and weighted by $m^2S^\ddagger$.

So triggers sample the passes that sit at $\Gamma$ with a weight proportional to their activation volume. Two consequences:

- the mean of $1/S^\ddagger$ over triggers is one over the mean of $S^\ddagger$ over passes at $\Gamma$ at a fixed well position;
- the friction sum of `friction_identity_tested.md` is $(m^2/N)\,p_B(\Gamma)\,\mathbb E\,[S\mid B=\Gamma]$, where $p_B$ is the probability density of $B$ at a fixed well position and $S$ the size of the avalanche behind the pass. The activation volume cancels.

This is Problem C of the companion note in a different form. It is derived for generic landscapes and kind (a); I have not written out the case of ties. `hard_questions.md` (1.6) derives the same law and adds one precision: "restricted to $B=\Gamma$" means the surface measure taken with thin shells in the pass height, not in $w$.

### 5.4 The lowering of the force as one static average (exact on the grid)

Let $s^0(w)$ be the zero-temperature state and $s^\Gamma(w)$ the state at level $\Gamma$, from the same start.

- A configuration at rest at level $\Gamma$ is at rest at level 0. So $s^0(w)\le s^\Gamma(w)$, and by the remark after Proposition 4, $s^\Gamma(w)=R^\Gamma_w\big(s^0(w)\big)$.
- By Corollary 6 at level 0, the cells ahead of $s^0(w)$ are fresh, apart from one inequality on the first cell of each site.

So $\delta=s^\Gamma(w)-s^0(w)$ is the result of applying the rule once to fresh landscape ahead of the zero-temperature state, and
$$f(0,m)-f(\Gamma,m)=m^2\,a\;\mathbb E\Big[\frac1N\sum_i\delta_i\Big].$$
Hypothesis (H) says that the right-hand side has a limit that depends on $\Gamma$ as $m\to0$. In that limit the mean advance must grow as $1/m^2$, so it is carried by rare large avalanches that the relaxation of barriers below $\Gamma$ sets off in the zero-temperature state. I have not used this further.

### 5.5 The cusp chain near threshold: margins are independent given the positions (proved; checked)

Setting and notation of `cusp_chain_proofs.md`: a state $n$ assigns a well to each site, $u^*$ is its minimum, the forward margin is $x_i=b_{i,n_i}-u^*_i$, and at level $U<U_1$ a state is stable when every $x_i>x_U$. Zero temperature is $x_U=0$. The spacings $\Delta_{i,l}=a_{i,l+1}-a_{i,l}$ are independent, with any law. Let $d_i=u^*_i-a_{i,n_i}$ be the position of site $i$ in its well, measured from the centre, so that $x_i=\tfrac12\Delta_{i,n_i}-d_i$.

**Proposition 7.** At a fixed well position, conditionally on the state $n$ and on all centres up to the current ones:

1. the spacings ahead of the current wells, $\Delta_{i,n_i}$, are independent between sites;
2. each has its prior law conditioned on $\Delta>2(d_i+x_U)$;
3. all later spacings are fresh.

*Proof.* Stable states are closed under the site-wise minimum: if $y=n\wedge n'$ and $y_i=n_i$, then $u^*(y)\le u^*(n)$ because $G$ has positive entries, so $x_i(y)\ge x_i(n)>x_U$. Stability at $w$ implies stability earlier, since margins fall with $w$. So, as in Proposition 4, the state is the least stable one ahead of the start. Now let $n$ be stable and $n'\le n$. At a site with $n'_i=n_i$ the same inequality gives $x_i(n')\ge x_i(n)>x_U$. So $n'$ is stable exactly when $x_i(n')>x_U$ at the sites with $n'_i<n_i$, and that involves only centres $a_{j,l}$ with $l\le n_j$. Hence "the state is $n$" is the intersection of an event in the centres up to the current ones with the event $\{\Delta_{i,n_i}>2(d_i+x_U)\ \text{for all }i\}$, in which the $d_i$ are fixed by the current centres. The spacings ahead are independent of those centres and of each other. $\square$

This is Theorem 5 for this chain, where rest is a product of one-site events.

**Consequences.**

- **Density near threshold.** Given the positions, the density of the margin of site $i$ just above $x_U$ is $2h\big(2(d_i+x_U)\big)$, with $h$ the hazard rate of the spacing law, $h(t)=p(t)/P(\Delta>t)$. If the hazard rate is bounded, the density of sites near threshold is at most $2\sup h$, conditionally on everything behind, hence also just after a large avalanche. This is input (A4) of `series_bottlenecks.md` as an upper bound, and the count of Section 3 there, for this chain near threshold. **Proved.**
- **No clustering beyond that of the positions.** Given $d$, the sites near threshold are independent. For spacings $\Delta_-+$ exponential of rate $\lambda$, the excess $e_i=x_i-x_U-\max(0,\tfrac12\Delta_--d_i-x_U)$ is exponential of rate $2\lambda$ at every site, whatever $d$. **Proved.**
- **Trigger rate.** Per site and per unit advance of the well it is $\frac{m^2}{\kappa+m^2}\,\mathbb E\,[2h(2(d+x_U))]$. **Exact.**

**Check** (`cuspmargins.py`, zero temperature, $\kappa=1$; error on the means about 0.001):

| Spacing law | $N$, $c$, $m^2$ | hops per trigger | mean of $e$ | variance of $e$ | corr. of $e$ with $d$ | corr. of $e$ between neighbours | trigger rate: measured | predicted |
|---|---|---|---|---|---|---|---|---|
| $0.5+$ exp., $\lambda=2$ | 64, 0.5, 0.02 | 16 | 0.2508 (0.25) | 0.0627 (0.0625) | −0.002 | 0.001 | 0.06051 | 0.06041 |
| $0.5+$ exp., $\lambda=2$ | 128, 2, 0.005 | 86 | 0.2496 (0.25) | 0.0618 (0.0625) | 0.001 | 0.001 | 0.01170 | 0.01172 |
| exp., $\lambda=1$ | 128, 2, 0.005 | 112 | 0.5005 (0.5) | 0.2506 (0.25) | 0.000 | −0.003 | 0.00890 | 0.00889 |
| uniform on $[0.5,1.5]$ | 128, 2, 0.005 | 71 | 0.4999 (0.5) | 0.0831 (0.0833) | −0.001 | 0.000 | 0.01411 | 0.01402 |

Predicted values in brackets. For the uniform law the quantity tested is the spacing ahead mapped to $[0,1]$ by its predicted conditional law, which should be uniform. For comparison, the raw margin $x$ has a correlation with $d$ of −0.09, −0.27, −0.03 and −0.78 in the four rows.

**Limits.** Near threshold only. For $U>U_1$ rest is not a product event, and the statement becomes Corollary 6: the spacings ahead are fresh, conditioned on rest. With exponential spacings that conditioning has positive probability per site and leaves each spacing exactly exponential beyond a finite interval. That is the setting in which the lattice-gas proposal of `new_proposals.md` (Section 4) lacked control of the conditioning. I have not gone further.

## 6. Numerical test

`restlemma.c` is a new implementation of the rule, independent of the archive's code: minimax search ahead of the line over all sites, no window. It finds the state by zero-temperature relaxation, then a search in the band $\Gamma$, a jump to the first lower configuration found, and repetition.

**The implementation against the definition.** On 593 updates (rings of 3, box of 6 steps per site) the state reached equals the site-wise minimum of all configurations at rest in the box: 593 of 593.

**Test 1: the set identity, case by case.** For each landscape:

1. run from the start for 100 steps of the well, to a state $q$ at well position $w$;
2. redraw every cell ahead of $q$;
3. ask whether $q$ is at rest at $w$ in the new landscape;
4. if it is, run again from the start in the new landscape and compare the whole sequence of 100 states.

Theorem 5 says the sequences are identical whenever the answer in step 3 is yes.

| Setting | Landscapes | Redraws leaving $q$ at rest | Same final state | Same 100 states |
|---|---|---|---|---|
| ring 3, $c=0.2$, $m^2=0.1$, random field | 600 | 15 468 | 15 468 | 15 468 |
| ring 4, $c=1.0$, $m^2=0.1$, random field | 150 | 3 662 | 3 662 | 3 662 |
| ring 3, $c=0.2$, $m^2=0.2$, Brownian force | 592 | 61 262 | 61 262 | 61 262 |
| ring 6, $c=0.5$, $m^2=0.1$, random field, first cell kept | 60 | 2 864 | 2 864 | 2 864 |

$\Gamma=1$, grid step 0.2, random field of r.m.s. 1.58 per cell, as in `friction_identity_tested.md`.

- **The test is not empty.** In 508, 96, 564 and 54 of the landscapes an earlier state had examined cells that were then redrawn, 5 to 7 cells deep on average. The redraws at rest in those landscapes number 11 521, 1 782, 46 216 and 2 518, all with identical trajectories.
- **Multi-site saddles occur.** Of the jumps over a pass, 24 %, 38 %, 23 % and 34 % had a saddle with two or more displaced sites.
- **Control.** Redrawing one cell just behind $q$ changed the final state in 292 of 600, 77 of 150, 311 of 592 and 36 of 60 landscapes.
- The first two redraws of each landscape were rerun whether or not $q$ was still at rest. When it was not, the rerun never ended at $q$, as it must be.
- In the Brownian setting 8 landscapes and 13 reruns were dropped because the line ran off the end of the stored landscape.
- In the six-site setting the first cell ahead of each site was kept, to raise the share of redraws at rest (4.8 %; with every cell redrawn it was 0.9 % on the ring of 3).

**Test 2: the law.** By Corollary 6 the cells ahead of the state and a redraw conditioned on rest have the same law. For each landscape I computed the same observables from the actual cells ahead and from the first redraw at rest, and compared them in pairs.

The redraw is repeated until one leaves the state at rest, up to 4000 times. Landscapes where none did are left out; this does not bias the comparison, because whether a redraw succeeds does not depend on the actual cells ahead once the state is given.

| Observable | Random field: actual | redrawn | difference | Brownian: actual | redrawn | difference |
|---|---|---|---|---|---|---|
| force in the first cell ahead of site 0 (increment, for Brownian) | −1.702 | −1.703 | 0.001 ± 0.020 | −0.737 | −0.726 | −0.011 ± 0.007 |
| share of states with a pass onto lower ground below 1.25 Γ | 0.192 | 0.190 | 0.001 ± 0.007 | 0.039 | 0.036 | 0.003 ± 0.004 |
| the same below 2 Γ | 0.361 | 0.359 | 0.001 ± 0.008 | 0.104 | 0.102 | 0.002 ± 0.006 |
| height of that pass, when found below 3 Γ in both | 1.373 | 1.360 | 0.013 ± 0.015 | 1.761 | 1.834 | −0.073 ± 0.068 |
| activation volume of that pass | 3.05 | 2.90 | 0.15 ± 0.10 | 3.77 | 3.81 | −0.03 ± 0.29 |
| advance of the well to the next change of state | 1.536 | 1.540 | −0.004 ± 0.025 | 1.010 | 1.010 | 0.001 ± 0.017 |
| share changing within 0.5 | 0.258 | 0.265 | −0.007 ± 0.008 | 0.426 | 0.430 | −0.004 ± 0.009 |
| size of the next jump | 5.22 | 5.24 | −0.02 ± 0.11 | 2.21 | 2.15 | 0.06 ± 0.17 |

Random field: ring of 3, $c=0.2$, $m^2=0.1$, 5585 landscapes. Brownian force: ring of 3, $c=0.2$, $m^2=0.2$, 5665 landscapes (59 more were dropped because the line ran off the end of the stored landscape). Errors are standard errors of the paired difference.

- `ana_obs.py` prints 16 comparisons per ring; the table shows eight. Over all 32 the largest difference is 1.5 standard errors (the first row, Brownian), and seven exceed 1, where about ten would be expected by chance. The comparisons are not independent of each other.
- For scale: without the conditioning the first-cell force has mean zero. Rest shifts it by 1.7, more than one r.m.s.
- These two runs add 5585 and 5665 cases to Test 1, again all with identical trajectories. With the four runs of the table above that makes 94 506.

## 7. Errors and limits

1. **Grid only.** Everything proved is for heights on a grid. For continuous heights and Brownian forces the conditional law needs a limit that I have not taken (Section 4, remark 2).
2. **Fixed well position.** Corollary 6 is not the law at triggers. Section 5.3 derives that law but is not written as a proof.
3. **It is not locality.** Nothing here bounds the nucleus. Problem A keeps its content: the tightness of $\Theta$ under an explicit measure, and the law of $\gamma$. `hard_questions.md` (Section 2) proves the mildest form under that measure, for $\gamma$ fixed and bounded below; the law of $\gamma$ stays open.
4. **The tests.** Small rings, one value of $\Gamma$, 100 well steps from a flat start. Test 1 is exact case by case, so its strength is the number of cases, not their size. A failure that needs a ring longer than 6 or a nucleus wider than 3 sites would not show.
5. **Theorem A.** I rely on its statement for continuous heights only in remarks. Sections 2 to 4 are self-contained on the grid.
6. **Section 5.5.** Successive samples of the chain are half a spacing apart and not independent, so the quoted error of 0.001 on the means may be too small by a factor of about two.
7. Lemma 1 is so short that I expect it is known in the literature on submodular landscapes or on monotone dynamics. I have not searched.

## Files

- `code/rest/restlemma.c`: the rule on a small ring and the two tests. `queue.sh`: the runs. `R1.out` to `R4.out`: Test 1. `B1.obs`, `B3.obs`, `B1.out`, `B3.out`, `ana_obs.py`: Test 2. `cuspmargins.py`, `C1.out` to `C4.out`: Section 5.5.
- Nothing in the archive was changed.
