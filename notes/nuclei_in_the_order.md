# Nuclei in the order of configurations: bars as areas, what lies below a saddle, and the width estimate

28 November 2026. Written by Claude. Follows `conditioning_on_rest.md`, `hard_questions.md` and Lemma 1 of `sandwich_attempt.md`. This note contains no computation. Each statement is marked **exact**, **proved**, **derived**, **argued**, **quoted** or **open**. Nobody has checked this note.

## 0. Summary

| Statement | Status |
|---|---|
| **Bars are areas.** Cut the open chain at any bond. The left block and the right block each give a curve in the plane (position, tension). Stationary configurations are the intersections. The energy difference of two of them is the area enclosed by the two arcs between them, and it is the same at every bond (Proposition 1) | proved |
| That the whole filtered Morse complex equals the complex of the two curves | quoted from Floer theory for a compact base; not checked for ours |
| **Below a saddle.** Let $s$ be a stationary configuration with an unstable direction. Among the stationary configurations below $s$ there is a greatest one, $s^-$; among those above, a least one, $s^+$. Both are stable (Theorem 2) | proved. Strengthens Lemma 1 of `sandwich_attempt.md` |
| **The box.** Every configuration between $s^-$ and $s$, other than $s$, relaxes to $s^-$ at zero temperature (Theorem 4) | proved. An instance of the order-interval trichotomy of monotone dynamical systems |
| **A nucleus is a parked part plus an atom**: $s-u=(s^--u)+(s-s^-)$, with $s^-$ a stable state between the state $u$ and the saddle (Corollary 3) | proved, given that the top of the pass is a stationary point (derived) |
| **No lower ground under an atom.** In the box between $s^-$ and $s$ every configuration has energy above $E(s^-)$, whether or not it can be reached below $\Gamma$. No part of an atom holds itself: every block of it, with its outside held at the state, is pushed back somewhere (Corollary 5) | proved |
| **Space as time.** Ahead of a state the stationary configurations are the orbits of independent area-preserving maps that fix the origin, one per site (Proposition 6) | exact; their law is that of `conditioning_on_rest.md` |
| **Blocks.** If an atom is at least $h$ high on disjoint blocks $I_1,\dots,I_r$, each block has no lower ground of its own below $h$. These are events on separate blocks, so under any law with independent sites the probability is a product. There is no sum over shapes (Proposition 7) | proved |
| **The width estimate** | **not reached.** Conditioning on rest favours exactly the events in that product, so the product is a lower bound under the true law, not an upper one. The estimate is reduced to statement (W) of Section 6 | open |
| "A nucleus is a first intersection of the two curves", as I wrote in my last message | **wrong as stated**; corrected in Section 3.3 |

**In one sentence.** A nucleus sits in a box that relaxes entirely to the state and contains no lower ground, and that is a strong restriction in a driven landscape, where lower ground is everywhere behind high passes; turning it into a width bound needs one statement about the landscape conditioned on rest, which I could not prove.

## 1. Setting

An open chain of $N\ge2$ sites with continuous heights,
$$E(u)=\sum_{k=1}^{N}V_k(u_k)+\frac c2\sum_{k=1}^{N-1}(u_{k+1}-u_k)^2,\qquad c>0 .$$
The well and the drive are part of $V_k$: $V_k(y)=(\text{pinning})+\frac{m^2}2(y-w)^2$.

**Assumptions.** (A1) Each $V_k$ is twice continuously differentiable. (A2) $V_k(y)\ge\alpha y^2-\beta$ with $\alpha>0$, so sets of bounded energy are bounded. (A3) Stationary configurations are isolated.

