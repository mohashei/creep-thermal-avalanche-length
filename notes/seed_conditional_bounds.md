# Avalanche size against a local property of the seed: an envelope that removes the conditioning

29 November 2026. Written by Claude. Nobody has checked this note.

This is theory. One small script hunts for counterexamples to the deterministic lemma of Section 3 and checks the algebra of its mean. It is not a simulation of the physics and is not evidence for any statistical statement.

## 0. Summary

**Task.** The attempts on step 5 (`step5_weak_form_attempt.md`) and step 6 (`step6_lower_bound_part2.md`) stopped at statements of one shape: the size of an avalanche must not be strongly tied to a local property of its seed. Both notes name the same obstacle: the mean response to a local kick is known exactly, but not conditionally on a rare local event.

**Result.** Neither (H) nor (B) is proved. What is new is a device that gets past that obstacle for one class of local events, and the first bounds of the required shape that are uniform in the size and in $m$.

| # | Statement | Status |
|---|---|---|
| 1 | **One profile.** Given the landscape of all other sites, a site sits at the first of its wells whose threshold exceeds a force profile $\Psi_w$ that does not involve its own landscape. An avalanche it seeds is a sum of jumps of that profile. | proved (Section 2) |
| 2 | **Envelope.** Replace the sites of a finite set $B$ by free sites with the largest, or the smallest, possible drag. The true state lies between the two, site by site. Their difference $G_B$ bounds every avalanche and does not involve the landscape of $B$. | proved (3.1); hunted, no counterexample |
| 3 | $\mathbb E\,G_B=|B|\,\Theta'/m^2$ exactly, at every size. | exact, from the local tilt symmetry; algebra checked |
| 4 | **Theorem E.** Triggers at a site whose threshold is below a cut $\theta_c$ launch at most $h_c\Theta'$ of the motion, at every $m$ and $N$. | proved (Section 4) |
| 5 | **Theorem E′.** Triggers at $e$ at moments when another given site $j$, **at any distance**, is within $\iota$ of its threshold launch at most $2h_c^2\Theta'\iota$ of the motion (both forces below the cut). | proved (Section 5) |
| 6 | So the $S$-weighted mean number of near-threshold companions of a seed is bounded, uniformly in $m$, $N$, for any summable set of windows $\iota_r$. The selection factor for such events is a constant. | proved, below the cut (5.2) |
| 7 | Route to (H) on $(U_1,4U_1]$: Cauchy–Schwarz plus item 6 with helpers as companions. | derived; needs three lemmas that are **open** (Section 6) |
| 8 | Kinds given by the seed's own threshold in a narrow window (statement (Z) proper): reduced to one occupation bound for the profile. A crude form of it is proved and is too weak by $L^\zeta$. | open (Section 7) |
| 9 | (B), the aftershock statement of step 6: the envelope cannot reach it. | negative, with the reason (Section 8) |

**In one sentence.** Conditioning on a rare local event stops being a problem once the avalanche is bounded by something that is independent of the local landscape and whose mean is fixed by symmetry.

## 1. Setting

The threshold automaton of `step6_lower_bound.md`.

- $N$ sites, coordination number $z$. Site $i$ sits at a well centre $u_i=a_{i,k}$. Force $f_i=c\sum_{j\sim i}(u_j-u_i)+m^2(w-u_i)$.
- Wells: $a_{i,k+1}-a_{i,k}=\ell_{i,k}\in[\ell_{\min},\ell_{\max}]$, thresholds $\theta_{i,k}\in[\theta_{\min},\theta_{\max}]$ with density $\varphi$ and distribution function $\Phi$. For each site the wells form a stationary marked renewal process. Sites are independent.
- A configuration is **blocked** if $f_i<\theta_{i,k_i}$ at every site. The state $u(w)$ is the least blocked configuration. I assume it exists and has a finite mean, as the other notes do.
- A **trigger** is a site whose force reaches its threshold through the drive. $S$ is the total displacement of the avalanche that follows. All motion is by avalanches, so the motion launched per site and unit $w$ is 1.

