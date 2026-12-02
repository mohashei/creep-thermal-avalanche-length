# Step 6: timing without the seed

30 November 2026 (UTC). Written by Claude (subagent). Nobody has checked this note.

This note continues `step6_aftershock_attempt.md` ("the first note"). "Part 1" is `step6_lower_bound.md`, "part 2" is `step6_lower_bound_part2.md`, "the seed note" is `seed_conditional_bounds.md`. It takes the six questions that the verdict of the first note left open. All six tasks are written up.

## 0. Summary

Statuses: **proved** (complete proof here), **derived** (computed under stated assumptions that are not proved), **argued**, **refuted**, **open**.

| # | Statement | Status | Where |
|---|---|---|---|
| 1 | Overlap identity: $D_{22'}=\frac{m^4}{N}\int_0^1dr\sum_y\mathbb E[K^g_yK^{g^r}_y\,\Gamma(c_y(g),c_y(g^r))]$, every term $\ge0$, any jitter law | proved | 1.2 |
| 2 | Sparse random graph, tree limit, $aK\ll1$: $D_{22'}=\chi\,\bar g_1\frac{\delta}{m^2}\cdot\frac{2}{1+\sqrt{1+2n\bar g_1}}$, $n=\delta K/(p_0m^4)$, for $\pm1$ ($\bar g_1=1$) and Arrhenius ($\bar g_1=2\ln2$) jitter | derived | 2 |
| 3 | The timing of the bulk **is** narrowed there, by $n^{-1/2}$; the scaling variable is $n\simeq aKc/m^2$, not $aK$ | derived | 2.7 |
| 4 | First note, 7.4: "(B) is probably not necessary; $D_{22'}\approx\frac49$ of linear response in the tree" | **refuted** for the tree (derived) | 2.7 |
| 5 | Series toy with many fresh barriers violates the sum rule $\frac{d}{dr}\mathbb E\lvert T-T^r\rvert_{r=0}=a\bar g_1$; its $\frac49$ is not attained by an automaton with independent thresholds | proved for the toy | 2.8 |
| 6 | One fresh barrier (gate): $R_{\rm cut}/S\simeq1$, yet $\mathrm{Var}/Q_0\ge\frac34$ and $Q_1/Q_0\ge\frac12$ | proved | 2.8 |
| 7 | "$Q_1\ge\kappa\times$ linear response" is the overlap hypothesis (O$_\kappa$): $\mathcal O_1\ge\kappa$; under it $D_{22'}\ge\kappa\vartheta_-\chi_\delta\bar g_1\delta/m^2$; for Arrhenius jitter without truncation or logarithm | proved | 3.1 |
| 8 | $Q_r$ convex, so $\mathcal O_1\ge2D_{22'}/(\vartheta D_{\rm LR})-1$: near linear response (O) is necessary | proved | 3.1 |
| 9 | Timers: any threshold whose own jitter decides a piece in a share of the histories contributes; the trigger is one case | proved | 3.2 |
| 10 | (B′) implies (O); the converse fails; (O) is strictly weaker | proved (implication, gate); derived (tree) | 3.3 |
| 11 | (O) holds in dimension zero; holds in the tree for bounded $n$ and fails as $n\to\infty$; fails in the fully connected model | proved; derived; derived | 3.4 |
| 12 | (O) for the line | **open** | 3.4, 7 |
| 13 | Line: a site is the edge of an avalanche at rate exactly $2p_0m^2$; no dependence on $\zeta$, no logarithm | proved | 4.1 |
| 14 | Line: weighted number of threads with margin below $y\le\kappa_{\min}$ is $y\,\mathfrak b\,e^{\pm c_\varphi y}$ | proved | 4.2 |
| 15 | Line: $\mathfrak b\sim L^{2-\zeta}$ | argued (two scaling counts); open | 4.2 |
| 16 | Line: margin and feeding are exactly independent (a held site decouples the two halves) | proved (open chain) | 4.3 |
| 17 | Line: $\mathfrak b_F\simeq p_0\bar\kappa\,C_K\,\mathfrak b$: no power of $L$, no logarithm, if the edge aftershock factor $C_K$ is bounded | derived; $C_K$ open | 4.3 |
| 18 | Series toy, Arrhenius jitter, fresh barriers: needed only $\simeq2\ln2/\ln\Theta$ (logarithmic); pre-empting only: no narrowing, exactly; both kinds: $0.62\,\bar g_1$ ($\pm1$: $\frac49$) | exact for the toy | 5 |
| 19 | Sojourn of a site in a well: survival $\bar\Phi(F_e(w))/\bar\Phi(F_e(w_{\rm in}))$ given the rest; the age tail is the lower tail of the gain of the profile at fixed height | proved | 6.1 |
| 20 | Unweighted age: $P(\text{entry age}\ge a)\le4V_t/a^2$; share of avalanches with an old seed $\le(c_\varphi/p_0)\,4V_t/a^2$; in the scaled variable, $C(a\,m^\zeta)^{-2}$ | proved, given $V_t\le w_2m^{-2\zeta}$ | 6.2 |
| 21 | $S^2$-weighted age and break-up of one avalanche, for $a\,m^\zeta\ge\Lambda L^{(d+\zeta-2)/2}$ (line: $L^{(\zeta-1)/2}$) | derived (Hölder; avalanche exponents) | 6.3 |
| 22 | The same at $a\,m^\zeta$ of order one | **open** | 6.3 |
| 23 | Line, Arrhenius jitter: lower bound from the timer hypothesis (T$_{\rm Arr}$), with no logarithm of the system size | proved as an implication | 7.1 |
| 24 | (B′), (O) or (T$_{\rm Arr}$) for the line; equivalently, at first order, $\mathfrak b\le CL^{2-\zeta}$ and $C_K\le C$ | **open** | 7 |

**In one paragraph.** The two-history quantity is exactly the linear-response value times an overlap of two histories (row 1), and no threshold has to be singled out. In the sparse random graph the overlap is computed (row 2): the timing of the bulk is narrowed as $n^{-1/2}$ with $n\simeq aKc/m^2$, for both jitter laws, so there (B) fails together with the lower bound and the first note's reading of its series toy is withdrawn. A bounded number of foreign barriers per path costs a bounded factor. On the line the rate of the events that can feed a thread from outside is exactly $2p_0m^2$, margin and feeding are exactly independent, and what remains unproved is a pair of aftershock second moments. Nothing proved here replaces (B′).

## 1. Setting, notation, and one exact identity

### 1.1 Notation

All of part 1, Section 1, is kept: sites $i$, wells $k$, thresholds $e=(i,k)$ with $\theta_e$ independent of density $\varphi$ (assumption (I)), $|\ln\varphi(\theta)-\ln\varphi(\theta')|\le c_\varphi|\theta-\theta'|$ (assumption (R)), stationarity in $w$ (assumption (S)), force $f_i=c\sum_{j\sim i}(u_j-u_i)+m^2(w-u_i)$, the state $n_g(w)$ of copy $g$, which uses the thresholds $\theta_e-\delta g_e$, and $\bar u_g(w)$ its mean position. $a=\delta/m^2$. $\rho$ is the rate of avalanches per unit $w$, $\langle\cdot\rangle$ the average over avalanches, $p_0$ the density at zero of the distance to threshold, so that $\rho=Np_0m^2$ and $\langle S\rangle=1/(p_0m^2)$. $\chi=m^4\langle S^2\rangle/2\langle S\rangle$.

- $g=(g_e)$: independent jitters with a common law, independent of the landscape. $\bar\mu(c)=P(g\ge c)$. $\bar g_1=\mathbb E|g-g'|=2\int\bar\mu(1-\bar\mu)\,dc$ for two independent draws: $1$ for $\pm1$ jitter, $2\ln2$ for Arrhenius jitter $g=-\ln E$ ($E$ a unit exponential).
- $g^r$: $g$ with each coordinate replaced by an independent draw with probability $r$, independently. $g^1=g'$ is an independent history.
- $D_{22'}=m^4N\,\mathbb E\,\mathrm{Var}_g\,\bar u_g(w)$. The **linear-response value** is $D_{\rm LR}=\chi\,\bar g_1\,\delta/m^2$.
- For a threshold $y$: the frozen copy ($\theta_y=+\infty$) and the kicked copy ($\theta_y=-\infty$) of part 1, 1.2; $F^y_g(w)$ the frozen force; $K^g_y(w)=\sum_i[u_i(n^{\rm ki}_g(w))-u_i(n^{\rm fr}_g(w))]$ the kick avalanche (written $S^{\rm kick}_g$ in part 1). Neither contains $g_y$ or $\theta_y$.
- $c_y(g)=(\theta_y-F^y_g(w))/\delta$, the value of $g_y$ at which $y$ switches at $w$; $+\infty$ if the site has not reached the well.
- $\Gamma(c,c')=\bar\mu(c\vee c')\,[1-\bar\mu(c\wedge c')]\ \ge0$.
- $Q_r=\sum_y\mathbb E_g[D_yf(g)\,D_yf(g^{r,y})]$ for $f=\bar u_g(w)$ at fixed landscape, as in part 1, Theorem 2.1: $Q_r\ge0$, non-increasing in $r$, $\int_0^1Q_r\,dr=\mathrm{Var}_gf$, $Q_1=\sum_y\mathrm{Var}(\mathbb E[f|g_y])$, $Q_0=\sum_y\mathbb E\,\mathrm{Var}_{g_y}f$.

### 1.2 The overlap identity

**Theorem 1.1 (proved).** Fix the landscape and $w$, and let $f=\bar u_g(w)$ be square integrable in the jitters. Lemma 3.1 of part 1 is the only property of the automaton used.

1. For every $r\in[0,1]$,
$$Q_r=\frac1{N^2}\sum_y\mathbb E_g\Big[K^g_y(w)\,K^{g^r}_y(w)\ \Gamma\big(c_y(g),c_y(g^r)\big)\Big],$$
and every term is non-negative.
2. Hence $D_{22'}=\dfrac{m^4}{N}\displaystyle\int_0^1dr\sum_y\mathbb E\Big[K^g_yK^{g^r}_y\,\Gamma\big(c_y(g),c_y(g^r)\big)\Big]$, and $\tfrac12m^4N\,\mathbb E(\bar u_g-\bar u_{g^r})^2=m^4N\int_0^r\mathbb EQ_s\,ds$.
3. Assume (I), (R), and (S) for the ensemble whose thresholds are $\theta-\delta g$ (density $\tilde\varphi_\delta(F)=\int\varphi(F+\delta x)\,\mu(dx)$, cusp $\chi_\delta$). Then
$$m^4N\,\mathbb E\,Q_0=\vartheta\ \chi_\delta\,\bar g_1\,\frac{\delta}{m^2},\qquad\vartheta_-\le\vartheta\le\vartheta_+,\qquad\vartheta_\pm=\frac{\int e^{\pm c_\varphi\delta|x|}k(x)\,dx}{\int e^{\mp c_\varphi\delta|x|}\mu(dx)},\quad k=\frac{2\bar\mu(1-\bar\mu)}{\bar g_1}.$$
For jitter in $[-1,1]$, $e^{-2c_\varphi\delta}\le\vartheta\le e^{2c_\varphi\delta}$. For Arrhenius jitter $\vartheta_\pm$ are finite when $c_\varphi\delta<1$, and $\vartheta_\pm=1+O(c_\varphi\delta)$; no truncation of the jitter is needed.

*Proof.* 1. By Lemma 3.1 of part 1, $f=\bar u(n^{\rm fr}_g)+N^{-1}K^g_y\mathbb 1\{g_y\ge c_y(g)\}$, and $n^{\rm fr}_g$, $K^g_y$, $c_y(g)$ do not contain $g_y$. So $D_yf(g)=N^{-1}K^g_y[\mathbb 1\{g_y\ge c_y(g)\}-\bar\mu(c_y(g))]$. In $g^{r,y}$ the coordinate $y$ is $g_y$ and the others are those of $g^r$, so $D_yf(g^{r,y})=N^{-1}K^{g^r}_y[\mathbb 1\{g_y\ge c_y(g^r)\}-\bar\mu(c_y(g^r))]$. Integrate over $g_y$, which is independent of everything else in the product: $\mathbb E[(\mathbb 1\{g\ge c\}-\bar\mu(c))(\mathbb 1\{g\ge c'\}-\bar\mu(c'))]=\bar\mu(c\vee c')-\bar\mu(c)\bar\mu(c')=\Gamma(c,c')$, because $\bar\mu(c)\bar\mu(c')=\bar\mu(c\vee c')\bar\mu(c\wedge c')$. $K\ge0$ and $\Gamma\ge0$. 2. Theorem 2.1 of part 1, items 2 and 4. 3. $K^g_y$ and $F^y_g$ do not contain $\theta_y$, which is independent of the rest. So $\mathbb E_{\theta_y}\Gamma(c_y,c_y)=\int\varphi(\theta)\,\bar\mu(1-\bar\mu)\big(\tfrac{\theta-F}{\delta}\big)d\theta=\tfrac12\delta\bar g_1\int\varphi(F+\delta x)k(x)\,dx$. Copy $g$ is an unjittered copy of the ensemble with density $\tilde\varphi_\delta$, and $F^y_g$, $K^g_y$ are its frozen force and kick avalanche. The trigger formula for that ensemble (part 1, Lemma 1.1) gives $m^2\sum_y\mathbb E[\tilde\varphi_\delta(F^y_g)(K^g_y)^2]=\tilde\rho\langle\tilde S^2\rangle=2N\chi_\delta/m^4$. So $\vartheta$ is a weighted average of $\int\varphi(F+\delta x)k(x)dx\,/\,\tilde\varphi_\delta(F)$, and (R) bounds numerator and denominator by $\varphi(F)$ times the integrals shown. For Arrhenius jitter $\bar\mu(x)\simeq e^{-x}$ as $x\to+\infty$ and $1-\bar\mu(x)=\exp(-e^{-x})$ as $x\to-\infty$, so all four integrals converge for $c_\varphi\delta<1$. $\square$

**Reading.** $D_{22'}$ is the linear-response value times an **overlap**:
$$D_{22'}=\vartheta\,\chi_\delta\,\bar g_1\frac{\delta}{m^2}\ \int_0^1\mathcal O_r\,dr,\qquad\mathcal O_r:=\frac{\mathbb EQ_r}{\mathbb EQ_0}=\frac{\sum_y\mathbb E[K^g_yK^{g^r}_y\Gamma(c_y(g),c_y(g^r))]}{\sum_y\mathbb E[(K^g_y)^2\Gamma(c_y(g),c_y(g))]}\in[0,1],$$
non-increasing in $r$, $\mathcal O_0=1$. A threshold contributes to $\mathcal O_r$ when it is within reach of its force in both histories at once ($\Gamma>0$ needs both $c_y(g)$ and $c_y(g^r)$ in the range of the jitter) and what it would launch in one history overlaps what it would launch in the other. For $\pm1$ jitter $\Gamma=\frac14$ if both $c$ lie in $(-1,1]$ and $0$ otherwise. No threshold is singled out: the sum runs over all of them.

**Corollary 1.2 (proved).** Let all jumps have length one. Let $\|n-n'\|_1=\sum_i|n_i-n'_i|$ and let $|K^g_y\cap K^{g^r}_y|$ be the number of thresholds toppled in both kick avalanches. Then
$$\frac{d}{dr}\,\mathbb E\,\|n_g(w)-n_{g^r}(w)\|_1=2\sum_y\mathbb E\Big[\big|K^g_y\cap K^{g^r}_y\big|\ \Gamma\big(c_y(g),c_y(g^r)\big)\Big].$$

*Proof.* For a threshold $v=(i,k)$ let $f_v=\mathbb 1\{n_{g,i}(w)>k\}$. By Lemma 3.1 of part 1, $f_v=\mathbb 1\{n^{\rm fr}_{g,i}>k\}+\mathbb 1\{v\in K^g_y\}\mathbb 1\{g_y\ge c_y(g)\}$, where $v\in K^g_y$ means $n^{\rm fr}_{g,i}\le k<n^{\rm ki}_{g,i}$. As in the theorem, $\mathbb E(f_v(g)-f_v(g^r))^2=2\int_0^r\sum_y\mathbb E[\mathbb 1\{v\in K^g_y\}\mathbb 1\{v\in K^{g^s}_y\}\Gamma]\,ds$. Sum over $v$: $\sum_v(f_v(g)-f_v(g^r))^2=\|n_g-n_{g^r}\|_1$. $\square$

So the mean number of thresholds on which two histories disagree is governed by the **intersection** of the kick avalanches, and the squared distance of the mean positions by the **product** of their sizes. The two are used against each other in Section 2.6.

## 2. Task 1: the sparse random graph, decided

### 2.1 Model, regime, result

**Model RN$(K,\kappa)$** (part 2, 5.2; first note, 7.3): unit jumps; each threshold has $K\ge2$ target sites drawn at random; a toppling lowers the force on its own site by $\sigma_0=c+m^2$, $c=K\kappa$, and raises the force on each target by $\kappa$. The force is non-decreasing in the wells of the other sites, so the order facts of part 1 and Lemma 3.1 of part 1 hold, and with them Theorem 1.1.

**Assumption (T), the tree limit** $N\to\infty$, as in the first note: (T1) a site receives kicks as a Poisson process of rate $K$ per unit $w$, independent of its own landscape; (T2) the topplings that kick a given site within a bounded stretch of $w$ belong to different avalanches, are uniformly chosen among all topplings, and what happens to them and to their ancestors is independent from one to the other; an avalanche is a critical branching tree in which every toppling causes on average $1-\varepsilon$ topplings.

Since $\langle S\rangle=1/\varepsilon$ for such a tree and $\langle S\rangle=1/(p_0m^2)$ exactly, $\varepsilon=p_0m^2$. $p_0$ is of order $1/c$. $\sigma^2$ is the variance of the number of topplings caused by one toppling; $\langle S^2\rangle\simeq\sigma^2/\varepsilon^3$.

**Regime.** $aK\ll1$ (a site receives a foreign kick in a stretch $a$ with small probability), $\delta\ll\kappa$, $m^2\ll c$, jitter law with a finite second moment. Everything is kept to first order in $aK$, $\delta/\kappa$, $m^2/c$. The parameter
$$n:=\frac{aK}{\varepsilon}=\frac{\delta K}{p_0\,m^4}\ \simeq\ aK\,\frac{c}{m^2}$$
is **not** assumed small. It is the mean number of foreign kicks that fall within a stretch $a$ of the toppling of some ancestor of a typical toppling.

**Theorem 2.1 (derived under (T), in this regime).** For any jitter law, with $\Delta_r:=\mathbb E|\tau-\tau^r|$ the mean difference, between histories $g$ and $g^r$, of the toppling time of a uniformly chosen toppling:
$$\frac{K}{\varepsilon}\,\Delta_r=\sqrt{1+2n\bar g_1r}-1,\qquad\frac{\mathbb EQ_r}{\mathbb EQ_0}=\frac{1}{\sqrt{1+2n\bar g_1r}},\qquad D_{22'}=\chi\,\Delta_1=\chi\,\bar g_1\,\frac{\delta}{m^2}\ \frac{2}{1+\sqrt{1+2n\bar g_1}}.$$
So $D_{22'}/D_{\rm LR}=1-\tfrac12n\bar g_1+O(n^2)$ for $n\ll1$ and $D_{22'}/D_{\rm LR}\simeq\sqrt{2/(n\bar g_1)}$ for $n\gg1$, where $D_{22'}\simeq\chi\sqrt{2\bar g_1\,p_0\,\delta/K}$. The jitter law enters through $\bar g_1$ only: $1$ for $\pm1$, $2\ln2$ for Arrhenius. Relative corrections are $O(aK)+O(\delta/\kappa)+O(m^2/c)+O(c_\varphi\delta)$.

The derivation is 2.2 to 2.5. Two independent checks are in 2.6.

### 2.2 The toppling time of one threshold

$T_e(g)$ is the position of the well at which copy $g$ topples threshold $e$; $T^0_e=T_e(0)$; $\tau_e=T_e(g)-T^0_e$ is the **shift**.

**Lemma 2.2 (arrival rule; proved for RN).** Let $R^g_i(w)$ be the number of kicks site $i$ has received in copy $g$. The force on $i$ in well $k$ is $m^2w+\kappa R^g_i(w)-\sigma_0k+{\rm const}_i$. So $T_{i,k}(g)$ is the first $w$ at which $m^2w+\kappa R^g_i(w)$ reaches $H_{i,k}(g):=\max_{k'\le k}[\theta_{i,k'}-\delta g_{i,k'}+\sigma_0k']-{\rm const}_i$. It is either the arrival time of a kick or a time at which the drive alone crosses the level.

*Proof.* The force formula is the model. Site $i$ has left well $k$ when it has left every well $k'\le k$. $\square$

**Proposition 2.3 (median rule; derived).** Let $e$ be toppled in the unjittered copy at $T^0$, let the last kick on its site before $T^0$ that is not the one that topples it arrive at $T^0-s$ from the toppling of a threshold $c$, and the first one after $T^0$ at $T^0+s'$ from $c'$. Then, except on an event of probability $O((aK)^2+\delta/\kappa)$,
$$\tau_e=\mathrm{med}\big(\tau_c-s,\ \xi_e,\ \tau_{c'}+s'\big),\qquad\xi_e=\begin{cases}\tau_\pi&\text{if }e\text{ is toppled by the kick of its parent }\pi,\\-a\,g_e&\text{if }e\text{ is a trigger.}\end{cases}$$
By (T), $s,s'$ are independent exponentials of rate $K$, and $c,c'$ are uniformly chosen topplings whose shifts are independent of each other, of $\xi_e$ and of $s,s'$.

*Derivation.* Let $R$ be the number of kicks received when $e$ topples in the unjittered copy. If $e$ is toppled by a kick, the overshoot $y\in(0,\kappa)$; unless $y<O(\delta)$ or $\kappa-y<O(\delta)$ (probability $O(\delta/\kappa)$), Lemma 2.2 says that in copy $g$, for $w$ within $O(a)$ of $T^0$, $e$ is toppled exactly when $R^g_i(w)\ge R$: the drive and the jitter of $e$ move the level by $O(\delta)$, less than the distance to the next multiple of $\kappa$. So $T_e(g)$ is the $R$-th smallest arrival time. The arrival times in copy $g$ are $T^0-s+\tau_c$, $T^0+\tau_\pi$, $T^0+s'+\tau_{c'}$, and others further away. Shifts are of order $a$ (bounded by $a$ for jitter in $[-1,1]$ by the sandwich (O5) of part 1; with an exponential tail on the early side for Arrhenius jitter). A fourth kick interchanges with these three with probability $O((aK)^2)$. The $R$-th smallest is then the middle one of the three. If $e$ is a trigger, the level is crossed by the drive at $T^0-ag_e$ when exactly $R$ kicks have arrived; before the $R$-th arrival the level is out of reach, and at the $(R+1)$-th it is passed. So $e$ topples at the later of $T^0-ag_e$ and the first of the two arrivals, or at the second arrival if that comes first: again the middle one of three. $\square$

- A kick that arrives shortly **before** makes $e$ wait for it (a *needed* barrier, a maximum); a kick that arrives shortly **after** can come first and topple $e$ (a *pre-empting* barrier, a minimum). These are the two events of the first note, 7.3, item 4.
- The weak link (own jitter of a kick-toppled threshold) has probability $O(\delta/\kappa)$ per node against $O(aK)$ for a barrier. Their ratio is $m^2/c$. It is dropped.
- **The two kinds do not alternate at random, and the foreign times are not fresh.** The foreign shifts $\tau_c,\tau_{c'}$ have the law of the shift of a typical toppling, which is the unknown.

### 2.3 One history

A uniformly chosen toppling has depth $d$ (number of ancestors) with $P(d)=\varepsilon(1-\varepsilon)^d$: the mean number of topplings at depth $d$ is $(1-\varepsilon)^d$ and the mean size is $1/\varepsilon$. Its shift is obtained from $-ag$ of the trigger by $d+1$ applications of the median rule with independent barriers.

Let $\bar N(t)=P(\tau\le t)$ for a typical toppling, $N_0(t)=P(-ag\le t)$, and
$$\lambda_-(t)=\int_{-\infty}^t\bar N=\mathbb E(t-\tau)_+,\qquad\lambda_+(t)=\int_t^\infty(1-\bar N)=\mathbb E(\tau-t)_+,\qquad\Lambda=\lambda_-+\lambda_+=\mathbb E|\tau-t| .$$

One application of the median rule to an input $\xi$: to first order in $aK$, $P(\mathrm{med}>t\,|\,\xi\le t)=P(\tau_c-s>t)=K\lambda_+(t)$ and $P(\mathrm{med}\le t\,|\,\xi>t)=P(\tau_{c'}+s'\le t)=K\lambda_-(t)$. So the distribution function after one step is $N(1-K\Lambda)+K\lambda_-$. Averaging over the depth,
$$\bar N\,(\varepsilon+K\Lambda)=K\lambda_-+\varepsilon N_0 .\tag{2.1}$$
Write $M=\lambda_-$, so $\bar N=M'$, and $\mu=\mathbb E\tau$, so $\Lambda=2M-(t-\mu)$. Then (2.1) is $\frac{d}{dt}\big[KM^2-K(t-\mu)M+\varepsilon M-\varepsilon M_0\big]=0$ with $M_0(t)=\int_{-\infty}^tN_0=\mathbb E(t+ag)_+$. The bracket vanishes at $-\infty$. At $+\infty$ it tends to $\varepsilon(\mu_0-\mu)$ with $\mu_0=-a\,\mathbb Eg$, since $M-(t-\mu)=\lambda_+\to0$. So $\mu=-a\,\mathbb Eg$ (the mean shift of a typical toppling is that of a trigger) and
$$KM^2-K(t-\mu)M+\varepsilon(M-M_0)=0,\qquad M(t)=\frac{K(t-\mu)-\varepsilon+\sqrt{(K(t-\mu)-\varepsilon)^2+4K\varepsilon M_0(t)}}{2K}.\tag{2.2}$$

In units of $a$, with $u=(t-\mu)/a$, $m_0(u)=M_0/a$: $\ M/a=\big[(nu-1)+\sqrt{(nu-1)^2+4n\,m_0(u)}\big]/2n$.

- $n\to0$: $M\to M_0$. The typical toppling fires with its trigger.
- **Spread.** $\mathbb E|\tau-\mu|=2M(\mu)=\frac an\big[\sqrt{1+4n\,m_0(0)}-1\big]$ with $m_0(0)=\frac12\mathbb E|g-\mathbb Eg|$. For $n\gg1$ it is $a\sqrt{2\,\mathbb E|g-\mathbb Eg|/n}$.
- **Shape for $n\gg1$.** With $v=\sqrt n\,u$ and $\omega^2=2\,\mathbb E|g-\mathbb Eg|$: $\bar N=\frac12[1+v/\sqrt{v^2+\omega^2}]$, density $\frac12\omega^2(v^2+\omega^2)^{-3/2}$. This is the rounding kernel $\omega^2/2(\omega^2+e^2)^{3/2}$ of the one-loop two-copy layer of `step6_field_theory.md`, Section 5, here as the law of a toppling time; the one-loop closure also gave a narrowing by an inverse square root. Beyond $|u|\sim1$ the tail is $m_0(u)/(nu^2)$: a share $1/n$ of the topplings, the shallow ones, still fire with their trigger.

### 2.4 Two histories

Take $g$ and $g^r$. For a typical toppling let $\bar E(t)=P(\text{exactly one of }\tau,\tau^r\text{ is}\le t)$, $\epsilon_-(t)=\int_{-\infty}^t\bar E$, $\epsilon_+(t)=\int_t^\infty\bar E$, and $\Delta_r=\epsilon_-+\epsilon_+=\mathbb E|\tau-\tau^r|$.

The two histories have the same unjittered tree, the same barriers $(c,s,c',s')$ at each ancestor, and the pair $(\tau_c,\tau^r_c)$ has the law of the pair of a typical toppling. Fix a level $t$ and follow the pair of indicators $(\mathbb 1\{\xi\le t\},\mathbb 1\{\xi^r\le t\})$ through one application of the median rule. To first order in $aK$:

- a needed barrier lifts history 1 above $t$ when $s<\tau_c-t$ and history 2 when $s<\tau^r_c-t$. Both: probability $K\,\mathbb E(\tau_c\wedge\tau^r_c-t)_+=K(\lambda_+-\frac12\epsilon_+)$. Exactly one, a given one: $\frac12K\epsilon_+$;
- a pre-empting barrier lowers history 1 below $t$ when $s'<t-\tau_{c'}$, and so on: both $K(\lambda_--\frac12\epsilon_-)$; exactly one, a given one, $\frac12K\epsilon_-$.

A pair on opposite sides of $t$ stops being so with probability $K\lambda_++K\lambda_-=K\Lambda$. A pair below $t$ is split with probability $K\epsilon_+$, a pair above with $K\epsilon_-$. With $E_d$ the probability of opposite sides at depth $d$, and the probabilities of "both below", "both above" equal to $N_d-\frac12E_d$, $1-N_d-\frac12E_d$:
$$E_{d+1}=E_d\,(1-K\Lambda-\tfrac12K\Delta_r)+K\epsilon_+N_d+K\epsilon_-(1-N_d).$$
Average over the depth, with $E_0(t)=2rN_0(1-N_0)$ for the trigger (its jitter is redrawn with probability $r$):
$$\bar E\,(\varepsilon+K\Lambda+\tfrac12K\Delta_r)=\varepsilon E_0+K\epsilon_+\bar N+K\epsilon_-(1-\bar N).\tag{2.3}$$
Put $J=\epsilon_-$, so $\bar E=J'$, $\epsilon_+=\Delta_r-J$. The right side is $\varepsilon E_0+K\Delta_rM'-KJ\Lambda'$, because $\Lambda'=2M'-1$. So (2.3) is $\frac d{dt}\big[(\varepsilon+\tfrac12K\Delta_r)J+K\Lambda J-K\Delta_rM-\varepsilon J_0\big]=0$ with $J_0=\int_{-\infty}^tE_0$. At $+\infty$: $J\to\Delta_r$, $J_0\to ra\bar g_1$, and $K(\Lambda J-\Delta_rM)=K(-\Lambda\epsilon_++\Delta_r\lambda_+)\to0$. Hence
$$\big(\varepsilon+\tfrac12K\Delta_r\big)\Delta_r=\varepsilon\,r\,a\,\bar g_1,\qquad\frac K\varepsilon\Delta_r=\sqrt{1+2n\bar g_1r}-1.\tag{2.4}$$

- The one-history law $M$ drops out. Only $\bar g_1$ of the jitter law remains.
- For $n\gg1$ and $r=1$: $\Delta_1\simeq a\sqrt{2\bar g_1/n}$. Two independent histories topple a typical threshold at times that differ by $a/\sqrt n$, not by $a$.

### 2.5 The overlap of two kick avalanches, and $D_{22'}$

Apply Theorem 1.1. Under (T), for a threshold $y$ at a fixed $w$:

1. *The kick avalanches.* Toppling $y$ kicks its $K$ targets; a target topples if it is within $\kappa$ of its threshold ("primed"); and so on. In history $g$ and in history $g^r$ the targets of a threshold toppled in both are the same sites. A site is in a different state in the two histories at $w$ when some kick on it arrives before $w$ in one history and after $w$ in the other. Kicks arrive at rate $K$ from typical topplings, and a kick with unjittered time $w+x$ is on different sides of $w$ when $-x$ lies between $\tau_c$ and $\tau^r_c$. So this has probability $\phi_r:=K\,\mathbb E|\tau_c-\tau^r_c|=K\Delta_r$, small. One kick more or less moves the distance to threshold by $\kappa$, so a site primed in one history is then not primed in the same well in the other. Given that a site is primed in $g$, the probability that it is so in $g^r$ is $1-\phi_r$ up to a factor $1+O(m^2/c)$ (the constant $c_2$ of the first note, 7.3).
2. *Common core.* The thresholds toppled in both kick avalanches and connected to $y$ through such thresholds form a branching tree with mean offspring $(1-\varepsilon)(1-\phi_r)$. Its mean size is $1/(\varepsilon+\phi_r)$. Each of its nodes has, in each history, on average $\phi_r$ further children that topple in that history only; their subtrees are independent of the other history and have mean size $1/\varepsilon$.
3. *Second moment.* Let $(K,K')$ be the two sizes. The recursion over the children of the root gives $\mathbb E K=\mathbb EK'=1/\varepsilon$ and $\mathbb E[KK']\,(\varepsilon+\phi_r)=1+2(\tfrac1\varepsilon-1)+\varepsilon^{-2}\,\mathbb E[\nu_g\nu_{g^r}-\nu_{\rm both}]$, with $\nu_g,\nu_{g^r}$ the numbers of children in each history and $\nu_{\rm both}$ the number in both. For targets in independent states $\mathbb E[\nu_g\nu_{g^r}-\nu_{\rm both}]=K(K-1)q^2\simeq\sigma^2$ ($q$ the probability of being primed), the same as for $r=0$. So
$$\frac{\mathbb E[K^g_yK^{g^r}_y]}{\mathbb E[(K^g_y)^2]}=\frac{\varepsilon}{\varepsilon+\phi_r},\qquad\mathbb E\big|K^g_y\cap K^{g^r}_y\big|=\frac1{\varepsilon+\phi_r}.$$
4. *The factor $\Gamma$.* $c_y(g)=c_y(g^r)$ unless the number of kicks received by the site of $y$ differs between the histories at $w$, which has probability $\phi_r\le aK\bar g_1$. So $\Gamma(c_y(g),c_y(g^r))=\Gamma(c_y,c_y)$ up to a relative $O(aK)$. By (T) it is independent of the kick avalanches.

Hence $\mathcal O_r=\varepsilon/(\varepsilon+K\Delta_r)=(1+2n\bar g_1r)^{-1/2}$ by (2.4), and
$$\frac{D_{22'}}{D_{\rm LR}}=\int_0^1\frac{dr}{\sqrt{1+2n\bar g_1r}}=\frac{2}{1+\sqrt{1+2n\bar g_1}}=\frac{\Delta_1}{a\,\bar g_1}.$$
The last equality is (2.4) again. So $D_{22'}=\chi\,\Delta_1$: **the two-history quantity is the cusp times the mean difference between two histories of the toppling time of a typical toppling.** Linear response is the case $\Delta_1=a\bar g_1$, in which every toppling moves with its trigger. $\square$ (Theorem 2.1)

Two remarks on the structure.

- $Q_1/\mathrm{Var}=\mathcal O_1/\!\int_0^1\mathcal O_r\,dr=\frac{1+\sqrt{1+2n\bar g_1}}{2\sqrt{1+2n\bar g_1}}\in(\frac12,1]$. The first-order weight $Q_1$ is never less than half the variance in this model. The loss is between the variance and $Q_0$, as in the fully connected model (part 1, 7.6).
- There is no loss from break-up: the reduction of $D_{22'}$ is exactly the reduction of the spread of the toppling time of one typical toppling. In a branching tree what hangs below a node has the law of a whole avalanche.

### 2.6 Two checks

**Check A: the two halves of the derivation against an exact identity.** $\Delta_r$ was computed from the chain of medians along the ancestors of one toppling (2.4). The common core was computed from the branching of a kick avalanche at fixed $w$ (2.5, item 2). Corollary 1.2 ties them: per site and unit $w$ one threshold is toppled, so $\mathbb E\|n_g-n_{g^r}\|_1/N=\Delta_r$, and
$$\frac{d\Delta_r}{dr}=\frac2N\sum_y\mathbb E[\Gamma(c_y,c_y)]\ \mathbb E|K^g_y\cap K^{g^r}_y|=a\,\bar g_1\,\varepsilon\ \mathbb E|K^g_y\cap K^{g^r}_y|,$$
using $\frac2N\sum_y\mathbb E\Gamma(c_y,c_y)=\delta\bar g_1p_0=a\bar g_1\varepsilon$ (proof of Theorem 1.1, item 3). Differentiating (2.4), $(\varepsilon+K\Delta_r)\,d\Delta_r/dr=\varepsilon a\bar g_1$. The two agree if and only if $\mathbb E|K^g_y\cap K^{g^r}_y|=1/(\varepsilon+K\Delta_r)$, which is 2.5, item 2. **They agree.**

**Check B: the coefficient of $n$ by a direct second moment (derived; any jitter law).** Work to first order in $aK$ and to first order in $n$: one barrier on one node, and foreign topplings that fire with their own triggers. Let $F(x)=P(-g\le x)$, times in units of $a$ measured from $w_s$.

- No barrier: all $S$ topplings of an avalanche fire at $X_0=-g_0$. $\int\mathrm{Var}\,dw=S^2\int F(1-F)=S^2\bar g_1/2$.
- A needed barrier on node $v$, kick from avalanche $A_c$ (size $S_c$, trigger shift $X_c$) at offset $-s$: the $\sigma_v$ topplings of the subtree of $v$ fire at $\max(X_0,X_c-s)$. With $I_0=\mathbb 1\{X_0\le w\}$ and $I_c=\mathbb 1\{X_c-s\le w\}$, the two avalanches contribute $I_0\,(S-\sigma_v(1-I_c))+S_cI_c$ to $N\bar u$. The indicator $I_c$ is at once the barrier and the firing of the foreign avalanche; the covariance of the two is the term that is easy to forget. The change of the variance is
$$-2S\sigma_v\,(1-F_s)F(1-F)+\sigma_v^2\,F(1-F_s)\big(1-F(1-F_s)\big)+2S_c\sigma_v\,F\,F_s(1-F_s),\qquad F=F(w),\ F_s=F(w+s).$$
- Sum over the nodes: $\mathbb E[S\sum_v\sigma_v]=2\sigma^2/\varepsilon^4$, $\mathbb E\sum_v\sigma_v^2=\sigma^2/\varepsilon^4$, $\mathbb E[\sum_v\sigma_v]\,\mathbb ES_c=\varepsilon^{-2}\cdot\langle S^2\rangle/\langle S\rangle=\sigma^2/\varepsilon^4$ (recursions over the children of the root; the kicking avalanche is size-biased). With $x=w$, $x'=w+s$ the needed barriers give $\frac{\sigma^2}{\varepsilon^4}Ka^2\iint_{x<x'}F(x)(1-F(x'))\,[-3+3F(x)+F(x)F(x')+2F(x')]$.
- A pre-empting barrier at offset $+s$: the subtree fires at $\min(X_0,X_c+s)$. The same computation gives $\frac{\sigma^2}{\varepsilon^4}Ka^2\iint_{x<x'}F(x)(1-F(x'))\,[3-3F(x)-4F(x')+F(x)F(x')]$.
- The brackets add to $-2F(x')(1-F(x))$, so the sum is $-\frac{\sigma^2}{\varepsilon^4}Ka^2\big(\int F(1-F)\big)^2=-\frac{\sigma^2}{\varepsilon^4}Ka^2\,\frac{\bar g_1^2}{4}$.
- Divided by the leading term $\langle S^2\rangle a\bar g_1/2=\sigma^2a\bar g_1/2\varepsilon^3$: relative change $-\frac12n\bar g_1$. **This is the first-order term of Theorem 2.1, for every jitter law.** For $\pm1$ jitter each kind of barrier gives $-\frac14n$.

**The equations solved on a grid** (`rn_selfconsistent.py`; an exact numerical solution of (2.1) and (2.3) by fixed-point iteration, not a simulation of the model; it checks the algebra that leads to (2.2) and (2.4), nothing else). For $\pm1$ and Arrhenius laws and $n=0.1,1,10,100$ the grid solution reproduces (2.2) to $5\times10^{-5}$ in units of $a$ and (2.4) to five digits. Values of $D_{22'}/D_{\rm LR}$: $\pm1$: $0.954,\ 0.732,\ 0.358,\ 0.132$; Arrhenius: $0.939,\ 0.680,\ 0.314,\ 0.113$.

### 2.7 Verdict for the tree, and what it corrects

1. **The timing of the bulk is narrowed** in the sparse random graph, for $\pm1$ and for Arrhenius jitter alike: $D_{22'}/D_{\rm LR}\simeq\sqrt{2/(n\bar g_1)}$ for $n\gg1$. The exponent is that of the fully connected model (part 1, 7.3) in a different variable.
2. **The scaling variable is $n=\delta K/(p_0m^4)\simeq aK\,c/m^2$**, not $aK$. In the first note's terms $\tilde\pi_{\rm cut}\simeq4n$ at first order: the narrowing sets in exactly where (B) fails. At fixed $aK$, the variable of the avalanche cutoff, $n\to\infty$ as $m\to0$, so **the lower bound "$D_{22'}\ge c\,D_{\rm LR}$ at fixed scaled jitter, uniformly in $m$" is false in this model**, as it is in the fully connected model.
3. **So in the tree (B) is not only sufficient: it fails at the same scale as the conclusion.** For $n\ll1$, $D_{22'}/D_{\rm LR}=1-\frac{\bar g_1}8\tilde\pi_{\rm cut}+\dots$; the bound of the first note, Proposition 2.3, has the same form with a larger constant.
4. **Correction to the first note.** Section 7.4 read the series toy as "(B) is sufficient and probably not necessary; in the tree $D_{22'}\approx\frac49$ of the linear-response value for $m^4/Kc\ll\delta\ll m^2/K$", and the verdict table had "(B) is necessary for the lower bound: doubtful". **For the tree this is wrong.** The toy gives every barrier a fresh jitter of size $a$. In the model the barrier is the toppling of a typical threshold, deep in its own avalanche, whose own time has been set by barriers of the same kind. Feeding the output of the toy back in as the law of the barrier times narrows it again; the fixed point is (2.2), of width $a/\sqrt n$. Section 2.8 shows more: the toy with many barriers contradicts an exact identity.
5. **"Independent foreign events in series" is a third narrowing mechanism.** It is neither soft feedback (every kick is $\kappa\gg\delta$) nor redundant launchers. What it needs is many barriers on the ancestral line of a typical toppling, $n\gg1$. A bounded number of barriers costs a bounded factor (2.8). In any other geometry the variable to estimate is therefore $n$: the mean number of foreign kicks that fall inside the window on the path from the trigger to a typical toppling. At first order $n=\tilde\pi_{\rm cut}/4$.
6. **Not derived:** the regime $aK\gtrsim1$, where several kicks interchange at one node.

### 2.8 One fresh barrier, a sum rule, and the series toy

**A gate (proved; $\pm1$ jitter; exact enumeration over four jitter values).** Two single-particle sites $p$ and $q$ with their own landscapes; a site $v$ that receives one kick from every toppling of $p$ and of $q$ and topples at its second kick, with margins above $2\delta$ on both sides; a bulk that $v$ launches. In the unjittered copy let $q$ topple at $w_s-sa$, $0<s<2$, and $p$ at $w_s$. The avalanche $A$ at $w_s$ is $p$, $v$ and the bulk, of size $S$. Neither single particle enters its well inside the window, so each topples at its unjittered position less $a$ times its jitter, and $v$ topples at $T=w_s+a\max(-g_p,\,-s-g_q)$.

- *In the terms of (B′):* the seed $p$ is calm. Toppled $2a$ early it finds $v$ without the kick of $q$. So $S^-=1$ and $R_{\rm cut}=S-1$: the avalanche is cut completely.
- *Exactly,* for $f=S\,\mathbb 1\{T\le w\}$: for $w-w_s\in(-a,(1-s)a)$, $f=S\,\mathbb 1\{g_p=g_q=1\}$, so $\mathrm{Var}=\frac3{16}S^2$, $Q_1=\frac18S^2$, $Q_0=\frac14S^2$; for $w-w_s\in((1-s)a,a)$, $f=S\,\mathbb 1\{g_p=1\}$ and all three are $\frac14S^2$. Integrated over $w$:
$$\int\mathrm{Var}\,dw=S^2a\Big(\frac38+\frac s{16}\Big),\qquad\int Q_1\,dw=S^2a\Big(\frac14+\frac s8\Big),\qquad\int Q_0\,dw=\frac{S^2a}2 .$$
- So one fresh needed barrier leaves $\mathrm{Var}/Q_0\ge\frac34$ and $Q_1/Q_0\ge\frac12$ although $R_{\rm cut}/S\simeq1$. By the symmetry $w\to-w$ the same holds for one pre-empting barrier.

**A sum rule.** Theorem 1.1, item 3, fixes the Efron–Stein sum: $m^4N\,\mathbb EQ_0=\vartheta\chi_\delta\bar g_1\delta/m^2$ whatever the dynamics. For a bulk of size $S$ with firing position $T(g)$ and $f=S\,\mathbb 1\{T\le w\}$, $\int Q_0\,dw=\frac{S^2}2\frac{d}{dr}\mathbb E|T-T^r|\big|_{r=0}$ (part 1, Theorem 2.1, item 4). So, when the $S^2$-weight sits in bulks with a firing position,
$$\Big\langle\!\!\Big\langle\ \frac{d}{dr}\mathbb E|T-T^r|\Big|_{r=0}\Big\rangle\!\!\Big\rangle=\vartheta\,\frac{\chi_\delta}{\chi}\,a\,\bar g_1:$$
**the total first-order sensitivity of the firing position to the jitters is pinned at its linear-response value.** Narrowing never lowers it. It spreads it over many thresholds (part 1, Proposition 7.5). The gate has $\int Q_0\,dw=S^2a/2$ for every $s$. The tree has $d\Delta_r/dr|_{r=0}=a\bar g_1$ for every $n$, by (2.4).

**The series toy with many barriers violates the sum rule (proved for the toy).** In the toy of the first note, 7.4, in its stationary state (many barriers, both kinds, fresh $\pm1$ times, offsets uniform), take two histories at correlation $r$. With the notation of Section 5, the probability that $T\le t<T^r$ is $A_r=r\,\alpha/[\beta(\beta+r\eta)]$ with $\alpha=(1-t^2)/4$, $\beta=1$, $\eta=\frac12$ on $(-1,1)$. So $\frac{d}{dr}\mathbb E|T-T^r|\big|_{r=0}=2\int\alpha/\beta^2=\frac23a$, not $a$. The toy's ensemble of barriers (independent, uniform, fresh, in random order, in any number) is therefore **not** the ensemble of barriers of any automaton with independent thresholds obeying (R) in which the weight sits in such bulks. The value $\frac49$ is exact for the toy and is not attained by a model. With one barrier there is no conflict (the gate).

**Why many fresh barriers do not occur on one path (argued).** Two cases were looked at.

- A bulk that waits for the last of $k$ independent single-particle feeders: the firing position is the maximum of $k$ independent times with hazards at most $c_\varphi m^2$ (from (R)). The number of other feeders within $2a$ below the maximum is of order $c_\varphi\delta$ whatever $k$, because the maximum sits where the sum of the upper tails is of order one.
- A chain with a fixed target per site: long paths need sites that topple at almost every kick, and then the kick before did not have to be waited for.

In the tree many barriers per path do occur, because a site needs about $K\ge2$ kicks and the arrivals are memoryless. But then the barrier times are those of typical topplings.

## 3. Task 2: a lower bound that does not single out the seed

### 3.1 The hypothesis, and the theorem

**Hypothesis (O$_\kappa$).** For two independent histories $g,g'$ of the jitter in the same landscape,
$$\sum_y\mathbb E\Big[K^g_y\,K^{g'}_y\ \Gamma\big(c_y(g),c_y(g')\big)\Big]\ \ge\ \kappa\sum_y\mathbb E\Big[(K^g_y)^2\ \Gamma\big(c_y(g),c_y(g)\big)\Big],$$
that is $\mathcal O_1\ge\kappa$ in the notation of 1.2. In words: of the weight that single thresholds carry in one history, a share $\kappa$ is carried by the same thresholds, with overlapping launches, in an independent history. No threshold is named.

**Theorem 3.1 (proved).** Assume (I), (R), and (S) for the ensemble with thresholds $\theta-\delta g$. Let $\vartheta,\vartheta_\pm,\chi_\delta$ be as in Theorem 1.1.

1. $m^4N\,\mathbb EQ_1=\mathcal O_1\,\vartheta\,\chi_\delta\,\bar g_1\,\delta/m^2$. So "$Q_1\ge\kappa\times$ the linear-response value" **is** (O$_\kappa$), up to the factor $\vartheta\chi_\delta/\chi$. There is no weaker hypothesis for a bound on $Q_1$: the two statements are the same.
2. Under (O$_\kappa$): $D_{22'}\ \ge\ \kappa\,\vartheta_-\,\chi_\delta\,\bar g_1\,\delta/m^2$.
3. For every $r_0\in(0,1]$: $D_{22'}\ge r_0\,\mathcal O_{r_0}\,\vartheta_-\chi_\delta\bar g_1\delta/m^2$. So the weaker hypothesis "$\mathcal O_{r_0}\ge\kappa$ for some fixed $r_0>0$" (overlap of two histories that share a fraction $1-r_0$ of their jitters) is also sufficient.
4. $Q_r$ is convex in $r$. Hence $D_{22'}\le\frac12(1+\mathcal O_1)\,\vartheta_+\chi_\delta\bar g_1\delta/m^2$, and
$$\mathcal O_1\ \ge\ 2\,\frac{D_{22'}}{\vartheta\chi_\delta\bar g_1\delta/m^2}-1 .$$
So when the lower bound holds with a constant above $\frac12$, (O) holds: near linear response (O) is also necessary. The exact necessary and sufficient condition for the lower bound is $\int_0^1\mathcal O_r\,dr\ge c$.

*Proof.* 1 is Theorem 1.1, items 1 and 3, at $r=1$. 2: $\mathrm{Var}\ge Q_1$ (part 1, Theorem 2.1). 3: $Q_r$ is non-increasing, so $\int_0^1Q_r\ge r_0Q_{r_0}$. 4: in the proof of Theorem 2.1 of part 1, $Q_r=\sum_{S\ne\emptyset}|S|(1-r)^{|S|-1}\|f_S\|^2$, a sum of convex functions of $r$ on $[0,1]$. A convex function lies below its chord, so $\int_0^1Q_r\le\frac12(Q_0+Q_1)$; this holds at fixed landscape and after averaging. $\square$

- Item 4 fails to give necessity only when the weight sits in the terms with $|S|\ge2$: thresholds that matter only jointly. The example is $n$ equal alternatives with $\pm1$ jitter (part 1, 5.2): $Q_1\ll\mathrm{Var}\ll Q_0$. There the conclusion fails as well.
- For Arrhenius jitter nothing is truncated and no logarithm of the system size appears: the theorem uses Lemma 3.1 of part 1 and the trigger formula only, not the sandwich. Compare part 1, 5.3 to 5.5.

### 3.2 A sufficient condition seen from one threshold: timers

**Proposition 3.2 (proved).** Fix the landscape, $w$, a threshold $y$, and an event $G$ of the jitters other than $g_y$ on which $c_y(g)$ equals a fixed number $c^0$ and $K^g_y(w)\ge k\ge0$. Then
$$\mathrm{Var}\big(\mathbb E[\bar u_g(w)\,|\,g_y]\big)\ \ge\ \frac{P(G)^2\,k^2}{N^2}\ \Gamma(c^0,c^0).$$

*Proof.* By Lemma 3.1 of part 1, $\mathbb E[f|g_y=x]={\rm const}+N^{-1}\psi(x)$ with $\psi(x)=\mathbb E'[K^g_y\mathbb 1\{x\ge c_y(g)\}]$, the mean over the other jitters. Split $\psi=\psi_G+\psi_{G^c}$ according to $G$. Both parts are non-decreasing functions of the one variable $x$, so their covariance is non-negative and $\mathrm{Var}\,\psi\ge\mathrm{Var}\,\psi_G$. And $\psi_G(x)=\mathbb E'[K^g_y;G]\,\mathbb 1\{x\ge c^0\}$, with variance $(\mathbb E'[K^g_y;G])^2\,\bar\mu(c^0)(1-\bar\mu(c^0))\ge P(G)^2k^2\,\Gamma(c^0,c^0)$. $\square$

**Corollary 3.3 (proved).** Assume (S). Attach to each landscape and $w$ any family of thresholds $y$ with events $G_y$ and numbers $c^0_y$, $k_y$ as in Proposition 3.2. Then
$$D_{22'}\ \ge\ m^4N\,\mathbb EQ_1\ \ge\ \frac{m^4}{N}\,\mathbb E\sum_yP_g(G_y)^2\,k_y^2\ \Gamma(c^0_y,c^0_y).$$

A threshold with such an event is a **timer**: in a share $P(G_y)$ of the histories its own jitter decides, at a fixed value, whether a piece of size $k_y$ has moved at $w$. Timers of one bulk add up.

- *The trigger.* $y$ the trigger of an unjittered avalanche with $|w-w_s|<a$, $G$ the whole space on the quiet event $Q^*$, $c^0=(w_s-w)/a$, $k=(S-R^*)_+$: this is Theorem 4.1 of part 1.
- *A fed node.* In the gate of 2.8, for $w-w_s\in(-a,(1-s)a)$: $p$ is a timer on $G=\{g_q=1\}$ (the kick of $q$ has arrived), and $q$ is a timer on $G=\{g_p=1\}$. Each has $P(G)=\frac12$, $k=S$, $\Gamma=\frac14$. The corollary gives $2\cdot\frac14\cdot\frac14S^2=\frac18S^2$, which is the exact $Q_1$.
- *A pre-empting node* is the mirror image.
- In the tree, the timers of a typical toppling are its trigger and the feeders of the barriers on its ancestral line; each acts in a share of the histories. Their number is of order $n$ when $n\gg1$, and then the sum of the squares of the shares is small. That is how (O) fails there.

### 3.3 Comparison with (B′)

**Proposition 3.4 (proved).** Jitter in $[-1,1]$; (S), (I), (R). With $\kappa_{4.1}=\langle\!\langle\mathbb 1_{Q^*}(1-R^*/S)_+^2\rangle\!\rangle$ the constant of Theorem 4.1 of part 1,
$$\mathcal O_1\ \ge\ \frac{\chi}{\vartheta_+\chi_\delta}\ \kappa_{4.1}\ \ge\ \frac{\chi}{e^{2c_\varphi\delta}\chi_\delta}\Big(1-3c_\varphi\delta-\tfrac52\pi^--(4e^{\varsigma}+1)(e^{\varsigma}\mathfrak p+\tilde\pi_{{\rm cut},2})\Big)_+^2 ,$$
with $\varsigma=2c_\varphi\delta$ and $\pi^-$, $\mathfrak p$, $\tilde\pi_{{\rm cut},2}$ as in the first note, Proposition 2.3. So **(B′) implies (O)** with $\kappa=(1-C\lambda)_+^2\,\chi/(e^{2c_\varphi\delta}\chi_\delta)$, given $\mathfrak p=O(\lambda)$.

*Proof.* The proof of Theorem 4.1 of part 1 bounds $\mathbb EQ_1$ from below by the timers "trigger on $Q^*$": $N^2\int\mathbb EQ_1dw\ge\rho\langle\mathbb 1_{Q^*}(S-R^*)_+^2\rangle\frac a2\bar g_1$ per unit $w$. Divide by $N^2\mathbb EQ_0=\vartheta\tilde\rho\langle\tilde S^2\rangle\frac a2\bar g_1$ and use $\rho\langle S^2\rangle/\tilde\rho\langle\tilde S^2\rangle=\chi/\chi_\delta$. The second inequality is Proposition 2.3 of the first note. $\square$

**The converse fails.**

- *Pointwise (proved).* In the gate the integrand of $\tilde\pi_{{\rm cut},2}$ is $(1-1/S)^2$ and the avalanche contributes $S^{-2}$ to $\kappa_{4.1}$, while $Q_1/Q_0\ge\frac12$.
- *In a model (derived).* In the tree $\tilde\pi_{\rm cut}\simeq4n$, so the bound through (B′) is $(1-C\,4n)_+^2$ with $C=4e^\varsigma+1\ge5$: it is zero for $n\ge0.05$. There $\mathcal O_1=(1+2n\bar g_1)^{-1/2}\ge0.93$.

So **(O) is strictly weaker than (B′), not incomparable.** It degrades smoothly where the bound through (B′) is void. It is not weaker in scaling: in the tree both fail as $n\to\infty$.

### 3.4 The three checks

| Model | (O$_\kappa$) | Source |
|---|---|---|
| Dimension zero | **holds** for all $m$: $\mathcal O_1\ge(1-Cc_\varphi\delta)_+^2\,\chi/(e^{2c_\varphi\delta}\chi_\delta)$ | proved: first inequality of Proposition 3.4, Theorem 1.3 of the first note, and $\pi^-\le2c_\varphi\delta$, $\tilde\pi_{\rm cut}\le3c_\varphi\delta$ (part 2, Corollary 2.6; first note, 1.6) |
| Sparse random graph, tree limit | $\mathcal O_1=(1+2n\bar g_1)^{-1/2}$: **holds** for $n\le n_0$ with $\kappa=(1+2n_0\bar g_1)^{-1/2}$; **fails** as $n\to\infty$, in particular at fixed $aK$ as $m\to0$ | derived: Theorem 2.1 |
| Fully connected | **fails**: $\mathcal O_1\asymp n_\delta^{-1/2}$ | derived in part 1, 7.3: $Q_1\asymp\mathrm{Var}\asymp Q_0/\sqrt{n_\delta}$ |

- The factor $\chi/\chi_\delta$ in dimension zero compares the cusps of two ensembles; part 1 did not bound it and neither do I.
- In both mean-field models $Q_1\ge\frac12\mathrm{Var}$ or $Q_1\asymp\mathrm{Var}$: (O) fails exactly when the lower bound fails. The first-order weight is not where the bound is lost.
- **What (O) does not do.** It is not proved in any dimension above zero. It restates the lower bound as a statement about two independent histories at one fixed $w$: *the thresholds that are within reach and what they would launch are, to a fixed share, the same in both.* (B′) is one way to ensure it: the trigger alone is the timer. The gate shows a second way.

## 4. Task 3: the line

**Setting.** The line with nearest-neighbour elasticity, $f_i=c(u_{i+1}+u_{i-1}-2u_i)+m^2(w-u_i)$, jumps of length at least $\ell_{\min}$, $\kappa_{\min}=c\,\ell_{\min}$ the least kick. $L=L_m$ is the largest extent, $\zeta\in(1,2)$ the roughness exponent, $P(\text{extent}\ge\ell)\sim\ell^{-(\zeta-1)}$ for the avalanches of the unjittered copy. Threads, margin $y_e$, hang $K^{(e)}$, gain $G_e$, $\mathfrak b$ and $\mathfrak b_F$ are those of the first note, 5.4 and Section 10. The window is $x/m^2$ in $w$, with $x=2\delta$ in the application.

### 4.1 The rate at which a site is an edge (proved)

**Proposition 4.1.** Assume (S) and translation invariance.

1. The support of an avalanche is a set of consecutive sites.
2. On the infinite line, the rate per unit $w$ at which a given site $j$ is kicked by an avalanche that does not topple it is **exactly $2p_0m^2$**: $p_0m^2$ from each side. On a ring of $N$ sites it is $2p_0m^2$ times the probability that an avalanche does not cover the ring.
3. The avalanche that does it has the law of avalanches, not a size-biased law: the rate of such events from avalanches of extent at least $\ell$ is $2p_0m^2\,P(\text{extent}\ge\ell)$.
4. On a general graph the rate at which a site is on the outer boundary of an avalanche is $p_0m^2\langle|\partial A|\rangle$.

*Proof.* 1. During an avalanche $w$ is fixed, so the force on a site rises only when a neighbour moves. A site other than the seed that topples has a neighbour that toppled before. 2 and 3. An avalanche with support $\{i_1,\dots,i_2\}$ kicks without toppling exactly the two sites $i_1-1$ and $i_2+1$. By translation invariance the rate at which $j=i_2+1$ is $\rho/N=p_0m^2$ (part 1, Lemma 1.1: $\rho=Np_0m^2$), and restricting to a class of avalanches multiplies it by the probability of the class. 4. The same count. $\square$

- **Dependence on $\zeta$: none on this line.** Every avalanche has two edges whatever its size. The count is dominated by small avalanches only in the sense that most avalanches are small. **Avalanches of intermediate size add no logarithm**: the contributions of the extents in $[\ell,2\ell]$ sum to one, with weights $\sim\ell^{-(\zeta-1)}$.
- For comparison, the rate at which a site is toppled is $p_0m^2\langle\text{extent}\rangle\sim p_0m^2L^{2-\zeta}=p_0m^\zeta$. An edge event is rarer by $L^{2-\zeta}$.
- With longer range or in dimension $d$, $\langle|\partial A|\rangle\sim\int^L\ell^{\,d-1}\,\ell^{-(d+\zeta-2)-1}d\ell=\int^L\ell^{-\zeta}d\ell$ for compact supports: finite for $\zeta>1$, $\ln L$ at $\zeta=1$, $L^{1-\zeta}$ for $\zeta<1$. This estimate is **argued**; the line with $\zeta>1$ is on the safe side of it.
- The kick delivered is $c$ times the displacement of the edge site of the avalanche. It is at least $\kappa_{\min}$ and less than the distance to threshold of $j$ before it (first note, Proposition 4.3): of order one, whatever the size of the avalanche.

### 4.2 The number of threads with margin below one kick

**Proposition 4.2 (proved).** Assume (S), (I), (R). For $0<y\le\kappa_{\min}$ the $S^2$-weighted number of threads with margin below $y$ is linear in $y$:
$$\Big\langle\!\!\Big\langle\sum_{e\in A,\ e\ne e_0}\Big(\frac{K^{(e)}}{S}\Big)^2\mathbb 1\{y_e<y\}\Big\rangle\!\!\Big\rangle=\theta_y\ y\ \mathfrak b,\qquad e^{-c_\varphi y}\le\theta_y\le e^{c_\varphi y},$$
and
$$\mathfrak b=\frac{1}{\langle S^2\rangle}\ \lim_{\eta\downarrow0}\frac1\eta\Big\langle\sum_{j\in\mathcal T(A')}K_j^2\ \mathbb 1\{0<x^+_j<\eta\}\Big\rangle ,$$
where the average is over avalanches $A'$ of the unjittered copy, $\mathcal T(A')$ is the set of sites that $A'$ topples or kicks, $x^+_j$ is the distance of $j$ from its threshold after $A'$, and $K_j$ is the avalanche that toppling $j$ then launches. In words: $\mathfrak b\langle S^2\rangle$ is the density at zero of the distance to threshold of the sites an avalanche has just moved or kicked, each weighted by the square of what it would launch.

*Proof.* Every toppling of $A$ other than the trigger is a bottleneck event of part 1, Theorem 6.1, for its own threshold $e$: with $e$ held the rest of $A$ proceeds (this is $A_r$), and then $e$, alone over threshold by $y_e=F^+_r-\theta_e$, launches $K_r=K^{(e)}$. By item 3 of that theorem the density of such events at overshoot $y$, weight $K_r^2$, is $\mathbb E\sum_rK_r^2\varphi(F^+_r-y)\mathbb 1\{y<F^+_r-F^-_r\}$. The indicator is one for $y\le\kappa_{\min}$ because $F^+_r-F^-_r\ge\kappa_{\min}$ (and $F^-_0=-\infty$ for an entry). (R) compares $\varphi(F^+_r-y)$ with $\varphi(F^+_r)$. Integrate over the overshoot from $0$ to $y$, sum over $e$, and divide by $\rho\langle S^2\rangle$. The second formula is the other side of the same theorem: the density of touching pairs at $\eta\to0^+$ equals the density of bottleneck events at $y\to0^+$, and while $\theta_e>F^+_r$ the frozen avalanche $A_r$ is a true avalanche $A'$ that topples or kicks the site of $e$. $\square$

So question (ii) has an exact answer in terms of one unknown: **the weighted number of threads with margin below one kick is $\kappa_{\min}\mathfrak b$ up to $e^{\pm c_\varphi\kappa_{\min}}$.** It is of order $L^{2-\zeta}$ if and only if $\mathfrak b$ is.

**The scaling of $\mathfrak b$ (argued), from the two sides.**

- *From the side of the landed site.* An avalanche topples or kicks $\text{extent}+2$ sites, on average of order $L^{2-\zeta}$. If a site that has just landed launches, when it sits at threshold, an avalanche with the mean square of a typical one, then $\mathfrak b\simeq p_0L^{2-\zeta}$ times a constant. The "if" is statement (M) of part 2 for entries.
- *From the side of the thread.* Let $j$ be reached by an avalanche that started at distance $r$ to its left, and $e$ the first threshold of $j$ that it topples. With $e$ held, nothing beyond $j$ moves (Proposition 4.1, item 1), so the hang is everything beyond $j$: a finite part of $S$ for $j$ in the middle. The part to the left of $j$ proceeds and piles up against $j$. It advances by about $r^\zeta$ at distance $r$, and a line held back by $D$ at one point pulls on that point with a force of order $cD/r$. So the force on $e$ rises by an amount spread over a range of order $c\,r^{\zeta-1}$, and the margin has density about $1/(c\,r^{\zeta-1})$ at zero. Summing over $r\le L$: about $(y/c)\,L^{2-\zeta}/(2-\zeta)$ threads with margin below $y$ and a hang of order $S$.

The two estimates agree in the power. Neither is a derivation: the first assumes (M), the second a scaling form for the pile-up. **This is the first place where the estimate of the first note, 7.5, is not a derivation.**

### 4.3 Is being a thread independent of being fed?

**Lemma 4.3 (decoupling at a held site; proved).** On the infinite line or an open chain, hold site $j$ at height $p$. The blocked configurations of the other sites at $(w,p)$ are the pairs of a blocked configuration of the sites to the left and one of the sites to the right, each with $j$ at $p$. So the least blocked configuration is $({\rm Out}^L(w,p),{\rm Out}^R(w,p))$; ${\rm Out}^L$ depends on the landscape of the left sites only, ${\rm Out}^R$ on that of the right sites only; under (I) the two processes in $(w,p)$ are independent; and the force on the held site is
$$F=\Psi^L(w,p)+\Psi^R(w,p)+m^2(w-p),\qquad\Psi^L=c\,({\rm Out}_{j-1}-p),\quad\Psi^R=c\,({\rm Out}_{j+1}-p).$$

*Proof.* The force on a site to the left of $j$ contains only sites to the left of $j$ and $p$. $\square$

(On a ring the remaining chain is connected the long way round; the lemma holds until an avalanche goes round.)

**Proposition 4.4 (what feeds a thread from outside; derived at first order).** Let $e=(j,k)$ be a thread of $A$, reached from the left, in well $k$ throughout the window, and the only root cause: the part of $A$ that proceeds with $e$ held is toppled early as well. Then
$$G_e=x+\big[\Psi^R(w_s)-\Psi^R(w_s-x/m^2)\big].$$
The gain is the drive plus the kicks that $j$ received during the window from the right half, with $j$ held. Each such kick is an edge event of Proposition 4.1 from the right. So **$e$ is fed exactly when an avalanche ended at $j+1$ inside the window and $y_e-x$ is below its kick.**

*Derivation.* By Lemma 5.4 of the first note $G_e=F_e-F'_e$, the forces on $e$ in the states with the trigger removed and $e$ held at $w_s$ and at $w'=w_s-x/m^2$. By Lemma 4.3 each is $\Psi^L+\Psi^R+m^2(w-p)$. Removing the trigger, a site on the left, does not change the right half. On the left the two states topple the same thresholds by assumption. $\square$

**Not covered by it (open):** a foreign avalanche in the window that toppled $j$ itself (an overlap of two avalanches in space within the window). Then $j$ entered well $k$ inside the window, and the question is whether the early launch redoes the foreign avalanche from the left. Its weight with the product of the two sizes is bounded by the pair density $\mathfrak p$ of the first note; with the square of the hang it is not.

**The estimate.** By Theorem 6.1 of part 1 and Lemma 4.3, the rate of threads reached from the left, fed from the right within $x/m^2$, with weight $K^2$, is to first order in $x$
$$\frac{x}{m^2}\ \sum_e\mathbb E\sum_{\text{left arrivals }r}\ \sum_{\text{edge events from the right just before}}\varphi(F^+_r)\ \min\big(\Delta\Psi^L_r,\ \Delta\Psi^R\big)\ K_r^2 ,$$
because $\theta_e$ must lie in an interval below $F^+_r$ whose length is the smaller of the left jump and the right kick. The thresholds of the left sites, of the right sites and $\theta_e$ are independent. Edge events from the right have rate $p_0m^2$ (Proposition 4.1) and kicks $\Delta\Psi^R=:\bar\kappa$ of order one. So
$$\mathfrak b_F\ \simeq\ p_0\,\bar\kappa\ C_K\ \mathfrak b^{L},\qquad C_K:=\frac{\mathbb E\big[K_r^2\ \big|\ \text{the right half has just kicked }j\big]}{\mathbb E\big[K_r^2\big]},$$
with $\mathfrak b^L\le\mathfrak b$ the part of $\mathfrak b$ from arrivals from the left (the same again from the right).

- **Answer to (iii).** The margin of a thread is a function of the left half and of $\theta_e$; being kicked from the right is a function of the right half. For these the independence is **exact** (Lemma 4.3). What is not independent is the weight: the hang $K_r$ is the response of both halves to releasing $j$, and the right half has just had an avalanche next to $j$. $C_K$ is an aftershock factor for the half-line: statement (M) again, at the edge.
- **$\mathfrak b_F$ against $L^{2-\zeta}$.** $p_0\bar\kappa$ is a pure number of order one ($p_0$ is of order $1/c$ and $\bar\kappa$ of order $c\ell$). So $\mathfrak b_F/\mathfrak b\simeq p_0\bar\kappa\,C_K$: **no power of $L$ and no logarithm, provided $C_K$ is bounded.** Then $\mathfrak b_F\le CL^{2-\zeta}$ exactly when $\mathfrak b\le C'L^{2-\zeta}$. This is the count of the first note, 7.5, with its two assumptions made explicit: the scaling of $\mathfrak b$ (4.2) and $C_K=O(1)$.
- **Why the line differs from the tree.** In the tree a node is kicked from outside at the full rate $K$, of order one per unit $w$, and $\mathfrak b_F/\mathfrak b=c/m^2$. On the line a site that the avalanche has not reached can be kicked from the far side only by an avalanche that ends exactly there, at rate $p_0m^2$. In the terms of Section 2, the number of barriers on the path of a large avalanche is $n_{\rm line}\simeq2\delta(\mathfrak b+\mathfrak b_F)\sim\lambda$ under the two assumptions, and the feeders are avalanches with the unweighted law, typically small and fired by their own triggers. For $\lambda\le\lambda_0$ this is the regime $n\lesssim1$ of Section 2: a bounded number of fresh barriers, a bounded factor.

### 4.4 Which identity controls which factor

| Factor | Controlled by | Status |
|---|---|---|
| Edge rate $2p_0m^2$; law of the feeding avalanche | trigger formula ($\rho=Np_0m^2$) and connectedness of supports | proved |
| Number of threads below one kick $=\kappa_{\min}\mathfrak b\,e^{\pm c_\varphi\kappa_{\min}}$; two-sided form of $\mathfrak b$ | bottleneck duality (part 1, Theorem 6.1) and (R) | proved |
| $\mathfrak b\le CL^{2-\zeta}$ | none. The local pair identity gives the same sum with weight $S(A')K_j$ in place of $K_j^2$ (part 1, Corollary 6.2: $m^2\bar\beta\le\mathcal P(0^+)$). The square needs (M) for a site that has just landed | open |
| Independence of margin and feeding | the profile representation of the seed note with the site held: $\Psi=\Psi^L+\Psi^R+m^2(w-p)$, independent halves | proved (open chain) |
| Mean hang after an edge event, first power | mixed pair identity of the pinned system (first note, Proposition 4.2), applied to the right half; kicks lie between $\kappa_{\min}$ and a constant, so weighting by the kick costs a bounded factor | derived, given a finite mixed derivative at $0^+$ |
| $C_K$, the mean **square** of the hang after an edge event | none: a third mixed cumulant of the pinned half-line with three separated points (first note, 4.3, item 3) | open |
| Overlap feeding (the foreign avalanche toppled $j$) | pair identity only with weight $S_fS$ | open |
| Tilt symmetry | fixes means only: the mean rate of kicks on a held site, weighted by the kick, is $m^2\gamma_R\simeq m\sqrt c$. This counts the kicks on a site held for ever, which are large, and overstates the rate of edge events of the true copy by a power of $L$. The exact edge rate must come from the trigger formula | proved, and useless here |

**Where it breaks.** Not at the edge rate and not at the independence, which are exact. It breaks at the two aftershock statements with weight $K^2$: $\mathfrak b$ itself (a site that has just landed) and $C_K$ (a thread whose far neighbour has just moved). Both are (M)-type statements; no identity in the archive reaches a square of the second avalanche with weight one on the first.

## 5. Task 4: Arrhenius jitter in the series toy

Everything in this section is about a **toy**, evaluated exactly (formulas) and by quadrature of those formulas (`toy_arrhenius.py`). By 2.8 the toy with many barriers is not a model of an automaton. It is kept because it shows what each kind of barrier does to each jitter law.

**Toy.** Times in units of $a$. The seed fires at $X_0$. Barriers of each kind form a Poisson process of intensity $\Theta$ per unit offset $s>0$. A needed barrier acts by $T\leftarrow\max(T,X-s)$, a pre-empting one by $T\leftarrow\min(T,X+s)$, with $X$ a fresh copy of the seed's shift. Two independent histories share the offsets and have independent $X$. For $\pm1$ jitter $X=\pm1$; for Arrhenius jitter $X=\ln E$, $P(X\le x)=1-\exp(-e^x)$: the late side is doubly exponentially thin, the early side has the tail $e^{x}$. (The toy of the first note with $k$ barriers has $\Theta=k/4$ per kind, up to the difference between a fixed and a Poisson number.)

Let $u(t)=\mathbb E(X-t)_+$, $d(t)=\mathbb E(t-X)_+$, $u_2(t)=\mathbb E(X\wedge X'-t)_+$, $d_2(t)=\mathbb E(t-X\vee X')_+$. For Arrhenius jitter $u=E_1(e^t)$ and $u_2=E_1(2e^t)$ with $E_1$ the exponential integral, $d=\int_{-\infty}^t(1-e^{-e^x})dx$, $d_2=\int_{-\infty}^t(1-e^{-e^x})^2dx$.

**Proposition 5.1 (exact for the toy).**

1. *Needed barriers only.* $P(T\le t)=F_X(t)\,e^{-\Theta u(t)}$, $P(T\le t,T'\le t)=F_X(t)^2e^{-\Theta(2u-u_2)}$, and $\mathbb E|T-T'|=2\int[F_Xe^{-\Theta u}-F_X^2e^{-\Theta(2u-u_2)}]dt$.
2. *Pre-empting barriers only.* The mirror image with $d,d_2$ and $1-F_X$. **For Arrhenius jitter $T-T'$ has exactly the law of $\ln E-\ln E'$ for every $\Theta$ and every set of offsets: $\mathbb E|T-T'|=2\ln2$, no narrowing at all.**
3. *Both kinds, exposure $\Theta$ each.* With $F=P(T\le t)$ and $A=P(T\le t<T')$: $\ \partial_\Theta F=d(1-F)-uF$ and $\partial_\Theta A=(u-u_2)(F-A)+(d-d_2)(1-F-A)-(u+d)A$, started from $F_X$ and $F_X(1-F_X)$; $\mathbb E|T-T'|=2\int A\,dt$. In the stationary state, for two histories at correlation $r$, $A_r=r\alpha/[\beta(\beta+r\eta)]$ with $\alpha=(u-u_2)d+(d-d_2)u$, $\beta=u+d$, $\eta=u+d-u_2-d_2$.

*Proof.* 1. No barrier has $X-s>t$: the number of such barriers is Poisson with mean $\Theta\,\mathbb E(X-t)_+$; in two histories, no barrier with $X\vee X'-s>t$, and $\mathbb E(X\vee X'-t)_+=2u-u_2$. 2. $\min_j(\ln E_j+s_j)=\ln\min_j(E_je^{s_j})$, and the minimum of independent exponentials of rates $e^{-s_j}$ is an exponential of rate $R=\sum_je^{-s_j}$. $R$ is the same in both histories, so $T-T'=\ln E-\ln E'$. This is Theorem 5.2 of part 1. 3. A needed barrier lifts a history above $t$ at rate $u$ per unit exposure, both histories at rate $u_2$, a given one alone at rate $u-u_2$; the same below with $d$. Write the balance for the four states of the pair of indicators; with correlation $r$ the rate "one alone" is multiplied by $r$. $\square$

**Values** (quadrature; units of $a$; the seed alone gives $\bar g_1$).

| | $\pm1$ ($\bar g_1=1$) | Arrhenius ($\bar g_1=2\ln2=1.386$) |
|---|---|---|
| both kinds, stationary | $\frac49=0.444$ | $0.856=0.617\,\bar g_1$ |
| both kinds, $\Theta=0.25,\ 1,\ 4,\ 16$ | $0.887,\ 0.665,\ 0.456,\ 0.444$ | $1.200,\ 0.965,\ 0.858,\ 0.856$ |
| needed only, $\Theta=1,\ 4,\ 16,\ 64,\ 256,\ 1024$ | $0.746,\ 0.325,\ 0.083,\ 0.021,\ 0.0052,\ 0.0013$ | $0.916,\ 0.624,\ 0.436,\ 0.325,\ 0.255,\ 0.208$ |
| needed only, asymptote | $4/(3\Theta)$ | $2\ln2/\ln\Theta$ (reached slowly) |
| pre-empting only | as needed only (symmetry) | $1.386$ for every $\Theta$ |
| sum-rule quantity $\frac d{dr}\mathbb E\lvert T-T^r\rvert_{r=0}$, stationary | $0.667$ against $1$ | $1.359$ against $1.386$ |

**Reading.**

- **Needed barriers with fresh times narrow Arrhenius timing only logarithmically.** The latest of many late-thin variables is sharp on the scale $1/\ln\Theta$: the bulk waits for the last barrier, and the last barrier is late by $\ln\ln\Theta$ with spread $1/\ln\Theta$. For $\pm1$ jitter the narrowing is $1/\Theta$.
- **Pre-empting barriers with fresh times do not narrow Arrhenius timing at all.** They are alternatives, and Rule 1 holds exactly.
- With both kinds the toy saturates at $0.62\,\bar g_1$ for Arrhenius jitter, against $0.44\,\bar g_1$ for $\pm1$. The Arrhenius toy almost obeys the sum rule of 2.8 (short by 2 per cent); the $\pm1$ toy is short by a third.
- **None of this carries over to the tree.** There the barrier times are not fresh, and the result (Theorem 2.1) depends on the law through $\bar g_1$ only: the same $n^{-1/2}$ for both. The asymmetry of the Arrhenius law protects against fresh barriers, which is the situation of a bounded number of barriers per path ($n\lesssim1$); it does not protect against a hierarchy.

## 6. Task 5: the age of the seed

The **entry age** of site $t$ at $w$ is $w$ minus the well position at which $t$ entered its present well. The first note, 9.2, reduced the break-up of one avalanche to (Age$^+$): $\ \mathbb E[h(f_t)K_t^2\mathbb 1\{\text{entry age}\ge a\}]\le\epsilon(a\,m^\zeta)\,\mathbb E[h(f_t)K_t^2]$ with $\epsilon(x)\to0$. Here $h=\varphi/\bar\Phi$ is the hazard of the threshold law, $\bar\Phi$ its upper tail, $K_t$ the kick avalanche of the threshold $t$ occupies.

### 6.1 The exact handle: one threshold decides the sojourn

**Proposition 6.1 (proved).** Assume (I). Fix a threshold $e=(t,k)$ and the rest of the landscape. Let $w_{\rm in}$ be where $t$ enters well $k$ in the frozen copy and $F_e$ the frozen force. Given the rest, and given that $e$ holds on entry,
$$P\big(t\text{ is still in well }k\text{ at }w\big)=\frac{\bar\Phi(F_e(w))}{\bar\Phi(F_e(w_{\rm in}))}=\exp\Big(-\int_{F_e(w_{\rm in})}^{F_e(w)}h\Big),\qquad w\ge w_{\rm in},$$
and for any $\Psi\ge0$ free of $\theta_e$,
$$\mathbb E\!\!\sum_{\text{triggers of }e\text{ with entry age}\ge a}\!\!\Psi=m^2\int\mathbb E\big[\varphi(F_e(w))\,\Psi(w)\,\mathbb 1\{w\ge w_{\rm in}+a\}\big]dw=m^2\int\mathbb E\big[h(f_t(w))\,\Psi(w)\,\mathbb 1\{\text{entry age}\ge a\}\big]dw ,$$
where in the last form the expectation is over the true copy and $t$ occupies $e$.

*Proof.* The true copy has $t$ in well $k$ at $w$ exactly when $w\ge w_{\rm in}$ and $\theta_e>F_e(w)$ (part 1, Lemma 3.1), and $\theta_e$ is independent of the rest. The second statement is the trigger formula (part 1, Lemma 1.1) with the indicator, which is free of $\theta_e$; then $\varphi=h\bar\Phi$ and $\bar\Phi(F_e(w))$ is the conditional probability that $e$ is occupied. $\square$

- This is the trigger formula read as a renewal equation. The sojourn of a site in a well is the first passage of the frozen force through one independent level. In the language of the seed note the frozen force is the profile $\Psi_w(p)$ at the fixed height $p$ of the well, so **the tail of the age is the lower tail of the gain of the profile at fixed $p$**, $\Psi_{w+a}(p)-\Psi_w(p)$: an event of the rest of the system only. With thresholds bounded by $\theta_{\max}$ and forces in a well above $\theta_{\rm low}$, an age of $a$ needs a gain below $\Theta'=\theta_{\max}-\theta_{\rm low}$.
- So (Age$^+$) is a statement about the frozen copy alone: the joint law of "the profile gains less than $\Theta'$ over a stretch $a$" and "the kick avalanche at the end is large". The formula removes the threshold of the seed from the problem. It does not make the two independent.

### 6.2 The tail without the weight

**Proposition 6.2 (proved, given a finite variance).** Assume (S), and for item 2 also (I), (R). Let $V_t=\mathrm{Var}(u_t(w)-w)$ and $C_t(W)=\mathrm{Cov}(u_t(w)-w,\,u_t(w+W)-w-W)$.

1. At a fixed $w$: $\ P(\text{entry age}\ge a)\le\dfrac{2[C_t(0)-C_t(a)]}{2[C_t(0)-C_t(a)]+a^2}\le\dfrac{4V_t}{a^2}$.
2. Among avalanches: the share whose seed has entry age at least $a$ is at most $\dfrac{c_\varphi}{p_0}\cdot\dfrac{4V_t}{a^2}$.

So if $V_t\le w_2\,m^{-2\zeta}$, both are at most a constant times $(a\,m^\zeta)^{-2}$: **the unweighted age has a tail in the scaled variable $a\,m^\zeta$, uniformly in $m$.**

*Proof.* 1. The entry age is at least $a$ exactly when $X:=u_t(w)-u_t(w-a)=0$. $X\ge0$, and $\mathbb EX=a$ because $u_t(w)-w$ is stationary. $\mathrm{Var}X=2[C_t(0)-C_t(a)]\le4V_t$. Cantelli's inequality: $P(X\le0)\le\mathrm{Var}X/(\mathrm{Var}X+a^2)$. 2. By Proposition 6.1 with $\Psi=1$, summed over the wells of $t$, the rate of such triggers at site $t$ is $m^2\mathbb E[h(f_t)\mathbb 1\{\text{entry age}\ge a\}]\le m^2c_\varphi P(\text{entry age}\ge a)$; (R) gives $\bar\Phi(x)\ge\varphi(x)/c_\varphi$, so $h\le c_\varphi$. The rate of all triggers at $t$ is $p_0m^2$. $\square$

- $C_t(0)-C_t(a)$ is the local form of $\Delta(0)-\Delta(a)$: half the mean square of the excess advance of one site over a stretch $a$. Item 1 says that a site which has not moved for a stretch $a$ is behind its mean advance by $a$, and that costs variance.
- The route through the profile at fixed $p$ (Chebyshev for $\Psi_{w+a}(p)-\Psi_w(p)$, mean $m^2(1+\gamma)a$ by the first note, Proposition 4.1) is weaker: the height $p$ of the well in which the site sits is not fixed in advance, and a union over the candidate wells costs a power of $L$. I did not find a version uniform in the past.

### 6.3 With the weight: a power is lost

**Proposition 6.3 (proved as an inequality).** Under the assumptions of Proposition 6.2, for every $q>1$,
$$\Big\langle\!\!\Big\langle\mathbb 1\{\text{entry age of the seed}\ge a\}\Big\rangle\!\!\Big\rangle\ \le\ \frac{c_\varphi}{p_0}\ \frac{\big(\mathbb E\,K_t^{2q}\big)^{1/q}}{\langle S^2\rangle}\ \Big(\frac{4V_t}{a^2}\Big)^{1-1/q},$$
with $\mathbb EK_t^{2q}$ the moment of the kick avalanche of a site at a fixed $w$. By Lemma 9.2 of the first note the left side bounds $\langle\!\langle\mathbb 1\{S^-(a)>0\}\rangle\!\rangle$.

*Proof.* Proposition 6.1 with $\Psi=K_t^2$: $\rho\langle S^2\mathbb 1\{\cdot\}\rangle=m^2\sum_t\mathbb E[hK_t^2\mathbb 1\{\cdot\}]\le m^2c_\varphi N\,(\mathbb EK_t^{2q})^{1/q}P(\cdot)^{1-1/q}$ by Hölder. Divide by $\rho\langle S^2\rangle=Np_0m^2\langle S^2\rangle$. $\square$

**What it gives (derived, with the avalanche exponents).** If $P(K_t>s)\sim s^{-(\tau-1)}$ up to the cutoff $S_m\sim L^{d+\zeta}$, with $\tau=2-2/(d+\zeta)$, then $(\mathbb EK_t^{2q})^{1/q}/\langle S^2\rangle\sim S_m^{(\tau-1)(1-1/q)}=L^{(d+\zeta-2)(1-1/q)}$, and the bound is
$$\Big[\,C\,\frac{L^{\,d+\zeta-2}}{(a\,m^\zeta)^2}\Big]^{1-1/q}.$$
So **(Age$^+$), and with it the break-up statement (BU) of the first note, holds for $a\,m^\zeta\ge\Lambda_\epsilon\,L^{(d+\zeta-2)/2}$**, for every $q$ the same threshold. On the line this is $L^{(\zeta-1)/2}$, about $L^{1/8}$: a small power above the scale $a\,m^\zeta\sim1$ where it is wanted, and far below the trivial scale $\delta\sim1$ of the first note, Proposition 9.3 (which is $a\,m^\zeta\sim L^{2-\zeta}$).

**What is missing for the scale $a\,m^\zeta\sim1$.** One of two things.

1. *An exponential tail for the unweighted age,* $P(\text{entry age}\ge a)\le Ce^{-c\,a\,m^\zeta}$. With Hölder it gives (Age$^+$) for $a\,m^\zeta\ge C'\ln L$. By Proposition 6.1 this is an exponential lower-tail bound for the gain of the frozen force: the held site is passed by no avalanche for a stretch $a$. It is a mixing statement in $w$ for avalanches through one site.
2. *Decorrelation of the weight:* that $K_t^2$, at the moment the site is released, is not larger on the event "old" than on average. This is the mirror image of (M): (M) says a site just touched does not launch larger avalanches; this says a site left alone for long does not. A site left alone for long sits in a region that has not moved while the well advanced, which is a loaded region. So here the natural guess goes the wrong way, and I expect the weight to be larger on old sites. Then only route 1 works, with its logarithm.

**Status of task 5.** Proved: the exact handle (6.1); the unweighted tail in the right scaled variable with the power $-2$ (6.2); the weighted statement above $L^{(d+\zeta-2)/2}$ (6.3, given the avalanche exponents). Open: the weighted statement at $a\,m^\zeta$ of order one, or of order $\ln L$.

## 7. Task 6: verdict

### 7.1 The short-range line with Arrhenius jitter: the sharpest sufficient statement

Arrhenius jitter, $\bar g_1=2\ln2$, linear-response value $2\ln2\,\chi\,\delta/m^2$. By Theorem 1.1, exactly and with no truncation,
$$D_{22'}=\vartheta\,\chi_\delta\,2\ln2\,\frac{\delta}{m^2}\int_0^1\mathcal O_r\,dr,\qquad\vartheta=1+O(c_\varphi\delta).$$
So the lower bound for $\lambda\le\lambda_0$, uniformly in $m$ and $N$, **is** the statement $\int_0^1\mathcal O_r\,dr\ge c$. The sharpest hypotheses now sufficient, in decreasing strength:

> **(T$_{\rm Arr}$), the trigger as timer.** For an avalanche $A$ of the unjittered line with trigger $y$ and $|w-w_s|\le Ca$, let $\mathcal G_A(w)$ be the event, of the jitters of all thresholds but $y$, that in the frozen copy the site of $y$ is in its well with its neighbours where they are at $w_s$, and that toppling $y$ at $w$ launches at least $(1-\epsilon)S$. There are $C,\epsilon,\varpi>0$ such that for $\lambda\le\lambda_0$: $\ \big\langle\!\big\langle\inf_{|w-w_s|\le Ca}P_g(\mathcal G_A(w))^2\big\rangle\!\big\rangle\ge\varpi^2$.
>
> **(O$_\kappa$), overlap.** $\mathcal O_1\ge\kappa$: two independent thermal histories at one $w$ share a fraction $\kappa$ of the weight carried by single thresholds.
>
> **(O$_{\kappa,r_0}$).** $\mathcal O_{r_0}\ge\kappa$ for some fixed $r_0>0$.

- (T$_{\rm Arr}$) gives $D_{22'}\ge\varpi^2(1-\epsilon)^2(1-\epsilon_C)\,2\ln2\,\chi\,\delta/m^2$ with $\epsilon_C=1-\frac2{\bar g_1}\int_{-C}^C\bar\mu(1-\bar\mu)$, by Corollary 3.3 with the trigger as the only timer, $c^0=(w_s-w)/a$, $k=(1-\epsilon)S$. **(Proved as an implication.)** It is (B′) for unbounded jitter: the worst case over the other jitters, which forced the global sandwich and the factor $\ln(Np_0\delta)$ in part 1, 5.3 to 5.5, is replaced by a probability over them. **The logarithm of the system size is gone** from the sufficient condition. Whether a logarithm of the number of launchers of one bulk remains inside (T$_{\rm Arr}$) is part of what is open.
- (O$_\kappa$) allows any thresholds as timers (a fed thread, a pre-empting site, an alternative launcher), each in its share of the histories. (O$_{\kappa,r_0}$) is weaker again.
- **Alternative launchers are not an obstacle for Arrhenius jitter (proved for pure alternatives).** With several launchers of the same bulk the trigger alone has a small share, so (T$_{\rm Arr}$) fails, but every launcher is a timer. For pure alternatives (part 1, 5.2), with $p_j$ the share of launcher $j$ in $\Lambda$, $\sum_jp_j=1$:
$$\int Q_1\,dw=S^2a\sum_j\ln\frac{2}{2-p_j},\qquad\int\mathrm{Var}\,dw=S^2a\ln2,\qquad\int Q_0\,dw=S^2a\sum_j\ln(1+p_j),$$
from $Q_1=S^2e^{-2\Lambda}\sum_j(e^{p_j\Lambda}-1)$, $Q_0=S^2e^{-\Lambda}\sum_j(1-e^{-p_j\Lambda})$ and $dw=a\,d\Lambda/\Lambda$. Term by term $\ln\frac2{2-p}\ge\frac12\ln(1+p)$ on $[0,1]$, so $Q_1\ge\frac12Q_0$ and $Q_1\ge0.72\,\mathrm{Var}$ whatever the number of launchers. So (O) holds there with $\kappa=\frac12$, and hypothesis (P) of part 1 is not needed. For $\pm1$ jitter pure alternatives violate (O), and the lower bound.
- **At first order in $\delta$** all of them reduce to the same two numbers as in the first note: the deficit $1-\int\mathcal O_r$ is a multiple of $\delta(\mathfrak b+\mathfrak b_F)$ (in the tree it is $\frac{\bar g_1}8\tilde\pi_{\rm cut}$, derived; on the line the constant was not computed). By Section 4, $\mathfrak b_F\simeq p_0\bar\kappa\,C_K\,\mathfrak b$. So on the line the whole question is
$$\mathfrak b\ \le\ C\,L^{2-\zeta}\qquad\text{and}\qquad C_K\ \le\ C :$$
*a site that an avalanche has just moved, or whose far neighbour an avalanche has just moved, launches at threshold an avalanche whose mean square is at most a constant times the typical one.*

### 7.2 Can (B′) be replaced by something provable?

**No.** It can be replaced by something weaker and exact in form, (O), and for Arrhenius jitter by (T$_{\rm Arr}$) without the logarithm. None of them is proved for the line. What stands between the proved statements and the bound is the same in every formulation: a second moment of the avalanche launched right after another one, with weight one on the first. Every identity in the archive that reaches two avalanches at separation $0^+$ carries the size of the first as a weight (pair identity, local pair identity, mixed pair identity of the pinned system).

What the tree adds to the picture:

- The lower bound is **not** a consequence of locality of the kicks alone. In the sparse random graph every kick is $\kappa\gg\delta$, the launchers are not redundant, (M) holds, and still $D_{22'}/D_{\rm LR}\to0$ at fixed scaled jitter. So a proof for the line must use the geometry that makes $n$ small: a site not yet reached can be fed from the far side only by an avalanche that ends there (rate $p_0m^2$, Proposition 4.1), against rate $K$ in the tree.
- The quantity to bound is $n$, the number of foreign barriers inside the window on the path to a typical toppling, $S^2$-weighted. On the line $n\sim\lambda$ if $\mathfrak b\sim L^{2-\zeta}$ and $C_K=O(1)$.

### 7.3 Table

| Statement | Status | Rests on |
|---|---|---|
| $D_{22'}=\vartheta\chi_\delta\bar g_1\frac\delta{m^2}\int_0^1\mathcal O_r\,dr$; Arrhenius without truncation | proved | (I), (R), (S) for the jittered ensemble |
| Lower bound from (O$_\kappa$), (O$_{\kappa,r_0}$), timers, (T$_{\rm Arr}$) | proved as implications | the same |
| (B′) $\Rightarrow$ (O); not conversely | proved; gate proved, tree derived | first note, Proposition 2.3 |
| Tree: $D_{22'}=\chi\Delta_1$, $D_{22'}/D_{\rm LR}=2/(1+\sqrt{1+2n\bar g_1})$, $n=\delta K/p_0m^4$; both jitter laws | derived | (T), $aK\ll1$ |
| Tree: timing narrowed; (B), (O) and the lower bound fail together as $n\to\infty$ | derived | the same |
| First note 7.4 and its verdict row "(B) necessary: doubtful" | **refuted** for the tree; the toy with many barriers violates the sum rule | 2.7, 2.8 |
| First note 7.5 (the line): edge rate | proved, exact, no logarithm | trigger formula, connected supports |
| First note 7.5: thread count $\propto\mathfrak b$; independence of margin and feeding | proved | part 1 Theorem 6.1; decoupling at a held site |
| First note 7.5: $\mathfrak b\sim L^{2-\zeta}$; $C_K=O(1)$ | **open** (argued) | (M)-type statements |
| Series toy, Arrhenius: needed only $2\ln2/\ln\Theta$; pre-empting only no narrowing; both $0.62\,\bar g_1$ | exact for the toy | — |
| Age of the seed: exact survival formula; unweighted tail $\le C(am^\zeta)^{-2}$ | proved | (I); finite $V_t\le w_2m^{-2\zeta}$ |
| Break-up (Age$^+$), (BU) for $a\,m^\zeta\ge\Lambda L^{(d+\zeta-2)/2}$ | derived | avalanche exponents |
| Break-up at $a\,m^\zeta\sim1$ or $\ln L$ | **open** | exponential tail of the age, or decorrelation of $K^2$ from old age |
| (O) or (B′) for the line | **open** | — |

## 8. Errors and limits

- **Nobody has checked this.**
- **Section 2 is derived, not proved.** It assumes the tree limit (T), first order in $aK$, $\delta/\kappa$, $m^2/c$, and a critical branching structure with independent states of the targets. The median rule keeps three kicks per node. The model was not simulated. The two checks of 2.6 are internal: check A tests the chain of medians against the branching computation through an exact identity; check B tests the coefficient of $n$ by a computation that uses neither. The grid solution tests algebra only. The regime $aK\gtrsim1$ is not treated. For Arrhenius jitter the early side of a shift is unbounded; I used only that its tail is exponential, so that a fourth kick interchanges with probability $O((aK)^2)$.
- **The statement "(B) fails together with the lower bound in the tree" corrects the first note**, Sections 7.4 and 10. The correction rests on Section 2 and so is itself derived, not proved. The statement that the toy with many barriers violates the sum rule is exact for the toy; that the sum rule holds for every automaton is Theorem 1.1, item 3; the step "so the toy's ensemble is not that of an automaton" assumes that the $S^2$-weight sits in bulks with a firing position and that bulks do not share pivotal thresholds.
- **"Why many fresh barriers do not occur" (2.8) is argued** on two cases. I did not find, and did not exclude, a stationary automaton under (I) and (R) with many fresh barriers on one path. An earlier draft of this note claimed such a comb as an example where (B′) fails and the lower bound holds; that claim was wrong as stated and is removed. The separation of (O) from (B′) now rests on the gate (one barrier; proved) and on the tree at $n$ of order $0.05$ to $1$ (derived).
- **Theorem 1.1 and Section 3 are proved**, with the same standing assumptions as part 1: Lemma 3.1 of part 1, countably many coordinates handled as in part 1 (Theorem 2.1, remark), and (S) for the jittered ensemble. The constants carry $\chi/\chi_\delta$, which nobody has bounded. (O) is the lower bound restated; its content is the form, not a proof.
- **Proposition 3.2** needs the event $G$ to fix $c_y(g)$ exactly. For a trigger this is the quiet event; for other timers it is a statement about the frozen copy that I verified only in the gate.
- **Section 4.** Proposition 4.1 uses that all jumps are forward and elasticity is nearest-neighbour. Lemma 4.3 is for an open chain or the infinite line. Proposition 4.4 is first order: one root cause, the thread in its well throughout the window. Overlap feeding (the foreign avalanche toppled the thread's own site) is not analysed. The estimate $\mathfrak b_F\simeq p_0\bar\kappa C_K\mathfrak b$ treats the kick of an edge event as of order one and independent of the rest. The two scaling counts of $\mathfrak b$ are arguments; the pile-up force $c\,r^{\zeta-1}$ is a guess from linear elasticity. The estimate of $\langle|\partial A|\rangle$ in higher dimension assumes compact supports.
- **Section 5 is a toy.** Its numbers are quadratures of exact formulas for the toy and say nothing about a model. The Poisson form differs slightly from the fixed number of barriers of the first note (for example $0.887$ against $0.875$ at one barrier per four).
- **Section 6.** Proposition 6.2 needs a finite variance of $u_t-w$, and the scaling $V_t\sim m^{-2\zeta}$ is assumed, not proved. Proposition 6.3 is an inequality; its use assumes the avalanche exponents for the kick avalanche of a site at a typical time. The expectation that old sites carry more weight (6.3, point 2) is an argument.
- **(T$_{\rm Arr}$)** removes the logarithm of the system size from the sufficient condition. It does not show that the condition holds, and a logarithm of the number of launchers may reappear inside it; for alternatives the wider hypothesis (O) avoids that.
- I did not reread the literature. No statement here is taken from a source outside the archive.
- **Asked and not done:** a proof of (O), (B′) or anything equivalent for the line; the tree for $aK\gtrsim1$; the constant relating $1-\int\mathcal O_r$ to $\delta(\mathfrak b+\mathfrak b_F)$ on the line; break-up at $a\,m^\zeta$ of order one.

## 9. Files

- `/home/claude/out/step6_timing_without_seed.md` (this note)
- `/home/claude/work/lemma6b/rn_selfconsistent.py`: grid solution of (2.1) and (2.3) against the closed forms (2.2) and (2.4), for $\pm1$ and Arrhenius laws. Run as `python3 -I rn_selfconsistent.py` (about 35 s); its output is saved in `rn_out.txt` beside it.
- `/home/claude/work/lemma6b/toy_arrhenius.py`: quadrature of the formulas of Proposition 5.1 for both laws. Run as `python3 -I toy_arrhenius.py`.
- From the first note, unchanged: `hunt.py`, `show_example.py`, `toy_series.py` in the same directory.

No existing file in `/home/claude/out` was changed.