**Notation.** $F_k(x)=-\partial E/\partial x_k=c\,(x_{k+1}+x_{k-1}-2x_k)-V_k'(x_k)$, where a missing neighbour at an end is replaced by $x_k$. Zero-temperature dynamics is $\dot x=F(x)$; $\Phi_t$ is its flow. $x\le y$ means $x_k\le y_k$ at every site; $x<y$ means $x_k<y_k$ at every site. The box $[x,y]$ is the set of $v$ with $x\le v\le y$. A configuration is **pushed forward everywhere** if $F(x)\ge0$ and **pushed back everywhere** if $F(x)\le0$. $H(x)$ is the Hessian of $E$: diagonal entries $V_k''(x_k)+c\,n_k$ with $n_k$ the number of neighbours, off-diagonal entries $-c$ between neighbours.

**Facts used.**

- **(M) Comparison (quoted; Kamke, Hirsch).** If $x\le y$ then $\Phi_t(x)\le\Phi_t(y)$ for $t\ge0$. If $F(x)\ge0$ then $t\mapsto\Phi_t(x)$ is non-decreasing; if $F(x)\le0$ it is non-increasing.
- **(C) Convergence (quoted).** By (A2) and (A3) every solution converges to a stationary configuration as $t\to\infty$, and $E$ decreases strictly along any non-constant solution.
- **(P) Perron–Frobenius (quoted).** The lowest eigenvalue $\mu_0(x)$ of $H(x)$ is simple and has an eigenvector $e$ with $e_k>0$ at every site.
- **(S) Stationary configurations are strictly ordered (proved).** If $a\le b$ are stationary and $a\ne b$, then $a<b$.

*Proof of (S).* Let $d=b-a\ge0$. Subtracting the two balance equations gives $c\,(d_{k+1}+d_{k-1}-2d_k)=V_k'(b_k)-V_k'(a_k)$. If $d_k=0$ the right side vanishes, so $d_{k+1}+d_{k-1}=0$, and both vanish since they are non-negative. Then $d=0$ along the whole chain. $\square$

**Lemma L (no one-sided approach to an unstable point; proved).** Let $p$ be stationary with $\mu_0(p)<0$. There is no solution $x(t)$ with $x(t)\le p$, $x(t)\ne p$ and $x(t)\to p$. The same holds with $x(t)\ge p$.

*Proof.* Let $d=p-x\ge0$. Then $\dot d=-A(t)\,d$ with $A(t)=\int_0^1H(p-\theta d(t))\,d\theta$. $A(t)-H(p)$ is diagonal with entries $\eta_k(t)\to0$. Let $e>0$ be the eigenvector of (P) and $\ell=\langle e,d\rangle$. Since $d\ge0$ and $d\ne0$, $\ell>0$. As $A$ is symmetric,
$$\dot\ell=-\langle Ae,d\rangle=-\mu_0\,\ell-\sum_k\eta_k\,e_k\,d_k\ \ge\ \big(|\mu_0|-\max_k|\eta_k(t)|\big)\,\ell .$$
For large $t$ the bracket is at least $|\mu_0|/2$, so $\ell$ increases, against $\ell\to0$. The case $x\ge p$ is the same with $d=x-p$. $\square$

## 2. Bars are areas

**Tensions.** For a configuration $u$ put $p_k=c\,(u_{k+1}-u_k)$ for $1\le k\le N-1$, the tension of bond $k$, and $p_0=p_N=0$. Site $k$ is in balance when $p_k-p_{k-1}=V_k'(u_k)$.

**Planes and maps.** Let $P_k$ be the plane with coordinates $(q,p)=(u_k,p_k)$. Define $T_k:P_{k-1}\to P_k$ by
$$q'=q+p/c,\qquad p'=p+V_k'(q').$$
For $k=1$ the convention is that the point $(q,0)$ of $P_0$ stands for $u_1=q$. Each $T_k$ is a shear along $q$ followed by a shear along $p$, so it is an area-preserving diffeomorphism.

**The two curves at bond $k$.**

- $\Lambda^L_k=T_k\circ\dots\circ T_1(\{p=0\})\subset P_k$: the pairs $(u_k,p_k)$ for which sites $1,\dots,k$ can all be in balance. It is the force–displacement curve of the left block, with all its branches, stable or not.
- $\Lambda^R_k=(T_N\circ\dots\circ T_{k+1})^{-1}(\{p=0\})\subset P_k$: the pairs from which sites $k+1,\dots,N$ can all be in balance, ending with $p_N=0$.

