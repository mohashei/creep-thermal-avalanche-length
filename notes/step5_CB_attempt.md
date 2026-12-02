# Step 5, the lemma (CB): foundations proved, the reduction sharpened, nuclei of bounded size bounded, and the static statement that remains

30 November 2026 (UTC). Written by Claude (subagent). Nobody has checked this note.

This is theory. One script hunts for counterexamples to three deterministic lemmas on rings of 5 and 6 sites; it is labelled as such. Nothing here is a simulation of (H) and no number below is evidence for (H).

Each statement is marked **proved**, **derived** (steps not all written), **argued**, **refuted**, **open**. The note continues `step5_helpers_attempt.md` (called "the helpers note"); its notation is kept. "The step 5 note" is `step5_weak_form_attempt.md`.

## 0. Summary

**Result in one paragraph.** (CB) is **not proved**, so (H) on a window above $U_1$ is still conditional. The condition is now much weaker and is static. Proved here: the standing assumption (S0) (existence and finite mean of the least configuration at rest, exponential widths, any level); the trigger formula in full, for every top that is the first to come into band, with ties as null events; Lemma R for several widths of one site; a deterministic gap $x^*\ge2x_{U_1}-x_U$ that removes the factor $1/x^*$; a sharper reduction in which short tops and one helper hop are harmless; a closure that makes the seal cost uniform in the surroundings; and a bound on the motion launched through nuclei with one helper site, whatever the kicks. For any fixed number $k$ of helper sites the same bound is derived, with a constant $C_k$ that I can only bound by $k!\,C^k$. What remains is one statement: the triggers whose nucleus has more than $K$ hopping sites, or whose top cusp was already in band from another node, do not launch most of the motion. A product form of the volume bound, (HV), would give it; I state (HV) and settle its one-link case (proved for one helper site, derived for a block).

| # | Statement | Status |
|---|---|---|
| 1 | **Lemma R$_n$.** Lemma R with the first $n_b$ widths of each site of $B$ redrawn; push $\frac{\varsigma_\kappa}{m^2}\max(\text{total lengthening},\ \text{distance to the }n_b\text{-th cusp})$ | proved (4.1); hunted, 6400 comparisons, 0 violations |
| 2 | **(S0).** The least configuration at rest exists almost surely and has a finite mean, for exponential widths, every level, every vector of well positions | proved, from the projection lemma and the lattice property of the archive (2.1) |
| 3 | **Trigger formula**, for every site, every cusp ahead, long or short, when the cusp comes into band first from the maximiser; ties are the event "one exponential width lies in a countable set" | proved (2.2) |
| 4 | Lemma 4.4 of the step 5 note (gap found in the helpers note) | not repaired; **nothing in the chain uses it** (2.4) |
| 5 | **Gap lemma.** For $U<4U_1$ every node of a basin at rest other than the state has $E\le U-u_{\rm gap}$; hence $x^*\ge x_{\rm gap}=2x_{U_1}-x_U$ | proved (3.1); hunted, 341 nodes |
| 6 | **Reduction M.** $-\partial_Uf\ge\phi_{\le1}/3s_1$, with $\phi_{\le1}$ the motion launched through a first-in-band top with at most one helper hop. Short tops without helpers need no bound | proved (1.2) |
| 7 | **Lemma W′.** The helper window for any top (long or short, any cusp), from maximality alone | proved (3.2); hunted, 115 helper sites |
| 8 | **Trichotomy.** For every split of the helper sites into two groups, one of three thin events holds, each of thickness the cross-interaction of the two groups | proved (3.3) |
| 9 | Volume of one thin event: linear in its thickness, also when the group's own node is below the state | proved (3.4) |
| 10 | **Closure.** A random finite set $B$ around the nucleus such that all kicks into $B$ from outside are at most $K_\gamma=2\Delta_s\beta^{1/2}/(1-\beta^{1/2})$, deterministically. The supremum over the surroundings can be taken | proved (5.1, 5.2) |
| 11 | **Theorem 7.** Motion launched through nuclei with one helper site making two or more hops, or with two or more hops of the top site alone: at most $C\,\hat\varepsilon$, with no condition on kicks, uniform in $m$, $N$; tends to 0 as $U\downarrow U_1$ | proved (5.3) |
| 12 | **Theorem 8.** The same for exactly $k$ hopping sites, any $k\ge2$: at most $C_k(U)\to0$ | derived (6.1); $C_k\lesssim k!\,C^k$ |
| 13 | **(HV)**, the product form over all large gaps of a nucleus | open; one link: proved for one helper site, derived for a block (6.2) |
| 14 | **(CB$_K$)**: triggers with more than $K$ hopping sites in the nucleus, or with a top that is not first in band, launch at most a share $\vartheta<1$ of the activated motion | **open** |
| 15 | **Theorem 9.** (H) on $U_1<U\le U_1(1+\eta_1)$ given (CB$_1$); given (CB$_K$) for $K\ge2$ | proved for $K=1$; derived for $K\ge2$ (7) |

## 1. Setting and the reduction

### 1.1 Notation added

Cusp chain, widths $\Delta_-+$ exponential of rate $\lambda$, $U_1<U<4U_1$, state $n$ at well position $w$. Besides the notation of the helpers note:

- $\beta=2c/(\kappa+2c)$. From $G=\frac1{\kappa+m^2+2c}\sum_k\big(\frac{2c}{\kappa+m^2+2c}\big)^kP^k$ ($P$ the nearest-neighbour step): $\kappa G_r\le\beta^r$ at ring distance $r$, for all $m$, $N$.
- $x_{\rm gap}=2x_{U_1}-x_U>0$, $u_{\rm gap}=x_{\rm gap}^2/2G_0$. $\varsigma_\kappa=\kappa+m^2+2c$. $\hat\varepsilon=\varepsilon/((1-\varepsilon)(1-e^{-\lambda t_0}))$ for a fixed $t_0>0$ (I take $t_0=1/\lambda$).
- For a site $e$ and $k\ge1$, **the cusp $(e,k)$** is the $k$-th cusp ahead of $e$. $\mathfrak L^{(e,k)}$ is the landscape with the $k$-th width ahead of $e$ made infinite; $\mathcal B^{(e,k)}$ its basin from $n$ (forward edges in band); for a node $g$ of it with $g_e=k-1$, $\theta_g=2(p_e(g)+x_{E(g)})$, and $\theta^{(e,k)}=\max_g\theta_g$, attained at $g^*$, with $x^*=x_{E(g^*)}$ (if no node of the basin has $e$ in its $k$-th parabola, $\theta^{(e,k)}=-\infty$ and the cusp contributes nothing below). $\mathcal A^{(e,k)}$: $n$ is at rest in $\mathfrak L^{(e,k)}$ and $\Delta_{e,k}>\theta^{(e,k)}$. $\mathcal S^{(e,k)}$: the total displacement from $n$ to the least configuration at rest when $\Delta_{e,k}$ is replaced by $\theta^{(e,k)}$ (zero if $n$ stays at rest).
- Proposition B1 of the helpers note holds for the cusp $(e,k)$ with the same proof: **on $\mathcal A^{(e,k)}$ the state is at rest in the true landscape**, for any value of $\Delta_{e,k}$ above $\theta^{(e,k)}$, long or short.
- A trigger of kind (a) has a **first-in-band top** if its top edge crosses a cusp $(e,k)$ that no node of the basin had in band before; then the top edge leaves $g^*$. The **helper hops** are the hops of $g^*$, the **helper sites** the sites other than $e$ that hop in $g^*$; hops of $e$ in $g^*$ are **own hops**. The **hopping sites** of the nucleus are the helper sites, and $e$ if it has own hops. A long top is always first in band (Lemma 1.1 (ii) of the step 5 note).

