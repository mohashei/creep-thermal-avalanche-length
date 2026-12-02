# Step 5, helpers: the seed note checked, (T1) refuted, a resampling envelope without a logarithm, and what remains

30 November 2026 (UTC). Written by Claude (subagent). Nobody has checked this note.

This is theory. Small exact enumerations on rings of 2 to 7 sites were used only to hunt for counterexamples to deterministic lemmas; each is labelled as such. Nothing here is a simulation of (H) and no number below is evidence for (H).

Each statement is marked **proved**, **derived** (steps not all written), **argued**, **refuted**, **open**.

## 0. Summary

**Result in one paragraph.** (H) is **not proved** on $(U_1,4U_1]$. The seed note's five statements are correct. Its route to (H) fails as written at two lines: (T1) is false, and the constant-drag envelope cannot be used with exponential widths. Both are repaired. (T1) is replaced by an exact description of rest as a function of one width (a seal threshold $\theta_j$) and a hazard bound with an explicit cost. The envelope is replaced by a **resampling envelope** (Lemma R): the avalanche at a trigger is bounded by the response of the *true* landscape, with a few first widths redrawn from their own conditional law, to pushes of the well of bounded size at those sites. Its mean is fixed by the local tilt symmetry. It needs no bound on widths and gives no logarithm. (T3) is proved for one helper as a deterministic window. Together they give the first size-weighted bound on helpers at level $U$ that is uniform in $m$ and $N$ (Theorem 5), for triggers with one helper hop and bounded kicks. What is still open is the sum over nuclei with several short hops and the case of unbounded kicks; by the transfer theorem this is a static statement about fresh widths, with no avalanche in it.

| # | Statement | Status |
|---|---|---|
| A1 | Seed note, Lemma 1 (profile) | correct as stated |
| A2 | Seed note, Lemma 2 (envelope), including the configuration $c$ and the "last case" | correct as stated; three hypotheses made explicit (2.2) |
| A3 | Seed note, Lemma 3 ($\mathbb E\,G_B=\lvert B\rvert\,\Theta'/m^2$); the symmetry with free sites | correct as stated. Existence and finite mean, assumed there, are **proved** here for bounded thresholds and jumps (Proposition A1) |
| A4 | Seed note, Theorem E; the geometric sum | correct as stated. But $h_c\Theta'>1$ always: the bound beats the trivial bound 1 only where $\Theta'\sup_I\varphi<1-\Phi(\sup I)$ (2.4) |
| A5 | Seed note, Theorem E′; conditional independence of the two thresholds | correct as stated (2.5) |
| A6 | Theorem E″: E′ for unbounded thresholds and unbounded jumps, with no cut and no $\Theta'$ | proved, given existence and finite mean (5.4) |
| B1 | (T1) "rest is monotone in the widths" | **refuted**: explicit rings of 2, 3, 4; also for $\kappa G_0<\frac12$ (3.1) |
| B2 | Rest as a function of one first width: an arbitrary subset of $(\cdot,\min(\theta_j,\Delta_s)]$ together with all of $(\theta_j,\infty)$; set version | proved (3.3) |
| B3 | Replacement for (T1): conditional density of first widths, given everything else, at most $\prod_b\lambda e^{2\lambda(x_U+K_b)}$; independent exponentials above the seals | proved (3.4) |
| C1 | **Lemma W.** A helper site $j\ne e$ at a trigger with a long top has $0\le c_j\le\bar\iota_j$, with $c_j=\frac12(1-\kappa G_0)\Delta_j-d_j$ and $\bar\iota_j$ a sum of kernel entries to the other sites of the nucleus | proved (4.1); hunted, 533 helper sites, no violation |
| C2 | One far helper: window $\propto G_r$, summable, and its admissible part vanishes as $U\downarrow U_1$, uniformly in $m$, $N$ | proved (4.3) |
| C3 | Group form (cut inequality) | proved (4.2) |
| C4 | Helpers far from the top with non-summable weight | excluded for a single helper (proved). For composite far helpers single-site windows alone give a count $\propto N$; the cut inequality supplies the missing factor; the probability bound is **open** (4.5) |
| D1 | **Lemma R (resampling envelope).** No bound on widths, any level | proved (5.1), from the projection lemma and submodularity only. A sharper constant: derived; hunted, 9600 comparisons, no violation; 104 violations with half that push |
| D2 | Transfer theorem: size-weighted rates of classes of triggers are bounded by static ratios of fresh-law probabilities | proved, given (S0) and the trigger formula (5.2) |
| D3 | The logarithm of (T2) | removed. It is real for the constant-drag envelope's ordering lemma (argued), not for the statement (5.5) |
| E1 | **Theorem 5.** Motion launched by triggers with a long top, one helper hop at distance $r$ and kicks on the helper at most $\bar K$: at most $C(\bar K)\,b_r$, $\sum_rb_r<\infty$, $\sum_rb_r\to0$ as $U\downarrow U_1$; uniform in $m$, $N$ | proved, given (S0) and the trigger formula (6.2) |
| E2 | (H) on $(U_1,U_1(1+\eta_0)]$ | **conditional** on one named lemma (CB) (6.3). (CB) is open |
| F | (Z) near $U_1$: reduced to a count of avalanches, not of wells; the forward half is derived, the backward half (foreshock count) is open | derived; open (7) |

## 1. Setting, standing assumptions, labels

**Automaton** (Sections 2 and 5.4): as in `seed_conditional_bounds.md` Section 1. $N$ sites, site $i$ at a well centre $a_{i,k}$, force $f_i=c\sum_{j\sim i}(u_j-u_i)+m^2(w-u_i)$, thresholds $\theta_{i,k}$ with density $\varphi$, distribution function $\Phi$, hazard $h=\varphi/(1-\Phi)$; jumps $\ell_{i,k}=a_{i,k+1}-a_{i,k}$; $\varsigma=zc+m^2$; $\theta_{\rm low}=\theta_{\min}-\varsigma\ell_{\max}$; $\Theta'=\theta_{\max}-\theta_{\rm low}$. The landscape of each site is a two-sided stationary marked renewal process, sites independent. The state is the least blocked configuration among **all** configurations.

**Cusp chain** (Sections 3 to 7): model and notation of `step5_weak_form_attempt.md` 1.1, which I do not repeat in full. Widths $\Delta_-+$ exponential of rate $\lambda$. For a state $n$ at well position $w$: $d_j$ is the position of site $j$ past the centre of its parabola; $\Delta_j$ is its **first width** (the parabola it is in); $x_j=\frac12\Delta_j-d_j$ its margin; $v_j=\max(\Delta_-,2d_j)$, so that under the fresh law given validity $\Delta_j=v_j+$ an exponential of rate $\lambda$. Node energies $E(g)$ are measured from the state; $x_E=\sqrt{2G_0(U-E)}$. $D_i(g)$ is the total width hopped by site $i$ at node $g$. $G_r$ is the entry of $G$ at distance $r$ on the ring. A parabola is short if its width is at most $\Delta_s$. $U\le4U_1$ throughout.

**(S0), standing assumptions**, the same as in the step 5 note: a stationary regime exists; for every vector of well positions the least configuration at rest exists and has a finite mean (needed for its Proposition 2.3); events of probability zero (two critical quantities equal) are ignored.

**Statements quoted.** From `step5_weak_form_attempt.md`: Lemma G (1.3), Lemma M (1.4), Lemma 1.1 (1.5), Lemma 6.2 as quoted in 1.5, formula (1.1), Proposition 2.2, Proposition 2.3, Corollary 2.5, Lemma 3.1, Proposition 3.3, Corollary 3.4, Proposition 4.1, Proposition 4.2 (cut identity), Lemma 4.4, Lemma 4.5. From `hard_questions.md`: 6.1 (factorisation). From `conditioning_on_rest.md`: Proposition 7. Labels (H), (S1), (Z) are those of the step 5 note; (T1), (T2), (T3) those of the seed note.

## 2. Task A: the seed note, line by line

### 2.1 Lemma 1 (profile): correct as stated

- (i) and (ii): holding $e$ further ahead raises the force on its neighbours only, so the blocked set of the others shrinks and $\mathrm{Out}$ is non-decreasing. $\mathrm{Out}$ changes in $p$ only when a neighbour of $e$ reaches its threshold, so every jump of $\Psi_w$ contains an advance of a neighbour by at least one well.
- (iii): the proof is complete. It uses that the least blocked configuration exists; see Proposition A1.
- The remark for two sites is also correct: the set of blocked pairs $(k,l)$ is closed under the minimum, because the full blocked set is and $\mathrm{Out}$ is monotone.

### 2.2 Lemma 2 (envelope): correct as stated

I checked both halves, for any finite $B$, adjacent sites included.

- **Lower.** With $H_{BB}=\varsigma-c\,A_{BB}$ ($A$ the adjacency matrix) the free positions $v_B$ for drag $\theta_{\max}$ satisfy $H_{BB}(u_B-v_B)=\theta_{\max}-f_B(u)>0$, and $H_{BB}^{-1}\ge0$ entrywise because $H_{BB}$ is strictly diagonally dominant with non-positive off-diagonal entries. So $v_B<u_B$.
- **Upper, the configuration $c$.** $c_j\le u_j^+$ and $c_j\le u_j$ at every site, in all three cases. Where $c_i=u_i^+$ off $B$ the site is in the same well as in $u^+$ and $f_i(c)\le f_i(u^+)$. Where $c_i=u_i$ (off $B$, or on $B$ with $u_b\le u_b^+$), $f_i(c)\le f_i(u)$. **The last case:** $c_b$ is the last centre at or before $u_b^+$, so $0\le u_b^+-c_b<\ell_{\max}$ (strictly), and $f_b(c)-f_b(u^+)\le\varsigma\,(u_b^+-c_b)$ because all neighbours, in $B$ or not, have $c_j\le u_j^+$. Hence $f_b(c)<\theta_{\rm low}+\varsigma\ell_{\max}=\theta_{\min}\le\theta_b$. The claim holds.
- **Hypotheses that the note uses without saying so.** (a) The state is the least blocked configuration among all configurations, not the least one ahead of a start; $c$ need not be ahead of a start. (b) Each site has a well centre at or before any given height (two-sided landscape). (c) $m^2>0$, for $H_{BB}^{-1}$.

### 2.3 Lemma 3 (mean of $G_B$): correct as stated

- The upper system is the lower one with the well advanced by $\Theta'/m^2$ at the sites of $B$: $c\sum(u_j-u_b)+m^2(w-u_b)=\theta_{\rm low}$ is $c\sum(u_j-u_b)+m^2(w+\Theta'/m^2-u_b)=\theta_{\max}$.
- **The symmetry with free sites.** For $\phi\in\mathbb R^N$ put $\mathbf w'=\mathbf w+(1+\frac c{m^2}\Lambda)\phi$. Shifting $u$ by $\phi$ and the landscape of every site that has one by $\phi_i$ leaves every force unchanged at well vector $\mathbf w'$. A free site has no landscape and its equation $f_b=$ drag is preserved. So the least blocked configuration is shifted by $\phi$, free coordinates included. Nothing else is hidden, but three things are needed: stationarity of each site's landscape under real shifts, independently between sites (so that the vector of shifts $\phi$, whose components differ, preserves the law); the *global* least blocked configuration (a least configuration ahead of a start is not covariant); and the sum over **all** sites, free ones included, which is how $G_B$ is defined.
- **Existence and finite mean are not assumptions here.**

