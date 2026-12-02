# Step 6, the lower bound, part 3: the aftershock hypothesis (B)

30 November 2026 (UTC). Written by Claude (subagent). Nobody has checked this note.

This continues `step6_lower_bound.md` ("part 1") and `step6_lower_bound_part2.md` ("part 2") and uses `seed_conditional_bounds.md` ("the seed note"). It is theory. Three small scripts are described in Section 12: one hunts for counterexamples to the deterministic statements, one prints a deterministic example, one evaluates a toy by exact recursion. None is a simulation of the physics, and none is evidence for a statistical statement about coupled sites.

## 0. Summary

**Tasks.** (A) Check Theorem 2.4 of part 2. (B) Prove or refute hypothesis (B), or say what blocks. (C) Two supporting statements. (D) Verdict.

**Answers.**

- **(A) Theorem 2.4 is correct.** Every step was rederived. One identity is sharper than the one used (the cut part minus the pre-empted part is exactly the size difference of the twins), so the constants improve from $4c_\varphi\delta+3\pi^-+(6e^{2c_\varphi\delta}+1)\tilde\pi_{\rm cut}$ to $3c_\varphi\delta+\tfrac52\pi^-+(4e^{2c_\varphi\delta}+1)\tilde\pi_{\rm cut}$. The version for threshold densities with edges, which part 2 left unwritten, is written out. Corollary 2.6 is correct.
- **(B) is not proved for the line, and not refuted for the line.** What is new:
  1. (B) is an inequality between two expectations at one fixed well position (Section 2). Its second half can be replaced by a mean-square cut, with no case split.
  2. **The description of (B) in words in part 2 is incomplete.** A large avalanche can be lost to an early launch although no site is left near threshold: one of its topplings needed a kick from a separate avalanche that fell inside the window. A deterministic example on a ring of six sites is given, and 233 were found by search. Every cut has one of two root causes: a toppling with margin below $2\delta$, or such a foreign event (Lemma 5.5).
  3. **The reduction proposed in the brief gives the first half of (B) only.** "The mean of $K_e^2$ after a touch is at most a constant times typical" bounds $\pi^-$ and says nothing about foreign events.
  4. **(B) fails in the sparse random graph of part 2, Section 5.2**, by the factor $c/m^2$ (derived in the tree limit). Item 18 of part 2 is wrong: it counted weak links and missed foreign kicks, which are more frequent by $c/m^2$. In that model the premise of item 3 holds and (B) fails.
  5. A toy with both kinds of foreign event (needed kicks, and kicks that pre-empt) has two histories differing by $\tfrac49$ of the linear-response value however many such events there are. So **(B) is sufficient for the lower bound and probably not necessary**: the bulk can be timed by another single threshold.
  6. In a Brownian-force automaton on any graph the first half of (B) is exact: $\pi^-=1-e^{-2a\nu}$, with $\nu$ the rate at which a site is touched.
  7. The profile field of the seed note has exact symmetries, exact first moments and a mixed pair identity. (B) does not reduce to a finite mixed cumulant; the reasons are different from the one given in part 2.
- **(C1)** $\mathbb E\,G_B^2$ is an exact functional of a force correlator under local drive. The bound $\mathbb EG_B^2\le C\langle S^2\rangle$ needs two statements, both open.
- **(C2)** For Arrhenius jitter, the two-history quantity at $\delta$ is at least the one at $c\delta$ in an ensemble of the same class, for every $c\in(0,1]$ (proved). So once the copies have separated they stay separated; no mixing statement is needed for that. The statement about one avalanche needs the upper tail of the age of the seed, which is open.
- **(D)** The open statement is (B′) of Section 2.3, for the line. At first order in $\delta$ it is two numbers: the density of *threads at zero margin* and the rate of *threads fed by a foreign avalanche*, both required to be at most $C\,L_m^{2-\zeta}$ (Section 10).

| # | Statement | Where | Status |
|---|---|---|---|
| 1 | Twin algebra of part 2 (Lemma 2.1) | 1.2 | correct; proved |
| 2 | $R_{\rm cut}-R_{\rm pre}=S-S^-$ exactly; $S R_{\rm cut}\le\tfrac32[S^2-(S^-)^2]_++S^-R_{\rm pre}$ | 1.2 | proved; hunted, no counterexample |
| 3 | Twin transfer and law of the early twin (Lemma 2.2, Proposition 2.3 of part 2) | 1.3 | correct; proved; one-to-one map hunted in both directions |
| 4 | Duality (Theorem 2.4 of part 2) | 1.4 | correct; proved; constants improved |
| 5 | Duality for densities with edges: add $\tfrac52\pi_{\rm edge}$ | 1.5 | proved |
| 6 | Corollary 2.6 of part 2 (one particle) | 1.6 | correct; proved |
| 7 | (B) as an inequality between two expectations at fixed $w$ | 2.2 | proved |
| 8 | $\tilde\pi_{\rm cut}\le e^{2c_\varphi\delta}\mathfrak p+\tilde\pi_{{\rm cut},2}$; (B) is equivalent to (B′) given the pair term | 2.3 | proved |
| 9 | Part 2's description in words of the second half of (B) | 2.4 | **refuted** (deterministic examples); the formal (B) is not affected |
| 10 | Lost thresholds: $R_{\rm cut}$ is the sum of their jumps; a lost threshold costs at least what hangs on it; every cut has a weak or a foreign root cause | 5.4 | proved; hunted |
| 11 | $\pi^-$ as an exact sum over touches; $\pi^-\le2\lambda(\nu/m^\zeta)(\bar h/p_0)\mathfrak M$ | 3.1 | proved |
| 12 | The part of $\pi^-$ with a toucher of size at least $\eta S$ is at most $\mathfrak p/\eta$ | 3.2 | proved |
| 13 | "(B) follows from: mean of $K_e^2$ after a touch is at most a constant times typical" (the brief) | 3.3, 7.3 | **refuted** as stated: it gives $\pi^-$ only (tree model: derived) |
| 14 | Pinned system: full shift symmetry; $\mathbb E\,U$ linear; $\mathbb E\Psi=m^2(1+\gamma)(w-p)+{\rm const}$ | 4.1 | proved, given stationary well positions |
| 15 | Mixed pair identity for one increment in $w$ and one in $p$ | 4.2 | derived |
| 16 | (B) does not reduce to a finite mixed cumulant; what the mixed second cumulant does control | 4.3 | argued (three reasons); the positive statement is derived |
| 17 | A kick that leaves the site in its well has bounded local displacement: no factor $L^\zeta$ is lost for kicks. For entries no such weight was found | 4.4 | first: proved; second: open |
| 18 | Lattice lemma; two-kick commutation $K_{e|e'}-K_e=K_{e'|e}-K_{e'}={\rm Syn}-{\rm Red}$ | 5.1, 5.2 | proved; hunted |
| 19 | $K^2$ after a kick is at most twice a clustering term plus twice an interaction term | 5.3 | proved as an inequality; the two terms are **open** |
| 20 | After an avalanche, weighted by its size, the launch power of the system is the typical one times $1-\Delta''(0^+)/Nm^4$ | 6.1 | proved, given the pair identity |
| 21 | No order argument for the mean square | 6.3 | argued |
| 22 | One particle: (B) holds, $\pi^-\le2c_\varphi\delta$, $\tilde\pi_{\rm cut}\le3c_\varphi\delta$ | 7.1 | proved (part 2; constants from row 2) |
| 23 | Brownian-force automaton: memoryless state, independent avalanches, $\pi^-=1-e^{-2a\nu}$, transfer with density ratio one | 7.2 | proved |
| 24 | Sparse random graph: $\tilde\pi_{\rm cut}\approx\frac4\varepsilon\frac\delta\kappa\,[1+c_2c/m^2]$; (B) fails at fixed $aK$; item 18 of part 2 is wrong | 7.3 | derived (tree limit); **refutes** item 18 of part 2 |
| 25 | Series toy: mixed needed and pre-empting barriers give $\mathbb E|T-T'|\to\tfrac49a$; needed barriers alone give about $2.6\,a/k$ | 7.4 | exact for the toy |
| 26 | (B) is sufficient for the lower bound, not necessary | 7.4 | argued |
| 27 | On the line, at first order in $\delta$, (B′) is $\mathfrak b+\mathfrak b_F\le C L_m^{2-\zeta}$ | 7.5, 10 | derived (first order); sizes argued |
| 28 | $\mathbb EG_B^2=(|B|\Theta'/m^2)^2+2m^{-4}[C_B(0)-C_B(\Theta'/m^2)]$ | 8.1 | proved, given the local tilt symmetry |
| 29 | $\mathbb EG_B^2\le C\langle S^2\rangle$ | 8.2 | derived from $(A_B)$ and $(M_B)$; both **open** |
| 30 | Arrhenius: $D_{22'}(\delta;\varphi)\ge D_{22'}(c\delta;\tilde\varphi_{\delta,c})$ for $0<c\le1$ | 9.1 | proved |
| 31 | Above $\lambda_0$ the copies do not come together again | 9.1 | derived from the lower bound at $\lambda_0$ for a family of densities |
| 32 | One avalanche: the early launch is void if the seed entered its well inside the window; break-up follows from the upper tail of the seed's age | 9.2 | proved (first); the tail is **open** except at the trivial scale $\delta>\Theta'$ |
| 33 | (B′) for the line | 10 | **open** |

**Status words** as in part 1. Numbered statements are proved under the assumptions they name unless their text says derived or argued.

## 1. Task A: check of Theorem 2.4 of part 2

### 1.1 Notation

As in parts 1 and 2. In brief:

