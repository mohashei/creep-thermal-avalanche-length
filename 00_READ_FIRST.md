# The thermal avalanche length in creep: the argument and where it stands

2 December 2026. Written by Claude. Nobody has checked this note. It compiles the notes written between 25 November and 30 November 2026 and adds nothing new.

Status words, as in the archive: **exact**, **proved**, **derived** (worked out, not every step written or not checked), **numerical**, **argued**, **refuted**, **open**.

## 0. Summary

**Question.** A driven elastic line in a random medium at low temperature $T$, in the creep regime. At fixed force, does the thermal avalanche length grow as $T^{-\nu}$ ($\nu=1.33$, the depinning exponent) or as $T^{-\nu/\beta}$ (about 5.4; Chauve, Giamarchi and Le Doussal, "CGL")?

**Answer so far.** Not decided. The archive argues for $\nu$ in seven steps. Four are exact, proved or derived. Three are open: step 1, step 5 and step 6. Nothing proved here or in the archive excludes $\nu/\beta$.

| Step | Statement | Status on 2 December |
|---|---|---|
| 1 | $T\to0$ at fixed $\Gamma=T\ln(1/v)$, before the size goes to infinity | **assumed; untouched** |
| 2 | In that limit the line is in the least configuration at rest at level $\Gamma$ | proved (archive) |
| 3 | The friction identity $-\partial f/\partial\Gamma=\frac1{NW}\sum S/S^\ddagger$ | exact (archive) |
| 4 | Temperature shifts each threshold by a random force of size $T/S^\ddagger$ | derived from one driven event (archive) |
| 5 | Nuclei are local: $S^\ddagger$ has a scale set by $\Gamma$ alone | **open.** Weak form proved on the cusp chain on windows reaching below $U_1$; conditional on one static lemma just above $U_1$; nothing beyond |
| 6 | Above the nucleus length, avalanches break up at $\delta^{-\nu}$, $\delta\sim T/S_\Gamma$ | **open.** One half exact; the other conditional on an aftershock bound for the line. It fails on tree-like graphs |
| 7 | $\ell_{av}\approx L_\Gamma(\Gamma/T)^\nu$ | follows from 1 to 6 |

**Which step is the bottleneck.** Step 5. It is where the two theories part. Step 6 is a statement about zero-temperature avalanches and has outside numerical support (Section 4.4).

## 1. The argument

**Setting.** $N$ sites, heights $u_i$, energy $\sum_iV_i(u_i)+\frac c2\sum(u_i-u_j)^2+\frac{m^2}2\sum(u_i-w)^2$. The well at $w$ moves at speed $v$. The force is $f=m^2\langle w-\bar u\rangle$. $\Gamma=T\ln(1/v)$ is the barrier the line can cross at that speed. $L_\Gamma$, $S_\Gamma$ are the extent and volume at which barriers equal $\Gamma$.

1. **Limit.** Take $T\to0$ at fixed $\Gamma$ first, then the size to infinity.
2. **Rule.** A configuration is at rest if no path ahead of it, never rising more than $\Gamma$ above it, ends lower. The line is in the least configuration at rest. It exists, is unique, and moves forward with $\Gamma$ and with $w$.
3. **Events.** A trigger is the moment a pass of height exactly $\Gamma$ opens onto lower ground. The nucleus is (saddle minus state); its volume is $S^\ddagger$. The avalanche that follows has size $S$. Moving the well by $dw$ lowers a configuration ahead by $m^2dw$ times its area, so a trigger's position obeys $dw_i/d\Gamma=-1/(m^2S_i^\ddagger)$ and
$$-\frac{\partial f}{\partial\Gamma}=\frac1{NW}\sum_{\rm triggers}\frac{S_i}{S_i^\ddagger},\qquad\frac{\partial f}{\partial\ln v}=T\times(\text{size-weighted mean of }1/S^\ddagger).$$
4. **Temperature.** At small $T$ trigger $i$ fires where its barrier equals $\Gamma-T\ln E$, $E$ a unit exponential, independent between triggers and between thermal histories. In well position the shift has scale $s=T/(m^2S^\ddagger)$; as a force, $T/S^\ddagger$. Two histories of one event differ by a logistic variable of scale $s$.
5. **Local nuclei.** $S^\ddagger$ has a scale $S_\Gamma$ set by $\Gamma$ alone. It does not grow with the system, with $1/m$, or with the avalanche it sets off. **Weak form (H):** $-\partial f/\partial\Gamma\ge\kappa>0$ uniformly in $m$ and $N$. (H) is all the result needs.
6. **Break-up.** Above $L_\Gamma$ the line is at zero-temperature depinning, with thresholds jittered by $\delta\sim T/S_\Gamma$. Avalanches of extent $\ell$ stay single events while $\delta\,\ell^{1/\nu}\ll1$ and are cut beyond.
7. **Result.** $\ell_{av}\approx L_\Gamma(\Gamma/T)^\nu$.