### 1.2 Reduction M (proved, given 2.1 and 2.2)

Let $\phi_{\le K}$ be the motion per site and unit $w$ launched by triggers of kind (a) with a first-in-band top and at most $K$ helper hops (own hops included).

**Proposition M.** For $U_1<U<4U_1$, every $N$, $m$, $K\ge0$:
$$\liminf_{\eta\downarrow0}\frac{f(U)-f(U+\eta)}{\eta}\ \ge\ \frac{\phi_{\le K}}{(1+2K)\,s_1},\qquad s_1=\frac{x_U}{G_0(\kappa+m^2)} .$$

*Proof.* (I) For each cusp $(e,k)$, the argument of Corollary 3.4 of the step 5 note gives
$$\liminf_{\eta\downarrow0}\frac1\eta\,\mathbb E_{\rm fix}\big[|R^{U+\eta}_w(q)-q|;\ \text{pass through }(e,k)\text{ in }(U,U+\eta]\big]\ \ge\ \mathbb E_{\rm fix}\Big[\frac{2\lambda G_0}{x^*}\,\mathcal S^{(e,k)};\mathcal A^{(e,k)}\Big].$$
That argument uses Lemma 3.1 there only through "above the threshold the state is at rest and the excess is exponential", which is Proposition B1 for $(e,k)$ and holds for short widths too. The pass through $(e,k)$ out of $g^*$ is at most $U+\eta$ when $\Delta_{e,k}-\theta^{(e,k)}\le2(x_{E(g^*)}(U+\eta)-x^*)=\frac{2G_0\eta}{x^*}(1+o(1))$. Passes through different cusps are disjoint events up to a set on which two exponential excesses are both of order $\eta$; given all but one of them the integrand converges almost surely, and Fatou's lemma applies term by term. Sum over $(e,k)$ and use Proposition 2.4 there.

(II) By the trigger formula (2.2), the motion launched through $(e,k)$ is $\mathbb E_{\rm fix}[\lambda\dot\theta^{(e,k)}\mathcal S^{(e,k)};\mathcal A^{(e,k)}]$ with $\lambda\dot\theta^{(e,k)}=\frac{2\lambda G_0m^2}{x^*}S^\ddagger$, $S^\ddagger=\frac{\kappa|D(g^*)|+x^*/G_0}{\kappa+m^2}$. With at most $K$ helper hops, $\kappa|D(g^*)|\le K\kappa\Delta_s=2Kx_U/G_0$, so $S^\ddagger\le(1+2K)s_1$. Restrict (I) and (II) to the event that $g^*$ has at most $K$ hops, which does not involve $\Delta_{e,k}$. $\square$

- **What changed.** The helpers note asked for the motion of *simple* triggers. Here a top over a short parabola with no helper counts (its activation volume is $s_1$), and so does one helper hop (at most $3s_1$). Short tops as such are no longer an obstacle. This matters: the event "the top parabola is short" is a property of the position of the top site, not of a width ahead, and no redrawing can remove it (it is statement (Z); helpers note, 7.1).
- With $\phi_a\ge\frac{\kappa}{\kappa+m^2}a_U$ (Proposition 2.2 of the step 5 note; $a_U\to1$ as $U\downarrow U_1$): **(H) follows from $\phi_a-\phi_{\le1}\le\vartheta\,\phi_a$**, $\vartheta<1$. The triggers in $\phi_a-\phi_{\le1}$ are of two kinds:
 1. first-in-band top, two or more helper hops;
 2. the top cusp was already in band from another node of the basin. Then the top parabola is short and the top site hops inside the basin.

## 2. Foundations (task 5)

### 2.1 (S0): existence and finite mean (proved)

**Proposition S.** Cusp chain, widths $\Delta_-+$ exponential, two-sided stationary landscapes, $m^2>0$, any $N$, any level $U\ge0$, any vector of well positions $\mathbf w$. Almost surely the least configuration at rest $q(\mathbf w)$ exists, it is the minimum of a valid node, and $\mathbb E|q_i(\mathbf w)-w_i|<\infty$.

*Proof.* Quoted: configurations at rest are closed under the site-wise minimum, and the projection lemma (`conditioning_on_rest.md` Lemmas 1, 2; `hard_questions.md` 1.1, 1.5 for continuous heights). Write $W_i(h)$ for the width of the parabola of site $i$ that contains the height $h$. I take $\mathbf w=w\mathbf 1$; the general case changes constants.

1. *A configuration at rest exists.* Let $r^0_i$ be the first centre of site $i$ at or beyond $M$. For $x\ge r^0$: $V_i(x_i)\ge0=V_i(r^0_i)$, and by convexity of the two quadratic terms $E(x)-E(r^0)\ge\sum_i[c(\Lambda r^0)_i+m^2(r^0_i-w)](x_i-r^0_i)$. The bracket is at least $m^2(M-w)-2c\max_jW_j(M)$, positive for some $M$ because $\max_jW_j(M)$ is tight in $M$. Then $r^0$ minimises $E$ ahead of itself and is at rest.
2. *A lower bound.* At a configuration $u$ at rest every forward force is $\le0$, and the pinning force is at least $-\frac\kappa2W_i(u_i)$. So $(m^2+c\Lambda)(w\mathbf 1-u)\le\frac\kappa2W(u)$, and the inverse is positive with row sums $1/m^2$: $w-u_i\le\frac{\kappa}{2m^2}\max_jW_j(u_j)$. For $u\le r^0$ this reads $Y\le\frac\kappa{2m^2}\mathcal M(Y)$ with $Y=\max_i(w-u_i)$ and $\mathcal M(Y)$ the largest width meeting $[w-Y,\max r^0]$. Since $\mathcal M(Y)=O(\ln Y)$ almost surely, $Y\le Y_0<\infty$.
3. *Lowering.* Let $k_0=(w-Y_0-1)\mathbf 1$ and, for $x$ at rest, $c(x)$ a minimiser of $E$ on the box $[k_0,x]$. A way out of $c(x)$ could be taken inside $[c(x),x]$ (projection lemma, $x$ at rest) and would end below the minimum: so $c(x)$ is at rest. By step 2 it is above $k_0$, so no site can gain by moving back: the force from the left is $\ge0$; at rest the force from the right is $\le0$; at a cusp the right force exceeds the left one. So $c(x)$ is not at a cusp and all its forces vanish: it is the minimum of a valid node.
4. *The least one.* Finitely many valid nodes have their minimum in $[k_0,r^0]$. Let $r_m$ be the meet of those that are at rest. It is at rest, $c(r_m)\le r_m$ is one of them, so $c(r_m)=r_m$. For any $x$ at rest, $x\ge c(x\wedge r^0)\ge r_m$.
5. *Finite mean.* At the state all forces vanish, so $(m^2+c\Lambda)(w\mathbf 1-q)=\kappa p$ with $|p_j|\le\frac12\tilde W_j$, $\tilde W_j$ the larger of the widths of the current and the previous parabola of $j$. Hence $|w-q_i|\le\frac{\kappa}{2m^2}\tilde M$, $\tilde M=\max_j\tilde W_j$. If $\tilde M\in(y,2y]$, some site has a parabola wider than $y$ within $\frac\kappa{m^2}y+2y$ of $w$: probability at most $N\big(\frac{2\kappa y}{m^2\Delta_-}+6\big)e^{-\lambda(y-\Delta_-)}$. Summing over dyadic $y$ gives an exponential tail for $\tilde M$. $\square$

