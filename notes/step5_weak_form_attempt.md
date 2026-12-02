# Step 5, weak form: the two derivative formulas, a surgery lemma, and what remains

29 November 2026. Written by Claude (subagent). Nobody has checked this note.

The task was to prove, or to show exactly why one cannot yet prove, statement (H): $-\partial f/\partial\Gamma\ge\kappa>0$ uniformly in $m$ and $N$, by a differential inequality of Aizenman–Grimmett type between the derivative of the force in $\Gamma$ and its derivative in $w$ (`literature_approaches.md` 2.2), first on the cusp chain with memoryless spacings above $U_1$.

**Result in one paragraph.** (H) is **not proved** above $U_1$. The surgery works for the measure and fails for the weight: sealing keeps the state at rest, the pass rises by an explicit amount, and a compact trigger can be produced at the same well position at an explicit cost in probability; but the avalanche that the compact trigger launches is not comparable to the original one, pathwise (counterexample: 110.6 against 2.07), and I have no bound in the mean. What is proved is a set of exact tools and a reduction of (H) to one inequality with no activation volume in it: a positive share of the motion is launched by *simple* triggers (one site crossing a long parabola with no helper). A second reduction puts the same question at zero temperature.

Each statement is marked **exact**, **proved**, **derived** (a derivation with steps not written out), **argued**, **refuted**, **open**. **Checked** means exact enumeration on small rings; it is used only to hunt for counterexamples and is not evidence for (H). Nothing here is a simulation of (H).

**Label clash.** "(W)" is $\mathbb E[S^\ddagger\mid S]\le KS_\Gamma$ in `hard_questions.md` 5.4 and a block statement about lower ground in `nuclei_in_the_order.md` 6.4. I write (W-hq) and (W-nuc) for these and use neither as a label of my own.

## 0. Summary

| # | Statement | Status |
|---|---|---|
| 1 | **Lemma G.** For the cusp chain the rule is an exact minimax problem on the graph of hop vectors ahead of the state, with explicit edge weights | proved (1.3) |
| 2 | **Lemma M.** For any submodular energy: if a configuration has an escape, it has an escape along which no site ever moves back, with no higher energies and an end that is no lower in position and no higher in energy | proved (1.4); checked, 51 200 cases |
| 3 | $w$-derivative: $\sum_iS_i=NW\kappa/(\kappa+m^2)$ over all triggers. Local form: advancing the well at one site by $\delta$ produces a mean total displacement $\delta$, at every level and every $\delta$. Mean response to a kick shaped like a hop of width $\Delta$: at most $\kappa\Delta/m^2$ | exact, given stationarity and finite means (2.1); identity checked numerically |
| 4 | A trigger of kind (b) moves the state inside its own basin, by hops over short parabolas only. So the activated share of the motion is at least $\frac{\kappa}{\kappa+m^2}\,\mathbb E[\Delta;\Delta>\Delta_s]/\mathbb E\Delta$: **$\phi$ is bounded below**, uniformly in $m$, $N$ | proved (2.1) |
| 5 | $\Gamma$-derivative: $f(U)-f(U')=\frac{m^2}N\mathbb E\,|R^{U'}_w(q_U)-q_U|$ exactly; friction identity as a lower bound | exact; derived (2.2) |
| 6 | (H) follows from "a share $p$ of the motion has $S^\ddagger\le K$"; converse given $S^\ddagger\ge s_0$; (H) is the same as $\mathbb E_{\rm fix}[SS^\ddagger\mid H=\Gamma]\le K\,\mathbb E_{\rm fix}[S\mid H=\Gamma]$ | proved; last form derived (2.3) |
| 7 | For $U_1<U\le4U_1$: every activated trigger has $S^\ddagger\ge s_1$, with equality only without helpers; $\phi_{\rm simple}/s_1\le-\partial_Uf\le\phi_a/s_1$ | first part proved; lower bound proved in the form of Corollary 3.4; upper bound derived (1.6, 3) |
| 8 | **Russo-type formula.** A site whose first parabola is long is at rest exactly beyond a threshold $\theta_k$ that does not involve its own widths; its excess is exponential and independent of everything else; the surface measure at a trigger is the bulk measure with one cusp pulled back | proved (3); checked, 9674 cases |
| 9 | Sandwich: $f_0-(\kappa+m^2)x_U\le f(U,m)\le f^{\mathcal T_U}(m)\le f_0-(\kappa+m^2)x_{U_1}$. (H) on every window that reaches below $U_1$ | proved (5.3) |
| 10 | Surgery (a): sealing keeps rest. "Lowering keeps rest": false. Lengthening a width by less than a seal: energies move either way; no loss of rest found; not decided | proved; refuted; open (4.2) |
| 11 | Surgery (b): sealing all helpers raises the pass by exactly $\eta=\Theta(2x_U+\Theta)/2G_0$, $\Theta\le$ the helpers' kick on the top site | proved (4.3) |
| 12 | Surgery (c): the sealed pass fires after $\Theta/v_d=\Theta(\kappa+m^2)/m^2$ in $w$. In that time every site advances by the same amount on average. As a route to a compact trigger at nearly the same $w$: fails | arithmetic proved; route refuted (4.4) |
| 13 | Surgery (c'): seal, then pull the cusp of the top site back: a simple trigger at the same $w$, same state | proved (4.4) |
| 14 | Surgery (d): the compact trigger launches a comparable avalanche. Pathwise: false. In the mean: open. What order gives: comparison in positions; a push of the well dominates a pulled cusp; all bounds go the wrong way | refuted; open; lemmas proved (4.5) |
| 15 | Surgery (e): Jacobian one, cost $e^{-\lambda(\text{lengthening})}$ per sealed site, gain $e^{2\lambda\Theta}$ at the top site. Boundedly many-to-one: false. Summable cost: argued. All of it only for weights that do not depend on the sealed widths | proved; refuted; argued (4.6) |
| 16 | (H) on $[U_1,U]$ follows from a zero-temperature statement (Z): in a threshold automaton, avalanches seeded at long parabolas carry a share of the motion bounded below | derived (5.3) |
| 17 | One particle, Brownian force: beyond the saddle the landscape is independent of the nucleus (given the overshoot on a grid). Hence $-\partial_\Gamma f\ge\phi_a/\langle S^\ddagger\rangle_{\rm trig}$: no weighting by $S$ is left. Uniformity in $m$ by scaling, given tightness of the nucleus | proved on the grid; derived; tightness argued (6) |
| 18 | Fully connected cusp chain: (H) holds for a trivial reason (the launching sites are exchangeable) | derived (7.2) |
| 19 | **(H) for the cusp chain, $U_1<U\le U_*$** | **open.** Reduced to (S1) of 5.2, or to (Z) |

## 1. Setting

### 1.1 Model and notation

The cusp chain of `cusp_chain_proofs.md` with the spacings of `hard_questions.md` Section 6.

- $N$ sites on a ring, $E_w(u)=\sum_iV_i(u_i)+\frac c2\sum_i(u_{i+1}-u_i)^2+\frac{m^2}2\sum_i(u_i-w)^2$, $V_i(u)=\frac\kappa2\min_l(u-a_{i,l})^2$.
- **Widths** $\Delta_{i,l}=a_{i,l+1}-a_{i,l}=\Delta_-+$ an exponential of rate $\lambda$, independent. Cusps $b_{i,l}$ are midpoints.
- A **node** is a hop vector $n=(n_i)$. $E_n(u)$ is the quadratic obtained by giving site $i$ the parabola $n_i$ everywhere. $H=(\kappa+m^2)+c\Lambda$ ($\Lambda$ the lattice Laplacian, $(\Lambda u)_i=2u_i-u_{i+1}-u_{i-1}$), $G=H^{-1}$, $G_{ij}>0$, $G_{ii}=G_0$, $\sum_jG_{ij}=1/(\kappa+m^2)$. Minimum of $E_n$: $u^*(n)=G(\kappa a(n)+m^2w)$, value $E^*(n)$.
- **Position** of site $j$ at node $n$: $p_j(n)=u^*_j(n)-a_{j,n_j}$ (written $d_j$ at the state). **Margin**: $x_j(n)=\frac12\Delta_{j,n_j}-p_j(n)$.
- $v_d=m^2/(\kappa+m^2)$. $x_U=\sqrt{2G_0U}$. $U_1=\frac18\kappa^2G_0\Delta_-^2$, so $x_{U_1}=\frac12\kappa G_0\Delta_-$. $\Delta_s=2x_U/\kappa G_0=\Delta_-\sqrt{U/U_1}$. A parabola is **short** if $\Delta\le\Delta_s$, **long** otherwise. $\varepsilon=1-e^{-\lambda(\Delta_s-\Delta_-)}$ is the chance that a parabola is short. $s_1=x_U/(G_0(\kappa+m^2))$.
- **Hop formulas** (`cusp_chain_proofs.md` Section 2, exact). $u^*(n+e_j)=u^*(n)+\kappa\Delta\,Ge_j$; $E^*(n+e_j)-E^*(n)=\kappa\Delta\,(x_j-\frac12\kappa G_0\Delta)$; minimum of $E_n$ on the plane $u_j=b_{j,n_j}$: $E^*(n)+x_j^2/2G_0$. With $D_j$ the total width hopped by site $j$ between the state $n$ and a node $g\ge n$:
$$E^*(g)-E^*(n)=-\kappa\,D\!\cdot\! d+\tfrac\kappa2|D|^2-\tfrac{\kappa^2}2D^TGD,\qquad p(g)=d+\kappa GD-D.\tag{1.1}$$
So, given the widths ahead, everything ahead of a state is a function of its positions $d$. Advancing the well by $dw$ adds $v_d\,dw$ to every position.

### 1.2 The rule, triggers

As in the brief and in `the_gap.md`, with level $U$ in place of $\Gamma$. A configuration is **at rest** if no continuous path that stays ahead of it and never rises more than $U$ above it ends strictly lower. The **state** $q_U(w)$ is the least configuration at rest. I use, from the archive: the configurations at rest are closed under the site-wise minimum; rest at $w$ implies rest at every earlier $w$; the state at $w$ is the least configuration at rest ahead of any earlier state (`conditioning_on_rest.md` Sections 2 to 4; `hard_questions.md` 1.1, 1.5 for continuous heights); the factorisation for the cusp chain: given the state and everything behind it, the widths ahead are fresh, conditioned on "the state is valid and at rest" (`hard_questions.md` 6.1). $\mathbb E_{\rm fix}$ is the expectation in the stationary state at a fixed well position; $P_0$ is the fresh law of the widths ahead of a given state.

$H$ is the height of the lowest pass from the state onto lower ground. Rest is $H>U$. A **trigger of kind (a)** is $H=U$; **kind (b)**: a node already inside the band comes down to the energy of the state. $S$ is the total displacement of the avalanche; $S^\ddagger$ that of the saddle. Events of probability zero (two critical quantities equal) are ignored; the widths have densities.

### 1.3 The graph

For $x\in\mathbb R$ and a width $\Delta$ let
$$\mathrm{fp}(x,\Delta)=0\ (x<0),\qquad x^2/2G_0\ (0\le x\le\kappa G_0\Delta),\qquad\kappa\Delta\,(x-\tfrac12\kappa G_0\Delta)\ (x>\kappa G_0\Delta).$$

**Lemma G (proved).** Let $n$ be a valid state, $q=u^*(n)$, and $h$ a level. Give the edge between nodes $g$ and $g+e_j$ the weight $E^*(g)+\mathrm{fp}(x_j(g),\Delta_{j,g_j})$. There is a continuous path ahead of $q$, from $q$ to a configuration of energy below $E(q)$, on which $E\le h$, if and only if in the graph of nodes $g\ge n$ there is a path from $n$ to a node with $E^*<E(q)$ all of whose edges have weight at most $h$.

*Proof.* (i) $V_i(u)=\min_l\frac\kappa2(u-a_{i,l})^2$ for every $u$, so $E(u)=\min_gE_g(u)$ and $\{E\le h\}=\bigcup_g\mathcal E_g$ with $\mathcal E_g=\{E_g\le h\}$ an ellipsoid, empty if $h<E^*(g)$. (ii) $E_{g+e_j}(u)-E_g(u)=\kappa\Delta\,(b-u_j)$ with $b$ the cusp. So $\min_u\max(E_g,E_{g+e_j})$ is $E^*(g)$ if $u^*(g)$ lies beyond the cusp ($x<0$), $E^*(g+e_j)$ if $u^*(g+e_j)$ lies before it ($x>\kappa G_0\Delta$), and the minimum on the plane otherwise. That is the edge weight, and two neighbouring ellipsoids meet exactly when $h$ reaches it. (iii) If two ellipsoids $\mathcal E_{g_1},\mathcal E_{g_2}$ meet at a point $u$, let $g_0$ be the cell of $u$. Moving the index of one site by one step towards $g_{0,i}$ does not increase $(u_i-a_{i,l})^2$, because the cusps are midpoints. So along a chain of single steps from $g_1$ to $g_0$ the value $E_g(u)$ does not increase, every ellipsoid of the chain contains $u$, and consecutive ones meet. The same from $g_2$. So the ellipsoids are connected through neighbours whenever they are connected at all. (iv) Ahead of $q$: a point $u\ge q$ lies in a cell $g_0\ge n$, and for $g_1,g_2\ge n$ the chains of (iii) stay $\ge n$. Conversely the meeting points of (ii) are $u^*(g)$, $u^*(g)+x_jGe_j/G_0$ or $u^*(g+e_j)$, all $\ge q$, and a segment between two points of one ellipsoid that are both $\ge q$ stays $\ge q$. (v) A node with $E^*(g)<E(q)$ gives the point $u^*(g)\ge q$ with $E\le E^*(g)$; a point $u\ge q$ with $E(u)<E(q)$ lies in $\mathcal E_{g_0(u)}$ and $E^*(g_0)\le E(u)$. $\square$

This is the statement in the header of the archive's `nucleus.py`, with the constraint "ahead of the state" added. Energies below are measured from $E^*(n)$; "in band" means weight at most $U$.

### 1.4 Monotone escapes suffice

The brief allows any path ahead of the state. Searches, and several arguments below, use paths on which no site moves back. The two are equivalent.

**Lemma M (proved).** Let $E$ be submodular on a grid of configurations, $x$ a configuration and $p$ a path that stays ahead of $x$ (unit steps in either direction), from $x$ to $y$. Then there is a path $\pi$ from $x$ to some $y'\ge y$ on which every step is forward, with $\max_tE(\pi_t)\le\max_tE(p_t)$ and $E(y')\le E(y)$. In particular an escape gives a monotone escape.