**In the language of friction.** The avalanche length is where the elastic force of the line's own roughness, $\propto L^{-1/\nu}$, equals $\partial f/\partial\ln v$. If the friction stops changing above the nucleus, that gives $T^{-\nu}$. CGL let it keep falling as at depinning. By step 3 that means nuclei that grow with the avalanche, as $\ell^{2-z}\approx\ell^{0.57}$.

## 2. Step 5: what is known

All proofs are for the **cusp chain**: $V_i(u)=\min_l\frac\kappa2(u-a_{i,l})^2$, widths $a_{i,l+1}-a_{i,l}=\Delta_-+$ an exponential of rate $\lambda$ ("memoryless"). The level is called $U$. $U_1=\frac18\kappa^2G_0\Delta_-^2$ is the level below which every hop that fits under the level runs downhill, so every nucleus is one site.

| Statement | Status | Note |
|---|---|---|
| Projection lemma; rest sets form a lattice; the landscape ahead of the state is fresh landscape conditioned on rest | proved; tested exactly in 94 506 cases | `conditioning_on_rest.md` |
| Height reached by the basin at a site has a geometric tail (mildest form of locality); the conditioned law is not positively associated; no local wall event works | proved; exact counterexamples | `hard_questions.md` |
| A nucleus is a parked part plus an atom; no block of an atom holds itself (smooth landscapes) | proved | `nuclei_in_the_order.md` |
| The share of motion carried by activated steps is bounded below | proved | `step5_weak_form_attempt.md` |
| (H) on every window that reaches below $U_1$ | proved | same |
| Local tilt symmetry: advancing the well at one site by $\delta$ moves the line by exactly $\delta$ in total, on average, at every level | proved | same, Prop. 2.3 |
| A local surgery turns a broad nucleus into a compact one in measure, but not in avalanche size (110.6 against 2.07 in an exact example) | proved; refuted | same |
| **Envelope.** Free sites with extreme drag sandwich the true state; the difference bounds every avalanche, is independent of the local landscape, and has an exact mean | proved; checked by a second agent | `seed_conditional_bounds.md` |
| The size-weighted chance that a given other site, at any distance, is within $\iota$ of threshold at a trigger is at most $C\iota$, uniformly in $m$, $N$ (zero-temperature automaton, below a cut) | proved; checked by a second agent | same, Theorem E′ |
| "Rest is monotone in the widths" | **refuted** (rings of 2, 3, 4); replaced by an exact description and a hazard bound | `step5_helpers_attempt.md` |
| Resampling envelope: no bound on widths needed, no logarithm | proved | same, Lemma R |
| A helper at distance $r$ must fall in a window of order the elastic kernel $G_r$; summable; vanishes as $U\downarrow U_1$ | proved | same, Lemma W |
| State exists with finite mean; trigger formula | proved | `step5_CB_attempt.md` |
| Nuclei with one helper site launch a share that vanishes as $U\downarrow U_1$, uniformly in $m$, $N$ | proved | same, Theorem 7 |
| Any fixed number $k$ of helper sites: share $C_k\to0$, with $C_k\lesssim k!\,C^k$ | derived | same, Theorem 8 |
| **(H) on $U_1<U\le U_1(1+\eta)$, given (CB$_1$)**, with $-\partial_Uf\ge(1-\vartheta)\kappa G_0a_U/6x_U$ | proved as a conditional | same, Theorem 9 |