Both are embedded curves, as images of a line under diffeomorphisms.

**Proposition 1 (proved).**

1. Stationary configurations of $E$ correspond one to one to the points of $\Lambda^L_k\cap\Lambda^R_k$, for every $k$.
2. For two stationary configurations $a$, $b$ with points $z_a$, $z_b$,
$$E(b)-E(a)=\int_{\Lambda^L_k:\,z_a\to z_b}p\,dq-\int_{\Lambda^R_k:\,z_a\to z_b}p\,dq ,$$
the integral of $p\,dq$ around the loop made of the two arcs. When the loop is simple this is, up to sign, the area it encloses.
3. $T_{k+1}$ carries $\Lambda^L_k$, $\Lambda^R_k$ and their intersections to those of bond $k+1$, and preserves the loop integral. So the same area is seen at every bond.

*Proof.* (1) A point of both curves is a pair $(u_k,p_k)$ that extends to the left and to the right with every site in balance and $p_0=p_N=0$; that is a stationary configuration, and conversely.

(2) On $\Lambda^L_k$, parametrised by $u_1$, let $S^L$ be the energy of the left block, $\sum_{j\le k}V_j(u_j)+\frac c2\sum_{j<k}(u_{j+1}-u_j)^2$. Its derivative with respect to $u_j$ is $V_j'+p_{j-1}-p_j=0$ for $j<k$, and $V_k'(u_k)+p_{k-1}=p_k$ for $j=k$. So $dS^L=p_k\,du_k$ along the curve. On $\Lambda^R_k$ let $S^R$ be the energy of bond $k$ and of the right block. The same computation gives $dS^R=-p_k\,du_k$. At an intersection $E=S^L+S^R$. Subtract the values at $z_a$ and $z_b$.