*Proof.* Cut $p$ into rising and falling stretches, $x=P_0\nearrow A_1\searrow P_1\nearrow A_2\searrow\cdots$. Claim $\mathcal S_k$: there is a monotone path $\pi^{(k)}$ from $x$ to some $A_k'\ge A_k$ with $E(A_k')\le E(A_k)$ and energies at most the largest energy of $p$ up to $A_k$. $\mathcal S_1$ is the first stretch. For the step, let $v$ minimise $E$ on the box $[P_k,A_k']$ and let $\sigma$ be the rising stretch from $P_k$ to $A_{k+1}$ (it may be empty).

- $\pi^{(k)}\wedge v$ is a monotone path from $x\wedge v=x$ to $A_k'\wedge v=v$. By submodularity $E(\pi_s\wedge v)\le E(\pi_s)+E(v)-E(\pi_s\vee v)\le E(\pi_s)$, because $\pi_s\vee v$ lies in $[v,A_k']$, inside the box.
- $\sigma\vee v$ is a monotone path from $P_k\vee v=v$ to $A_{k+1}\vee v$, and $E(\sigma_s\vee v)\le E(\sigma_s)+E(v)-E(\sigma_s\wedge v)\le E(\sigma_s)$, because $\sigma_s\wedge v$ lies in $[P_k,v]$, inside the box.

Joined, they give $\mathcal S_{k+1}$ with $A'_{k+1}=A_{k+1}\vee v$. If $p$ ends at $P_k$, stop at $v\ge P_k$, with $E(v)\le E(P_k)$. $\square$

The energies of the falling stretches are never used, only their end points.

- **Cusp chain.** A path of Lemma G is a finite sequence of straight segments along $\pm Ge_j$, each monotone since $G>0$. The proof applies with $v$ a minimiser on a compact box. A monotone continuous path visits cells in non-decreasing order, so it gives a path of forward edges. **Forward edges suffice in Lemma G.**
- **Checked** (`claimF.py`, `gridF.py`): on the cusp chain, forward-only search against a search that also allows backward hops ahead of the start: same answer in 3200 of 3200 cases (2804 at rest; 1600 taken just before a trigger). On a height grid with random-field cells, 48 000 landscapes, 23 516 with an escape: every one has a monotone escape.

### 1.5 In-band hops (quoted, and one addition)

**Lemma 6.2 of `hard_questions.md` (proved there).** An edge in band between two nodes of energy $\ge0$ crosses a parabola of width at most $\Delta_s$. In graph terms the proof is three lines, one per branch of $\mathrm{fp}$, and the third branch gives $\Delta<\Delta_s/2$.

**Lemma 1.1 (proved).** Let $U\le4U_1$. (i) An edge in band out of a node $g$ of energy $E(g)\ge0$ has $x_j(g)\le\sqrt{2G_0(U-E(g))}\le x_U$. (ii) If its parabola is long, the node entered has negative energy. (iii) Every node met in band from a valid state is valid backwards.

*Proof.* The third branch of $\mathrm{fp}$ needs $\frac12\kappa^2G_0\Delta^2<U$, that is $\Delta<\Delta_s/2\le\Delta_-$. So only the first two occur, which is (i), and the site lands beyond the cusp, which is (iii). (ii): with $x_E=\sqrt{2G_0(U-E)}$ and $x\le x_E$, the energy entered is $E+\kappa\Delta x-\frac12\kappa^2G_0\Delta^2$, decreasing in $\Delta$ for $\Delta>x/\kappa G_0$; at $\Delta=\Delta_s$ it is at most $-3U+x_E(4x_U-x_E)/2G_0\le0$. $\square$

I use $U\le4U_1$ in Sections 3 and 4. In four of the five rows of the table of `hard_questions.md` 6.4 the range $U_*$ of Theorem 6.3 is below $4U_1$.

### 1.6 Kinds of trigger above $U_1$

At a trigger of kind (a) take a lowest escape and its first edge of weight $U$: it leaves a node $g^*$ of the basin through the cusp of a site $k$, the **top site**. The **helpers** are the hops of $g^*$. Then
$$S^\ddagger=\frac{\kappa\,|D(g^*)|+x^*/G_0}{\kappa+m^2},\qquad x^*=\sqrt{2G_0(U-E(g^*))}\in(0,x_U],\qquad|D|=\textstyle\sum_jD_j .$$

- **Simple**: no helper, and the top site crosses a long parabola. Then $x^*=x_U$ and $S^\ddagger=s_1$.
- **Long top with helpers**; **short top** (with or without helpers); **kind (b)**.

**Lemma 1.2 (proved).** For $U_1<U\le4U_1$ every trigger of kind (a) has $S^\ddagger\ge s_1$, with equality only if it has no helper.

*Proof.* With a helper, $S^\ddagger\ge\kappa\Delta_-/(\kappa+m^2)$, and $x_U/G_0\le\kappa\Delta_-$ exactly when $U\le4U_1$. $\square$

## 2. The two derivative formulas (task 1)