**Open, in sharpest form.**

- **(CB$_K$).** For $U$ just above $U_1$ and all $m$, $N$: the triggers whose nucleus has more than $K$ hopping sites, or whose top parabola could already be crossed from another configuration of the basin, launch at most a share $\vartheta<1$ of the activated motion. It is a static statement about fresh widths at a fixed state. A product form of the volume bound over the large gaps of a nucleus, (HV), would give it.
- **The rest of the range.** Up to $4U_1$: the expansion at finite $\varepsilon$. Above $4U_1$: three hop lemmas fail and the expansion parameter is not small. Real creep is $U\gg U_1$.
- **General landscapes.** A smooth random potential has no widths to redraw. Long-range elasticity is undecided: in the archive's runs the nucleus grew 16 % from 4 to 10 sites.
- **The strong form** (an exponential tail of broad nuclei) has no support in the literature and is not needed.

## 3. Step 6: what is known

Setting: the zero-temperature threshold automaton, two copies in one landscape, every threshold of one shifted by an independent $\delta g$. $a=\delta/m^2$, $\lambda=\delta L_m^{1/\nu}$. $D$ is the two-copy spread of the centre of mass, in units where linear response is $D_{\rm LR}=\chi\langle|g-g'|\rangle\delta/m^2$.

| Statement | Status | Note |
|---|---|---|
| A uniform threshold shift is a displacement of the well; a force has dimension $1/\nu$ with no correction | exact | `step6_field_theory.md` |
| Sandwich: the jittered copy lies between the unjittered copy at $w\mp a$. The copies cannot separate at scale $L$ before $\lambda\sim1$ | proved | `step6_field_theory.md`, `step6_lower_bound.md` |
| Linear response $D\to D_{\rm LR}$ as $\delta\to0$ at fixed size; Efron–Stein upper bound at every $\delta$ | proved (one amendment) | `step6_lower_bound.md` |
| If there is one scaling variable it is $\delta L^{1/\nu}$ | follows | `step6_field_theory.md` |
| The one-loop two-copy flow (Le Doussal 2006) does not contain the linear law | derived; unchecked | same |
| Pair identity: size-weighted density of pairs of avalanches $W$ apart is $N^2-N\Delta''(W)/m^4$ | exact; confirmed in print (Thiery, Le Doussal, Wiese) | `literature_approaches.md` |
| Pivotality lemma; $D\ge(1-\pi)^2D_{\rm LR}$ at every size, $\pi$ the frequency of three explicit events | proved | `step6_lower_bound.md` |
| **Fully connected model:** $D/D_{\rm LR}\sim(Np_0\delta)^{-1/2}$. The lower bound fails there | derived | same, Section 7 |
| Duality: cuts balance pre-emptions; three hypotheses reduce to one, (B) | proved; checked by a second agent | `step6_lower_bound_part2.md`, `step6_aftershock_attempt.md` |
| Dimension zero: the lower bound, uniformly in avalanche size | proved | `step6_lower_bound_part2.md` |
| Arrhenius jitter: once two histories have separated they stay apart | proved | `step6_aftershock_attempt.md` |
| (B) as worded missed "foreign" kicks from a separate avalanche inside the window | refuted wording; formal (B) unaffected | same |
| **Sparse random graph:** (B) fails and the timing is narrowed, $D/D_{\rm LR}=2/(1+\sqrt{1+2n\bar g_1})$, $n\simeq aKc/m^2$ | derived (tree limit) | `step6_timing_without_seed.md` |
| Overlap identity: $D=D_{\rm LR}\times$ an overlap of two histories, summed over all thresholds | proved | same |
| Line: a site is the edge of an avalanche at rate exactly $2p_0m^2$; margin and feeding are independent (open chain) | proved | same |
| Alternative launchers do not narrow Arrhenius timing (pure alternatives) | proved | same |