Constants: $\varsigma=zc+m^2$; $\theta_{\rm low}=\theta_{\min}-\varsigma\ell_{\max}$; $\Theta'=\theta_{\max}-\theta_{\rm low}$. For a cut $\theta_c<\theta_{\max}$: $h_c=\|\varphi\|_\infty/(1-\Phi(\theta_c))$, a bound on the hazard of the threshold law below the cut.

## 2. What one site sees of the rest

Fix a site $e$. For real $p$ let $\mathrm{Out}(w;p)$ be the least configuration of the other sites that is blocked when $e$ is held at $p$. Put

$$\Psi_w(p)=c\sum_{j\sim e}\big(\mathrm{Out}_j(w;p)-p\big)+m^2(w-p).$$

**Lemma 1.** (i) $\mathrm{Out}$ and $\Psi_w$ are functions of the landscape of the other sites only. $\mathrm{Out}$ is non-decreasing in $p$ and in $w$. (ii) $\Psi_w$ falls with slope $-\varsigma$ between its jumps, and its jumps are upward, each at least $c\,\ell_{\min}$. (iii) The state is
$$u_e(w)=\min\{a_{e,k}:\ \Psi_w(a_{e,k})<\theta_{e,k}\},\qquad u_{\rm others}(w)=\mathrm{Out}(w;u_e(w)).$$

*Proof.* (i), (ii): holding $e$ further ahead raises every force on the others; a jump of $\Psi_w$ is a neighbour of $e$ advancing by at least one well. (iii): let $p^*$ be the minimum. $(p^*,\mathrm{Out}(w;p^*))$ is blocked. If $(p,v)$ is blocked, then $v\ge\mathrm{Out}(w;p)$, so the force on $e$ at $(p,\mathrm{Out}(w;p))$ is no larger than at $(p,v)$, hence $\Psi_w(p)<\theta_e(p)$ and $p\ge p^*$; then $v\ge\mathrm{Out}(w;p^*)$. $\square$