(3) The first statement is the definition of the curves. For the second, $p'\,dq'-p\,dq=d\big(p^2/2c+V_{k+1}(q')\big)$ is exact, so loop integrals are preserved. $\square$

**Remarks.**

- For one site the left curve is the graph of the force and the right curve is the axis: energy differences are areas between the force and its zero level, as in `brownian_force_gamma.md`. Proposition 1 is the same statement for a chain, with the graph of the force replaced by the response curve of a block.
- This is why blocks compose here: adding a site applies one map to the curve. What is carried from block to block is the whole curve with its unstable branches, not a function.
- **Quoted, not proved.** In Floer theory the energy levels of a generating function and the action levels of the corresponding complex agree (Milinković and Oh, for a compact base), and for two curves on a surface the complex counts the lunes between intersection points (de Silva, Robbin and Salamon, for closed loops). If both carry over to lines in the plane, the bars of the landscape are exactly areas of lunes. I use only Proposition 1 below.

## 3. What lies below a saddle

### 3.1 The theorem

**Theorem 2 (proved).** Let $s$ be a stationary configuration with $\mu_0(s)<0$.

1. Among the stationary configurations $w\le s$, $w\ne s$, there is a greatest one, $s^-$, and $s^-<s$.
2. $\mu_0(s^-)\ge0$: the configuration $s^-$ is stable, strictly so if it is non-degenerate.
3. Symmetrically there is a least stationary configuration $s^+$ above $s$, with $s<s^+$ and $\mu_0(s^+)\ge0$.

*Proof.* Let $e>0$ be the eigenvector of (P) at $s$ and $x^\varepsilon=s-\varepsilon e$. Then $F(x^\varepsilon)=\varepsilon\mu_0e+o(\varepsilon)$, which is negative at every site for small $\varepsilon$, because $\min_ke_k>0$. By (M) the solution from $x^\varepsilon$ is non-increasing, and by (C) it converges to a stationary $s^-_\varepsilon\le x^\varepsilon<s$.

If $\varepsilon'<\varepsilon$ then $x^{\varepsilon'}\ge x^\varepsilon$ and so $s^-_{\varepsilon'}\ge s^-_\varepsilon$. These limits lie in a bounded box and are isolated, so they take finitely many values; a monotone family with finitely many values is constant for small $\varepsilon$. Call that value $s^-$.

Let $w\le s$ be stationary, $w\ne s$. By (S), $w<s$, hence $w\le x^\varepsilon$ for small $\varepsilon$. By (M), $w=\Phi_t(w)\le\Phi_t(x^\varepsilon)\to s^-$. So $w\le s^-$, which proves (1).

For (2): the solution from $x^\varepsilon$ stays above $s^-$, is never equal to it, and converges to it. By Lemma L this is impossible if $\mu_0(s^-)<0$. (3) is the mirror image. $\square$

**Relation to what was known.** Lemma 1 of `sandwich_attempt.md` says $b^-\le s\le b^+$ for the two minima joined by a saddle. Theorem 2 adds that $b^-=s^-$ is the *greatest* stationary configuration below the saddle and $b^+=s^+$ the *least* above it: every stationary configuration below the saddle is below the state it falls back to.

### 3.2 A nucleus is a parked part plus an atom

Call an unstable stationary configuration $s$ an **atom over** the stable state $s^-$, and $s-s^-$ its displacement.

**Lemma (derived).** At a trigger of kind (a) the top of the pass is a stationary configuration $s$ of $E$ with $s>u$, where $u$ is the state. As the top of a pass it has an unstable direction, generically exactly one.

*Argument.* The rule only allows paths ahead of $u$, so the top of the lowest pass is a critical point of $E$ on the cone $\{v\ge u\}$: $F_k=0$ where $v_k>u_k$ and $F_k\le0$ where $v_k=u_k$. If $v_k=u_k$ and a neighbour is strictly ahead, then by the balance at $u$, $F_k(v)=c\sum_{\text{neighbours}}(v_j-u_j)>0$, a contradiction. So $v>u$ at every site and $v$ is stationary. I take the existence of that critical point from the mountain-pass theorem and have not written it out; hence "derived".

**Corollary 3 (proved, given the lemma).** With $s$ the top of the pass and $\sigma=s-u$ the nucleus,
$$u\ \le\ s^-<s,\qquad \sigma=(s^--u)+(s-s^-).$$
$s^-$ is a stable state. The first part is a parked piece: a stable configuration ahead of the state. The second is an atom. For a simple pass, $s^-=u$ and the nucleus is an atom.

*Proof.* $u$ is stationary and below $s$, so $u\le s^-$ by Theorem 2. $\square$

### 3.3 Correction to my last message

I wrote that a nucleus is "a first intersection of the left curve with the right curve". Along the left curve the intersections are ordered by the displacement of site 1, the left end. The first one after the state is an atom, but it is the atom with the smallest displacement at the left end, which says nothing about its energy. The right notion is the one above: an atom, with nothing stationary between it and its state. The claim that the estimate reduces to "one chain in the plane" is withdrawn with it; Section 6 says what replaces it.

## 4. The box below a saddle

**Theorem 4 (proved).** Let $s$ be stationary with $\mu_0(s)<0$. For every $v$ with $s^-\le v\le s$ and $v\ne s$,
$$\Phi_t(v)\to s^-\quad(t\to\infty).$$
Symmetrically, every $v\ne s$ in $[s,s^+]$ relaxes to $s^+$.

*Proof.* By (M), $s^-\le\Phi_t(v)\le s$. By (C) the solution converges to a stationary configuration in $[s^-,s]$. By Theorem 2 a stationary $w\le s$, $w\ne s$, satisfies $w\le s^-$, so the only stationary configurations in the box are $s^-$ and $s$. The limit is not $s$, by Lemma L, since the solution stays below $s$ and never equals it. $\square$

Results of this kind are known for strongly monotone systems as the order-interval trichotomy (Dancer and Hess 1991): with no fixed point strictly inside an order interval, its interior lies in the basin of one end. Here the unstable direction decides which end, and the whole box except the corner $s$ is included.

**Corollary 5 (proved).** Let $s$ be an atom over $u=s^-$ and $\sigma=s-u$.

(a) **No lower ground in the box.** $E(v)>E(u)$ for every $v\in[u,s]$, $v\ne u$. This holds whether or not $v$ can be reached from $u$ below any given height.

(b) **Nothing in the box is pushed forward everywhere.** If $v\in[u,s]$ and $F(v)\ge0$, then $v=u$ or $v=s$.

(c) **No block of an atom holds itself.** Let $I$ be a set of sites, not all of them, and $0\le y\le\sigma$ on $I$, $y\ne0$. In the configuration that equals $u+y$ on $I$ and $u$ elsewhere, at least one site of $I$ is pushed back. In particular the block $I$, with its outside held at the state, has no stationary configuration in that box other than the state.

(d) **Each site is before its own turning point.** Let $e_k(y)=E(u+y\,\mathbf 1_k)-E(u)$ be the energy of moving site $k$ alone. Then $e_k'(y)>0$ for $0<y\le\sigma_k$.

*Proof.* (a) For $v\ne s$ the solution from $v$ converges to $u$ (Theorem 4) and the energy decreases strictly along it. For $v=s$, with $e$ as in Theorem 2, $E(s)>E(s-\varepsilon e)>E(u)$ for small $\varepsilon$, the first because $\mu_0(s)<0$. (b) If $F(v)\ge0$ the solution from $v$ is non-decreasing, so $v\le\Phi_t(v)\to u\le v$ when $v\ne s$; hence $v=u$. (c) Outside $I$ the forces in that configuration are $c$ times a sum of displacements of neighbours, hence non-negative. The configuration is in the box and is neither $u$ nor $s$. By (b) some force is negative, and it must be at a site of $I$. (d) is (c) for $I=\{k\}$: the force on site $k$ is $-e_k'(y)$. $\square$

**Check against the cusp chain.** Near threshold the saddle is one site at its cusp with the elastic response of the rest (`cusp_chain_proofs.md`, Lemma 1). There $s^-$ is the state, the site at the cusp has not passed the top of its bare energy, and no block holds itself. The cusp potential is not smooth, so this is a consistency check and not a case of the corollary.

**What (a) says physically.** A driven line always has lower ground ahead; being at rest at level $\Gamma$ means that it lies behind passes higher than $\Gamma$. Statement (a) says that none of it lies under an atom, reachable or not. So an atom has to fit below every configuration of lower energy: for every $g\ge u$ with $E(g)<E(u)$ there is a site where the atom is lower than $g$.

## 5. Space as time

Fix a stationary state $u$ and write a configuration as $u+\delta$. By the balance at $u$,
$$E(u+\delta)-E(u)=\sum_k\Big[W_k(\delta_k)+\frac c2(\delta_{k+1}-\delta_k)^2\Big],\qquad W_k(y)=V_k(u_k+y)-V_k(u_k)-V_k'(u_k)\,y ,$$
and $X_k=W_k'$ is the restoring force of site $k$ relative to the state, with $X_k(0)=0$.

**Proposition 6 (exact).**

1. Stationary configurations correspond to the solutions of $c\,(\delta_{k+1}+\delta_{k-1}-2\delta_k)=X_k(\delta_k)$, that is, to the orbits of the maps $G_k:(\delta_{k-1},\pi_{k-1})\mapsto(\delta_k,\pi_k)$, $\delta_k=\delta_{k-1}+\pi_{k-1}/c$, $\pi_k=\pi_{k-1}+X_k(\delta_k)$, that start and end with zero tension. Each $G_k$ is area-preserving and fixes the origin, which is the state.
2. $G_k$ involves the landscape of site $k$ only. The left curve at bond $k$ is a function of $X_1,\dots,X_k$ and the right curve of $X_{k+1},\dots,X_N$.
3. Under any law for which the $X_k$ are independent between sites, the two curves at a bond are independent.

*Proof.* $G_k$ is $T_k$ of Section 2 written relative to the orbit of the state. $\square$

**The law.** On a height grid, `conditioning_on_rest.md` (Corollary 6) gives the law of the landscape ahead of the state at a fixed well position: independent between sites, conditioned on the single event that the state is at rest. For continuous heights this is known only as a limit. Under that law the two curves of (3) are not independent: rest couples them.

**What this gives and does not give.** It supplies an order in which the landscape is revealed, site by site, in which every stationary configuration is an orbit that visits the sites in turn. It does not make the orbit of a given saddle a Markov chain: that orbit is fixed by conditions at both ends.

## 6. The width estimate

### 6.1 The statement wanted

*An atom over a state at rest, of energy at most $\Gamma$ above it, is at least $h$ high on $r$ disjoint blocks of $\ell_0$ sites with probability at most $C\rho^{\,r}$, with $\ell_0$, $h$, $C$ and $\rho<1$ independent of $N$ and $m$.*

Together with a bound on the parked part and on the height, this is the conjecture of `the_gap.md` in a form that does not mention the avalanche.

### 6.2 What the box gives

For a set of sites $I$ and $h>0$ let $\mathrm{Pos}_I(h)$ be the event that the block $I$, with its outside held at the state, has no lower ground below height $h$:
$$\sum_{k\in I}W_k(y_k)+\frac c2\sum_{\text{bonds inside }I}(y_{k+1}-y_k)^2+\frac c2\sum_{\text{bonds leaving }I}y_k^2\ >0\qquad\text{for all }y\in[0,h]^I,\ y\ne0 .$$
It is determined by the landscape of the sites of $I$ at heights up to $h$ above the state.

**Proposition 7 (proved).** If $s$ is an atom over the state and $s_k-u_k\ge h$ for all $k\in I$, then $\mathrm{Pos}_I(h)$ holds. Hence, for disjoint $I_1,\dots,I_r$,
$$\{\text{some atom over the state is at least }h\text{ high on every }I_i\}\subset\bigcap_i\mathrm{Pos}_{I_i}(h),$$
and under any law for which the $X_k$ are independent between sites,
$$P(\text{such an atom exists})\le\prod_iP\big(\mathrm{Pos}_{I_i}(h)\big).$$

*Proof.* For $y\in[0,h]^I$ the configuration equal to $u+y$ on $I$ and $u$ elsewhere lies in the box $[u,s]$, and the displayed sum is its energy above the state. Corollary 5(a). The events for disjoint blocks involve disjoint sets of sites. $\square$

The left side is an event about the existence of *some* atom. No sum over the shapes of atoms enters, which is where counting arguments lost an exponential factor.

### 6.3 Why this is not yet the estimate

1. **The inequality turns round under rest.** The law ahead of a state is the free law conditioned on rest. Rest is an increasing event in the restoring forces $X$, and so is every $\mathrm{Pos}_I(h)$. By the Harris inequality $P(\bigcap_i\mathrm{Pos}_{I_i}\mid\text{rest})\ge\prod_iP_0(\mathrm{Pos}_{I_i})$. The product is a lower bound under the true law.
2. **For Brownian forces the free probability is zero.** A fresh Brownian force turns forward at once, so $P_0(\mathrm{Pos}_I(h))=0$ for every block and every $h$. Whatever probability these events have comes entirely from the conditioning.
3. **The unseen part of the landscape does not help.** Above the heights that the basin reaches, the landscape is fresh, and lower ground could be found there with a probability that does not depend on rest. But the saddle of a pass at height $\Gamma$ lies on the edge of the basin, so the box under it lies entirely in the part of the landscape that rest has conditioned.

### 6.4 The reduced statement

**(W) (open).** There are $\ell_0$, $h$ and $\rho<1$, independent of $N$ and $m$, such that for every block $I$ of $\ell_0$ sites
$$P\big(\mathrm{Pos}_I(h)\ \big|\ \text{rest, and the landscape of all sites outside }I\big)\le\rho .$$

**(W) implies the estimate of 6.1 (derived).** For disjoint blocks, $\mathrm{Pos}_{I_2},\dots,\mathrm{Pos}_{I_r}$ are functions of the landscape outside $I_1$. Conditioning on that landscape and using (W) for $I_1$ gives $P(\bigcap_{i\le r}\mathrm{Pos}_{I_i}\mid\text{rest})\le\rho\,P(\bigcap_{2\le i\le r}\mathrm{Pos}_{I_i}\mid\text{rest})$, and by induction $\rho^{\,r}$. Proposition 7 then bounds the atoms.

**What (W) says.** Given that the line is at rest, and whatever the landscape elsewhere, a block of $\ell_0$ sites has, with probability at least $1-\rho$, a configuration of its own, below height $h$ and with its outside held at the state, whose energy is below that of the state. By rest that configuration lies behind a pass higher than $\Gamma$.

**Why I expect it to be true (argued).** In a driven state the pinning force at the state holds the line back, and ahead of the state it returns to its typical value. So advancing a block of $\ell$ sites by $h$ gains an energy proportional to $\ell h$ from the drive and costs about $c\,h^2$ at its two ends, apart from the fluctuating part of the pinning. For blocks longer than the nucleus scale the gain wins on average, and the pinning energy of such a block fluctuates by much more than $\Gamma$. So in a state at rest a long block typically has lower ground of its own behind high passes. This is the picture in which creep exists at all. In the companion's language, a wide nucleus would be a wall pair with a stretch between them that neither wall can cross without being pinned; (W) says that pinning sites for the walls are present with a density that rest does not remove.

**Why I could not prove it.** It is a lower bound on the probability of a decreasing event under a measure conditioned on an increasing one, inside the region that the conditioning touches. That is Problem A of the companion note once more, now for the event "the block has lower ground of its own" in place of "the basin crosses a slab". The sealing argument of `hard_questions.md` (Theorem 2.3) controls how high the basin reaches; it does not show that lower ground survives below that height.

### 6.5 What is left besides (W)

- **The parked part** $s^--u$ of a nucleus. It is a stable state inside the basin, of energy between that of the state and $\Gamma$ above it. Its volume needs its own bound. The example of `hard_questions.md` (4.2), where a neighbour runs far ahead before a strong block is crossed, looks to me like a large parked part with a small atom on top; I have not verified that on the instance, which is on a grid.
- **Low, long tails.** Proposition 7 controls the part of an atom above a height $h$. Below $h$ the atom follows the linear response of the state; an exponential decay there would follow from hyperbolicity of the state's orbit, which is proved for ground states of randomly kicked systems (Khanin and Zhang) and not for states at rest.
- **Brownian forces.** They are not twice differentiable. Sections 3 and 4 are for smooth landscapes; the grid versions of order arguments are in `conditioning_on_rest.md`.

## 7. Errors and limits

1. **Smooth landscapes, open chain.** (A1) excludes Brownian forces and the cusp chain; I expect Theorems 2 and 4 to survive as limits but have not shown it. A ring changes Section 2 (fixed points of a map in place of two curves) and nothing in Sections 3 and 4.
2. **Quoted facts.** Comparison, convergence and Perron–Frobenius are standard and not reproved. The mountain-pass step in 3.2 is not written out.
3. **Isolated stationary configurations** are assumed. They are generic for smooth landscapes.
4. **Section 6 does not prove locality.** Proposition 7 is exact, but its probabilistic use rests on (W), which is open. The argument for (W) in 6.4 is physical.
5. **Novelty.** Theorem 4 is close to known results on monotone systems; I have not searched for Theorem 2 or Corollary 5 in the literature on Frenkel–Kontorova chains, where I would expect them. Their use for nuclei is what I am adding.
6. I have not verified the hypotheses of the two Floer-theoretic results quoted in Section 2 for non-compact curves.

## Files

None. Nothing in the archive was changed.