**Open, in sharpest form.**

- **Aftershock bound for the line.** A site that an avalanche has just moved, or whose far neighbour an avalanche has just moved, launches at threshold an avalanche whose mean square is at most a constant times the typical one. Formally (B′), or the weaker overlap hypothesis (O), or for Arrhenius jitter the timer hypothesis (T$_{\rm Arr}$); at first order two numbers, $\mathfrak b\le CL^{2-\zeta}$ and $C_K\le C$. Every exact identity for two avalanches in quick succession weights the first by its size; this needs weight one.
- **Break-up of one avalanche** above $\delta^{-\nu}$: derived only for a scaled window above $L^{(\zeta-1)/2}$; open at order one.
- **The premise**: that the creeping line above $L_\Gamma$ is a threshold model with one jitter per block. That is steps 4 and 5.
- **Lesson of the tree.** Strong local kicks are not enough. A proof for the line must use that a site can be fed from outside only by an avalanche that ends exactly there.

## 4. Other evidence

### 4.1 Step 1

Untouched. The only lead: rigorous nucleation-and-growth for the Ising model (Cerf and Manzo) uses order preservation and reversibility, which the line has at fixed $w$, and shows an exponent that depends on how the volume grows with $1/T$. The transfer breaks on quenched disorder. `literature_approaches.md` 2.3.

### 4.2 Numerical work of the first rounds (25 to 26 November)

- The friction does not fall with scale. Exact rule on a ring: flat within errors over a factor 2 in $L_m$ where growth of nuclei as $L^{0.57}$ would give 0.68. `friction_identity_tested.md`.
- Matched-speed rerun of the kinetic Monte Carlo: the rise of the friction with scale is gone; it falls 7 to 12 %. `proposals_worked.md`.
- Length read from clusters in activated dynamics: effective exponent 1.46 to 1.88 over a factor 1.2 in $T$. It excludes 5.4 and does not separate 1.2 from 2. `three_tried.md`.
- A counting bound gives $\ell_{av}\lesssim T^{-2}$ for a line within the network model. `proposals_worked.md` Section 3.

### 4.3 Structure

- Step 5 in its harmonic form is equivalent to the creep law holding in the order "$T\to0$ first". `proposals_worked.md` Section 2.
- Floer-type dictionary (bars are barriers; a trigger is a bar shrinking through $\Gamma$): used for the structure theorems of `nuclei_in_the_order.md`. Hypotheses for non-compact curves unverified.

### 4.4 Literature

`literature_approaches.md`: nothing found closes step 5. No paper supports $\nu/\beta$ beyond CGL; none shows nuclei growing with the avalanche. Russo, Ferrero, Kolton, Rosso and Vandembroucq (arXiv:2604.17600) report $\ell_{av}\sim T^{-\nu_{\rm dep}}$ in a model whose activated move is local by construction: a test of step 6 given step 5. Warnings: no published support for an exponential tail of broad nuclei; rare regions set nucleation barriers in disordered Ising models; Monthus and Garel argue the creep law fails at small force and that barriers grow with exponent $\frac12$.

## 5. Corrections and withdrawn claims

Read these before relying on any single note.

1. `step6_field_theory.md`: three statements were too strong (reduction "to one number"; the tree-level remark; Rule 1 for Arrhenius jitter). A correction block is at the top of that file.
2. A claim handed to the first step 6 agent (the trigger topples by $w_s-ag_t$) is false as stated and true with one amendment. `step6_lower_bound.md` 3.2.
3. `step6_lower_bound_part2.md`, item 18 (a linear law in the sparse random graph) is wrong. `step6_aftershock_attempt.md` 7.3.
4. `step6_aftershock_attempt.md` 7.4 ("(B) is probably not necessary; $\frac49$") is withdrawn for the tree. `step6_timing_without_seed.md` 2.7. An intermediate "comb" example was wrong and removed.
5. `seed_conditional_bounds.md` Section 6: lemma (T1) is false, and the logarithm of (T2) is not needed. Both repaired in `step5_helpers_attempt.md`. Theorem E of the seed note is correct but nearly empty (its constant exceeds 1).
6. `step5_weak_form_attempt.md`, Lemma 4.4 has a gap (backward validity of a compared node). Not repaired; the final chain does not use it.
7. `nuclei_in_the_order.md` 3.3 withdraws an earlier claim that a nucleus is a first intersection of two curves.
8. An early expectation that local wall events plus Harris' inequality give an exponential tail was refuted. `hard_questions.md`.
9. Labels clash. (W) means different things in `hard_questions.md` 5.4 and `nuclei_in_the_order.md`. (B) of step 6 is unrelated to kind-(b) triggers of step 5.

