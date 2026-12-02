# Six hard questions on the open statement: a height-tail theorem, no local walls, no positive association

28 November 2026. Written by a subagent of Claude. Nobody has checked this note.

Follows `the_gap.md`, the companion note *The block step* (note 38 of the master file; "companion note" below), `friction_identity_tested.md` and `new_proposals.md` Section 4. Each statement is marked **exact**, **proved**, **derived**, **numerical**, **argued** or **open**. "Proved" means that the proof is written out here. "Exact" is used for identities and for results of exhaustive enumeration.

## 0. Summary

| Question | Outcome | Status |
|---|---|---|
| Q1. The projection lemma | Correct on the grid, ties included, and so are consequences (i) to (iii). No hole found. Five further consequences, among them: a configuration with $B_q$ lies behind the state; the nucleus lies below the avalanche site by site; the lemma holds for mixed rules. Two precisions: the law of the state itself (its gaps) is not fresh, and the trigger law is a surface measure in the pass height, weighted by $S^\ddagger$. Continuous heights: the identities of events hold; the conditional law exists only as a limit, except when the landscape is discrete data (cusp chain), where it is exact. | proved on the grid; trigger law derived; continuum limit for $N>1$ open |
| Q2. Problem A | **Proved, mildest form, on a fixed grid, for a gap vector bounded below, at any coupling:** under $P_0(\cdot\mid\text{rest})$ the height reached by the basin at one site has a geometric tail, with constants that do not depend on $N$ or $m$ (Theorem 2.3). The prefactor of Corollary 3 is controlled by sealing a cone of sites. The constants are astronomically bad at the archive's parameters. Left: the law of the gaps of the stationary state; the limit of a fine grid; the threshold $\Theta$ for a block. | proved as stated; remainder open |
| Q3. Positive association | **No.** One site with two cells is enough: two increasing events with covariance $-1/9$. The landscapes at rest are not closed under the cell-wise minimum. Only one-sided comparisons with the free law survive. | exact (enumeration) |
| Q4. Walls | **No local increasing event can give (d):** a block as strong as one likes is crossed by a nucleus when a neighbour's landscape is tuned (explicit, computed). Replacement: *cone walls*, local and increasing, present with positive density, and unbroken except with a probability that is geometric in their radius. No unbroken wall in a stretch of $L$ sites has probability below any power of $L$ (Theorem 4.5; same hypotheses as Q2). An exponential rate is not obtained, and Q3 says why Harris cannot give it. Also a deterministic maximum principle for the front of the basin: a high basin is wide. | examples exact; theorem proved; exponential rate open |
| Q5. From fixed $w$ to the physics | A fixed-$w$ bound is not enough by itself. The passage to triggers is one formula; in the friction $S^\ddagger$ cancels. Conditioning on $S$: an exact decomposition of the avalanche into unit kicks reduces it to two scaling inputs. The weakest sufficient statement is (H) on a window of $\Gamma$; it is restated as a share statement in a mixed rule whose compact nuclei are compact by construction. | derived and argued |
| Q6. Cusp chain, memoryless spacings | $U<U_1$: given the centres, the margins are $\max(x_U,z_i)$ plus independent exponentials of rate $2\lambda$; density at threshold $2\lambda p_z$; mean avalanche $\kappa/(2\lambda m^2p_z)$. $U>U_1$: every hop inside the band crosses a parabola narrower than $\Delta_s=\Delta_-\sqrt{U/U_1}$ (deterministic). **Theorem 6.3:** the numbers of hops per site in the basin have joint tails bounded by a product of geometric tails of ratio $\varepsilon(U)$, uniformly in $N$, $m$ and the state, for $U_1<U\le U_*$. The total number of hops of a nucleus with gaps is not bounded. | proved; checked numerically |

The three results I would keep: the sealing argument behind Theorem 2.3, the pair "no local wall / cone walls" of Section 4, and Lemma 6.2 with Theorem 6.3 for the cusp chain, where the difficulty of Q2 (the unknown gaps) does not arise.

## 0.1 Setting and notation

**Grid units.** Heights are integers (multiples of the grid step $dl$). The state is $q$. A configuration ahead of it is $q+\delta$ with $\delta_i\in\{0,1,2,\dots\}$. Its energy relative to the state is

$$\Delta E[\delta]=\sum_i\sum_{k<\delta_i}X_i(k)+\frac{c_E}2\sum_i(\delta_{i+1}-\delta_i)^2,\qquad c_E=c\,dl^2 .$$

- $X_i(k)=dl\,\big[g_i+m^2dl\,(k+\tfrac12)-F_i(q_i+k)\big]$ is the **cell energy**: the cost of moving site $i$ from $k$ to $k+1$ with all elastic terms removed. $F_i(\cdot)$ is the cell force of the model.
- $g_i=c\,dl\,(2q_i-q_{i-1}-q_{i+1})+m^2(dl\,q_i-w)$ is the **gap** of site $i$: minus the elastic and well force on it at the state. It is the linear term of `the_gap.md`, Section 5.
- **Step cost.** Moving site $i$ from $k$ to $k+1$ when its neighbours stand at $a$ and $b$ changes the energy by $X_i(k)+c_E\,(2k+1-a-b)$.
- **Paths** are sequences of configurations, consecutive ones differing by one step at one site. The **basin** $\mathcal B$ is the set of configurations reachable from $0$ by a path on which $\Delta E\le\Gamma$. **Rest**: $\Delta E\ge0$ on $\mathcal B$. This is the definition of the brief.
- **Front.** $\rho_i=\max\{\delta_i:\delta\in\mathcal B\}$ is the height reached by the basin at site $i$.
- **Fresh law $P_0$** (random field): the $X_i(k)$ are independent Gaussians with standard deviation $s_E=s\,dl$ and means $\mu_i(k)=dl\,[g_i+m^2dl(k+\frac12)]$. The gap vector is a parameter of $P_0$.
- $\Phi$ is the standard normal distribution function and $\bar\Phi=1-\Phi$.
- **Capped system.** Caps $\mathrm{cap}_i\in\{0,1,2,\dots\}\cup\{\infty\}$ restrict the configurations to $\delta_i\le\mathrm{cap}_i$. Basin, rest and front inside the caps are written $\mathcal B^S$, $R^S$, $\rho^S_i$. A cap is a restriction of the domain, as in the variants of Lemma 2 of the companion note.

## 1. Q1: the projection lemma

### 1.1 The lemma

**Lemma 1.1 (projection; proved).** Let $E$ be submodular, $r$ at rest and $x\le r$. If $x$ has an escape, it has one inside the box $[x,r]$, and its energies are, step by step, at most those of the original escape.

The sketch of the brief is a complete proof. I checked each step and add three remarks.

- **$a_t=p_t\wedge r$ and $b_t=p_t\vee r$ are paths with repeats.** When $p$ moves site $i$ from $k$ to $k\pm1$, exactly one of $a$, $b$ moves (which one depends on whether the step is below or above $r_i$), and it moves by one step at site $i$. Repeats are harmless.
- **Ties.** With the conventions of the brief (band closed, $E(p_t)\le E(x)+\Gamma$; end strict, $E(p_n)<E(x)$) the two cases at $\tau$ use only strict inequalities in the right places: $E(b_\tau)>E(r)+\Gamma$ gives $E(a_\tau)<E(p_\tau)-\Gamma\le E(x)$. With an open band the proof also works. $\tau\ge1$ because $b_0=r$. No tie breaks it. I used landscapes with two-valued cells, where ties are frequent, in Section 3, and the lattice property held in all of them.
- **Continuous heights.** For continuous paths and continuous submodular $E$ the same proof works with $\tau=\inf\{t:E(b_t)\notin[E(r),E(r)+\Gamma]\}$. By continuity $E(b_\tau)$ equals $E(r)$ or $E(r)+\Gamma$, and one takes a time just after $\tau$ at which $E(b)$ is outside the band and still within $\Gamma$ of the other edge.

### 1.2 The three consequences (proved)