**Proposition A1 (proved).** For the automaton with $\theta_{i,k}\in[\theta_{\min},\theta_{\max}]$, $\ell_{i,k}\le\ell_{\max}$, $m^2>0$, with or without free sites of drag in $[\theta_{\rm low},\theta_{\max}]$: the least blocked configuration exists, every force on a site with a landscape satisfies $\theta_{\rm low}\le f_i<\theta_{\max}$, and $|u_i-w|\le\max(|\theta_{\rm low}|,|\theta_{\max}|)/m^2$ at every site.

*Proof.* *Non-empty.* Put every site with a landscape at its first centre at or beyond $M$ and solve for the free sites. All of these lie in $[M,M+\ell_{\max})$, the free sites below $M+\ell_{\max}$ once $M$ is large, so $f_i\le zc\,\ell_{\max}+m^2(w-M)<\theta_{\min}$ for $M$ large. *Bounded below.* A blocked configuration has $(m^2+c\Lambda)(w\mathbf 1-u)=f<\theta_{\max}\mathbf 1$, and $(m^2+c\Lambda)^{-1}$ is positive with row sums $1/m^2$, so $u_i>w-\theta_{\max}/m^2$. The blocked set is closed under the minimum and has finitely many elements below a given one, so it has a least element. *Lower bound on forces.* Move site $i$ of the state back by one well (and re-solve the free sites, which move back). No other site gains force. The result is not blocked, so it is $i$ that fails: its force there is at least $\theta_{\min}$, and that force is at most $f_i(\text{state})+\varsigma\ell_{\max}$. $\square$

### 2.4 Theorem E: correct as stated, and close to empty

- **The probability.** Given the rest and the centres of $e$, $e$ is in well $k$ exactly when $\theta_{e,j}\le\Psi_w(a_j)$ for all $j<k$ and $\theta_{e,k}>\Psi_w(a_k)$; $\Psi_w(a_k)$ rises at the rate $m^2$ between jumps; a jump is an avalanche seeded elsewhere. So the displayed probability is right.
- **The geometric sum** is right. A cleaner form: bracket $\times(1-\Phi(\Psi_w(a_k)))$ is the probability that $e$ is in well $k$, and these sum to one. Hence the motion launched at $e$ at thresholds in $I$ is at most
$$m^2\,\mathbb E\big[G_e(w)\;h(F_e(w))\;\mathbb 1\{F_e(w)\in I\}\big]\ \le\ \Theta'\sup_Ih ,$$
$F_e$ the force on $e$. This is the form the seed note uses in its Section 7.
- **Amendment to the remark "of the right order".** $\|\varphi\|_\infty\ge1/(\theta_{\max}-\theta_{\min})$ and $\Theta'>\theta_{\max}-\theta_{\min}$, so $h_c\Theta'>1$ always, while the total is exactly 1. Theorem E is non-trivial only for sets $I$ with $\Theta'\sup_I\varphi<1-\Phi(\sup I)$: thresholds whose density is below $1/\Theta'$. It does not shrink with $|I|$.

### 2.5 Theorem E′: correct as stated

- **Claim (iii).** A pair $(k',l')\le(k,l)$, different from $(k,l)$, is of one of three kinds. If $k'<k$ and $l'<l$, its being blocked involves $\theta_{e,k'}$ and $\theta_{j,l'}$ only. If $k'=k$, $l'<l$: it is blocked exactly when $\theta_{e,k}>f^e_{kl'}$ and $\theta_{j,l'}>f^j_{kl'}$; the first follows from $\theta_{e,k}>f^e_{kl}\ge f^e_{kl'}$ (the force on $e$ is non-decreasing in the position of $j$, directly if they are neighbours and through $\mathrm{Out}$ otherwise). The third kind is symmetric. And "$(k,l)$ blocked and no smaller pair blocked" is "$(k,l)$ is the least blocked pair", by closure under the minimum. So, with everything but $(\theta_{e,k},\theta_{j,l})$ fixed, $\{\text{state}=(k,l)\}$ is the rectangle $\{\theta_{e,k}>f^e_{kl}\}\times\{\theta_{j,l}>f^j_{kl}\}$ or empty. The two thresholds are independent with truncated laws.
- The rest (hazard at most $h_c$ below the cut, $S\le G_B$ with $G_B$ fixed by the conditioning) is as stated. The bound $2h_c^2\Theta'\iota$ is non-trivial for small $\iota$.

### 2.6 Checks (counterexample hunt; `automaton_check.py`)

Rings of 5, 30 landscapes, $B$ of one, two adjacent, two apart, three sites: 5508 avalanches, no violation of the order, of $S\le G_B$ (largest ratio 0.92), or of $\theta_{\rm low}\le f_i<\theta_{\max}$. Rectangle structure of 2.5: 11 760 cases (state recomputed from scratch with the two thresholds moved across the two forces), no failure.

## 3. Task B: (T1) is false; what replaces it

### 3.1 Counterexamples (exact)