- A threshold is $e=(t,k)$: site $t$, well $k$. $n^{\rm fr}(w)$, $n^{\rm ki}(w)$ are the unjittered states with $\theta_e=+\infty$ (frozen) and $\theta_e=-\infty$ (kicked). $F_e(w)$ is the force on $t$ in the frozen copy when $t$ is in well $k$, and $-\infty$ before. $K_e(w)=\sum_i[u_i(n^{\rm ki}(w))-u_i(n^{\rm fr}(w))]$.
- $a=\delta/m^2$, $L_m=1/m$, $\lambda=\delta\,m^{-(2-\zeta)}=\delta L_m^{1/\nu}$, $\varsigma=2c_\varphi\delta$. $\sigma_0=zc+m^2$ is the drop of a site's own force per unit jump ($z$ neighbours). $\ell_e$ is the length of the jump out of threshold $e$, $\ell_{\min}$ the least jump length, $(\Lambda u)_i=\sum_{j\sim i}(u_i-u_j)$. $\rho$ is the rate of avalanches per unit $w$, $\langle\cdot\rangle$ the average over avalanches, $\langle\!\langle\cdot\rangle\!\rangle=\langle S^2\,\cdot\rangle/\langle S^2\rangle$.
- $D_{22'}$ is $\tfrac12m^4N$ times the mean squared difference of $\bar u$ between two copies with independent jitters $\delta g$; $\chi=m^4\langle S^2\rangle/2\langle S\rangle$ is the cusp, $\tilde\chi=\chi\,m^{-(4-d-\zeta)}$; $\Delta$ is the force correlator of part 1.
- (S) stationarity, (I) independent thresholds with density $\varphi$, (R) $|\ln\varphi(\theta)-\ln\varphi(\theta')|\le c_\varphi|\theta-\theta'|$. (R) forces $\varphi>0$ on the whole line.
- Trigger formula (Lemma 1.1 of part 1): for $\Psi\ge0$ free of $\theta_e$, $\ \mathbb E\sum_{w_s\in J:\,e\text{ triggers}}\Psi(w_s)=m^2\int_J\mathbb E[\varphi(F_e(w))\Psi(w)]\,dw$.
- Twins, for $w'<w$, $w-w'=x/m^2$: $A=u(n^{\rm ki}(w))-u(n^{\rm fr}(w))$, $A^-=u(n^{\rm ki}(w'))-u(n^{\rm fr}(w'))$, $C=u(n^{\rm ki}(w))-u(n^{\rm ki}(w'))$, $D=u(n^{\rm fr}(w))-u(n^{\rm fr}(w'))$, all site by site and all $\ge0$; $S=|A|$, $S^-=|A^-|$, $R_{\rm cut}=\sum_i\min(A_i,C_i)$, $R_{\rm pre}=\sum_i\min(A^-_i,D_i)$. $|v|$ is the sum of the components of $v$.
- Calm stretch $\mathcal C$: $t$ is in well $k$ in the frozen copy at $w'$ and the frozen copy topples no neighbour of $t$ in $[w',w)$. $\mathcal C^-$, $\mathcal C^+$: the calm stretch before, after, a true avalanche. $\pi^-,\pi^+,\tilde\pi_{\rm cut},\hat\pi_{\rm pre}$ as in part 2, Section 2.3, with $x=2\delta$.

### 1.2 The algebra (Lemma 2.1 of part 2)

**Verdict: correct.** The identity $A+D=A^-+C$ and the three items follow as written. There is a sharper statement.

**Lemma 1.1.** Site by site $\min(A_i,C_i)-\min(A^-_i,D_i)=A_i-A^-_i$. Hence

1. $R_{\rm cut}-R_{\rm pre}=S-S^-$ exactly;
2. $R_{\rm cut}=\big|u(n^{\rm ki}(w))\big|-\big|u(n^{\rm fr}(w))\vee u(n^{\rm ki}(w'))\big|$ and $R_{\rm pre}=\big|u(n^{\rm fr}(w))\wedge u(n^{\rm ki}(w'))\big|-\big|u(n^{\rm fr}(w'))\big|$, with $\vee,\wedge$ the site-wise maximum and minimum;
3. $S\,R_{\rm cut}\le\tfrac32[S^2-(S^-)^2]_++S^-R_{\rm pre}$ and $S^-R_{\rm pre}\le\tfrac32[(S^-)^2-S^2]_++S\,R_{\rm cut}$.

*Proof.* If $C_i\le A_i$ then $D_i=A^-_i+C_i-A_i\le A^-_i$, and the difference of the minima is $C_i-D_i=A_i-A^-_i$. If $C_i>A_i$ then $D_i>A^-_i$ and the difference is $A_i-A^-_i$. Sum over $i$ for 1. Item 2 is $\min(A_i,C_i)=u_i(n^{\rm ki}(w))-\max(u_i(n^{\rm fr}(w)),u_i(n^{\rm ki}(w')))$ and its mirror image. Item 3: by 1, $S\,R_{\rm cut}=S(S-S^-)+S\,R_{\rm pre}\le[S^2-(S^-)^2]_++S\,R_{\rm pre}$, and $S\,R_{\rm pre}\le S^-R_{\rm pre}+(S-S^-)_+S^-\le S^-R_{\rm pre}+\tfrac12[S^2-(S^-)^2]_+$ because $R_{\rm pre}\le S^-$. $\square$

- Item 2 says what the two quantities are. $R_{\rm cut}$ is the **synergy** of two perturbations of the frozen state at $w'$, "topple $e$" and "advance the well by $x/m^2$": what both together do beyond the union of what each does alone. $R_{\rm pre}$ is their **redundancy**: what each of them does that the other does too. Item 1 is: gain equals synergy minus redundancy.
- Item 3 replaces the constants $(2,2)$ of part 2 by $(\tfrac32,1)$.

Hunt (`hunt.py`, test T2): 16 883 random thresholds and stretches on rings of 2 to 6 sites; no violation of $A+D=A^-+C$, of items 1 to 3, or of positivity.

### 1.3 The transfer and the law of the early twin (Lemma 2.2, Proposition 2.3 of part 2)

**Verdict: correct.** The proof is one change of variable in the trigger formula. Its inputs, checked one by one:

1. $\Psi$, the twin pair and the calm event are computed from the frozen and kicked copies at $w'$ and $w$. Neither copy contains $\theta_e$. So the trigger formula applies at $w$ and at $w'$.
2. On the calm event the frozen force has slope $m^2$ and no jump on $[w',w]$, so $F_e(w)=F_e(w')+x$.
3. (S) is used once: to move the unit window $J$ of well positions by $x/m^2$.
4. The deterministic content is a one-to-one map: lowering $\theta_e$ by $x$ turns "$e$ triggers at $w$ after a calm stretch" into "$e$ triggers at $w'$, and with $e$ held the stretch after is calm", and raising it does the reverse. Part 2 hunted the first direction. Both are needed for an equality. Hunt (test T1): 9 953 trials late to early, 11 277 early to late, no violation.

So $\mu_L(\Psi)=\mu_E(\varpi\Psi)$ with $\varpi=\varphi(\theta_e+x)/\varphi(\theta_e)$, and Proposition 2.3 follows with $\Psi=\psi(S^-)$.

The same change of variable without the calm event gives a second form, used in Section 9.

**Lemma 1.2 (transfer without calm).** Assume (S), (I) and $\varphi>0$ everywhere. For $\Psi_e(w)\ge0$ free of $\theta_e$ and $a>0$,
$$\mathbb E\!\!\sum_{A\text{ per unit }w}\!\!\Psi_{e_A}(w_A)\,\mathbb 1\{F_{e_A}(w_A-a)>-\infty\}=\mathbb E\!\!\sum_{A'\text{ per unit }w}\!\!\varpi_a(A')\,\Psi_{e_{A'}}(w_{A'}+a),\qquad\varpi_a(A')=\frac{\varphi\big(F_{e}(w_{A'}+a)\big)}{\varphi(\theta_{e})}\Big|_{e=e_{A'}} .$$
Here $e_A$ is the trigger of $A$ and $w_A$ its well position; $F_e(w_{A'}+a)$ is the force on the trigger of $A'$ if it is held for a further stretch $a$.

*Proof.* The left side is $m^2\sum_e\int\mathbb E[\varphi(F_e(w))\Psi_e(w)\mathbb 1\{F_e(w-a)>-\infty\}]dw$. Put $w=w'+a$, multiply and divide by $\varphi(F_e(w'))$, and read the trigger formula at $w'$ backwards. $\square$

### 1.4 The duality (Theorem 2.4 of part 2)

**Verdict: correct.** I rederived each line.

- $\mu_L(S^2)=1-\pi^-$ and $\mu_E((S^-)^2)=1-\pi^+$: by definition, because the true avalanche is the late twin in one reading and the early twin in the other.
- $\mu_L((S^-)^2)=\mu_E(\varpi(S^-)^2)\ge e^{-\varsigma}(1-\pi^+)$ and $\mu_L(S^-R_{\rm pre})\le e^{\varsigma}\hat\pi_{\rm pre}$: Lemma 2.2 and (R). Both are finite, so the subtraction in the next line is legitimate.
- $[(S^-)^2-S^2]_+\le2S^-(S^--S)_+\le2S^-R_{\rm pre}$: correct.
- First inequality, "loss is at most gain", second inequality, mirror image: correct arithmetic.
- $\pi_{\rm loc}\le\pi^-+\pi^+$, $\pi_{\rm cut}\le\tilde\pi_{\rm cut}$, $\pi_{\rm pre}\le\hat\pi_{\rm pre}$: I compared the definitions with part 1. The quiet event $Q^*$ is $\mathcal C^-\cap\mathcal C^+$ for $x=2\delta$; $C^*_i$ of part 1 is $C_i$ for the pair $(w_s-2a,w_s)$; $B^*_i$ is $D_i$ for the pair $(w_s,w_s+2a)$. Correct.

With item 3 of Lemma 1.1 in place of item 3 of Lemma 2.1 of part 2:

**Theorem 1.3 (duality, sharpened constants).** Assume (S), (I), (R). Then
$$\pi^-\le\varsigma+\pi^++2e^{\varsigma}\hat\pi_{\rm pre},\qquad\tilde\pi_{\rm cut}\le\tfrac32\varsigma+\tfrac32(\pi^+-\pi^-)+4e^{\varsigma}\hat\pi_{\rm pre},$$
$$\pi^+\le\varsigma+\pi^-+2e^{\varsigma}\tilde\pi_{\rm cut},\qquad\hat\pi_{\rm pre}\le\tfrac32\varsigma+\tfrac32(\pi^--\pi^+)+4e^{\varsigma}\tilde\pi_{\rm cut},$$
$$\pi_{\rm loc}+\pi_{\rm cut}+\pi_{\rm pre}\ \le\ 3c_\varphi\delta+\tfrac52\,\pi^-+(4e^{2c_\varphi\delta}+1)\,\tilde\pi_{\rm cut}.$$

*Proof.* As in part 2, with $\tilde\pi_{\rm cut}=\mu_L(SR_{\rm cut})\le\tfrac32\mu_L([S^2-(S^-)^2]_+)+\mu_L(S^-R_{\rm pre})$ and $\mu_L([S^2-(S^-)^2]_+)\le\varsigma+\pi^+-\pi^-+2e^\varsigma\hat\pi_{\rm pre}$. The last line: $\pi^-+\pi^++\tilde\pi_{\rm cut}+\hat\pi_{\rm pre}\le\tfrac32\varsigma+\tfrac52\pi^--\tfrac12\pi^++(4e^\varsigma+1)\tilde\pi_{\rm cut}$. $\square$

### 1.5 Densities with edges

Part 2 says the statement should carry the frequency of triggers near an edge and does not write it. Here it is. Let $\varphi$ be any density and $c_\varphi\ge0$ any number. Call a threshold value $\theta$ **good** if $e^{-\varsigma}\le\varphi(\theta\pm2\delta)/\varphi(\theta)\le e^{\varsigma}$ for both signs, and let $\pi_{\rm edge}$ be the $S^2$-weighted frequency of avalanches whose trigger has a threshold that is not good.

**Proposition 1.4.** Assume (S), (I). Then $\ \pi_{\rm loc}+\pi_{\rm cut}+\pi_{\rm pre}\le3c_\varphi\delta+\tfrac52(\pi^-+\pi_{\rm edge})+(4e^{2c_\varphi\delta}+1)\tilde\pi_{\rm cut}$.

*Proof.* Restrict both sums of Lemma 2.2 to pairs in which the late threshold $\theta_e$ and the early threshold $\theta_e-2\delta$ have ratio of densities in $[e^{-\varsigma},e^{\varsigma}]$; call the restricted sums $\mu^g_L,\mu^g_E$. Then $\mu^g_L(\Psi)=\mu^g_E(\varpi\Psi)$ with $\varpi\in[e^{-\varsigma},e^\varsigma]$, $\mu_L^g(S^2)\ge1-\pi^--\pi_{\rm edge}$, $\mu_E^g((S^-)^2)\le1-\pi^+$, and $\hat\pi_{\rm pre}\le\mu^g_E(S^-R_{\rm pre})+\pi_{\rm edge}$ because $R_{\rm pre}\le S^-$. Repeat the proof of the second line of Theorem 1.3: $\pi^+\le\varsigma+\pi^-+\pi_{\rm edge}+2e^\varsigma\tilde\pi_{\rm cut}$ and $\hat\pi_{\rm pre}\le\tfrac32(\varsigma+\pi^-+\pi_{\rm edge}-\pi^+)+4e^\varsigma\tilde\pi_{\rm cut}+\pi_{\rm edge}$. Add. $\square$

For a uniform density, $c_\varphi=0$ and $\pi_{\rm edge}$ is the weighted frequency of triggers within $2\delta$ of an edge. For the rigid block of part 2, Section 4.4, it is close to one, as it must be.

### 1.6 Corollary 2.6 of part 2 (dimension zero)

**Verdict: correct.** For $N=1$ the frozen copy does not move, so $\mathcal C^+$ always holds, $D=0$, $\pi^+=\hat\pi_{\rm pre}=0$. Theorem 2.4 gives $\pi^-\le2c_\varphi\delta$ and, with Theorem 1.3, $\tilde\pi_{\rm cut}\le3c_\varphi\delta-\tfrac32\pi^-$, so $\pi_{\rm loc}+\pi_{\rm cut}+\pi_{\rm pre}\le3c_\varphi\delta$ and the bound improves to $(1-3c_\varphi\delta)^2$. For uncoupled sites, $c=0$, "neighbour" in the calm event must be read as "site whose toppling changes the force on $t$": there is none. With that reading the proof is as written.

### 1.7 What the check does not cover

Theorem 2.4 is a statement about the four frequencies. It says nothing about what the events *are*. The description in words of $\tilde\pi^{\rm II}_{\rm cut}$ in part 2 is not accurate (Section 2.4), and the estimate of the frequencies in the sparse random graph is wrong (Section 7.3). Neither affects the theorem.

## 2. (B) restated

### 2.1 The trigger formula at a fixed well position

For a site $t$ and a well position $w$ let $e_t(w)$ be the threshold $t$ occupies in the true state, $f_t(w)$ the force on it, and $K_t(w)=K_{e_t(w)}(w)$ the avalanche that toppling $t$ now would launch. $h=\varphi/(1-\Phi)$ is the hazard of the threshold law, $\bar h=\sup h$ ($\bar h\le c_\varphi$ under (R)), and $p_0=\mathbb E\,h(f_t)$.

**Lemma 2.1 (hazard form).** Assume (I). For $\Psi_e(w)\ge0$ free of $\theta_e$: $\ \sum_k\mathbb E[\varphi(F_{(t,k)}(w))\Psi_{(t,k)}(w)]=\mathbb E[h(f_t(w))\,\Psi_{e_t(w)}(w)]$. Hence, with (S), $\ \mathbb E\sum_{A\text{ per unit }w}\Psi_{e_A}(w_A)=m^2\sum_t\mathbb E[h(f_t)\Psi_{e_t}]$, and $\rho\langle S^2\rangle=m^2\sum_t\mathbb E[h(f_t)K_t^2]$.

*Proof.* Given the rest of the landscape, $t$ occupies well $k$ at $w$ exactly when $F_{(t,k)}(w)>-\infty$ and $\theta_{(t,k)}>F_{(t,k)}(w)$ (Lemma 3.1 of part 1), which has probability $1-\Phi(F)$, and then $f_t=F$. $\square$

### 2.2 (B) as an inequality between two expectations

Let $\mathfrak a_t(w)$ be the **age** of $t$: $w$ minus the last well position at which $t$ or a neighbour of $t$ toppled. For the threshold $e=e_t(w)$ and the pair $(w-2a,w)$ write $K^-_t=K_e(w-2a)$ and $R_t=R_{\rm cut}$.

**Proposition 2.2.** Assume (S), (I). For one site $t$ of a homogeneous system,
$$\pi^-=\frac{\mathbb E\big[h(f_t)\,K_t^2\,\mathbb 1\{\mathfrak a_t<2a\}\big]}{\mathbb E\big[h(f_t)\,K_t^2\big]},\qquad\tilde\pi^{\rm II}_{\rm cut}=\frac{\mathbb E\big[h(f_t)\,K_t\,R_t\,\mathbb 1\{\mathfrak a_t\ge2a\}\mathbb 1\{R_t>K_t^-\}\big]}{\mathbb E\big[h(f_t)\,K_t^2\big]} .$$
So **(B) is the inequality**
$$\mathbb E\big[h(f_t)K_t^2\mathbb 1\{\mathfrak a_t<2a\}\big]+\mathbb E\big[h(f_t)K_tR_t\mathbb 1\{\mathfrak a_t\ge2a,\ R_t>K^-_t\}\big]\ \le\ C_B\,\lambda\ \mathbb E\big[h(f_t)K_t^2\big],$$
all three expectations in the stationary unjittered state at one fixed $w$.

*Proof.* Lemma 2.1 with $\Psi_e=K_e^2\mathbb 1\{(\mathcal C^-)^c\}$ and $\Psi_e=K_eR_{\rm cut}\mathbb 1_{\mathcal C^-}\mathbb 1\{R_{\rm cut}>K_e(w-2a)\}$. On the event that $t$ occupies $e$ at $w$, the frozen copy is the true copy up to $w$, so $\mathcal C^-$ is $\{\mathfrak a_t\ge2a\}$. $\square$

In words: the first term asks that the weight $hK^2$, which selects sites about to launch a large avalanche, does not favour young sites by more than a constant. The probability that a site is young is about $2a\nu$, with $\nu$ the rate at which a site is touched.

### 2.3 A form without the case split: (B′)

Let $\mathcal P(W)$ be the pair density of part 1 (ordered pairs of avalanches a distance $W$ apart, weight $S_1S_2$) and
$$\mathfrak p=\frac1{\rho\langle S^2\rangle}\int_0^{2a}\mathcal P(W)\,dW,\qquad\tilde\pi_{{\rm cut},2}=\Big\langle\!\!\Big\langle\mathbb 1_{\mathcal C^-}\Big(\frac{R_{\rm cut}}S\Big)^2\Big\rangle\!\!\Big\rangle .$$
With the pair identity and $\Delta''\ge0$ on $(0,2a]$, $\mathfrak p\le aNm^4/\chi=(Nm^d)\lambda/\tilde\chi$ (part 1, Proposition 4.3).

**Proposition 2.3.** Assume (S), (I), (R). Then $\ \tilde\pi_{{\rm cut},2}\le\tilde\pi_{\rm cut}\le e^{\varsigma}\mathfrak p+\tilde\pi_{{\rm cut},2}$ and $\ \tfrac12\tilde\pi^{\rm II}_{\rm cut}\le\tilde\pi_{{\rm cut},2}\le2e^\varsigma\mathfrak p+\tilde\pi^{\rm II}_{\rm cut}$. Hence
$$D_{22'}\ \ge\ \Big(1-3c_\varphi\delta-\tfrac52\pi^--(4e^{\varsigma}+1)\big(e^{\varsigma}\mathfrak p+\tilde\pi_{{\rm cut},2}\big)\Big)_+^2\ \chi\,\langle|g-g'|\rangle\,\frac\delta{m^2}.$$

*Proof.* $R_{\rm cut}\le S$ gives the first inequality. By Lemma 1.1, $S\le S^-+R_{\rm cut}$, so $SR_{\rm cut}\le S^-R_{\rm cut}+R_{\rm cut}^2$. And $R_{\rm cut}\le|C|$, the motion of the kicked copy in the window, so $\mu_L(S^-R_{\rm cut})\le e^\varsigma\mu_E(S^-|C|)$; in the early reading $S^-$ is a true avalanche and $|C|$ the true motion in the $2a$ that follow, which gives $e^\varsigma\mathfrak p$ (this is the proof of Proposition 4.3 of part 1 without the factor 2). On $\{R_{\rm cut}>S^-\}$, $S<2R_{\rm cut}$. The last bound of the second chain is $\tilde\pi_{{\rm cut},2}\le\tilde\pi^{\rm I}_{\rm cut}+\tilde\pi^{\rm II}_{\rm cut}$ and Proposition 4.3 of part 1. The inequality for $D_{22'}$ is Theorem 4.1 of part 1 with Theorem 1.3. $\square$

So, given $\mathfrak p=O(\lambda)$, (B) is equivalent to

- **(B′)** $\ \pi^-+\tilde\pi_{{\rm cut},2}\le C\lambda$: weighted by $S^2$, an avalanche is rarely launched from a seed touched less than $2a$ before, and the mean square of the fraction of it that an early launch leaves undone is small.

By Lemma 1.1, $R_{\rm cut}=S-\sum_i\big(u_i(n^{\rm ki}(w'))-u^*_i\big)_+$, with $u^*$ the configuration just before the avalanche. So $R_{\rm cut}/S$ is one minus the part of the early launch that reaches beyond $u^*$.

### 2.4 What the events are; part 2's description is incomplete

Part 2 describes $\tilde\pi^{\rm II}_{\rm cut}$ as "launched $2a$ early the trigger launches little, and the bulk follows from a site that this small launch leaves within $2\delta$ of threshold", and (B) as "large avalanches launched by a site that a smaller event has just left near threshold". **Refuted** as a description.

*Example* (`show_example.py`; ring of 6 sites, $c=0.279$, $m^2=0.384$, $\delta=0.0578$, so $2a=0.3015$). The true history has two avalanches inside the window. At $w=7.7595$ site 0 triggers and sites 0 and 5 advance one well; this kicks site 4 without toppling it. At $w_s=7.9569$ site 3 triggers $A$: site 3 advances one well and site 4 two wells, $S=3.169$. Launched at $w'=7.6554$, site 3 advances alone, $S^-=1.288$: site 4 lacks the kick from site 5. After this early launch the distances to threshold of sites 2, 3, 4 are $0.251$, $1.401$, $0.181$, all above $2\delta=0.116$. At $7.7595$ site 0 triggers as before, and now its avalanche also carries site 4 through two wells. $R_{\rm cut}=1.881>S^-$, and the calm stretch $\mathcal C^-$ holds. The bulk is launched by site 0, which the early launch did not touch; the site that the early launch prepared, site 4, is not near threshold.

Search (test T5): among 10 967 avalanches with a calm seed, 233 had $R_{\rm cut}>S^-$ with no site of the early launch or its neighbours within $2\delta$ of threshold afterwards.

So $\tilde\pi_{\rm cut}$ contains two kinds of event, made precise in Section 5.4:

- **weak link (W):** a toppling of $A$ made with a margin below $2\delta$;
- **foreign event (F):** a toppling of $A$ that needed a kick, or the arrival in its well, supplied by a *different* avalanche inside the window.

In an event (F) the bulk needs both the seed and the foreign avalanche. Its firing time is the later of two times. Part 1, Lemma 3.4, allows for this ("or earlier motion on the support inside the window"); part 2 lost it.

## 3. Route 1: resampling the seed's threshold

### 3.1 The exact formula and the reduction

A **touch** of $t$ is a true avalanche that topples $t$ or a neighbour of $t$. Touches of $t$ occur at rate $\nu$ per unit $w$. After a touch at $w_r$ the site occupies a threshold $e_r$ with force $f^+_r$. Let $T_r$ be the stretch until the next touch of $t$ in the copy with $e_r$ frozen, and $\hat h_r(s)=\varphi(f^+_r+m^2s)/(1-\Phi(f^+_r))\le\bar h$.

**Proposition 3.1.** Assume (S), (I). Then
$$\pi^-=\frac{1}{p_0\langle S^2\rangle}\ \mathbb E\!\!\sum_{r:\ \text{touches of }t\text{ per unit }w}\ \int_0^{\min(2a,T_r)}\hat h_r(s)\,K_{e_r}(w_r+s)^2\,ds\ \le\ 2\lambda\ \frac{\nu}{m^{\zeta}}\ \frac{\bar h}{p_0}\ \mathfrak M,\qquad\mathfrak M=\frac{\big\langle K^{*2}\big\rangle_{\rm touch}}{\langle S^2\rangle},$$
where $K^*_r=\sup_{0<s<\min(2a,T_r)}K_{e_r}(w_r+s)$ and $\langle\cdot\rangle_{\rm touch}$ is the mean over touches.

*Proof.* By Lemma 2.1 and Proposition 2.2 the numerator of $\pi^-$ for site $t$ is $\sum_k\mathbb E[\varphi(F_e)K_e^2\mathbb 1\{w-w_{\rm last}<2a\}]$, with $w_{\rm last}$ the last event of $e$ in its frozen copy (arrival of $t$ in the well, or a toppling of a neighbour). Integrate over a unit of $w$ and sort by the event $r$: between events $F_e(w_r+s)=F^+_r+m^2s$. Given the rest, $\theta_e>F^+_r$ has probability $1-\Phi(F_r^+)$, and on that event the frozen event is a true touch. The denominator is $\rho\langle S^2\rangle/Nm^2=p_0\langle S^2\rangle$. For the bound use $\hat h\le\bar h$ and $2a\,\nu=2\lambda\,\nu m^{-\zeta}$. $\square$

So the first half of (B) follows from three statements: (T) $\nu\le C_Tm^\zeta$, a property of single avalanches (the avalanches that carry the motion displace their sites by about $L_m^\zeta$); $p_0\ge p_{\min}>0$; and

- **(M)** $\ \mathfrak M\le C_M$: right after a touch, the mean square of what the touched site would launch in the next $2a$ is at most a constant times the mean square of avalanches.

This is the reduction of the brief, made exact. It is the statement $\mathfrak b\le Cm^{-(2-\zeta)}$ of part 2, 4.2, in other words.

### 3.2 The part with a large toucher is controlled

**Proposition 3.2.** Assume (S). For $\eta\in(0,1]$ let $\pi^-_{\ge\eta}$ be the $S^2$-weighted frequency of avalanches $A$ whose seed was touched in $[w_s-2a,w_s)$ by an avalanche of size at least $\eta S_A$. Then $\pi^-_{\ge\eta}\le\mathfrak p/\eta$.

*Proof.* $S_A^2\le S_AS_{A'}/\eta$ for such a pair, and the sum of $S_AS_{A'}$ over ordered pairs less than $2a$ apart is $\int_0^{2a}\mathcal P$. $\square$

For a system larger than one correlated volume use the local pair density as in Proposition 3.3 of part 2, with an extent cutoff for both avalanches.

So what the pair identity does not reach is $\pi^-_{<\eta}$: a seed touched only by avalanches smaller than $\eta S_A$. This is the precise sense of "anomalously large aftershock".

### 3.3 Where this route stops

- **(M) is not proved.** The resampling of $\theta_e$ gives the factor $\bar h$ and nothing about $K$. What is needed is the law of $K_e$ conditioned on the touch, the same conditioning that stopped the two earlier notes.
- **Scaling (argued).** Touches by avalanches of extent $\ell'$ have rate about $m^2p_0\ell'^{\,2-\zeta}$ per site, dominated by $\ell'\sim L_m$. If the density at zero margin of single threads (Section 5.4) at the stage where an avalanche of final extent $L$ has extent $\ell'$ is $\beta(\ell',L)$, then $\pi^-\approx2\delta\sum_{\ell'}\beta(\ell',L_m)$, the sum over scales. Scaling with a force scale $\ell'^{-1/\nu}$ at stage $\ell'$ gives $\beta\sim\ell'^{\,2-\zeta}$, a geometric sum dominated by $\ell'\sim L$, where Proposition 3.2 applies. So the first half of (B) would follow from $\beta(\ell',L)\le C L^{2-\zeta}(\ell'/L)^{\epsilon}$ for some $\epsilon>0$ and $\ell'\le\eta L$, which is weaker than scaling. I cannot prove it.
- **The reduction covers $\pi^-$ only.** $\tilde\pi^{\rm II}_{\rm cut}$ contains foreign events (2.4), which are not of the form "a site launches right after being touched". In the tree model of Section 7.3, $K_e$ is independent of the history of its site, (M) holds with $\mathfrak M$ of order one, and (B) fails. So the sentence of the brief, "(B) follows from: the mean of $K_e^2$ right after $e$'s neighbourhood has been swept is at most a constant times its mean at a typical moment", is **false as stated**; true for the first half.

## 4. Route 2: the profile field

### 4.1 The pinned system and its symmetry

Fix a site $t$ and hold it at height $p$. The other sites keep their landscapes. More generally let $b=(b_i)_{i\ne t}$ be any vector and
$$f_i(u;b)=b_i-(H'u)_i,\qquad(H'u)_i=(m^2+c\,\mathbb 1_{i\sim t})u_i+c\!\!\sum_{j\sim i,\,j\ne t}\!\!(u_i-u_j).$$
The pinned system at $(w,p)$ is $b=m^2w\mathbf 1+cp\,\mathbf 1_\partial$, with $\mathbf 1_\partial$ the indicator of the neighbours of $t$. ${\rm Out}(b)$ is the least blocked configuration, $U=\sum_{i\ne t}{\rm Out}_i$, $\Psi=c\,\mathbf 1_\partial\!\cdot{\rm Out}-zcp+m^2(w-p)$ (the profile of the seed note). $G'=H'^{-1}$ has non-negative entries; $g=G'\mathbf 1$; $\gamma=c\,\mathbf 1_\partial\!\cdot g$.

**Assumption (St).** For each site the wells (positions and thresholds) form a point process whose law is invariant under shifts of the positions, independent between sites.

**Proposition 4.1.** Assume (St) and that ${\rm Out}$ exists with finite mean.

1. For every vector $\phi$: ${\rm Out}(b+H'\phi;\,\text{landscape shifted by }\phi)={\rm Out}(b)+\phi$.
2. The law of the force field $f(b)=b-H'{\rm Out}(b)$ does not depend on $b$, and the joint law of $f(b),f(b')$ depends on $b'-b$ only. So the forces are stationary in $w$ and in $p$ separately.
3. $\mathbb E\,{\rm Out}(b)=G'(b-\bar f)$ with $\bar f=\mathbb E f$ constant. Hence, exactly and for all $W,P$,
$$\mathbb E[U(w+W,p+P)-U(w,p)]=(N-1-\gamma)W+\gamma P,\qquad\mathbb E\,\Psi(w,p)=m^2(1+\gamma)(w-p)+{\rm const}.$$

*Proof.* 1. Shift the wells of site $i$ by $\phi_i$ and the configuration by $\phi$; the forces are unchanged if $b$ becomes $b+H'\phi$; thresholds travel with their wells. Blocked sets correspond, so least elements do. 2. From 1, (St), and $H'$ invertible. 3. $H'\mathbf 1=m^2\mathbf 1+c\mathbf 1_\partial$, so $m^2g+cG'\mathbf 1_\partial=\mathbf 1$. Summing over all sites gives $m^2\,\mathbf 1\!\cdot g=N-1-\gamma$; summing over the neighbours of $t$ gives $c^2\,\mathbf 1_\partial\!\cdot G'\mathbf 1_\partial=zc-m^2\gamma$. Insert in $U=\mathbf 1\!\cdot{\rm Out}$ and in $\Psi$. $\square$

- "Joint shift of $w$ and $p$ is a shift of the landscape" and "moving $p$ alone is a local well shift on the neighbours" are the cases $\phi=s\mathbf 1$ and $H'\phi=c\,dp\,\mathbf 1_\partial$. The symmetry is larger: every direction of $b$.
- $\gamma$ is the mean total advance of the others per unit advance of $t$. For the infinite line, $\gamma=2c(1-q)/m^2$ with $q+1/q=2+m^2/c$, $q<1$; for small $m$, $\gamma\simeq2\sqrt c/m$, twice the correlation length.
- **The site sees an effective well of stiffness $m^2(1+\gamma)$**, about $2m\sqrt c$ on the line, plus a stationary random force: $\Psi=m^2(1+\gamma)(w-p)+{\rm const}-\xi$ with $\xi=c\,(G'\mathbf 1_\partial)\!\cdot f$ stationary in $w$ and in $p$.

### 4.2 The mixed pair identity

Let $X=g\cdot f$, so that $U=\mathbf 1\!\cdot G'b-X$, and $C_{XX}(W,P)={\rm Cov}(X(w,p),X(w+W,p+P))$, $C_{\xi X}(W,P)={\rm Cov}(\xi(w,p),X(w+W,p+P))$. In the pinned system $U$ moves by jumps only, in both directions.

**Proposition 4.2 (derived).** For $(W,P)\ne(0,0)$, the density of pairs made of a jump of $U$ in the $w$-direction at $(w,p)$ and a jump of $U$ in the $p$-direction at $(w+W,p+P)$, weighted by the product of the two jumps, is
$$\mathcal P^{wp}(W,P)=(N-1-\gamma)\,\gamma-\partial_W\partial_PC_{XX}(W,P).$$
If the first jump is weighted by the jump of $\Psi$ instead (the kick $c\sum_{j\sim t}A'_j$ received by $t$), the density is $\ m^2\gamma^2-\partial_W\partial_PC_{\xi X}(W,P)$.

*Derivation.* For increments $d_w$, $d_p$ over disjoint small stretches, $\mathbb E[d_wU\,d_pU]=\mathbb E[d_wU]\mathbb E[d_pU]+{\rm Cov}(d_wX,d_pX)$, and the covariance of increments of a stationary field is minus the mixed second derivative. For $\Psi$ the smooth part $m^2dW$ is subtracted first; the mean rate of its jumps is $m^2\gamma$. I assume the covariances are twice differentiable away from the origin. $\square$

This is the analogue of $\mathcal P=N^2-N\Delta''/m^4$ for a system with one pinned site. The mixed derivative at $(0^+,P)$ is the analogue of $\Delta''(0^+)$.

### 4.3 What it reaches, and why (B) is not a cumulant

Put $W=0^+$ and integrate over $0<P<s$. Per unit $w$,
$$\mathbb E\sum_{\text{touches of }t\text{ at fixed }p}\Delta\Psi\ \big[U(w^+,p+s)-U(w^+,p)\big]=m^2\gamma^2s-\int_0^s\partial_W\partial_PC_{\xi X}(0^+,P)\,dP .$$
So a finite mixed derivative at $0^+$ is the statement that the mean response of the others to advancing $t$ by a **fixed** stretch $s$ right after a kick, **weighted by the kick**, is finite; and a positive one says it is below its uncorrelated value. **Derived.**

(B) asks for something else in three respects. **Argued.**

1. **A level.** A touch counts only if it leaves the force below the threshold; its weight in the trigger formula is $\varphi(\Psi^++\eta)$, a function of the value of $\Psi$ after the jump, not of the jump. At fixed $p$ the field $\Psi(\cdot,p)$ is not stationary in $w$; the level matters.
2. **A stopping rule.** $K_e$ is the response over the stretch that $t$ actually travels, and $t$ stops at the first well that holds. Averaged over the landscape of $t$, the chance of passing wells at $a_{k+1},\dots,a_j$ is $\prod_i\Phi(\Psi_w(a_i))$. This is a product over the stretch, of unbounded order in the field.
3. **A square.** $K_e^2$ contains pairs of jumps in $p$, so even for a fixed stretch a third mixed cumulant with three separated points is needed.

Part 2 argued that (B) is not a cumulant because it is localised at the trigger. In the pinned system that localisation is built in: the response in $p$ *is* the avalanche launched at $t$. The obstruction is not localisation. It is 1 to 3.

### 4.4 The weight of a touch

The brief warns that replacing "touched" by the local displacement of $A'$ loses a factor $L^\zeta$.

**Proposition 4.3.** Let the true copy have $t$ in the same well before and after an avalanche $A'$ that topples neighbours of $t$. Then $c\,\ell_{\min}\le c\sum_{j\sim t}A'_j<\theta_e-f_t^-$, with $f^-_t$ the force before. If thresholds are at most $\theta_{\max}$ and forces in a well at least $\theta_{\rm low}$ (the setting of the seed note), the kick is at most $\Theta'=\theta_{\max}-\theta_{\rm low}$.

*Proof.* The force after is the force before plus the kick, and is below the threshold. $\square$

- So **for kicks that do not topple the site, the indicator of a touch and the local displacement differ by at most the factor $\Theta'/c\ell_{\min}$. Nothing of order $L^\zeta$ is lost.** The loss occurs only in the frozen copy, where the site is held while its neighbours run ahead, and those touches carry the weight $\varphi(\Psi^+)$, which vanishes above $\theta_{\max}$.
- But the weight "local displacement of the neighbours, on the event that the site itself did not move" is not a cumulant of displacements either: it contains an indicator of no motion.
- For **entries** (the avalanche moved $t$ itself into its present well) the indicator is not comparable to the displacement $A'_t$, which is of order $L^\zeta$ for a large avalanche. The natural weight is the length of the last jump of $t$. I found no identity for it. **Open.**
- A formulation that loses nothing is the generating function of the local size at $\lambda\to-\infty$, which gives the probability that an avalanche touches a site. It is a functional of the whole law of the increments, not a cumulant.

**Where this route stops.** The pinned system gives exact first moments and a pair identity with the right localisation and the wrong weight, order and stretch. I see no finite cumulant whose finiteness at $0^+$ implies (B) or (M).

## 5. Route 3: commutation, synergy, lost thresholds

### 5.1 A lattice lemma

**Lemma 5.1.** Let $\mathcal B\supset\mathcal B_1,\mathcal B_2$ be sets of configurations, each closed under the site-wise minimum and each with a least element, and $\mathcal B_{12}=\mathcal B_1\cap\mathcal B_2$. Let $u_0,u_1,u_2,u_{12}$ be the least elements. Then, site by site, ${\rm Syn}:=u_{12}-u_1\vee u_2\ge0$, ${\rm Red}:=u_1\wedge u_2-u_0\ge0$, and
$$u_{12}-u_1-u_2+u_0={\rm Syn}-{\rm Red}.$$

*Proof.* $u_{12}\in\mathcal B_1$ gives $u_{12}\ge u_1$; the same for 2. $u_1,u_2\in\mathcal B$ gives the second. $a\vee b+a\wedge b=a+b$. $\square$

Two uses.

- **Twins.** $\mathcal B$: blocked in the frozen landscape at $w'$. $\mathcal B_1$: blocked in the kicked landscape at $w'$. $\mathcal B_2$: blocked in the frozen landscape at $w$. Then $\mathcal B_{12}$ is blocked in the kicked landscape at $w$, and ${\rm Syn}=R_{\rm cut}$, ${\rm Red}=R_{\rm pre}$ (Lemma 1.1).
- **Two kicks.** Below.

### 5.2 The commutation identity

Let $u$ be the state at $w$ and $e_1,e_2$ two occupied thresholds at different sites. $R_\Sigma$ is the state of the landscape in which the thresholds of $\Sigma$ are removed ($-\infty$); $K_\Sigma=|R_\Sigma-u|$; $K_{2|1}=|R_{12}-R_1|$ is what $e_2$ launches after the avalanche of $e_1$.

**Proposition 5.2.** $R_{12}$ is the state reached from $R_1$ by removing $e_2$, and from $R_2$ by removing $e_1$. Hence
$$K_{2|1}+K_1=K_{1|2}+K_2=K_{12},\qquad K_{2|1}-K_2=K_{1|2}-K_1=|{\rm Syn}|-|{\rm Red}| .$$
With $e_1$ the trigger of a true avalanche $A'$ and $e_2=e$: $\ K_e(\text{after }A')+S_{A'}=K_e(\text{before }A')+S_{A'}(\text{after }e)$.

*Proof.* A configuration blocked with both thresholds removed occupies neither, so it is blocked with one removed; hence $R_{12}\ge R_1$ and it is the least blocked configuration above $R_1$ with $e_2$ removed. Then Lemma 5.1 with $\mathcal B_i$ the configurations blocked with $e_i$ removed. $\square$

This is the unit-kick decomposition of `hard_questions.md` 5.3 for the automaton. Hunt (test T3): 17 362 trials, no violation.

### 5.3 The mean square after a kick, rewritten

Take a touch of $t$ by a true avalanche $A'$ with trigger $e'$ that does not topple $t$, and let $e$ be the threshold $t$ occupies. All four states are computed just before $A'$. By Proposition 5.2, $K_e(\text{after})=K_e(\text{before})+|{\rm Syn}(e,e')|-|{\rm Red}(e,e')|\le K_e(\text{before})+|{\rm Syn}(e,e')|$. Sum the squares over such touches with the trigger formula for $e'$. With $K_{e\|e'}$ the avalanche of $e$ when $e'$ sits exactly at threshold, and $\mathcal T_{e'}$ the set of sites that the avalanche of $e'$ kicks without toppling:

**Proposition 5.3.** Assume (S), (I). Per unit $w$,
$$\mathbb E\!\!\sum_{\text{kicks of }t}\!\!K_e(\text{after})^2\ \le\ 2\,\mathfrak K+2\,\mathfrak I,\qquad\mathfrak K=m^2\sum_{e'}\mathbb E\big[\varphi(F_{e'})\,\mathbb 1\{t\in\mathcal T_{e'}\}\,K_{e\|e'}^2\big],\quad\mathfrak I=m^2\sum_{e'}\mathbb E\big[\varphi(F_{e'})\,\mathbb 1\{t\in\mathcal T_{e'}\}\,|{\rm Syn}(e,e')|^2\big].$$

Both terms are expectations at a typical moment with one bounded hazard, as the brief asked.

- **$\mathfrak K$, clustering.** It is the mean of $K_t^2$ times the number, in the sense of a density, of thresholds at threshold whose avalanche reaches $t$. Its uncorrelated value is $\nu\,\mathbb E K_t^2$. It exceeds that when a site that would launch a large avalanche is surrounded by other launchers that reach it. This is $\mathfrak T_{\rm reach}$ of part 2, 2.4, without the hazard of $e$: the equal-time two-seed function.
- **$\mathfrak I$, interaction.** How much more the two seeds launch together than the union of what each launches.
- For entries the identity gives nothing: before $A'$ the site does not occupy the threshold, the "before" avalanche is empty and the whole of $K$ is interaction.

**Where this route stops.** Neither term is bounded. Theorem E′ of the seed note bounds the $S$-weighted number of near-threshold companions at a fixed place; here the weight is $K^2$ and the companions are those whose avalanche reaches $t$, whose unweighted number is already $\nu/m^2\sim L_m^{2-\zeta}$. The identity turns the "before" half of (B) into the "after" half. That is Theorem 2.4 again, term by term.

### 5.4 Lost thresholds

Let $A$ be the avalanche triggered by $e_0$ at $w_s$, $x>0$, $w'=w_s-x/m^2$, $n^*$ and $n^{**}$ the states before and after $A$, $n^{{\rm ki}_0}$ the copy with $e_0$ removed. A threshold $e=(i,k)$ toppled in $A$ is **lost** (for the stretch $x$) if it is not toppled in $n^{{\rm ki}_0}(w')$. For $e\ne e_0$ let $n^{(e)}(w)$ be the state with $e_0$ removed and $e$ frozen, and

- $F_e$: the force on $e$ in $n^{(e)}(w_s)$; $y_e=F_e-\theta_e\ge0$, the **margin**;
- $K^{(e)}=|u(n^{**})-u(n^{(e)}(w_s))|$: what **hangs** on $e$, the part of $A$ that does not happen if $e$ holds;
- $F'_e$: the force on $e$ in $n^{(e)}(w')$, or $-\infty$ if its site is not in well $k$ there; $G_e=F_e-F'_e\ge x$, the **gain** over the window.

**Lemma 5.4.**

1. $R_{\rm cut}=\sum_{e\text{ lost}}\ell_e$, the sum of the jump lengths of the lost thresholds.
2. $e\ne e_0$ is lost if and only if $F'_e<\theta_e$, that is $y_e<G_e$.
3. If $e$ is lost, $R_{\rm cut}\ge K^{(e)}$.

*Proof.* 1. $\min(A_i,C_i)=u_i(n^{**})-\max(u^*_i,u_i(n^{{\rm ki}_0}(w')))$, which is the total length of the wells of site $i$ crossed in $A$ and not crossed early. 2. If $F'_e<\theta_e$, $n^{(e)}(w')$ is blocked with the true $\theta_e$, so $n^{{\rm ki}_0}(w')\le n^{(e)}(w')$ and $e$ is not toppled. If $e$ is not toppled in $n^{{\rm ki}_0}(w')$, that state is blocked with $e$ frozen, so it equals $n^{(e)}(w')$, in which $e$ is either not reached or holds. 3. Then $n^{{\rm ki}_0}(w')=n^{(e)}(w')\le n^{(e)}(w_s)$, so $C_j\ge K^{(e)}_j$; and $n^{(e)}(w_s)\ge n^*$, so $A_j\ge K^{(e)}_j$. $\square$

**Lemma 5.5 (root cause).** Let the seed be calm ($\mathcal C^-$ for the stretch $x$) and let the set $\mathcal L$ of lost thresholds be non-empty. Hold all of $\mathcal L$, with $e_0$ removed, and let $n^{(\mathcal L)}$ be the state at $w_s$. Then some $e=(i,k)\in\mathcal L$ is occupied in $n^{(\mathcal L)}$ with force $f\ge\theta_e$, and for every such $e$ at least one of the following holds:

- **(F)** the true copy toppled $i$ or a neighbour of $i$ while the well was in $[w',w_s)$;
- **(W)** $f-\theta_e<x$.

*Proof.* If no lost threshold were occupied and over threshold, $n^{(\mathcal L)}$ would be blocked with only $e_0$ removed, hence at or above $n^{**}$, in which the lost thresholds are toppled. Take such an $e$ and suppose (F) fails. Every threshold toppled between $n^*$ and $n^{(\mathcal L)}$ is in $A$ and not lost, so it is toppled early. The neighbours of $i$ did not move in the window, so early they are at least as far as in $n^{(\mathcal L)}$, and $i$ is in well $k$ early (it is lost, and the wells before $k$ are crossed early). So the early force on $e$ is at least $f-x$, and it is below $\theta_e$. $\square$

Hunt (tests T4, T6): Lemma 5.4, item 3 with the criterion of item 2, on 18 729 lost thresholds; items 1 and 2 together, as the equality $R_{\rm cut}=\sum_{e:\,F'_e<\theta_e}\ell_e$, on 17 362 avalanches; Lemma 5.5 on 3 351 cut avalanches (every occupied lost threshold that is over threshold was checked); 229 of them had foreign root causes only. No violation.

- To first order in $x$ (one root cause $e$, and no second toppling within $x$ of holding once $e$ holds), (W) is $y_e<x$ and $R_{\rm cut}=K^{(e)}$. So to first order in $\delta$ the cut is carried by **threads**: topplings on which a part $K^{(e)}$ of the avalanche hangs, which are either made with margin below $2\delta$ or fed by a foreign avalanche in the window.
- Theorem 6.1 of part 1 identifies the density at zero age of touched seeds, weight $S^2$, with the density at zero margin of threads, weight $(K^{(e)})^2$: both are $\rho\langle S^2\rangle\,\mathfrak b$ with $\mathfrak b=(\rho\langle S^2\rangle)^{-1}\sum_e\mathbb E\sum_r\varphi(F_r^+)K_e(w_r)^2$. So **at first order in $\delta$ the weak-link part of $\tilde\pi_{{\rm cut},2}$ equals $\pi^-$**: both are $2\delta\,\mathfrak b$. **Derived.**
- The foreign part is a second number, $\mathfrak b_F$, defined in Section 10.

## 6. Route 4: monotonicity and relaxation

### 6.1 What is exact: relaxation in the first moment

Let $\mathfrak L(w)=\sum_th(f_t(w))K_t(w)$, the **launch power**: $m^2\mathfrak L\,dw$ is the mean motion launched in $dw$ given the past, because given the past the thresholds of the occupied wells are independent with their law conditioned to exceed the force.

**Proposition 6.1.** Assume (S), (I) and the pair identity with a limit at $0^+$. Then $m^2\,\mathbb E\,\mathfrak L=N$ and
$$\frac{\langle S_{A'}\,\mathfrak L(w_{A'}^+)\rangle}{\langle S\rangle}=\mathbb E\,\mathfrak L\ \Big(1-\frac{\Delta''(0^+)}{Nm^4}\Big).$$
The local form: with $K_{t,j}$ the displacement of site $j$ in the avalanche of $t$, $\ m^2\,\mathbb E\sum_{A'\text{ per unit }w}A'_i\sum_th(f^+_t)K^+_{t,j}=1-C''_{ij}(0^+)/m^4$ (Proposition 3.1 of part 2).

*Proof.* $\mathcal P(0^+)$ is the rate of avalanches, times the mean of $S_{A'}$ times the conditional rate of motion right after, which is $m^2\mathfrak L$. Divide $N^2-N\Delta''(0^+)/m^4$ by $m^2\rho\langle S\rangle=m^2N$. $\square$

So, weighted by its own size, an avalanche leaves the system with a launch power below typical when $\Delta''(0^+)>0$. This is the only relaxation statement the identities give. It is global or site-resolved in displacement, of first power in the later avalanche, and weighted by the earlier one.

### 6.2 The inspection form of the first half of (B)

With $\mathbb E^0$ the mean over touches of $t$ and the notation of 3.1,
$$\pi^-=\frac{\mathbb E^0\int_0^{\min(2a,T)}\hat h(s)K(s)^2ds}{\mathbb E^0\int_0^{T}\hat h(s)K(s)^2ds}.$$
If $\hat hK^2$ varied little over a stretch, this would be $2a\,\mathbb E^0[\hat hK^2]/\mathbb E^0[\hat hK^2\,T]$. So **the first half of (B) fails exactly when stretches that start with a large launch intensity are short**: when a site that would launch a large avalanche is touched again much sooner than a typical site. Fresh wells do not prevent this. What prevents it is that few other sites can launch something that reaches $t$, which is (P) again.

### 6.3 Why no order argument

After $A'$ every site of $A'$ sits in a fresh well, and given the past its threshold has the law $\varphi$ conditioned to exceed the landing force. This gives $\hat h\le\bar h$ and is already used. An order argument for $K$ would need $K_t$ to be monotone in the configuration. It is not: $K_t(u)=|R(u+\text{kick})-u|$, and advancing other sites raises both terms. The trigger formula read backwards maps the state after $A'$ to a state in the middle of an avalanche (a thread at zero margin), not to a stationary state. **Argued.**

## 7. Route 5: solvable cases

### 7.1 One particle

(B) holds: $\pi^-\le2c_\varphi\delta$ and $\tilde\pi_{\rm cut}\le3c_\varphi\delta-\tfrac32\pi^-$ at every $m$ (Section 1.6). Proved in part 2.

### 7.2 A Brownian-force automaton: the first half of (B) is exact

**Model.** Any graph with $z$ neighbours per site, unit jumps, forces as in part 1. The thresholds of each site are a random walk in the well index: $\theta_{i,k+1}=\theta_{i,k}+E_{i,k+1}-1/\alpha$ with the $E$ independent exponentials of rate $\alpha$. Assume $1/\alpha\ge zc+m^2$. Let $x_i=\theta_{i,n_i}-f_i>0$ be the distance to threshold. A toppling of $i$ changes $x_i$ by $E-B$, $B=1/\alpha-zc-m^2\ge0$, with a fresh $E$, and lowers $x_j$ by $c$ for the neighbours. Start at some $w_0$ with the $x_i$ independent exponentials of rate $\alpha$.

Thresholds are not independent, so (I) fails; the model is outside the class of parts 1 and 2. It is the discrete form of the Brownian force model.

**Theorem 7.1.** At every $w\ge w_0$, given the trajectory up to $w$, the $x_i(w)$ are independent exponentials of rate $\alpha$ and the increments of the wells ahead are fresh. Hence the avalanches form a Poisson process in $w$ of rate $N\alpha m^2$ with independent, identically distributed marks (seed uniform; shape that of the avalanche launched from a fresh exponential state), and $p_0=\alpha$, $\langle S\rangle=1/\alpha m^2$.

*Proof.* Explore the dynamics. *Drive.* All $x_i$ fall at rate $m^2$. For independent exponentials, given that the least is $x_i=m^2s$, the others less $m^2s$ are independent exponentials. *Avalanche.* Keep two classes of sites: stable ones, whose $x$ is, given everything revealed, exponential and independent; and unstable ones with a revealed overshoot $y\ge0$. Topple an unstable site with overshoot $y$: draw $E$; the new distance is $E-(y+B)$ with $y+B\ge0$. Reveal whether $E>y+B$. If so the site is stable and, by lack of memory, its distance is exponential. If not, reveal $E$; the site is unstable with overshoot $y+B-E$. A stable neighbour receives $c$: reveal whether $x>c$; if so $x-c$ is exponential; if not reveal $x$, and the neighbour is unstable with overshoot $c-x$. An unstable neighbour's overshoot grows by $c$. When no site is unstable all are stable, and their conditional law does not depend on what was revealed. The trajectory is a function of what was revealed. $\square$

The condition $B\ge0$ is where the proof would fail otherwise: for $B<0$ the landing distance is a shifted exponential.

**Corollary 7.2.** In this model, for every $\delta$, $m$, $N$ and every weight that is a function of the avalanche alone,
$$\pi^-=1-e^{-2a\nu}\le2a\nu,$$
with $\nu$ the rate of avalanches that topple a given site or one of its neighbours. So (M) holds with equality in the sense that the avalanche launched after a touch has exactly the law of avalanches.

*Proof.* The avalanche at $w_s$ and its seed are independent of the Poisson process of earlier avalanches. $\square$

**The transfer holds with density ratio one.** Changing $E_{t,k}$ by $+\eta$ and $E_{t,k+1}$ by $-\eta$ moves $\theta_{(t,k)}$ alone, and the joint density of the two exponentials is unchanged while both stay positive. So given all other thresholds, $\theta_{(t,k)}$ is uniform on $(\theta_{t,k-1}-1/\alpha,\ \theta_{t,k+1}+1/\alpha)$. On a calm stretch both $F_e(w')$ and $F_e(w)$ lie in that interval: the force at entry is at least $\theta_{t,k-1}-\sigma_0\ge\theta_{t,k-1}-1/\alpha$. So Lemma 2.2 holds with $\varpi=1$ and Theorem 1.3 with $\varsigma=0$.

**Not decided here:** $\tilde\pi_{\rm cut}$ in this model. The avalanche and the motion of the frozen copy after it are functions of the same exponential state, and they are correlated.

### 7.3 The sparse random graph: (B) fails

**Model RN$(K,\kappa)$** of part 2, 5.2: unit jumps; each threshold has $K\ge2$ target sites drawn at random; a toppling lowers the site's own force by $\sigma_0=c+m^2$, $c=K\kappa$, and raises the force on each target by $\kappa>2\delta$.

**Assumption (T), the tree limit** $N\to\infty$: (T1) a site receives kicks as a Poisson process of rate $K$ per unit $w$, independent of its own landscape; (T2) the sites kicked in one avalanche are distinct and in independent stationary states, and avalanches within a fixed window share no toppled site. Everything below is **derived** under (T).

- $x$ is the distance to threshold, $\rho_x$ its stationary density, $q=P(x<\kappa)\simeq1/K$. An avalanche is a tree; $\varepsilon$ is one minus the mean number of topplings caused by one toppling, of order $p_0m^2$, and $p_0$ is of order $1/c$.
- A site needs about $K$ kicks between two topplings. The last one is decisive. The one before it fell less than $2a$ earlier with probability about $2aK$.
- $K_e$ does not depend on the history of its site, up to the number of wells the site itself crosses. So (M) holds, and $\pi^\pm\simeq2aK$ times a constant. This part of part 2 is right.

For a node $v$ of the tree other than the root, toppled by one kick with overshoot $y\in(0,\kappa)$:

- **weak** ($y<2\delta$): probability $p_W\simeq2\delta\rho_x(\kappa)/q\simeq2\delta/\kappa$;
- **fed** (in $[w_s-2a,w_s)$ another avalanche kicked the site in its present well, or brought it into that well): probability $p_\wedge\simeq2aK\,c_2$, with $c_2=[P(\kappa<x<2\kappa)+\ell_\kappa/K]/q$ and $\ell_\kappa$ the rate at which a site lands within $\kappa$ of its new threshold.

In both cases the threshold is lost (Lemma 5.4: the gain is $2\delta$, or at least $2\delta+\kappa$, and the margin is below $\kappa$), and by (T2) what hangs on it is its whole subtree. With $d(u)$ the depth of node $u$ and $P=\sum_{u\in A}d(u)$, to first order in the two probabilities $\mathbb E[R_{\rm cut}|A]=(p_W+p_\wedge)P$. For a branching process with mean offspring $1-\varepsilon$ and offspring variance $\sigma^2$, the recursion over the children of the root gives $\mathbb E[S^2]\simeq\sigma^2/\varepsilon^3$ and $\mathbb E[SP]\simeq2\sigma^2/\varepsilon^4$. So
$$\tilde\pi_{\rm cut}\ \simeq\ \frac2\varepsilon\,(p_W+p_\wedge)\ \simeq\ \frac4\varepsilon\,\frac\delta\kappa\,\Big[1+c_2\,\frac{c}{m^2}\Big],\qquad\text{saturating at a number of order one.}$$

- The first term is the one in part 2: of order $aK$.
- **The second is larger by $c_2c/m^2$.** It is of order $aK\,c/m^2$, that is $aK/\varepsilon$.
- The same count for pre-emption: a node of $A$ is within one kick of threshold, so with the seed held any foreign kick in the next $2a$ topples it and takes its subtree. $\hat\pi_{\rm pre}\simeq\frac2\varepsilon(p_{\rm self}+p_\vee)$ with $p_{\rm self}\simeq2\delta\rho_x(0)/q$ (the node fires by itself) and $p_\vee\simeq2aK$, again of order $aK/\varepsilon$, as Theorem 2.4 requires.
- **Check against the twin law.** Proposition 2.3 of part 2 requires $\mathbb E S=\mathbb ES^-$ up to terms of relative order $\delta$ and $aK$, which are smaller than the terms kept here by the depth. So it requires $p_W+p_\wedge=p_{\rm self}+p_\vee$. Multiplied by $q/2a$ this reads $m^2[\rho_x(\kappa)-\rho_x(0)]+K[P(\kappa<x<2\kappa)-P(x<\kappa)]+\ell_\kappa=0$, which is the stationarity of $P(x<\kappa)$ under drive, kicks and landings. So the bookkeeping is consistent, and $c_2=1-m^2[\rho_x(\kappa)-\rho_x(0)]/Kq=1+O(m^2/c)$.

**Consequences.**

1. **(B) fails in this model.** The scaling variable of the avalanche cutoff is $aK$: a uniform force step $\delta$ removes a share $2\delta/\kappa$ of the nodes, which matters when it reaches $\varepsilon$, that is at $aK\sim1$. At fixed $aK$, $\tilde\pi_{\rm cut}$ and $\hat\pi_{\rm pre}$ tend to a number of order one as $m\to0$.
2. **Item 18 of part 2 is wrong.** "Linear law up to $O(aK)$", $D_{22'}\ge(1-CaK)^2\chi\delta/m^2$, should read $(1-C\,aK\,c/m^2)^2$: Corollary 2.5 says something only for $\delta\ll m^4/Kc$. The sentence "every toppling other than a trigger is caused by one kick" is the error: it is caused by the last of several, and the one before may fall in the window.
3. The premise of the brief's reduction, (M), holds here and (B) fails (Section 3.3).
4. In the jittered copy a site topples at the arrival of the last kick it needs. Arrival times move by at most $a$. So the toppling time of a fed node is the **later** of its parent's time and the foreign kick's time, and the toppling time of a node that receives a foreign kick shortly after is the **earlier** of the two. The firing time of a bulk is the seed's time passed through a chain of such maxima and minima.

This is not soft feedback: every kick is large against $\delta$. It is not redundant launchers either. It is a third mechanism: **independent foreign events on the nodes in series**. It needs sites whose kickers are unrelated to each other, which a tree-like graph with at least two kickers per site provides. The same derivation applies to a fixed graph of bounded degree without short cycles in which every site has $K\ge2$ parents and $K$ children; there the kicks from the other parents of a node are exactly independent of everything downstream.

### 7.4 A series toy: needed and pre-empting kicks together do not narrow the timing

**Toy.** Time is measured from $w_s$ in units of $a$; jitter is $\pm1$. The seed fires at $T_0=-g_e$. The firing time then passes through $k$ barriers in random order. A *needed* barrier (a fed node; foreign kick at unjittered time $-s$, $s$ uniform on $(0,2)$, own jitter $g$) acts by $T\leftarrow\max(T,-s-g)$. A *pre-empting* barrier (foreign kick at $+s$) acts by $T\leftarrow\min(T,s-g)$. The two kinds are equally likely. A barrier can act only if its value falls in $(-1,1)$; that value is uniform, and it is the same in two histories whenever the barrier acts in both.

**Proposition 7.3 (exact for the toy).** As $k\to\infty$, $T$ is uniform on $(-1,1)$, $P(T\le t,T'\le t)=(t+1)(t+2)/6$ for two independent histories, and
$$\mathbb E|T-T'|=\tfrac49\,a,$$
against $a$ for the seed alone. With needed barriers only, $\mathbb E|T-T'|\simeq2.6\,a/k$.

*Proof.* Let $F(t)=P(T\le t)$ and $\phi(t)=P(T\le t,T'\le t)$. A maximum with a uniform $u$ multiplies $F$ by $(t+1)/2$; a minimum multiplies $1-F$ by $(1-t)/2$; each acts with probability $\frac12$ in each history. The stationary equation for $F$ is solved by $(1+t)/2$. For $\phi$, a maximum multiplies $\phi$ by $\frac14+\frac34\frac{t+1}2$ and a minimum multiplies $1-2F+\phi$ by $\frac14+\frac34\frac{1-t}2$; the stationary equation is linear, $\frac38\phi=(t+1)(t+2)/16$. Then $\mathbb E|T-T'|=\int[2F-2\phi]dt=\frac13\int_{-1}^1(1-t^2)dt$. $\square$

`toy_series.py` iterates the same recursion on a grid: $0.875,\ 0.638,\ 0.509,\ 0.451,\ 0.4444$ for $k=1,4,8,16,64$; for needed barriers alone $0.875,\ 0.509,\ 0.295,\ 0.157,\ 0.041$.

**Reading (argued).** Theorem 2.4 says that cuts and pre-emptions balance on average. When they do, the bulk is not timed by the seed, but it is timed by one of the last few foreign avalanches on the path, each with its own jitter of size $a$. Two histories still differ by a fixed fraction of $a$. Then:

- **(B) is sufficient for the lower bound, and probably not necessary.** In RN$(K,\kappa)$ at $m^4/Kc\ll\delta\ll m^2/K$ the pivotality route (Theorem 4.1 of part 1) gives nothing, and the toy suggests $D_{22'}\approx c\,\chi\delta/m^2$ with $c$ near $\frac49$ for $\pm1$ jitter. I have not derived this for the model: in the model the foreign times are themselves outputs of such chains, and the two kinds need not alternate at random.
- A proof that does not pass through "the trigger decides" would need a lower bound on the first-order weight $Q_1$ of part 1 that sums over the thresholds that time the bulk, whichever they are.
- For Arrhenius jitter the toy was not evaluated. The late side of that law is thin, so needed barriers alone narrow more slowly than for $\pm1$.

### 7.5 What this says about the line (argued)

On a lattice the kickers of a site are its neighbours, which the avalanche itself reaches. A foreign avalanche can feed a thread only from the far side, the side the avalanche reaches through the thread. Its edge must sit at the thread.

- On the line with $\zeta>1$, the rate at which a given site is the edge of some avalanche is dominated by small avalanches and is about $m^2p_0$ per unit $w$. So a thread is fed with probability about $2\delta p_0$, not $2a\nu\sim\lambda$.
- The number of threads with margin below one kick, on which a finite part of an avalanche of extent $L$ hangs, is at most about $\kappa L^{2-\zeta}$ if the first half of (B) holds.
- Their product is of order $\lambda$. So on the line both halves of (B′) are marginal by the same count, the number of threads; in the tree they differ because every node is kicked from outside at the full rate $K$.

This is an estimate. It assumes that threads are fed independently of being threads and that feeding by avalanches of intermediate size does not add a logarithm of $L$.

## 8. Task C1: the second moment of the envelope

### 8.1 An exact formula

Setting of the seed note, Section 3. In the $B$-free system the sites of $B$ have no landscape and sit where their force equals $\theta_{\max}$. Advance the wells of the sites of $B$ alone by $s$: $\mathbf w(s)=w\mathbf 1+s\mathbf 1_B$. The upper system is $s=\Delta:=\Theta'/m^2$, the lower one $s=0$, and $G_B=U(\Delta)-U(0)$ with $U$ the total displacement. Let $F(s)=\sum_if_i(s)$ be the total force and $C_B(s)={\rm Cov}(F(0),F(s))$.

**Proposition 8.1.** Assume (St) and that the least blocked configurations exist with finite second moment. Then $s\mapsto f(s)$ is stationary, $U(s)=Nw+s|B|-F(s)/m^2$, and
$$\mathbb E\,G_B^2=\Big(\frac{|B|\,\Theta'}{m^2}\Big)^2+\frac{2}{m^4}\Big[C_B(0)-C_B\Big(\frac{\Theta'}{m^2}\Big)\Big].$$

*Proof.* The local tilt symmetry (Proposition 2.3 of `step5_weak_form_attempt.md`; free sites have no landscape and shift with the rest): advancing the wells of $B$ by $s$ is shifting the landscape of site $i$ back by $s\,g^B_i$, with $(1+\frac c{m^2}\Lambda)g^B=\mathbf 1_B$, and moving the configuration forward by the same amount. The forces are unchanged, so $f(s)$ in a landscape is $f(0)$ in the shifted one, and the shifted landscape has the same law. Summing $f_i=m^2(w_i-u_i)-c(\Lambda u)_i$ over sites gives $F=m^2\sum_i(w_i-u_i)$. $\square$

In terms of jumps. The free sites move smoothly at total rate $r_0=m^2\,\mathbf 1\!\cdot H_{BB}^{-1}\mathbf 1$ per unit $s$ ($H_{BB}$ the block of $m^2+c\Lambda$ on $B$); the rest of the motion, rate $r_J=|B|-r_0$, is by avalanches triggered at neighbours of $B$, whose force rises at the rate $m^2c_j$, $c_j=c\sum_{b\in B,\,b\sim j}(H_{BB}^{-1}\mathbf 1)_b$. With $\mathcal P_B(s)$ the density of ordered pairs of these avalanches a distance $s$ apart, weighted by their sizes,
$$\mathbb E\,G_B^2-(\mathbb EG_B)^2=\Delta\,m^2\!\sum_{j\sim B}c_j\,\mathbb E^B\big[h(f_j)K_j^2\big]+2\int_0^\Delta(\Delta-s)\big[\mathcal P_B(s)-r_J^2\big]ds,\qquad\mathcal P_B(s)=r_J^2-\frac{C_B''(s)}{m^4},$$
with $\mathbb E^B$ the stationary state of the $B$-free system under local drive. **Derived** (trigger formula and pair identity for the local drive).

### 8.2 The bound, and what it needs

**Proposition 8.2 (derived).** Suppose

- **$(A_B)$** $C_B''\ge0$ on $(0,\Theta'/m^2]$: under local drive at $B$, successive avalanches are not positively correlated in the weight $S_1S_2$; or only $\int_0^\Delta(\Delta-s)[\mathcal P_B-r_J^2]ds\le C\Delta\,m^2\sum_jc_j\mathbb E^B[hK_j^2]$;
- **$(M_B)$** $\mathbb E^B[h(f_j)K_j^2]\le C_M\,p_0\langle S^2\rangle$ for the neighbours $j$ of $B$: an avalanche launched next to a free site is, in mean square, at most a constant times an avalanche of the true system.

Then $\ \mathbb EG_B^2\le\big[(|B|\Theta'p_0)^2+C\,\Theta'p_0\sum_{j\sim B}c_j\big]\langle S^2\rangle$, using $\langle S\rangle=1/p_0m^2$ and $\langle S\rangle^2\le\langle S^2\rangle$. For one site $c_j=c/\sigma_0$.

- $(A_B)$ is the pair statement asked for: the analogue, for a local drive of order one in force, of $\Delta''\ge0$.
- $(M_B)$ compares two different systems. It is of the same kind as (M).
- The Efron–Stein inequality in the thresholds does not replace them. Resampling a threshold changes $G_B$ with probability of order one, not of order $\delta$, and the bound it gives is larger than $\langle S^2\rangle$ by a factor of order $L_m^{2-\zeta}$. For the total displacement of the true system, and a threshold law with $\Phi(1-\Phi)\le C\varphi$ (the logistic law, for instance), the same inequality gives $\Delta(0)\le2C\chi/m^2$, which is true and weak. **Argued** as to the size of the loss.

**Not proved:** $\mathbb EG_B^2\le C\langle S^2\rangle$.

## 9. Task C2: break-up above $\delta^{-\nu}$

### 9.1 Two histories: once apart, they stay apart

Arrhenius jitter: $g=-\ln E$, $E$ a unit exponential. Write $D_{22'}(\delta;\varphi)$ for the two-history quantity with jitter $\delta g$ and threshold density $\varphi$.

**Proposition 9.1.** For every $c\in(0,1]$ there is a law $\mu_c$ such that, with $\tilde\varphi_{\delta,c}$ the density of $\theta-\delta r$, $r\sim\mu_c$ independent of $\theta$,
$$D_{22'}(\delta;\varphi)\ \ge\ D_{22'}(c\,\delta;\tilde\varphi_{\delta,c})\qquad\text{for every }\delta,m,N.$$
$\tilde\varphi_{\delta,c}$ obeys (R) with the same $c_\varphi$.

*Proof.* The law of $g$ is self-decomposable: its characteristic function is $\Gamma(1-is)$, with Lévy density $k(x)/x$ on $x>0$, $k(x)=1/(e^x-1)$ decreasing. So $g$ has the law of $c\,g'+r$ with $g'$ a copy of $g$ and $r$ independent. Jitter each threshold by $\delta g_e=c\delta g'_e+\delta r_e$. The variance over $(g',r)$ of $\bar u$ is at least the mean over $r$ of the variance over $g'$. Given $r$, the thresholds $\theta_e-\delta r_e$ are independent with density $\tilde\varphi_{\delta,c}$ and carry Arrhenius jitter of size $c\delta$. A convolution with a probability law keeps (R). $\square$

**Consequence (derived).** Suppose the lower bound holds at $\lambda_0$ for the family of densities $\tilde\varphi_{\delta,c}$: $D_{22'}(\delta_0;\tilde\varphi_{\delta,c})\ge c_0\,\chi_{\delta,c}\,\delta_0/m^2$ when $\delta_0m^{-(2-\zeta)}=\lambda_0$, with $\chi_{\delta,c}$ the cusp of that ensemble. Then for every $\delta\ge\delta_0$, with $c=\delta_0/\delta$, $\ D_{22'}(\delta;\varphi)\ge c_0\,\chi_{\delta,c}\,\lambda_0\,m^{-\zeta}$. In scaled form: above $\lambda_0$ the scaled two-history distance does not fall below its value at $\lambda_0$.

- This is the statement step 6 needs above $\delta^{-\nu}$ in the two-history language: a block of extent $\ell$ with $\delta\ell^{1/\nu}\ge\lambda_0$ has histories that differ by a fixed fraction of its own fluctuations. With the sandwich bound from above it brackets the separation length at $\delta^{-\nu}$.
- **No mixing statement is used.** The price is the lower bound at $\lambda_0$ uniformly over the family. For $\delta\ll1$ the family is close to $\varphi$.
- For bounded jitter the law is not self-decomposable and I have no such monotonicity.

### 9.2 One avalanche

Let $S^-(a)=K_e(w_s-a)$ for the trigger $e$ of an avalanche at $w_s$, and let the **entry age** be $w_s$ minus the well position at which the seed's site entered its present well.

**Lemma 9.2.** If the entry age is below $a$, the early launch at $w_s-a$ is void: $S^-(a)=0$ and $R_{\rm cut}=S$.

*Proof.* The site has not reached the well, so the kicked and frozen copies agree at $w_s-a$. Then $A^-=0$, $C=A+D\ge A$. $\square$

**Statement (BU).** For every $\epsilon>0$ there is $\Lambda_\epsilon$ such that $a\,m^\zeta\ge\Lambda_\epsilon$ implies $\langle\!\langle\mathbb 1\{S^-(a)\ge\epsilon S\}\rangle\!\rangle\le\epsilon$, for all small $m$. By Lemma 9.2 it follows from

- **(Age$^+$)** $\ \mathbb E[h(f_t)K_t^2\,\mathbb 1\{\text{entry age}\ge a\}]\le\epsilon(a\,m^\zeta)\,\mathbb E[h(f_t)K_t^2]$ with $\epsilon(x)\to0$ as $x\to\infty$.

Under (R), by Lemma 1.2, this is the same as $\langle\varpi_a\,K_e(w_s+a)^2\rangle\le\epsilon\,\langle S^2\rangle$: held for a further stretch $a$ and then released, seeds launch, with the density factor, a vanishing share of $\langle S^2\rangle$.

**Proposition 9.3 (the trivial scale).** With thresholds at most $\theta_{\max}$ and forces in a well at least $\theta_{\rm low}$, no site stays in a well while the well advances by more than $\Theta'/m^2$. So for $\delta>\Theta'$ every early launch at $w_s-a$ is void. Proved; useless for $\lambda$, since it needs $\delta$ of order one.

**What is needed in between.** With bounded thresholds, an entry age of at least $a$ requires that the seed, sitting in its well, received fewer than $\Theta'/c\ell_{\min}$ kick events in a stretch $a$ (each raises its force by at least $c\ell_{\min}$, and the force in a well ranges over at most $\Theta'$). So (Age$^+$) is a **mixing statement**: *a held site is kicked at least $\Theta'/c\ell_{\min}$ times in a stretch $a$, except on an event whose weight $K^2$ at release tends to zero as $a\,m^\zeta\to\infty$, uniformly in $m$.* Without the weight this is a lower-tail bound for the number of avalanches through a site, at the scale $m^{-\zeta}$ of their spacing. With Hölder's inequality the weight costs a power of $L_m$, which an exponential tail would pay for only when $a\,m^\zeta\ge C\ln L_m$. **Not proved.**

**The example in the brief needs two amendments (argued).** "The avalanche launched at $w_s-a$ has mean square at most $C$ times the typical one once $a\gg l^\zeta$":

- the threshold is $\delta\,l^{1/\nu}\gg1$. For $l\le L_m$ this forces $\lambda\gg1$, that is $a\gg L_m^\zeta$. In the range $l^\zeta\ll a\ll L_m^\zeta$ an avalanche of extent $l$ is not cut if (B) holds: its seed is calm and the force step $\delta$ is below $l^{-1/\nu}$.
- "typical" must be a comparison of shares, as in (BU), not of mean squares given the size: given a large $S$ the early launch is large whenever it is not void.

The first half of (B) and (Age$^+$) together say one thing: **under the $S^2$-weighted law of avalanches, the age of the seed times $m^\zeta$ is tight in $(0,\infty)$**, with a bounded density at zero. (B) is the lower end. Break-up is the upper end.

## 10. Verdict

| Statement | Status | Rests on |
|---|---|---|
| Theorem 2.4 of part 2, each step | correct; proved | (S), (I), (R) |
| Constants $3c_\varphi\delta+\frac52\pi^-+(4e^{2c_\varphi\delta}+1)\tilde\pi_{\rm cut}$; version with edges | proved | the same; edges: (S), (I) |
| Corollary 2.6 of part 2 | correct; proved | (S), (I), (R) |
| $D_{22'}\ge(1-3c_\varphi\delta-\frac52\pi^--(4e^{\varsigma}+1)(e^\varsigma\mathfrak p+\tilde\pi_{{\rm cut},2}))_+^2\chi\langle|g-g'|\rangle\delta/m^2$ | proved | (S), (I), (R) |
| Lower bound for $\lambda\le\lambda_0$, uniformly in size | derived | (B′) and $\mathfrak p=O(\lambda)$ (pair identity, $\Delta''\ge0$ near $0^+$, extent cutoff) |
| First half of (B) from (T), $p_0>0$, (M) | proved as an implication | (M) open |
| Part of $\pi^-$ with a toucher of size at least $\eta S$ is at most $\mathfrak p/\eta$ | proved | (S); it is $O(\lambda)$ given the pair identity and $\Delta''\ge0$ near $0^+$ |
| (B) in dimension zero | proved | part 2 |
| First half of (B) in the Brownian-force automaton, any graph | proved | $1/\alpha\ge zc+m^2$ |
| (B) in the sparse random graph | **refuted** there (derived) | tree limit (T) |
| Item 18 of part 2 | **refuted** (derived) | tree limit (T) |
| Part 2's description of (B) in words; the brief's reduction as a route to all of (B) | **refuted** | deterministic examples; tree limit |
| (B) is necessary for the lower bound | doubtful; argued against | series toy |
| (B) reduces to a mixed cumulant of the pinned system | no; argued | Section 4.3 |
| $\mathbb EG_B^2\le C\langle S^2\rangle$ | derived | $(A_B)$, $(M_B)$, both open |
| Two histories stay apart above $\lambda_0$ (Arrhenius) | derived | lower bound at $\lambda_0$ for the family $\tilde\varphi_{\delta,c}$ |
| Break-up of single avalanches | open | (Age$^+$) |
| (B′) for the line | **open** | — |

**The open statement.** For the line with short-range elasticity, in the stationary sequence of avalanches of the unjittered automaton, with $a=\delta/m^2$ and $\lambda=\delta L_m^{2-\zeta}\le\lambda_0$:

> **(B′)** $\ \big\langle S^2\,\mathbb 1\{\text{seed touched less than }2a\text{ before}\}\big\rangle+\big\langle\mathbb 1\{\text{seed not touched}\}\,R_{\rm cut}^2\big\rangle\ \le\ C\,\lambda\,\langle S^2\rangle$, uniformly in $m$ and $N$,
>
> where, for an avalanche that takes the line from $u^*$ to $u^{**}$, $R_{\rm cut}=S-\sum_i(v_i-u^*_i)_+$ and $v$ is the configuration reached by toppling the seed when the well was $2a$ further back.

**At first order in $\delta$ it is two numbers.** For an avalanche $A$ and a toppling $e$ of it other than the seed, let $K^{(e)}$ be the part of $A$ that does not happen if $e$ holds, and $y_e$ the amount by which the force on $e$, held while the rest of $A$ proceeds, exceeds its threshold (Section 5.4). Then (B′) to first order in $\delta$ is

$$\mathfrak b:=\lim_{\eta\downarrow0}\frac1\eta\Big\langle\!\!\Big\langle\sum_{e\in A}\Big(\frac{K^{(e)}}{S}\Big)^2\mathbb 1\{y_e<\eta\}\Big\rangle\!\!\Big\rangle\ \le\ C\,L_m^{2-\zeta},\qquad\mathfrak b_F:=\lim_{\eta\downarrow0}\frac1\eta\Big\langle\!\!\Big\langle\sum_{e\in A}\Big(\frac{K^{(e)}}{S}\Big)^2\mathbb 1\{e\text{ fed within }\eta/m^2\}\Big\rangle\!\!\Big\rangle\ \le\ C\,L_m^{2-\zeta},$$

where "$e$ fed within $\eta/m^2$" means: a different avalanche, less than $\eta/m^2$ before $A$, toppled the site of $e$ or a neighbour, and without it $e$ would hold ($y_e$ is less than the gain $G_e$).

- $\mathfrak b$: the $S^2$-weighted density, at zero margin, of **threads**, topplings on which a part of the avalanche hangs. It is also the density at zero age of seeds that an earlier avalanche has just touched (part 1, Theorem 6.1). Scaling with one force scale $\ell^{-1/\nu}$ per stage gives $L^{2-\zeta}$; what is asked is that the scaling function is linear at the origin, uniformly. A specialist could attack it through the seed-resolved two-avalanche generating function at separation $0^+$ (Le Doussal and Thiery), with the weight "the first avalanche touches the seed of the second" and the square of the second.
- $\mathfrak b_F$: the rate at which threads are **fed by a foreign avalanche**. It is new here. In a tree it exceeds $\mathfrak b$ by $c\,m^{-2}$ and (B′) fails. On the line a foreign avalanche must end exactly at the far side of a thread, and the count of Section 7.5 gives the same order as $\mathfrak b$. It is a three-avalanche object: the feeding avalanche, the part before the thread, the part after.
- If $\mathfrak b_F$ turns out too large on the line, the lower bound need not be lost: Section 7.4 indicates that balanced feeding and pre-emption leave the timing spread at a fixed fraction of $a$. The statement to prove would then be a bound on the first-order weight $Q_1$ that does not single out the seed.

**Where each attempt stopped.**

1. Resampling the seed: at (M), the law of $K_e$ given a touch; and it does not reach foreign events.
2. Profile field: at Section 4.3, items 1 to 3. The identities have the right place and the wrong weight, order and stretch.
3. Commutation: at Proposition 5.3. The two terms are the equal-time two-seed functions; no bound.
4. Relaxation: at the first moment (Proposition 6.1).
5. Solvable cases: decided in dimension zero, half decided in the Brownian-force automaton, refuted in the tree.

## 11. Errors and limits

- **Nobody has checked this.** The proofs are short. The deterministic ones were hunted on rings of 2 to 6 sites only.
- **Theorem 7.1 is new and was not tested numerically.** Its proof is an exploration argument; the place where it could fail, the sign of $B$, is stated. The model is outside assumption (I), so it is a test of the structure, not of the class.
- **Section 7.3 is derived, not proved.** It assumes the tree limit (T), first order in the two probabilities, and a critical branching structure. Its one internal check is the balance with the twin law. The identification of what hangs on a node with its subtree uses (T2). I did not check the model numerically. The claim that item 18 of part 2 is wrong rests on this derivation; the mechanism itself (a foreign kick inside the window makes a toppling a lost threshold) is Lemma 5.4, which is proved and hunted, and occurs on small rings (Section 2.4).
- **Section 7.4 is a toy.** Barrier times are taken uniform and independent, each with one $\pm1$ jitter, the two kinds equally likely and randomly ordered. The value $\frac49$ is exact for the toy and is not a prediction for any model. "(B) is not necessary" is an argument, not a result.
- **Section 7.5 is a scaling estimate.** A logarithm of $L$ from feeding by avalanches of intermediate size is not excluded.
- **Section 4** assumes (St), existence and finite moments of the least blocked configuration of the pinned system, and, for Proposition 4.2, smooth covariances away from the origin. The statement that (B) is not a cumulant is an argument about available weights.
- **Proposition 3.1** has the supremum $K^*$ over the look-ahead in its bound. The exact formula has no supremum. During the look-ahead $K_e$ can grow through other avalanches; that is a foreign event again.
- **The first-order forms** ($\pi^-\simeq2\delta\mathfrak b$, weak part of $\tilde\pi_{{\rm cut},2}\simeq2\delta\mathfrak b$, the definition of $\mathfrak b_F$) hold at fixed size as $\delta\to0$. The uniform statement is (B′). With several root causes $R_{\rm cut}$ is not a sum of single-thread terms (Lemma 5.5 holds the lost thresholds jointly).
- **Proposition 8.1** uses the local tilt symmetry for a system with free sites, as the seed note does. The decomposition into jumps and Proposition 8.2 are derived.
- **Proposition 9.1** is for the fixed-shift model of Arrhenius jitter of part 1. The consequence assumes the lower bound uniformly over a family of densities, and that their cusps are comparable.
- **(R)** excludes bounded thresholds; Sections 4.4, 8 and 9.2 use bounded thresholds as in the seed note. The two settings are joined only through Proposition 1.4.
- I did not reread Le Doussal and Thiery. The suggestion in Section 10 is from the description in `literature_approaches.md` 2.4.
- Task B asked to prove (B). It is not proved in any finite dimension above zero.

**The counterexample hunt** (`hunt.py`, seeds 1 to 6, 4000 landscapes each; rings of 2 to 6 sites, random coupling, mass, jump lengths and thresholds). Each line is a deterministic implication.

| Test | Statement | Trials | Violations |
|---|---|---|---|
| T1 | Lemma 2.2 of part 2, one-to-one map, late to early / early to late | 9 953 / 11 277 | 0 / 0 |
| T2 | Lemma 1.1 (all items), any threshold and stretch | 16 883 | 0 |
| T3 | Proposition 5.2 (two kicks) | 17 362 | 0 |
| T4 | Lemma 5.4, item 3 / items 1 and 2 as an equality | 18 729 / 17 362 | 0 / 0 |
| T6 | Lemma 5.5 (root cause); of which with foreign root causes only | 3 351; 229 | 0 |
| T5 | search: $R_{\rm cut}>S^-$, calm seed, no site of the early launch or its neighbours within $2\delta$ | 10 967 | 233 found |

## 12. Files

- `/home/claude/out/step6_aftershock_attempt.md` (this note)
- `/home/claude/work/lemma6b/hunt.py`: the counterexample hunt. Run as `python3 -I hunt.py <seed> <ntrial>`.
- `/home/claude/work/lemma6b/show_example.py`: prints the example of Section 2.4.
- `/home/claude/work/lemma6b/toy_series.py`: the recursion of Section 7.4.

No existing file was changed.
