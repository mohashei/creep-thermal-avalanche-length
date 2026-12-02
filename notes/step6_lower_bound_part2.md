# Step 6, the lower bound, part 2: one hypothesis instead of three, local identities, what locality gives, Arrhenius jitter without a logarithm

29 November 2026 (UTC). Written by Claude (subagent). Nobody has checked this note.

This continues `step6_lower_bound.md` ("part 1") and does not replace it. It is theory. One script hunts for counterexamples to the deterministic statements, and a second evaluates the one-particle case by exact sums; both are described in Section 8 and labelled where they are mentioned. Neither is a simulation of the physics, and neither is evidence for any statistical statement about coupled sites.

## 0. Summary

**Question.** What, beyond the exact identities, makes finite dimension different from the fully connected model, and can it be proved?

**Answer.**

- **The three hypotheses of part 1 are one.** Stationarity and the resampling of the trigger's threshold give an exact balance: the avalanche a site would launch has the same law whether the site is at threshold or a distance $x$ from it. From this, cuts and pre-emptions bound each other. The lower bound of part 1 follows from the "backward" pair alone (trigger quiet for $2a$ before; early launch loses little) or from the "forward" pair alone (with the trigger held, nothing reaches it or sweeps its bulk for $2a$). **Hypothesis (P) is a consequence of (H1 before) and (H2)**, for a threshold density that is smooth on the scale $\delta$. No equal-time two-seed statement is needed. Proved (Theorem 2.4).
- **In dimension zero the lower bound is proved.** For one particle the forward pair vanishes identically, so $D_{22'}\ge(1-4c_\varphi\delta)^2\chi\langle|g-g'|\rangle\delta/m^2$ at every $m$ (Corollary 2.6). With the upper bound of part 1 this is linear response on both sides, uniformly in the size of the avalanches.
- **What is left is one statement about ordinary avalanche sequences**, (B): weighted by $S^2$, large avalanches launched by a site that a smaller event left within $2\delta$ of threshold less than $2a$ earlier have frequency $O(\lambda)$. In words: no anomalously large aftershocks. It is not proved.
- **Local identities.** The pair identity has an exact local form, and there is an exact third-cumulant identity for the weight $S_1(x)\,S_2(y)S_2(z)$. The first removes the "one correlated volume" restriction and covers cuts at several marginal sites. Neither reaches (B): (B) is localised at the trigger of the later avalanche, which is not a displacement weight.
- **Locality.** With every kick at least $\kappa_{\min}>2\delta$, "left within $2\delta$ by a kick" is at most $2\delta\varrho/\kappa_{\min}$ times as likely as "toppled by that kick", in the same landscape. This turns the first half of (B) into a statement without $\delta$ about single avalanches. It does not prove it.
- **The reduction needs a smooth threshold density at the thresholds of triggers.** For a density with a hard lower edge it fails: a rigid block of many sites has infinite kicks, satisfies the backward pair, violates (P), and its $\pm1$ timing is narrowed. With a smooth density the same block is harmless, because its weakest threshold is isolated.
- **Two mechanisms narrow the timing**, and they are different. (M1) *Soft feedback*: kicks smaller than $\delta$ add up to a drift; the well stiffness $m^2$ is replaced by $m^2(1+\Upsilon)$. This is what happens in the fully connected model, for every jitter law. It is absent for finite range with $\kappa_{\min}>\delta$, and vanishes as $\lambda^{\alpha/d}$ for a kernel $r^{-(d+\alpha)}$, $\alpha>0$. (M2) *Redundant launchers*: many sites each able to launch the same event with a strong kick. This narrows bounded jitter and not Arrhenius jitter.
- **Arrhenius jitter.** The logarithm $\ln(Np_0\delta)$ of part 1 is an artefact. Absorbing the rare large jitters into the landscape gives an exact lower bound with a window that is a fixed multiple of $a$. A real logarithm appears only if many sites can launch the same bulk, and then it is the logarithm of their number.

| # | Statement | Where | Status |
|---|---|---|---|
| 1 | Twin algebra: $A+D=A^-+C$; $R_{\rm cut}\le(S-S^-)_++2R_{\rm pre}$ and the mirror image | 2.1 | proved |
| 2 | Twin transfer: sums over avalanches seen as late twin equal sums seen as early twin, up to $e^{\pm c_\varphi x}$ | 2.2 | proved |
| 3 | The early twin has the avalanche law (any function of its size) | 2.2 | proved |
| 4 | Duality: $\pi_{\rm loc}+\pi_{\rm cut}+\pi_{\rm pre}\le4c_\varphi\delta+3\pi^-+(6e^{2c_\varphi\delta}+1)\tilde\pi_{\rm cut}$, and the same with $\pi^+,\hat\pi_{\rm pre}$ | 2.3 | proved, for a threshold density obeying (R) |
| 5 | Hence $D_{22'}\ge(1-4c_\varphi\delta-3\pi^--(6e^{2c_\varphi\delta}+1)\tilde\pi_{\rm cut})_+^2\,\chi\langle|g-g'|\rangle\delta/m^2$; (P) and (H1 after) follow from (H1 before), (H2) | 2.3 | proved (given stationarity and (R)) |
| 5a | **One particle** ($N=1$, or uncoupled sites): $D_{22'}\ge(1-4c_\varphi\delta)^2\chi\langle|g-g'|\rangle\delta/m^2$ at every $m$. The lower bound is a theorem in dimension zero | 2.3 | proved (given stationarity and (R)) |
| 6 | Second-order sum rule from the tilt symmetry: $\sum_{e\ne e'}(2H_{e\to e'}-J_{ee'})=-\sum_e\mathbb E[\varphi'(F_e)K_e]$ | 2.4 | derived |
| 7 | Equal-time two-seed function as an exact expression; (P) to first order in $\delta$ is $\mathfrak T/\mathfrak T_0\le Cm^{-(2-\zeta)}$ | 2.4 | derived |
| 8 | Local pair identity $\mathcal P_{ij}(W)=1-C''_{ij}(W)/m^4$ | 3.1 | proved |
| 9 | Third-cumulant identity for the weight $S_1(i)S_2(j)S_2(k)$ | 3.2 | proved (formal; smoothness off the diagonal assumed) |
| 10 | "One correlated volume" in Proposition 4.3 of part 1 is replaced by a local bound plus an extent cutoff | 3.3 | proved, given item 8 |
| 11 | Cuts at several marginal sites need no third cumulant | 3.3 | proved (they are in item 4 and in Proposition 4.3 of part 1) |
| 12 | (H1), (H2) do not reduce to finiteness of cumulant derivatives | 3.3 | argued (the reason is stated; no theorem) |
| 13 | Near miss against toppling: ratio at most $2\delta\varrho/\kappa_{\min}$ | 4.1 | proved |
| 14 | $\pi^-\le2\delta\,[(\varrho/\kappa_{\min})\mathfrak S_{\rm kick}+\|\varphi\|_\infty\mathfrak S_{\rm entry}]$ with sums that do not contain the jitter | 4.2 | proved |
| 15 | Soft quiet: if kicks to the held trigger total $\epsilon\delta$ in the window, it is pivotal for $|w-w_s|<(1-\epsilon)a$ | 4.3 | proved |
| 16 | Rigid block: exactly one particle with threshold $\min_i\theta_i$; Arrhenius jitter not narrowed at all; $\pm1$ jitter narrowed by $1/n_B$ when the threshold density has a hard lower edge | 4.4 | proved (reduction and Arrhenius); derived ($\pm1$ scaling) |
| 17 | Without (R) the duality fails and (P) is independent of the backward pair; with (R) I know no finite-range case in which (P) fails | 4.4 | first: shown by item 16; second: open |
| 18 | Sparse random graph: $\kappa>2\delta$: linear law up to $O(aK)$; $\kappa\ll\delta$: $D\simeq\chi\delta/(m^2+c)$ | 5.2 | derived |
| 19 | $D\simeq\chi\delta/[m^2(1+\Upsilon)]$ with $\Upsilon$ the sub-$\delta$ feedback; reproduces the fully connected $n_\delta^{-1/2}$ | 5.1, 5.3 | derived in the solvable cases; the general formula is argued |
| 20 | Short-range line: $\Upsilon=0$. Long-range $\alpha=1$: $\Upsilon\sim\lambda^{\alpha/d}$, and disturbance probability $\sim\lambda^{\alpha/(d+\alpha)}$. Both on the "trigger decides" side | 5.5 | exact (first); argued (second) |
| 21 | Arrhenius: $D^{\rm Arr}_{22'}\ge\langle|g-g'|\rangle_c\,\tilde\chi\,\tilde\kappa\,\delta/m^2$ with outliers absorbed; no logarithm of the size | 6.1 | proved (given stationarity of the absorbed ensemble) |
| 22 | The logarithm $\ln(Np_0\delta)$ is an artefact; the real one is $\ln(1+n_L)$ | 6.2 | first: proved by item 21; second: argued |
| 23 | (B) itself | 7 | open |

**Status words** as in part 1: numbered statements are proved under the assumptions they name unless their text says derived or argued.

## 1. Notation and what is used from part 1

Everything is as in part 1. In brief:

- A threshold is $e=(t,k)$. $n^{\rm fr}_0$, $n^{\rm ki}_0$ are the unjittered states with $e$ held (frozen) or removed (kicked); neither contains $\theta_e$. $F_e(w)$ is the frozen force. $K_e(w)=\sum_i[u_i(n^{\rm ki}_0(w))-u_i(n^{\rm fr}_0(w))]$ is the kick avalanche. $e$ triggers at $w_s$ when $F_e(w_s)=\theta_e$, and the avalanche is then $K_e(w_s)$.
- $a=\delta/m^2$; $\langle\!\langle\cdot\rangle\!\rangle$ is the $S^2$-weighted average over avalanches of the stationary unjittered state; $\rho\langle S\rangle=N$; $\chi=m^4\langle S^2\rangle/2\langle S\rangle$.
- Assumptions (S) stationarity, (I) independent thresholds with density $\varphi$, (R) $|\ln\varphi(\theta)-\ln\varphi(\theta')|\le c_\varphi|\theta-\theta'|$.
- **Lemma 1.1 of part 1 (trigger formula).** For $\Psi\ge0$ free of $\theta_e$: $\mathbb E\sum_{w_s\in J:\,e\text{ triggers}}\Psi(w_s)=m^2\int_J\mathbb E[\varphi(F_e(w))\Psi(w)]\,dw$.
- **Theorem 4.1 of part 1.** $D_{22'}\ge(1-\pi_{\rm loc}-\pi_{\rm cut}-\pi_{\rm pre})_+^2\,\chi\langle|g-g'|\rangle\delta/m^2$ for jitter in $[-1,1]$.
- (H1): $\pi_{\rm loc}\le C_1\lambda$. (H2): the part of $\pi_{\rm cut}$ with a small early launch is $\le C_2\lambda$. (P): $\pi_{\rm pre}\le C_3\lambda$.

## 2. Twins: cuts and pre-emptions balance

### 2.1 Twins

Fix a threshold $e=(t,k)$, a length $x>0$ in units of force, and two positions $w'<w$ with $w-w'=x/m^2$. Everything below is computed from the landscape without $\theta_e$.

- **Calm stretch** $\mathcal C$: $t$ is in well $k$ in the frozen copy at $w'$, and the frozen copy topples no neighbour of $t$ while the well goes from $w'$ to $w$. Then $F_e(w)=F_e(w')+x$.
- **Early twin** $A^-_i=u_i(n^{\rm ki}_0(w'))-u_i(n^{\rm fr}_0(w'))$, size $S^-=K_e(w')$. **Late twin** $A_i=u_i(n^{\rm ki}_0(w))-u_i(n^{\rm fr}_0(w))$, size $S=K_e(w)$. They are what $e$ launches if it fires at $w'$ or at $w$.
- $C_i=u_i(n^{\rm ki}_0(w))-u_i(n^{\rm ki}_0(w'))\ge0$: motion of the kicked copy between $w'$ and $w$. $D_i=u_i(n^{\rm fr}_0(w))-u_i(n^{\rm fr}_0(w'))\ge0$: motion of the frozen copy.
- $R_{\rm cut}=\sum_i\min(A_i,C_i)$: the part of the late twin that an early launch leaves undone. $R_{\rm pre}=\sum_i\min(A^-_i,D_i)$: the part of the early twin that is swept, with $e$ held, before the late launch.

For $x=2\delta$, $w=w_s$: $R_{\rm cut}$ is $R^*_{\rm cut}$ of part 1 for the avalanche triggered at $w_s$. For $x=2\delta$, $w'=w_s$: $R_{\rm pre}$ is $R^*_{\rm pre}$ of part 1.

**Lemma 2.1 (algebra).** Site by site $A_i+D_i=A^-_i+C_i$. Hence

1. $(S-S^-)_+\le R_{\rm cut}$ and $(S^--S)_+\le R_{\rm pre}$;
2. $R_{\rm cut}\le(S-S^-)_++2R_{\rm pre}$ and $R_{\rm pre}\le(S^--S)_++2R_{\rm cut}$;
3. $S\,R_{\rm cut}\le2[S^2-(S^-)^2]_++2S^-R_{\rm pre}$ and $S^-R_{\rm pre}\le2[(S^-)^2-S^2]_++2S\,R_{\rm cut}$.

*Proof.* Both sides of the identity are $u_i(n^{\rm ki}_0(w))-u_i(n^{\rm fr}_0(w'))$. *1.* $(A_i-A^-_i)_+=(C_i-D_i)_+$ is at most $C_i$ and at most $A_i$. Sum, and use the mirror image. *2.* I claim $\min(A_i,C_i)\le(A_i-A^-_i)_++\min(A^-_i,D_i)$. If $C_i\le A_i$ and $A_i\ge A^-_i$: $C_i=(A_i-A^-_i)+D_i$ and $C_i\le A_i=(A_i-A^-_i)+A^-_i$. If $C_i\le A_i<A^-_i$: $C_i=D_i-(A^-_i-A_i)\le D_i$ and $C_i<A^-_i$. If $C_i>A_i$: then $D_i>A^-_i$, and $A_i\le(A_i-A^-_i)_++A^-_i$. Sum over $i$: $R_{\rm cut}\le\sum_i(A_i-A^-_i)_++R_{\rm pre}$, and $\sum_i(A_i-A^-_i)_+=(S-S^-)+\sum_i(A^-_i-A_i)_+\le(S-S^-)+R_{\rm pre}$ by 1. *3.* $S(S-S^-)_+\le[S^2-(S^-)^2]_+$. And $S\,R_{\rm pre}\le S^-R_{\rm pre}+(S-S^-)_+S^-\le S^-R_{\rm pre}+\tfrac12[S^2-(S^-)^2]_+$ because $R_{\rm pre}\le S^-$. Insert in 2. $\square$

### 2.2 The transfer, and the law of the early twin

For a true avalanche triggered by $e$ at $w_s$ there are two ways to read it:

- as the **late** twin: $w=w_s$, $w'=w_s-x/m^2$. Write $\mathcal C^-$ for the calm stretch before it.
- as the **early** twin: $w'=w_s$, $w=w_s+x/m^2$. Write $\mathcal C^+$ for the calm stretch after it with $e$ held.

Define the two sums, for $\Psi\ge0$ a function of the twin pair (hence free of $\theta_e$):

$$\mu_L(\Psi)=\frac{1}{\rho\langle S^2\rangle}\,\mathbb E\!\!\sum_{A\text{ per unit }w}\!\!\mathbb 1_{\mathcal C^-}\,\Psi(\text{pair with }A\text{ late}),\qquad\mu_E(\Psi)=\frac{1}{\rho\langle S^2\rangle}\,\mathbb E\!\!\sum_{A\text{ per unit }w}\!\!\mathbb 1_{\mathcal C^+}\,\Psi(\text{pair with }A\text{ early}).$$

**Lemma 2.2 (transfer).** Assume (S), (I). Then $\mu_L(\Psi)=\mu_E(\varpi\Psi)$ with $\varpi=\varphi(\theta_e+x)/\varphi(\theta_e)$. Under (R), $e^{-c_\varphi x}\mu_E(\Psi)\le\mu_L(\Psi)\le e^{c_\varphi x}\mu_E(\Psi)$.

*Proof.* By the trigger formula, $\rho\langle S^2\rangle\mu_L(\Psi)=m^2\sum_e\mathbb E[\varphi(F_e(w))\mathbb 1_{\mathcal C}\Psi]$ at a fixed $w$. On $\mathcal C$, $F_e(w)=F_e(w')+x$. So this is $m^2\sum_e\mathbb E[\varphi(F_e(w'))\,\varpi\,\mathbb 1_{\mathcal C}\Psi]$ with $\varpi=\varphi(F_e(w')+x)/\varphi(F_e(w'))$. By the trigger formula at $w'$, read backwards, and stationarity, this is the sum over avalanches triggered at $w'$, where $\theta_e=F_e(w')$. $\square$

In words: lowering the trigger's threshold by $x$ turns "an avalanche at $w$ with a calm stretch before it" into "an avalanche at $w'$ whose trigger, if held, has a calm stretch after it", one to one, at a cost $\varpi$ in density. Checked as a deterministic statement (the lowered landscape has $e$ triggering at $w'$ with avalanche $A^-$, and then moves by $C$): no violation in 9 644 trials (Section 8).

**Proposition 2.3 (the early twin has the avalanche law).** For every function $\psi\ge0$,
$$\mathbb E\sum_A\mathbb 1_{\mathcal C^-}\,\psi(S^-_A)=\mathbb E\sum_A\mathbb 1_{\mathcal C^+}\,\varpi\,\psi(S_A).$$
So, up to $e^{\pm c_\varphi x}$ and the calm events, the avalanche that a site would launch a stretch $x$ before it reaches threshold has the law of avalanches. The size a site would launch does not know how far the site is from threshold.

*Proof.* Lemma 2.2 with $\Psi=\psi(S^-)$; for a pair read with the true avalanche early, $S^-$ is the true size. $\square$

This is the content of the tilt symmetry at the level of one site. Its consequence: on average, what early launches lose to cuts they gain from what has not yet been pre-empted. If on-time launches were often much larger than early ones, early ones would have to be larger elsewhere, and that is pre-emption.

### 2.3 Duality

Take $x=2\delta$. Four frequencies, all weighted by $S^2$, all of the unjittered stationary state:

- $\pi^-=\langle\!\langle\mathbb 1_{(\mathcal C^-)^c}\rangle\!\rangle$: the trigger or a neighbour was disturbed less than $2a$ before. (H1 before.)
- $\tilde\pi_{\rm cut}=\langle\!\langle\mathbb 1_{\mathcal C^-}R_{\rm cut}/S\rangle\!\rangle=\mu_L(S\,R_{\rm cut})$: launched $2a$ early, the avalanche is cut. ($\ge\pi_{\rm cut}$ of part 1.)
- $\pi^+=\langle\!\langle\mathbb 1_{(\mathcal C^+)^c}\rangle\!\rangle$: with the trigger held, a neighbour of it topples within $2a$. (H1 after.)
- $\hat\pi_{\rm pre}=\langle\!\langle\mathbb 1_{\mathcal C^+}R_{\rm pre}/S\rangle\!\rangle=\mu_E(S^-R_{\rm pre})$: with the trigger held, part of its avalanche is swept within $2a$. ($\ge\pi_{\rm pre}$ of part 1.)

**Theorem 2.4 (duality).** Assume (S), (I), (R). With $\varsigma=2c_\varphi\delta$:

$$\pi^-\le\varsigma+\pi^++2e^{\varsigma}\hat\pi_{\rm pre},\qquad\tilde\pi_{\rm cut}\le2\varsigma+2(\pi^+-\pi^-)+6e^{\varsigma}\hat\pi_{\rm pre},$$
$$\pi^+\le\varsigma+\pi^-+2e^{\varsigma}\tilde\pi_{\rm cut},\qquad\hat\pi_{\rm pre}\le2\varsigma+2(\pi^--\pi^+)+6e^{\varsigma}\tilde\pi_{\rm cut}.$$

Hence, for the three frequencies of Theorem 4.1 of part 1,

$$\pi_{\rm loc}+\pi_{\rm cut}+\pi_{\rm pre}\ \le\ 4c_\varphi\delta+3\pi^-+(6e^{2c_\varphi\delta}+1)\,\tilde\pi_{\rm cut}\qquad\text{and also}\qquad\le\ 4c_\varphi\delta+3\pi^++(6e^{2c_\varphi\delta}+1)\,\hat\pi_{\rm pre}.$$

*Proof.* $\mu_L(S^2)=1-\pi^-$ and $\mu_E((S^-)^2)=1-\pi^+$ by definition. By Lemma 2.2, $\mu_L((S^-)^2)\ge e^{-\varsigma}(1-\pi^+)$ and $\mu_L(S^-R_{\rm pre})\le e^{\varsigma}\hat\pi_{\rm pre}$.

- *Gain is pre-emption.* $[(S^-)^2-S^2]_+\le2S^-(S^--S)_+\le2S^-R_{\rm pre}$ by Lemma 2.1. So $\mu_L([(S^-)^2-S^2]_+)\le2e^\varsigma\hat\pi_{\rm pre}$.
- *First inequality.* $1-\pi^-=\mu_L(S^2)\ge\mu_L((S^-)^2)-\mu_L([(S^-)^2-S^2]_+)\ge e^{-\varsigma}(1-\pi^+)-2e^\varsigma\hat\pi_{\rm pre}$.
- *Loss is at most gain.* $\mu_L([S^2-(S^-)^2]_+)=\mu_L(S^2-(S^-)^2)+\mu_L([(S^-)^2-S^2]_+)\le(1-\pi^-)-e^{-\varsigma}(1-\pi^+)+2e^\varsigma\hat\pi_{\rm pre}\le\varsigma+\pi^+-\pi^-+2e^\varsigma\hat\pi_{\rm pre}$.
- *Second inequality.* Lemma 2.1, item 3: $\tilde\pi_{\rm cut}=\mu_L(SR_{\rm cut})\le2\mu_L([S^2-(S^-)^2]_+)+2\mu_L(S^-R_{\rm pre})$.
- The second line is the mirror image: exchange early and late, $\mu_L$ and $\mu_E$, and use $\mu_E(S^2)\ge e^{-\varsigma}(1-\pi^-)$, $\mu_E(SR_{\rm cut})\le e^{\varsigma}\tilde\pi_{\rm cut}$.
- *Last claim.* $\pi_{\rm loc}\le\pi^-+\pi^+$, $\pi_{\rm cut}\le\tilde\pi_{\rm cut}$, $\pi_{\rm pre}\le\hat\pi_{\rm pre}$. Insert the bound for $\hat\pi_{\rm pre}$ from the second line: the sum is at most $2\varsigma+3\pi^--\pi^++(6e^\varsigma+1)\tilde\pi_{\rm cut}$. The other form uses the bound for $\tilde\pi_{\rm cut}$ from the first line. $\square$

Counterexample hunt on Lemma 2.1 with $A,A^-,C,D$ computed from random landscapes: none in 9 644 trials.

**Corollary 2.5.** Assume (S), (I), (R). For jitter in $[-1,1]$, at every $\delta$, $m$, $N$,

$$D_{22'}\ \ge\ \big(1-4c_\varphi\delta-3\pi^--(6e^{2c_\varphi\delta}+1)\,\tilde\pi_{\rm cut}\big)_+^2\ \chi\,\langle|g-g'|\rangle\,\frac{\delta}{m^2}.$$

So the lower bound follows from the single hypothesis

- **(B)** $\pi^-+\tilde\pi^{\rm II}_{\rm cut}\le C_B\lambda$, where $\tilde\pi^{\rm II}_{\rm cut}$ is the part of $\tilde\pi_{\rm cut}$ with $R_{\rm cut}>S^-$,

together with the bound on the other part, $\tilde\pi^{\rm I}_{\rm cut}\le2e^{2c_\varphi\delta}\int_0^{2a}\mathcal P/\rho\langle S^2\rangle$ (Proposition 4.3 of part 1; its proof uses only the calm stretch before). **(P) and the "after" half of (H1) are then theorems:** $\hat\pi_{\rm pre}\le4c_\varphi\delta+2\pi^-+6e^{2c_\varphi\delta}\tilde\pi_{\rm cut}$.

**Corollary 2.6 (one particle).** Let $N=1$, or let the sites be uncoupled ($c=0$). Assume (S), (I), (R) and jitter in $[-1,1]$. Then at every $m$ and every $\delta$ with $4c_\varphi\delta<1$,
$$D_{22'}\ \ge\ (1-4c_\varphi\delta)^2\ \chi\,\langle|g-g'|\rangle\,\frac{\delta}{m^2}.$$

*Proof.* With the particle held nothing moves that could touch it or its avalanche: $\mathcal C^+$ always holds and $D_i=0$ on the support of $A^-$, so $\pi^+=\hat\pi_{\rm pre}=0$ and $\pi_{\rm pre}=0$. Theorem 2.4 gives $\pi^-\le2c_\varphi\delta$ and $\tilde\pi_{\rm cut}\le4c_\varphi\delta-2\pi^-$, so $\pi_{\rm loc}+\pi_{\rm cut}\le4c_\varphi\delta$. Then Theorem 4.1 of part 1. $\square$

For one particle the avalanche is a run through many wells, of mean length $1/(p_0m^2)$, and the scaling variable is $\delta$ itself ($\zeta=2$, up to the logarithms that $p_0$ may carry). So this is the lower bound of step 6 in dimension zero, uniformly in $m$, with $\lambda_0$ of order $1/c_\varphi$. Together with Proposition 4.2 of part 1 it brackets $D_{22'}$ between $(1-4c_\varphi\delta)^2\chi$ and $e^{2c_\varphi\delta}\chi_\delta$ times $\delta/m^2$ for $\pm1$ jitter. A plausibility check of the size $c_\varphi\delta$, not part of the proof: a trigger entered its well less than $2a$ before only if its threshold lies within $2\delta$ above the force at entry, and under (R) the hazard rate $\varphi/(1-\Phi)$ is at most $c_\varphi$. The corollary says nothing about coupled sites: there the forward pair is the whole difficulty.

Counterexample hunt, by exact sums over wells and not by simulation (`check_one_particle.py`, Section 8): for Laplace and logistic threshold densities ($c_\varphi=1$), $m^2$ from $1$ to $0.01$ (mean avalanche from 2 to 200 wells) and $\delta$ from $0.01$ to $0.2$, $D_{22'}/(\chi\delta/m^2)$ lies between $0.964$ and $0.999$, inside the bracket in all 40 cases, and at fixed $\delta$ it converges as $m\to0$ ($0.985$ at $\delta=0.1$).

**What (B) says.** Both terms are "prepared launches". $\pi^-$: the trigger of a large avalanche was touched less than $2a$ before. $\tilde\pi^{\rm II}_{\rm cut}$: launched $2a$ early the trigger launches little, and the bulk follows from a site that this small launch leaves within $2\delta$ of threshold. Both are large avalanches launched by a site that a smaller event has just left near threshold. (B) is a statement about successive avalanches of one unjittered run. It could be measured.

**Consistency.** In the fully connected model both sides fail together ($\pi^-$, $\pi^+$, $\hat\pi_{\rm pre}$ and the prepared part of $\tilde\pi_{\rm cut}$ are all near one; part 1, 7.5).

**The role of (R).** The theorem needs $c_\varphi\delta$ small: the threshold density must vary little over $2\delta$ **at the thresholds of the triggers**. That is a condition on $\delta$ and on the density, not on $\lambda$. It is essential. If the density has a hard lower edge and triggers are selected at that edge, the transfer has no early twin for them ($\varpi$ is not bounded), and the theorem fails; Section 4.4 has an example in which the backward pair vanishes and the forward pair is one. For a density with edges the statement should carry, on each right side, the $S^2$-weighted frequency of triggers whose threshold lies within $2\delta$ of an edge. I have not written that version out.

### 2.4 The infinitesimal form: the sum rule of the tilt symmetry

**Derived.** Lower each threshold $e$ by $h_e\ge0$ at fixed $w$ and let $\bar U(h)$ be the mean total displacement this causes. For a uniform $h$ it is a displacement of the well: $\bar U(h\mathbf 1)=Nh/m^2$ exactly. So all second derivatives sum to zero. By Lemma 3.1 of part 1, $\partial_e\bar U=\mathbb E[\varphi(F_e+h_e)K_e]$ with $F_e,K_e$ computed with the other thresholds lowered. Differentiating again, with $e'$ held or not:

- $F_{e|e'}$, $K_{e|e'}$: frozen force and kick avalanche of $e$ with $e'$ held; $K_{ee'}$: what toppling both launches; $F^{\,\rm after\,e}_{e'}$: the force on $e'$, held, after $e$'s avalanche.
- $H_{e\to e'}=\mathbb E\big[\varphi(F_{e|e'})\,\varphi(F^{\,\rm after\,e}_{e'})\,(K_{ee'}-K_{e|e'})\big]$: the density of "$e$ at threshold, and $e'$ exactly at threshold once $e$'s avalanche has stopped", weighted by what $e'$ adds. Successive launches at zero separation.
- $J_{ee'}=\mathbb E\big[\varphi(F_{e|e'})\,\varphi(F_{e'|e})\,K_{ee'}\big]$: the density of "both at threshold at once", weighted by what they launch together. Simultaneous seeds.

$$\sum_{e\neq e'}\big(2H_{e\to e'}-J_{ee'}\big)=-\sum_e\mathbb E\big[\varphi'(F_e)K_e\big].$$

For a pair that does not interact, $2H-J$ vanishes term by term. What remains on the left is, for $H$, the gain from sites that an avalanche leaves exactly at threshold (healed near-misses), and for $J$, the redundancy $K_{e|e'}+K_{e'|e}-K_{ee'}$ of two seeds whose avalanches overlap. So **the super-additive part (a second kick heals a near miss) equals the sub-additive part (two seeds share an avalanche), up to the slope of the threshold density.** This is Proposition 2.3 for the first moment and $x\to0$. It bounds either part by the other; it bounds neither alone. Theorem 2.4 is the same statement for the second moment and a finite window.

**The equal-time two-seed function.** Resampling two thresholds gives exact expressions. With $\mathfrak T_0=\sum_e\mathbb E[\varphi(F_e)K_e^2]=\rho\langle S^2\rangle/m^2$ and $K^\bullet_e$ the avalanche of $e$ when $e'$ is free and just above threshold,

$$\mathfrak T_{\rm reach}=\sum_{e\ne e'}\mathbb E\big[\varphi(F_{e|e'})\varphi(F_{e'|e})\,(K^\bullet_e)^2\,\mathbb 1\{K_{e'|e}\text{ topples a neighbour of }t_e\}\big],\qquad\mathfrak T_{\rm ov}=\sum_{e\ne e'}\mathbb E\big[\varphi(F_{e|e'})\varphi(F_{e'|e})\,K^\bullet_e\sum_i\min(K^\bullet_{e,i},K_{e'|e,i})\big],$$

and at fixed size $\pi^+=2\delta\,\mathfrak T_{\rm reach}/\mathfrak T_0+O(\delta^2)$, $\hat\pi_{\rm pre}=2\delta\,\mathfrak T_{\rm ov}/\mathfrak T_0+O(\delta^2)$. So to first order in $\delta$, (P) is $\mathfrak T/\mathfrak T_0\le C\,m^{-(2-\zeta)}$. In the fully connected model $\mathfrak T/\mathfrak T_0=Np_0$. By Theorem 2.4 nothing has to be assumed about $\mathfrak T$.

## 3. Exact identities for local sizes

Let $\mathfrak f_i(w)=m^2(w-u_i(w))$, the force of the well on site $i$. Its sum over sites is $m^2N(w-\bar u)$, minus the total pinning force. Assume (S), with every site of mean velocity one.

### 3.1 The local pair identity

Let $C_{ij}(W)=\mathrm{Cov}(\mathfrak f_i(w),\mathfrak f_j(w+W))$ and, for $W>0$, let $\mathcal P_{ij}(W)$ be the density of ordered pairs of avalanches a distance $W$ apart, weighted by the displacement of site $i$ in the first and of site $j$ in the second.

**Proposition 3.1.** For $W>0$, $\ \mathcal P_{ij}(W)=1-C''_{ij}(W)/m^4$. At $W=0$ the cusp is $C'_{ij}(0^-)-C'_{ij}(0^+)=m^4\rho\langle A_iA_j\rangle$, with $A_i$ the displacement of site $i$ in one avalanche.

*Proof.* For disjoint small windows $h,h'$ a distance $W$ apart, $\mathbb E[\Delta u_i\,\Delta'u_j]=\mathcal P_{ij}(W)hh'$. And $\Delta u_i=h-\Delta\mathfrak f_i/m^2$ with $\mathbb E\Delta\mathfrak f_i=0$, so the left side is $hh'+m^{-4}\mathbb E[\Delta\mathfrak f_i\Delta'\mathfrak f_j]=hh'(1-C''_{ij}(W)/m^4)$. The cusp is the same computation with one avalanche in both windows. $\square$

Summed over $i,j$ it is the pair identity, since $\sum_{ij}C_{ij}=N\Delta$.

### 3.2 A third-cumulant identity

Let $C^{(3)}_{ijk}(w_1,w_2,w_3)$ be the third cumulant of $\mathfrak f_i(w_1),\mathfrak f_j(w_2),\mathfrak f_k(w_3)$, and $\mathcal P^{(1,2)}_{i;jk}(W)$ the density of ordered pairs of avalanches at separation $W\neq0$ weighted by the displacement of site $i$ in the first and by the product of the displacements of sites $j$ and $k$ in the second.

**Proposition 3.2.**
$$\mathcal P^{(1,2)}_{i;jk}(W)=\rho\langle A_jA_k\rangle+\frac1{m^6}\Big[\partial_{w_1}\partial_{w_2}C^{(3)}_{ijk}\Big]_{w_2=w_3^-}^{w_2=w_3^+},\qquad w_3-w_1=W .$$
The bracket is the jump of $\partial_1\partial_2C^{(3)}$ across the diagonal $w_2=w_3$. Summed over $j,k$ the weight is $S_1(i)\,S_2^2$: one earlier avalanche moving site $i$, and the square of the later one.

*Proof.* Let $q_{jk}(w)=\sum_{A\text{ before }w}A_jA_k$. For processes that move by jumps and a smooth drift, $d(\mathfrak f_j\mathfrak f_k)=\mathfrak f_j^-d\mathfrak f_k+\mathfrak f_k^-d\mathfrak f_j+m^4dq_{jk}$, with $\mathfrak f^-$ the value just before. Multiply by $\dot u_i(w_1)$, $w_1\ne w_2$, and average. With $\Phi(w_2,w_3)=\mathbb E[\dot u_i(w_1)\mathfrak f_j(w_2)\mathfrak f_k(w_3)]$: the left side is $\partial_2\Phi|_{w_2=w_3^-}+\partial_3\Phi|_{w_3=w_2^+}$; the first two terms on the right are $\partial_3\Phi|_{w_3=w_2^+}$ and $\partial_2\Phi|_{w_2=w_3^+}$. So $m^4\mathcal P^{(1,2)}=\partial_2\Phi|_{w_2=w_3^-}-\partial_2\Phi|_{w_2=w_3^+}$. Insert $\dot u_i=1-\dot{\mathfrak f}_i/m^2$. The term without $\dot{\mathfrak f}_i$ gives the cusp of $C_{jk}$, which is $m^4\rho\langle A_jA_k\rangle$. In the other, only the third cumulant has a jump across $w_2=w_3$. $\square$

Check: for independent avalanches $C^{(3)}\propto\min(w_1,w_2,w_3)$, the bracket vanishes for $w_1<w_2,w_3$, and the pairs are uncorrelated, as they should be. I assume $C^{(3)}$ is twice differentiable away from the diagonals; I have not looked for conditions.

### 3.3 What these identities reach, and what they do not

**The restriction to one correlated volume: reduced.** Let $V_r$ be the number of sites within distance $r$ of a site.

**Proposition 3.3.** Assume (S), (I), (R). For every $r$,
$$\tilde\pi^{\rm I}_{\rm cut}\ \le\ \frac{2e^{2c_\varphi\delta}}{\rho\langle S^2\rangle}\sum_{|i-j|\le r}\int_0^{2a}\mathcal P_{ji}(W)\,dW\ +\ \epsilon_r,\qquad\epsilon_r=\big\langle\!\big\langle\mathbb 1\{\mathrm{diam}(\mathrm{supp}A\cup\mathrm{supp}A^-)>r\}\big\rangle\!\big\rangle .$$
If $\sum_{|i-j|\le r}C''_{ji}(W)\ge-b\,m^4NV_r$ on $(0,2a]$, the first term is at most $2e^{2c_\varphi\delta}(1+b)\,aV_rm^4/\chi$. With $r=\mathsf KL_m$ this is $C\,\mathsf K^d(1+b)\lambda/\tilde\chi$, at any system size.

*Proof.* As Proposition 4.3 of part 1, up to $S\,R_{\rm cut}\le2S^-R_{\rm cut}\le2\sum_j\sum_{i\in\mathrm{supp}A}A^-_jC_i$. If the two supports lie within a set of diameter $r$, only pairs with $|i-j|\le r$ occur. After the transfer the sum is over true avalanches $A'$ and the motion of site $i$ in the $2a$ that follow, weighted by $A'_j$: that is $\int_0^{2a}\mathcal P_{ji}$. Otherwise bound $R_{\rm cut}/S$ by one. Then Proposition 3.1 and $\rho\langle S^2\rangle=2N\chi/m^4$. $\square$

So the restriction reduces to two things: (E) the avalanches that carry $\langle S^2\rangle$ have extent at most $\mathsf KL_m$ up to $\epsilon_r$, a property of one avalanche; and the second derivative of the local force correlator, summed over a ball, is bounded below as $W\to0^+$. The second is a property of the fixed point. It holds with $b=0$ if successive avalanches are locally anticorrelated, which is the sign reported for depinning.

**Cuts at several marginal sites (item 16 of part 1): no third cumulant is needed.** Theorem 2.4 and Proposition 4.3 of part 1 bound $R_{\rm cut}$ whatever the number of marginal sites, because they resample the trigger's threshold, not the thresholds where the cut occurs. For cuts into comparable pieces the bound is the pair density on a window, a second cumulant. A third cumulant would enter only in the count of Section 6 of part 1, which is not used.

**(H1) and (H2), that is (B): they do not reduce to cumulants.** **Argued.** (B) has weight $S_2^2$ and the condition "the first avalanche touched the trigger of the second". The trigger of an avalanche is where a force reached a threshold; it is not a function of the displacements. Identities for cumulants of $\mathfrak f$ give weights that are products of displacements at fixed sites. The nearest such weight is $\sum_i\sum_{j\in\bar N(i)}S_1(j)S_2(i)\,S_2$ (the first avalanche moves a site in or next to the support of the second). By Proposition 3.2 its density at short separation is $(q+1)\rho\langle S^2\rangle$ plus a connected part, with $q$ the number of neighbours. That background is the ordinary small activity inside the future support of a large avalanche, and it is not small: it bounds the frequency of prepared launches weighted by $S_2$ by $C\,a\,\langle S^2\rangle/\langle S\rangle$, which exceeds one. Overlap somewhere is common; overlap at the trigger is what is rare. I see no cumulant that isolates it.

What (B) does reduce to is in Sections 2 and 4: by duality to its mirror image (P), and under locality to a statement without $\delta$.

## 4. Locality

Finite range: a toppling changes the force only on finitely many sites. Let $\kappa_{\min}$ be the least amount by which a toppling raises the force on a site it kicks. Then the frozen force of any threshold is the drive plus jumps of at least $\kappa_{\min}$.

**Assumption (R$_\kappa$).** For every $F$ and $|h|\le2\delta$: $\varphi(F+h)\le(\varrho/\kappa_{\min})\int_{F-\kappa_{\min}}^F\varphi$. Under (R) it holds with $\varrho=e^{2c_\varphi\delta}c_\varphi\kappa_{\min}/(1-e^{-c_\varphi\kappa_{\min}})$, of order one when $c_\varphi\kappa_{\min}$ is.

### 4.1 Near miss against toppling

Fix $e$ and the rest of the landscape. An **event** of $e$ is an avalanche of the frozen copy that kicks $t$ while it sits in well $k$ (a *kick event*, the frozen force jumps from $F^-$ to $F^+\ge F^-+\kappa_{\min}$), or the arrival of $t$ in well $k$ (an *entry*, $F^-=-\infty$).

**Lemma 4.1.** Assume (I), (R$_\kappa$), $\kappa_{\min}>2\delta$. For every kick event,
$$P\big(F^+<\theta_e<F^++2\delta\,\big|\,\text{rest}\big)\ \le\ \frac{2\delta\varrho}{\kappa_{\min}}\ P\big(F^-<\theta_e\le F^+\,\big|\,\text{rest}\big).$$
Left: the kick leaves $e$ within $2\delta$ of threshold. Right: the kick topples $e$. The frozen avalanche and the kick avalanche of $e$ are the same in both cases. The same bound holds for "toppled with overshoot below $2\delta$".

*Proof.* The left side is $\int_0^{2\delta}\varphi(F^++\eta)\,d\eta$; the right side is at least $\int_{F^+-\kappa_{\min}}^{F^+}\varphi$. $\square$

**Consequence (proved).** Per unit $w$, the number of pairs (avalanche, kicked site left within $2\delta$) is at most $2\delta\varrho/\kappa_{\min}$ times the number of topplings that are not triggers. The small parameter $\delta/\kappa_{\min}$ is the chance, per kick, that the jitter can change the outcome.

### 4.2 The "before" frequency under locality

For an event $r$ of $e$ let $K^*_e(r)$ be the largest value of the kick avalanche $K_e(w)$ in the stretch after the event, up to $2a$ or the next event. It does not contain $\theta_e$.

**Proposition 4.2.** Assume (S), (I), (R$_\kappa$), $\kappa_{\min}>2\delta$. Then
$$\pi^-\ \le\ 2\delta\Big[\frac{\varrho}{\kappa_{\min}}\,\mathfrak S_{\rm kick}+\|\varphi\|_\infty\,\mathfrak S_{\rm entry}\Big],$$
$$\mathfrak S_{\rm kick}=\frac{1}{\rho\langle S^2\rangle}\,\mathbb E\!\!\sum_{\bar A\text{ per unit }w}\ \sum_{e\in\bar A\text{ toppled by a kick}}K^*_e{}^2,\qquad\mathfrak S_{\rm entry}=\frac{1}{\rho\langle S^2\rangle}\,\mathbb E\!\!\sum_{\bar A\text{ per unit }w}\ \sum_{\text{topplings of }\bar A}K^*_{\rm new}{}^2 .$$
In $\mathfrak S_{\rm kick}$, $K^*_e$ is what the toppled threshold would launch in the next $2a$ if it had been held. In $\mathfrak S_{\rm entry}$, $K^*_{\rm new}$ is the same for the threshold of the well in which the site lands.

*Proof.* By the trigger formula, the rate of avalanches whose trigger had its last event less than $2a$ before, weighted by $S^2$, is $\sum_e\mathbb E\sum_r\int_0^{2\delta}\varphi(F^+_r+\eta)\mathbb 1\{\text{no event yet}\}K_e(w_r+\eta/m^2)^2d\eta$. Bound $K_e$ by $K^*_e(r)$. For kick events use Lemma 4.1: the integral of $\varphi$ is at most $(2\delta\varrho/\kappa_{\min})$ times the chance that the kick topples $e$, and the events in which it does are the topplings of true avalanches. For entries bound $\varphi$ by its maximum; every toppling is an entry of the next threshold. $\square$

The two sums are averages over the unjittered state. They contain $\delta$ only through the look-ahead $2a$ in $K^*$. Without locality the same proof gives $\pi^-\le2\delta e^{2c_\varphi\delta}\mathfrak b^*$ with $\mathfrak b^*=(\rho\langle S^2\rangle)^{-1}\sum_e\mathbb E\sum_r\varphi(F^+_r)K^*_e(r)^2$, and at fixed size $\pi^-=2\delta\,\mathfrak b\,(1+o(1))$: $\mathfrak b$ is the $S^2$-weighted density, at age zero, of the force gained by a trigger since it was last touched. So

**(H1 before) is the statement $\mathfrak b\le C\,m^{-(2-\zeta)}$**: a site that has just been touched and left near threshold launches, in mean square, at most a constant times what a site launches at a typical moment of its wait. The mean wait, in force, is of order $m^{2-\zeta}$ (the rate at which a site is touched is $\rho\langle n_{\rm cov}\rangle/N\sim m^\zeta$ per unit $w$).

### 4.3 Kicks below $\delta$: the soft form of the quiet event

For kernels with weak kicks the quiet event of part 1 never holds. It can be relaxed.

**Lemma 4.3 (soft quiet).** Fix the trigger $e$ of an avalanche at $w_s$. Suppose $t$ is in well $k$ in the frozen copy at $w_s-2a$, and the jumps of the frozen force in $[w_s-2a,w_s+2a]$ add up to at most $\epsilon\delta$, $\epsilon<1$. Then for every $w$ with $|w-w_s|<(1-\epsilon)a$ and all other jitters in $[-1,1]$, $\theta_e-\delta\le F_g(w)<\theta_e+\delta$. So for $\pm1$ jitter $\bar u(g_e{=}1)-\bar u(g_e{=}{-}1)=S^{\rm kick}_g(w)/N\ge N^{-1}\sum_i[A_i-C_i-B_i]_+$ as in Lemma 3.3 of part 1.

*Proof.* The sandwich in the frozen landscape gives $F_0(w-a)+\delta\le F_g(w)\le F_0(w+a)-\delta$. With total jumps $\epsilon\delta$: $F_0(w-a)\ge\theta_e-m^2(w_s-w+a)-\epsilon\delta$ and $F_0(w+a)\le\theta_e+m^2(w+a-w_s)+\epsilon\delta$. $\square$

So for $\pm1$ jitter Theorem 4.1 of part 1 holds with the factor $(1-\epsilon)$ and the quiet event replaced by "kicks total at most $\epsilon\delta$". No violation in 29 316 trials with a weak all-to-all coupling added, 1 422 of them with $\epsilon>0$ (Section 8). The lemma is useless when the kicks in the window add up to more than $\delta$; that case is Section 5.

### 4.4 What locality does not give: the rigid block

**The model.** $B$ sites, equal jump lengths $z$, coupling so strong that the sites move as one. The block advances when $m^2(w-u)\ge\theta_{i,k}$ for some $i$. Kicks are infinite, so $\kappa_{\min}\gg\delta$ holds.

**Proposition 4.4.** The rigid block is exactly one particle with thresholds $\Theta_k=\min_i\theta_{i,k}$; copy $g$ has $\Theta^g_k=\min_i(\theta_{i,k}-\delta g_{i,k})$. Every site of the block launches the same event. For Arrhenius jitter, $\Theta^g_k=\Theta^{\rm eff}_k+\delta\ln E^*$ with $\Theta^{\rm eff}_k=-\delta\ln\sum_ie^{-\theta_{i,k}/\delta}$ and $E^*$ a unit exponential: the jitter of the block is exactly that of one site, for every $B$ and every landscape.

*Proof.* The first statement is the definition. The second is $\min_i(\theta_i+\delta\ln E_i)=\delta\ln\min_i(E_ie^{\theta_i/\delta})$ and the minimum of independent exponentials. $\square$

Let $n_B$ be the number of sites of the block whose threshold lies within $\delta$ of the weakest. Everything depends on whether $n_B$ can be large.

- **Smooth density, (R).** Then $\mathbb E[n_B-1]\le e^{c_\varphi\delta}-1$, whatever $B$. *Proof.* With $\Phi$ the distribution function, (R) gives $\Phi(y+\delta)\le e^{c_\varphi\delta}\Phi(y)$. Given the weakest threshold at $y$, the mean number of others within $\delta$ is $(B-1)[\Phi(y+\delta)-\Phi(y)]/[1-\Phi(y)]\le(B-1)(e^{c_\varphi\delta}-1)\Phi(y)/(1-\Phi(y))$, and $\Phi$ at the minimum of $B$ draws has $\mathbb E[\Phi/(1-\Phi)]=1/(B-1)$. $\square$ A density obeying (R) has tails at least exponential, and the weakest of many draws is isolated by about $1/c_\varphi$. The block has one launcher. (P) holds, and Theorem 2.4 is not contradicted.
- **Density with a hard lower edge**, positive at the edge (uniform thresholds, say). Then $n_B\simeq B\varphi(\theta_{\min})\delta$, which is large for a large block.
  - *$\pm1$ jitter (derived).* $\Theta^g$ is the least threshold among the sites with $g=+1$, less $\delta$. Two histories differ by the difference of the minima over two random halves, of order the spacing $\delta/n_B$. The timing is narrowed by $1/n_B$.
  - *Arrhenius jitter.* No narrowing, by the proposition: pure alternatives, no series step.
  - *The hypotheses, when successive moves of the block are more than $2a$ apart.* Backward pair: $\pi^-=0$ (nothing touches the trigger between moves) and $R_{\rm cut}=0$ (kicked early, the trigger moves the whole block). Forward pair: with the trigger held, the next-weakest site fires within $2a$ and moves all the others, so $\pi^+\simeq\hat\pi_{\rm pre}\simeq1$. (P) fails while (B) holds.
  - *Why Theorem 2.4 does not apply.* Every trigger is a weakest threshold and sits within $\delta/n_B$ of the edge. Lowering it by $2\delta$ leaves the support. (R) fails exactly where it is used.

So:

- **$\kappa_{\min}\gg\delta$ alone makes none of (H1), (H2), (P) provable**, and for a threshold density with a hard edge it does not even make (P) follow from the others.
- With (R), (P) follows from (B) (Theorem 2.4). Whether (B) can fail in a finite-range model with (R) and $\kappa_{\min}\gg\delta$ I do not know.

| Hypothesis | Once $\kappa_{\min}\gg\delta$ |
|---|---|
| (P), (H1 after) | not needed, with or without locality, if the threshold density obeys (R) (Theorem 2.4); independent hypotheses if it has a hard edge |
| (H1 before) | becomes a statement without $\delta$: $\mathfrak S_{\rm kick},\mathfrak S_{\rm entry}\le C\kappa_{\min}m^{-(2-\zeta)}$ (Proposition 4.2). Not proved |
| (H2), comparable pieces | proved from the pair identity (part 1; Proposition 3.3 at any size) |
| (H2), small early launch | same family as (H1 before): a prepared launch one step inside the avalanche. Not proved; implied by (P) through Theorem 2.4 |
| kicks below $\delta$ | absent; otherwise Lemma 4.3 and Section 5 |

**The strongest bound I can prove with $\delta/\kappa_{\min}$ explicit** is Corollary 2.5 with Proposition 4.2 inserted:
$$D_{22'}\ge\Big(1-4c_\varphi\delta-\frac{6\delta\varrho}{\kappa_{\min}}\mathfrak S_{\rm kick}-6\delta\|\varphi\|_\infty\mathfrak S_{\rm entry}-(6e^{2c_\varphi\delta}+1)\big(\tilde\pi^{\rm I}_{\rm cut}+\tilde\pi^{\rm II}_{\rm cut}\big)\Big)_+^2\chi\,\langle|g-g'|\rangle\frac{\delta}{m^2}.$$
It is a theorem. It gives the lower bound uniformly in size only if the structural sums grow no faster than $\kappa_{\min}L_m^{2-\zeta}$ and $\tilde\pi^{\rm II}_{\rm cut}=O(\lambda)$, and that is (B).

## 5. Solvable models and the criterion

All of this section is **derived**, not proved, except where a proposition of part 1 is quoted.

### 5.1 Two mechanisms

- **(M1) Soft feedback.** If a held site receives, during the window, many kicks each much smaller than $\delta$, they act as a drift. Let
$$\Upsilon=\frac1{m^2}\times\Big(\text{force per unit }w\text{ that a held site receives from avalanches each of which kicks it by less than }\delta\Big).$$
The force on the held site then grows at the rate $m^2(1+\Upsilon)$. A jitter $\delta g$ shifts its firing by $\delta g/[m^2(1+\Upsilon)]$, and
$$D_{22'}\simeq\frac{\chi\,\langle|g-g'|\rangle\,\delta}{m^2\,(1+\Upsilon)}\qquad\text{for either jitter law.}$$
- **(M2) Redundant launchers.** $n_L$ sites, each able to launch the same event by a strong kick. Bounded jitter: narrowed by about $1/n_L$. Arrhenius jitter: not narrowed, advanced by $a\ln n_L$ (Rule 1; Proposition 4.4).

### 5.2 A sparse random graph

**Model RN$(K,\kappa)$.** $N\to\infty$ sites, unit jumps. Each threshold has $K$ target sites, drawn at random once and for all. A toppling raises the force on each target by $\kappa$; $c=K\kappa$. An avalanche is a Galton–Watson tree with mean offspring $1-\varepsilon$, $\varepsilon=p_0m^2$. Trees from different roots do not meet.

- **$\kappa>2\delta$.** Every toppling other than a trigger is caused by one kick. A given site is kicked at rate $K$ per unit $w$, independently of what it would launch. So $\pi^\pm\simeq2aK$. A node of a tree has overshoot uniform on $(0,\kappa)$ and is weak with probability $2\delta/\kappa$; the cut part is $(2\delta/\kappa)$ times the mean depth, of order $(\delta/\kappa)/\varepsilon\simeq aK$. The pre-empted part is the same number (nodes within $2\delta$ of threshold fire on their own and take their subtree), as Theorem 2.4 requires. By Theorem 4.1 of part 1,
$$D_{22'}\ge(1-C\,aK)^2\chi\,\delta/m^2,\qquad aK=\frac{\delta}{\kappa}\,\frac{c}{m^2}.$$
There is no second launcher of the same subtree. The trigger decides as long as a site is unlikely to be kicked during the window.
- **$\kappa\ll\delta$.** A site's force is the drive plus about $\delta/\kappa$ small kicks per stretch $\delta$ of force. Its toppling time is where this staircase crosses $\theta-\delta g$. To leading order in $\kappa/\delta$ the shifts obey $\tau=\delta g+(1-\varepsilon)\mathsf M\tau$, with $\mathsf M$ the average over the kickers that fire nearby in time: linear. Each jitter then moves, in total, $\sum_k(1-\varepsilon)^k=1/\varepsilon=\langle S\rangle$ topplings across a given $w$. So $\mathrm{Var}_g\simeq Q_1$, and $Q_1/Q_0=\langle S\rangle^2/\langle S^2\rangle\simeq\varepsilon$:
$$D_{22'}\simeq\varepsilon\,\chi\,\delta/m^2=\frac{\chi\,\delta}{m^2+c}.$$
This is (M1) with $\Upsilon=c/m^2$: every kick is below $\delta$.
- **Connectivity** enters only through $\kappa=c/K$. The crossover is at $\delta/\kappa$ of order one, that is $K\sim c/\delta$.

### 5.3 The fully connected model again

An avalanche of size $S$ kicks every site by $qS$, $q=c/N$. It is below $\delta$ when $S<\delta/q\simeq n_\delta$. With $P(S)\simeq S^{-3/2}/\sqrt{2\pi}$ below the cutoff,
$$\Upsilon=\frac{c}{m^2}\,\frac{\langle S;\,S<n_\delta\rangle}{\langle S\rangle}\simeq(1-\varepsilon)\sqrt{2n_\delta/\pi}\simeq0.8\sqrt{n_\delta}\qquad(1\ll n_\delta\ll n_c),$$
and $\Upsilon\to c/m^2$ for $n_\delta\gg n_c$. So $D_{22'}\simeq\chi(\delta/m^2)/(1+0.8\sqrt{n_\delta})$: the $n_\delta^{-1/2}$ of part 1, 7.3, with a value for its constant that I have not checked otherwise. The difference from the sparse graph at the same kick: there an avalanche kicks a given site at most once; here $S$ times, so large avalanches stay above $\delta$ and $\Upsilon$ grows only as $\sqrt\delta$.

### 5.4 A global coupling is a mass

Add to a finite-range automaton a coupling $c_w(\bar u-u_i)$. As $N\to\infty$, $\bar u-w$ is constant, so this is the same automaton with $m^2$ replaced by $m^2+c_w$. Then $\Upsilon=c_w/m^2$ and $D_{22'}=\chi\delta/(m^2+c_w)$. Written with the bare $m$ the lower bound fails by the factor $m^2/(m^2+c_w)$. Written with the true correlation length it holds with full amplitude. The sparse graph with $\kappa\ll\delta$ is the same case. Only when $\Upsilon$ depends on $\delta$, as in 5.3, does the power of $\delta$ change.

### 5.5 Short and long range

- **Short range, $\kappa_{\min}>\delta$.** $\Upsilon=0$ exactly: there is no kick below $\delta$. (M1) is absent. What remains is (M2) and series steps, that is (B).
- **Kernel $c/r^{d+\alpha}$.** An avalanche of extent $\ell'$ at distance $r$ kicks by $c\,\ell'^{d+\zeta}/r^{d+\alpha}$. A site is hit by avalanches of extent $\ell'$ at the rate $m^2\ell'^{\alpha-\zeta}/c$. Counting, for each $\ell'$, the avalanches that are frequent in the window (more than one within distance $r$) gives a typical accumulated kick $\delta\,\lambda_{\ell'}^{\alpha/d}$; the sum over scales is dominated by $\ell'=L_m$:
$$\Upsilon\sim\lambda^{\alpha/d},\qquad P\big(\text{a single kick above }\epsilon\delta\text{ in the window}\big)\sim\epsilon^{-d/(d+\alpha)}\lambda^{\alpha/(d+\alpha)} .$$
Both vanish with $\lambda$ for $\alpha>0$. With Lemma 4.3 the trigger still decides, for $\lambda\le\lambda_0$, uniformly in size. The corrections are $\lambda^{\alpha/(d+\alpha)}$ in place of $\lambda$: $\lambda^{1/2}$ for a line with $\alpha=1$. **Argued** (scaling with $\tau=2-\alpha/(d+\zeta)$, $1/\nu=\alpha-\zeta$).
- **Kernel not summable at large distance** ($\alpha\le0$; fully connected): $\Upsilon$ does not vanish with $\lambda$. Averaging.

### 5.6 The criterion

**The trigger decides when both hold:**

1. **(no soft feedback)** $\Upsilon\ll1$: during the window a held site is either not kicked or kicked by much more than $\delta$; what it receives in kicks below $\delta$ is small against $\delta$;
2. **(few launchers, few series steps)** (B), equivalently (P).

**"Average over many sites"** is the failure of 1. It needs a channel of weak kicks whose total stiffness is not small against $m^2$. The separating line for power-law kernels is $\alpha=0$.

- A line with short-range elasticity and $\kappa_{\min}\gg\delta$: condition 1 holds exactly. It is on the "trigger decides" side if and only if (B) holds.
- A line with long-range elasticity, $\alpha=1$: condition 1 holds for $\lambda\ll1$, with corrections $\lambda^{1/2}$. Same side, same proviso.
- A finite-range scenario in which (P) fails exists, but only for a threshold density with a hard lower edge: the rigid block, or any cluster of sites of which each topples all the others, when $n_B\gg1$ of them lie within $\delta$ of the weakest. The failure is local. On larger scales it renormalises the jitter of the block: $\delta\to\delta/n_B$ for $\pm1$ jitter, $\delta\to\delta$ for Arrhenius jitter. It changes the constant in the lower bound, not, by itself, the power of $L$. So for bounded jitter the constant is not universal.

## 6. Arrhenius jitter

### 6.1 Absorbing the outliers

Let the jitters be independent with any law $\mu$ on the real line. Fix $G_+,G_->0$, $\bar G=G_++G_-$. Call a threshold **flagged** if its jitter is outside $[-G_-,G_+]$. Given the flags and the flagged values, the other jitters are independent with the conditional law $\mu_c=\mu(\,\cdot\,|[-G_-,G_+])$.

**The absorbed landscape $\tilde L$**: flagged thresholds are moved to $\theta_e-\delta g_e$ and receive no further jitter; the others are unchanged and receive jitter $\mu_c$. The pairs (threshold, flag) are independent and identically distributed, so $\tilde L$ is a landscape of the same class with a mark. Tildes denote its unjittered stationary state.

**Theorem 6.1.** Assume (S) for $\tilde L$. Then
$$D_{22'}\ \ge\ \tilde\chi\ \tilde\kappa\ \langle|g-g'|\rangle_c\ \frac{\delta}{m^2},\qquad\tilde\kappa=\Big\langle\!\!\Big\langle\mathbb 1\{\text{trigger not flagged}\}\,\mathbb 1_{\tilde Q^*}\Big(1-\frac{\tilde R^*}{S}\Big)_+^2\Big\rangle\!\!\Big\rangle_{\tilde L},$$
where $\langle|g-g'|\rangle_c$ is taken under $\mu_c$, and $\tilde Q^*$, $\tilde R^*$ are the quiet event and the lost part of part 1 with the window $[w_s-a\bar G,\,w_s+a\bar G]$ (early launch at $w_s-a\bar G$, held copy up to $w_s+a\bar G$). With (I), (R), Theorem 2.4 holds in $\tilde L$ with $2\delta$ replaced by $\bar G\delta$, and
$$\tilde\kappa\ \ge\ \big(1-\tilde\pi_{\rm flag}-2c_\varphi\bar G\delta-3\tilde\pi^--(6e^{c_\varphi\bar G\delta}+1)\tilde\pi_{\rm cut}\big)_+^2,\qquad\tilde\pi_{\rm flag}\le\frac{\mathbb E[e^{c_\varphi\delta|g|};\,g\text{ flagged}]}{1-P(\text{flagged})}.$$

*Proof.* $\mathrm{Var}_g\bar u\ge\mathbb E[\mathrm{Var}(\bar u\,|\,\text{flags and flagged values})]$. Given these, $\bar u$ is a function of independent jitters in $[-G_-,G_+]$ on the landscape $\tilde L$. The sandwich (O5) of part 1 gives $\tilde n_0(w-aG_-)\le n_g(w)\le\tilde n_0(w+aG_+)$. Lemma 3.3 of part 1 goes through with these two windows: on the quiet event the step of an unflagged trigger is at $g_e=(w_s-w)/a$ for $w\in(w_s-aG_+,w_s+aG_-)$, and $S^{\rm kick}_g\ge\sum_i[A_i-C_i-B_i]_+$ with $C$ taken at $w-aG_-$ and $B$ at $w+aG_+$. Then the proof of Theorem 4.1 of part 1, with $\int dw\,\mu_c(g\ge y_c)\mu_c(g<y_c)=\tfrac a2\langle|g-g'|\rangle_c$. For $\tilde\pi_{\rm flag}$: by the trigger formula the flagged share of triggers is the ratio of the flagged part of the threshold density to the whole, and $\varphi(F+\delta g)\le e^{c_\varphi\delta|g|}\varphi(F)$. The transfer of Lemma 2.2 resamples unflagged thresholds, whose density is $\varphi$. $\square$

The asymmetric form of Lemma 3.3 was hunted for counterexamples: none in 10 887 trials (Section 8).

**For Arrhenius jitter.** $P(g>3)=0.049$ and $P(g<-2)=6\times10^{-4}$. With $G_+=3$, $G_-=2$ the window is $5a$, $\tilde\pi_{\rm flag}\lesssim0.05\,e^{3c_\varphi\delta}$, and $\langle|g-g'|\rangle_c$ is below its limit $2\ln2$ by a number I have not evaluated; it tends to $2\ln2$ as $G_\pm$ grow. The absorbed ensemble has threshold density $(1-p)\varphi+p\,\varphi*(\text{law of }-\delta g\text{ given flagged})$, again smooth with the same $c_\varphi$.

**So:** $D^{\rm Arr}_{22'}\ge c\,\tilde\chi\,\delta/m^2$ for $\lambda\le\lambda_0$ under (B) for the absorbed ensemble at window $\bar Ga$, with $\bar G$ a fixed number. **No logarithm of the size.** What is missing for a theorem is (B), nothing else. I have not shown that $\tilde\chi$ is close to $\chi$; it is the cusp of a model of the same class.

### 6.2 Is the logarithm real?

- **$\ln(Np_0\delta)$ is an artefact** of bounding all jitters at once in Lemma 5.3 of part 1. Theorem 6.1 has no such term.
- **Why the far tail does not matter (argued).** An event that the unjittered copy has at $w_j>w$ is advanced into the window when its jitter exceeds $(w_j-w)/a$, with probability $e^{-(w_j-w)/a}$. Summed over the events that touch a given site, at rate $r$ per unit $w$, this is $ra$, of order $\lambda$. The exponential tail integrates to a constant multiple of $a$.
- **The real logarithm** is that of the number of launchers. If $n_L$ sites within $\delta$ can each launch the same bulk, the first fires $a\ln n_L$ early (Rule 1), and the bulk follows only if no link of the cascade has overshoot below $\delta\ln n_L$. In Theorem 6.1 this appears as the need for $G_+\gtrsim\ln n_L$: otherwise the launcher that fires is usually a flagged one, and the unflagged triggers decide nothing.
- **Under (B)** the mean of $n_L$ is $O(\lambda)$ by Theorem 2.4, and there is no logarithm at leading order.
- **If (B) fails through pure alternatives**, $n_L\sim\delta\ell^{y}$ with $y>1/\nu$: the timing is not narrowed, and the break-up condition becomes $\delta\ln(\delta\ell^{y})\,\ell^{1/\nu}\sim1$, that is $\ell\sim(\delta\ln(1/\delta))^{-\nu}$ up to the constant in the logarithm. So yes, if real it gives $(\delta\ln(1/\delta))^{-\nu}$. I have no evidence that $n_L$ grows in this way for a line with short-range elasticity.

### 6.3 Reconciliation with Rule 1 and with Theorem 5.2 of part 1

In the local-kick regime $\kappa_{\min}\gg\delta$:

- **Rule 1** is Theorem 5.1 of part 1: the first of any set of launchers has the single-clock law. It concerns alternatives only.
- **Theorem 5.2 of part 1** adds that the difference between two histories is at least logistic unless a series event occurs: a launcher kicked inside the window. With $\kappa_{\min}\gg\delta$ a kick is all or nothing: a launcher that is kicked topples, unless the kick leaves it within about $\delta$, which by Lemma 4.1 has relative probability $\delta\varrho/\kappa_{\min}$. So series events are prepared launches, and their $S^2$-weighted frequency is the $\pi^-$ of (B).
- **The capped law.** For jitter conditioned on $g\le G_+$, Theorem 5.1 of part 1 still gives $P(\tau_{\mathcal L}>w\,|\,\mathcal B)\propto\exp[-\sum_je^{-x_j/\delta}]$ for launchers within $\delta G_+$, and the sandwich for the other jitters is (O5) with window $aG_+$. So Proposition 5.4 of part 1 can be used after absorbing the outliers, also without a logarithm of the size. This is the route to take if (B) fails through pure alternatives.
- **The fully connected model** violates $\kappa_{\min}\gg\delta$. There every toppling kicks every launcher by less than $\delta$: (M1). Rule 1 is not contradicted; its premise, that the launchers' clocks run undisturbed, fails.

## 7. Verdict

For a line with short-range elasticity, finite range, least kick $\kappa_{\min}\gg\delta$, and Arrhenius jitter of size $\delta$.

| Statement | Status | Rests on |
|---|---|---|
| Sandwich; one jitter moves $\bar u$ by one step of height $S^{\rm kick}/N$ | proved | nothing |
| No soft feedback: $\Upsilon=0$ | exact | finite range, $\kappa_{\min}>\delta$ |
| Alternatives alone do not narrow Arrhenius timing; two histories differ by at least a logistic variable unless a series event occurs | proved (part 1, 5.1, 5.2) | nothing |
| $D^{\rm Arr}_{22'}\ge\langle|g-g'|\rangle_c\,\tilde\chi\,\tilde\kappa\,\delta/m^2$, window $\bar Ga$ with $\bar G$ fixed | proved (Theorem 6.1) | stationarity of the absorbed ensemble |
| $\tilde\kappa\ge(1-\tilde\pi_{\rm flag}-2c_\varphi\bar G\delta-3\tilde\pi^--(6e^{c_\varphi\bar G\delta}+1)\tilde\pi_{\rm cut})^2$; (P) and (H1 after) are not needed | proved (Theorem 2.4) | independent thresholds, smooth density |
| Cuts into comparable pieces have frequency $O(\lambda)$ | proved | pair identity; for a large system its local form, an extent cutoff, and $C''$ bounded below near $0^+$ |
| $\tilde\pi^-\le\bar G\delta\,[(\varrho/\kappa_{\min})\mathfrak S_{\rm kick}+\|\varphi\|_\infty\mathfrak S_{\rm entry}]$ | proved (Proposition 4.2 with window $\bar Ga$) | locality |
| $D^{\rm Arr}_{22'}\ge c\,\tilde\chi\,\delta/m^2$ for $\lambda\le\lambda_0$, uniformly in size | **derived, conditional** | **(B)** for the absorbed ensemble: prepared launches have $S^2$-weighted frequency $O(\lambda)$ |
| (B) | **open** | — |
| Break-up above $\delta^{-\nu}$ | argued (standard scaling) | not addressed here |

**What a counter-scenario would have to look like.** With $\kappa_{\min}\gg\delta$ there is no soft feedback, and with Arrhenius jitter alternatives are harmless. So the timing of large avalanches can be narrowed only by series steps, and (B) must fail: as $\lambda\to0$, a share of $\langle S^2\rangle$ that does not vanish in proportion to $\lambda$ must come from avalanches whose launcher was left within about $\delta$ of threshold by a smaller avalanche less than about $a$ before, or which have such a weak link before they become large. Equivalently, $\mathfrak b$, the mean-square size launched by a site just touched and left near threshold, must exceed the mean-square size launched at a typical moment by a factor that grows as a power of $L_m$. By Theorem 2.4 the same scenario has, with the trigger held, another site within about $\delta$ that launches part of the bulk first. Two forms are known and neither applies here as stated: weak kicks (fully connected, dense graphs, a global coupling), excluded by $\kappa_{\min}\gg\delta$; and clusters of sites that all launch the same event (the rigid block with a hard edge in the threshold density), which for Arrhenius jitter do not narrow the timing and cost only $\ln n_L$ in the window. A counter-scenario for the short-range line would have to combine many launchers with series steps on the scale of the avalanche: an avalanche that on the way to its bulk passes, with probability not small, through a bridge that can also be reached from elsewhere.

**What the result does not touch.** Whether the creeping line above $L_\Gamma$ is this automaton with one jitter per nucleus-size block is steps 4 and 5.

## 8. Errors and limits

- **Nobody has checked this.** The central new statement is Theorem 2.4. Its proof is short: an identity site by site, the trigger formula twice, and arithmetic. The identity and the one-to-one map were hunted for counterexamples. The measure statement (Lemma 2.2) is a change of variable in the trigger formula; its only numerical test is the one-particle case (Corollary 2.6, exact sums).
- **Theorem 2.4 does not prove the lower bound** except in dimension zero (Corollary 2.6, which also assumes (S) and (R)). It reduces three hypotheses to one. (B) is unproved. I gave no bound on $\tilde\pi^{\rm II}_{\rm cut}$ under locality, only on $\pi^-$.
- **$c_\varphi\delta$ must be small** in Corollary 2.5 and Theorem 6.1 ($c_\varphi\bar G\delta$ there). (R) excludes threshold densities with an edge.
- **Proposition 4.2** bounds $\pi^-$ by sums that contain $K^*$, the largest kick avalanche over a look-ahead of $2a$. I did not bound these sums. For strongly pushed topplings the factor $\varrho/\kappa_{\min}$ is a gross overestimate (the density at the force reached is far smaller), so the sums may be large when (B) still holds. On a line with roughness exponent above one this is likely.
- **Section 2.4** is derived: I differentiated under the expectation and did not justify the exchange or the convergence of the sums over pairs.
- **Proposition 3.2** assumes smoothness of the third cumulant away from the diagonals. The statement that (B) does not reduce to cumulants is an argument about the available weights, not a theorem.
- **Section 5 is derived or argued.** The formula with $\Upsilon$ is exact in scaling in the three solvable cases (sparse graph with small kicks, fully connected, global coupling); in between it is a guess. The linearisation for the sparse graph with $\kappa\ll\delta$ neglects terms of relative order $\sqrt{\kappa/\delta}$; I did not bound them. The constant $0.8$ is not checked. The long-range estimates are scaling.
- **(R) is essential in Theorem 2.4 and Corollary 2.5**, at the thresholds of triggers. The rigid block with a hard-edged density is a case in which the backward pair vanishes, the forward pair is one, and the $\pm1$ lower bound fails. So for densities with edges (bounded pinning forces may give one) the reduction to (B) needs the extra term named after Corollary 2.5, which I have not written out, and (P) is otherwise an independent hypothesis.
- **The rigid block** needs equal jump lengths. With random jump lengths a stiff chain is not rigid, and I have not found the corresponding statement. Its $\pm1$ scaling assumes a threshold density that is positive at a hard lower edge.
- **Theorem 6.1** assumes stationarity of the absorbed ensemble and leaves $\tilde\chi$, $\langle|g-g'|\rangle_c$ unevaluated. "Under (B) for the absorbed ensemble" is (B) for a slightly different threshold density; I assume, and have not shown, that (B) does not depend on such details.
- **The model of Arrhenius jitter** is a fixed shift of each threshold, as in part 1.
- **Part 1, item 16** ("open; needs a three-avalanche density") is superseded: for the lower bound it is not needed (Section 3.3). The count of Section 6 of part 1 for several marginal sites remains unproved and unused.
- **Part 1, Section 5.5** said the logarithm $\ln(Np_0\delta)$ might be real. It is not (Section 6.2).

**The counterexample hunt** (`check_part2.py`, seeds 1 to 6, 4000 landscapes each; rings of 2 to 6 sites, random couplings, jump lengths and thresholds; in 40 % of them a weak all-to-all coupling is added). Each line is a deterministic implication.

| Statement | Trials | Violations |
|---|---|---|
| Lemma 2.1: $A+D=A^-+C$ and items 1 to 3 | 9 644 | 0 |
| Lemma 2.2, deterministic part: lowered landscape has $e$ triggering at $w'$, avalanche $A^-$, then motion $C$ | 9 644 | 0 |
| Lemma 4.3 (soft quiet), of which with $\epsilon>0$ | 29 316, 1 422 | 0 |
| Nesting (part 1, 7.7): if $t$ is toppled by the kick avalanche of $t''$, its own is contained in it | 24 427 | 0 |
| Lemma 3.3 of part 1 with jitter range $[-G_-,G_+]$ (used in Theorem 6.1) | 10 887 | 0 |

A second script, `check_one_particle.py`, evaluates $D_{22'}$, $\chi$ and $\chi_\delta$ for one particle with $\pm1$ jitter as exact sums over wells (no sampling), averaged over eight positions of the well within one period. It tests Corollary 2.6 and Proposition 4.2 of part 1: 40 cases (two densities, five masses, four values of $\delta$), no violation; $\rho\langle S\rangle=1$ is reproduced to six digits, except $0.9994$ for the Laplace density at $m^2=1$, where the eight-point average in $w$ meets the kink of the density. This is the only test of a statistical consequence of Theorem 2.4, and it is in dimension zero.

## 9. Files

- `/home/claude/out/step6_lower_bound_part2.md` (this note)
- `/home/claude/work/lemma6/check_part2.py`
- `/home/claude/work/lemma6/check_one_particle.py`

Part 1 and its two scripts are unchanged. No other file was changed.