- So, given the rest, site $e$ scans its wells from behind and stops at the first one that holds against the profile.
- When $e$ leaves well $k$ at well position $w$, it stops at the next well $k'$ that holds, and the avalanche is $(a_{k'}-a_k)+|\mathrm{Out}(w;a_{k'})-\mathrm{Out}(w;a_k)|$: the jumps of the profile over the stretch $e$ crosses.
- The same holds for two sites $e,j$: the pair sits at the least pair of wells that is blocked, with forces $f^e_{kl},f^j_{kl}$ that depend on the landscape of the others only, and the force on each is non-decreasing in the position of the other.

## 3. The envelope

### 3.1 Statement and proof

Let $B$ be a finite set of sites. In the **lower** system each site $b\in B$ is a free site held where $f_b=\theta_{\max}$; in the **upper** system where $f_b=\theta_{\rm low}$. The other sites keep their landscape. Call the least blocked configurations $u^-$ and $u^+$.

**Lemma 2 (envelope).** $u^-(w)\le u(w)\le u^+(w)$ at every site and every $w$.

*Proof.* *Lower.* Keep the others at $u$ and move the sites of $B$ back to the free positions for drag $\theta_{\max}$ given those others. They do move back, because $f_b(u)<\theta_b\le\theta_{\max}$ and the equations for the free positions are linear with a positive inverse. The forces on the others have not grown. This configuration is blocked in the lower system, so it lies above $u^-$.

*Upper.* Define $c_i=\min(u_i,u_i^+)$ off $B$. On $B$ put $c_b=u_b$ if $u_b\le u_b^+$, and otherwise the last well centre of $b$ at or before $u_b^+$. Then $c$ is blocked in the true landscape:

- off $B$ where $c_i=u_i^+$: the neighbours are no further than in $u^+$, and $i$ is in the same well as in $u^+$;
- where $c_i=u_i$: the neighbours are no further than in $u$;
- at $b$ in the last case: the force is below $\theta_{\rm low}+\varsigma\ell_{\max}=\theta_{\min}$.

So $c\ge u$. Off $B$ that is $u_i\le u_i^+$. On $B$ the last case would give $c_b<u_b$, so it does not occur. $\square$

**Definition.** $G_B(w)=\sum_i\big[u_i^+(w^+)-u_i^-(w^-)\big]$.

- $G_B$ is a function of the landscape outside $B$ only.
- Every avalanche of the true system, with any seed, at well position $w_s$, has $S\le G_B(w_s)$.

### 3.2 Its mean

**Lemma 3.** $\mathbb E\,G_B(w)=|B|\,\Theta'/m^2$.

*Proof.* The two systems differ by a force $\Theta'$ on each site of $B$, which is an advance of the well of that site by $\Theta'/m^2$. The local tilt symmetry (Proposition 2.3 of `step5_weak_form_attempt.md`) says that advancing the well at one site by $\delta$ moves the least blocked configuration by exactly $\delta$ in total, on average. Its proof shifts the landscape of each site; a free site has no landscape, so the proof applies to the systems here. $\square$

This is the step that has no analogue in the two earlier attempts: the bound on the avalanche has a mean that is known exactly and is of the order of the mean avalanche, $1/(p_0m^2)$.

### 3.3 Check

`code/seed/envelope_check.py`: rings of 5 sites, 40 landscapes, 2881 avalanches; $B$ one site, two neighbours, two sites at distance two.

| $B$ | order violated | $S>G_B$ | largest $S/G_B$ | mean $G_B$ | $|B|\Theta'/m^2$ |
|---|---|---|---|---|---|
| one site | 0 | 0 | 0.96 | $13.43\pm0.06$ | 13.40 |
| two neighbours | 0 | 0 | 0.71 | $26.85\pm0.05$ | 26.80 |
| distance two | 0 | 0 | 0.79 | $26.83\pm0.04$ | 26.80 |

## 4. Theorem E: kinds given by the seed's own threshold

**Theorem E.** Let $I\subset[\theta_{\min},\theta_c]$. The motion per unit $w$ launched by triggers at a given site whose threshold lies in $I$ is at most
$$\Theta'\,\frac{\sup_I\varphi}{1-\Phi(\sup I)}\ \le\ h_c\,\Theta' ,$$
for every $N$ and $m$.

*Proof.* Condition on the landscape of the other sites and on the well centres of $e$. By Lemma 1 the thresholds of $e$ are scanned independently. The probability that $e$ is in well $k$ and triggers while the well advances by $dw$ is
$$\Big[\prod_{j<k}\Phi\big(\Psi_w(a_j)\big)\Big]\ \varphi\big(\Psi_w(a_k)\big)\,m^2dw .$$
The avalanche is at most $G_e(w)$, which is fixed by the conditioning. The wells with $\Psi_w(a_k)\in I$ are passed with probability at most $\Phi(\sup I)$ each, so the sum of the brackets over them is at most $1/(1-\Phi(\sup I))$. Take the mean and use Lemma 3. $\square$

- The bound is of the right order: the total is 1 and $h_c\Theta'$ is a number of order one. Its content is that it holds at every size.
- It is small for kinds of small density, for instance the weakest thresholds of a law that vanishes at its lower edge.
- Triggers above the cut are not bounded. That is not a defect of the proof: a strong well can hold back a large avalanche, and given the rest of the landscape the rate at which it lets go is not bounded.

## 5. Theorem E′: a companion near its threshold

### 5.1 Statement and proof

**Theorem E′.** Let $e\ne j$ be two sites, at any distance, and $\iota>0$. The motion per unit $w$ launched by triggers at $e$ with force at most $\theta_c$, at moments when $j$ has force at most $\theta_c$ and is within $\iota$ of its threshold, is at most
$$2\,h_c^2\,\Theta'\,\iota ,$$
for every $N$ and $m$.

*Proof.* Take $B=\{e,j\}$. Condition on the landscape outside $B$, on the well centres of $e$ and $j$, and on their thresholds other than those of the wells $(k,l)$ they occupy.

- The pair $(k,l)$ is the state exactly when $\theta_{e,k}>f^e_{kl}$, $\theta_{j,l}>f^j_{kl}$ and no smaller pair is blocked. Given the first two, the third does not involve $\theta_{e,k}$ or $\theta_{j,l}$: a smaller pair $(k,l')$ is blocked if and only if $\theta_{j,l'}>f^j_{kl'}$, because $f^e_{kl'}\le f^e_{kl}$.
- So, given that the state is $(k,l)$, the two thresholds are independent, each with its law conditioned to exceed the force.
- The chance that $e$ triggers in $dw$ is then at most $h_c\,m^2dw$, and the chance that $j$ is within $\iota$ is at most $h_c\,\iota$.
- The avalanche is at most $G_B(w)$, fixed by the conditioning, with mean $2\Theta'/m^2$. $\square$

### 5.2 What it says

Without any selection, a companion within $\iota$ has probability about $p_0\iota$, and the motion launched at such moments would be $p_0\iota$. The theorem gives $2h_c^2\Theta'\iota$.

- **The selection factor is at most $2h_c^2\Theta'/p_0$**, a constant that does not depend on $m$, $N$ or the distance between seed and companion.
- **Corollary.** Let $\iota_r\ge0$ with $\mathfrak i=\sum_{j\ne e}\iota_{|j-e|}<\infty$. Weighted by avalanche size, the mean number of sites $j$ within $\iota_{|j-e|}$ of threshold at a trigger at $e$ is at most $2h_c^2\Theta'\,\mathfrak i$ (forces below the cut).
- This is the statement both earlier notes lacked, for this class of events: the mean response to a local kick, conditioned on a rare local event, is at most a constant times the unconditioned one.
- It is consistent with the fully connected model, where sites are exchangeable and the factor is one, and with the rigid block of `step6_lower_bound_part2.md` 4.4, where the redundancy is in the number of companions and not in the chance of any one of them.

## 6. Step 5: a route to (H), and what it still needs

On the cusp chain, for $U_1<U\le4U_1$, `step5_weak_form_attempt.md` has:

- $S^\ddagger=[\kappa|D(g^*)|+x^*/G_0]/(\kappa+m^2)$, where $|D|$ is the total width hopped by the helpers; helpers cross short parabolas, so $S^\ddagger\le s_1+s_h\,n_h$ with $n_h$ the number of helpers and $s_h=\kappa\Delta_s/(\kappa+m^2)$;
- $\varphi\ge\phi_a^2\big/\frac1{NW}\sum S\,S^\ddagger$ (Cauchy–Schwarz, its Proposition 2.6), and $\phi_a$ bounded below.

So **(H) follows from a bound on the $S$-weighted mean number of helpers**, uniform in $m$ and $N$. The corollary of 5.2 is that bound, for companions in the zero-temperature automaton. **Derived.** To make it a proof for the rule at level $U$, three lemmas are needed. None is proved.

1. **(T1) Rest is monotone in the widths.** The proof of Theorem E′ uses that, given the state, the unrevealed parts of the landscape of $e$ and of $j$ are independent with bounded hazard. With memoryless widths that holds if lengthening any width keeps the state at rest. The step 5 note proves this for a seal and leaves it undecided for a smaller lengthening (its 4.2).
2. **(T2) Wide parabolas.** The lower envelope needs a bound on the pinning force. Exponential widths have none. Cutting at a width $\Delta_M$ costs a factor linear in $\Delta_M$ in $\mathbb E\,G$, and my estimates of what is cut off need $\Delta_M$ of order $\ln L$. So the route as it stands gives $-\partial f/\partial\Gamma\ge c/\ln L$, not a constant. **Argued.** I do not know whether the logarithm is real. Even with it, the friction could not fall as a power of the scale.
3. **(T3) Helpers are companions.** A helper at distance $r$ must have a short parabola and a hop whose cost is below what it gains for the top site, a window that shrinks with $r$ as the elastic kernel. That is an event of the form of 5.1 with summable windows. Not written out.

The envelope itself transfers. At any level, a path that is an escape in one landscape is an escape in a landscape with a larger forward force at every height, so rest sets shrink and the least state at rest moves forward. The local tilt symmetry holds at every level. **Derived.**

## 7. Kinds given by a narrow window of the seed's own threshold

Statement (Z) of the step 5 note is of this kind: the seed's parabola is short, which is a window $I$ at the bottom of the threshold law where the density is not small.

- Theorem E with the indicator kept gives: share $\le h_c\,m^2\,\mathbb E\big[G_e(w)\,\mathbb 1\{F_e(w)\in I\}\big]$. So (Z) follows from an occupation bound: the force on $e$ lies in $I$ with probability of order $|I|$, **given** the landscape of the rest.
- **Proposition (proved).** For $|I|\le c\,\ell_{\min}/2$,
$$P\big(F_e(w)\in I\ \big|\ \text{rest}\big)\ \le\ |I|\Big[\frac1{\varsigma\bar\ell}+\frac{2\,g_e(w)}{c\,\ell_{\min}\bar\ell}\Big],\qquad g_e=u_e^+-u_e^- .$$
*Proof.* By Lemma 1, $F_e\in I$ needs a well of $e$ in $\Psi_w^{-1}(I)\cap[u_e^-,u_e^+]$. The wells of $e$ are a stationary renewal process independent of the rest, so the mean number in a set is its length over $\bar\ell$. Each interval of the set has length at most $|I|/\varsigma$, and two of them start at least $c\ell_{\min}/2\varsigma$ apart, because the profile must rise by a jump and fall back. $\square$
- **Why it is not enough.** $g_e$ is of order one typically and of order $L^\zeta$ when a large avalanche is pending, which is when $G_e$ is large. So $\mathbb E[G_e\,g_e]/\mathbb E\,G_e\sim L^\zeta$.
- **What is missing.** The count above takes every tooth of the profile in the stretch. The scan stops at the first few wells of low force. A bound on the number of teeth reached needs the hazard of the profile's own jumps, as $e$ is moved forward. That is a second resampling, of the neighbours' thresholds, and I have not carried it through. **Open.**

## 8. Step 6: why (B) is out of reach of the envelope

(B) says that a site just left near threshold by an avalanche $A'$ does not launch outsized avalanches.

- The envelope around that site contains $A'$ itself whenever the lower system has not yet made it. So right after a large $A'$ the bound on the next avalanche is of the size of $A'$.
- Weighted as (B) requires, that loses a factor $S_m^{\tau-1}=L^{d+\zeta-2}$.
- What (B) needs is that the region is relaxed after $A'$. The envelope knows nothing about that.

What the envelope does give for step 6 is local and of first order in $S$: weighted by $S$, the mean number of sites within $2\delta$ of threshold in a fixed region $R$ at a trigger is at most $C\delta|R|$. (P) and (B) are weighted by $S^2$ and are not local.

## 9. Errors and limits

- Nobody has checked this. Theorems E and E′ are a few lines each; their weak point would be Lemma 2 or the use of the local tilt symmetry for a system with free sites. Both were hunted on small rings (3.3) and nowhere else.
- Existence and finite mean of the least blocked configuration, for the automaton and for the systems with free sites, are assumed.
- Everything in Sections 2 to 5 is for the zero-temperature automaton with bounded thresholds and bounded jumps. Section 6 is a route, not a proof.
- The cut $\theta_c$ is essential in E and E′. Triggers at thresholds above it, and companions with forces above it, are not covered.
- The $S^2$-weighted versions would need $\mathbb E\,G_B^2\le C\langle S^2\rangle$, which I have not proved.
- The logarithm in (T2) is an estimate, not a result.
- Labels: (H), (S1), (Z) are those of `step5_weak_form_attempt.md`; (B), (P) those of `step6_lower_bound_part2.md`.

## 10. Files

- `code/seed/envelope_check.py`: the counterexample hunt and the check of the mean of Section 3.3. Run as `python3 -I envelope_check.py 40`.