- The stationary regime needs no assumption: the state is a covariant function of a stationary landscape.
- For a fixed $N$ and $m$ only. Nothing uniform is claimed or needed: Proposition 2.3 of the step 5 note uses finiteness alone.

### 2.2 The trigger formula (proved)

**Proposition T.** Let $e$ be a site and $\Psi\ge0$. The expected sum of $\Psi$ over the triggers of kind (a) in $[w_0,w_1]$ whose top is first in band, through a cusp of $e$, is
$$\int_{w_0}^{w_1}\!dw\ \sum_{k\ge1}\mathbb E_{\rm fix}\big[\lambda\,\dot\theta^{(e,k)}\ \Psi^{(e,k)}\ ;\ \mathcal A^{(e,k)},\ \mathcal S^{(e,k)}>0\big],\qquad\dot\theta^{(e,k)}=2v_d\Big(1+\frac{\kappa G_0|D(g^*)|}{x^*}\Big),$$
where $\Psi^{(e,k)}$ is $\Psi$ evaluated with $\Delta_{e,k}$ replaced by $\theta^{(e,k)}$.

*Proof.* Fix a parabola of $e$ by its absolute index $l$, write $\Delta$ for its width and $\mathcal G_l$ for all other widths. $\Delta$ is independent of $\mathcal G_l$, with density $\lambda e^{-\lambda(\Delta-\Delta_-)}$.

1. *The sealed system.* Let $n^{(l)}(w)$ be the state of $\mathfrak L^{(l)}$ (parabola $l$ of $e$ continued for ever) and $\theta^{(l)}(w)$ its threshold. Both are $\mathcal G_l$-measurable. $n^{(l)}$ is a step function of $w$ with locally finitely many jumps: it stays in a bounded range (Proposition S) that holds finitely many cusps.
2. *When the two systems agree.* If $\Delta>\theta^{(l)}(w)$, then $n^{(l)}(w)$ is at rest in the true landscape (Proposition B1), and the event $B_q$ of the factorisation involves only the landscape behind, the same in both: $n^{(l)}(w)$ is the true state.
3. *Between jumps of $n^{(l)}$,* $\theta^{(l)}=\max_g\theta_g$ over a set of nodes that grows with $w$ and is finite (a site hops at most $\ell_i$ times in a basin). For each node $\frac d{dw}p_e(g)=v_d$, $\frac d{dw}E(g)=-\kappa|D(g)|v_d$, and by the gap lemma (3.1) $x_{E(g)}\ge x_{\rm gap}$ as soon as $g$ is in the basin. So $\theta^{(l)}$ is non-decreasing, piecewise smooth, with upward jumps where a node enters the basin, and its derivative where it is smooth is that of a maximiser: the $\dot\theta$ of the statement.
4. *Triggers and crossings.* Let $w^*$ be a point where $\theta^{(l)}$ is continuous, $n^{(l)}$ is constant nearby, and $\theta^{(l)}(w^*)=\Delta$. Just before, the true state is $n^{(l)}(w^*)$, at rest, and the cusp of $e$ is out of band from every node; at $w^*$ its edge out of $g^*$ has weight $U$. If the landscape with $\Delta$ at the threshold has an escape, this is a trigger of kind (a) with a first-in-band top at this cusp. If not ($\mathcal S=0$), nothing happens: the basin has gained a node. Conversely a trigger with a first-in-band top at this cusp occurs at such a $w^*$, unless $w^*$ is a jump point of $n^{(l)}$ or of $\theta^{(l)}$.
5. *Ties.* The exceptions in 4, and every other coincidence used ("two edges at weight exactly $U$", "a pass at $U$ at the instant another node comes down to the state"), are contained in the event that $\Delta$ equals $\theta^{(l)}(w)$ at one of the countably many jump points of the $\mathcal G_l$-measurable functions $n^{(l)}$, $\theta^{(l)}$, or one of the countably many values $\theta_g(w)$ at such points. Given $\mathcal G_l$ this is "$\Delta$ lies in a countable set": probability zero.
6. *The count.* Given $\mathcal G_l$, by the change of variable $\Delta=\theta^{(l)}(w)$ on each interval of 3, the expected sum over the triggers of 4 is $\int\lambda e^{-\lambda(\theta^{(l)}(w)-\Delta_-)}\mathbb 1\{\theta^{(l)}\ge\Delta_-\}\dot\theta^{(l)}\Psi\,\mathbb 1\{\mathcal S>0\}\,dw$, and $e^{-\lambda(\theta-\Delta_-)}=P(\Delta>\theta\mid\mathcal G_l)$. By 2, on $\{\Delta>\theta^{(l)}(w)\}$ the sealed state is the true one, so this is $\mathbb E[\lambda\dot\theta\Psi;\mathcal A]$ for the true stationary state, with $k=l-n_e(w)+1$. Sum over $l$. $\square$

- For a long top this is Proposition 3.3 (c) of the step 5 note, now with a proof. For a short width $\theta^{(l)}$ need not be monotone across jumps of $n^{(l)}$; the proof does not use it.
- **Not covered:** tops that are not first in band. There the crossing is of one $\theta_g$ below the maximum, and whether the state is at rest just before is not decided by $\Delta>\theta^{(l)}$. They are kind 2 of 1.2.

### 2.3 What rests on what

Lemma R and Lemma R$_n$ use the projection lemma and submodularity only. Propositions B1, B3, Lemma W′, the gap lemma and the trichotomy use Lemma G, Lemma M, Lemma 1.1, Lemma 6.2 and the cut identity of the step 5 note, and the factorisation of `hard_questions.md` 6.1.

### 2.4 Lemma 4.4 of the step 5 note

Not repaired. Its conclusion compares the same node in two systems with ordered positions; in the system with the smaller positions the node may be invalid backwards, and Lemma G is stated for valid states. **Nothing in this note or in the theorems of the helpers note uses Lemma 4.4 or Lemma 4.5**: the monotonicity of the response in the push is "rest sets shrink when a well advances" (configurations), and Lemma R is proved without nodes. The sharper push constant mentioned in the helpers note (5.1) is the only place that would need it, and it is not used.

## 3. Deterministic lemmas

### 3.1 The gap lemma (proved)

