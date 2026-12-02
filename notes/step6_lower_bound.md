# Step 6, the lower bound: frame, pivotality lemma, Arrhenius jitter, bottleneck formula, and the fully connected test case

29 November 2026 (UTC). Written by Claude (subagent). Nobody has checked this note.

This is theory. The proofs are on paper. Two small scripts hunt for counterexamples to the deterministic lemmas and to the exact identities; they are described in Section 9 and are labelled wherever they are mentioned. They are not simulations of the physics and are not evidence for any statistical statement.

I read `step6_field_theory.md` in full, Sections 2.1 and 2.4 of `literature_approaches.md`, and `series_bottlenecks.md`, `cusp_chain_proofs.md`, `many_events_bound.md`.

## 0. Summary

**Question.** Is $D_{22'}\ge c\,\chi\,\delta/m^2$ for $\lambda\le\lambda_0$, uniformly in the size, for the threshold automaton with independent jitter of size $\delta$ on every threshold?

**Answer.**

- **An exact inequality is proved** for bounded jitter, at every $\delta$, $m$ and $N$: $D_{22'}\ \ge\ (1-\pi_{\rm loc}-\pi_{\rm cut}-\pi_{\rm pre})_+^2\ \chi\,\langle|g-g'|\rangle\,\delta/m^2$. The three $\pi$ are frequencies, weighted by $S^2$, of three explicit events of the **unjittered** landscape. No average over the other jitters is needed: the pivotality lemma holds for every value of the other jitters.
- **The lower bound itself is not proved.** It needs $\pi\le C\lambda$. One part of $\pi_{\rm cut}$ follows from the pair identity. The rest are three hypotheses, (H1), (H2) and (P), stated in Section 4.3. None follows from the exact identities.
- **The lower bound is false in the fully connected model**: there $D_{22'}\approx C\,\chi\,(\delta/m^2)\,(Np_0\delta)^{-1/2}$ once $Np_0\delta\gg1$, for $\pm1$ jitter and for Arrhenius jitter. All exact inputs of the finite-dimensional argument hold in that model. So a proof in finite dimension must use that a toppling kicks a few neighbours by an amount large against $\delta$.
- **One claim in the brief is false as stated** and true after a one-line amendment (Section 3.2).
- **For Arrhenius jitter** the first of any set of thresholds to fire has an exact single-clock law whatever the number of alternatives. Hypothesis (P) is not needed. It is replaced by a logarithm in the window and by a statement about alternatives that launch only part of the bulk, which the pair identity controls.
- **The change of measure of Section 4.3 of `step6_field_theory.md`** is an exact two-sided identity between densities at zero, and the inequality claimed there holds with the factor $e^{c_\varphi\delta}$ for bottlenecks made of one site. It does not cover cuts with two or more marginal sites.

| # | Statement | Where | Status |
|---|---|---|---|
| 1 | $\mathrm{Var}f=\int_0^1Q_r\,dr$, $Q_r\ge0$ non-increasing, $Q_1\le\mathrm{Var}f\le Q_0$, for any product law; $Q_1=\sum_i\mathrm{Var}(\mathbb E[f|g_i])$ | 2 | proved |
| 2 | As a function of one jitter, $\bar u_g(w)$ is a single step: height $S^{\rm kick}_g/N$, at $g_e=(\theta_e-F_g)/\delta$ | 3.1 | proved |
| 3 | "If no neighbour of $t$ topples in $[w_s-2a,w_s)$ then $t$ leaves its well no later than $w_s-ag_t$" | 3.2 | **refuted** as stated (counterexample) |
| 4 | Same with "and $t$ is already in its well at $w_s-2a$"; and $t$ leaves exactly at $w_s-ag_t$ if also the frozen copy topples no neighbour of $t$ in $(w_s,w_s+2a]$ | 3.2 | proved |
| 5 | Pivotality: on the quiet event, for all other jitters in $[-1,1]$, $\bar u(g_t{=}1)-\bar u(g_t{=}{-}1)=S^{\rm kick}_g/N\ge(S/N)(1-P_{\rm cut}-P_{\rm pre})$ | 3.3 | proved |
| 6 | $D_{22'}\ge(1-\pi_{\rm loc}-\pi_{\rm cut}-\pi_{\rm pre})_+^2\,\chi\langle|g-g'|\rangle\delta/m^2$ at every $\delta,m,N$ | 4.1 | proved (given stationarity) |
| 7 | Efron–Stein, exact: $D_{22'}\le e^{2c_\varphi\delta}\chi_\delta\,\delta/m^2$ for $\pm1$ jitter; hence $\mathbb E Q_1\ge\kappa\,e^{-2c_\varphi\delta}(\chi/\chi_\delta)\,\mathbb E Q_0$ | 4.2 | proved (given stationarity of the jittered ensemble) |
| 8 | The part of $\pi_{\rm cut}$ with comparable pieces is at most $2e^{2c_\varphi\delta}aNm^4/\chi=O(\lambda)$ for one correlated volume | 4.3 | proved, given the pair identity and $\Delta''\ge0$ on $(0,2a]$ |
| 9 | $D_{22'}\ge\frac14\chi\langle|g-g'|\rangle\delta/m^2$ for $\lambda\le\lambda_0$ | 4.4 | derived from (H1), (H2), (P); these are **open** |
| 10 | Arrhenius: the first of any finite set of thresholds to topple has conditional survival $\exp[-\sum_je^{-x_j(w)/\delta}]$; no bound on the jitter is used | 5.1 | proved |
| 11 | Arrhenius: two histories differ in that time by at least a logistic variable of scale $a$, up to $2\eta$ in probability, $\eta$ the chance of a series event in the window | 5.2 | proved |
| 12 | Truncated sandwich for Arrhenius jitter, window $a\ln(n_\delta^{\rm tot}/\eta)$ | 5.3 | proved |
| 13 | $D^{\rm Arr}_{22'}\ge2\ln2\ \chi(\delta/m^2)\,\kappa_{\rm Arr}$ with an explicit $\kappa_{\rm Arr}$ | 5.4 | proved as an inequality |
| 14 | $\kappa_{\rm Arr}\ge c$ when $\lambda\ln(Np_0\delta)\le\lambda_0$, without (P) | 5.5 | argued |
| 15 | Bottleneck and touching-pair densities agree at zero; $\#\{$one-site bottlenecks within $\delta\}\le e^{c_\varphi\delta}a[N^2-N\Delta''(0^+)/m^4]$ with weight $S_1S_2$ | 6 | proved, given the pair identity and its limit at $0^+$ |
| 16 | The same for cuts with several marginal sites | 6.3 | open; needs a three-avalanche density |
| 17 | Fully connected model: jittered copy lies between the mean copy at $w\mp a_{\rm eff}$, $a_{\rm eff}\le a\sqrt{\ln(4n/\eta)/n_\delta}$ | 7.2 | proved within the Poisson model (M) |
| 18 | Fully connected model: $m^4N\,\mathbb E Q_0=\chi\delta/m^2$ exactly; $D_{22'}\approx C\chi(\delta/m^2)n_\delta^{-1/2}$; $Q_1\asymp\mathrm{Var}\ll Q_0$; same for Arrhenius | 7.2 to 7.4 | first: proved in (M); rest: derived |
| 19 | So "$D_{22'}\ge c\chi\delta/m^2$ for $\lambda\le\lambda_0$" is false in the fully connected model | 7.3 | **refuted** there (derived) |
| 20 | $\int\mathrm{Var}_gf\,dw\big/\!\int Q_0\,dw\le\sqrt{2M_\infty/I_1}$: no narrowing requires one threshold that moves the bulk by a time of order $a$ | 7.6 | proved |
| 21 | Mean number of sites within $x$ of threshold that would launch an avalanche $\ge s$ equals $(x/m^2)\rho P(S\ge s)$ up to $e^{\pm c_\varphi x}$ | 7.7 | proved |
| 22 | Hypothesis (P) in finite dimension | 7.7 | open |

**Status words.** Every numbered Lemma, Theorem, Proposition and Corollary below is proved in full under the assumptions it names, unless its own text says otherwise. *Derived* means obtained by a calculation that contains a step I have not proved; the step is named. *Argued* means a scaling or plausibility argument. *Refuted* means a counterexample or a contrary result is given. *Open* means I have neither.

## 1. Setting and facts used

### 1.1 The automaton

- Sites $i=1,\dots,N$ with a symmetric neighbour relation $j\sim i$. Site $i$ has wells $k=0,1,2,\dots$ at positions $u_{i,0}<u_{i,1}<\dots$ (random jump lengths).
- A configuration is $n=(n_i)$, the well of each site. $u_i(n)=u_{i,n_i}$, $\bar u(n)=N^{-1}\sum_iu_i(n)$. Order: $n\le n'$ means $n_i\le n'_i$ for all $i$.
- Force: $f_i(n;w)=c\sum_{j\sim i}(u_j(n)-u_i(n))+m^2(w-u_i(n))$.
- Thresholds $\theta_{i,k}$. A pair $e=(i,k)$ is called a threshold. Copy $g$ uses $\theta_e-\delta g_e$. The unjittered copy is $g=0$.
- $n$ is **blocked** at $w$ in copy $g$ if $f_i(n;w)<\theta_{i,n_i}-\delta g_{i,n_i}$ for every $i$. $Z_g(w)$ is the set of blocked configurations. The **state** $n_g(w)$ is its least element. I assume $Z_g(w)$ is not empty.
- $a=\delta/m^2$. $S$ is the total displacement of an avalanche. $\lambda=\delta m^{-(2-\zeta)}$.

**Order facts.** All are exact.

- (O1) $Z_g(w)$ is closed under site-wise minimum. *Proof.* Let $n,n'\in Z_g(w)$, $n''=\min(n,n')$, and $n''_i=n_i$. Then $u_i(n'')=u_i(n)$ and $u_j(n'')\le u_j(n)$, so $f_i(n'';w)\le f_i(n;w)<\theta_{i,n_i}-\delta g_{i,n_i}$. $\square$
- (O2) If $n\le n_g(w)$ and site $i$ is not blocked in $n$, then $n_i<n_{g,i}(w)$. So any sequence of legal topplings started below $n_g(w)$ stays below it and ends at it. *Proof.* If $n_i=n_{g,i}(w)$ then $f_i(n_g(w);w)\ge f_i(n;w)\ge$ threshold, which contradicts blocking. $\square$
- (O3) Raising any threshold, or lowering $w$, enlarges $Z$ and lowers the state. So $n_g(w)$ is non-decreasing in $w$ and in every $g_e$.
- (O4) Adding $s$ to every jitter is moving the well by $as$: $Z_{g+s}(w)=Z_g(w+as)$, because $f_i(n;w)+\delta s=f_i(n;w+as)$.
- (O5) **Sandwich.** If $-G_-\le g_e\le G_+$ for all $e$, then $n_0(w-aG_-)\le n_g(w)\le n_0(w+aG_+)$. *Proof.* (O3) and (O4). $\square$ For $|g|\le1$ this is the sandwich of `step6_field_theory.md` 2.2. It holds in any landscape, in particular in the two modified landscapes below.

### 1.2 Frozen and kicked copies

Fix a threshold $e=(t,k)$.

- The **frozen** landscape has $\theta_e=+\infty$; its state is $n^{\rm fr}_g(w)$. Site $t$ never passes well $k$.
- The **kicked** landscape has $\theta_e=-\infty$; its state is $n^{\rm ki}_g(w)$. Site $t$ leaves well $k$ as soon as it enters it.
- Neither depends on $g_e$ or on $\theta_e$. By (O3), $n^{\rm fr}_g\le n_g\le n^{\rm ki}_g$.
- The **frozen force** is $F_g(w)=f_t(n^{\rm fr}_g(w);w)$ if $n^{\rm fr}_{g,t}(w)=k$, and $-\infty$ if $t$ has not reached well $k$. Once finite it increases with $w$: it has slope exactly $m^2$ while no neighbour of $t$ topples in the frozen copy, and it jumps up when one does.
- The **kick avalanche** is $S^{\rm kick}_g(w)=\sum_i[u_i(n^{\rm ki}_g(w))-u_i(n^{\rm fr}_g(w))]\ge0$. It is what toppling $t$ out of well $k$ launches from the frozen state.

For $g=0$ write $F_0$, $n^{\rm fr}_0$, $n^{\rm ki}_0$.

**Trigger.** $e$ is the trigger of an avalanche of the unjittered copy at $w_s$ when $F_0(w_s)=\theta_e$. Then $n^*:=n^{\rm fr}_0(w_s)$ is the configuration before the avalanche, $n^{**}:=n_0(w_s)=n^{\rm ki}_0(w_s)$ the one after (Lemma 3.1), $A_i:=u_i(n^{**})-u_i(n^*)$ and $S=\sum_iA_i$. Events of probability zero (two sites at threshold at once, a kick landing exactly on a threshold) are ignored throughout.

### 1.3 Stationary state and the trigger formula

**Assumptions.**

- (S) The unjittered copy, seen from the well, is stationary in $w$. Avalanches occur at a finite rate $\rho$ per unit $w$. $\langle\Phi\rangle$ is the average over avalanches, defined by $\mathbb E\sum_{A:\,w_s\in J}\Phi(A)=\rho|J|\langle\Phi\rangle$. The $S^2$-weighted average is $\langle\!\langle\Phi\rangle\!\rangle=\langle S^2\Phi\rangle/\langle S^2\rangle$. Moments used are finite.
- (I) Thresholds are independent of each other and of the jump lengths, with a density $\varphi$.
- (R) $|\ln\varphi(\theta)-\ln\varphi(\theta')|\le c_\varphi|\theta-\theta'|$. Used only where stated. It excludes densities with a sharp edge.

**Exact identities** (given (S)): $\rho\langle S\rangle=N$; $\chi:=|\Delta'(0^+)|=m^4\langle S^2\rangle/2\langle S\rangle$ (rederived in Section 8).

**Lemma 1.1 (trigger formula).** Assume (I). Let $\Psi\ge0$ depend on $w$ and on the landscape without $\theta_e$. Then

$$\mathbb E\sum_{w_s\in J:\ e\text{ triggers at }w_s}\Psi(w_s)=m^2\int_J\mathbb E\big[\varphi(F_0(w))\,\Psi(w)\big]\,dw .$$

*Proof.* Given the rest of the landscape, $F_0$ is a fixed increasing function, with slope $m^2$ between its jumps. $e$ triggers at $w_s$ exactly when $\theta_e=F_0(w_s)$. $\theta_e$ is independent of the rest and has density $\varphi$. Change variable $\theta=F_0(w)$ on each interval between jumps. $\square$

**Consequences (exact).** With $\Psi=1$ and a sum over $e$: $\rho=m^2Np_0$, where $p_0:=N^{-1}\sum_e\mathbb E\varphi(F^e_0(w))$ (with $\varphi(-\infty)=0$) is the density at zero of the distance to threshold. So $\langle S\rangle=1/(p_0m^2)$ is the identity $\rho\langle S\rangle=N$; "finite $p_0$" is "finite $\rho$". With $\Psi=(S^{\rm kick}_0)^p$: $\rho\langle S^p\rangle=m^2\sum_e\mathbb E[\varphi(F^e_0)(S^{{\rm kick},e}_0)^p]$.

## 2. The frame

The interpolation parameter is written $r$, because $t$ is the trigger site.

**Setting.** $g=(g_1,\dots,g_n)$ independent, $g_i$ with law $\mu_i$, any laws. $f\in L^2$. $g'$ is an independent copy. For $r\in[0,1]$, $g^r$ is $g$ with each coordinate replaced by the coordinate of $g'$ with probability $r$, independently. $E_i$ integrates over coordinate $i$ alone; $D_if:=f-E_if$.

**Theorem 2.1.** Let $C(r)=\mathbb E[f(g)f(g^r)]$ and $Q_r=-C'(r)$. Then

1. $Q_r=\sum_i\mathbb E\big[D_if(g)\,D_if(g^{r,i})\big]$, where $g^{r,i}$ is $g^r$ with coordinate $i$ put back to $g_i$.
2. $Q_r\ge0$, $Q_r$ is non-increasing in $r$, and $\int_0^1Q_r\,dr=\mathrm{Var}f$.
3. $Q_0=\sum_i\mathbb E[(D_if)^2]=\sum_i\mathbb E\,\mathrm{Var}_i(f)$ and $Q_1=\sum_i\mathrm{Var}(\mathbb E[f|g_i])$. Hence $Q_1\le\mathrm{Var}f\le Q_0$.
4. $\mathbb E[(f(g)-f(g^r))^2]=2\int_0^rQ_s\,ds$, concave in $r$.

*Proof.* For $S\subset\{1..n\}$ let $f_S=\prod_{i\in S}(1-E_i)\prod_{i\notin S}E_i\,f$. The operators commute and $1=\prod_i[(1-E_i)+E_i]$, so $f=\sum_Sf_S$. $f_S$ depends only on the coordinates in $S$, and $E_if_S=0$ for $i\in S$.

- *Orthogonality with noise.* Let $R$ be the random set of replaced coordinates. Take $S\neq T$ and $i$ in one but not the other. If $i\in S\setminus T$: $f_T(g^r)$ does not contain $g_i$, and integrating $g_i$ kills $f_S(g)$. If $i\in T\setminus S$: integrate coordinate $i$ of $g^r$, which $f_S(g)$ does not contain. So $\mathbb E[f_S(g)f_T(g^r)]=0$. For $S=T$: if $R\cap S\neq\emptyset$, pick $i$ in it; $f_S(g^r)$ contains $g'_i$ and not $g_i$, so integrating $g_i$ gives 0. If $R\cap S=\emptyset$, $f_S(g^r)=f_S(g)$. The probability of that is $(1-r)^{|S|}$.
- Therefore $C(r)=\sum_S(1-r)^{|S|}\|f_S\|^2$ and $Q_r=\sum_{S\ne\emptyset}|S|(1-r)^{|S|-1}\|f_S\|^2$, with $\|\cdot\|$ the $L^2$ norm. This is non-negative and non-increasing. $\int_0^1Q_r=C(0)-C(1)=\mathbb Ef^2-(\mathbb Ef)^2$.
- *Item 1.* $D_if=\sum_{S\ni i}f_S$. The same computation with coordinate $i$ never replaced gives $\mathbb E[f_S(g)f_T(g^{r,i})]=\delta_{ST}(1-r)^{|S|-1}\|f_S\|^2$ for $S,T\ni i$. Sum over $i$.
- *Item 3.* $Q_0=\sum_S|S|\|f_S\|^2=\sum_i\|D_if\|^2$, and $\|D_if\|^2=\mathbb E\,\mathrm{Var}_i f$. $Q_1=\sum_{|S|=1}\|f_S\|^2$ and $f_{\{i\}}=\mathbb E[f|g_i]-\mathbb Ef$.
- *Item 4.* $\mathbb E(f(g)-f(g^r))^2=2(C(0)-C(r))$. $\square$

**Remarks.**

- **Symmetric $\pm1$ jitter.** With $\Delta_if=f(g_i{=}1)-f(g_i{=}{-}1)$: $D_if=\tfrac12g_i\Delta_if$, so $Q_r=\tfrac14\sum_i\mathbb E[\Delta_if(g)\Delta_if(g^r)]$, $Q_0=\tfrac14\sum_i\mathbb E(\Delta_if)^2$, $Q_1=\tfrac14\sum_i(\mathbb E\Delta_if)^2$. $\Delta_if$ does not contain $g_i$, so it does not matter whether $i$ is replaced.
- **Countably many coordinates.** The lower bound needs no finiteness. The functions $h_i=\mathbb E[f|g_i]-\mathbb Ef$ are orthogonal with $\langle f-\mathbb Ef,h_i\rangle=\|h_i\|^2$, so for any set $I$ of coordinates $\sum_{i\in I}\mathrm{Var}(\mathbb E[f|g_i])\le\mathrm{Var}f$ (Bessel). This is the form used for Arrhenius jitter and whenever only some thresholds are kept.
- **What $Q_1$ is at fixed landscape.** Fix the landscape and $w$; $f=\bar u_g(w)$ as a function of the jitters only. Then
$$Q_1(\text{landscape},w)=\sum_e\mathrm{Var}_{g_e}\big(\mathbb E_g[\bar u_g(w)\,|\,g_e]\big)\ \overset{\pm1}{=}\ \tfrac14\sum_e\big(\mathbb E_g\Delta_e\bar u\big)^2,\qquad\mathbb E_g\Delta_e\bar u=\frac1N\mathbb E_g\Big[S^{{\rm kick},e}_g(w)\,\mathbb 1\{\theta_e-\delta\le F^e_g(w)<\theta_e+\delta\}\Big]$$
by Lemma 3.1. The square is taken **before** the average over the landscape: $D_{22'}=m^4N\,\mathbb E_{\rm land}\mathrm{Var}_g\ge m^4N\,\mathbb E_{\rm land}[Q_1]$.
- Checked by exact enumeration on 20 random functions of 2 to 4 coordinates with unequal weights (script, Section 9): no mismatch.

## 3. The pivotality lemma

### 3.1 One jitter: an exact step

**Lemma 3.1.** Fix the landscape, $w$, a threshold $e=(t,k)$ and all jitters except $g_e$, which may be any real numbers. Then

$$n_g(w)=\begin{cases}n^{\rm fr}_g(w)&\text{if }F_g(w)<\theta_e-\delta g_e,\\ n^{\rm ki}_g(w)&\text{if }F_g(w)\ge\theta_e-\delta g_e.\end{cases}$$

So $\bar u_g(w)=\bar u(n^{\rm fr}_g(w))+N^{-1}S^{\rm kick}_g(w)\,\mathbb 1\{g_e\ge(\theta_e-F_g(w))/\delta\}$, and neither the height nor the position of the step depends on $g_e$.

*Proof.* *Case 1.* $n^{\rm fr}_g(w)$ is blocked for the true thresholds: other sites have the same thresholds, and $t$ is either before well $k$ or in it with force $F_g<\theta_e-\delta g_e$. So $n_g\le n^{\rm fr}_g$, and $n^{\rm fr}_g\le n_g$ always. *Case 2.* $n_g\ge n^{\rm fr}_g$, and $n^{\rm fr}_{g,t}=k$. If $n_{g,t}=k$, the force on $t$ in $n_g$ is at least $F_g\ge\theta_e-\delta g_e$, which contradicts blocking. So $n_{g,t}>k$. Then $n_g$ does not use $\theta_e$, so it is blocked in the kicked landscape: $n^{\rm ki}_g\le n_g$. And $n_g\le n^{\rm ki}_g$ always. $\square$

In words: $e$ changes the state at $w$ exactly when its threshold lies within reach of the force that the rest of the system, with $e$ held, puts on it; and then it adds the avalanche that its toppling launches. This is exact at every $\delta$ and for unbounded jitter.

### 3.2 The time at which the trigger topples

Let $e=(t,k)$ be the trigger of avalanche $A$ of the unjittered copy at $w_s$, and $X_e(g)=\inf\{w:n_{g,t}(w)>k\}$.

**The claim in the brief is false as stated.** Claim: *if no neighbour of $t$ is toppled by the unjittered copy while the well is in $[w_s-2a,w_s)$, then in copy $g$ ($|g|\le1$) the site $t$ topples out of that well no later than $w_s-ag_t$.*

*Counterexample.* One site, $N=1$, so the hypothesis holds trivially. $m^2=1$, $\delta=a=0.1$, wells at $u_0=0$, $u_1=1$, thresholds $\theta_0=1$, $\theta_1=0.05$. Unjittered: the site leaves well 0 at $w=1$, lands in well 1 with force $0<0.05$, and leaves well 1 at $w_s=1.05$. Take $g_{0}=-1$, $g_{1}=+1$. Copy $g$ leaves well 0 at $w=1.1$ and well 1 at the same moment. The claim says no later than $w_s-a=0.95$. $\square$

The failure is that $t$ itself entered its well inside the window. The same can happen with neighbours present when $t$ entered well $k$ in $[w_s-2a,w_s)$ in an avalanche that toppled no neighbour. (Counterexample hunt, Section 9: 323 failures in 32 034 trials satisfying the hypothesis; in every one $t$ was not yet in well $k$ at $w_s-2a$.)

**Lemma 3.2 (amended).** Let all jitters lie in $[-1,1]$ and $x=g_e$.

1. Always: $w_s-a\le X_e(g)\le w_s+a$.
2. *Early side.* If the unjittered copy has $t$ in well $k$ at $w_s-a(1+x)$ and topples no neighbour of $t$ while the well is in $[w_s-a(1+x),w_s)$, then $X_e(g)\le w_s-ax$. (For $x=-1$ there is nothing to assume and this is item 1.)
3. *Late side.* If the frozen unjittered copy topples no neighbour of $t$ while the well is in $(w_s,w_s+a(1-x)]$, then $X_e(g)\ge w_s-ax$.

So on the event that 2 and 3 hold for all $x$ (the event $Q^*$ of 3.3), $t$ leaves well $k$ in copy $g$ **exactly** at $w_s-ag_e$, whatever the other jitters. For $g_e=-1$ the event in 3 is the complement of "another avalanche reaches a neighbour of $t$ first when $t$ is held", which is pre-emption of $t$.

*Proof.* By Lemma 3.1, $n_{g,t}(w)>k$ iff $n^{\rm fr}_{g,t}(w)=k$ and $F_g(w)\ge\theta_e-\delta x$. The frozen landscape obeys the sandwich: $n^{\rm fr}_0(w-a)\le n^{\rm fr}_g(w)\le n^{\rm fr}_0(w+a)$, and $n^{\rm fr}_0=n_0$ before $w_s$.

- *1.* For $w<w_s-a$, $n_g(w)\le n_0(w+a)$, which has $t$ in a well $\le k$. And $n_g(w_s+a)\ge n_0(w_s)$, which has $t$ beyond $k$.
- *2.* Put $w'=w_s-ax$ and take $x>-1$. Then $n^{\rm fr}_g(w')\ge n^{\rm fr}_0(w'-a)=n_0(w'-a)$, which has $t$ in well $k$ and the neighbours where they are just before $w_s$. So $n^{\rm fr}_{g,t}(w')=k$ and $F_g(w')\ge F_0(w_s)-m^2(w_s-w')=\theta_e-\delta x$.
- *3.* For $w<w_s-ax$: $n^{\rm fr}_g(w)\le n^{\rm fr}_0(w+a)$ and $w+a<w_s+a(1-x)$, so the neighbours are no further than at $w_s$ and $F_g(w)\le\theta_e+m^2(w-w_s)<\theta_e-\delta x$. $\square$

### 3.3 The lemma

Fix the landscape, the trigger $e=(t,k)$ of $A$ at $w_s$, and $w\in(w_s-a,w_s+a)$. Define, from the **unjittered** landscape only:

- **Quiet event** $Q(w)$: $t$ is in well $k$ in $n^{\rm fr}_0(w-a)$, and the frozen unjittered copy topples no neighbour of $t$ while the well goes from $w-a$ to $w+a$. Before $w_s$ the frozen copy is the unjittered copy.
- **Early-launch deficit** $C_i(w)=u_i(n^{**})-u_i(n^{\rm ki}_0(w-a))\ge0$: how far site $i$ is from its place after $A$ when $t$ is kicked at $w-a$ instead of $w_s$. ($n^{\rm ki}_0(w')\le n^{**}$ for $w'\le w_s$ because $n^{**}$ is blocked in the kicked landscape.)
- **Pre-emption** $B_i(w)=u_i(n^{\rm fr}_0(w+a))-u_i(n^*)\ge0$: how far the copy with $t$ held moves site $i$ between $w_s$ and $w+a$.
- $P_{\rm local}=\mathbb 1\{Q(w)^c\}$, $P_{\rm cut}=S^{-1}\sum_i\min(A_i,C_i)$, $P_{\rm pre}=S^{-1}\sum_i\min(A_i,B_i)$. Each lies in $[0,1]$.

**Lemma 3.3 (pivotality).** For every choice of the other jitters in $[-1,1]$:

1. *Exact.* On $Q(w)$, the step of Lemma 3.1 is at $g_e=(w_s-w)/a\in(-1,1)$, independently of the other jitters, and
$$\bar u(g_e{=}1)-\bar u(g_e{=}{-}1)=\frac{S^{\rm kick}_g(w)}N=\frac1N\Big[S-\sum_ic_i(g)-\sum_ib_i(g)\Big],$$
with $c_i(g)=u_i(n^{**})-u_i(n^{\rm ki}_g(w))\le C_i(w)$ and $b_i(g)=u_i(n^{\rm fr}_g(w))-u_i(n^*)\le B_i(w)$.
2. *Bound.* On $Q(w)$, $S^{\rm kick}_g(w)\ge\sum_i[A_i-C_i(w)-B_i(w)]_+$. Hence, on or off $Q(w)$,
$$\bar u(g_e{=}1)-\bar u(g_e{=}{-}1)\ \ge\ \frac SN\big(1-P_{\rm cut}-P_{\rm pre}-P_{\rm local}\big).$$

The same therefore holds for the mean over the other jitters. The three $P$ do not depend on the jitters at all.

*Proof.* On $Q(w)$ the sandwich in the frozen landscape gives $n^{\rm fr}_{g,t}(w)=k$ and pins the neighbours of $t$ at their places at $w_s$ (they are the same at $w-a$ and $w+a$, and $w_s$ lies between). So $F_g(w)=\theta_e+m^2(w-w_s)\in(\theta_e-\delta,\theta_e+\delta)$. Lemma 3.1 gives the step at $(w_s-w)/a$ and the height $S^{\rm kick}_g(w)/N$. The identity in 1 is $S=\sum_i[u_i(n^{**})-u_i(n^*)]$. The sandwich in the kicked landscape gives $u_i(n^{\rm ki}_g(w))\ge u_i(n^{\rm ki}_0(w-a))=u_i(n^{**})-C_i$; in the frozen landscape $u_i(n^{\rm fr}_g(w))\le u_i(n^{\rm fr}_0(w+a))=u_i(n^*)+B_i$. Each term of $S^{\rm kick}_g$ is also $\ge0$. This is 2. Then $[A-C-B]_+\ge A-\min(A,C)-\min(A,B)$. Off $Q(w)$ the right side is $\le0$ and the left side is $\ge0$ by (O3). $\square$

**Window-independent versions.** Let $Q^*$ be $Q$ for the whole window $[w_s-2a,w_s+2a]$, $C^*_i=u_i(n^{**})-u_i(n^{\rm ki}_0(w_s-2a))$, $B^*_i=u_i(n^{\rm fr}_0(w_s+2a))-u_i(n^*)$, $R^*=\sum_i\min(A_i,C^*_i+B^*_i)$, $R^*_{\rm cut}=\sum_i\min(A_i,C_i^*)$, $R^*_{\rm pre}=\sum_i\min(A_i,B_i^*)$. By monotonicity $Q^*\subset Q(w)$, $C_i(w)\le C^*_i$, $B_i(w)\le B^*_i$ for all $w$ in the window, so $S^{\rm kick}_g(w)\ge(S-R^*)_+$ on $Q^*$.

**What the events mean.**

- **$P_{\rm cut}$.** *Lemma 3.4.* Suppose the unjittered copy moves no site of $\mathrm{supp}A$ and no neighbour of it while the well is in $[w-a,w_s)$, and $A$ has an order of topplings in which every toppling after the first is made with force at least $2\delta$ above its threshold. Then $C_i(w)=0$ on $\mathrm{supp}A$. *Proof.* Run the same order at well position $w-a$ from $n^{\rm fr}_0(w-a)$ with $t$ toppled. Forces on the sites concerned are the same as at $w_s$ less $m^2(w_s-w+a)<2\delta$, so every toppling is still legal. By (O2) the result is below $n^{\rm ki}_0(w-a)$. $\square$ So $P_{\rm cut}>0$ needs a threshold on the way with overshoot below $2\delta$, or earlier motion on the support inside the window. In the exact form 1, the loss $c_i(g)$ also needs unfavourable jitter; the bound 2 takes the worst jitter.
- **$P_{\rm pre}$.** $B>0$ on $\mathrm{supp}A$ needs an avalanche of the frozen copy in $(w_s,w+a]$. The first such avalanche is triggered by a site within $2\delta$ of threshold at $w_s$. So $P_{\rm pre}$ counts sites within $2\delta$ whose own cascade, with $t$ held, covers part of $A$ and fires first: alternative launchers, each weighted by the fraction of $A$ it covers.
- **$P_{\rm local}$.** After $w_s$ it is the same thing for the neighbours of $t$: a cascade of another site reaches $t$. Before $w_s$ it says that $t$ or a neighbour was disturbed less than $2a$ before $t$ fired.

Hunt for counterexamples to Lemmas 3.1, 3.2, 3.3 on random small rings ($N\le6$) with random jitters: none in 63 444, 22 704 and 22 704 trials (Section 9).

## 4. From the lemma to the bound

### 4.1 The exact inequality

**Theorem 4.1.** Assume (S). Let the jitters be independent of the landscape and of each other, with a common law on $[-1,1]$, and let $g,g'$ be two independent draws of one jitter. Then for every $\delta>0$, $m$ and $N$,

$$D_{22'}\ \ge\ \kappa\ \chi\,\langle|g-g'|\rangle\,\frac{\delta}{m^2},\qquad\kappa=\Big\langle\!\!\Big\langle\mathbb 1_{Q^*}\Big(1-\frac{R^*}{S}\Big)_+^2\Big\rangle\!\!\Big\rangle\ \ge\ \big(1-\pi_{\rm loc}-\pi_{\rm cut}-\pi_{\rm pre}\big)_+^2,$$

with $\pi_{\rm loc}=\langle\!\langle\mathbb 1_{(Q^*)^c}\rangle\!\rangle$, $\pi_{\rm cut}=\langle\!\langle\mathbb 1_{Q^*}R^*_{\rm cut}/S\rangle\!\rangle$, $\pi_{\rm pre}=\langle\!\langle\mathbb 1_{Q^*}R^*_{\rm pre}/S\rangle\!\rangle$.

For $\pm1$ jitter $\langle|g-g'|\rangle=1$. The prefactor $\chi\langle|g-g'|\rangle\delta/m^2$ is the linear-response value of `step6_field_theory.md` 2.3.

*Proof.* Fix the landscape and $w$, $f=\bar u_g(w)$. Keep in the Bessel sum of Section 2 only the thresholds $e$ that trigger an unjittered avalanche $A$ with $|w_s-w|<a$ and $Q^*_A$. For such $e$, Lemma 3.3 gives $f=\bar u(n^{\rm fr}_g)+N^{-1}S^{\rm kick}_g\mathbb 1\{g_e\ge y_c\}$ with $y_c=(w_s-w)/a$ fixed, and the first term and $S^{\rm kick}_g$ free of $g_e$. So $\mathbb E[f|g_e]=\text{const}+N^{-1}\psi\,\mathbb 1\{g_e\ge y_c\}$ with $\psi=\mathbb E_gS^{\rm kick}_g\ge(S-R^*)_+$, and

$$\mathrm{Var}(\mathbb E[f|g_e])=\frac{\psi^2}{N^2}\,P(g\ge y_c)\,P(g<y_c).$$

Distinct avalanches have distinct triggers, so $\mathrm{Var}_gf\ge N^{-2}\sum_A\mathbb 1\{|w_s-w|<a\}\mathbb 1_{Q^*}(S-R^*)_+^2P(g\ge y_c)P(g<y_c)$. Average over the landscape and, by (S), over $w$. For each avalanche $\int dw\,P(g\ge y_c)P(g<y_c)=a\int_{-1}^1P(g\ge y)P(g<y)\,dy=\tfrac a2\langle|g-g'|\rangle$. So

$$\mathbb E\,\mathrm{Var}_gf\ \ge\ \frac{\rho}{N^2}\big\langle\mathbb 1_{Q^*}(S-R^*)_+^2\big\rangle\frac a2\langle|g-g'|\rangle,$$

and $D_{22'}=m^4N\,\mathbb E\mathrm{Var}_gf\ge\frac{m^4\langle S^2\rangle}{2\langle S\rangle}\kappa\,a\langle|g-g'|\rangle$ with $\rho=N/\langle S\rangle$. For the second inequality use Jensen, $\mathbb 1_Q(1-r)_+\ge1-\mathbb 1_{Q^c}-\mathbb 1_Qr$ for $r\in[0,1]$, and $R^*\le R^*_{\rm cut}+R^*_{\rm pre}$. $\square$

### 4.2 The exact upper bound, and $Q_1$ against $Q_0$

**Proposition 4.2.** Assume (I), (R), and (S) for the ensemble whose thresholds have density $\tilde\varphi(\theta)=\tfrac12[\varphi(\theta+\delta)+\varphi(\theta-\delta)]$; let $\chi_\delta$ be its cusp. For $\pm1$ jitter, at every $\delta$,

$$m^4N\,\mathbb E\,Q_0\ \le\ e^{2c_\varphi\delta}\,\chi_\delta\,\frac\delta{m^2},\qquad\text{so}\qquad D_{22'}\le e^{2c_\varphi\delta}\chi_\delta\frac{\delta}{m^2}\quad\text{and}\quad\mathbb EQ_1\ \ge\ \kappa\,e^{-2c_\varphi\delta}\frac{\chi}{\chi_\delta}\ \mathbb EQ_0 .$$

*Proof.* By Lemma 3.1, $Q_0=\frac1{4N^2}\sum_e\mathbb E_g[(S^{\rm kick}_g)^2\mathbb 1\{\theta_e-\delta\le F_g<\theta_e+\delta\}]$. $S^{\rm kick}_g$ and $F_g$ do not contain $\theta_e$, so the landscape average of the indicator is $\int_{F_g-\delta}^{F_g+\delta}\varphi\le2\delta e^{2c_\varphi\delta}\tilde\varphi(F_g)$. Copy $g$ is an unjittered copy of the ensemble with density $\tilde\varphi$, and $F_g$, $S^{\rm kick}_g$ are its frozen force and kick avalanche. Lemma 1.1 for that ensemble gives $m^2\sum_e\mathbb E[\tilde\varphi(F_g)(S^{\rm kick}_g)^2]=\tilde\rho\langle\tilde S^2\rangle$. So $m^4N\mathbb EQ_0\le e^{2c_\varphi\delta}\frac{\delta}{m^2}\frac{m^4\tilde\rho\langle\tilde S^2\rangle}{2N}$. The last claim combines this with Theorem 4.1. $\square$

This replaces "to leading order in $\delta$" in `step6_field_theory.md` 2.4 by an exact statement, at the price of $\chi_\delta$ in place of $\chi$. I have not bounded $\chi_\delta-\chi$.

So $Q_1\ge c\,Q_0$ on average, and with it the lower bound, is the statement $\kappa\ge c'$.

### 4.3 What bounds the three frequencies

**The pair density.** $\mathcal P(W)$ is the density of ordered pairs of avalanches a distance $W$ apart, weighted by $S_1S_2$. The pair identity is $\mathcal P(W)=N^2-N\Delta''(W)/m^4$.

**Proposition 4.3 (cuts into comparable pieces).** Assume (S), (I), (R). Let $S^-$ be the size of the avalanche that $t$ launches when kicked at $w_s-2a$. Split $\pi_{\rm cut}=\pi^{\rm I}_{\rm cut}+\pi^{\rm II}_{\rm cut}$ according to $R^*_{\rm cut}\le S^-$ or $R^*_{\rm cut}>S^-$. Then

$$\pi^{\rm I}_{\rm cut}\ \le\ \frac{2e^{2c_\varphi\delta}}{\rho\langle S^2\rangle}\int_0^{2a}\mathcal P(W)\,dW .$$

With the pair identity and $\Delta''\ge0$ on $(0,2a]$ the integral is at most $2aN^2$, and $\pi^{\rm I}_{\rm cut}\le2e^{2c_\varphi\delta}\,aNm^4/\chi=2e^{2c_\varphi\delta}\,(Nm^d)\,\lambda/\tilde\chi$, where $\tilde\chi=\chi\,m^{-(4-d-\zeta)}$.

*Proof.* Put $w'=w_s-2a$, $A^-_i=u_i(n^{\rm ki}_0(w'))-u_i(n^{\rm fr}_0(w'))$ and $D_i=u_i(n^*)-u_i(n^{\rm fr}_0(w'))\ge0$. Then $A_i+D_i=A^-_i+C^*_i$, so $A_i\le A^-_i+\min(A_i,C^*_i)$ and $S\le S^-+R^*_{\rm cut}$. On $\{R^*_{\rm cut}\le S^-\}$: $S\,R^*_{\rm cut}\le2S^-R^*_{\rm cut}\le2S^-U^{\rm ki}$, with $U^{\rm ki}=\sum_iC^*_i$ the displacement of the kicked copy during $(w',w_s]$. So $\rho\langle S^2\rangle\pi^{\rm I}_{\rm cut}\le2\rho\langle\mathbb 1_{Q^*}S^-U^{\rm ki}\rangle$. $S^-$ and $U^{\rm ki}$ do not contain $\theta_e$. By Lemma 1.1 at $w_s$ the right side is $2m^2\sum_e\mathbb E[\varphi(F_0(w_s))\mathbb 1_{Q^*}S^-U^{\rm ki}]$. On $Q^*$ the frozen force is continuous on $[w',w_s]$, so $F_0(w_s)=F_0(w')+2\delta$ and $\varphi(F_0(w_s))\le e^{2c_\varphi\delta}\varphi(F_0(w'))$. By Lemma 1.1 at $w'$, read backwards, $m^2\sum_e\mathbb E[\varphi(F_0(w'))S^-U^{\rm ki}]$ is the rate of avalanches $A'$ triggered at $w'$, weighted by $S_{A'}$ times the true displacement in $(w',w'+2a]$: when $e$ triggers at $w'$ the kicked copy is the true copy from then on, and $S^-=S_{A'}$. That is $\int_0^{2a}\mathcal P$. $\square$

The proof lowers the trigger's own threshold by $2\delta$. In the new landscape the early launch is a true avalanche and what it leaves undone is the motion that follows it. This includes cuts at several marginal sites at once. It bounds the lost part by the displacement of the **whole** system in the window, so it is useful for one correlated volume, $Nm^d=O(1)$. For a larger system one needs the pair density restricted to overlapping avalanches, for which I know no identity.

**The hypotheses.** Each is a statement about the unjittered stationary state.

- **(H1) Quiet trigger.** $\pi_{\rm loc}\le C_1\lambda$: weighted by $S^2$, the avalanches whose trigger or a neighbour of it was toppled less than $2a$ before, or whose trigger's neighbour is toppled within $2a$ after when the trigger is held, have frequency at most $C_1\lambda$.
- **(H2) No prepared launch.** $\pi^{\rm II}_{\rm cut}\le C_2\lambda$: weighted by $S^2$, the avalanches whose trigger, kicked $2a$ early, launches less than what is then missing, have frequency at most $C_2\lambda$. In the landscape with the trigger's threshold lowered this is a large avalanche launched by a site that a smaller avalanche left within $2\delta$ of threshold. It is the second bullet under the formula in `step6_field_theory.md` 4.3.
- **(P) Few alternative launchers.** $\pi_{\rm pre}\le C_3\lambda$: weighted by $S^2$, the mean number of sites within $2\delta$ of threshold whose cascade, with the trigger held, overlaps $A$, each counted with the fraction of $A$ it covers, is at most $C_3\lambda$.

| Input | Kind |
|---|---|
| stationarity; $\rho\langle S\rangle=N$; $\chi=m^4\langle S^2\rangle/2\langle S\rangle$; $\langle S\rangle=1/p_0m^2$ | exact identities |
| trigger formula (Lemma 1.1), resampling of one threshold | exact, for independent thresholds |
| pair identity $\mathcal P=N^2-N\Delta''/m^4$ | exact identity (Thiery, Le Doussal, Wiese 2016); rederived in Section 8 |
| $\Delta''\ge0$ near $0^+$ | property of the depinning fixed point: one loop, and the sign reported in the literature note 2.4 |
| $\pi^{\rm I}_{\rm cut}\le C\lambda$ | **proved** from the lines above, one correlated volume |
| avalanche-size law | used only to estimate sizes: the rate at which a given site is touched is $\rho\langle n_{\rm cov}\rangle/N\sim m^{\zeta}$, so a typical site is touched in a window $4a$ with probability $O(\lambda)$. Exact for the unweighted count; standard scaling for its size |
| (H1), (H2) | standard scaling in spirit (intermittency), but with $S^2$ weights and conditioned on the site being a trigger. The pair identity has weights $S_1S_2$ and does not give them. **New as hypotheses; not proved** |
| (P) | **new; not proved; false in the fully connected model** (Section 7). An equal-time, two-seed statement |

### 4.4 The conditional result

**Corollary 4.4.** Assume (S), (I), (R), the pair identity with $\Delta''\ge0$ on $(0,2a]$, $Nm^d\le C_0$, and (H1), (H2), (P). Then with $C=C_1+C_2+C_3+2e^{2c_\varphi\delta}C_0/\tilde\chi$,

$$D_{22'}\ \ge\ (1-C\lambda)_+^2\ \chi\,\langle|g-g'|\rangle\,\frac\delta{m^2}\ \ge\ \frac14\,\chi\,\langle|g-g'|\rangle\,\frac\delta{m^2}\qquad\text{for }\lambda\le\lambda_0=\frac1{2C}.$$

**Derived** from Theorem 4.1 and Proposition 4.3. It is a theorem only if the hypotheses are.

## 5. Arrhenius jitter

Here $g_e=-\ln E_e$ with $E_e$ independent unit exponentials. $P(g>y)=1-\exp(-e^{-y})$. The early side is unbounded, so the sandwich (O5) does not apply. Lemma 3.1 does.

### 5.1 The first of a set of thresholds to fire

Let $\mathcal L$ be any finite set of thresholds ("launchers"), $\mathcal B$ the jitters of all other thresholds. Freeze all of $\mathcal L$; the frozen state $n^{\rm fr}_{\mathcal B}(w)$ depends on the jitters only through $\mathcal B$. For $j=(t_j,k_j)\in\mathcal L$ let $x_j(w;\mathcal B)=\theta_j-f_{t_j}(n^{\rm fr}_{\mathcal B}(w);w)$ if $t_j$ is in well $k_j$ in the frozen state, and $+\infty$ otherwise. It is the distance of $j$ from its threshold while no launcher has fired. Let $\tau_{\mathcal L}(g)$ be the first $w$ at which copy $g$ has toppled a threshold of $\mathcal L$.

**Theorem 5.1.** For any jitters whatever:

1. $n_g(w)=n^{\rm fr}_{\mathcal B}(w)$ for $w<\tau_{\mathcal L}$, and $\{\tau_{\mathcal L}\le w\}=\{\exists j\in\mathcal L:\ x_j(w;\mathcal B)\le\delta g_j\}$.
2. For Arrhenius jitter, $P(\tau_{\mathcal L}>w\,|\,\mathcal B)=\exp[-\Lambda(w;\mathcal B)]$ with $\Lambda(w;\mathcal B)=\sum_{j\in\mathcal L}e^{-x_j(w;\mathcal B)/\delta}$.
3. $e^{-w/a}\Lambda(w;\mathcal B)$ is non-decreasing in $w$. It is constant on any interval of $w$ in which the frozen copy topples no neighbour of a launcher site and no launcher site enters its well.

*Proof.* *1.* As Lemma 3.1. If $x_j(w)>\delta g_j$ for all $j$, the frozen state is blocked for the true thresholds, so it is the true state and no launcher has toppled. If $x_j(w)\le\delta g_j$ for some $j$ and no launcher had toppled, the true state would be blocked in the frozen landscape, hence at or above the frozen state, with $t_j$ in well $k_j$ and force at least the frozen force, which is at or above its threshold. Contradiction. Since each $x_j$ is non-increasing in $w$, the event in 1 is the event $\{\tau\le w\}$. *2.* The $g_j$, $j\in\mathcal L$, are independent of $\mathcal B$, and $P(\delta g_j<x)=P(E_j>e^{-x/\delta})=\exp(-e^{-x/\delta})$. *3.* $x_j(w)+m^2w$ is non-increasing, and constant when the neighbours of $t_j$ do not move. $\square$

Item 2 is Rule 1 of `series_bottlenecks.md` for the automaton: the number of alternatives enters only through the sum $\Lambda$. Item 3 is the statement of `many_events_bound.md` for this set. Checked by a counterexample hunt on item 1 with random sets $\mathcal L$ and Gumbel jitters: none in 46 023 trials.

### 5.2 Two histories

Fix an interval $I=[w_-,w_+]$ and a point $w_I\in I$. Let $\mathcal K(\mathcal B;I)$ be the event that, in the frozen copy with jitters $\mathcal B$, no neighbour of a launcher site topples and no launcher site enters its well while the well is in $I$. This is "no series event in the window". Define the ideal clock

$$\tau^{\rm id}=\min_{j\in\mathcal L}\big(W_j-ag_j\big),\qquad W_j=w_I+x_j(w_I;\mathcal B)/m^2 .$$

**Theorem 5.2.** For Arrhenius jitter:

1. $\tau^{\rm id}=w_{\rm eff}(\mathcal B)+a\ln E^{\rm id}$, with $w_{\rm eff}=-a\ln\sum_je^{-W_j/a}$ and $E^{\rm id}$ a unit exponential independent of $\mathcal B$.
2. On $\mathcal K(\mathcal B;I)$: $\mathbb 1\{\tau_{\mathcal L}\le w\}=\mathbb 1\{\tau^{\rm id}\le w\}$ for every $w\in I$. So $\tau_{\mathcal L}=\tau^{\rm id}$ on $\mathcal K\cap\{\tau^{\rm id}\in I\}$.
3. For two independent histories in the same landscape and every $u\ge0$,
$$P\big(|\tau_{\mathcal L}-\tau'_{\mathcal L}|>u\big)\ \ge\ \frac2{1+e^{u/a}}-2\eta,\qquad\eta=P\big(\mathcal K^c\cup\{\tau^{\rm id}\notin I\}\big).$$
The first term is the law of $a|\ln E-\ln E'|$, the logistic variable of scale $a$ of the single event.

There is no condition on the number of launchers.

*Proof.* *1.* $\min_j(W_j+a\ln E_j)=a\ln\min_j(E_je^{W_j/a})$. The minimum of independent exponentials with rates $c_j=e^{-W_j/a}$ is exponential with rate $\sum c_j$. Its law given $\mathcal B$ does not depend on $\mathcal B$ after multiplying by $\sum c_j$. *2.* On $\mathcal K$, $x_j(w)=x_j(w_I)-m^2(w-w_I)$ on $I$; use Theorem 5.1, item 1. *3.* Off an event of probability $2\eta$, $\tau-\tau'=\tau^{\rm id}-\tau^{\rm id\prime}=[w_{\rm eff}(\mathcal B)-w_{\rm eff}(\mathcal B')]+a[\ln E^{\rm id}-\ln E^{\rm id\prime}]$. The two brackets are independent. The second has a symmetric density with one maximum, so for any constant $s$, $P(|s+Y|\le u)\le P(|Y|\le u)$ (Anderson's lemma in one dimension). Condition on $\mathcal B,\mathcal B'$. $\square$

**What it says.** Dependence of the launch on the other jitters only shifts $w_{\rm eff}$, and a shift independent of the clock cannot narrow the difference. Narrowing can come only from series events: a launcher prepared inside the window ($\mathcal K^c$), or the bulk not following the first launcher (below).

**The bulk.** Let $X$ be the well position at which a marker threshold $b$ of the bulk topples. $X\ge\tau_{\mathcal L}$ when the frozen copy does not topple $b$ before $\tau_{\mathcal L}$ ($\mathcal L$ contains every launcher that fires in the window). $X\le\tau_{\mathcal L}$ when the avalanche of copy $g$ at $\tau_{\mathcal L}$ topples $b$ (no cut). On both, $X=\tau_{\mathcal L}$ and item 3 holds for $X$ with $\eta$ enlarged by the probability that either fails.

**First-order weight.** For pure alternatives ($\Lambda=e^{(w-w_{\rm eff})/a}$, bulk of size $S$ follows the first launcher), $f=S\,\mathbb 1\{\tau\le w\}$ has $\int\mathrm{Var}f\,dw=S^2a\ln2$ and $\sum_j\int\mathrm{Var}(\mathbb E[f|g_j])\,dw=S^2a\int_0^\infty e^{-2\Lambda}\sum_j\frac{e^{r_j}-1}{\Lambda}\,d\Lambda\ \ge\ S^2a/2$, with $r_j=e^{-x_j(w)/\delta}$ the part of $\Lambda=\sum_jr_j$ due to launcher $j$ (each term is $S^2e^{-2\Lambda}(e^{r_j}-1)$, and $dw=a\,d\Lambda/\Lambda$). So for Arrhenius jitter the first-order term is at least $72\%$ of the variance for any number of alternatives. For $\pm1$ jitter and $n$ alternatives with equal thresholds, inside the window $\mathrm{Var}=S^22^{-n}(1-2^{-n})$, $Q_0=nS^22^{-(n+1)}$, $Q_1=nS^24^{-n}$: everything is exponentially small in $n$. **Derived** (direct computation).

### 5.3 The truncated sandwich and its logarithm

**Lemma 5.3.** Any landscape, any jitters, $G>0$.

1. *Upper.* Let $n^+=n_0(w+aG)$ and $x^+_i>0$ its distances to threshold at $w+aG$. If $g_{i,n^+_i}<G+x^+_i/\delta$ for every site $i$, then $n_g(w)\le n_0(w+aG)$. For Arrhenius jitter this fails with probability at most $e^{-G}n^{\rm tot}_\delta$, $n^{\rm tot}_\delta=\sum_ie^{-x^+_i/\delta}$, about $Np_0\delta$.
2. *Lower.* For a threshold $e$ that the unjittered copy crossed at $w_e\le w-aG$, let $s_e\ge m^2(w-aG-w_e)\ge0$ be the amount by which the force exceeds $\theta_e$ when the crossing is replayed at well position $w-aG$ (see the proof). If $g_e\ge-G-s_e/\delta$ for every such $e$, in particular if all these $g_e\ge-G$, then $n_g(w)\ge n_0(w-aG)$. For Arrhenius jitter this fails with probability at most $\sum_e\exp(-e^{G+s_e/\delta})$: doubly exponentially small in $G$.

*Proof.* *1.* $f_i(n^+;w)=\theta_{i,n^+_i}-x^+_i-\delta G<\theta_{i,n^+_i}-\delta g_{i,n^+_i}$, so $n^+\in Z_g(w)$. Only the $N$ thresholds occupied in $n^+$ enter. *2.* Replay the history of the unjittered copy up to $w-aG$ as a sequence of legal topplings at well position $w-aG$; toppling $e$ is then made with force $\theta_e+s_e$, $s_e\ge m^2(w-aG-w_e)$. By induction each of them has also happened in $n_g(w)$: if not, the site would sit in that well with force at least $\theta_e+s_e+\delta G\ge\theta_e-\delta g_e$. $\square$

So with probability $1-\eta$ the Arrhenius copy at $w$ lies between the unjittered copy at $w\mp aG$, with $G$ the larger of $\ln(2n^{\rm tot}_\delta/\eta)$ and $\ln\ln(4M_a/\eta)$, where $M_a$ is the number of thresholds the unjittered copy crosses per window $a$. The first is the one that matters. For one correlated volume $G\simeq(d-2+\zeta)\ln(1/m)+\ln(p_0\lambda/\eta)$. Counterexample hunt on both parts with Gumbel jitters: none in 14 437 and 11 872 trials.

### 5.4 The lower bound on $D_{22'}$

Two more exact tools.

- **Harris.** Every $u_i(n_g(w))$ is non-decreasing in every jitter, and the jitters are independent. So $\mathrm{Cov}_g(u_i,u_j)\ge0$ for all $i,j$, and for disjoint sets of sites $B_\alpha$, with $U_B=\sum_{i\in B}u_i$: $\mathrm{Var}_g(\bar u_g(w))\ge N^{-2}\sum_\alpha\mathrm{Var}_g(U_{B_\alpha}(w))$.
- **One block.** Fix $B$, $\mathcal L$, two levels $U^-<U^+$, and $w$. Let $\mathcal G_w$ be the event that $U_B(n^{\rm fr}_{\mathcal B}(w))\le U^-$ (the bulk is intact while no launcher has fired) and that either $\tau_{\mathcal L}>w$ or $U_B(n_g(w))\ge U^+$ (the bulk is done once one has). On $\mathcal G_w$ for both histories, $|U_B(g)-U_B(g')|\ge U^+-U^-$ when exactly one of $\tau,\tau'$ is $\le w$. So
$$\mathrm{Var}_gU_B(w)=\tfrac12\mathbb E(U_B-U_B')^2\ \ge\ (U^+-U^-)^2\big[p_w(1-p_w)-P(\mathcal G_w^c)\big],\qquad p_w=P(\tau_{\mathcal L}\le w)=1-\mathbb E_{\mathcal B}e^{-\Lambda(w;\mathcal B)} .$$

**Proposition 5.4.** For one block and any interval $I$,

$$\int_I\mathrm{Var}_gU_B(w)\,dw\ \ge\ (U^+-U^-)^2\,\big[a\ln2-\xi\big],\qquad\xi=\mathbb E\,\mathrm{dist}(\tau^{\rm id},I)+|I|\,P(\mathcal K^c)+\int_IP(\mathcal G_w^c)\,dw .$$

Assume (S) and attach to every unjittered avalanche $A$ a block $(B_A,\mathcal L_A,U_A^\pm,I_A)$ such that the $B_A$ with $I_A\ni w$ are disjoint for every $w$. Then

$$D^{\rm Arr}_{22'}\ \ge\ 2\ln2\ \chi\,\frac{\delta}{m^2}\ \kappa_{\rm Arr},\qquad\kappa_{\rm Arr}=\Big\langle\!\!\Big\langle\Big(\frac{U^+_A-U^-_A}{S_A}\Big)^2\Big(1-\frac{\xi_A}{a\ln2}\Big)_+\Big\rangle\!\!\Big\rangle .$$

$2\ln2\,\chi\,\delta/m^2$ is the linear-response value for two thermal histories (`step6_field_theory.md` 3.2).

*Proof.* $\int_I\mathbb 1\{\tau\le w<\tau'\}\,dw$ is the positive part of the difference of $\tau',\tau$ clamped to $I$, so $\int_Ip_w(1-p_w)\,dw=\tfrac12\mathbb E|\tau^{(I)}-\tau'^{(I)}|$ with $\tau^{(I)}$ the clamped time. By Theorem 5.2 item 2, $\tau^{(I)}$ is the clamped $\tau^{\rm id}$ on $\mathcal K$, so $\mathbb E|\tau^{(I)}-\tau^{\rm id}|\le\mathbb E\,\mathrm{dist}(\tau^{\rm id},I)+|I|P(\mathcal K^c)$. And $\mathbb E|\tau^{\rm id}-\tau^{\rm id\prime}|\ge a\,\mathbb E|\ln E-\ln E'|=2a\ln2$, since an independent shift cannot lower the mean absolute value of a symmetric variable. The second statement is Harris, stationarity, $\rho=N/\langle S\rangle$ and $\chi=m^4\langle S^2\rangle/2\langle S\rangle$. $\square$

### 5.5 What replaces (P)

**Argued**, not proved. Choose $\mathcal L_A$ as the list of all launchers of the bulk found by freezing them one after another in the unjittered landscape, up to the end of the window; $B_A$ the part of $\mathrm{supp}A$ no other avalanche in the window touches; $U^-$, $U^+$ just above the level before and just below the level after. Then $\xi_A$ is small unless one of the following happens.

1. The truncation of Lemma 5.3 fails: probability $\eta$ with $G=\ln(2n^{\rm tot}_\delta/\eta)$.
2. A launcher is disturbed inside the window, now of width of order $aG$: the event of (H1), for each launcher.
3. A launcher, kicked alone as early as the window allows, does not complete the bulk: a cut within $\delta\,O(G)$. The winner of $n$ equal alternatives fires $a\ln n$ early, so its followers need an overshoot of $\delta\ln n$ more. Comparable pieces are controlled as in Proposition 4.3; prepared launches are (H2).
4. A site in the window launches a strict part of the bulk, between a fraction $\epsilon$ and $1-\epsilon$ of it. Lower its threshold: it fires first, and the trigger then launches the rest. That is two avalanches of comparable size in quick succession, weight $S_1S_2\ge\epsilon^2S^2$, which $\int_0^{O(aG)}\mathcal P$ bounds by $O(\lambda G/\epsilon^2)$.

A site that launches the whole bulk, or more, is simply one more member of $\mathcal L$ and costs nothing but its contribution to $\ln\Lambda$. So for Arrhenius jitter (P) is not needed. The result would be $D^{\rm Arr}_{22'}\ge c\,\chi\,\delta/m^2$ for $\lambda\ln(Np_0\delta)\le\lambda_0$, under (H1) and (H2) with windows of width $aG$.

**The logarithm.** $\ln n^{\rm tot}_\delta$ counts every site of the system near threshold, because the sandwich is global. The physical logarithm should be that of the number of launchers of one bulk. Removing the difference needs a local form of the sandwich, which I do not have. Either way this is the $(T\ln(1/T))^{-\nu}$ of the literature note 2.3.

## 6. The bottleneck bound

**Setting.** Assume (I). Fix a threshold $e=(j,l)$ and the rest of the landscape. Let $w_0$ be where $j$ enters well $l$ in the frozen copy and $w_1<w_2<\dots$ the later positions where the frozen force $F$ jumps, that is where an avalanche $A_r$ of the frozen copy topples a neighbour of $j$. Put $F^-_r=F(w_r^-)$, $F^+_r=F(w_r)$, $F^-_0=-\infty$, and $K_r=S^{\rm kick}_0(w_r)$, the avalanche that toppling $e$ launches once $A_r$ has stopped. $A_r$ and $K_r$ do not contain $\theta_e$.

**Theorem 6.1 (the two sides of one threshold).**

1. If $F^-_r<\theta_e\le F^+_r$: in the true copy $e$ topples at $w_r$, not as a trigger. When everything else has stopped, at the configuration reached by $A_r$, site $j$ is the only site over threshold, with overshoot $y=F^+_r-\theta_e$. The true avalanche is $A_r$ followed by $K_r$. Call this a **bottleneck event** $(r,y)$.
2. If $F^+_r<\theta_e<F^-_{r+1}$: the true copy has the avalanche $A_r$ at $w_r$, leaves $j$ at distance $\eta=\theta_e-F^+_r$ from threshold, and $e$ triggers an avalanche at $w_r+\eta/m^2$. Call this a **touching pair** $(r,\eta)$. For $\eta$ small enough that avalanche is $K_r$.
3. For $\Psi_r\ge0$ free of $\theta_e$, the densities of the two kinds of event are
$$b_\Psi(y)=\mathbb E\sum_r\Psi_r\,\varphi(F^+_r-y)\,\mathbb 1\{y<F^+_r-F^-_r\},\qquad t_\Psi(\eta)=\mathbb E\sum_r\Psi_r\,\varphi(F^+_r+\eta)\,\mathbb 1\{\eta<F^-_{r+1}-F^+_r\},$$
and $b_\Psi(0^+)=t_\Psi(0^+)=\beta_\Psi:=\mathbb E\sum_r\Psi_r\varphi(F^+_r)$ when this is finite.
4. Under (R), $b_\Psi(y)\le e^{c_\varphi y}\beta_\Psi$.

*Proof.* 1 and 2 are Lemma 3.1 at $g=0$ read at $w_r$: the true copy is the frozen copy while $F<\theta_e$ and the kicked copy afterwards. In 2, the trigger's avalanche is the difference of kicked and frozen states at $w_r+\eta/m^2$, which equals $K_r$ until the next event of either copy. 3: $\theta_e$ is independent of the rest with density $\varphi$; the indicators increase to one as $y,\eta\to0$. 4 is (R). $\square$

So "site $j$ exactly at threshold when all else has stopped" is one event of codimension one, and the two descriptions in `step6_field_theory.md` 4.3 are its two sides. The equality at zero is exact. No single-unstable-site assumption is needed for it: every toppling that is not a trigger is a bottleneck event for its own threshold, with first part $A_r$ and second part $K_r$.

**Corollary 6.2.** Assume (S), (I), (R), and that $\mathcal P(W)$ has a limit as $W\to0^+$. Per unit $w$, the number of bottleneck events with overshoot below $\delta$, summed over thresholds and weighted by $S(A_r)\,K_r$, is at most

$$\delta\,e^{c_\varphi\delta}\,\bar\beta\ \le\ e^{c_\varphi\delta}\,a\,\mathcal P(0^+)=e^{c_\varphi\delta}\,a\,\Big[N^2-\frac{N\Delta''(0^+)}{m^4}\Big].$$

So the number with both parts larger than $S_*$ is at most this divided by $S_*^2$. This is the inequality of 4.3 with the factor $e^{c_\varphi\delta}$.

*Proof.* Integrate item 4 over $y<\delta$; $\bar\beta$ is $\beta_\Psi$ per unit $w$ summed over $e$, with $\Psi_r=S(A_r)K_r$. Touching pairs with separation below $W_1$ are pairs of successive avalanches, so their weighted number per unit $w$ is at most $\int_0^{W_1}\mathcal P$; it is at least the rate, per unit $w$ and summed over $e$, of $S(A_r)K_r\int_0^{m^2W_1}\varphi(F^+_r+\eta)\mathbb 1\{\text{no other event before}\}\,d\eta$. Divide by $W_1$ and let $W_1\to0$ (monotone convergence): $m^2\bar\beta\le\mathcal P(0^+)$. $\square$

The point that made the original step approximate was the comparison with a **window** of separations, where other events intervene. The comparison with the density **at** $0^+$ has no such events.

### 6.3 What it does not cover

- **Cuts with several marginal sites.** `series_bottlenecks.md` §4 identifies the cuts under a rise $\delta$ of all thresholds with the steps where the **largest** overshoot present is below $\delta$. With two unstable sites, both within $\delta$, neither is a bottleneck event within $\delta$ for its own threshold: with one of them held, the other carries the avalanche on. Such a cut is an event of codimension two. Raising both thresholds turns it into three avalanches within $a$, so its count is $\delta^2$ times a three-avalanche density at zero separation. **The exact extra assumption**: a bound on that density (and on the higher ones) that keeps these terms $O(\lambda^2)$. At fixed size they are $O(\delta^2)$; uniformly in size this is **open**.
- Section 4 does not depend on this. Proposition 4.3 resamples the trigger's threshold and uses $\mathcal P$ on a window, and it includes cuts of any multiplicity.

## 7. The fully connected model

### 7.1 Model

$f_i=c(\bar u-u_i)+m^2(w-u_i)$, all jumps of length one. A toppling raises the force on every other site by $q=c/N$. Stationarity gives $p_0(c+m^2)=1$, so $\nu q=1-\varepsilon$ with $\nu=Np_0$ and $\varepsilon=m^2/(c+m^2)$: a branching process with ratio $1-\varepsilon$. Avalanches have $\langle n\rangle=1/\varepsilon=1/(p_0m^2)$, a cutoff $n_c\sim\varepsilon^{-2}$, and $\langle n^2\rangle\sim\varepsilon^{-3}$. $n_\delta:=\nu\delta=Np_0\delta$ is the number of sites within $\delta$ of threshold. The window in units of the spacing of the largest avalanches is $\lambda\simeq n_\delta\varepsilon$. So $n_\delta\gg1$ at fixed small $\lambda$ is the regime $\varepsilon\to0$.

**Model (M).** Take a stretch of drive in which no site topples twice. Let $x_j$ be the distances to threshold at a reference $w_0$, extended to negative values for sites already toppled. Assumption: on the range explored they are a Poisson process of constant density $\nu$. Site $j$ of copy $g$ has toppled when the level $h=m^2(w-w_0)+q\times(\text{number toppled})$ has reached $y_j=x_j-\delta g_j$. Put $\Phi_g(h)=h-q\,\#\{j:y_j\le h\}$ and $D=m^2(w-w_0)$.

**Lemma 7.1 (first passage).** The state of copy $g$ at drive $D$ is $h_g(D)=\inf\{h:\Phi_g(h)\ge D\}$, with $\mathfrak n_g(D)=\#\{y_j\le h_g(D)\}$ sites toppled. Avalanches are the excursions of $\Phi_g$ below its running maximum; an avalanche fires when $D$ reaches the record that precedes its excursion. **Proved** (least fixed point of $h=D+q\,\#\{y_j\le h\}$).

Since jitters independent of the points move a Poisson process to a Poisson process of the same density, the jittered copy has the law of the unjittered one, and $\chi_\delta=\chi$ in (M).

### 7.2 What is proved in (M), for $\pm1$ jitter

Let $N_\delta(h)=\#\{j:x_j-\delta\le h<x_j+\delta\}$, about $2n_\delta$, and $\bar\Phi(h)=\tfrac12[\Phi_0(h-\delta)+\Phi_0(h+\delta)]$.

- **Decomposition.** $\Phi_g(h)=\bar\Phi(h)+\xi_g(h)$ with $\xi_g(h)=-\tfrac q2\sum_{j:\,x_j-\delta\le h<x_j+\delta}g_j$. The mean copy $\bar\Phi$ is the walk smoothed over $\pm\delta$; the jitter adds a moving sum of $N_\delta$ signs. Flipping $g_j$ from $-1$ to $+1$ lowers $\Phi_g$ by $q$ on $[x_j-\delta,x_j+\delta)$ and changes nothing else.
- **Proposition 7.2 (a sandwich with a smaller window).** Let $\Xi_g=\sup_h|\xi_g(h)|$ over the range used. Then $\bar h(D-\Xi_g)\le h_g(D)\le\bar h(D+\Xi_g)$, with $\bar h$ the first passage of $\bar\Phi$, and $|\mathfrak n_g(h)-\bar{\mathfrak n}(h)|\le\Xi_g/q$. With $n$ points in the range, $P(\Xi_g\ge s)\le2(2n+1)\exp[-2s^2/(q^2N^{\max}_\delta)]$. Hence with probability $1-\eta$
$$\Xi_g\ \le\ q\sqrt{\tfrac12N^{\max}_\delta\ln\tfrac{4n+2}{\eta}}\ \simeq\ \delta\,\sqrt{\frac{\ln(4n/\eta)}{n_\delta}} .$$
*Proof.* If $\Phi_g\ge D$ at $h$ then $\bar\Phi\ge D-\Xi$ there; if $\bar\Phi\ge D+\Xi$ at $h$ then $\Phi_g\ge D$ there. $\xi_g$ takes at most $2n+1$ values, each a sum of at most $N^{\max}_\delta$ independent signs times $q/2$; Hoeffding and a union bound. $q\sqrt{n_\delta}=(1-\varepsilon)\delta/\sqrt{n_\delta}$. $\square$
 So the jittered copy at $w$ lies between the mean copy at $w\mp a_{\rm eff}$, with $a_{\rm eff}=\Xi_g/m^2\le a\sqrt{\ln(4n/\eta)/n_\delta}$, in place of $w\mp a$.
- **Proposition 7.3 (a record).** Let $M_g=\sup_{h\in I}\Phi_g(h)$ for a fixed interval $I$; $M_g/m^2$ is the firing position of the avalanche that follows. Then $\mathrm{Var}_g(M_g)\le\tfrac12q^2\max_hN_\delta(h)\simeq\delta^2/n_\delta$. *Proof.* Efron–Stein. A flip of $g_j$ changes $M$ by at most $q$, and only if the maximiser for $g_j=-1$ lies in $[x_j-\delta,x_j+\delta)$. So $\sum_j\mathbb E(\Delta_jM)^2\le q^2\,2\,\mathbb E\,\#\{j:g_j=-1,\ \text{maximiser in window }j\}\le2q^2\max N_\delta$. $\square$
- **Proposition 7.4 ($Q_0$).** For $f=\mathfrak n_g(D)/N$: $m^4N\,\mathbb EQ_0=\chi\,\delta/m^2$ exactly. *Proof.* By Lemma 3.1, $\Delta_jf\ne0$ iff the first passage without point $j$ lies in $[x_j-\delta,x_j+\delta)$, and then $N\Delta_jf$ is the avalanche launched by one more toppling there. By the Mecke formula for the Poisson process, $\mathbb E\sum_j(N\Delta_jf)^2=2\delta\nu\langle n^2\rangle$; the kick avalanche has the avalanche law because the walk starts afresh at a first passage. So $\mathbb EQ_0=\delta\nu\langle n^2\rangle/2N^2$, and $\nu/N=p_0=1/(\langle n\rangle m^2)$. $\square$

### 7.3 Consequences for $\pm1$ jitter

**Derived.** By Proposition 7.2 the argument of `step6_field_theory.md` 2.2(a) applies with $a$ replaced by $a_{\rm eff}$ and copy 1 by the mean copy, whose large avalanches are those of the unjittered copy (its cusp $\bar\chi$ equals $\chi$ up to corrections in $\delta/h_c$, with $h_c$ the range of level of a largest avalanche; I have not bounded them). So for $1\ll n_\delta\ll n_c$:

$$D_{22'}\ \le\ C\,\chi\,\frac{\delta}{m^2}\,\sqrt{\frac{\ln n}{n_\delta}},\qquad\text{while}\qquad m^4N\,\mathbb EQ_0=\chi\frac{\delta}{m^2}.$$

- **Scaling limit.** Near the record that precedes a large excursion, $\Phi_0$ varies by $q\sqrt{\nu\delta}=:\sigma_\delta$ over a range $\delta$, and $\xi_g$ is of the same size with correlation length $2\delta$. So the firing level is $M+\sigma_\delta\Theta_g$ with $\Theta_g$ of order one and not degenerate, and $D_{22'}\simeq C_1\chi\,\sigma_\delta/m^2=C_1(1-\varepsilon)\,\chi\,(\delta/m^2)\,n_\delta^{-1/2}$ with $C_1$ a pure number. The logarithm above is from the union bound.
- **$Q_1$.** The influence of site $j$ on the firing level is $-q$ times the probability that the maximiser lies in its window. About $n_\delta$ sites have a probability of order one. So the first-order weight of the firing level is of order $q^2n_\delta=\sigma_\delta^2$, the same order as its variance. For $f=\bar u(w)$: $Q_1\asymp\mathrm{Var}_g\asymp Q_0/\sqrt{n_\delta}$ inside the window of firing.
- **Timing.** The timing of a large avalanche is narrowed by the factor $n_\delta^{-1/2}$.
- **In the scaled variable:** $D_{22'}/(\chi\delta/m^2)\simeq C_1\sqrt{\varepsilon/\lambda}$. At fixed $\lambda$ it tends to zero as $m\to0$. The copies separate only at $\delta\sim h_c$, that is $\lambda\sim1/\varepsilon$, not $\lambda\sim1$.

**So the statement "$D_{22'}\ge c\,\chi\,\delta/m^2$ for $\lambda\le\lambda_0$, uniformly in size" is false in the fully connected model.** This is row 2 of the table in `step6_field_theory.md` 3.1 (an average over the sites) realised in a model. The limits $\delta\to0$ and $N\to\infty$ do not commute there: linear response holds for $n_\delta\ll1$ only.

Exact enumeration over all $2^{16}$ jitters at three fixed sets of 16 points (Section 9; not evidence, the sizes are far from any limit): no violation of Proposition 7.3 or of $Q_1\le\mathrm{Var}\le Q_0$; $\int\mathrm{Var}/\!\int Q_0$ fell from about $0.8$ at $n_\delta=0.25$ to about $0.5$ at $n_\delta=4$, with $\int Q_1/\!\int\mathrm{Var}$ between $0.55$ and $0.82$.

### 7.4 Arrhenius jitter in the same model

**Derived.** $y_j=x_j+\delta\ln E_j$, so $\#\{y_j\le h\}=\sum_j\mathbb 1\{E_j\le e^{(h-x_j)/\delta}\}$: independent indicators with mean $k_j=1-\exp(-e^{(h-x_j)/\delta})$. The mean copy is the walk smoothed by this kernel and shifted by $\gamma\delta$ ($\gamma$ Euler's constant, the mean of $g$). The fluctuation at fixed $h$ has variance $q^2\sum_jk_j(1-k_j)=q^2\,n_\delta\ln2$. The argument of 7.2 goes through with a constant changed. **The timing is narrowed by $n_\delta^{-1/2}$ for Arrhenius jitter too.**

Rule 1 does not protect it, and Theorem 5.2 says why. The first site to fire is early by about $\delta\ln n_\delta$ in force. Its kick is $q\simeq\delta/n_\delta$, and the next site is then about $\delta$ away. The launch is cut at its first step. The bulk goes only when the level reaches the region where jittered points are dense. Every site within $\delta$ is at once an alternative and a series step. In the terms of 5.2, $\mathcal K$ fails (every toppling kicks every launcher) and "no cut" fails.

### 7.5 Where the finite-dimensional argument stops in this model

- $P_{\rm local}=1$: all sites are neighbours and some site topples in every window.
- $P_{\rm cut}\simeq1$ for $n_\delta\gtrsim1$: kicked $2a$ early, the trigger's toppling destabilises nobody, so $S^-=1$. This is a prepared launch, the case (H2), not a cut into comparable pieces. Proposition 4.3 holds and is small.
- $P_{\rm pre}\simeq1$: with the trigger held, the next site fires after a level $1/\nu\ll2\delta$ and launches the same excursion.
- **Launchers cluster completely.** At a time when the trigger launches an avalanche of size $\ge s$, toppling **any** site launches at least that avalanche, because the trigger sits at threshold and is toppled by the first kick. So the number of launchers within $2\delta$ is $2n_\delta$ with probability $P(n\ge s)$ and zero otherwise. Its mean, $2n_\delta P(n\ge s)$, is $O(\lambda)$ for the largest avalanches, as the count in `step6_field_theory.md` 4.4 says. Its mean given that there is one is $2n_\delta=O(\lambda/\varepsilon)$. Hypothesis (P) is about the second number.

All the exact inputs of Section 4 hold in this model: order, the tilt symmetry, the sandwich, Lemma 3.1, the trigger formula, finite $p_0$, an avalanche law, the pair identity (with $\Delta''=0$). So none of them, and no combination of them, implies (H1), (H2) or (P).

### 7.6 A general necessary condition

**Proposition 7.5.** $\pm1$ jitter, fixed landscape. Let $T(g)$ be the firing position of a bulk of size $S$, $f=S\,\mathbb 1\{T\le w\}$, $\Delta_jT$ the change of $T$ when $g_j$ is flipped, $I_1=\mathbb E\sum_j|\Delta_jT|$ and $M_\infty=\sup_{j,g}|\Delta_jT|$. Then

$$\int Q_0\,dw=\frac{S^2}4I_1,\qquad\int\mathrm{Var}_gf\,dw=\frac{S^2}{2}\mathbb E|T-T'|\ \le\ \frac{S^2}2\sqrt{\tfrac12M_\infty I_1},\qquad\text{so}\qquad\frac{\int\mathrm{Var}_gf\,dw}{\int Q_0\,dw}\le\sqrt{\frac{2M_\infty}{I_1}} .$$

*Proof.* $(\Delta_jf)^2=S^2\mathbb 1\{w$ between the two values of $T\}$. $\mathbb E|T-T'|\le\sqrt{2\mathrm{Var}T}$, and Efron–Stein for $T$: $\mathrm{Var}T\le\frac14\sum_j\mathbb E(\Delta_jT)^2\le\frac14M_\infty I_1$. $\square$

$I_1$ is the total influence, of order $2a$ by the tilt symmetry (exactly $2a$ after integration over the bias of the signs). So the Efron–Stein value can be approached only if some single threshold moves the bulk by a time of order $a$. In the fully connected model $M_\infty=q/m^2=a/n_\delta$. Lemma 3.3 is the statement that in finite dimension the trigger has $|\Delta T|=2a$ unless one of three things happens.

**What this means for the strategy.**

- In the fully connected model the first-order bound is not the weak link: $Q_1\asymp\mathrm{Var}$. The variance is small, not hidden at higher order. Neither $\int_0^{r_0}Q_r\,dr$ nor $\mathrm{Var}(\mathbb E[f|\text{block}])$ can rescue a statement that is false.
- For pure alternatives with $\pm1$ jitter (5.2, last paragraph) $Q_1\ll\mathrm{Var}\ll Q_0$: there a block of coordinates would recover $\mathrm{Var}$, but $\mathrm{Var}$ itself is far below $Q_0$.
- So for bounded jitter the obstruction is real: many launchers of the same bulk narrow the timing. Any proof must bound their number, and must use locality: kicks of order one to a few neighbours, large against $\delta$. In the fully connected model the kick is $\delta/n_\delta$.

### 7.7 Hypothesis (P) in finite dimension

**Proposition 7.6 (first moment; proved).** Assume (S), (I), (R). At a fixed $w$, the mean number of sites within $x$ of their threshold whose toppling would launch an avalanche of size at least $s$ lies between $e^{-c_\varphi x}$ and $e^{c_\varphi x}$ times $(x/m^2)\,\rho\,P(S\ge s)$.

*Proof.* The number is $\sum_e\mathbb 1\{0<\theta_e-F^e_0\le x\}\mathbb 1\{S^{{\rm kick},e}_0\ge s\}$, and $F^e_0$, $S^{{\rm kick},e}_0$ do not contain $\theta_e$. Its mean is $\sum_e\mathbb E[\int_{F}^{F+x}\varphi\ \mathbb 1\{S^{\rm kick}\ge s\}]$. Use (R) and Lemma 1.1. $\square$

This is the count of `step6_field_theory.md` 4.4 made exact: with the avalanche law, about $\delta\ell^{1/\nu}$ sites within $\delta$ per block of size $\ell$.

**What (P) needs** is the next moment: given a trigger at threshold that launches $A$, how many other sites within $2\delta$ launch a cascade that overlaps $A$ when the trigger is held. Resampling a second threshold turns it into an equal-time two-seed function, the mean over pairs of thresholds of $\varphi\varphi\times S\times$ (overlap of the two kick avalanches). This is open item 3 of `step6_field_theory.md`. The first moment does not bound it: in the fully connected model the ratio of the two is $1/P(S\ge s)$.

**What I can say.**

- **Nesting (proved).** If $t'\in\mathrm{supp}A$, the cascade that toppling $t'$ launches at $w_s$ with the trigger held is contained in $A$, site by site (the state after $A$ is blocked, and has both sites past the wells concerned, so it is blocked in the landscape with $t$ held and $t'$ kicked). If it reaches a neighbour of $t$ it topples $t$ in the true landscape, because $t$ is at threshold. So the launchers of exactly $A$ are the sites of $A$ whose cascade comes back to $t$.
- **Scaling count (argued).** If the chance that the cascade of a site at distance $r$ comes back to $t$ decays as the chance of an extent $r$, $r^{-(d+\zeta-2)}$, there are about $\ell^{2-\zeta}$ such sites in an avalanche of extent $\ell$, and $\lambda$ of them within $\delta$ at the cutoff. Then (P) holds. The fully connected model shows that this independence can fail completely.
- **Trivial regime.** The number of launchers within $2\delta$ is at most the number of sites of the region within $2\delta$, about $\delta p_0\ell^d$. So everything is fine when $\delta p_0L_m^d\lesssim1$, which is the linear-response regime at fixed size and says nothing uniform.
- **What locality gives.** With jumps bounded below, a neighbour's toppling changes a force by at least $\kappa_{\min}=cz_{\min}\gg\delta$. The first steps of a cascade are then cut with probability $O(\delta/\kappa_{\min})$ each, not with probability near one. I see no way to carry this to the bulk without a statement about the large-scale geometry of avalanches.

I could not prove (P) in any finite dimension, nor find an identity that implies it.

## 8. Checks of the statements listed as known

- **Sandwich** and its site-by-site corollary: proved here as (O5) and used in the frozen and kicked landscapes. Correct.
- **Linear response.** Theorem 4.1 and Proposition 4.2 bracket $D_{22'}$ for $\pm1$ jitter: $(1-\pi)_+^2\le D_{22'}/(\chi\delta/m^2)\le e^{2c_\varphi\delta}\chi_\delta/\chi$. At fixed size and $\delta\to0$ the $\pi$ tend to zero (for almost every landscape and every avalanche, $Q^*$ holds and $R^*=0$ once $\delta$ is small). So the limit is $\chi\delta/m^2$ provided $\chi_\delta\to\chi$, which I assume. This supplies the remainder that 2.3 left unwritten, for $\pm1$ jitter. Theorem 4.1 gives the lower half for any bounded law with the factor $\langle|g-g'|\rangle$.
- **Efron–Stein bound.** Correct, and exact in the form of Proposition 4.2.
- **Pair identity.** For a jump process the displacement $U$ in a window $W$ has $\mathbb E(U-NW)^2=2N[\Delta(0)-\Delta(W)]/m^4$. As a sum over avalanches, $\mathbb EU^2=\rho\langle S^2\rangle W+2\int_0^W(W-v)\mathcal P(v)\,dv$. Two derivatives give $\mathcal P(W)=N^2-N\Delta''(W)/m^4$; one derivative at $0^+$ gives $\chi=m^4\rho\langle S^2\rangle/2N$. Sign and prefactor as stated.
- **Bottleneck bound.** Section 6: correct for one-site bottlenecks with the factor $e^{c_\varphi\delta}$; open for cuts with several marginal sites.
- **The claim about the trigger's toppling time.** False as stated, true as amended (3.2).

## 9. Errors and limits

- **Nobody has checked this.** The proofs are short and I have reread them, but an error in a proof would not be caught by anything here except the two scripts, which test only deterministic statements on tiny systems.
- **Theorem 4.1 is not the lower bound.** It is an exact inequality whose right side is positive only if three frequencies are small. (H1), (H2) and (P) are unproved. The constants $C_i$ are unknown. I gave heuristic sizes only.
- **Worst case over jitters.** $P_{\rm cut}$ and $P_{\rm pre}$ take the least favourable other jitters. This loses a constant, not a power, if the hypotheses hold. If they fail it may lose more than the truth does.
- **System size.** Proposition 4.3 is useful only for $Nm^d=O(1)$. For larger systems the lost part must be bounded by motion inside the avalanche's own region, and I have no identity for that. Theorem 4.1 itself holds at any size.
- **Stationarity** is assumed, for the unjittered ensemble and, in Proposition 4.2, for the ensemble with smoothed threshold density. $\chi_\delta\to\chi$ is assumed.
- **(R)** excludes threshold densities with an edge. Where a threshold near an edge matters the ratios in Propositions 4.2, 4.3 and Corollary 6.2 are not bounded.
- **Section 5.5 is argued.** Theorems 5.1, 5.2, Lemma 5.3 and Proposition 5.4 are proved; the estimate of $\kappa_{\rm Arr}$ is not. The choice of blocks with disjoint $B_A$ and the control of fragmenting launchers are sketched. The logarithm is $\ln(Np_0\delta)$ because the sandwich is global; I believe the true one is smaller and cannot show it.
- **Which Arrhenius model.** Here the jitter is a fixed shift $-\delta\ln E$ of each threshold, as the brief defines it. A site kicked to within $\delta$ of threshold then fires at once with a probability that depends on its past. In a kinetic rule (rate set by the current barrier, as in `many_events_bound.md`) the cumulated rate does not jump at a kick. The two agree for a trigger that is not kicked, and differ for sites that a kick leaves within about $\delta$ of threshold. Theorem 5.1 is for the first model.
- **Section 7 uses model (M)**: Poisson distances of constant density, no site toppling twice. Propositions 7.2 to 7.4 are proved in (M). That the fully connected automaton at large $N$ is (M) on the scales used is standard but not proved here. The step from Proposition 7.2 to $D_{22'}$ assumes that the mean copy has the cusp of the unjittered copy. The scaling statements ($C_1$, $Q_1\asymp\mathrm{Var}$, Arrhenius) are derived, not proved.
- **The refutation is for the fully connected model only.** It does not say that the lower bound fails in finite dimension. It says that no proof can avoid using locality.
- **The enumeration in 7.3** has 16 points. Its numbers are far from any asymptotic regime and are reported only because they could have contradicted the claims and did not.
- **Lemma 3.4** gives a sufficient condition for $P_{\rm cut}=0$; I did not prove a converse.
- I did not reread Thiery, Le Doussal and Wiese; the pair identity is rederived in Section 8 and matches the form confirmed in the literature note.

**The counterexample hunts** (`check_lemmas.py`, seeds 1 to 6, 3000 landscapes each; rings of 1 to 6 sites, random $c$, $m^2$, $\delta$, jump lengths and thresholds; jitters random in $\{\pm1\}$ or $[-1,1]$, or Gumbel where stated). Each line is a deterministic implication; a violation would be a counterexample.

| Statement | Trials | Violations |
|---|---|---|
| sandwich (O5) | 63 444 | 0 |
| Lemma 3.1 (step formula), $g_e\in[-1.5,1.5]$ | 63 444 | 0 |
| Lemma 3.2, amended, on $Q^*$: leaves exactly at $w_s-ag_e$ | 22 704 | 0 |
| Lemma 3.3: $\Delta=S^{\rm kick}_g/N\ge N^{-1}\sum[A-C-B]_+$ on $Q^*$ | 22 704 | 0 |
| the claim of the brief as stated | 32 034 | 323, all with $t$ not yet in its well at $w_s-2a$ |
| Lemma 5.3 upper / lower | 14 437 / 11 872 | 0 / 0 |
| Theorem 5.1 item 1 | 46 023 | 0 |

`check_frame_mf.py`: Theorem 2.1 on 20 random functions (largest mismatch $5\times10^{-8}$, the error of the numerical integral); the enumeration of 7.3.

## 10. Files

- `/home/claude/out/step6_lower_bound.md` (this note)
- `/home/claude/work/lemma6/check_lemmas.py`
- `/home/claude/work/lemma6/check_frame_mf.py`

No existing file was changed.