## 6. Who checked what

- **No person has checked any note.**
- `conditioning_on_rest.md`: tested exactly by its author; rederived by the first subagent.
- `hard_questions.md`: Theorem 2.3, Lemma 6.2 and Theorem 6.3 read line by line by me; its Theorem 4.5 and Section 5 not.
- `seed_conditional_bounds.md`: checked line by line by the second step 5 agent. Correct, with two amendments.
- `step6_lower_bound_part2.md`, Theorem 2.4: checked by the second step 6 agent. Correct; constants improved.
- Not checked by anyone: `step5_helpers_attempt.md`, `step5_CB_attempt.md`, `step6_aftershock_attempt.md`, `step6_timing_without_seed.md`, `nuclei_in_the_order.md`, `step6_field_theory.md` Section 5.
- Counterexample hunts are on rings of 2 to 7 sites. They test deterministic lemmas only.

## 7. The notes, in reading order

| # | File | What it is |
|---|---|---|
| 1 | `proposals_worked.md` | First round: five proposals worked; matched-speed rerun; the friction integrated over $\Gamma$ |
| 2 | `new_proposals.md` | Seven new proposals, with first steps for five |
| 3 | `three_tried.md` | The three leading ones tried |
| 4 | `friction_identity_tested.md` | Direct test of (H) on the exact rule |
| 5 | `conditioning_on_rest.md` | Projection lemma; the law ahead of the state |
| 6 | `hard_questions.md` | Subagent: six hard questions on step 5 |
| 7 | `nuclei_in_the_order.md` | Structure of nuclei in smooth landscapes |
| 8 | `step6_field_theory.md` | Step 6 by exact identities; corrected |
| 9 | `literature_approaches.md` | Subagent: literature search |
| 10 | `step5_weak_form_attempt.md` | Subagent: (H) on the cusp chain; where surgery fails |
| 11 | `step6_lower_bound.md` | Subagent: pivotality; fully connected model |
| 12 | `step6_lower_bound_part2.md` | Subagent: duality; one hypothesis (B) |
| 13 | `seed_conditional_bounds.md` | The envelope; Theorems E, E′ |
| 14 | `step5_helpers_attempt.md` | Subagent: seed note checked; Lemma R; one helper |
| 15 | `step5_CB_attempt.md` | Subagent: foundations; Theorem 9; (CB$_K$) |
| 16 | `step6_aftershock_attempt.md` | Subagent: duality checked; (B) restated; tree |
| 17 | `step6_timing_without_seed.md` | Subagent: tree decided; overlap identity; the line |

For the current state of step 5 read 13, 14, 15. For step 6 read 8 (with its correction), then 12, 16, 17.

## 8. What is in the package

- `00_READ_FIRST.md`: this note.
- `notes/`: the seventeen notes above, unchanged.
- `code/`: the scripts and small outputs behind them. Where a note gives a path `/home/claude/out/code/<name>/` or `/home/claude/work/<name>/`, look in `code/<name>/`.
- `MANIFEST.txt`: every file with its size.

**Not included.**

- The archive itself (`MASTER.md` and the 36 notes with their code). The notes here cite its files by name.
- Raw outputs larger than 200 KB and compiled programs. They are in the three earlier packages (`creep_proposals_round2.zip`, `creep_proposals_round3.zip`, `friction_identity_code.zip`). `MANIFEST.txt` lists what was left out.