**Example 1** (ring of 2, each site's two neighbours are the other site; $\kappa=\Delta_-=1$, $c=0.25$, $m^2=10^{-9}$, $U=4U_1$; then $\kappa G_0=0.75$, $\kappa G_1=0.25$, $x_U=0.75$, $U=0.375$, $\Delta_s=2$). State with first widths $(1,1)$, later widths 10, margins $x_0=0.553$, $x_1=0.45$ (positions $d=(-0.053,\,0.05)$).

| node (hops of site 0, site 1) | pass | energy |
|---|---|---|
| $(0,1)$ | 0.1350 | 0.0750 |
| $(1,1)$ | 0.1362 | 0.0030 |
| $(1,0)$ | 0.2039 | 0.1780 |

All energies are non-negative and no further edge is in band: **at rest.** Lengthen the first width of site 1 from 1 to $1+\delta$, later centres shifting by $\delta$: $E(1,1)=0.178+(1+\delta)(0.125\,\delta-0.175)$, the edge into $(1,1)$ stays in band, and $E(1,1)<0$ for $0.0735<\delta<0.3265$. **Rest is lost** on that interval and regained beyond it (script output: at rest at 1.0735 and 1.3265, not at 1.08, 1.1, 1.2, 1.3).

**Example 2** (ring of 4, $c=2$, $m^2=0.05$, $U=3.9U_1$, $\kappa G_0=0.365<\frac12$). First widths $(1.86125,\,1.03232,\,9,\,9)$, positions $d=(0.37392,\,0.32667,\,0,\,0)$. Basin: $(0,1,0,0)$ with energy 0.00127 and $(1,1,0,0)$ with energy 0.00127: at rest. With the width of site 1 lengthened by 0.03: $E(1,1,0,0)=-0.00032$, reached in band at pass 0.1636: **not at rest.**

**A ring of 3** ($c=0.5$, $\kappa G_0=0.579$) gave one case in 30 random configurations at rest with a non-trivial basin (`t1_static.out`).

**How rare.** Among driven states, 7632 lengthenings of widths of sites that hop in the basin lost rest in 0 cases (`t1_counter.out`); the step 5 note reports 0 in 1442. In a designed family (ring of 4) 105 of 18 083 configurations lost rest. The failure needs a node of the basin within a small energy of the state. It is rare, and it has positive probability.

### 3.2 The mechanism

By (1.1), $\partial E(g)/\partial\Delta_j=-\kappa\,p_j(g)$ at nodes where $j$ has hopped. Right after its own hop $j$ sits behind the centre of the new parabola and the node rises with $\Delta_j$. If another site hops as well, its kick can carry $j$ past that centre: $p_j(g)>0$, and the node falls as $\Delta_j$ grows. In Example 1 the hop of $j$ is downhill out of a node that is uphill; a wider parabola releases more. Lengthening shifts the potential beyond the cusp, $V'(u)=V(u-\delta)$; it does not raise it. Only an infinite lengthening does.

### 3.3 Rest as a function of one width (proved)

For a valid state $n$ and a site $j$ let $\mathcal B^{(j)}$ be the set of nodes $g\ge n$ with $g_j=n_j$ reached in band without an edge of $j$; $R^{(j)}$: all of them have energy $\ge0$;
$$\theta_j=2\max_{g\in\mathcal B^{(j)}}\big[p_j(g)+x_{E(g)}\big].$$
None involves a width of $j$. For a finite set $B$ define $\mathcal B^{(B)}$, $R^{(B)}$, $\theta^{(B)}_b$ in the same way, with all sites of $B$ sealed. Let $K_b^{(B)}=\max_{g\in\mathcal B^{(B)}}\kappa\,(GD(g))_b$, the largest kick that $b$ receives there. Then $\frac12\theta^{(B)}_b-d_b\le x_U+K_b^{(B)}$.

**Proposition B1.** Let $U\le4U_1$ and fix everything but $\Delta_j$.
1. If $\Delta_j>\theta_j$: $n$ is at rest if and only if $R^{(j)}$ holds.
2. If $\Delta_s<\Delta_j\le\theta_j$: $n$ is not at rest.
3. Rest implies $R^{(j)}$.

So on $R^{(j)}$ the set of values of $\Delta_j$ at rest is $(\max(\theta_j,v_j),\infty)$ together with some subset of $(v_j,\min(\theta_j,\Delta_s)]$, and it is empty off $R^{(j)}$. Set version: if $\Delta_b>\theta_b^{(B)}$ for every $b\in B$, then $n$ is at rest if and only if $R^{(B)}$ holds.

*Proof.* 3: the sealed chain is a subgraph with the same weights. 1: take a path in band to a first node of negative energy. Without an edge of $j$ it lies in $\mathcal B^{(j)}$, against $R^{(j)}$. Otherwise its first edge of $j$ leaves a node $g\in\mathcal B^{(j)}$ of energy $\ge0$, so by Lemma 1.1 (i) of the step 5 note $\frac12\Delta_j-p_j(g)\le x_{E(g)}$, that is $\Delta_j\le\theta_j$. 2: at the maximiser the edge of $j$ is in band, and by Lemma 1.1 (ii) it enters a node of negative energy. The set version is the same with "first edge of a site of $B$". $\square$

This is Lemma 3.1 of the step 5 note without the assumption that the parabola is long, and its Proposition 4.1 (i) with the exact threshold.

**What is true of (T1) (proved).** A site does not hop in the basin exactly when $\Delta_j>\theta_j$. So: lengthening the first width of a site that does not hop in the basin keeps rest; lengthening any first width to a value above $\theta_j$ keeps rest; (T1) can fail only for a site that hops in the basin and only at values up to $\theta_j$.

### 3.4 The replacement: a hazard bound with the cost of a seal (proved)

What Theorem E′ needs is not monotonicity. It needs that, given the state and everything else, the first widths of a few sites have a density that is bounded relative to the mass of the set at rest, and that they are independent on a region of fixed mass.

**Proposition B3.** Let $B$ be finite and $\mathcal F_B$ the $\sigma$-field of the state at $w$, the landscape behind it and all widths ahead except $(\Delta_b)_{b\in B}$. Then:
1. given $\mathcal F_B$, $(\Delta_b)_{b\in B}$ has the fresh law (independent, $v_b+$ exponential) restricted to the set $\mathfrak A_B$ of values at rest;
2. $\mathfrak A_B\supset\prod_b(\theta_b^{(B)},\infty)$, and on that product the conditional law is a product of exponentials of rate $\lambda$ started at $\theta_b^{(B)}$: **independent and memoryless above the seals**;
3. for measurable $W_b\subset(v_b,\infty)$,
$$P\big(\Delta_b\in W_b\ \forall b\in B\ \big|\ \mathcal F_B\big)\ \le\ \prod_{b\in B}\lambda\,|W_b|\;e^{\lambda(\theta_b^{(B)}-\inf W_b)_+}\ \le\ \prod_{b\in B}\lambda\,|W_b|\,e^{2\lambda(x_U+K_b^{(B)})}.$$

*Proof.* 1 is the factorisation (`hard_questions.md` 6.1). 2 is Proposition B1. 3: the numerator is at most $\prod_b\lambda|W_b|e^{-\lambda(\inf W_b-v_b)}$, the denominator at least $\prod_be^{-\lambda(\theta_b^{(B)}-v_b)_+}$; and $\inf W_b\ge v_b\ge2d_b$. $\square$

- The cost $e^{2\lambda K}$ is real (**argued**). If neighbours of $j$ hop in the basin and kick $j$ by $K$, the values of $\Delta_j$ between $2d_j$ and about $2(d_j+K)$ are at rest only on the small set where $j$ may hop and every node stays non-negative. So the hazard is not bounded uniformly in the surroundings.
- **What is not available:** a bound on $K_b^{(B)}$ that does not depend on the other sites. $K_b^{(B)}\le\kappa\Delta_s\sum_{l\notin B}G_{bl}\ell_l$ ($\ell_l$ the number of consecutive short parabolas ahead of $l$), and $\ell_l$ is unbounded. This is the origin of the restriction "kicks at most $\bar K$" in Theorem 5.

## 4. Task C: (T3), helpers are companions

### 4.1 The window of one helper (proved)

At a trigger of kind (a) take a lowest escape made of forward edges (Lemma M), cut at its first node of negative energy: nodes $g_0=n,\dots,g_T$, edge $t$ made by site $i_t$ with weight $\omega_t$, $\max_t\omega_t=U$, top edge $t^*$ the first with $\omega_t=U$. A **helper site** hops at some $t<t^*$. The top is **long** if the parabola crossed at $t^*$ is long; then $T=t^*$ (Lemma 1.1 (ii)) and $g^*=g_{T-1}$. For a site $j$ put
$$c_j=\tfrac12(1-\kappa G_0)\,\Delta_j-d_j ,\qquad\text{so that}\qquad E(n+e_j)=\kappa\,\Delta_j\,c_j ,$$
the cost per unit width of the hop of $j$ alone from the state.

**Lemma W.** Let $U\le4U_1$, a trigger of kind (a) with a long top at site $e$, and $j\ne e$ a helper site. Then $\Delta_j\le\Delta_s$ and
$$0\ \le\ c_j\ \le\ \bar\iota_j:=\kappa\sum_{i\ne j}G_{ij}\,D_i(g^*)\ +\ \max_{i\ne j}\frac{G_{ij}}{G_0}\Big(x_U+\tfrac12\kappa G_{ij}D_j(g^*)\Big),$$
the maximum over the sites $i$ that hop after the first hop of $j$ (the top site included).

*Proof.* $\Delta_j\le\Delta_s$ is Lemma 6.2. *Lower bound.* If $x_j(n)\le x_U$ the direct edge of $j$ from the state has weight $x_j(n)^2/2G_0\le U$. Were $E(n+e_j)<0$, this one edge would be an escape. Its height cannot be below $U$, because $H=U$; and if it equals $U$ it is an edge of weight exactly $U$ other than the top edge (when it is the first edge of the path it precedes the top and has weight below $U$), a tie. So $E(n+e_j)\ge0$. If $x_j(n)>x_U$ then $E(n+e_j)=\kappa\Delta_j(x_j-\frac12\kappa G_0\Delta_j)>\kappa\Delta_j(x_U-\frac12\kappa G_0\Delta_s)=0$.

*Upper bound.* Remove all hops of $j$ from the path. For an edge $t$ after the first hop of $j$, with $i_t\ne j$, let $l$ be the number of hops of $j$ in $g_{t-1}$, $D^{(l)}$ their total width and $g'=g_{t-1}\setminus j$. The cut identity (Proposition 4.2 (i) of the step 5 note) gives
$$E(g')=E(g_{t-1})-\kappa D^{(l)}c_l+\kappa^2D^{(l)}\sum_{i\ne j}G_{ij}D_i(g_{t-1}),\qquad x_{i_t}(g')=x_{i_t}(g_{t-1})+\kappa G_{i_tj}D^{(l)},$$
with $c_l=\frac12(1-\kappa G_0)D^{(l)}-d_j\ge c_1=c_j$. The weight of an edge is at most $E+x_+^2/2G_0$, with equality for edges in band out of nodes of energy $\ge0$ (Lemma 1.1), and there $x_+\le x_U$. So the new weight satisfies
$$\omega'_t-\omega_t\ \le\ -\kappa D^{(l)}\Big[c_l-\kappa\sum_{i\ne j}G_{ij}D_i(g_{t-1})-\frac{G_{i_tj}}{G_0}\big(x_U+\tfrac12\kappa G_{i_tj}D^{(l)}\big)\Big].$$
All hops before the top are in $g^*$. If $c_j>\bar\iota_j$, every edge after the first hop of $j$ has $\omega'_t<\omega_t\le U$, and the edges before it are unchanged and below $U$ because they come before the top. The last edge crosses the same long parabola of $e$ and is in band; it leaves a node of energy $\ge0$ and enters negative energy (Lemma 1.1 (ii)), or an earlier node is already negative. Either way there is an escape of height below $U$, against $H=U$. $\square$

- **In words:** a helper must sit in a short parabola, and the cost of its own hop, per unit width, must be below what it exchanges with the other sites of the nucleus through the elastic kernel.
- **One helper making one hop**, at distance $r$ from the top: $0\le c_j\le\bar\iota_r:=\frac{G_r}{G_0}\big(x_U+\frac12\kappa G_r\Delta_s\big)$.
- **As a window for the unrevealed landscape of $j$:** $\Delta_j\in W_j=\big[\frac{2d_j}{1-\kappa G_0},\frac{2(d_j+\bar\iota_j)}{1-\kappa G_0}\big]\cap(v_j,\Delta_s]$, an interval whose position is fixed by the state and whose length is at most $\min\big(\Delta_s-\Delta_-,\ 2\bar\iota_j/(1-\kappa G_0)\big)$. Uniformly in $m$ and $N\ge2$: $1-\kappa G_0\ge2c/(\kappa+m^2+4c)$.
- **Not covered:** a helper at the top site itself (it hops a short parabola and tops through a later one), and short tops when the helper also makes the last hop. For a short top and a helper that does not make the last hop the same proof works with $D(g^*)$ replaced by the widths of all short hops of the escape.
- **Hunt** (`window_check.py`, rings of 6 and 7, $\kappa G_0=0.77$, 0.57, 0.34, 0.33): 10 000 triggers, 517 of kind (a) with a long top and helpers, 533 helper sites: $c_j<0$ never, $c_j>\bar\iota_j$ never, largest $c_j/\bar\iota_j=0.94$.

### 4.2 Groups (proved)

**Cut inequality.** Same setting, $C$ a set of helper sites not containing $e$, $D^C$ and $D^a$ the hops of $C$ and of the others. Then there is an edge $t\le T$ after the first hop of $C$, made by a site outside $C$, with
$$E\big(D^C(g_{t-1})\big)\ \le\ \kappa^2\,D^a(g_{t-1})\!\cdot\!G\,D^C(g_{t-1})+\frac{k\,(x_U+\frac12k)}{G_0},\qquad k=\kappa\,\big(GD^C(g_{t-1})\big)_{i_t}.$$
The proof is the one above with $C$ in place of $j$. The left side is the energy of the node in which only the group has hopped. The right side is what the group exchanges with the rest.

### 4.3 Summability, and the limit $U\downarrow U_1$ (proved)

- $\sum_{r\ne0}G_r=\frac1{\kappa+m^2}-G_0$ and $x_U+\frac12\kappa G_r\Delta_s\le2x_U$, so $\sum_{r\ne0}\bar\iota_r\le2x_U\big(\frac1{(\kappa+m^2)G_0}-1\big)\le\frac{4c\,x_U}{\kappa+m^2}$, uniformly in $N$.
- Tail: the Neumann series $G=\frac1{\kappa+m^2+2c}\sum_k\beta^kP^k$, $\beta=\frac{2c}{\kappa+m^2+2c}\le\frac{2c}{\kappa+2c}$, $P$ the nearest-neighbour step, gives $\sum_{|r|>R}G_r/G_0\le\beta^R(1+2c/\kappa)$, uniformly in $m$ and $N$.
- Hence $\sum_{r\ne0}\min\big(\Delta_s-\Delta_-,\ 2\bar\iota_r/(1-\kappa G_0)\big)\to0$ as $U\downarrow U_1$, uniformly in $m$ and $N$: the admissible part of every window is inside $[\Delta_-,\Delta_s]$, which shrinks to a point. $\bar\iota_r$ itself does not vanish.

### 4.4 The conditional probability of the window

By Proposition B3 with $B=\{j\}$: $P(\Delta_j\in W_j\mid\mathcal F_j)\le\lambda|W_j|e^{2\lambda(x_U+K_j)}$. **Proved.** The explicit bound asked for exists, and it is not uniform: it carries the kick $K_j$ that $j$ receives from other sites that hop in the basin.

### 4.5 Nuclei with gaps: what is decided

- **A single far helper: decided.** Its window is at most $2\bar\iota_r/(1-\kappa G_0)\propto G_r$, summable in $r$. A lowest escape never uses a single helper at distance $r$ outside that window. **Proved.**
- **Composite far helpers: single-site windows are not enough.** In $\bar\iota_j$ the kernel connects $j$ to every site of the nucleus, not to the top only. Two helpers next to each other and far from the top have windows of order one relative to each other: the first pays, the second gains from the first's kick. Bounding such pairs by the product of their single-site windows gives a total of order $N\sum_sG_s^2$ over positions, which is **not summable**. So the count of the seed note, "a window that shrinks with $r$ as the elastic kernel", is wrong for helpers of helpers.
- **What restores it:** the cut inequality with $C$ the pair. The node in which only the pair has hopped must have energy at most the pair's exchange with the rest, of order $G_r$. Along a ray $D=t\hat D$ the function $E(t\hat D)=t^2A-tB$ has derivative at least $tA$ wherever $E\ge0$, with $A=\frac\kappa2\hat D^T(1-\kappa G)\hat D>0$; so the set $\{0\le E(D^C)\le I\}$ has volume linear in $I$ (**derived**). The pair then carries one factor $G_r$ and one factor $G_s$: summable.
- **What is missing.** That bound needs $E(D^C)\ge0$, which holds when the group's own node is in the basin and can fail when it is not (the group's node may be below the state and unreachable without help). In that case the complement of the group is cheap by the same computation, and a small help unlocks a large gain. I did not turn this alternation into a bound. **Open.** It is a statement about fresh widths and the graph of hop vectors only.