**Lemma.** Let $U<4U_1$ and $n$ at rest (in any landscape of the kind used here). Every node $g\ne n$ of its basin has $0\le E(g)\le U-u_{\rm gap}$. Hence $x_{E(g)}\ge x_{\rm gap}$ at every node of the basin, and $x^*\ge x_{\rm gap}$.

*Proof.* $g$ is entered from a node $g'$ with $E(g')\ge0$ by an edge in band, at margin $x\le x_{E(g')}\le x_U$ over a width $\Delta\ge\Delta_-$. If $x<0$, $E(g)<E(g')-\frac12\kappa^2G_0\Delta_-^2\le U-4U_1<0$, excluded. Otherwise $E(g)=E(g')+\frac{x^2}{2G_0}-\frac{(\kappa G_0\Delta-x)^2}{2G_0}\le U-\frac{(\kappa G_0\Delta_--x_U)^2}{2G_0}$, and $\kappa G_0\Delta_-=2x_{U_1}$. $\square$

So the rate of every trigger with $h$ helper hops is at most $2\lambda v_d(1+2hx_U/x_{\rm gap})$. The delicate integral of the helpers note (6.2) is not needed away from $4U_1$.

### 3.2 Lemma W′ (proved)

**Lemma W′.** Let $n$ be at rest in $\mathfrak L^{(e,k)}$ and $g^*$ a maximiser. For every helper site $j$: $\Delta_j\le\Delta_s$ and
$$0\le c_j\le\bar\iota_j:=\kappa\sum_{i\ne j}G_{ij}D_i(g^*)+\max_i\frac{G_{ij}}{G_0}\Big(x_U+\tfrac12\kappa G_{ij}D_j(g^*)\Big),$$
the maximum over $e$ and the other sites that hop in $g^*$.

*Proof.* *Lower bound:* if $x_j(n)\le x_U$ then $n+e_j$ is in the sealed basin and has energy $\ge0$; otherwise $E(n+e_j)>\kappa\Delta_j(x_U-\frac12\kappa G_0\Delta_s)=0$. *Upper bound:* take a forward path in band from $n$ to $g^*$ and remove the hops of $j$. By the computation of Lemma W (helpers note 4.1), if $c_j>\bar\iota_j$ every later weight decreases, so $g^*\setminus j$ is in the sealed basin. Its energy is lower by more than $\kappa D_j\frac{G_{ej}}{G_0}(x_U+\frac12\kappa G_{ej}D_j)$, so $x_{E(g^*\setminus j)}^2>(x^*+\kappa G_{ej}D_j)^2$, while $p_e$ is smaller by $\kappa G_{ej}D_j$ only: the node $g^*\setminus j$ beats the maximiser. $\square$

No path beyond the top is used, so the top may be long or short, at any cusp. Hunt: 115 helper sites (3 with a short top), no violation.

### 3.3 The trichotomy (proved)

Take a forward path in band $g_0=n,\dots,g_M=g^*$ in $\mathfrak L^{(e,k)}$. Split the sites that hop in $g^*$ into $Y\not\ni e$, non-empty, and $Z$ (own hops of $e$ go to $Z$). Write $E_Y(\tau)$ for the energy of the node in which only the hops of $Y$ present in $g_\tau$ are made, likewise $E_Z(\tau)$; then $E(g_\tau)=E_Y(\tau)+E_Z(\tau)-X_\tau$ with $X_\tau=\kappa^2D^Y(g_\tau)\!\cdot\!GD^Z(g_\tau)\ge0$. Let $\varpi$ bound, over the path, $X_\tau+k(x_U+\frac12k)/G_0$, where $k$ is the kick that the site making the next hop has received from the other group, and the same expression with $k=\kappa(GD^Y(g^*))_e$. The **$Y$-alone landscape** has every site outside $Y$ sealed.

**Lemma (trichotomy).** At least one of the following holds.
- $(\alpha)$ For some $\tau$ with $D^Y(g_\tau)\ne0$: $-\varpi\le E_Y(\tau)\le\varpi$.
- $(\beta_Y)$ In the $Y$-alone landscape there is a forward path from $n$, all of whose weights are at most $U+2\varpi$, to a node of energy below $-\varpi$.
- $(\beta_Z)$ The same for $Z$.

In $(\beta)$ the path has a weight in $(U,U+2\varpi]$, because $n$ is at rest in the alone landscapes at level $U$.

*Proof.* For an edge of a site $i\in Y$ out of $g_\tau$, with joint weight $\omega\le U$, the weight in the $Y$-alone landscape is $W=\omega-E_Z(\tau)+X_\tau+[\mathrm{fp}(x+k)-\mathrm{fp}(x)]\le\omega-E_Z(\tau)+\varpi$; symmetrically for $Z$. Let $\tau_Y$, $\tau_Z$ be the first times at which $E_Y$, $E_Z$ fall below $-\varpi$. If $\tau_Y<\tau_Z$, then $E_Z\ge-\varpi$ before $\tau_Y$, every weight of the $Y$-alone path up to $\tau_Y$ is at most $U+2\varpi$, and it ends below $-\varpi$: $(\beta_Y)$. If $\tau_Z<\tau_Y$: $(\beta_Z)$. If neither time exists, remove the hops of $Y$ as in 3.2: unless $E_Y(\tau)\le\varpi$ for some $\tau$, the node $g^*\setminus Y$ is in the basin and beats the maximiser. With $E_Y\ge-\varpi$ this is $(\alpha)$. $\square$

- **In words.** A group of helpers that interacts weakly with the rest is in the nucleus only if its own node is nearly free ($\alpha$), or the group is itself within $2\varpi$ of an escape of its own ($\beta_Y$), or the rest is ($\beta_Z$).
- This answers the worry of the helpers note 4.5: the group's own node *can* lie far below the state while the group helps, but only in case $(\beta)$, which is as thin as $(\alpha)$.
- Energy is global: a group whose own node is below the state lowers the energy of every node that contains it, so it can "lend" to hops far away. The trichotomy says that the first lender needs a thin event.

### 3.4 The volume of one thin event (proved)

Let $\mu_n>0$ be a lower bound for the smallest eigenvalue of $1-\kappa G$ restricted to $n$ sites: by Gershgorin $\mu_n\ge\kappa\sum_{|r|>\lceil n/2\rceil}G_r$, positive uniformly in $m\le1$ and $N\ge n+2$.

**(V$\alpha$).** Fix which widths of $Y$ are hopped, $h\ge1$ of them, on $|Y|\le n$ sites. If $\varpi\le\frac14\kappa\mu_n\Delta_-^2$, the set of $(\text{widths})\in[\Delta_-,\Delta_s]^h$ with $-\varpi\le E_Y\le\varpi$ has Lebesgue measure at most
$$\Big(\frac{2\Delta_s(\Delta_s-\Delta_-)}{\Delta_-}\Big)^{h-1}\frac{8\,\varpi}{\kappa\,\mu_n\,\Delta_-}.$$
*Proof.* $E_Y$ is a quadratic form in the widths that vanishes at the origin: along a ray, $E_Y(tv)=t^2A-tB$ with $A\ge\frac\kappa2\mu_n|v|^2$. So $\frac{d}{dt}E_Y=(E_Y+t^2A)/t\ge\frac12tA\ge\frac14\kappa\mu_n\Delta_-$ wherever $E_Y\ge-\varpi$ and $t\ge\Delta_-$ (normalise $v_1=1$). Each ray meets the set in an interval of length at most $8\varpi/(\kappa\mu_n\Delta_-)$; the rays through the box fill a set of directions of measure at most $(2(\Delta_s-\Delta_-)/\Delta_-)^{h-1}$, with Jacobian at most $\Delta_s^{h-1}$. $\square$

**(V$\beta$).** In $(\beta_Y)$ take the first edge of weight above $U$: it leaves a node $y$ that is reachable alone at level $U$, through a cusp of a site $i\in Y$ whose width $\Delta$ no hop of $y$ has crossed. With $y$, $i$ fixed, the set of $\Delta$ for which that weight lies in $(U,U+2\varpi]$ has length at most $4G_0\varpi/x_{\rm gap}$.
*Proof.* The weight is $E_Y(y)+x^2/2G_0$ with $x=\frac12\Delta-p_i(y)$, and $E_Y(y)\le U-u_{\rm gap}$ (gap lemma in the alone landscape, or $y=n$). So $x>x_{\rm gap}$ and the weight has slope at least $x_{\rm gap}/2G_0$ in $\Delta$; neither $y$ nor its reachability involves $\Delta$. $\square$

So a group whose own node is below the state costs a factor linear in its interaction with the rest, like a group whose node is above. This is item 3 of the brief for one group.

## 4. Lemma R for several widths, and the transfer theorem

### 4.1 Lemma R$_n$ (proved)

Two landscapes differ only in the first $n_b$ widths of the sites $b$ of a finite set $B$: $s_{b,i}\le s'_{b,i}$, $i\le n_b$, later centres shifted by $\sigma_b=\sum_i(s'_{b,i}-s_{b,i})$. $n$ is a valid node in both, with positions $d$, and at rest in the second. Let $X'_b=s'_{b,1}+\dots+s'_{b,n_b-1}+\frac12s'_{b,n_b}-d_b$, the distance from $b$ to its $n_b$-th cusp in the second landscape, and
$$\delta^*_b=\frac{\varsigma_\kappa}{m^2}\max(\sigma_b,\ X'_b).$$

**Lemma R$_n$.** If $\delta_b>\delta^*_b$ for all $b\in B$, the least configuration at rest $R^1$ ahead of $q_n$ in the first landscape and the least configuration at rest $R^2$ of the second with the well advanced by $\delta_b$ at $b$ satisfy $R^1\le R^2-\sum_b\sigma_be_b$. The total displacement from $q_n$ to $R^1$ is at most that from $q_n$ to $R^2$. Any level.

*Proof.* As Lemma R (helpers note 5.1), with three changes. *Forcing:* while $b$ is at or before its $n_b$-th cusp its pinning force is at least $-\kappa(u_b-a_b)$, $a_b$ the current centre, because every centre it can sit at is at or beyond $a_b$. So the forward force on $b$ is at least $m^2\delta_b-\varsigma_\kappa X'_b>0$ and $R^2$ has $b$ beyond that cusp. *System $1'$:* the first landscape with the first $n_b$ parabolas of $b$ removed, the $(n_b+1)$-th continued backwards. $V^{1'}_b-V^1_b$ is a maximum of affine functions of non-positive slope $\kappa(a_{b,l}-a_{b,n_b+1})$: non-negative and non-increasing. *Coordinates:* $\tilde u=u-\sum_b\sigma_be_b$ and $F=m^2\delta-(m^2+c\Lambda)\sigma\ge0$ as before. The comparison by the projection lemma is unchanged. $\square$

- The mean of the bounding response is fixed by the local tilt symmetry exactly as before: $\mathbb E\,\mathrm{Resp}(\boldsymbol\delta)=\sum_b\delta_b$ (Proposition 2.3 of the step 5 note, now with (S0) proved).
- The push grows linearly with the number of redrawn widths. Nothing else goes wrong.
- Hunt (`cb_checks.py`): $B$ of one or two sites, one to three widths each, random lengthenings, first system at rest and just past a trigger: 6400 comparisons (3200 with a moving first system), no violation; with the push reduced to 2 %: 649 violations.

### 4.2 Transfer (proved, given 2.2 and 4.1)

**Theorem T$_n$.** Theorem T of the helpers note holds for a class of triggers with a first-in-band top at a cusp $(e,k)$, defined through the first $n_b$ widths of the sites of a finite $B\ni e$ ($n_e=k$), with Lemma R$_n$ in place of Lemma R: if for every member of the class there is a product of intervals $Q$ of length $t_0$, above the member's widths, on which $n$ is at rest, with pushes bounded by deterministic $\bar\delta_b$, and if the static ratio
$$\rho=\frac1{1-e^{-\lambda t_0}}\int_{\rm class}\lambda\,\dot\theta^{(e,k)}\prod_{\text{redrawn widths}}\frac{p\,ds}{P_0(\text{its interval of }Q)}$$
(the product over the redrawn widths other than the top width) is at most $r\,m^2$ uniformly in what is not redrawn, then the class launches at most $r\,m^2\sum_{b\in B}\bar\delta_b$ per unit $w$.

The proof is that of Theorem T. The top width pays no seal, short or long, because $P(\Delta_{e,k}>\theta)/P(\Delta_{e,k}\in(\theta,\theta+t_0])=1/(1-e^{-\lambda t_0})$.

## 5. The closure and the supremum over the surroundings (task 2)

### 5.1 Definition, and the kick bound (proved)

Put $\gamma_r=\beta^{r/2}$. For a state and a set $B_0$ of sites, **attach** to a set $B\supset B_0$ every site $l\notin B$ with $\ell_l\ge1$ and $\kappa G_{bl}\,\ell_l\ge\gamma_{|b-l|}$ for some $b\in B$; repeat. The limit is the **closure** $\mathrm{cl}(B_0)$.

- Since $\kappa G_r\le\beta^r$, a site at distance $r$ is attached only if $\ell_l\ge\beta^{-r/2}$: at least two consecutive short parabolas, and many at a distance. Under the fresh law this has probability at most $\varepsilon^{\lceil\beta^{-r/2}\rceil}$.
- **Kick bound.** If $B=\mathrm{cl}(B_0)$, every site of $B$ receives, in the basin with $B$ sealed, a kick of at most
$$K^{(B)}_b\le\kappa\Delta_s\sum_{l\notin B}G_{bl}\ell_l<\Delta_s\sum_{r\ge1}2\gamma_r=K_\gamma:=\frac{2\Delta_s\,\beta^{1/2}}{1-\beta^{1/2}} .$$
This is deterministic: it holds for every configuration outside $B$ compatible with $B$ being closed. **So the supremum over the surroundings can be taken**, and the seal cost of a member is at most $e^{2\lambda(x_U+K_\gamma)}$. I found no configuration outside that defeats it.
- Whether $l\notin B$ is attached depends on $\ell_l$ only, which is not redrawn. Whether a member was attached depends on its own first $\ell$ widths, which are redrawn.

### 5.2 Redrawing a closure, and the sum over closures (proved)

For a class with nucleus sites $B_0\ni e$ and $B=\mathrm{cl}(B_0)$:

- **Redrawn widths.** For $b\in B\setminus\{e\}$ with $\ell_b=k_b$: the first $k_b$ widths. In the second system the first lies in $(q_b,q_b+t_0]$, $q_b=\max(s_{b,1},\theta_b^{(B)})$, the others in $(\Delta_s,\Delta_s+t_0]$. For $e$: the top width into $(\theta^{(e,k)},\theta^{(e,k)}+t_0]$, and if $k\ge2$ its first $k-1$ widths as for the other members. In the second system no member hops in the basin, so $n$ is at rest (Proposition B1, set version).
- **Ratios, uniformly in the surroundings.** First width of a member: $p(s)/P_0\le\lambda e^{2\lambda(x_U+K_\gamma)}/(1-e^{-\lambda t_0})$ per unit length; integrated over the short range it is at most $\bar a:=\hat\varepsilon\,e^{2\lambda(x_U+K_\gamma)}$. Every further short width: at most $\hat\varepsilon$.
- **Pushes.** $\sigma_b\le2(x_U+K_\gamma)+k_b(\Delta_s-\Delta_-+t_0)$ and $X'_b\le2(x_U+K_\gamma)+k_b(\Delta_s+t_0)$ (the margin of the first cusp in the second system is at most $x_U+K_\gamma+\frac12t_0$, and $d_b<\frac12\Delta_s$ at a short site). For the top site add $x_U(1+2h)$, $h$ the number of helper hops. So $\sum_B\bar\delta_b\le\frac{\varsigma_\kappa}{m^2}c_1\,\|B\|$ with $c_1=5x_U+2K_\gamma+\Delta_s+2t_0$ and $\|B\|=1+h+\sum_{b\ne e}k_b$.
- **The sum over attached sites.** Each member can have attached sites at distance $r$, on either side, with $k\ge\lceil\beta^{-r/2}\rceil$ short widths, of weight $\bar a\hat\varepsilon^{k-1}$. With the size factor bounded by $e^{\sum k}$, the weight of all attachments to one member is
$$\zeta=2\bar a\,e\sum_{r\ge1}\frac{(e\hat\varepsilon)^{\lceil\beta^{-r/2}\rceil-1}}{1-e\hat\varepsilon}\ \le\ 8e^2\,\bar a\,\hat\varepsilon\,(r_2+1)\qquad(e\hat\varepsilon\le\tfrac12),$$
$r_2=\lfloor2\ln2/\ln(1/\beta)\rfloor$ the number of distances at which two short parabolas suffice (each value of $\lceil\beta^{-r/2}\rceil$ is taken at no more than $r_2+1$ distances). The attached sites form a forest rooted at $B_0$; the total weight $Z$ of the trees hanging from one root satisfies $Z\le\exp(\zeta Z)$, so $Z\le e$ **if $e\,\zeta\le1$**. Hence
$$\sum_{B=\mathrm{cl}(B_0)}\ \prod_{\rm attached}(\text{weight})\ \|B\|\ \le\ \|B_0\|\,e^{|B_0|}.$$

**The convergence condition** is $e\hat\varepsilon\le\frac12$ and $8e^3\bar a\hat\varepsilon(r_2+1)\le1$: a condition of the form $\varepsilon^2e^{2\lambda(x_U+K_\gamma)}\le$ const, on the pattern of $abe\le1$ in Theorem 6.3 of `hard_questions.md`, here with the supremum over the surroundings taken. It holds on a window above $U_1$.

### 5.3 Theorem 7: one helper site, any kicks (proved, given the above)

**Theorem 7.** Assume the convergence condition, $\hat\varepsilon\le\frac14$, $t_0=1/\lambda$. The motion per site and unit $w$ launched by triggers of kind (a) with a first-in-band top at the first cusp of a site $e$, exactly one hopping site $j\ne e$ and at least two helper hops, is at most
$$\phi^{(1)}\ \le\ C_7\ \hat\varepsilon\sum_{r\ne0}b'_r,\qquad b'_r=\min\Big(\Delta_s-\Delta_-,\ \frac{2x_UG_r}{(1-\kappa G_0)G_0}\Big),$$
$$C_7=\frac{228\,e^2\,\lambda^2\,e^{2\lambda(x_U+K_\gamma)}}{(1-e^{-1})^2}\Big(1+\frac{2x_U}{x_{\rm gap}}\Big)\frac{\varsigma_\kappa\,c_1}{\kappa+m^2}.$$
The motion launched through nuclei made of two or more own hops and no helper site is at most $C_7'\,\bar a\,\hat\varepsilon$, $C_7'=\frac{32\,e\,\lambda}{1-e^{-1}}(1+\frac{2x_U}{x_{\rm gap}})\frac{\varsigma_\kappa c_1}{\kappa+m^2}$. Both bounds are uniform in $m$ and $N$ and tend to 0 as $U\downarrow U_1$.

*Proof.* Theorem T$_n$ with $B=\mathrm{cl}(\{e,j\})$. Fix the distance $r$ of $j$ and $k=\ell_j\ge2$ (two hops need two short parabolas). *Class:* by Lemma W′ the first width of $j$ lies in an interval of length at most $\min(\Delta_s-\Delta_-,2\bar\iota_j/(1-\kappa G_0))\le(1+k)\,b'_r$, since $\bar\iota_j\le\frac{G_r}{G_0}x_U(1+k)$. *Ratio:* $\lambda(1+k)b'_re^{2\lambda(x_U+K_\gamma)}/(1-e^{-\lambda t_0})$ for that width, $\hat\varepsilon^{k-1}$ for the other short widths of $j$, the forest bound of 5.2 for the attached sites, $1/(1-e^{-\lambda t_0})$ for the top. *Rate:* at most $2\lambda v_d(1+2kx_U/x_{\rm gap})$ (gap lemma). *Pushes:* $\frac{\varsigma_\kappa}{m^2}c_1(1+2k)e^2$ after the sum over closures ($\|B_0\|\le1+2k$). The product of the three factors that grow with $k$ is at most $2(1+k)^3(1+2x_U/x_{\rm gap})$, and $\sum_{k\ge2}(1+k)^3\hat\varepsilon^{k-1}\le57\,\hat\varepsilon$ for $\hat\varepsilon\le\frac14$. The second statement is the same with $B=\mathrm{cl}(\{e\})$ and $h\ge2$ own hops: the first width of $e$ has ratio $\bar a$, its further own widths $\hat\varepsilon$ each, there is no window and no sum over positions, and $\sum_{h\ge2}(1+h)^2\hat\varepsilon^{h-1}\le16\,\hat\varepsilon$. $\sum_rb'_r\to0$ by the tail bound of the helpers note 4.3. $\square$

- Compared with Theorem 5 of the helpers note: no bound $\bar K$ on the kicks, any number of hops, the top long or short.
- With one helper hop the same proof gives $C\sum_rb'_r$, which Proposition M does not need.

## 6. Several helper sites (tasks 2 and 3)

### 6.1 Theorem 8: any fixed number of helper sites (derived)

**Theorem 8.** For every $k\ge2$ there is $C_k(U)$, independent of $m\le1$ and $N$, with $C_k(U)\to0$ as $U\downarrow U_1$, such that the triggers of kind (a) with a first-in-band top and exactly $k$ hopping sites (any number of hops) launch at most $C_k(U)$ per site and unit $w$.

*Derivation.* Order the hopping sites and $e$ around the ring and cut at the two largest gaps: this splits the hopping sites into $Y\not\ni e$ and $Z$, at mutual distance at least the second largest gap $s$. All cross terms of 3.3 are at most $\varpi=C(\sum_bk_b)^2\beta^{s}$. By the trichotomy one thin event holds; by (V$\alpha$) or (V$\beta$) it confines one redrawn width, given the others, to a set of length at most $C_k'\varpi$. In the ratio of Theorem T$_n$ that width contributes $\lambda C_k'\varpi\,e^{2\lambda(x_U+K_\gamma)}$ in place of $\bar a$; each of the other $k-1$ helper sites contributes $\bar a$; attached sites as in 5.2; rate and pushes as in 5.3, linear in $\sum k_b$. The number of positions of $k$ sites with second largest gap $s$ is at most $(2ks+1)^k$. So
$$C_k(U)\ \le\ C^k\,\bar a^{\,k-1}\sum_{s\ge1}(2ks+1)^k\min\big(\varepsilon,\ C_k'\beta^{s}\big),$$
finite, and small with $\varepsilon$. Not written: the choice among the finitely many nodes and edges in (V$\alpha$), (V$\beta$) (a factor at most $k\prod(k_b+1)$), and the case in which the thin event is $(\beta_Z)$ and falls on a width of the top site. $\square$

- **Where it stops.** Only one thin factor is used, for the largest cut. The sum over positions then costs $\sum_ss^k\beta^s\approx k!\,(\ln\frac1\beta)^{-k}$. So $C_k\lesssim k!\,(C\bar a)^{k-1}$: every term is finite and small, and the series over $k$ is not shown to converge.

### 6.2 (HV), the missing product (open; one link proved)

Call a **block** a maximal set of nucleus sites with all consecutive gaps below a fixed $R_0$. The trichotomy applies to every split of the blocks into two families, and gives a thin event of thickness $\propto\beta^{\rm distance}$ for each.

> **(HV)** There is $C$ such that, for a nucleus with blocks $b_0\ni e,b_1,\dots,b_p$ and consecutive gaps $s_1,\dots,s_p\ge R_0$ between blocks, the fresh measure of the redrawn widths compatible with it, uniformly in what is not redrawn, is at most $\prod_{\text{members}}(C\bar a)\ \prod_{i=1}^{p}\big(C\beta^{s_i/2}/\varepsilon\big)$.

- With (HV) the sum over nuclei is $\sum_p\big(C\bar a\sum_s\beta^{s/2}\big)^p$ times the sum over blocks, which converges for small $\varepsilon$: (CB$_K$) would follow for every $K$, with $\vartheta\to0$.
- **One link.** $p=1$ with a single helper site is Theorem 7 (**proved**). $p=1$ with a block of several sites follows from one use of the trichotomy and of 3.4, as in Theorem 8 (**derived**).
- **Derived for two single-hop helper sites far from each other and from $e$:** the three thin events are $c_{j_1}\in[0,\varpi_1]$, $c_{j_2}\in[0,\varpi_2]$ (Lemma W′) and one for the pair, of thickness $\varpi_{12}\propto$ the pair's interaction with $e$. When the pair event is $(\alpha)$, $E_Y$ has a derivative in $c_{j_1}$ bounded below once $2\kappa G_{j_1j_2}\Delta_s<\frac12(1-\kappa G_0)\Delta_-$, so the three events have measure at most $C\varpi_{12}\min(\varpi_1,\varpi_2)$, a sum of products over spanning trees of $\{e,j_1,j_2\}$. Summable.
- **What stops the general case.** Several thin events can fall on the same widths: for instance two of type $(\beta_Z)$ for two different far groups both constrain the pass height of the same remainder $Z$. Their intersection has measure the *minimum* of the two thicknesses, not the product, unless the far groups carry thin events of their own; in the examples I worked they do (their own energies must lie in $[0,\varpi)$ at the moment the remainder crosses), but I have no general argument. The widths with respect to which each event is transversal (a radial direction for $(\alpha)$, the crossed width for $(\beta)$) also need not be distinct.
- This is a statement about fresh exponential widths and the quadratic form (1.1) only.

## 7. Assembling (tasks 4 and 6)

### 7.1 Which triggers remain

By 1.2 only two kinds of triggers of kind (a) need a bound.

- **First-in-band top, two or more helper hops.** One hopping site (a helper site, or the top site through own hops): Theorem 7 (proved). Exactly $k$ hopping sites, $2\le k\le K$: Theorem 8 (derived). More than $K$ hopping sites: open.
- **Top not first in band.** The top cusp of $e$ is in band from another node $g'$ of the basin, so the top parabola is short, $e$ hops inside the basin, and $g'$ contains a hop of another site whose node is cheap relative to its kick on $e$ (the inequality of Lemma W′ for $g'$). These triggers have at least two short parabolas in play, one of them the top's own, which cannot be redrawn. Proposition T does not cover them. When the top edge leaves the state itself their activation volume is $s_1$ and they would be harmless in the friction sum, but I have the two sides of Proposition M only for first-in-band tops. **Open.**
- Short tops as such, and triggers of kind (b), need nothing (Proposition M; Proposition 2.2 of the step 5 note).

> **(CB$_K$)** There are $\eta_0>0$ and $\vartheta<1$ such that, for $U_1<U\le U_1(1+\eta_0)$ and all $m\le1$, $N$, the triggers of kind (a) whose top is not first in band, or whose nucleus has more than $K$ hopping sites, launch at most $\vartheta\,\frac{\kappa}{\kappa+m^2}a_U$ per site and unit $w$.

### 7.2 Theorem 9

**Theorem 9.** Cusp chain on a ring of $N$ sites, widths $\Delta_-+$ exponential of rate $\lambda$, $\kappa,c>0$, $0<m\le1$. Assume (CB$_1$). Let $\eta_1\le\eta_0$ be such that for $U_1<U\le U_1(1+\eta_1)$: (i) $\hat\varepsilon\le\frac14$; (ii) $8e^3\bar a\hat\varepsilon(r_2+1)\le1$; (iii) $C_7\hat\varepsilon\sum_{r\ne0}b'_r+C_7'\bar a\hat\varepsilon\le\frac12(1-\vartheta)\frac{\kappa a_U}{\kappa+m^2}$. Then on that window
$$\liminf_{\eta\downarrow0}\frac{f(U)-f(U+\eta)}{\eta}\ \ge\ \frac{G_0(\kappa+m^2)}{3x_U}\cdot\frac{(1-\vartheta)\,\kappa\,a_U}{2(\kappa+m^2)}\ =\ \frac{(1-\vartheta)\,\kappa\,G_0\,a_U}{6\,x_U}>0 ,$$
uniformly in $m$ and $N$: (H) on the window. **Proved**, given (CB$_1$). With (CB$_K$), $K\ge2$, in place of (CB$_1$) the same holds with $\sum_{k=2}^KC_k(U)$ added to the left side of (iii): **derived** (it uses Theorem 8).

All three conditions hold for $U$ close enough to $U_1$, because $\hat\varepsilon\to0$, $\sum_rb'_r\to0$, and $\bar a/\hat\varepsilon$, $C_7$, $C_7'$ stay bounded ($x_{\rm gap}\to x_{U_1}$). No condition on $\kappa G_0$ or on $\lambda\Delta_-$ is needed, but the window shrinks as $\lambda\Delta_-$ grows, through $e^{2\lambda(x_U+K_\gamma)}$.

*Proof and what it uses.*
1. $\phi_a\ge\frac{\kappa}{\kappa+m^2}a_U$: Proposition 2.2 of the step 5 note.
2. $\phi_a-\phi_{\le1}$ is the motion of the triggers of 7.1. Those with a first-in-band top, one hopping site and two or more helper hops: Theorem 7. The others have a top that is not first in band or at least two hopping sites: (CB$_1$).
3. Theorem 7 uses: Theorem T$_n$ (4.2); Lemma R$_n$ (4.1; projection lemma and submodularity of `conditioning_on_rest.md` and `hard_questions.md` 1.1, 1.5); Proposition T (2.2); Proposition 2.3 (1) of the step 5 note with Proposition S (2.1); Propositions B1 and B3 of the helpers note (factorisation of `hard_questions.md` 6.1; Lemma 1.1 of the step 5 note); Lemma W′ (3.2; Lemmas G, M, 6.2 and the cut identity of the step 5 note); the gap lemma (3.1); the closure (5.1, 5.2).
4. Proposition M (1.2), which uses Proposition 2.4 and the argument of Corollary 3.4 of the step 5 note and Proposition T. $\square$

### 7.3 Do I think (H) holds on the window?

Yes. Every mechanism I could find that puts many or distant sites into a nucleus needs one thin event per weakly coupled group (3.3), each of volume linear in the coupling (3.4), and the supremum over the surroundings costs a bounded factor per member (5.1). What is missing is bookkeeping of a known kind (a cluster expansion in which several constraints may fall on the same variables), plus the treatment of tops that are not first in band. I found no configuration that makes large nuclei cheap. I cannot exclude that (HV) fails in the form stated and holds only with a weaker product; (CB$_K$) needs much less than (HV).

### 7.4 Beyond the window, and beyond memoryless widths

- **All of $(U_1,4U_1]$.** The proof is perturbative in $\varepsilon e^{2\lambda(x_U+K_\gamma)}$. Away from $U_1$ one needs (HV) with a convergence condition at finite $\varepsilon$, as in Theorem 6.3 of `hard_questions.md`, and by Proposition M only a positive share of the motion through nuclei of bounded size, not a small remainder. Near $4U_1$ the gap $x_{\rm gap}$ closes and the factor $1/x^*$ returns; above $4U_1$ Lemma 1.1 fails and hops in band need not land beyond their cusp.
- **General landscapes.** Three things were used: the landscape ahead of the state is discrete data that is fresh given rest (factorisation); widths have a bounded hazard and mass above any seal (memorylessness gives exact cancellation for the top; a log-Lipschitz density gives two-sided factors); and a node is at rest above an explicit threshold in each width (Proposition B1). Lemma R itself needs only submodularity. For a smooth random potential there is no width to redraw: one would need a resampling of the landscape ahead of one site, conditioned on rest, with a comparison of the same kind, and a substitute for the seal.

## 8. Checks

`cb_checks.py`: rings of 5 and 6 sites, four parameter sets ($\kappa G_0$ from 0.37 to 0.77, $U/U_1$ from 1.6 to 3.5), 1600 triggers. Counterexample hunt only.

| Check | Cases | Failures |
|---|---|---|
| Lemma R$_n$ | 6400 (3200 with a moving first system) | 0; 649 with the push reduced to 2 % |
| gap lemma, nodes of basins at rest | 341 | 0 |
| Lemma W′, all triggers of kind (a) with helpers | 115 helper sites, 3 short tops | 0 |

The trichotomy, the volume bounds, the closure and the forest sum were not tested numerically.

## 9. Errors and limits

1. **(H) is not proved.** Theorem 9 is conditional on (CB$_1$): triggers with two or more hopping sites in the nucleus, or a top not first in band. For $K\ge2$ it also rests on Theorem 8, which is derived.
2. **Theorem 8 is a derivation.** The trichotomy and the two volume bounds are proved; their assembly into a ratio for Theorem T$_n$ is not written out, in particular the case $(\beta_Z)$ on a width of the top site and the uniformity of $\mu_n$ when the group is spread over more than half the ring.
3. **Tops not first in band** are described (7.1) and not bounded. I did not check how often they occur; the hunt of 3.2 met 3 short tops in 115.
4. **Proposition M, part (I),** is the proof of Corollary 3.4 of the step 5 note carried to any cusp and to short widths. I state the changes; I did not rewrite the Fatou argument. The exchange of the sum over cusps with the limit uses that the sum has finitely many non-zero terms for a given state.
5. **Proposition S** quotes the lattice property and the projection lemma for continuous heights from the archive. Step 2 uses that the largest width in a stretch of length $Y$ is $O(\ln Y)$ almost surely. The proposition is for fixed $N$ and $m$.
6. **Proposition T, step 1,** uses that the sealed state has finitely many jumps in a bounded interval of $w$; I argue it from Proposition S and did not write the measurability of the sealed objects.
7. **Constants** in Theorem 7 are crude and I did not optimise the numerical factors (228, 32, 57, 16) beyond the sums shown. The window $\eta_1$ is explicit through (i) to (iii) but I did not evaluate it for the archive's parameter sets; with $e^{2\lambda(x_U+K_\gamma)}$ it is narrow when $\lambda\Delta_-$ is not small.
8. **The closure** is defined with $\gamma_r=\beta^{r/2}$; other choices trade $K_\gamma$ against the weight of attachments. $K_\gamma$ is of order one, not small; only its boundedness is used.
9. **(HV)** may be false as stated; see 6.2, last points. I state it as the natural product form, not as a conjecture I have tested.
10. **Enumerations are small** and were run on the three lemmas only. A failure that needs a nucleus of four or more sites would not show.
11. **An error of mine, corrected while writing.** I first treated short tops as part of (CB) and tried to bound them by redrawing; the top's own width is fixed by the trigger and the event is a position window, statement (Z). The way out is Proposition M, which does not need them bounded.
12. **Read for this note:** the helpers note and the step 5 note in full; `conditioning_on_rest.md` Sections 2 to 4; `hard_questions.md` 6. No literature was consulted.

## 10. Files

In `/home/claude/work/lemma5c/`; run with `python3 -I`.

- `chain.py`: copy of the exact search of `work/lemma5b/chain.py`.
- `cb_checks.py` (output `cb_checks.out`): Section 8.
- `/home/claude/out/step5_CB_attempt.md`: this note.

Nothing in the archive, the uploads or the existing notes was changed.