$f(U,m)=m^2\,\mathbb E[w-\bar u_U(w)]$, $\bar u$ the mean height.

### 2.1 The derivative in $w$

**Proposition 2.1 (exact, given a stationary regime).** Over a stretch $W$ of well positions, $\mathbb E\sum_{\rm triggers}S_i=NW(1-v_d)=NW\,\kappa/(\kappa+m^2)$. The rest, $NWv_d$, is the smooth motion of the minima inside their parabolas.

*Proof.* $w-\bar u$ is stationary, so $\bar u$ advances by $W$ on average; between triggers every site advances by $v_d\,dw$. $\square$

Write $\phi_a$, $\phi_b$ for the motion per site and per unit $w$ carried by avalanches of kind (a), (b), and $\phi_{\rm simple}$ for those launched by simple triggers. $\phi_a+\phi_b=\kappa/(\kappa+m^2)$. The brief's $\phi$ is $\phi_a$.

**Proposition 2.2 (kind (b) stays inside the basin; proved).** (i) At a trigger of kind (b) the new state is at or behind the node of the basin whose energy has come down to that of the state. (ii) Every hop of that avalanche crosses a short parabola. (iii) Hence
$$\phi_b\le\frac{\kappa}{\kappa+m^2}\,\frac{\mathbb E[\Delta;\Delta\le\Delta_s]}{\mathbb E\Delta},\qquad\phi_a\ \ge\ \frac{\kappa}{\kappa+m^2}\,\frac{\mathbb E[\Delta;\Delta>\Delta_s]}{\mathbb E\Delta}=\frac{\kappa}{\kappa+m^2}\,\frac{(1-\varepsilon)(\Delta_s+1/\lambda)}{\Delta_-+1/\lambda}>0 .$$
**So $\phi$ is bounded below, uniformly in $m$ and $N$, at every level.**

*Proof.* (i) Let $n''$ be that node, at the well position $w_b$ of the tie. Whatever is reachable in band from $n''$ is reachable in band from the state $n$, since the two have the same energy. Up to $w_b$ the basin of $n$ had no node below $n$, so $n''$ has no escape; the inequalities are strict except for the tie, so this persists just after $w_b$. The new state is the least configuration at rest ahead of $n$. (ii) The hops of $n''$ were made along edges in band between nodes of energy $\ge0$: Lemma 6.2. (iii) Every parabola of every site is crossed once in the whole history, and an avalanche of hops of widths $\Delta_h$ has $S=\frac\kappa{\kappa+m^2}\sum\Delta_h$. The centre of a site advances by $W+O(1)$ over a stretch $W$ and crosses parabolas whose widths are independent with the fresh law, so the short ones add up to $W\,\mathbb E[\Delta;\Delta\le\Delta_s]/\mathbb E\Delta$ to leading order. $\square$

Checked: in 187 triggers of kind (b) the new state was the tie node and all its hops were short (`drive.py`).

**Proposition 2.3 (local tilt symmetry; exact).** Let the centres of every site form a stationary renewal process, independent between sites, and for a vector $\mathbf w$ of well positions (one per site) let $q(\mathbf w)$ be the least configuration at rest. Assume that it exists and has finite mean. Then, at every level $U$, every $N$ and $m$:

1. for every deterministic $\boldsymbol\delta\ge0$: $\ \mathbb E\sum_i\big[q_i(w\mathbf 1+\boldsymbol\delta)-q_i(w\mathbf 1)\big]=\sum_k\delta_k$. In particular **advancing the well at one site $k$ by $\delta$ produces a mean total displacement exactly $\delta$**, for every $\delta>0$;
2. for the stationary state $q$, a site $k$ and a deterministic $\Delta>0$: $\ \mathbb E\,\big|R_w(q+\kappa\Delta\,Ge_k)-q\big|\le\kappa\Delta/m^2$. The kick $\kappa\Delta\,Ge_k$ is what a hop of width $\Delta$ at $k$ does to the minima.