## 5. Task D: wide parabolas. A resampling envelope

### 5.1 Lemma R (proved)

Take two landscapes that differ only in the first widths of the sites of a finite set $B$, $s_b\le s'_b$ (the later centres shifted accordingly), and a node $n$ that is valid in both, with positions $d$, and at rest in the second (it is its state at $w$). In the first it need not be at rest. Write $q_n$ for the configuration of $n$, $\sigma_b=s'_b-s_b$, $\varsigma_\kappa=\kappa+m^2+2c$, and
$$\delta^*_b=\frac{\varsigma_\kappa}{m^2}\,\max\big(s'_b-s_b,\ \tfrac12s'_b-d_b\big).$$
Let $R^1$ be the least configuration at rest ahead of $q_n$ in the first landscape, and $R^2$ the least configuration at rest in the second landscape with the well advanced by $\delta_b$ at each $b\in B$.

**Lemma R.** If $\delta_b>\delta_b^*$ for all $b\in B$, then every site of $B$ has crossed its first cusp in $R^2$, and $R^1\le R^2-\sum_b\sigma_be_b$ site by site. In particular the total displacement from $q_n$ to $R^1$ is at most that from $q_n$ to $R^2$. The same holds if both systems carry a common further change of the landscape ahead that does not involve the first widths of $B$. The level $U$ is arbitrary.