- **(i) Lattice.** If $r,r'$ are at rest and $x=r\wedge r'$ had an escape, the lemma with $r$ gives one inside $[x,r]$, and the lemma with $r'$ applied to that one gives one inside $[x,r]\cap[x,r']=\{x\}$. An escape cannot be constant.
- **(ii) Earlier $w$.** For $p\ge u$, $E_{w'}(p)-E_{w'}(u)=E_w(p)-E_w(u)+m^2(w-w')\sum_i(p_i-u_i)$. So for $w'<w$ an escape at $w'$ is an escape at $w$. Hence the sets $\mathcal R_w$ of configurations at rest decrease with $w$, and by induction over the jumps the state is $R_w(x_0)=\min\{r\in\mathcal R_w:r\ge x_0\}$.
- **(iii) Factorisation.** $\{R_w(x_0)=q\}=A_q\cap B_q$. ($\subset$) every $q'\in[x_0,q]$, $q'\ne q$, is not at rest, so by the lemma it has an escape inside $[q',q]$. ($\supset$) $R_w(x_0)\le q$ lies in $[x_0,q]$ and is at rest, so by $B_q$ it equals $q$. $A_q$ uses cells at heights $\ge q_i$, $B_q$ cells below.

### 1.3 Further consequences (proved; all are two-line uses of the lemma)

- **(iv) $B_q$ alone puts $q$ behind the state.** If $B_q$ holds then $q\le R_w(x_0)$. *Proof.* Let $q^*=R_w(x_0)$ and $x=q\wedge q^*\ge x_0$. If $x\ne q$, then by $B_q$ it has an escape inside $[x,q]$; its projection on $[x,q^*]$ lies in $[x,q\wedge q^*]=\{x\}$. $\square$ (Trivially, $A_q$ and $q\ge x_0$ give $q\ge q^*$.)
- **(v) Basins split through a configuration at rest.** Let $u\le r$, both at rest at the same $w$, and let $p$ be any path from $u$ inside the basin of $u$. Then $p\wedge r$ stays in the basin of $u$, $p\vee r$ stays in the basin of $r$, and $[E(p_t\wedge r)-E(u)]+[E(p_t\vee r)-E(r)]\le E(p_t)-E(u)$. *Proof.* If $p\vee r$ left the band of $r$ from below, $r$ would have an escape; from above, the proof of the lemma makes $p\wedge r$ an escape of $u$. $\square$
- **(vi) The front moves forward.** The absolute front $q_i(w)+\rho_i(w)$ is non-decreasing in $w$. *Proof.* A later state is at rest now, by (ii); apply (v) with $r$ the later state, and use that the basin of a fixed configuration grows with $w$. $\square$
- **(vii) The nucleus lies below the avalanche, site by site.** At any $w$ at which the state $u$ has stopped being at rest, with $u'$ the new state, a lowest escape lies inside $[u,u']$. When the lowest pass is unique, $\sigma_i\le u'_i-u_i$ at every site, so $S^\ddagger\le S$. *Proof.* The lemma with $x=u$, $r=u'$; the projected path has no higher energies. $\square$
- **(viii) Mixed rules.** Let the admissible escapes be the paths of finitely many classes $\mathcal C_n$, each with its own band $\Gamma_n$, and let each class be closed under $p\mapsto p\wedge r$, $p\mapsto p\vee r$ and truncation. Then the lemma, (i), (ii) and (iii) hold for that rule. Examples of such classes: all paths; paths that move one site only; paths that move sites inside one window of $L_0$ consecutive sites. A rule with more admissible escapes has fewer configurations at rest, so its state is ahead and its force is lower. This puts the one-sided bound of `friction_identity_tested.md` Section 5 on a proved footing on the grid, and it is used in Section 5 below.

### 1.4 One precision on "the history enters in no other way"

That sentence is true for the landscape ahead **given $q$**. It is not true of $q$. The factorisation gives $P(\text{state}=q)=P(B_q)\,P_0(A_q)$, so the law of the gaps $g(q)$ carries the history through $P(B_q)$. The stationary law of the landscape ahead is a mixture over $q$ of $P_0^{g(q)}(\cdot\mid A_q)$, and the mixing law is not known. This is exactly where Theorem 2.3 stops.

### 1.5 Continuous heights

- **The identities hold.** Lemma 1.1 and (i) to (viii) hold as statements about events (**proved**, Section 1.1).
- **The conditional law does not exist by restriction.** For Brownian forces $P(A_q)=0$ for every fixed $q$: rest requires force balance, and after force balance the energy ahead is an integrated Brownian path, which takes both signs at once. So (iii) cannot be read as "condition on $A_q$".
- **A naive $\varepsilon$-version fails.** If rest is relaxed to "no escape ending below $E-\varepsilon$", the projected path $a$ only satisfies $E(a_t)\le E(p_t)+\varepsilon$, so band and depth are not preserved and the lemma does not close. (**Exact**; it is the same computation.)
- **The right statement (argued).** The law ahead of the state is the limit, as the grid step goes to zero, of the grid law $P_0(\cdot\mid A_q)$ with the force levels at $q$ given; equivalently an entrance law of a process conditioned on an event of probability zero. For $N=1$ it is the pair (force, energy) started at $(0,0)$ and conditioned to leave $[0,\Gamma]$ at the top; a path of this kind is constructed in the literature on integrated Brownian motion conditioned to stay positive (Groeneboom, Jongbloed and Wellner; from memory, not checked). For $N>1$ the existence of the limit is **open**, and I know of no shortcut.
- **Where it is exact with continuous heights.** When the landscape is a discrete set of independent data, the state is one of countably many candidates and (iii) is a statement about events of positive probability. The cusp chain is such a case (Section 6.1).

### 1.6 The law of the landscape ahead at a trigger (derived)

Fix the state $q$ at well position $w$. Let $H_w$ be the height of the lowest pass that leads from $q$ to lower ground (infinite if there is none). Rest at $w$ is $H_w>\Gamma$. On the grid $H_w$ is piecewise linear in the cells. As $w$ grows it comes down continuously, with $\partial H_w/\partial w=-m^2S^\ddagger$, $S^\ddagger$ the volume of the saddle, except for downward jumps when a configuration already inside the band comes down to zero (kind (b)). A trigger of kind (a) occurs in $(w,w+dw]$ exactly when $\Gamma<H_w\le\Gamma+m^2S^\ddagger dw$. Hence, for the stationary fixed-$w$ law $\mathbb E_{\rm fix}$ of (state, landscape ahead) and any bounded $\Psi$:

$$\text{rate of kind-(a) triggers weighted by }\Psi\ =\ m^2\,\mathbb E_{\rm fix}\big[\Psi\,S^\ddagger\,\delta_\Gamma(H)\big],\qquad \mathbb E_{\rm fix}[\,\cdot\;\delta_\Gamma(H)]:=\lim_{\eta\downarrow0}\tfrac1\eta\,\mathbb E_{\rm fix}[\,\cdot\,;\Gamma<H\le\Gamma+\eta].$$

So the expectation of the brief is right: **the trigger law is the fixed-$w$ law on the surface $H=\Gamma$, weighted by $S^\ddagger$.** Two precisions.

1. "Restricted to $H=\Gamma$" must mean the surface measure taken with thin shells **in the pass height $H$**. Shells in $w$ already contain the weight. For Gaussian cells the limit exists because $H$ has a density given the other cells.
2. The state is reweighted too. Among states, the trigger law favours those with a large hazard $m^2\,\mathbb E_0[S^\ddagger\delta_\Gamma(H)]/P_0(A_q)$.

For kind (b) the same formula holds with the volume of the configuration that comes down to zero in place of $S^\ddagger$, and the surface $\{\min_{\mathcal B}\Delta E=0\}$. Equivalently, without shells: given the state $q$, the landscape ahead at the instant of its next trigger at $w$ has the fresh law conditioned on the value of $w^*(\omega)=\sup\{w':q\text{ at rest at }w'\}$.

**A consequence used in Section 5 (derived).** With $\Psi=S/S^\ddagger$ the weight cancels: the friction sum is $\varphi_m=\frac{m^2}N\,\mathbb E_{\rm fix}[S\,\delta_\Gamma(H)]$, the density at $\Gamma$ of the lowest pass height, weighted by the avalanche that follows. No activation volume appears. (It equals $-\partial f/\partial\Gamma$ where the force has no jumps in $\Gamma$, as in `proposals_worked.md` 2.1.)

### 1.7 Checks

`q1_cor.py`, ring of 3, heights 0 to 4, Gaussian cells, 12 landscapes, 40 well positions each, everything by exhaustive search:

| Check | Cases | Failures |
|---|---|---|
| the meet of all configurations at rest is at rest | every well position | 0 |
| (iv): configurations with $B_q$ lie behind the state | 273 | 0 |
| (iii), as a by-product (the coordinator's own test is the real one) | 7500 | 0 |
| (v): triples (state $u$, $r$ at rest ahead, $\delta$ in the basin of $u$) | 36048 | 0 |
| (vii): lowest saddle below the next state | 18 state changes | 0 |

## 2. Q2: Problem A

### 2.1 An exact form of "the chain needs $\Theta$ tight" (proved)

Fix a site $i$ and slabs of height $h$ (in cells). Let $D_k=\{\text{rest}\}\cap\{\rho_i\ge kh\}$, let $\xi_k$ be the standardised sum of the cells of site $i$ in slab $k$ (heights $kh$ to $(k+1)h$), $X^\perp$ everything else, $\Theta_k=\inf\{\xi_k:\text{rest}\}$ given $X^\perp$, and $W=\Gamma/(s_E\sqrt h)$. Then

$$P_0(D_{k+1})\ \le\ \mathbb E_0\big[\rho_W(\Theta_k)\,;\,D_k\big],\qquad\rho_W(\Theta)=1-\bar\Phi(\Theta+W)/\bar\Phi(\Theta).$$

*Proof.* Given $X^\perp$, rest is $\{\xi_k\ge\Theta_k\}$. Whether the basin reaches $kh$ does not depend on $\xi_k$ (a path reaches $kh$ before it uses slab $k$). So $P_0(D_k\mid X^\perp)=\mathbf 1\{\text{reaches }kh\}\,\bar\Phi(\Theta_k)$. By the window lemma (Lemma 2 of the companion note, on the grid, with $G(\delta)$ the fraction of slab cells below $\delta_i$) rest and reaching $(k+1)h$ force $\xi_k\le\Theta_k+W$. $\square$

- Unlike Corollary 3 this conditions on **full** rest, so there is no prefactor. The price is $\Theta_k$: the tail is geometric as soon as $\mathbb E[\rho_W(\Theta_k)\mid D_k]\le p<1$.
- $\Theta_k$ is large exactly when rest holds only because slab $k$ is high, that is when something beyond slab $k$ would give an escape. What keeps it bounded is that the site can be stopped at the slab at bounded cost, **unless its neighbours pull it through**. That is the same obstruction as in Q4. Theorem 2.3 gets the tail without going through $\Theta$.

### 2.2 Two lemmas

**Lemma 2.1 (sealing; proved).** Let $S'$ be obtained from a capped system $S$ by lowering the caps of a set $J$ of sites to $\mathrm{cap}'_j<\mathrm{cap}_j$. Let $M_j^\pm=\max\{\delta_{j\pm1}:\delta\in\mathcal B^{S'}\}$. Suppose $R^{S'}$ holds and, for every $j\in J$,

$$X_j(\mathrm{cap}'_j)+c_E\,\big(2\,\mathrm{cap}'_j+1-M_j^--M_j^+\big)\ >\ \Gamma.\tag{2.1}$$

Then $R^S$ holds and $\mathcal B^S=\mathcal B^{S'}$.

*Proof.* Take a path from $0$ in the domain of $S$ with $\Delta E\le\Gamma$. Suppose it leaves the domain of $S'$, for the first time at step $t$, by moving a site $j\in J$ from $\mathrm{cap}'_j$ to $\mathrm{cap}'_j+1$. The configuration $p_{t-1}$ lies in $\mathcal B^{S'}$, so $\Delta E[p_{t-1}]\ge0$ by $R^{S'}$, and its neighbours of $j$ stand at most at $M_j^\pm$. The step cost is at least the left side of (2.1), so $\Delta E[p_t]>\Gamma$. Contradiction. So the path stays in the domain of $S'$, hence in $\mathcal B^{S'}$, where $\Delta E\ge0$. $\square$

The cell $X_j(\mathrm{cap}'_j)$ is not used by any configuration of $S'$. Under $P_0$ it is therefore independent of $R^{S'}$ and of $M^\pm$.

**Lemma 2.2 (chain; Corollary 3 of the companion note, on the grid, inside caps; proved there).** If $\mathrm{cap}_i\ge kh$, then with $S_i$ the system $S$ with the cap of $i$ lowered to $h$,

$$P_0\big(R^S\cap\{\rho^S_i\ge kh\}\big)\ \le\ p_1^{\,k-1}\,P_0\big(R^{S_i}\big),\qquad p_1=2\Phi(W_1/2)-1,\quad W_1=\frac{\Gamma}{s_E\sqrt h}.$$

*Why it carries over.* The slab coordinate is the standardised sum of the $h$ cells of the slab; raising it by $t$ raises every configuration above the slab by $t\,s_E\sqrt h$ and those inside by a fraction of it; the three facts (a), (b), (c) of the proof of Corollary 3 hold in any fixed domain. The event $A_1$ there is contained in $R^{S_i}$.

### 2.3 The theorem

Let $\alpha=(\Gamma-c_E+G_E)/s_E$ and $\beta=c_E/s_E$, where $-G_E$ is a lower bound for all cell means: $\mu_i(k)\ge-G_E$, that is $g_i\ge-G_E/dl$ for every site.

**Theorem 2.3 (height tail under rest; proved).** Random field on a grid. Fix the slab height $h\ge1$ and let integers $A\ge1$, $r\ge0$ satisfy

$$8\,p_1^{\,A(r+1)}\ \le\ \pi:=\bar\Phi\big(\alpha+2\beta Ah\big)\,\bar\Phi(\alpha)^{2r}.\tag{2.2}$$

Then for every ring size $N$, every $m\ge0$, every gap vector with cell means at least $-G_E$, every choice of caps, every site $i$ and every $k\ge1$,

$$P_0\big(\rho_i\ge kh\ \big|\ \text{rest}\big)\ \le\ \frac2\pi\;p_1^{\,k-1}.$$

Such $A$ and $r$ exist for every value of the parameters: take $A>2\ln\bar\Phi(\alpha)/\ln p_1$ and then $r$ large. So the statement holds **at any coupling**, with constants that depend on $\Gamma$, $s_E$, $c_E$, $G_E$ and $h$ only.

*Proof.* Fix $N$, $m$, the gaps. Order the cap vectors by (number of infinite caps, sum of the finite caps), lexicographically; this order is well founded. Let $k_0=1+A(r+1)$ and let $\mathcal P(S)$ be the statement "$P_0(\rho^S_o\ge k_0h\mid R^S)\le\frac14$ for every site $o$". I show that $\mathcal P(S')$ for all $S'$ below $S$ implies the bound of the theorem for $S$, and with it $\mathcal P(S)$.

Fix $S$ and a site $i$. If $\mathrm{cap}_i<kh$ there is nothing to prove, and for $k=1$ the bound exceeds one. Otherwise ($k\ge2$, so $\mathrm{cap}_i>h$) let $a=Ah$ and define the cone $\mathrm{cone}_l=h+a\,|l|$ for $|l|\le r$ ($|l|$ the distance on the ring). Let $S'$ have the caps $\min(\mathrm{cap}_{i+l},\mathrm{cone}_l)$ for $|l|\le r$ and the caps of $S$ elsewhere. $S'$ is below $S$ in the order, because the cap of $i$ has gone down to $h$.

*Step 1.* The domain of $S'$ is inside that of $S_i$, so $R^{S_i}\subset R^{S'}$, and Lemma 2.2 gives $P_0(R^S\cap\{\rho^S_i\ge kh\})\le p_1^{k-1}P_0(R^{S'})$.

*Step 2.* Let $J$ be the set of sites whose cap was lowered. For $j=i+l\in J$ the new cap is $\mathrm{cone}_l$, and in $\mathcal B^{S'}$ a neighbour inside the cone stands at most at its cone value. So the bracket in (2.1) is at least $1+2\,\mathrm{cone}_l-\mathrm{cone}_{l-1}-\mathrm{cone}_{l+1}$, which is $1$ for $0<|l|<r$ (the cone is linear) and $1-2a$ at the apex $l=0$. At an edge $|l|=r$ it is at least $1+h+a(r+1)-M_{\rm out}$, with $M_{\rm out}$ the front in $S'$ of the site just outside the cone; this is at least $1$ on the event $\mathcal M=\{$both outer fronts are at most $h+a(r+1)\}$. (For $r=0$ the apex is its own edge and the bracket is at least $1-2a$ on $\mathcal M$. If the cone covers the whole ring there are no outer sites and $\mathcal M$ always holds.) So on $\mathcal M$ condition (2.1) holds as soon as $X_j(\mathrm{cone}_l)>\Gamma-c_E$ for $l\ne0$ and $X_i(h)>\Gamma-c_E+2c_Ea$. These cells are independent of each other and of $(R^{S'},\mathcal M)$, and each event has probability at least $\bar\Phi(\alpha)$, respectively $\bar\Phi(\alpha+2\beta a)$. By Lemma 2.1,

$$P_0(R^S)\ \ge\ \pi\;P_0\big(R^{S'}\cap\mathcal M\big).$$

*Step 3.* The complement of $\mathcal M$ requires an outer site $o$ with $\rho^{S'}_o\ge h+a(r+1)+1\ge k_0h$. By $\mathcal P(S')$, $P_0(\mathcal M^c\mid R^{S'})\le\frac12$.

Together: $P_0(\rho^S_i\ge kh\mid R^S)\le p_1^{k-1}P_0(R^{S'})/[\pi\cdot\frac12P_0(R^{S'})]=\frac2\pi p_1^{k-1}$. At $k=k_0$ this is $\frac2\pi p_1^{A(r+1)}\le\frac14$ by (2.2), which is $\mathcal P(S)$. $\square$

**What makes it close.** A single site capped against neighbours of unknown reach $M$ costs $\bar\Phi(\alpha+\beta M)$, Gaussian in $M$, while the tail of $M$ is only geometric: that induction closes at weak coupling only. A cone moves the unknown reach to its edge and raises the level it must exceed by $a$ per site, at a cost of $\bar\Phi(\alpha)^2$ per site of radius, because the elastic drag on a cap profile is its discrete Laplacian, which vanishes on a cone. Choosing the slope so that $p_1^{A}<\bar\Phi(\alpha)^2$, the gain beats the cost.

### 2.4 Remarks

- **Constants (exact arithmetic, `q2_const.py`).** With cells of unit spread, $\Gamma=0.5$, $c_E=0.05$: $A=3$, $r=0$, bound $8.8\times0.197^{k-1}$. With the archive's random-field ring ($s=1.58$, $dl=0.2$, $c=0.2$, so $s_E=0.316$, $c_E=0.008$, $\Gamma=1$, zero gaps): the best choice found is $h=3$, $A=37$, $r=12$, and $2/\pi=10^{92}$; the bound is below one only above 1400 cells. At $c=1.6$: $10^{2673}$. **The theorem is qualitative.** It says the tail is geometric uniformly in $N$ and $m$; it says nothing useful about the scale.
- **Site-dependent gaps (derived: the same induction, not written out line by line).** Let $\kappa_j=-\ln\bar\Phi(\alpha_j)$ and $\kappa^{\rm ap}_j=-\ln\bar\Phi(\alpha_j+2\beta Ah)$ with $\alpha_j=(\Gamma-c_E-\inf_k\mu_j(k))/s_E$, and let each site have its own radius $r_j$. If for every $i$ and both outer sites $o=i\pm(r_i+1)$: $\ln8+\kappa^{\rm ap}_o+\sum_{0<|l|\le r_o}\kappa_{o+l}\le A\,|\ln p_1|\,(r_i+1)$, then $P_0(\rho_i\ge kh\mid\text{rest})\le2\exp\big(\kappa^{\rm ap}_i+\sum_{0<|l|\le r_i}\kappa_{i+l}\big)\,p_1^{k-1}$. So the constant at $i$ is local in the gaps, provided a consistent choice of radii exists.
- **Brownian forces on a grid (derived).** The block cells are no longer independent of the domain of $S'$. But $R^{S'}$, $\mathcal M$ and the block events are all increasing in the increments of $X$, so Harris' inequality replaces independence in Step 2. The spread of $X_j$ at the cap is $dl\sqrt{2\sigma\,dl\,(\mathrm{cap}+1)}$, and the "gap" is the force level just behind the state.
- **$\Theta$ for one site and a slab of one cell is tight (proved, same hypotheses).** On rest in the domain $\delta_i\le k$, the seal shows $\Theta_k\le\alpha+\beta\,(M_k-2k)_+$ in standard units, with $M_k$ the sum of the neighbours' fronts, and $M_k$ has a geometric tail by the theorem.
- **Not covered.** A block of $L_\Gamma$ sites and a slab of height $u_\Gamma$: Problem B is untouched, and the scale of the theorem is the one-site scale.

### 2.5 What is left, and why it resists

**(G) The gaps of the stationary state (open).** The theorem is for a fixed gap vector. In the stationary state the gaps are random, with the unknown law of Section 1.4. Needed: that the condition of the second remark holds with constants that are tight in $N$ and $m$. A site with a very negative gap is one that lags behind its neighbours and is held by a strong cell; it is rare, but I have no proof.

- Why gaps and not slopes: the elastic energy sees the state only through its discrete Laplacian (tilt symmetry). A version of the theorem relative to a cone drawn over the state itself, which I tried first, would need bounded slopes, and slopes are not bounded as $m\to0$ when the roughness exponent exceeds one.
- Bounded cell forces do not rescue it. With $|F|\le F_{\max}$, rest implies $g_i\ge-F_{\max}-c\,dl-\frac12m^2dl$ at every site (a single step must not be downhill), so the gaps are bounded below. But a one-cell seal at a site needs a cell force above $\Gamma/dl$ minus its gap, and at a site with the worst gap that exceeds $F_{\max}$: the seal has probability zero. With bounded forces the seal has to use the elastic term (a cap higher than the neighbours' reach), which brings the reach back.

**(F) The fine grid (open).** A one-cell seal needs a cell energy above $\Gamma$, so $\alpha\approx\Gamma/s_E$ diverges as $dl\to0$. A seal spread over $n$ cells works deterministically (the same first-exit argument, applied to the projection of the path on the capped domain; **derived**, not written out), but its probability under $P_0$ still vanishes with $dl$: the energy above a cap starts from zero and must stay positive. This is the grid form of "rest has probability zero". A proof uniform in the grid must seal where the energy is already positive, which I did not find.

**Why it resists in general.** Every route I tried (the chain of 2.1, the prefactor of Corollary 3, Cameron–Martin shifts near a site) meets the same object: the pull $c\,(\delta_{i-1}+\delta_{i+1})$ of neighbours that are far ahead inside the basin. Nothing deterministic bounds it (Section 4.3). On a grid, the cone converts it into a statement about a deeper tail. The linear terms of the grid are what make a seal cost a fixed probability; in the continuum they are zero and the cost is not bounded below.

### 2.6 Checks (`q2_seal.py`)

| Check | Setting | Result |
|---|---|---|
| Lemma 2.1 | rings of 3, 5, 6, 9; box of height 8; cone $h=1$, $a=2$, $r=1$ | premises held 6027 times with the true fronts and 211 with the fixed thresholds; rest failed 0 times |
| Lemma 2.2 | same | $P_0(A_2)/P_0(A_1)$, $P_0(A_3)/P_0(A_2)$: 0.192, 0.191 against $p_1=0.197$ ($\Gamma=0.5$, $c_E=0.05$); 0.235, 0.149 against 0.383 ($\Gamma=1$, $c_E=0.3$) |
| Theorem 2.3 where it is not vacuous | ring of 5, $\Gamma=0.5$, $c_E=0.05$, zero mean, $2\times10^5$ landscapes, 3263 at rest | $P(\rho\ge k\mid\text{rest})$ = 0.051, 0.011, 0.0028, 0.0003 for $k=2..5$; bound 1.7, 0.34, 0.068, 0.013 |
| No growth with $N$ (**numerical**) | $\Gamma=1$, $c_E=0.3$, mean 0.3; rings of 3, 6, 9 | $P(\rho\ge2\mid\text{rest})$ = 0.117, 0.127, 0.126; $P(\rho\ge3)$ = 0.018, 0.019, 0.026 (1985 to 9283 samples) |

These test the lemmas and the arithmetic. The last row is weak evidence for the statement itself.

## 3. Q3: $P_0(\cdot\mid\text{rest})$ is not positively associated

**Example 1 (exact; one site, two cells).** Frozen neighbours, elastic energy $2\delta^2$, $\Gamma=5$. First cell $0$ or $10$, second cell $-20$ or $20$, each with probability $\frac12$, independently. Then $\Delta E[1]=X(0)+2$ and $\Delta E[2]=X(0)+X(1)+8$.

- First low, second low: $\Delta E[1]=2\le\Gamma$, $\Delta E[2]=-12$. Not at rest.
- First high: $\Delta E[1]=12>\Gamma$. Blocked; at rest whatever the second cell is.
- First low, second high: $\Delta E[2]=28$. At rest.

So rest $=\{$first cell high$\}\cup\{$second cell high$\}$. Under the uniform law on the three landscapes at rest, $P(\text{both high})=\frac13<\frac23\cdot\frac23$. **Covariance $-\frac19$.**

**Example 2 (exact; two sites, one cell each).** One bond, frozen outer neighbours, $c_E=4$, $\Gamma=5$, cells $-3$ or $20$. $\Delta E[1,0]=X_1+4$ and $\Delta E[1,1]=X_1+X_2+4$. Both low: $1$, then $-2$: an escape with a two-site nucleus. One high: none. Rest $=\{$not both low$\}$, covariance of the two single-site events $-\frac19$.

**The mechanism.** An escape is a conjunction: every cell on its path must be low enough. Rest is "every escape is spoiled by at least one high cell", an intersection of unions of increasing events. Such a set is increasing but not closed under the cell-wise minimum (Example 1: (high, low) and (low, high) are at rest, (low, low) is not). A high cell does two different jobs, keeping energies non-negative and blocking, and either suffices.

**How common (exact, `q3_assoc.py`).**

| System | Parameter sets with a non-trivial rest set | With two negatively correlated increasing events |
|---|---|---|
| ring of 3, two cells per site (64 landscapes), single-cell events only | 152 | 88; in 75 the two cells are on different sites |
| 2 sites, two cells each, **all** 168 increasing events | 49 | 17, and in all 17 a pair of single-cell events already shows it |

**What this leaves.**

- **Available:** Harris for the free law with rest as one increasing event. For increasing $I$, $P(I\mid\text{rest})\ge P_0(I)$; for decreasing $D$, $P(D\mid\text{rest})\le P_0(D)$; and the same for intersections of decreasing events, so the absence of **local** increasing events from many disjoint places is exponentially unlikely given rest.
- **Not available:** any product bound inside the conditioned law, $P(I_1\cap I_2\mid\text{rest})\ge P(I_1\mid\text{rest})P(I_2\mid\text{rest})$, and with it the FKG lattice condition, Holley comparisons between two conditioned laws, and monotonicity of $P_0^g(\cdot\mid\text{rest})$ in the gaps.
- **Exactly independent:** rest in two sets of sites that no bond joins (Lemma 4.1).
- **Consequence for Q4.** Conditioning on the absence of walls elsewhere is conditioning on a decreasing event, and it lowers the chance of a wall here. Section 4.5 runs into exactly this.

## 4. Q4: walls

### 4.1 Splitting across unmoved sites (proved)

**Lemma 4.1.** Let $J$ be a set of sites and consider paths that never move a site of $J$. Removing $J$ cuts the ring into arcs $\Lambda_1,\dots,\Lambda_n$. Then (1) $\Delta E[\delta]=\sum_a\Delta E[\delta|_{\Lambda_a}]$; (2) rest restricted to such paths is the intersection of the rests of the arcs, which are independent under $P_0$; (3) if such a path is an escape with pass height $H$, then for some arc its restriction, stopped at a suitable time, is an escape of that arc with pass height at most $H$.

*Proof.* (1) is Lemma 1 of the companion note. For (3), let $e_a(t)$ be the energy of the restriction to $\Lambda_a$ and $\tau$ the first time some $e_a$ is negative; it exists because the sum ends negative. Before $\tau$ all $e_a\ge0$, so each is at most the total, which is at most $H$. (2) follows from (3). $\square$

So if two sites are never moved by the basin, the lowest escaping pass lives in one of the two arcs. This is property (d).

### 4.2 A maximum principle for the front (proved)

**Lemma 4.2.** At rest (in any capped domain), for every site with $\rho_j\ge1$:

$$\rho_{j-1}+\rho_{j+1}\ \ge\ 2\rho_j-1+\frac{X_j(\rho_j-1)-\Gamma}{c_E}.$$

*Proof.* Take a basin path at the step where site $j$ first reaches $\rho_j$. The configuration before has $\Delta E\ge0$ (rest), the one after has $\Delta E\le\Gamma$, so the step cost $X_j(\rho_j-1)+c_E(2\rho_j-1-\delta_{j-1}-\delta_{j+1})$ is at most $\Gamma$. $\square$

- **A strong site is crossed only by a far neighbour.** If $X_j(0)>\Gamma-c_E+c_E(\rho_{j-1}+\rho_{j+1})$ then $\rho_j=0$.
- **A high basin is wide.** If the cells are bounded below, $X\ge-X_{\min}$, put $b_0=\frac12+(\Gamma+X_{\min})/2c_E$. Then $\rho_j+b_0j^2$ is convex along any stretch of the ring that does not wrap around, hence $\rho_j\le\frac12(\rho_{j-r}+\rho_{j+r})+b_0r^2$ for every $r$: a basin that reaches $H$ at one site reaches $H/2$ at one of the two sites at distance $r$, for every $r\le\sqrt{H/2b_0}$. This is the observation of the brief ("a local maximum is not pulled forward") in quantitative form. It is the opposite end from Problem D: it constrains high narrow shapes, not flat ones. For Gaussian cells $X_{\min}$ is random and local.
- Checked on 46131 sites of landscapes at rest (`q2_seal.py`): no violation.

### 4.3 No local increasing event gives (d)

**Proposition 4.3 (derived; the instances are exact).** Let $K$ be a block of $k$ consecutive sites and $W$ an event that is increasing, depends only on the cells of $K$, and has positive probability under $P_0$. Then there are landscapes in $W$ for which the state is at rest at level $\Gamma$ up to a trigger of kind (a) whose nucleus displaces **every** site of $K$ and the two sites next to it, while every escape that leaves one of these sites unmoved has a higher pass. The set of such landscapes with the pass within $\eta$ above $\Gamma$ has positive probability for every $\eta>0$.

*Construction.* Since $W$ is increasing and has positive probability, it contains a block landscape whose cells are non-decreasing in height and larger than $c_E$. (A set of positive probability contains landscapes whose cells lie below some slowly growing function of the height; raise the cells to that function.) Call the neighbours $L$ (left) and $R$ (right), freeze everything else by very high first cells, and write $(a,y,b)$ for the heights of $L$, the block and $R$.

1. Let $G(y;a)=\Delta E[a,y,0]-\Delta E[a,0,0]$ be the energy added by displacing the block to $y$ when $L$ stands at $a$ and $R$ at $0$, and $\Psi(a)=\min_yG(y;a)\le0$, attained at $y^*(a)$, which is non-decreasing in $a$. $-\Psi(a)$ is the work the block absorbs when $L$ drags it.
2. **Soft mode.** Give $L$ the cost $f_L(a)=\Delta E[a,0,0]=-\Psi(a)+\epsilon\,a/A$ up to a height $A$ and very high cells above. Then every configuration with $b=0$ has $\Delta E=f_L(a)+G(y;a)\ge\epsilon\,a/A\ge0$, and $(a,y^*(a),0)$ has energy $\epsilon\,a/A\le\epsilon$: $L$ advances and drags the block at almost no cost, and nothing is lower than the state. Choose $A$ so that the last block site stands at $2$ or more at $y^*(A)$. A block of positive convex cells has no interior maximum, so then every block site is displaced.
3. **Exit.** Give $R$ one cell of cost $\theta$ and then a deep sink. Its step costs $\theta+c_E(1-y_k)$: cheaper by $c_E$ for every step of the last block site. Choose $\theta$ so that the cheapest configuration with $b=1$ has energy $H$.

Then $R$ alone needs $\theta+c_E$, which exceeds $H$ by at least $2c_E-\epsilon$; with $R$ unmoved there is no lower configuration at all; with a block site unmoved the sites to its right are unmoved and $R$ again needs $\theta+c_E$. The lowest pass is at $H$, through a saddle with all of $L$, $K$, $R$ displaced. All inequalities are strict, so a neighbourhood of the landscape has positive probability.

*What is quoted and not proved here:* that the minimiser $y^*(a)$ of the convex block energy is monotone in $a$ and is reached from $y^*(a-1)$ by steps that do not raise the energy by more than $c_E$. The instances below do not depend on it.

**Instances (exact minimax search, `q4_nowall.py`; $c_E=1$, pass set to 1, soft-mode cost 0.2).**

| Block | $L$ must reach | Lowest pass and its saddle $(L,\text{block},R)$ | With any block site frozen | With $R$ frozen |
|---|---|---|---|---|
| 1 site, cells of 10 | 14 | 0.986 at $(13,2,1)$ | 2.80 | no escape |
| 1 site, cells of 100 | 104 | 0.998 at $(103,2,1)$ | 2.80 | no escape |
| 1 site, cells of 1000 | 1004 | 1.000 at $(1003,2,1)$ | 2.80 | no escape |
| 2 sites, cells of 10 | 36 | 0.989 at $(34,13,2,1)$ | 2.80 | no escape |
| 3 sites, cells of 5 | 38 | 0.984 at $(35,19,8,2,1)$ | 2.80 | no escape |

Just below the pass the state is at rest: the basin has 17 to 1007 configurations, with energies between 0 and 0.2.

**Reading.**

- A block of $k$ sites is crossed when a neighbour stands at a height of order (cell cost)$\times k^2/c_E$ above it. **No strength of the block prevents it; only the neighbour's reach does.**
- The landscape of $L$ is extreme: its cells are $-(2a+1)c_E$ up to rounding, a force that falls linearly so as to cancel the elastic curvature. Its probability under $P_0$ is of order $\exp(-\text{const}\cdot A^3c_E^2/s_E^2)$. The example kills a deterministic statement, not a probabilistic one.
- So the plan "Harris with local walls, hence $e^{-\kappa L}$ with no small parameter" cannot work as stated: the events that Harris can count do not give (d), and the events that give (d) involve the reach of the neighbours, which is not local and whose probability under $P_0$ is not bounded below (the free landscape runs downhill).

### 4.4 What replaces it: cone walls

**Definition.** Fix a slope $a_w=A_wh$ and a radius $r$. The **cone wall** at $j$ is the event

$$W^r_j=\{X_j(0)>\Gamma-c_E+2c_Ea_w\}\ \cap\bigcap_{0<|l|\le r}\{X_{j+l}(a_w|l|)>\Gamma-c_E\}.$$

It depends on $2r+1$ cells, one per site, it is increasing, and under the hypotheses of Theorem 2.3 it has probability at least $\pi_w=\bar\Phi(\alpha+2\beta a_w)\bar\Phi(\alpha)^{2r}$. It is **unbroken** if no basin path moves site $j$.

**Lemma 4.4 (proved).** Let $S'$ be the system with caps $a_w|l|$ at the sites $j+l$, $|l|\le r$. On $\{\text{rest}\}\cap W^r_j$, if the front in $S'$ of both sites at distance $r+1$ from $j$ is at most $a_w(r+1)$, then the basin lies in the domain of $S'$ and the wall is unbroken.

*Proof.* Lemma 2.1 with the cone caps: the bracket of (2.1) is $1-2a_w$ at the apex, $1$ inside, and at least $1$ at the edges under the assumption on the outer fronts. $\square$

**Theorem 4.5 (proved; hypotheses and constants $p_1$, $\pi$ of Theorem 2.3).** Let $r$ be such that $\frac2\pi p_1^{A_w(r+1)-1}\le\frac14$.

1. $P\big(W^r_j\text{ holds and is broken}\ \big|\ \text{rest}\big)\ \le\ \frac8\pi\,p_1^{\,A_w(r+1)-1}$.
2. For $n$ cone walls at disjoint sets of sites, $P(\text{none holds}\mid\text{rest})\le(1-\pi_w)^n$.
3. Hence, in a stretch of $L$ sites, with $n=\lfloor L/(2r+1)\rfloor$,
$$P\big(\text{no unbroken wall in the stretch}\ \big|\ \text{rest}\big)\ \le\ (1-\pi_w)^n+n\,\frac8\pi\,p_1^{\,A_w(r+1)-1}.$$
Choosing $r$ proportional to $\ln L$ and $A_w$ large, the right side is below $C_\gamma L^{-\gamma}$ for every $\gamma$. Letting $A_w$ grow with $L$ as well gives $\exp(-c\,(\ln L)^{3/2})$.

*Proof.* (1) By Lemma 4.4 the event is inside $R^{S'}\cap W^r_j\cap\mathcal M^c$, with $\mathcal M$ the event on the outer fronts. $W^r_j$ uses only cells outside the domain of $S'$, so this has probability $P_0(W^r_j)\,P_0(R^{S'}\cap\mathcal M^c)\le P_0(W^r_j)P_0(R^{S'})\cdot2\tau$, where $\tau\le\frac2\pi p_1^{A_w(r+1)-1}$ bounds the tail of one outer front at $A_w(r+1)h$ by Theorem 2.3 applied to $S'$. By Lemma 2.1, $P_0(\text{rest})\ge P_0(W^r_j)P_0(R^{S'}\cap\mathcal M)\ge P_0(W^r_j)P_0(R^{S'})(1-2\tau)$. Divide, with $2\tau\le\frac12$. (2) Harris: the walls are increasing and depend on disjoint cells, rest is increasing. (3) Union bound over the walls present. For the last sentence, with $r=(1-\eta)\ln L/(2|\ln\bar\Phi(\alpha)|)$ the first term is $\exp(-\pi_0L^{\eta}/(2r+1))$ and the second is of order $L^{1-(1-\eta)A_w|\ln p_1|/(2|\ln\bar\Phi(\alpha)|)}$. $\square$

**What this gives.** Between two unbroken walls the basin is a product (Lemma 4.1) and the lowest pass lives in one cell. So at fixed $w$, for a fixed gap vector bounded below and on a fixed grid, the cell of the basin that contains a given site is wider than $L$ with a probability that falls faster than any power of $L$, uniformly in $N$ and $m$, at any coupling. The width of every saddle of that cell, the lowest pass included, is bounded by the width of the cell.

### 4.5 What is missing for an exponential rate (open)

- The term that spoils it is the union bound over broken walls. One would want "all walls present in the stretch are broken" to cost a product. Each breaking is a decreasing event (a far front), and inside $P_0(\cdot\mid\text{rest})$ decreasing events are not positively or negatively associated in any usable way (Section 3); under $P_0$ itself they are not rare.
- The chain argument for two far sites at once does not nest: reaching a level at one site may use the slab that is being resampled at the other. A joint chain, or a renormalisation in which a broken wall of radius $r$ is repaired by an unbroken one of radius $r'$ around it, is what I would try.
- In the cusp chain the corresponding joint bound is a product (Theorem 6.3), because there the reach of a site is bounded by a function of its own landscape.
- All of Section 4.4 inherits the limits of Theorem 2.3: fixed gaps, fixed grid, unusable constants.

## 5. Q5: from a fixed-$w$ statement to what the physics needs

### 5.1 Is a fixed-$w$ bound enough? No, for three separate reasons

1. **Triggers are a surface.** At fixed $w$ the state is at rest and has no nucleus. The trigger law is the fixed-$w$ law on $\{H=\Gamma\}$ weighted by $S^\ddagger$ (Section 1.6). A probability bound at fixed $w$ says nothing about a surface of measure zero. This is Problem C.
2. **The physics weights by the avalanche.** The friction is $\varphi_m=\frac1{NW}\sum S_i/S_i^\ddagger$, and the break-up of step 6 concerns the stops inside large avalanches.
3. **The conjecture conditions on $S$.**

What a fixed-$w$ statement about **cells** does give: every saddle in a cell of the basin is narrower than the cell, at every $w$, hence also at the trigger. So a tail for the cell width is the right kind of fixed-$w$ statement; a tail for "the lowest pass at fixed $w$" is not.

### 5.2 Passing to triggers (derived)

For a property $\mathcal Q$ of the nucleus, by Section 1.6,

$$P_{\rm trig}(\mathcal Q)=\frac{\mathbb E_{\rm fix}[S^\ddagger\,\mathbf 1_{\mathcal Q}\,\delta_\Gamma(H)]}{\mathbb E_{\rm fix}[S^\ddagger\,\delta_\Gamma(H)]}.$$

With cells between unbroken walls, the numerator and denominator are sums over cells of the density at $\Gamma$ of the cell's own lowest pass, times $S^\ddagger$. So a tail for the nucleus width at triggers follows from a tail for the cell width **plus** (argued):

- **(D1) a bounded density.** Given the cell and everything outside one Gaussian coordinate that shifts the saddle rigidly (the cell crossed at the saddle step), the pass height has density at most $1/(\sqrt{2\pi}s_E)$ per such coordinate. So the density at $\Gamma$ of the lowest pass of a cell is at most a constant times the volume of the cell. Wide cells then contribute at most (width $\times$ height)$^2\times$(tail).
- **(D2) a lower bound for the denominator.** The rate of triggers per site and unit $w$ is $m^2$ times a density that should have a positive limit as $m\to0$ (it is the density of near-threshold sites of depinning). I did not prove it.

The size bias by $S^\ddagger$ is harmless once the tail is faster than a power. (D1) and (D2) are local statements and look within reach on a grid; they are not done.

### 5.3 Conditioning on $S$

**An exact decomposition (proved).** The map $R_w$ (least configuration at rest ahead) is monotone and idempotent, so for kicks $\sigma_1,\sigma_2\ge0$:

$$R_w(u+\sigma_1+\sigma_2)=R_w\big(R_w(u+\sigma_1)\vee(u+\sigma_1+\sigma_2)\big).$$

*Proof.* $u+\sigma_1+\sigma_2\le R_w(u+\sigma_1)\vee(u+\sigma_1+\sigma_2)\le R_w(u+\sigma_1+\sigma_2)$; apply $R_w$. $\square$

So the avalanche started from the saddle $u+\sigma$ is the composition of at most $S^\ddagger/dl$ avalanches, each the answer of a configuration at rest to one unit kick at one site. If $S\ge s$, one of them is at least $s\,dl/S^\ddagger$.

**Consequence (argued).** If the answer to a unit kick has a tail at most $Cy^{-(\tau-1)}$ uniformly over the configurations at rest met on the way, and triggers have $P(S\ge s)\ge c\,s^{-(\tau-1)}$, then

$$P\big(S^\ddagger>t\ \big|\ S\ge s\big)\ \le\ C'\,\mathbb E_{\rm trig}\big[(S^\ddagger)^{\tau};S^\ddagger>t\big].$$

Conditioning on a large avalanche is at most a size bias by a power $\tau\le2$ of the nucleus. An exponential tail survives it, and so does the weak form. Monotonicity in the kick gives the other direction: conditioning on large $S$ can only favour large nuclei. The two inputs are zero-temperature scaling statements of the same nature as step 6.

**Or avoid it.** The size-weighted forms below never condition on $S$.

### 5.4 The weakest statement that suffices

Four statements, each implying the next:

- **(C)** the conjecture: exponential tail of $S^\ddagger$ given $S$, uniformly.
- **(W)** $\mathbb E[S^\ddagger\mid S]\le KS_\Gamma$ for all $S$.
- **(T)** under the size-weighted trigger law, $S^\ddagger/S_\Gamma$ is tight uniformly in $m$.
- **(H)** a positive size-weighted share of triggers has $S^\ddagger\le MS_\Gamma$, uniformly in $m$. With $S^\ddagger$ bounded below this is $\varphi_m\ge\kappa>0$ (`proposals_worked.md` 2.2).

**For the upper bound $\ell_{av}\le CT^{-\nu}$ given step 6 (argued).** Step 6 needs the stops inside an avalanche of the rule at $\Gamma$ to be jittered by a force of order $T/S_\Gamma$. Those stops are configurations at rest at a slightly lower resolution, with lowest pass within a few $T$ of $\Gamma$: they are triggers of the rules at $\Gamma'\in[\Gamma-\text{few }T,\Gamma]$, and what follows each of them is the rest of a large avalanche. If a positive share $\kappa$ of them has $S^\ddagger\le MS_\Gamma$, their jitter is at least $T/MS_\Gamma$ and the count of effective cuts is reduced by the factor $\kappa$ only: same exponent, another constant. So the weakest sufficient locality statement is

> **(H) on a window:** $f(\Gamma-\delta,m)-f(\Gamma,m)\ \ge\ \kappa\,\delta$ for some $\delta,\kappa>0$ and all small $m$.

If the cusp must be rounded for all of the weight and not a share of it, (T) is needed. Neither needs a tail, a conditioning on each $S$, or any control of flat or wide nuclei beyond their not carrying the whole weight.

**Is it closer to reach?** In one respect yes. By Section 1.6, $\varphi_m=\frac{m^2}N\mathbb E_{\rm fix}[S\,\delta_\Gamma(H)]$: (H) is strict monotonicity of the force in $\Gamma$, uniformly in $m$, and it can be attacked by comparison of rules, with no saddle geometry.

**A reduction (proved up to the last line).** Let the mixed rule $\mathcal R(\Gamma_1;\Gamma,L_0)$ admit every escape of band $\Gamma_1$ and, in addition, escapes of band $\Gamma>\Gamma_1$ that move sites inside one window of $L_0$ sites. By 1.3 (viii) it has a state, and $f(\Gamma,m)\le f_{\rm mixed}(m)\le f(\Gamma_1,m)$. By the friction identity applied to the mixed rule as its upper band goes from $\Gamma_1$ to $\Gamma$, $f(\Gamma_1,m)-f_{\rm mixed}(m)$ is at least the integral of the friction sum over its window-triggered avalanches (the inequality of `proposals_worked.md` 2.1, in the safe direction). Their nuclei are at most $L_0$ wide by construction. Their heights are not bounded by construction; at fixed $w$ they have the tail of Theorem 2.3, and at triggers that needs Section 5.2. So

> (H) on $[\Gamma_1,\Gamma]$ follows from: **in the mixed rule, a positive share of the advance is carried by avalanches that are triggered through a window pass in $(\Gamma_1,\Gamma]$ whose saddle is no higher than some fixed $M$, uniformly in $m$.**

This asks who triggers the large avalanches when compact nuclei at the higher band compete with nuclei of any width at the lower band. It fails only if wide low passes pre-empt the compact ones almost always. It is the window search of the archive read as a rule in its own right. It is **open**, but it is a statement about a share, the width of the nuclei that count is built in, and problems B and D do not enter. Problem C does not enter either, because the statement is about forces.

## 6. Q6: the cusp chain with memoryless spacings

Model and notation of `cusp_chain_proofs.md`: stiffness $\kappa$ of the parabolas, $G=H^{-1}$, $G_0=G_{ii}$, $x_U=\sqrt{2G_0U}$, $U_1=\frac18\kappa^2G_0\Delta_-^2$. The widths of successive parabolas of each site (distances between successive centres) are independent, $\Delta=\Delta_-+$ an exponential of rate $\lambda$. A state is a vector of hop counts; $d_j=u^*_j-a_j$ is the position of site $j$ past the centre of its parabola; $v_d=m^2/(\kappa+m^2)$.

### 6.1 The factorisation is exact here (proved)

The energy is continuous and submodular, so Lemma 1.1 holds with continuous heights. The landscape is the countable family of widths, the state is one of countably many hop vectors $n$, and $\{\text{state}=n\}=A_n\cap B_n$ with $B_n$ a function of the widths already entered and $A_n$ a function of the centres at $n$ and of the widths ahead. So, given the state and everything behind it, **the widths ahead are fresh, conditioned on "the state is valid and at rest"**. Validity alone turns the first width ahead of site $j$ into $\max(\Delta_-,2d_j)$ plus an exponential of rate $\lambda$.

### 6.2 The single-site range $U<U_1$ (proved)

There rest is "every forward margin exceeds $x_U$" (Lemma 3 of `cusp_chain_proofs.md`: a feasible hop is downhill), a product event in the first widths ahead. With $z_j=\frac12\Delta_--d_j$, the smallest margin the centres allow:

> Given the centres, the margins are independent and $x_j=\max(x_U,z_j)+Y_j$, with $Y_j$ exponential of rate $2\lambda$. All later widths are fresh.

- **Density of margins at threshold:** $2\lambda\,p_z$ per site, with $p_z=P(z_j\le x_U)$ the share of sites that have advanced into the zone where a cusp may lie. $p_z$ does not depend on $U$ in this range (Theorem 1 there: the state at level $U$ is the zero-temperature state with the well displaced).
- **Trigger rate** per site and unit $w$: $2\lambda\,v_d\,p_z$. **Mean avalanche size:** $\langle S\rangle=\dfrac{1-v_d}{2\lambda v_dp_z}=\dfrac{\kappa}{2\lambda m^2p_z}$.
- **Friction sum:** every trigger has $S^\ddagger=x_U/((\kappa+m^2)G_0)$, so $\varphi=\kappa G_0/x_U$, which is $-\partial f/\partial U$ for $f=f_c-\kappa x_U$. The identity of step 3 holds exactly.
- **Not closed:** $p_z$ itself. The centres form a Markov process (drift $v_d$, hazard $2\lambda$ per unit advance inside the zone, kicks $\kappa G_{ji}\Delta$), and I found no product form for its stationary law. The law of the margins is exact **given** the centres; the law of the centres is not explicit.

**Check (numerical, `q6_cusp.py`; ring of 32, $\kappa=1$, $c=0.15$, $m^2=0.02$, $\Delta_-=1$, $\lambda=2$, $U=0.5U_1$, 2521 avalanches, 3243 samples at fixed $w$).** $Y$: mean 0.2496 and variance 0.0617 against 0.2500 and 0.0625; mean 0.2503 for sites in the zone and 0.2460 outside; correlation between neighbours $-0.03\pm0.02$. $p_z=0.834$. Density of margins within 0.005 of threshold: 3.35 against $2\lambda p_z=3.34$. Trigger rate 0.0657 against 0.0654. Mean avalanche 14.87 against 14.99.

### 6.3 Above $U_1$: a deterministic lemma

**Lemma 6.2 (short parabolas; proved).** Take a path from the state that stays inside the band of level $U$. Every forward hop it makes before it first enters a cell whose minimum is below the state crosses a parabola of width

$$\Delta\ \le\ \Delta_s:=\frac{2x_U}{\kappa G_0}=\Delta_-\sqrt{U/U_1}.$$

In particular this holds for every hop inside the basin of a state at rest, and for every hop of a lowest escape before its top.

*Proof.* Write $E$ for the minimum energy of the cell being left, measured from the state, and $x$ for the margin of the hopping site there. (a) $E\ge0$ and the minimum of the cell entered is $\ge0$, by the choice of the hops considered. At rest this covers every cell the basin meets: if such a cell had a negative minimum, the straight line to that minimum would lower the energy monotonically, and where it leaves the cell it enters a cell with a still lower minimum; after finitely many cells this is an escape. For a lowest escape it covers the hops before the top, since from a cell with a negative minimum no further climb is needed. (b) The path crosses the face at an energy that is at least the lowest point of the face, $E+x^2/2G_0$ when $x\ge0$ (Lemma 1 there), and at most $U$. So $x^2+2G_0E\le x_U^2$. (c) The hop changes the minimum by $\kappa\Delta\,(x-\frac12\kappa G_0\Delta)$, so (a) gives $\frac12\kappa^2G_0\Delta^2-\kappa x\Delta-E\le0$, that is $\Delta\le[x+\sqrt{x^2+2G_0E}]/\kappa G_0\le2x_U/\kappa G_0$. For $x<0$ the same line gives $\Delta\le x_U/\kappa G_0$. $\square$

- For $U<U_1$, $\Delta_s<\Delta_-$: no hop inside the band, which is Lemma 3 there.
- `cusp_chain_proofs.md` Section 4 says that a given $U$ sets no limit on the number of hops. That is right deterministically. What $U$ does set is a limit on the width of each parabola hopped.
- Hence, with $\ell_j$ the number of **consecutive** parabolas of width at most $\Delta_s$ ahead of site $j$: **site $j$ hops at most $\ell_j$ times in the basin, and in any nucleus.** Under the fresh law, $P_0(\ell_j\ge n)\le\varepsilon^n$ with $\varepsilon=1-e^{-\lambda(\Delta_s-\Delta_-)}$, independently between sites.
- Checked: of 4000 random hops, 695 stay inside the band; none is wider than $\Delta_s$. The hop formula holds to $3\times10^{-14}$.

### 6.4 The theorem

Let $G_\Sigma=\sum_{l\ne j}G_{jl}=\frac1{\kappa+m^2}-G_0$, $a=\dfrac{\varepsilon\,e^{2\lambda x_U}}{1-\varepsilon}$ and $b=2\lambda\kappa\Delta_sG_\Sigma$.

**Theorem 6.3 (proved).** Cusp chain with widths $\Delta_-+$ exponential of rate $\lambda$, level $U>U_1$, any ring size, any $m$, any state. If $a\,b\,e\le1$, then under the fresh law conditioned on rest, for every finite set $J$ of sites and all integers $n_j\ge1$,

$$P\big(\ell_j\ge n_j\ \text{for all }j\in J\ \big|\ \text{rest}\big)\ \le\ \prod_{j\in J}e^{\,2\lambda x_U+1}\,\varepsilon^{\,n_j}.$$

In particular the number of hops of a site in any nucleus has a geometric tail of ratio $\varepsilon(U)$, and a run of $n$ consecutive sites all of which can hop at all has probability at most $\theta^n$, $\theta=e^{2\lambda x_U+1}\varepsilon$.

*Proof.* **Sealing a site.** Let $S^{(J)}$ be the chain in which the next cusp of every site of $J$ is removed (its parabola continues for ever). This raises the potential, so rest of the true chain implies rest of $S^{(J)}$, an event $R^{(J)}$ that does not involve the widths of the sites of $J$. Let $K_j$ be the largest kick that site $j$ receives in the basin of $S^{(J)}$. If $R^{(J)}$ holds and, for each $j\in J$, the first width satisfies $\frac12\Delta^{(1)}_j-d_j-K_j>x_U$, then the true chain is at rest: at the first hop of a site of $J$ the cell left has minimum $\ge0$, so the hop needs a margin of at most $x_U$, and the margin is at least $\frac12\Delta^{(1)}_j-d_j-K_j$. By memorylessness the seal of $j$ has conditional probability at least $e^{-2\lambda(x_U+K_j)}$, independently over $j\in J$. By Lemma 6.2 applied to $S^{(J)}$, $K_j\le\kappa\Delta_s\sum_{l\notin J}G_{jl}\ell_l$.

**The bound.** $\{\ell_j\ge n_j,\ j\in J\}$ has fresh probability at most $\prod\varepsilon^{n_j}$ and is independent of $R^{(J)}$. So, with Jensen's inequality for the exponential,

$$P(\ell_j\ge n_j\ \forall j\in J\mid\text{rest})\ \le\ \frac{\prod_J\varepsilon^{n_j}}{e^{-2\lambda x_U|J|}\,\mathbb E\big[e^{-2\lambda\sum_JK_j}\mid R^{(J)}\big]}\ \le\ \prod_{j\in J}\varepsilon^{n_j}e^{2\lambda x_U+bM},$$

where $M$ bounds $\mathbb E[\ell_l\mid R^{(J)}]$ over all sealed chains and unsealed sites.

**The induction.** Let $M_n$ be the supremum of $\mathbb E[\ell_l\mid\text{rest}]$ over chains with $n$ unsealed sites. The bound with $J=\{l\}$, summed over $n_l\ge1$, gives $M_n\le a\,e^{bM_{n-1}}$, and $M_0=0$. If $abe\le1$ the map $x\mapsto ae^{bx}$ has a fixed point below $1/b$, and the iteration from $0$ stays below it. So $bM\le1$. $\square$

**Range (exact arithmetic, `q6_cusp.py`, ring of 32, $\kappa=1$, $m^2=0.02$, $\Delta_-=1$).**

| $c$ | $\lambda\Delta_-$ | $abe\le1$ up to | $\theta<1$ up to |
|---|---|---|---|
| 0.15 | 2 | $1.08\,U_1$ | $1.08\,U_1$ |
| 0.15 | 0.5 | $3.3\,U_1$ | $2.15\,U_1$ |
| 0.5 | 0.5 | $2.6\,U_1$ | $2.4\,U_1$ |
| 2 | 0.5 | $2.3\,U_1$ | $2.7\,U_1$ |
| 0.15 | 0.1 | beyond $6\,U_1$ | beyond $6\,U_1$ |

The range is wide when the widths are spread out ($\lambda\Delta_-$ small) and shrinks to nothing when they are nearly equal.

**Remarks.**

- **Why this closes here and not in Q2.** The reach of a site is bounded by $\ell_j$, a function of its own widths, whatever the neighbours do. A neighbour's kick brings the cusp nearer but does not change what a hop costs. And the cost of a seal against a kick $K$ is $e^{-2\lambda K}$, not Gaussian. There is no analogue of the unknown gaps: the position $d_j$ drops out by memorylessness.
- **Other width laws.** The proof uses the exponential law in two places: the probability $\varepsilon$ of a short width, and a hazard rate bounded by $\lambda$ for the seal. Any law with a bounded hazard rate works with these two numbers.
- **What is not proved: the total.** The activation volume is $\big(\kappa\sum_{\rm hops}\Delta+x_k/G_0\big)/(\kappa+m^2)$, so it needs the total number of hops of the nucleus. The theorem bounds hops per site and runs of adjacent sites. A nucleus with gaps is not excluded: $G_{jk}$ is small but not zero at a distance, and a far site with a nearly free uphill hop can lower the pass by a little. The expected number of such helpers at distance $d$ is of order $\varepsilon\,G_d\propto\rho_1^{\,d}$ (**argued**), which sums. A proof would be the lattice-gas argument of `new_proposals.md` 4.1, now with the product bound for the field. **Open.**
- The lattice-gas form with a random-walk bound is thereby reduced to: an interval nucleus of $n$ sites needs $n$ sites with $\ell\ge1$, probability at most $\theta^n$ given rest. This is the geometric tail asked for, for nuclei without gaps, for $U_1<U\le U_*$.

## 7. What I read and did not read

**Read in full:** `the_gap.md`; `nucleus_locality.md`; `continuous_system.md`; `cusp_chain_proofs.md`; `brownian_force_gamma.md`; `sandwich_attempt.md`; `droplet_brownian.md`; the companion note (master file, lines 6850 to 7088); `friction_identity_tested.md`; `new_proposals.md` Section 4; `droplet3rf.c` and the coordinator's `restlemma.c` (read, not run, not modified).

**Read in part:** `argument_and_approaches.md` (lines 20 to 109: the seven steps and the evidence table); `proposals_worked.md` (lines 84 to 193: the friction identity integrated and the dichotomy).

**Not read:** every other note of the archive, among them `STATUS.md`, `series_bottlenecks.md`, `cusp_numerics.md`, `strong_pinning_expansion.md`, `outer_flow.md`, `matching_attempt.md`; `theorem_B_extensions.md` (cited there, not in the archive); all archive code except the one file above. I did not run any archive code. No literature was consulted; the two references in the text are from memory.

## 8. Errors and limits

- **Theorem 2.3 is for a fixed gap vector bounded below, on a fixed grid, at the one-site scale.** It does not control the stationary state until (G) is settled, it degenerates as the grid is refined, and its constants are useless at the archive's parameters ($10^{92}$ and worse). It answers the mildest form of Problem A in the setting "under $P_0(\cdot\mid\text{rest})$" of the brief, not Problem A for a block and a slab at the scales $L_\Gamma$, $u_\Gamma$.
- **Theorem 4.5 has the same limits,** and its rate is faster than any power, not exponential.
- **Proposition 4.3** is derived by a construction in which two facts about the convex block energy are quoted. The five instances are exact and do not depend on them.
- **Section 5 is argued**, except the decomposition of 5.3, the formula of 5.2 (derived from 1.6) and the inequalities between forces of mixed rules. (D1), (D2) and the two scaling inputs of 5.3 are not proved.
- **Section 1.6** is a derivation on the grid with Gaussian cells; I did not write out the measure theory of the surface measure.
- **The remark on site-dependent gaps and the remark on Brownian forces (2.4)** follow the same proof; I did not write them out line by line or test them.
- **Theorem 6.3** uses Lemma 1 and the hop formula of `cusp_chain_proofs.md` as given. Step (a) of Lemma 6.2 is a descent argument that I wrote in three lines; the case of a line leaving through a backward cusp uses that the left parabola is the lower one there. No numerical test of the theorem itself was made, only of the lemma's algebra and of Section 6.2.
- **Numerics are small:** rings of 3 to 9 sites, boxes of height 8, one to twelve disorder seeds. They test lemmas and arithmetic. The row "no growth with $N$" in 2.6 is the only one that bears on a statement not proved, and it is weak.
- **One error of mine, found and corrected:** the first run of `q6_cusp.py` counted "avalanches" of zero hops produced by rounding at the threshold, which made the trigger rate 60 % too large. The fix is in the code (a larger step past the threshold, and only events with a hop are counted).
- **A dead end, for the record:** a version of Theorem 2.3 relative to a cone over the state (instead of the gaps) needs bounded slopes of the state, which fail as $m\to0$.
- In the notes I found no error. Three statements need a qualifier, given what is above: the plan of Q4 as worded in the brief (local walls plus Harris) cannot give (d); "the history enters in no other way" holds given the state, not for the state; and "a given $U$ sets no upper limit on the number of hops" is true but each hop needs a short parabola.

## Files

- `hard_questions.md`: this note.
- `code/hard/grid.py`: exact tools on a height grid (energy, basin, rest, lowest pass).
- `code/hard/q1_cor.py`, `q1_cor.out`: Section 1.7.
- `code/hard/q2_seal.py`, `q2_seal_a.out` to `q2_seal_d.out`; `q2_const.py`, `q2_const.out`: Sections 2.4 and 2.6, and the check of Lemma 4.2.
- `code/hard/q3_assoc.py`, `q3_assoc.out`: Section 3.
- `code/hard/q4_nowall.py`, `q4_nowall.out`: Section 4.3.
- `code/hard/q6_cusp.py`, `q6_cusp.out`: Sections 6.2 to 6.4.
- `code/hard/README.txt`: how to run them. All run with `python3 -I`, each under a minute.

Nothing in the archive, the uploads or the earlier notes is changed.