*Proof.* 1. For $\phi\in\mathbb R^N$, shifting every centre of site $i$ and $u_i$ by $\phi_i$ gives $E_{\mathbf w'}(u+\phi;a+\phi)=E_{\mathbf w}(u;a)+{\rm const}$ with $\mathbf w'=\mathbf w+(1+\frac c{m^2}\Lambda)\phi$ (expand the two quadratic terms). So $q(\mathbf w';a+\phi)=q(\mathbf w;a)+\phi$, and $a+\phi$ has the law of $a$. Solve $(1+\frac c{m^2}\Lambda)\phi=\boldsymbol\delta$; the components of $\phi$ sum to $\sum\delta_k$. Rest sets shrink when any $w_i$ grows, so $q(w\mathbf 1+\boldsymbol\delta)\ge q(w\mathbf 1)$ and it equals $R_{w\mathbf 1+\boldsymbol\delta}(q(w\mathbf 1))$. 2. Take $\delta=\kappa\Delta/m^2$. $r=q(w\mathbf 1+\delta e_k)$ is at rest at $w\mathbf 1$ and $r\ge q+m^2\delta\,Ge_k$ (its hop vector is at least that of $q$, and $G\ge0$). So $r\ge R_w(q+m^2\delta\,Ge_k)$. $\square$

- This is the statistical tilt symmetry, for the rule at any level and for finite pushes. It holds for any quadratic translation-invariant elastic term.
- Not proved here: that the least configuration at rest exists for the two-sided landscape and has a finite mean. I take both as given.
- **Numerical check of the identity** (`sts_check.py`; ring of 6, $U=2U_1$, 4000 samples; this checks algebra): pushes $\delta=0.5$, 2, 8 gave $0.547\pm0.068$, $1.976\pm0.117$, $7.948\pm0.227$; the kick with $\Delta=1.2$ gave $11.74\pm0.27$ against the bound 12.00.
- **What it does not give.** It fixes the mean response to a push that is independent of the landscape. Conditioned on a local event the mean is not fixed. Section 4.5 stops exactly there.

### 2.2 The derivative in $\Gamma$

**Proposition 2.4 (exact).** For $U<U'$ at the same $w$: $q_{U'}(w)=R^{U'}_w(q_U(w))$, and
$$f(U,m)-f(U',m)=\frac{m^2}N\,\mathbb E_{{\rm fix},U}\Big[\big|R^{U'}_w(q)-q\big|\ ;\ U<H\le U'\Big].$$

*Proof.* A configuration at rest at level $U'$ is at rest at level $U$. So the least one at level $U'$ lies ahead of $q_U$ and is the least one at level $U'$ ahead of $q_U$. If $H>U'$ it is $q_U$. $\square$

No trigger in $w$, no saddle and no activation volume appear. Jumps of $f$ in $\Gamma$ are included.

**Corollary 2.5.** Let $S$ be the avalanche at the pass, $|R^H_w(q)-q|$, and $\mu(\Psi)=\lim_{\eta\downarrow0}\frac1\eta\mathbb E_{\rm fix}[\Psi;U<H\le U+\eta]$ the surface measure of `hard_questions.md` 1.6. Then (**proved**, with $\liminf$ on both sides) $\liminf_{\eta\downarrow0}[f(U)-f(U+\eta)]/\eta\ge\frac{m^2}N\mu(S)$, because $R^{U+\eta}\ge R^H$ when $H\le U+\eta$. With the rate of triggers of kind (a) weighted by $\Psi$ equal to $m^2\mu(\Psi S^\ddagger)$ (derived there; proved for the part I use in Section 3):
$$-\frac{\partial f}{\partial U}\ \ge\ \varphi:=\frac{m^2}N\mu(S)=\frac1{NW}\sum_{(a)}\frac{S_i}{S_i^\ddagger},\qquad\phi_a=\frac{m^2}N\mu(SS^\ddagger)=\frac1{NW}\sum_{(a)}S_i .$$
The inequality is the safe direction (`proposals_worked.md` 2.1). Equality is **derived** (terms of second order in $\eta$ in Proposition 2.4), and I never use it for a lower bound.

### 2.3 The reduction, and (H) on a window

**Proposition 2.6 (proved).** With $\varphi$ and $\phi_a$ as above:

1. if the avalanches launched through nuclei with $S^\ddagger\le K$ carry a share $p$ of $\phi_a$, then $\varphi\ge p\,\phi_a/K$;
2. conversely, if $S^\ddagger\ge s_0$ for all triggers and $\varphi\ge\kappa_H$, then the share with $S^\ddagger\le2\phi_a/\kappa_H$ is at least $\kappa_Hs_0/2\phi_a$;
3. $\varphi\ge\phi_a^2\big/\frac1{NW}\sum_{(a)}S_iS_i^\ddagger$ (Cauchy–Schwarz): a bounded $S$-weighted **mean** of $S^\ddagger$ is enough;
4. $\varphi=\phi_a\,\mu(S)/\mu(SS^\ddagger)$. So, with $\phi_a$ bounded below (Proposition 2.2), **(H) is the statement $\mathbb E_{\rm fix}[SS^\ddagger\mid H=U]\le K\,\mathbb E_{\rm fix}[S\mid H=U]$.**

*Proof.* 1. Keep the terms with $S^\ddagger\le K$. 2. $\varphi\le p\phi_a/s_0+\phi_a/K$. 3 and 4 are the definitions. $\square$

**(H) on a window:** $f(U-\epsilon,m)-f(U,m)\ge\kappa_H\,\epsilon$ for some $\epsilon,\kappa_H>0$, all small $m$ and all $N$. Since $f$ is non-increasing in $U$, it follows from $\varphi\ge\kappa_H$ at almost every level of the window.

**For the cusp chain, $U_1<U\le4U_1$** (Lemma 1.2, Corollary 2.5):
$$\frac{\phi_{\rm simple}}{s_1}\ \le\ \varphi\ \le\ \frac{\phi_a}{s_1},\qquad s_1=\frac{x_U}{G_0(\kappa+m^2)} .\tag{2.1}$$
The left inequality is proved in Section 3 without the trigger formula. **(H) at level $U$ follows from $\phi_{\rm simple}\ge p$**, with $\kappa_H=p\,G_0(\kappa+m^2)/x_U$. Below $U_1$, $\phi_{\rm simple}=\kappa/(\kappa+m^2)$ and (2.1) is Theorem 1 of `cusp_chain_proofs.md`.

## 3. A Russo-type formula with memoryless spacings

Fix the state $n$ at $w$, a site $k$, and write $\Delta_k$ for the first width ahead of $k$ and $\omega_{-k}$ for all other widths ahead.

- $\mathcal B^{(k)}$: the nodes $g\ge n$ with $g_k=n_k$ that can be reached in band without an edge of site $k$ (the basin of the chain with $k$ **sealed**: its parabola continued for ever).
- $R^{(k)}$: every node of $\mathcal B^{(k)}$ has energy $\ge0$.
- $\theta_k=2\max_{g\in\mathcal B^{(k)}}\big[p_k(g)+\sqrt{2G_0(U-E(g))}\big]$. The maximiser is $g^*$; $x_k^*=\sqrt{2G_0(U-E(g^*))}$; $\Theta_k=\frac12\theta_k-d_k-x_U\ge0$.

None of these involves any width of site $k$. $\Theta_k=0$ means $g^*=n$: no helper.

**Lemma 3.1 (long first parabola; proved).** Let $U\le4U_1$ and $\Delta_k>\Delta_s$. Then the state is at rest if and only if $R^{(k)}$ holds and $\Delta_k>\theta_k$.

*Proof.* By Lemma 1.1 an edge of $k$'s first cusp out of a node $g$ of energy $\ge0$ is in band exactly when $x_k(g)=\frac12\Delta_k-p_k(g)\le\sqrt{2G_0(U-E(g))}$, and it then enters a node of negative energy. *If:* take a path in band from $n$ to a first node of negative energy. If it has no edge of $k$ it lies in $\mathcal B^{(k)}$, against $R^{(k)}$. Otherwise its first edge of $k$ leaves a node of $\mathcal B^{(k)}$ and is in band, against $\Delta_k>\theta_k$. *Only if:* the sealed chain is a subgraph with the same weights, so rest gives $R^{(k)}$; and if $\Delta_k\le\theta_k$ the edge out of $g^*$ is in band and enters a node of negative energy. $\square$

**Corollary 3.2 (the excess; proved).** Given the state, everything behind it and $\omega_{-k}$, on $R^{(k)}$: conditionally on $\Delta_k>\max(\theta_k,\Delta_s)$, the **excess** $e_k=\Delta_k-\max(\theta_k,\Delta_s)$ is exponential of rate $\lambda$.

*Proof.* By the factorisation the conditional law of $\Delta_k$ is the fresh law restricted to the values at rest. Beyond $\max(\theta_k,\Delta_s)$ all values are at rest (Lemma 3.1), and the fresh law is a shifted exponential. $\square$

Let $L_k=R^{(k)}\cap\{\Delta_k>\theta_k\ge\Delta_s\}$, $L_k^0=L_k\cap\{\Theta_k=0\}$, and let $\tau_k$ **pull the cusp back**: it sets $\Delta_k:=\theta_k$ and leaves every other width as it is. On $L_k^0$ this is $\Delta_k:=2(d_k+x_U)$.

**Proposition 3.3 (proved; (c) derived).** For $\Psi\ge0$:

(a) $\mathbb E_{\rm fix}[\Psi(\text{state},\omega_{-k});L_k,e_k\le t]=(1-e^{-\lambda t})\,\mathbb E_{\rm fix}[\Psi;L_k]$ for every $t>0$.

(b) On $L_k$ the lowest pass through the first cusp of $k$ is $U+\frac{x_k^*}{2G_0}e_k+O(e_k^2)$. So the part of the surface measure whose top edge is the first cusp of $k$ is
$$\mu_k(\Psi)=\mathbb E_{\rm fix}\Big[\frac{2\lambda G_0}{x_k^*}\ \Psi\circ\tau_k\ ;\ L_k\Big]$$
for $\Psi$ that is almost surely continuous as $e_k\downarrow0$ (the avalanche is: it is decided by finitely many strict inequalities).

(c) As $w$ grows, $\dot\theta_k=\frac{2G_0m^2}{x_k^*}S_k^\ddagger$ with $S_k^\ddagger=\frac{\kappa|D(g^*)|+x_k^*/G_0}{\kappa+m^2}$ the activation volume of that pass. So site $k$ fires through its first cusp at the rate $\lambda\dot\theta_k$ on $L_k$: the rate of such triggers weighted by $\Psi$ is $m^2\mu_k(\Psi S^\ddagger)$.

*Proof.* (a) is Corollary 3.2. (b) $\frac d{de}\big[E(g^*)+(\frac12(\theta_k+e)-p_k(g^*))^2/2G_0\big]_{e=0}=x_k^*/2G_0$; the conditional density of $\Delta_k$ at $\theta_k^+$ is $\lambda P(\Delta_k>\theta_k\mid\cdot)$. (c) $\frac d{dw}p_k=v_d$ and $\frac d{dw}E(g^*)=-m^2\kappa|D(g^*)|/(\kappa+m^2)$. $\square$

**Corollary 3.4 (the inequality proved; the first identity derived).** By translation invariance along the ring, for any site $k$,
$$\phi_{\rm simple}=2\lambda v_d\ \mathbb E_{\rm fix}\big[\mathcal S_k;L_k^0\big],\qquad\liminf_{\eta\downarrow0}\frac{f(U)-f(U+\eta)}\eta\ \ge\ \frac{2\lambda G_0m^2}{x_U}\,\mathbb E_{\rm fix}\big[\mathcal S_k;L_k^0\big]=\frac{\phi_{\rm simple}}{s_1},$$
where $\mathcal S_k=S\circ\tau_k$ is **the avalanche launched from the state when the first cusp of $k$ is pulled back to its threshold**.

*Proof.* On $L_k^0$ with $e_k\le2(x_{U+\eta}-x_U)$ the direct pass of $k$ is at most $U+\eta$. Use Proposition 2.4, restrict to these events (two of them overlap with a probability of second order), condition on (state, $\omega_{-k}$), where $e_k$ is exponential, and apply Fatou's lemma with the almost sure limit $\mathcal S_k$. The first formula is (c) with $g^*=n$: on $L_k^0$ site $k$ fires when its excess has been used up, at the rate $2\lambda v_d$; it is a rate, and the same passage to the limit is needed for it. $\square$

So what is proved outright is: **(H) at level $U$ follows from a lower bound on $\mathbb E_{\rm fix}[\mathcal S_k;L_k^0]$**, a quantity defined at a fixed well position.

**Remarks.**

- **The same device as in step 6.** This is Lemma 1.1 of `step6_lower_bound.md` (resample one threshold) for the rule at level $U$: the first width of $k$ plays the threshold $\theta_e$, the sealed chain is the frozen copy, $\theta_k$ is the frozen force, $\mathcal S_k$ the kick avalanche, and the density $\varphi$ is $\lambda$ times a survival probability. For a width law with a density that is log-Lipschitz with constant $c_\varphi$ (their (R)), (a) and (b) hold as two-sided bounds with factors $e^{\pm c_\varphi e}$. The formula turns a share statement at triggers into a share statement at fixed $w$. It does not produce the share. Their Theorem 6.1 (the two sides of one threshold) has the same analogue for the first cusp of a long site; I did not need it.
- **Checked** (`drive.py`): for 9674 pairs (state at rest, site with a long first parabola), rest held just above $\theta_k$ and failed just below, with $\theta_k$ computed from the sealed basin. 1416 of them had $\Theta_k>0$.
- **Budget.** By Proposition 2.1 and (c), $2\lambda\,\mathbb E_{\rm fix}\big[\frac{G_0(\kappa+m^2)S_k^\ddagger}{x_k^*}\mathcal S_k;L_k\big]+(\text{tops through short parabolas})=\phi_a/v_d\le\kappa/m^2$. The total is fixed exactly. (H) asks that the part on $L_k^0$, where the bracket is one, be a fixed share of it.

## 4. The surgery lemma (task 2)

### 4.1 Definitions

Take a trigger of kind (a) with a long top hop at site $k$, helpers $g^*$, and $K_k=\kappa\sum_jG_{kj}D_j(g^*)$ the helpers' kick on $k$. Then $\Theta_k=K_k-(x_U-x_k^*)\in(0,K_k]$, and by Lemma 6.2 $K_k\le\kappa\Delta_s\sum_jG_{kj}h_j$ with $h_j$ the number of hops of site $j$.

- **Seal** a set $J\not\ni k$: replace the first width of each $j\in J$ by a larger one with $\frac12\Delta_j'-d_j-K^{(J)}_j>x_U$, where $K_j^{(J)}$ is the largest kick that $j$ receives at a node of the basin of the chain with $J$ sealed for ever. Later widths are unchanged. This is a finite version of the seal of Theorem 6.3.
- **Pull** the cusp of $k$ back: $\tau_k$ of Section 3.

Only these two operations are used. The first raises costs. The second lowers one.

### 4.2 (a) Rest

**Proposition 4.1.** (i) **(proved)** If the state is at rest, it is at rest after sealing $J$, and its basin becomes the basin of the chain with $J$ sealed for ever. (ii) **"Lowering keeps rest" is false.** For a site with a long first parabola, any width in $(\Delta_s,\theta_k]$ destroys rest (Lemma 3.1); in particular pulling the cusp of the top site back by $2\Theta_k$ without sealing does. Shortening the first width of a site that hops in the basin destroyed rest in 1045 of 1232 trials. (iii) **Not decided:** lengthening a width by less than a seal. For a node $g$ with $g_j\ge1$, (1.1) gives $\partial E(g)/\partial\Delta_j=-\kappa\,p_j(g)$, and $p_j(g)$ has either sign once other sites have kicked $j$. So rest is not monotone in the widths by this formula. In 1442 trials of lengthening a short width (staying short) rest was never lost.

*Proof of (i).* Take a path in band from $n$ in the sealed landscape and its first edge of a site $j\in J$. It leaves a node of the basin with $J$ sealed for ever, which has energy $\ge0$ by rest of the original chain (a subgraph with the same weights). By Lemma 1.1 it needs a margin of at most $x_U$, and the margin is at least $\frac12\Delta_j'-d_j-K_j^{(J)}$. $\square$

So the order of operations matters: **seal first, then pull.** After sealing every site that hops in the basin, $\Theta_k=0$ and the cusp of $k$ can be pulled back exactly to margin $x_U$.

### 4.3 (b) The pass

**Proposition 4.2 (proved).** (i) *Cut identity.* Split the hops into two groups, $D=D^a+D^b$. Then $E(D^a)=E(D)-E(D^b)+\kappa\,D^a\!\cdot\!K^b$ and $x_k(D^a)=x_k(D)+K^b_k$, with $K^b=\kappa GD^b$ the kick of group $b$. (ii) *All helpers sealed.* The pass of $k$ becomes its direct pass,
$$U+\eta,\qquad\eta=\frac{(x_U+\Theta_k)^2-x_U^2}{2G_0}=\frac{\Theta_k\,(2x_U+\Theta_k)}{2G_0}\ \le\ \frac{K_k}{G_0}\Big(x_U+\frac{K_k}2\Big).$$

*Proof.* (i) is (1.1). (ii) The margin of $k$ at the state is $x_k^*+K_k=x_U+\Theta_k$. $\square$

- A helper at distance $r$ contributes at most $\kappa\Delta_sG_r\approx\kappa\Delta_sG_0\rho^r$ per hop to $K_k$: **far helpers lower the pass of the top site by little.** This is the one place in Section 4 where the decay of $G$ with distance is used.
- For a partial seal (only the helpers outside a window) the cut identity shows the limit: the node of the near helpers rises by $\kappa D^{\rm near}\!\cdot K^{\rm far}-E(D^{\rm far})$, the far kick on **every** near helper. That is small only if a gap separates the two groups. A helper just outside the window helps a helper just inside. So I seal all helpers.

### 4.4 (c) and (c')

**(c) as stated.** After sealing, the state is at rest and the direct pass of $k$ is at $U+\eta$. It comes down to $U$ when the well has advanced by
$$\delta w=\frac{\Theta_k}{v_d}=\frac{\Theta_k(\kappa+m^2)}{m^2}\qquad\Big(=\frac{\eta}{m^2\bar s},\ \bar s=\frac{2x_U+\Theta_k}{2G_0(\kappa+m^2)}\Big).$$
**Proved**, and it is the brief's $\eta/(m^2S^\ddagger)$. **As a route it fails**: by Proposition 2.1 every site advances by $\delta w$ on average while the well advances by $\delta w$, that is by $\Theta_k\kappa/(m^2\bar\Delta)$ parabolas. For fixed $\Theta_k>0$ and $m\to0$ site $k$ is swept by other avalanches long before its own pass fires (**derived**). In the enumerations $\Theta_k$ averaged 0.04 to 0.10 and the delay 1.4 to 3.4 at $m^2=0.03$. The delay is small only if $\Theta_k=O(m^2)$.

**(c') Proposition 4.3 (proved).** Let $U\le4U_1$, let $J$ be the set of all sites other than $k$ that hop anywhere in the basin, and assume $2(d_k+x_U)>\Delta_s$. Seal $J$ and then set $\Delta_k:=2(d_k+x_U)$. In the new landscape, at the same $w$ and with the same state and the same landscape behind it: the state is at rest for any larger $\Delta_k$, and at this value its lowest pass is $U$, through site $k$ alone. It is a simple trigger.

*Proof.* Proposition 4.1 (i): the basin is now $\{n\}$, so $\theta_k=2(d_k+x_U)$. Lemma 3.1. $\square$

In 100 triggers with helpers and a long top the construction gave a simple trigger at $k$ in 96. In 4 the pulled parabola would have been short, $2(d_k+x_U)\le\Delta_s$.

### 4.5 (d) The avalanche

**Refuted pathwise (exact enumeration, `drive.py`, ring of 8, $U=3U_1$, $m^2=0.03$, $\lambda\Delta_-=0.5$).**

| $c$ | top, helper | original avalanche | after the surgery of 4.4 (c') |
|---|---|---|---|
| 2 (seed 4, trigger 114) | site 7, helper site 5 (a nucleus with a gap) | 38 hops, $S=110.6$ | 1 hop, $S=2.07$ |
| 0.5 (seed 2, trigger 160) | site 2, helper site 1 | 21 hops, $S=58.3$ | 3 hops, $S=6.95$ |

The surgery changed one helper width (1.025 to 1.732; 1.356 to 1.732) and the top width (2.204 to 2.131; 4.057 to 4.033). Over the 96 cases the ratio of the two avalanches ranged from 0.019 to 2.19, with median 1.00. The median is not evidence of anything.

**The mechanism.** In the original landscape the helper's hop kicks its own neighbours by an amount of order one, and the avalanche passes through it. After sealing, the helper is a site that will not move until it is kicked by half the added width: a strong pin next to the seed. The compact trigger kicks with one site instead of two, into a landscape with an obstacle. This uses that a hop kicks a few neighbours by an amount of order one (Section 7.2).

**What order does give (all proved).**

**Lemma 4.4 (comparison in positions).** Two systems with the same widths ahead and positions $d\le d'$ at a common node. Then every node at rest in the second is at rest in the first, and the least node at rest of the second is ahead of that of the first. *Proof.* By (1.1) every node energy is lowered by $\kappa D\cdot(d'-d)\ge0$, every margin is smaller, and $\mathrm{fp}$ is non-decreasing in $x$. So an escape of the first system from any node is an escape of the second. $\square$

**Lemma 4.5 (a push dominates a pull).** Let $U\le4U_1$, let the configuration be in $L_k^0$ with excess $e$, and $c_0=\max(\frac12,1-\kappa G_0)$. The avalanche $\mathcal S_k$ launched by pulling the cusp of $k$ back is at most, site by site in hops and in total displacement, the response of the **unchanged** landscape to advancing the well at $k$ alone by $\delta'=c_0e/(m^2G_0)$. With helpers the same holds with $\delta'=\max(c_0e,\frac12e+\Theta_k)/(m^2G_0)$.

*Proof.* In both systems $k$ ends up beyond its first cusp: in the pushed one its margin at the state is at most $x_U$, a long parabola, so no node with $k$ unhopped is at rest. At a node with $k$ hopped the widths ahead are the same, and (1.1) gives positions in the pushed system minus those in the pulled one equal to $(m^2\delta'+\kappa e)G_{ik}>0$ at $i\ne k$ and $(m^2\delta'+\kappa e)G_0-e\ge0$ at $k$. Lemma 4.4. $\square$ Checked in 2236 cases with no failure; with the smaller push $e/(2m^2G_0)$ it failed in 16 of 957 cases with $\kappa G_0<\frac12$ (`pushpull.py`).

**The kick decomposition** (`hard_questions.md` 5.3): with $\sigma_1$ the kick of the top hop and $\sigma_2$ that of the helpers, $R_w(q+\sigma_1+\sigma_2)\le R_w(r_1+\sigma_2)$, $r_1=R_w(q+\sigma_1)$. So the broad avalanche is at most the avalanche of the top site alone plus the response of the state $r_1$ to the helpers' kick, which is at most $\kappa\Delta_sGe_j$ per hop.

**Why this does not give (d).**

1. Every inequality bounds the original avalanche, or the avalanche of a pulled cusp, **from above** by responses in the unchanged landscape. The scheme needs the compact avalanche in the sealed landscape bounded **from below**. Sealing only lowers it: a seal lowers the forward force on the sealed site at every height, so every configuration at rest stays at rest and every later state is behind. The example shows that no pathwise bound in the other direction exists.
2. In the mean, Proposition 2.3 bounds the response to a deterministic kick by $\kappa\Delta_s/m^2$, which is the right order: an avalanche has mean of order $1/m^2$. But the mean is needed **conditionally** on the trigger and on the helpers, an event of small probability $a\sim\varepsilon$ at fixed $w$. Positivity gives only $\mathbb E[X;\mathcal L]\le\mathbb E X$, with no factor $a$. Lemma 4.5 with Proposition 2.3 gives $\phi_{\rm simple}\le2c_0/((\kappa+m^2)G_0)$, a number above one: correct and empty.
3. Hölder's inequality gives $\mathbb E[X;\mathcal L]\le\|X\|_p\,a^{1-1/p}$. For a power law of sizes with exponent $\tau$ and cutoff $S_m$, $\|S\|_p/\|S\|_1\sim S_m^{(\tau-1)(1-1/p)}$ (**argued**), so the bound is useful only when $\varepsilon\,S_m^{\tau-1}\ll1$: the helper event must be rarer than a system-size avalanche. That is a level within a power of $m$ of $U_1$, not a uniform statement. **The selection problem is this coincidence of two rare events**, a rare local configuration and a rare large avalanche, and nothing I have decouples them.

**The missing statement** is (S1) of Section 5.2, or in the terms of this section: *(FE) sealing a bounded set of sites next to a seed, and removing their kicks, lowers the mean avalanche launched there by at most a bounded factor, uniformly in $m$ and $N$.* **Open.**

### 4.6 (e) Multiplicity and density

- **Jacobian and cost (proved).** The surgery of 4.4 (c') translates $|J|+1$ widths. Under the fresh law the density changes by $\prod_{j\in J}e^{-\lambda(\Delta_j'-\Delta_j)}\cdot e^{+2\lambda\Theta_k}$: a cost per sealed site, as in Theorem 6.3 ($e^{-2\lambda(x_U+K_j)}$ in probability), and a gain at the top site. In the enumerations the logarithm of the ratio averaged $-0.09$ to $-0.19$, minimum $-0.46$, with 1.03 to 1.07 sealed sites per case (maximum 2).
- **"Boundedly many-to-one" is false as stated.** The set of helpers is not bounded, and a seal to a value fixed by the state sends an interval of original widths to one point. The correct form is an inequality between measures with the sealed width redrawn, as in the proof of Theorem 6.3: for $\Psi\ge0$ **that does not depend on the widths of $J$**, $\mathbb E_0[\Psi;{\rm rest},\ \ell_j\ge1\ \forall j\in J]\le\varepsilon^{|J|}\,\mathbb E_0[\Psi;R^{(J)}]$ and $\mathbb E_0[\Psi;{\rm rest}]\ge\mathbb E_0[\Psi\prod_Je^{-2\lambda(x_U+K_j)};R^{(J)}]$. (**Proved**; it is their computation with a weight.)
- **Summability (argued).** The sum over sets $J$ converges only if one uses that a helper at distance $r$ must have its uphill cost below its gain, of order $x_U\kappa\Delta_sG_r/G_0$: an interval of widths of that length, so a factor $\propto G_r$ per helper and $\sum_rG_r<\infty$. For one helper making one hop this is a two-line computation ($d\epsilon_j/d\Delta_j\ge\frac12\kappa\Delta_-(1-\kappa G_0)$ at the free point). For several helpers that help each other it is a cluster expansion that I did not write. This is the remark "the expected number of helpers sums" of `hard_questions.md` 6.4, no further.
- **The limit of (e).** It handles weights that do not depend on the sealed widths: counts of triggers, state by state. The avalanche depends on them. So (e) is not the obstacle and does not remove it.

**Verdict on the proposal.** (a) holds for the seal and fails for the pull unless the seal comes first; (b) holds with an explicit $\eta$; (c) must be replaced by (c'), which holds; (e) holds in the form of measures. **(d) fails**, and with it the scheme: in Aizenman and Grimmett's setting the object after surgery is again a pivotal event, an indicator. Here it carries a weight, the avalanche, that is global, unbounded, and not controlled under a local change.

## 5. The selection problem head-on (task 3)

### 5.1 The cancellation written out

Trigger law: $P_{\rm trig}(\cdot)=\mu(S^\ddagger\,\cdot)/\mu(S^\ddagger)$; rate of triggers $m^2\mu(S^\ddagger)$. So the friction sum is $\frac{m^2}N\mu(S^\ddagger)\,\mathbb E_{\rm trig}[S/S^\ddagger]=\frac{m^2}N\mu(S)$. With $p_H$ the density of the lowest pass at fixed $w$:
$$\varphi=\frac{m^2}N\,p_H(U)\ \mathbb E_{\rm fix}[S\mid H=U],\qquad\phi_a=\frac{m^2}N\,p_H(U)\ \mathbb E_{\rm fix}[SS^\ddagger\mid H=U]\quad(\text{exact value known}).$$

- **(H) is one inequality:** $\mathbb E_{\rm fix}[SS^\ddagger\mid H=U]\le K\,\mathbb E_{\rm fix}[S\mid H=U]$. Under the fixed-$w$ surface law, the mean of $S^\ddagger$ biased by $S$ is bounded.
- **Split as in idea (ii):** with $\chi=\dfrac{\mathbb E[SS^\ddagger\mid H=U]}{\mathbb E[S\mid H=U]\,\mathbb E[S^\ddagger\mid H=U]}$, $\ \varphi=\phi_a\big/\big(\chi\,\mathbb E_{\rm fix}[S^\ddagger\mid H=U]\big)$. So (H) follows from (C1) $\chi\le C$ and (C2) $\mathbb E_{\rm fix}[S^\ddagger\mid H=U]\le K$. (C1) is "avalanches behind a pass at $U$ are not smaller than typical", $\mathbb E[S\mid H=U]\ge\mathbb E_{\rm trig}[S]/C$. (C2) is an unweighted first moment at fixed $w$, the kind of statement Theorem 6.3 addresses (and (W-nuc) for smooth chains). **All of the selection is in the one number $\chi$.**
- For one particle $\chi\to1$ (Section 6).
- The two factors of (ii) cannot be bounded separately by anything exact: only $p_H\,\mathbb E[SS^\ddagger\mid H]$ is fixed. Already below $U_1$ the density of sites in the zone ($p_z$ of `hard_questions.md` 6.2) and the mean avalanche are each unproved; their product is exact.

### 5.2 The inequality for the cusp chain

By Corollary 3.4, for $U_1<U\le4U_1$, (H) follows from

> **(S1)** There is $p>0$, independent of $m$ and $N$, with $\ \mathbb E_{\rm fix}\big[\mathcal S_k\,;L_k^0\big]\ \ge\ \dfrac{p\,(\kappa+m^2)}{2\lambda\,m^2}$.

In words: take the stationary state at a fixed well position and a site. If its first parabola is long and it has no helper, pull its cusp back to the threshold and let the rule act; otherwise count zero. The mean displacement is at least $p$ times $\kappa/2\lambda m^2$. The same mean over all kinds of top edge, with the weights of Proposition 3.3 (c), is exactly $\phi_a/2\lambda v_d$.

- (S1) contains no activation volume, no saddle and no tail. It is a **local susceptibility**: the mean response of the stationary state to one local move.
- The tilt symmetry fixes the sum of the local susceptibilities. (S1) says that one class of local moves, which has probability close to one among the candidates when $\varepsilon$ is small, carries a positive share of an exactly known total.
- **It fails only if** the rare candidates (a helper present, or a short top parabola, probability of order $\varepsilon$ state by state) launch almost all of the large avalanches. By Lemma 4.4 a larger kick does launch a larger avalanche, so the bias has the dangerous sign; by the kick decomposition it is additive, of the order of the mean response to a few hops. What is missing is that this mean response, **conditioned on the local event**, is still $O(1/m^2)$.

### 5.3 Monotone couplings: a sandwich, and a zero-temperature form

Threshold automata: site $j$ hops when its margin is at most $t(\Delta)$, $\Delta$ the width of its parabola. They have a least stable state, by the proof of Proposition 7 of `conditioning_on_rest.md`. Three of them: **thr**, $t=x_U$; $\mathcal T_U$, $t=\min(x_U,\frac12\kappa G_0\Delta)$ ("hop when the direct hop is in band and downhill"); and $\mathcal A_\epsilon$, $t=x_{U_1}+\epsilon$ on long parabolas and $x_{U_1}$ on short ones, $0\le\epsilon\le x_U-x_{U_1}$.

**Proposition 5.1 (sandwich; proved).** For every $U\ge U_1$, from a common start, $q^{\mathcal T_U}(w)\le q_U(w)\le q^{\rm thr}(w)=q_0(w+x_U/v_d)$, and $q^{\rm thr}(w-(x_U-x_{U_1})/v_d)\le q^{\mathcal T_U}(w)$. Hence
$$f_0-(\kappa+m^2)x_U\ \le\ f(U,m)\ \le\ f^{\mathcal T_U}(m)\ \le\ f^{\mathcal A_\epsilon}(m)\ \le\ f_0-(\kappa+m^2)x_{U_1},\qquad f_0=f(0,m).$$

*Proof.* If all margins exceed $x_U$, every face of the cell is above the band (Lemma 1 of `cusp_chain_proofs.md`): at rest. If the state is at rest and $x_j\le\min(x_U,\frac12\kappa G_0\Delta_j)$, the direct hop of $j$ is in band and ends lower: impossible. So thr-stable implies at rest implies $\mathcal T_U$-stable, which implies $\mathcal A_\epsilon$-stable because its thresholds are lower. The equality is Theorem 1 there. The last statement: thresholds differ by at most $x_U-x_{U_1}$, and margins fall by $v_d$ per unit $w$. $\square$ Checked at 1600 well positions with no violation; the state was strictly behind the upper automaton at 235 of them and strictly ahead of the lower one at 32.

**Consequences (proved).** (i) $(\kappa+m^2)x_{U_1}\le f(0,m)-f(U,m)\le(\kappa+m^2)x_U$. (ii) **(H) on every window that reaches below $U_1$:** for $U-\epsilon<U_1<U$, $f(U-\epsilon)-f(U)\ge(\kappa+m^2)(x_{U_1}-x_{U-\epsilon})$. This uses only the friction below $U_1$ and says nothing about nuclei of several sites.

**Proposition 5.2 (derived).** Let $\phi_{\rm long}(\epsilon)$ be the motion per site and unit $w$, in the automaton $\mathcal A_\epsilon$, of the avalanches whose seed crosses a long parabola. Then
$$f(U_1,m)-f(U,m)\ \ge\ (\kappa+m^2)\int_0^{x_U-x_{U_1}}\phi_{\rm long}(\epsilon)\,d\epsilon .$$

*Derivation.* $f^{\mathcal A_0}=f_0-(\kappa+m^2)x_{U_1}=f(U_1)$. Raising the threshold of the long parabolas by $d\epsilon$ fires exactly the long sites that the well would fire in $d\epsilon/v_d$, with the same avalanches to first order, so $-\partial_\epsilon f^{\mathcal A_\epsilon}=\frac{m^2}{v_d}\phi_{\rm long}=(\kappa+m^2)\phi_{\rm long}$. The exchange of limit and expectation is not written out. $\square$

> **(Z)** In the zero-temperature automata $\mathcal A_\epsilon$, the avalanches seeded at parabolas wider than $\Delta_s$ carry a share of the motion bounded below, uniformly in $m$, $N$ and $\epsilon\le x_U-x_{U_1}$.

(Z) implies (H) on $[U_1,U]$. At $\epsilon=0$ it is a statement about the zero-temperature chain itself. It contains **no nucleus at all**: the question has become whether the width of the seed's parabola, a local property, is correlated with the size of the avalanche so strongly that a set of seeds of probability about $1-\varepsilon$ carries nothing.

- For marks independent of the landscape the share is exact: if each parabola is marked with probability $r$ by a coin, marked seeds carry exactly $r\kappa/(\kappa+m^2)$. (Z) is about marks tied to the width.
- For $\kappa G_0\ge\frac12$ and a given environment the avalanche is non-decreasing in the position at which the seed fires, hence in the width of its parabola (Lemma 4.4 with the positions after the hop). So wide seeds launch more, given the environment. What is not known is the joint law of the seed's position and its environment: the stationary law of the positions has no product form (`hard_questions.md` 6.2).

### 5.4 Is it more tractable than the tail bound?

- **Easier in kind.** (S1) and (Z) are one number each, with no tail, no conditioning on each $S$ as in (W-hq), no sum over shapes, and no saddle geometry. The flat, wide and gapped nuclei of problems B and D do not enter: they may exist and may have a power-law tail.
- **Not easier in substance.** They need a lower bound on a conditional mean of the avalanche. The only exact handle on means of avalanches is the tilt symmetry, and it gives totals. Every route I tried ends at the same object: the mean response to a local kick, conditioned on a local event (4.5, points 2 and 3).
- **Where a proof could come from.** (i) A conditional form of the tilt symmetry: an exact identity gives $\frac d{d\delta}\mathbb E[\sum_iu_i;\mathcal L]=P(\mathcal L)$ for events $\mathcal L$ that are invariant under the shift and evaluated **after** the push; (S1) needs the event evaluated before, and the difference is a flux of the event weighted by the centred total displacement, which I could not bound. (ii) (Z) by the Markov structure of the positions in the memoryless automaton. (iii) Positive association of the stationary law of positions: with the monotonicity above it would give (Z) for $\kappa G_0\ge\frac12$, up to the one-site law of the position. Not known.

## 6. One particle (task 4)

**Setting.** One site, heights on a grid of step $a$, Brownian force: the total force in cell $l$ is $\mathfrak f_w(l)=F(l)-m^2(la+\frac a2-w)$ with $F(l)=F(l-1)+\eta(l)$, $\eta$ independent centred Gaussians of variance $2\sigma a$; $E_w(k+1)-E_w(k)=-a\,\mathfrak f_w(k)$. Then $\mathfrak f_w(l+1)-\mathfrak f_w(l)=\eta(l+1)-m^2a$: **a random walk in $l$ with constant drift, and $w$ only shifts its level.** For the state $q$: $\mathcal E_q(y)=E_w(q+y)-E_w(q)$, $\tau^-$ the first $y$ with $\mathcal E_q<0$, $H=\max_{y\le\tau^-}\mathcal E_q$, the saddle $s=q+y^*$ at the first maximiser, $S^\ddagger=ay^*$. The **overshoot** is $\varphi_s=\mathfrak f_w(s)\ge0$, the force in the first cell beyond the saddle.

**Lemma 6.1 (proved on the grid).** Under the measure that counts triggers of kind (a), conditionally on the overshoot $\varphi_s$, the forces beyond the saddle are independent of everything before it (state, nucleus, well position, history). Their law is that of the walk started at $\varphi_s$ and conditioned on $\mathcal A^+$: "the energy falls by $\Gamma$ below the saddle before it rises above it". Moreover $S-S^\ddagger$ is a function of the forces beyond the saddle only.

*Proof.* Fix $w$ and grid points $q<s$. "The state at $w$ is $q$, and a trigger with saddle $s$ occurs in $(w,w+dw]$" is the intersection of an event in the cells below $s$ (the event $B_q$ of the factorisation; $\mathcal E_q$ stays in $[0,\Gamma]$ up to $s$ and is within $m^2S^\ddagger dw$ above $\Gamma$ at $s$) with $\mathcal A^+$, an event in the cells from $s$ on. The walk is a Markov chain and $s$ is a fixed index, so given $\mathfrak f_w(s)$ the two sides are independent. Sum over $(q,s)$ and integrate over $w$. For the last sentence: the saddle lies below the new state (`hard_questions.md` 1.3 (vii)), so the new state is the least point at rest ahead of $s$, and rest of a point ahead of $s$ involves only cells ahead of $s$. $\square$

**Consequence (exact).** $\mathbb E_{\rm trig}[S\mid\text{nucleus}]=S^\ddagger+g(\varphi_s)$ with $g$ a fixed function of the overshoot. In the continuum limit the overshoot is zero, $g$ is a constant $\bar S_+$, and **$S-S^\ddagger$ is independent of $S^\ddagger$** (**derived**: the limit of the conditioned laws is the open point of `hard_questions.md` 1.5). Then, with $\rho_a$ the rate of triggers of kind (a) and $\phi_a=\rho_a(\langle S^\ddagger\rangle+\bar S_+)$,
$$-\frac{\partial f}{\partial\Gamma}=\rho_a\Big\langle\frac S{S^\ddagger}\Big\rangle=\phi_a\,\frac{1+\bar S_+\langle1/S^\ddagger\rangle}{\langle S^\ddagger\rangle+\bar S_+}\ \ge\ \frac{\phi_a}{\langle S^\ddagger\rangle_{\rm trig}},\qquad\longrightarrow\ \phi_a\,\langle1/S^\ddagger\rangle_{\rm trig}\ \ (m\to0),$$
using $\langle1/S^\ddagger\rangle\ge1/\langle S^\ddagger\rangle$. **The averages are plain averages over triggers. No weighting by $S$ is left: $\chi\to1$.**

**Uniformity in $m$ (derived).** With $S_\Gamma=(\Gamma^2/\sigma)^{1/3}$, $D_\Gamma=(\sigma\Gamma)^{1/3}$: put $u=S_\Gamma\tilde u$ and $F=D_\Gamma\tilde F$. The energy divided by $\Gamma$ is the model with $\sigma=\Gamma=1$ and well strength $\mu=m^2S_\Gamma/D_\Gamma=m^2\Gamma^{1/3}\sigma^{-2/3}$. So
$$f(0,m)-f(\Gamma,m)=(\sigma\Gamma)^{1/3}\,g_1(\mu),\qquad-\frac{\partial f}{\partial\Gamma}=\frac1{S_\Gamma}\,\tilde\varphi(\mu),\qquad\tilde\varphi=\tfrac13(g_1+\mu g_1')\ \ge\ \frac{\tilde\phi_a(\mu)}{\langle\tilde S^\ddagger\rangle_\mu}.$$
(H) for one particle is therefore: $\langle\tilde S^\ddagger\rangle_\mu$ stays bounded and $\tilde\phi_a(\mu)$ stays positive as $\mu\to0$. Both are properties of one path over a stretch of order one, on which the well is a drift of order $\mu$.

- $\tilde\phi_a\to1$: the motion without barrier and the triggers of kind (b) are of the size of the nucleus (Proposition 2.2 (i) holds for any model), and the mean avalanche diverges.
- Tightness of the nucleus is **argued**, not proved: confinement of the energy in $[0,\Gamma]$ over a length $L$ has probability exponentially small in $L/S_\Gamma$ under the free law, by the Markov property (the one-site chaining of the companion note). The trigger law reweights by rest, by $S^\ddagger$ and by $\mathcal A^+$. I did not control these weights as $a\to0$.
- **Against the archive's numbers:** $g_1(0)=1.56$ gives $\tilde\varphi(0)=0.52$; $\langle\tilde S^\ddagger\rangle=2.0$ gives the lower bound $0.50\,\tilde\phi_a$. Consistent, with a harmonic mean of $S^\ddagger$ of $1.92\,S_\Gamma$, the "$3/c_1$" of `brownian_force_gamma.md` 4.2.
- **Other one-site landscapes.** Independent cells (random field): the law beyond the saddle depends on the nucleus through the well force at the saddle, a shift $m^2S^\ddagger$ that vanishes with $m$; exact independence is lost and asymptotic independence remains (**argued**). One site of the cusp chain: as $m\to0$ every hop is downhill, every nucleus is one cusp, and $-\partial_Uf=G_0(\kappa+m^2)\phi_a/x_U$ at every $U$; exact, with nothing to select.

**What uses that there is one site.**

1. The saddle is one point, and the landscape used by the avalanche lies entirely beyond it. For $N>1$ the avalanche uses the landscape of the other sites ahead of the **state**, and that landscape is conditioned by rest jointly with the nucleus.
2. The landscape is a Markov chain in the direction of motion, so the saddle is a regeneration point. A chain is not Markov in height (`literature_approaches.md` 2.5).
3. There is one pass. For $N>1$ the passes of different sites compete, and the one that fires is chosen by its surroundings. That choice is the selection.
4. Monotonicity plays no part in the one-site argument. For $N>1$ it is the only tool and it points the wrong way (4.5).

## 7. Verdict (task 5), and two remarks asked for by the coordinator

### 7.1 Verdict

**Proved, for the cusp chain with widths $\Delta_-+$ exponential, any $N$, any $m$:**

- for every $U\ge U_1$: $(\kappa+m^2)x_{U_1}\le f(0,m)-f(U,m)\le(\kappa+m^2)x_U$, and (H) on every window that reaches below $U_1$;
- the activated share of the motion is at least $\frac\kappa{\kappa+m^2}\mathbb E[\Delta;\Delta>\Delta_s]/\mathbb E\Delta$;
- for $U_1<U\le4U_1$: the lower derivative of $-f$ in $U$ is at least $\frac{2\lambda G_0m^2}{x_U}\mathbb E_{\rm fix}[\mathcal S_k;L_k^0]$, which is $\phi_{\rm simple}/s_1$ (the identification with the share of motion is derived);
- Lemmas G, M, 3.1, 4.4, 4.5 and Propositions 2.2, 2.3, 4.1 to 4.3.

**Not proved: (H) at any level above $U_1$ on a window that stays above $U_1$.** The statement that remains is (S1): $\phi_{\rm simple}\ge p$ uniformly in $m$ and $N$. A sufficient zero-temperature form is (Z).

**Where the surgery stops: step (d), and only there.** After the surgery the compact trigger exists, at the same well position, with the same state, at a bounded and explicit cost in probability. The avalanche it launches is not bounded below by the original one, pathwise (4.5), and in the mean it would need (FE). The line at which every attempt stops is the same: *a bound on the mean response of the state to a bounded local kick, conditionally on a local event of small probability.* Order and the tilt symmetry give that mean unconditionally and give nothing conditionally.

**What the attempt changes.** Step 5 in its weak form, on this chain, no longer needs any statement about nuclei: not their width, not their tail, not their number of hops. It needs one zero-temperature-like statement about which local moves launch the large avalanches.

### 7.2 Where locality is used, and the fully connected chain

**Where the note uses that a hop kicks a few neighbours by an amount of order one.**

- **Nowhere in what is proved in Sections 1 to 3 and 5.3.** Lemmas G, M, 1.1, 1.2, 3.1, 4.4, 4.5, Propositions 2.1 to 2.6, 3.3, 4.1 to 4.3, 5.1 hold for any elastic kernel with $G_{ij}>0$, equal diagonal entries and row sums $1/(\kappa+m^2)$, the fully connected one included.
- **Used:** in 4.3, that far helpers lower the pass by little (decay of $G_r$); in 4.5, in the mechanism of the counterexample (the sealed helper is an obstacle **next to** the seed, and the helper's hop kicks the seed's neighbours by order one); in 4.6, only through $\sum_jG_{kj}<\infty$; and in every heuristic reason given for expecting (S1), which treats the pivot's kind as a local property and the size of the avalanche as a property of the surroundings at large scale.

**The fully connected cusp chain** (elastic term $\frac c2\sum_i(u_i-\bar u)^2$; $G_0\to1/(\kappa+c+m^2)$, $G_{ij}=c/[N(\kappa+m^2)(\kappa+c+m^2)]$ for $i\ne j$). **Derived**, under the branching description of fully connected avalanches used in `step6_lower_bound.md` 7.1 and for $N$ far above the avalanche cutoff:

- $\kappa G_0<1$, so uphill hops and several-hop nuclei exist above $U_1$. A helper lowers the pass of the top site by $O(1/N)$ and joins the nucleus when its uphill cost is below that; the number of such helpers is of order one, with a mean of order $\varepsilon$, whatever the avalanche. So $S^\ddagger$ has a bounded mean.
- The avalanche is a first passage of the collective walk. Given the total width $y$ hopped by the nucleus and its top site, its mean is proportional to $y$ (Wald), and the other sites are exchangeable: which site fires first, and whether it has a helper, is independent of how ready the collective walk is. So $\mathbb E[S\mid\text{nucleus}]=A\,y$ with one constant $A\sim1/m^2$, the simple triggers carry the share $\mathbb E[y;{\rm simple}]/\mathbb E[y]$ of the motion, and since $y\ge(\kappa+m^2)S^\ddagger/\kappa$ for a long top, $\langle1/S^\ddagger\rangle_S\ge(\kappa+m^2)/(\kappa\,\mathbb E_{\rm trig}\,y)$. **(H) holds there, for a trivial reason: exchangeability removes the selection.** (FE) holds too: sealing a few sites out of $N$ changes the collective walk by $O(1/N)$, so the surgery of Section 4 would go through.
- So the fully connected model is **not a test of step 5**, in the opposite way to step 6. There, statements natural for local kicks fail because every site launches the same avalanche. Here that same fact makes the launching site irrelevant, and (H) true. The difficulty of (S1) is purely finite-dimensional: the seed's neighbourhood is correlated both with the kind of pivot and with the avalanche. Any proof of (S1) must use something the fully connected model has for free and the chain does not.

## 8. Checks

Exact enumeration on rings of 4 to 8 sites (`run_all.sh`, about 45 seconds). They test lemmas and hunt for counterexamples. None bears on (H).

| Check | Cases | Failures |
|---|---|---|
| state from the search against the least node at rest in a box, by brute force | 100 | 0 |
| forward-only search against search with backward hops (Lemma M, cusp chain) | 3200 | 0 |
| escape implies monotone escape (Lemma M, height grid, random field) | 48 000, of which 23 516 with an escape | 0 |
| Lemma 3.1: rest just above $\theta_k$, none just below | 9674 | 0 |
| sandwich of Proposition 5.1 | 1600 well positions | 0 |
| kind (b): new state is the tie node, short hops only | 187 | 0 |
| nucleus below the avalanche, hop by hop | 1600 triggers | 0 |
| surgery (c') gives a simple trigger at rest just above | 96 | 0 |
| avalanche after surgery against before, statement (d) | 96 | ratio 0.019 to 2.19 |
| Lemma 4.5 (push dominates pull) | 2236 | 0 (16 of 957 with the smaller push and $\kappa G_0<\frac12$) |
| rest after shortening a short width | 1232 | lost in 1045 |
| rest after lengthening a short width, staying short | 1442 | lost in 0 |
| tilt symmetry, local (numerical, 4000 samples) | 3 pushes | within 0.7 standard errors |

Parameters of the three driven rings: $N=8$, $\kappa=\Delta_-=1$, $m^2=0.03$, $\lambda=0.5$, $U=3U_1$ ($\varepsilon=0.31$), $c=0.15$, 0.5, 2 ($\kappa G_0=0.77$, 0.57, 0.33). Among their 1600 triggers: 1277 simple, 100 long top with helpers, 36 short top, 187 of kind (b).

## 9. Errors and limits

1. **(H) is not proved.** (S1) and (Z) are reductions. I have no evidence for them beyond the archive's numerics on the friction sum.
2. **Range.** Sections 3 and 4 assume $U\le4U_1$, so that a site crosses a cusp in band only with margin at most $x_U$ (Lemma 1.1). Theorem 6.3 is used only in 4.6.
3. **Proposition 2.3** assumes that the least configuration at rest exists for the two-sided stationary landscape and has a finite mean. Not proved.
4. **Ties.** Events of probability zero are ignored throughout. Corollary 3.4 uses the almost sure stability of an avalanche under a small change of one width and of the level; I did not write this out.
5. **Friction identity.** I use only the inequality $-\partial_Uf\ge\varphi$. Its equality, the upper bound in (2.1) and item 4 of Proposition 2.6 are derived.
6. **Proposition 5.2** differentiates under the expectation without proof.
7. **Section 4.6**: summability over helper sets is argued. **Section 4.5, point 3** rests on an assumed power law of avalanche sizes.
8. **Section 6**: exact on the grid given the overshoot. The continuum statement and the tightness of the nucleus are not proved. The independence is for Brownian forces; for other one-site landscapes it is asymptotic.
9. **Section 7.2** on the fully connected chain is a derivation in the branching picture, not a proof, and I ran nothing on that model.
10. **Enumerations are small**: rings of 4 to 8, one seed per parameter set, 96 surgeries. A failure of a lemma that needs a nucleus of four or more sites would not show. The lemmas are proved independently of them.
11. **An error of mine, found and corrected.** In the first runs each copy of a system drew its own new widths, so copies disagreed about the landscape beyond the stored part; this showed as a failed sandwich check. The landscape is now shared by all copies. A second false alarm came from comparing states at trigger instants, where ties decide; the comparison is now made half way between triggers. All numbers quoted are from the corrected code.
12. **A claim I did not make.** I expected $\phi_b\to0$ as $m\to0$. I can prove only the bound of Proposition 2.2, which is small when $\varepsilon$ is small and does not vanish with $m$.
13. **Lemma M** may be part of Theorem A of `continuous_system.md`, whose proof is not in the archive. I did not find it stated in the notes I read.
14. **Read:** `literature_approaches.md` to Section 2.5; `hard_questions.md`, `conditioning_on_rest.md`, `nuclei_in_the_order.md`, `friction_identity_tested.md` in full; `cusp_chain_proofs.md`, `the_gap.md`, `sandwich_attempt.md`, `continuous_system.md`, `brownian_force_gamma.md` in full; `proposals_worked.md` 2; `new_proposals.md` 4; `cusp_numerics.md` 7 to 11; `step6_lower_bound.md` 1, 2, 6, 7; the archive's `nucleus.py` and `q6_cusp.py` (read, not run, not modified). Aizenman and Grimmett's paper was not consulted; the scheme is as described in `literature_approaches.md`, from memory there.

## Files

All in `/home/claude/work/lemma5/`; each runs with `python3 -I`.

- `cusp_exact.py`: the rule on a small ring by exact minimax search on hop vectors (systems as positions plus widths ahead, shared landscape); brute-force check of the state.
- `drive.py`: drives a ring and tests Lemma 3.1, Propositions 2.2, 4.1, 4.3, 5.1 and statement (d), case by case. Outputs `drive_c0.15.out`, `drive_c0.5.out`, `drive_c2.out`.
- `claimF.py`, `gridF.py`: Lemma M on the cusp chain and on a height grid. Outputs `claimF.out`, `gridF.out`.
- `pushpull.py`: Lemma 4.5. Output `pushpull.out`.
- `sts_check.py`: numerical check of the identity of Proposition 2.3. Output `sts_check.out`.
- `run_all.sh`, `brute.out`.
- `/home/claude/out/step5_weak_form_attempt.md`: this note.

Nothing in the archive, the uploads or the existing notes was changed.