*Proof.* *Forcing.* $R^2\ge q_n$, because $q_n$ is the least configuration at rest of the second landscape before the push and rest sets shrink when the well advances. If $R^2_b$ were at or before the first cusp of $b$, the forward force on $b$ at $R^2$ would be at least its value with $b$ at the cusp and the neighbours at $q_n$, which is $m^2\delta_b-\varsigma_\kappa(\frac12s'_b-d_b)>0$ (the force vanishes at $q_n$, a minimum). A configuration with a positive forward force is not at rest. So $R^2$ lies in the region $\mathcal U_2$ where every $b\in B$ is beyond its first cusp.

*A change of coordinates.* Let system $1'$ be the first landscape with the first parabola of every $b\in B$ removed (its second parabola continued backwards), and $\tilde u=u-\sum_b\sigma_be_b$. Expanding the two quadratic terms, for $u\in\mathcal U_2$,
$$E^{2}(u)=E^{1'}(\tilde u)-F\!\cdot\!\tilde u+\text{const},\qquad F=m^2\delta-(m^2+c\Lambda)\sigma ,$$
and $F\ge0$: off $B$ it is $c\sum_{j\sim i}\sigma_j$, on $B$ at least $m^2\delta_b-(m^2+2c)\sigma_b$. So $\tilde R=R^2-\sigma$ is at rest in the system $1''$ with energy $E^{1'}-F\cdot u$. It is a critical point, the minimum of a cell $h\ge n$: $\tilde R=u^{*1}(h)+GF\ge q_n+\kappa GD^1(h)\ge q_n$.

*Comparison.* For $p\ge y$: $E^{1''}(p)-E^{1''}(y)\le E^1(p)-E^1(y)$, because $V^{1'}_b-V^1_b$ is non-negative and non-increasing and $F\ge0$. Put $y=R^1\wedge\tilde R\ge q_n$ and suppose $y\ne R^1$. Then $y$ is not at rest in system 1, and by the projection lemma (`conditioning_on_rest.md` Lemma 1; `hard_questions.md` 1.5 for continuous heights) it has a way out $p$ inside $[y,R^1]$. Then $p\vee\tilde R$ starts at $\tilde R$, stays ahead of it, and by submodularity of $E^{1''}$ and $p_t\wedge\tilde R=y$,
$$E^{1''}(p_t\vee\tilde R)-E^{1''}(\tilde R)\ \le\ E^{1''}(p_t)-E^{1''}(y)\ \le\ E^1(p_t)-E^1(y):$$
a way out of $\tilde R$ in system $1''$. Contradiction. So $R^1\le\tilde R$. $\square$

- This generalises Lemma 4.5 of the step 5 note (one site, pull against push) to sets and to any pair of first widths, and proves it at the level of configurations: only the projection lemma and submodularity are used, not Lemma G or Lemma 4.4.
- **No width is bounded anywhere.** The push compensates the *difference* of two first widths and the *margin* of the site, not its pinning force. A site far out in a very wide parabola has a large position and an ordinary margin.
- **A sharper constant (derived; hunted).** At the level of nodes, Lemma 4.4 of the step 5 note gives the same conclusion with $\delta^*_b=\max(\sigma_b(1-\kappa G_0),\frac12s'_b-d_b)/(m^2G_0)$, which is smaller ($1/G_0\le\varsigma_\kappa$). That argument compares a node in two systems and does not check that the node is valid backwards in the first; I use the constant above. **Hunt** (`lemmaR_check.py`, rings of 4 and 5, four parameter sets, $B$ of one or two sites, random $s\le s'$, the first system both at rest and just past a trigger) with the *smaller* pushes: 9600 comparisons, 5682 with a moving first system, no violation. With those pushes halved: 104 violations.

### 5.2 The transfer theorem (proved, given (S0) and the trigger formula of 6.1)

For a deterministic $\boldsymbol\delta\ge0$ let $\mathrm{Resp}(\boldsymbol\delta)$ be the total displacement of the true stationary state when the well is advanced by $\delta_b$ at each site $b$. By Proposition 2.3 (1) of the step 5 note, $\mathbb E\,\mathrm{Resp}(\boldsymbol\delta)=\sum_b\delta_b$, exactly, at every $N$, $m$ and level; and $\mathrm{Resp}$ is non-decreasing in $\boldsymbol\delta$.

**Theorem T.** Let $e$ be a site, $C\not\ni e$ finite, $B=C\cup\{e\}$, $t_0>0$. Consider triggers of kind (a) through the first cusp of $e$ over a long parabola. On $L_e$ their rate and their avalanche are functions of $s=(\Delta_b)_{b\in C}$ and $\mathcal F_B$: $\theta_e(s)$, $\dot\theta_e(s)$, $\mathcal S_e(s)$. Let a class of such triggers be given by a set $\mathcal T$ of values of $s$ (depending on $\mathcal F_B$) and an event $\mathcal K\in\mathcal F_B$. Suppose that on $\mathcal K$, for $s\in\mathcal T$, there are $q_b\ge s_b$ such that $n$ is at rest for all $\Delta_e>\theta_e(s)$, $\Delta_b\in(q_b,q_b+t_0]$, and deterministic $\bar\delta_b$ with $\bar\delta_b>\delta^*_b$ of Lemma R for all these values (with $s_e=\theta_e(s)$). Then the motion per unit $w$ launched by the class is at most
$$\mathbb E\Big[\mathrm{Resp}(\bar{\boldsymbol\delta})\;\rho\;;\mathcal K\Big],\qquad\rho=\frac1{1-e^{-\lambda t_0}}\int_{\mathcal T}\lambda\,\dot\theta_e(s)\prod_{b\in C}\frac{p_b(s_b)\,ds_b}{P_0\big(\Delta_b\in(q_b,q_b+t_0]\big)},$$
$p_b$ the fresh density. If $\rho\le r\,m^2$ on $\mathcal K$ with $r$ deterministic, the motion is at most $r\,m^2\sum_{b\in B}\bar\delta_b$.

*Proof.* Given $\mathcal F_B$, $(\Delta_e,s)$ is fresh restricted to the set at rest, of fresh mass $Z$ (Proposition B3). By the trigger formula the rate, weighted by the avalanche, is $\frac1Z\int_{\mathcal T}\prod_bp_b\,ds\ \lambda\dot\theta_e(s)\,\mathcal S_e(s)\,P_0(\Delta_e>\theta_e(s))$. By Lemma R, for every $s'$ in $Q(s)=(\theta_e(s),\theta_e(s)+t_0]\times\prod_b(q_b,q_b+t_0]$, $\mathcal S_e(s)$ is at most the response to $\bar{\boldsymbol\delta}$ of the landscape with first widths $s'$; its state at $w$ is $n$ because $n$ is at rest in it. Average over $s'\in Q(s)$ with the fresh law:
$$\mathcal S_e(s)\,P_0(Q(s))\ \le\ \mathbb E_0\big[\mathrm{Resp}(\bar{\boldsymbol\delta})\,;Q(s)\big]\ \le\ Z\ \mathbb E\big[\mathrm{Resp}(\bar{\boldsymbol\delta})\mid\mathcal F_B\big].$$
$Z$ cancels. $P_0(\Delta_e>\theta_e(s))/P_0(\Delta_e\in(\theta_e(s),\theta_e(s)+t_0])=1/(1-e^{-\lambda t_0})$ by memorylessness. $\square$

- **The top site pays no seal.** Its survival factor in the trigger formula cancels against the mass of its resampling interval, whatever its width. The kicks it receives enter only the size of its push.
- **What the theorem does.** The avalanche has left the estimate. What remains, $\rho$, is a ratio of fresh-law probabilities at a fixed state: the mass of the class against the mass of a region at rest above it. The selection problem of the step 5 note (4.5, points 2 and 3) is thereby reduced, for classes defined by first widths, to making $\rho$ **uniformly** small. The difficulty has moved to the word "uniformly".
- Compared with the envelope $G_B$: $\mathrm{Resp}$ depends on the landscape of $B$, so it is not independent of the class. It does not need to be, because the class is integrated against the conditional law of the very widths that are redrawn.

### 5.3 The companion theorem at level $U$ (proved, given (S0) and 6.1)

**Corollary 5.1.** Let $e\ne j$, at any distance, $\iota>0$, $\bar K\ge0$. The motion per unit $w$ launched by simple triggers at $e$ at moments when $j$ has a long first parabola with $\Delta_j-\theta_j\le\iota$ and $\frac12\theta_j-d_j\le x_U+\bar K$ is at most
$$\frac{2\lambda^2\,\iota}{(1-e^{-\lambda t_0})^2}\cdot\frac{\varsigma_\kappa\,\big(2x_U+\bar K+\frac12\iota+2t_0\big)}{\kappa+m^2}\qquad\text{for every }t_0>0,\ N,\ m .$$

*Proof.* Two long sites: rest is $R^{(ej)}$ and $\Delta_e>\theta_e$, $\Delta_j>\theta_j$, a rectangle (Proposition B1, set version; $j$ does not hop, so the thresholds are those of the doubly sealed basin). Theorem T with $C=\{j\}$, $\mathcal T=(\theta_j,\theta_j+\iota]$ and $q_j=s$: by memorylessness $p_j(s)/P_0(\Delta_j\in(s,s+t_0])=\lambda/(1-e^{-\lambda t_0})$, and $\dot\theta_e=2v_d$ at a simple trigger, so $\rho=2\lambda^2v_d\,\iota\,(1-e^{-\lambda t_0})^{-2}$. Pushes: $\frac12\theta_e-d_e=x_U$ gives $\bar\delta_e=\varsigma_\kappa(x_U+t_0)/m^2$; $\frac12s'_j-d_j\le x_U+\bar K+\frac12(\iota+t_0)$ gives $\bar\delta_j=\varsigma_\kappa(x_U+\bar K+\frac12\iota+t_0)/m^2$. $\square$

This is Theorem E′ for the rule at level $U$, with exponential widths, no cut and no logarithm.

### 5.4 The same device in the automaton: Theorem E″ (proved, given existence and finite mean)

**Theorem E″.** Automaton with thresholds $\theta_{\min}+$ exponential of rate $\beta$, any law of jumps, bounded or not. For $e\ne j$ at any distance and $\iota>0$, the motion per unit $w$ launched by triggers at $e$ at moments when $j$ is within $\iota$ of its threshold is at most
$$\frac{(e^{\beta\iota}-1)(2+\beta\iota)}{(1-e^{-1})^2}\ =\ 5.01\,\beta\iota\,(1+O(\beta\iota)) .$$

*Proof.* Fix all but $\theta_{e,k},\theta_{j,l}$ and let the state be $(k,l)$; write $X=\theta_{e,k}-f^e_{kl}$, $Y=\theta_{j,l}-f^j_{kl}$, independent and truncated (2.5). Compare the landscape with $(X,Y)=(0^+,y)$ to the one with $(t,y')$, $y'\ge y$, and the well advanced by $t/m^2$ at $e$ and $(y'-y)/m^2$ at $j$. In the second, the two occupied wells have the same blocking conditions as in the first and every other well of $e$ and $j$ feels a larger force, so its blocked set is contained in the first's and its least blocked configuration is ahead. Average over $t\in(0,t_0]$, $y'\in(\iota,\iota+t_0]$: the avalanche is at most $\mathbb E[\mathrm{Resp}\mid\cdot]/(P(X\le t_0)P(Y\in(\iota,\iota+t_0]))$ with pushes $t_0/m^2$ and $(\iota+t_0)/m^2$. The trigger rate is $m^2h(f^e)$. For the exponential law, $h/P(X\le t_0)\le\beta/(1-e^{-\beta t_0})$ and $P(Y\le\iota)/P(Y\in(\iota,\iota+t_0])\le(e^{\beta\iota}-1)/(1-e^{-\beta t_0})$, also when the force is below $\theta_{\min}$. The mean response is $(2t_0+\iota)/m^2$. Take $t_0=1/\beta$. $\square$

- $\Theta'=\theta_{\max}-\theta_{\min}+\varsigma\ell_{\max}$ has been replaced by the scale $1/\beta$ of the threshold law. Neither $\theta_{\max}$ nor $\ell_{\max}$ is needed, and no cut.
- For a general threshold law the proof needs the hazard bounded above and $P(Y\in(\iota,\iota+t_0]\mid Y>0)$ bounded below; near a sharp upper edge the second fails, which is the seed note's cut again.

### 5.5 The logarithm of (T2)

- **Removed**, by 5.1 to 5.4: the size-weighted bounds of the seed note hold for unbounded widths (cusp chain) and unbounded thresholds and jumps (automaton) with constants that do not involve the size.
- **It is real for the constant-drag envelope (argued).** Lemma 2 orders the true state between two free sites only if the pinning force on the freed site stays within the drag at every height it visits. One site already shows it: $u-w=-\kappa p/m^2$, against $w-F/m^2$ for the free site, so the order fails when the site is more than $F/\kappa$ past its centre. In an avalanche that moves a site by $L^\zeta$ the site crosses about $L^\zeta$ parabolas, the widest of width about $\frac\zeta\lambda\ln L$, and such avalanches carry most of the motion. So a drag that works for them grows as $\ln L$. The seed note's estimate is right about its own method.
- It is not a property of the statements. Corollary 5.1, Theorem E″ and Theorem 5 are bounds of the same kind as E′ and contain no largest width, no largest threshold and no size.

## 6. Task E: what can be assembled

### 6.1 The trigger formula (derived in the step 5 note, 3.3 (c); argument completed here up to ties)

For $\Psi\ge0$ that does not depend on the first width of $e$: the expected sum of $\Psi$ over triggers of kind (a) in $dw$ whose top edge is the first cusp of $e$, over a long parabola, is $dw\ \mathbb E_{\rm fix}[\lambda\dot\theta_e\,\Psi\circ\tau_e;L_e]$, with $\dot\theta_e=2v_d\big(1+\kappa G_0|D(g^*)|/x^*\big)$.

*Argument.* Fix a parabola of $e$ and seal it. The sealed evolution and $\theta_e(w)$ along it do not involve the sealed width $\Delta$, which is independent of everything else with law $\Delta_-+$ exponential. By Proposition B1 the true state equals the sealed one exactly while $\Delta>\theta_e(w)$ (for $\Delta>\Delta_s$), so $\theta_e$ is non-decreasing. Where it rises continuously through $\Delta$ the edge of $e$ out of the maximiser reaches weight $U$ and enters negative energy: a trigger with top $e$. Where it jumps over $\Delta$ (an avalanche of the sealed system, or a node entering the basin) $e$ is swept, or the top is another edge. Integrate the exponential density along the continuous part and sum over the parabolas of $e$. Not written: that $\theta_e$ is absolutely continuous between its jumps (a node enters the basin with energy strictly below $U$, so $x^*>0$ on it).

### 6.2 Theorem 5: one helper, bounded kicks

Let $\phi_1(\bar K)$ be the motion per site and unit $w$ launched by the triggers of class $\mathcal T_1(\bar K)$: kind (a), top through the first cusp of a site $e$ over a long parabola, $g^*=e_j$ for one site $j\ne e$ (one helper hop), and $K_j\le\bar K$, where $K_j=K_j^{(\{e,j\})}$ is the largest kick on $j$ in the basin with $e$ and $j$ sealed. Put $\gamma_0=\frac12\kappa(1-\kappa G_0)\Delta_-$ and

$$b_r=|W|_r+\kappa G_0\Delta_s\,J_r,\qquad|W|_r=\min\Big(\Delta_s-\Delta_-,\frac{2\bar\iota_r}{1-\kappa G_0}\Big),$$
$$J_r=\frac{2}{\gamma_0\sqrt{2G_0}}\min\Big(\frac{2\kappa\Delta_s\bar\iota_r}{\sqrt U},\ \sqrt{\kappa\big((1-\kappa G_0)\Delta_s+\bar\iota_r\big)(\Delta_s-\Delta_-)}\Big).$$

**Theorem 5.** For $U_1<U\le4U_1$, every $N$, $m$, $\bar K\ge0$, $t_0>0$,
$$\phi_1(\bar K)\ \le\ \frac{2\lambda^2\,e^{2\lambda(x_U+\bar K)}}{(1-e^{-\lambda t_0})^2}\cdot\frac{\varsigma_\kappa\,(5x_U+2\bar K+2t_0)}{\kappa+m^2}\ \sum_{r\ne0}b_r ,\qquad\varsigma_\kappa=\kappa+m^2+2c .$$
$\sum_{r\ne0}b_r$ is bounded uniformly in $m$ and $N$ and tends to 0 as $U\downarrow U_1$, uniformly in $m$ and $N$.

*Proof.* Theorem T with $C=\{j\}$, $\mathcal K=\{K_j\le\bar K\}$, $\mathcal T$ the set of $s=\Delta_j$ for which the maximiser is $e_j$.

- *The class.* The pulled-back configuration is a trigger with top $e$ and helper $j$, so by Lemma W $\mathcal T\subset W_j=\{s\le\Delta_s:0\le c_j(s)\le\bar\iota_r\}$, an interval of length at most $|W|_r$. Since $j$ hops in the basin with $e$ sealed, $s\le\theta_j:=\theta^{(\{e,j\})}_j$.
- *The region.* $q_j=\theta_j$. For $\Delta_j>\theta_j$ and $\Delta_e>\theta_e(s)\ge\theta_e^{(\{e,j\})}$ the state is at rest (Proposition B1, set version). $p_j(s)/P_0(\Delta_j\in(\theta_j,\theta_j+t_0])=\lambda e^{\lambda(\theta_j-s)}/(1-e^{-\lambda t_0})\le\lambda e^{2\lambda(x_U+\bar K)}/(1-e^{-\lambda t_0})$, by $s>2d_j$.
- *The pushes.* $\frac12\theta_e(s)-d_e=\kappa G_rs+x^*\le\kappa G_r\Delta_s+x_U\le3x_U$, so $\bar\delta_e=\varsigma_\kappa(3x_U+t_0)/m^2$; $\theta_j+t_0-s\le2(x_U+\bar K)+t_0$ and $\frac12(\theta_j+t_0)-d_j\le x_U+\bar K+\frac12t_0$, so $\bar\delta_j=\varsigma_\kappa(2x_U+2\bar K+t_0)/m^2$.
- *The rate.* $\dot\theta_e=2v_d(1+\kappa G_0s/x^*(s))$, $x^*(s)=\sqrt{2G_0(U-E_j(s))}$, $E_j(s)=\kappa s\,c_j(s)$. On $W_j$, $E_j'(s)=\kappa((1-\kappa G_0)s-d_j)\ge\gamma_0$ because $c_j\ge0$. With $[E_a,E_b]$ the range of $E_j$ on $W_j$,
$$\int_{W_j}\frac{ds}{x^*(s)}\le\frac{2}{\gamma_0\sqrt{2G_0}}\big[\sqrt{U-E_a}-\sqrt{U-E_b}\big],\qquad\sqrt{U-E_a}-\sqrt{U-E_b}\le\min\Big(\frac{2E_b}{\sqrt U},\sqrt{E_b-E_a}\Big),$$
and $E_b\le\kappa\Delta_s\bar\iota_r$, $E_b-E_a\le\kappa((1-\kappa G_0)\Delta_s+\bar\iota_r)|W_j|$. So $\int_{W_j}(1+\kappa G_0s/x^*)\,ds\le b_r$.

Then $\rho\le2\lambda^2v_d\,e^{2\lambda(x_U+\bar K)}(1-e^{-\lambda t_0})^{-2}\,b_r$, and $v_d/m^2=1/(\kappa+m^2)$. Sum over $j$. For the last sentence: $b_r\le C\min(\bar\iota_r,\xi)$ with $\xi=\Delta_s-\Delta_-+\sqrt{\Delta_s-\Delta_-}\to0$ as $U\downarrow U_1$ and $C$ independent of $m\le1$ and $N$; then the tail bound of 4.3. $\square$

- The factor $1/x^*$ in the rate is real: when the helpers' node is near the top of the band the threshold of the top site moves fast. It is integrable in the helper's width because the helper's own cost has a derivative bounded below, which is where $c_j\ge0$ is used a second time.
- This is the statement the seed note's Section 6 aimed at, for the simplest nucleus: weighted by avalanche size, a helper at distance $r$ is present with a weight of order $G_r$, at every size.

### 6.3 (H), conditionally

Split the triggers of kind (a) into simple ones, the class $\mathcal T_1(\bar K)$, and the rest: a short top; two or more helper hops; one helper hop with $K_j>\bar K$; a helper at the top site. Let $\phi_{\rm rest}(\bar K)$ be the motion launched by the rest.

> **(CB)** There are $\bar K\ge0$, $\eta_0>0$ and $\vartheta<1$ such that $\phi_{\rm rest}(\bar K)\le\vartheta\,\dfrac{\kappa}{\kappa+m^2}\,a_U$ for $U_1<U\le U_1(1+\eta_0)$ and all $m$, $N$, where $a_U=\dfrac{(1-\varepsilon)(\Delta_s+1/\lambda)}{\Delta_-+1/\lambda}$.

**Theorem 6 (proved, given (S0) and 6.1).** Assume (CB). Then there is $\eta_1\in(0,\eta_0]$ such that for $U_1<U\le U_1(1+\eta_1)$, all $N$ and all $m\le1$,
$$\liminf_{\eta\downarrow0}\frac{f(U)-f(U+\eta)}{\eta}\ \ge\ \frac{G_0(\kappa+m^2)}{x_U}\Big[(1-\vartheta)\frac{\kappa\,a_U}{\kappa+m^2}-C_1\sum_{r\ne0}b_r\Big]\ \ge\ \frac{(1-\vartheta)\,\kappa\,G_0\,a_U}{2\,x_U}>0 ,$$
$C_1$ the constant of Theorem 5. That is (H) on that window.

*Proof.* $\phi_a\ge\frac\kappa{\kappa+m^2}a_U$ (Proposition 2.2 of the step 5 note). $\phi_{\rm simple}=\phi_a-\phi_1-\phi_{\rm rest}$. Theorem 5 and (CB). Corollary 3.4 of the step 5 note gives the lower derivative at least $\frac{2\lambda G_0m^2}{x_U}\mathbb E_{\rm fix}[\mathcal S_k;L_k^0]$, and by 6.1 this is $\phi_{\rm simple}/s_1$. Choose $\eta_1$ so that $C_1\sum b_r\le\frac12(1-\vartheta)\frac{\kappa a_U}{\kappa+m^2}$ (4.3). $\square$

### 6.4 Where the route stands

- **The seed note's route fails as written at two lines.** Its item 1 uses (T1), which is false (3.1). Its item 2 uses the constant-drag envelope, whose ordering fails for exponential widths and whose repair by truncation costs $\ln L$ (5.5). **Both failures are of the method, and both are repaired**: 3.4 and Lemma R. Its item 3 is right for one helper and wrong as a count for several (4.5).
- **What is proved towards (H)** is Theorem 5: the first term of an expansion in the number of short hops of the nucleus.
- **What (CB) contains, and why I could not prove it.** Each event in the rest needs two rare local things (two short hops; a short hop and a second active site that kicks it). Theorem T applies to each of them with $B$ the set of sites involved, and reduces (CB) to static ratios $\rho$. Three points stop a proof.
 1. *Uniformity.* $\rho$ carries $e^{2\lambda K}$ with $K$ the kicks from sites outside $B$. To bound it, $B$ must contain every active site that kicks a site of $B$ appreciably: a closure. The closure is a random set, and the sum over its possible values is a cluster expansion with factors $\varepsilon e^{2\lambda x_U}$ per site and $G_r$ per link, convergent for small $\varepsilon$ on the pattern of Theorem 6.3 of `hard_questions.md` (**argued**). Its definition must also bound the number $\ell$ of short parabolas of each member, which requires redrawing several widths of one site; Lemma R as stated redraws the first only.
 2. *Composite far helpers* (4.5): the volume bound when the group's own node is below the state.
 3. *Short tops and helpers at the top site*: Lemma W and the trigger formula are written for a long top through the first cusp.
- **Method or statement?** Nothing found here speaks against (H). All three points are about fresh widths at a fixed state. None of them is a selection problem: no avalanche appears. In that sense the obstacle named at the end of the step 5 note ("the mean response to a bounded local kick, conditionally on a local event of small probability") is removed for events defined by widths ahead of the state, and what is left is the combinatorics that `hard_questions.md` 6.4 already listed as open ("nuclei with gaps"), now needed with a supremum over the surroundings instead of a mean.
- **Range.** Theorems 5 and 6 are for $U$ close to $U_1$ in the sense that $\sum_rb_r$ and $\varepsilon$ are small. On all of $(U_1,4U_1]$ Theorem 5 holds and can be empty.

## 7. Task F: (Z) by a second resampling

Automaton $\mathcal A_\epsilon$ of the step 5 note (5.3): site $j$ hops when its margin is at most $x_{U_1}$ on a short parabola and $x_{U_1}+\epsilon$ on a long one. (Z) near $U_1$ says that seeds on short parabolas launch a small share of the motion. A seed at $e$ is on a short parabola only if $d_e\in I_s=[\frac12\Delta_--x_{U_1},\frac12\Delta_s-x_{U_1})$, an interval of length $\frac12(\Delta_s-\Delta_-)$.

**7.1 Reduction to an occupation bound (derived).** Rest is a product event (Proposition 7 of `conditioning_on_rest.md`), so given the positions the first width of $e$ is fresh, restricted to an explicit set. A form of Lemma R holds for $\mathcal A_\epsilon$ by a direct argument on nodes: for a rule "hop when the margin is at most $t(\Delta)$", larger positions at a common node with the same widths ahead mean fewer stable nodes. Redrawing the first width of $e$ into $(\max(\Delta_s,2(d_e+x_{U_1}+\epsilon)),\,\cdot+t_0]$ gives: the motion launched by short seeds at $e$ is at most
$$C\,v_d\ \mathbb E\big[\mathrm{Resp}_e(\bar\delta)\,;\,d_e\in I_s\big],\qquad\bar\delta=C'/m^2 ,$$
with $C$, $C'$ depending on $\lambda$, $\Delta_s$, $x_{U_1}$, $\epsilon$, $t_0$ only, and $\mathrm{Resp}_e(\delta)$ the response of the stationary state to advancing the well at $e$ alone by $\delta$. The event is now about the position of $e$, which the past fixes; no width ahead can be redrawn to remove it. This is the seed note's occupation bound with $\mathrm{Resp}_e$ in place of $G_e$.

**7.2 A filtration in the push, not in the position (proved, given (S0)).** Advance the well at $e$ alone, continuously, by $\delta$. By the local tilt symmetry the state seen from the landscape is stationary in $\delta$: $q(w\mathbf 1+\delta e_e;a)=q(w\mathbf 1;a-\phi(\delta))+\phi(\delta)$ with $\phi=(1+\frac c{m^2}\Lambda)^{-1}\delta e_e$, and the shift preserves the law. Between avalanches $d_e$ grows at the rate $m^2G_0$, and all its other changes are jumps at avalanches. So each visit of $d_e$ to an interval $I$ lasts at most $|I|/(m^2G_0)$ in $\delta$, and a new visit needs an avalanche that moves $e$ or kicks it. With $A_e[0,\bar\delta]$ the number of such avalanches and $\mathrm{Resp}_{[a,b]}$ the displacement between pushes $a$ and $b$, stationarity gives
$$\mathbb E\big[\mathrm{Resp}_{[0,\bar\delta]}\,;d_e(0)\in I\big]=\frac1{\bar\delta}\int_0^{\bar\delta}\!\!\mathbb E\big[\mathrm{Resp}_{[\delta,\delta+\bar\delta]};d_e(\delta)\in I\big]d\delta\ \le\ \frac{|I|}{m^2G_0\,\bar\delta}\ \mathbb E\Big[\mathrm{Resp}_{[0,2\bar\delta]}\,\big(1+A_e[0,\bar\delta]\big)\Big].$$

- **This is the missing step in a different form.** The seed note counts the wells of $e$ in the stretch between the envelopes, about $L^\zeta$ of them when a large avalanche is pending. Here the count is of **avalanches** during a local push of size $C'/m^2$: the passages of $d_e$ through $I$ inside one avalanche take no time in $\delta$.
- So (Z) near $U_1$ follows from: $\mathbb E[\mathrm{Resp}_{[0,2\bar\delta]}\,A_e[0,\bar\delta]]\le C_A\,\mathbb E\,\mathrm{Resp}_{[0,2\bar\delta]}=2C_A\bar\delta$. The short-seed share is then at most $C''(1+C_A)(\Delta_s-\Delta_-)$.

**7.3 The forward half (derived).** Given the state and everything behind it, margins have hazard at most $2\lambda'$ ($\lambda'=\lambda e^{2\lambda\epsilon}$; Proposition 7), and under the local push the margin of site $i$ falls at the rate $m^2G_{ie}$. So avalanches occur with conditional intensity at most $\bar\Lambda=2\lambda'v_d$ per unit $\delta$, given the past. Pairs (earlier avalanche $a$, later avalanche $b$) weighted by the **earlier** size: $\mathbb E\sum_{a<b}S_a\le\bar\Lambda\,\bar\delta\ \mathbb E\,\mathrm{Resp}$, and $\bar\Lambda\bar\delta=2\lambda'C'/(\kappa+m^2)$. Not written: that the past of the push process is measurable with respect to the landscape behind the current state, which is the argument in the proof of Proposition 7.

**7.4 The backward half (open).** Pairs weighted by the **later** size, $\mathbb E\sum_{a<b}S_b$: the mean response to the rest of the push after an avalanche that moved $e$; equivalently, weighted by size, the number of earlier avalanches within a local push of $C'/m^2$ (foreshocks). A bounded forward hazard says nothing about it. It is a first-order, local relative of statement (B) of step 6, with the conditioning on a typical avalanche and not on a large one. I could not bound it. The scan in the position $p$ suggested in the brief meets the same object: the conditional mean of the profile's jumps ahead, given the profile behind.

## 8. Checks

Exact enumeration, small rings. They test lemmas and hunt for counterexamples. None bears on (H).

| Check | Cases | Failures |
|---|---|---|
| automaton: order, $S\le G_B$, forces in $[\theta_{\rm low},\theta_{\max})$ | 5508 avalanches | 0 |
| automaton: rectangle structure of 2.5 | 11 760 | 0 |
| (T1), explicit Examples 1 and 2 | 2 | rest lost, as computed by hand |
| (T1), driven states, hopped sites lengthened by 0.02 to 0.8 | 7632 | rest lost in 0 |
| (T1), random static configurations with a non-trivial basin, ring of 3, $c=0.5$ | 30 | rest lost in 1 |
| (T1), designed family, ring of 4, $\kappa G_0=0.365$ | 18 083 | rest lost in 105 |
| Lemma W | 533 helper sites | 0 |
| Lemma R | 9600 (5682 moving) | 0; 104 with half the push |

## 9. Errors and limits

1. **(H) is not proved.** Theorem 6 is conditional on (CB), which is open and is not a small step: it is a cluster expansion with a supremum over the surroundings, plus the cases of 6.4, points 2 and 3.
2. **(S0)** is assumed for the cusp chain: a stationary regime, and existence and finite mean of the least configuration at rest for every vector of well positions. With exponential widths the finite mean is not obvious and I did not prove it. For the automaton with bounded thresholds and jumps it is proved (Proposition A1); for Theorem E″ (unbounded thresholds) it is assumed.
3. **The trigger formula** (6.1) is derived, not proved: absolute continuity of $\theta_e$ between jumps and the treatment of ties are not written. Theorems T, 5, 6 and Corollary 5.1 depend on it. Theorem 6 also uses the identification of $\mathbb E_{\rm fix}[\mathcal S_k;L_k^0]$ with $\phi_{\rm simple}$, which is the same formula.
4. **Lemma W, Propositions B1, B3** rest on Lemmas G, M, 1.1 and the cut identity of the step 5 note and on the factorisation of `hard_questions.md` 6.1, all marked proved there and not re-derived here; they are for $U\le4U_1$. **Lemma R** rests on the projection lemma for continuous heights and on the fact that the least configuration at rest is a critical point inside a cell (if a site felt a backward force it could be moved back and stay at rest, by the projection lemma; ties at cusps ignored). The sharper constant in 5.1 is not proved: I found a point that Lemma 4.4 of the step 5 note does not address (backward validity of the compared node in the system with smaller positions). This also touches its Lemma 4.5; I did not find a counterexample to either.
5. **Theorem 5 can be empty.** Its constant contains $e^{2\lambda(x_U+\bar K)}$ and is small only near $U_1$. The class excludes kicks above $\bar K$; with $\bar K=0$ it is the class "one helper, no other active site kicking it".
6. **Section 4.5** (volume of the shell, the count $\propto N$) is derived, not proved line by line. **Section 5.5**, second point, is argued and assumes the usual scaling of avalanches.
7. **Section 7** is a derivation. 7.2 is proved given stationarity; 7.1 and 7.3 have steps not written; 7.4 is open. I did not carry out the scan in the position $p$ asked for; I replaced it by the push at one site.
8. **Enumerations are small**: rings of 2 to 7, a few seeds. A failure of Lemma W or R that needs a nucleus of four or more sites would not show. Lemma W was met mostly with one helper hop (501 of 517 triggers).
9. **Uniformity in $m$** in Theorem 6 is for $m\le1$ (any fixed bound would do); constants involve $\varsigma_\kappa/(\kappa+m^2)\le1+2c/\kappa$ and $G_0(\kappa+m^2)\in[\frac{\kappa}{\kappa+2c+1},1]$.
10. **A point I checked and did not need to correct:** the seed note's Section 7 claim that two intervals of $\Psi_w^{-1}(I)$ start at least $c\ell_{\min}/2\varsigma$ apart holds, also when the profile jumps into $I$ from below.
11. **An error of mine, found and corrected.** I first believed (T1) might hold for $\kappa G_0\le\frac12$, because the node entered by a site's own hop rises with its width there. Example 2 shows it fails: a later hop of another site carries the first site past its new centre.
12. **Read:** `seed_conditional_bounds.md` in full; `step5_weak_form_attempt.md` in full; `hard_questions.md` Section 6; `conditioning_on_rest.md` Sections 0 to 5.5; `cusp_chain_proofs.md` in full; `step6_lower_bound.md` Section 1; the scripts `code/seed/envelope_check.py` and `work/lemma5/cusp_exact.py`, `drive.py` (read, not modified; my `chain.py` follows the search of `cusp_exact.py`). No literature was consulted.

## 10. Files

All in `/home/claude/work/lemma5b/`; each runs with `python3 -I`.

- `chain.py`: exact minimax search on hop vectors for the cusp chain, with pushes of the well at single sites.
- `automaton_check.py` (output `automaton_check.out`): Section 2.6.
- `t1_counter.py`, `t1_static.py`, `t1_design.py` (outputs `.out`): Section 3.1.
- `window_check.py` (output `window_check.out`): Lemma W.
- `lemmaR_check.py` (output `lemmaR_check.out`): Lemma R.
- `/home/claude/out/step5_helpers_attempt.md`: this note.

Nothing in the archive, the uploads or the existing notes was changed.
