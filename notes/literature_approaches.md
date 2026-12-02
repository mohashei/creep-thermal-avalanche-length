# Approaches from the literature that have not been tried on steps 1, 5 and 6

29 November 2026. Written by Claude (subagent). Nobody has checked this note.

This is a literature search, done with web search and page fetches in one session. It contains no computation. Every source in Section 7 was found or opened in this session, and Section 7 says how much of each I read. Most pages were read through an automated extraction, so formulas and numbers quoted from papers should be checked against the originals. Statements marked **(from memory, not verified)** were not checked against any source. Statements marked **(mine)** are my own restatements or arithmetic, not results of the papers cited.

I read `argument_and_approaches.md`, `literature.md`, `the_gap.md` and `step6_field_theory.md` in full, and the summaries of `hard_questions.md`, `conditioning_on_rest.md` and `nuclei_in_the_order.md`.

## 0. Summary

- **Nothing I found closes step 5.** Two tools are new to the archive and are concrete enough to try: an interpolation formula for step 6 (Section 2.1) and a comparison of two derivative formulas for the weak form of step 5 (Section 2.2).
- **Step 6.** The missing lower bound has an exact two-sided frame in the noise-sensitivity literature. The variance of $\bar u$ over the jitter (which is $D_{22'}$ up to the factor $m^4N$) lies between the first-order Fourier weight and the Efron–Stein sum, and the two ends are the values at 1 and at 0 of one monotone function. The lower bound holds if a threshold that can decide a large avalanche does so for a fixed fraction of the other jitters. That is the archive's open question "how many sites can launch the same avalanche", now as a sufficient inequality.
- **Step 1.** The nucleation-and-growth theorems (Cerf–Manzo) give a proof template that uses exactly the two properties the line has, order preservation and reversibility at fixed $w$. They also give a worked example where the exponent depends on how the volume grows with $1/T$. The transfer breaks on quenched disorder, and a rigorous paper on the dilute Ising model shows that rare regions then set the nucleation barrier.
- **The exponent.** No new measurement. The 2026 paper of Russo et al. supports $T^{-\nu}$ by a collapse with the exponent put in, in a model where the activated move is local by construction. It tests step 6 given step 5. It does not test step 5.
- **Against the archive's position** (Section 4): one paper argues that the creep law itself fails at small force; one published scaling theory of thermal rounding has an exponent that is not the naive one; the literature gives no support for an exponential tail of broad nuclei, only a linear bound on the low side of the barrier law; and rare-region effects are proved to matter for nucleation with quenched disorder. None of these supports $\nu/\beta$. I found no paper that shows nuclei growing with the avalanche.

### Summary table

| # | Approach | Key sources | Step | What it would give if it transferred | Main obstacle | How much I read |
|---|---|---|---|---|---|---|
| 1 | Interpolation between two jitter histories; first-order lower bound for monotone functions | Chatterjee 2008; Ahlberg, Deijfen, Sfragara 2023; Garban, Steif (lectures); Deslandes, Houdré 2024 | 6 | $Q_1\le\mathrm{Var}_g\bar u\le Q_0$ exactly; a proof of $\tilde D\ge c\lambda$ reduced to one quenched statement | that statement is "few sites can launch the same avalanche", open | parts of the texts |
| 2 | Compare $\partial f/\partial\Gamma$ with $\partial f/\partial w$ by local surgery on the landscape | Aizenman, Grimmett 1991; Margulis–Russo formula in Garban, Steif | 5, weak form | $-\partial f/\partial\Gamma\ge\kappa$ uniformly in $m$ | the law conditioned on rest; surgery can change the avalanche | abstract; method from memory |
| 3 | Nucleation and growth in volumes $e^{\theta/T}$: cycles, attractivity, space–time clusters | Cerf, Manzo 2013; Bovier, den Hollander, Spitoni 2010; Bodineau, Graham, Wouts 2011 | 1 | a theorem "the rule holds with one independent clock per nucleus" for sizes up to $e^{\theta/T}$ | no uniform landscape under quenched disorder; unbounded continuous heights | part of the text; abstracts |
| 4 | Seed-resolved generating function for two avalanches | Le Doussal, Thiery 2019; Thiery, Le Doussal, Wiese 2016 | 6, two-seed law | the one-loop joint law of avalanches from two seeds | published protocol is successive kicks; simultaneous case not treated | parts of the texts |
| 5 | Exact one-site case with drift; band estimates for a routed energy profile | Faggionato 2007; Fisher, Le Doussal, Monthus 1998; Khoshnevisan, Shi 1998; Ganguly, Hammond 2020 | 5 | closed law of nucleus and of landscape at rest for one site; a rigorous object for the line in short-range disorder | the chain is not Markov in height; wide flat nuclei; the driven state is not a ground state | abstracts |
| 6 | Non-perturbative functional RG for a driven thermal layer | Balog, Tarjus 2015; Balog, Tarjus, Tissier 2017; Daviet, Dupuis 2021; ter Burg, Wiese 2022 | exponent | a flow that does not expand in $\epsilon$ across the nucleus | existing schemes keep the second cumulant only | abstracts; one text |
| 7 | Scaling theory of thermal rounding with clustered activation | Jagla 2016; Bustingorry, Kolton, Giamarchi 2008, 2012; Kolton, Jagla 2020 | exponent, at threshold | a tested analogue of steps 4 to 7 at $f=f_c$ | threshold, not deep creep; activation is one site by construction | texts through extraction |
| 8 | Strong-disorder RG in configuration space | Monthus, Garel 2008 | 1 | a criterion for when the rule is exact | they find a finite-disorder fixed point when driven, and zero velocity | part of the text |
| 9 | Invasion percolation as a model of a minimax rule | Goodman 2012 (background on 2D results); Newman, Stein (titles) | 5 | a solved case: local outlet, critical pond | the level tunes itself to criticality there; no elastic cost | one page |
| 10 | Exponential rates without Harris: decision trees, domination by product measures, sprinkling | Duminil-Copin, Raoufi, Tassion 2019; Liggett, Schonmann, Stacey 1997 | 5, walls | an exponential rate for "no unbroken wall" | need a monotonic measure or finite-range dependence; the law at rest has neither | abstract; title |
| 11 | Multi-scale finite-size criterion for interface motion | Bodineau, Teixeira 2013 | 5, weak form | a proof scheme that uses decoupling in place of positive association | zero temperature, deterministic dynamics | part of the text |

## 1. Notation

As in the archive. $\Gamma=T\ln(1/v)$; $S^\ddagger$ activation volume; $S$ avalanche size; $-\partial f/\partial\Gamma=\frac1{NW}\sum S/S^\ddagger$ over triggers; $\lambda=\delta L^{1/\nu}$; $D_{22'}$ is $\tfrac12m^4N$ times the mean squared difference of $\bar u$ between two copies with independent jitters.

## 2. The most promising approaches

### 2.1 Step 6: the interpolation formula and the first-order lower bound

**The idea.** Fix the landscape and $w$. Treat $\bar u$ as a function of the independent jitters $g$ only. Let $g^t$ be $g$ with each coordinate redrawn independently with probability $t$. Then $t=0$ is one thermal history and $t=1$ is two independent ones.

**What it rests on.**

- Chatterjee (2008) and Ahlberg, Deijfen and Sfragara (2023) use the identity $\mathrm{Var}f=\int_0^1Q_t\,dt$, where $Q_t$ is the sum over coordinates of the mean product of the single-coordinate changes of $f$ in the two copies. The integrand is non-negative and non-increasing in $t$. The identity is stated for any function of independent variables (Ahlberg et al., their Eqs. 2.3 to 2.5, as extracted).
- From it Ahlberg et al. prove, for last-passage percolation with general weights and no exact solution: correlation at least $1-C\alpha$ for $t\le\alpha\,\mathrm{Var}(T)/n$, and, under one more condition on the weights, expected overlap of the two optimal paths at most $Cn/\alpha$ for $t\ge\alpha\,\mathrm{Var}(T)/n$.
- Chatterjee's theorem: a variance far below the Poincaré bound ("superconcentration") is equivalent to chaos of the optimiser under small noise.
- For monotone Boolean functions the first-order Fourier coefficient of a coordinate equals its influence (Garban and Steif, Proposition IV.4). For any function of independent variables the first-order term of the variance decomposition is a lower bound, $\mathrm{Var}f\ge\sum_i\mathrm{Var}(\mathbb E[f|X_i])$ (read off Proposition 1.5 of Deslandes and Houdré).

**Restated for step 6 (mine).** For $\pm1$ jitter write $\Delta_if=f(g_i=+1)-f(g_i=-1)$. By no-passing $\bar u$ is monotone in each $g_i$, so $\Delta_i\bar u\ge0$. Then

$$Q_0=\tfrac14\sum_i\mathbb E_g\big[(\Delta_i\bar u)^2\big],\qquad Q_1=\tfrac14\sum_i\big(\mathbb E_g\,\Delta_i\bar u\big)^2,\qquad Q_1\ \le\ \mathrm{Var}_g(\bar u)\ \le\ Q_0 .$$

- $Q_0$ is the Efron–Stein sum of `step6_field_theory.md` 2.4. $Q_1$ is new to the archive.
- The mean squared difference between histories that share a fraction $1-t$ of their jitters is $2\int_0^tQ_s\,ds$. It is concave in $t$ for every landscape and every $\delta$.
- Give each jitter the value $+1$ with probability $p$. By the Margulis–Russo formula the derivative of the mean of $\bar u$ in $p$ is $\sum_i\mathbb E_p\Delta_i\bar u$. From $p=0$ to $p=1$ the mean goes from $\bar u_1(w-\delta/m^2)$ to $\bar u_1(w+\delta/m^2)$, because a uniform shift of the thresholds is a displacement of the well (the archive's exact statement 2.1). So the first moments of the influences, integrated over $p$, sum to $2\delta/m^2$ on average, at every size. The total is fixed by the tilt symmetry; what is not fixed is how it is shared among sites.
- Open item 2 of `step6_field_theory.md` ($\tilde D\ge c\lambda$ uniformly in $L$) therefore follows from $Q_1\ge c\,Q_0$ for $\lambda\le\lambda_0$: for the thresholds that carry $Q_0$, the mean over the other jitters of $\Delta_i\bar u$ is comparable to its root mean square. The condition is sufficient, not necessary: the variance could also sit in terms of second or third order.
- In Chatterjee's terms: narrowing of the timing below linear response is superconcentration of $\bar u$ in the jitter, and it happens exactly when the identity of the deciding threshold is chaotic under redrawing the other jitters.

**First concrete step.** Lemma to try. Take a landscape and a threshold $i$ that, with all other jitters at zero, decides an avalanche of size $S$ in a block with $\lambda\le\lambda_0$. Show that for at least half of the other jitters, flipping $g_i$ still changes $\bar u$ by at least $S/2N$. The two ingredients are already in the archive: the site-by-site sandwich 2.2(b) (the copies agree outside the set swept in the window, of density $O(\lambda)$) and the bottleneck bound 4.3 (the bulk is cut with probability at most $C\lambda$). The lemma gives $\mathbb E_g\Delta_i\bar u\ge S/4N$ for those thresholds. With an upper bound of the same order on the second moment over the jitters, $Q_1\ge c\,Q_0$ follows by restricting the sum.

**What would make it fail.**

- Many alternative sites able to launch the same bulk, so that $i$ is pre-empted for most jitters. This is open item 3 (the two-seed function). For Arrhenius jitter the archive's Rule 1 says the width is unchanged; the $\pm1$ frame above does not cover that case as written and would need the same identity for the exponential law.
- The formula is for jitters attached to fixed labelled thresholds. In the creep problem the jitter belongs to a nucleus, which is chosen by the state. This is step 5 again.
- The interpolation gives only $D\ge t\,\mathrm{Var}$ in the redrawn fraction $t$. It gives nothing in $\delta$ by itself; the $\delta$ dependence must come from the lemma.

### 2.2 Step 5, weak form: a differential inequality between the two derivative formulas

**The idea.** The friction identity is a formula of Russo type: the derivative of $f$ with respect to $\Gamma$ is a sum over "pivotal" events (triggers) with weight $S/S^\ddagger$. The derivative with respect to $w$ is another such sum, with weight $S$, and its value is known exactly. The weak form of step 5 says that the first sum is at least $\kappa$ times the second, uniformly in $m$.

**What it rests on.** Aizenman and Grimmett (1991) prove that critical points move strictly under any essential enhancement, for percolation and for Ising models. I read the abstract only. The method **(from memory, not verified)** is a differential inequality: the derivative with respect to the enhancement parameter is bounded below by a constant times the derivative with respect to the density, uniformly in the volume, because any configuration that is pivotal for one parameter can be turned into one that is pivotal for the other by changing the configuration in a bounded window, at a bounded cost in probability.

**Restated (mine).** Show that there are a window size $R$ and constants $K,c$ such that every trigger with $S^\ddagger>K S_\Gamma$ can be mapped, by redrawing the landscape ahead of the state in a window of $R\,L_\Gamma$ sites, to a configuration in which a trigger with $S^\ddagger\le KS_\Gamma$ launches an avalanche of at least half the size, the map being at most $c^{-1}$ to one with density ratio at least $c$. Then $\langle S/S^\ddagger\rangle\ge c'\langle S\rangle/S_\Gamma$.

**First concrete step.** Do it on the cusp chain with memoryless spacings, in the range $U_1<U\le U_*$ of Theorem 6.3 of `hard_questions.md`. Below $U_1$ the nucleus is one site and there is nothing to prove. Above it, the open point there is a nucleus with gaps (far sites that help a little). The "sealing" used in the proof of Theorem 6.3 is already a local surgery with a bounded cost, $e^{-2\lambda(x_U+K)}$ per sealed site by memorylessness. The lemma to try: seal every site of a nucleus outside a window around its tallest site; show that the pass rises by a bounded amount $\eta$, because a far helper lowers the pass by little; then the compact pass fires later in $w$ by at most $\eta/(m^2S^\ddagger)$, and the avalanche it launches is compared with the original by no-passing. This is the one setting in the archive where the conditioning on rest does not obstruct a local change.

**What would make it fail.**

- Rest is preserved when costs ahead are raised, but creating a compact pass means lowering some costs. That can break rest in the window. The law at rest has no proved lower bound on the probability of a local lowering that keeps rest (the gaps of the stationary state are not known; `hard_questions.md` Q2).
- A compact trigger made by surgery may fire earlier in $w$ and launch a different avalanche. The comparison then needs the archive's statement that alternative triggers launch the same bulk.
- Aizenman and Grimmett work with product measures and monotone events. Neither holds here.

### 2.3 Step 1: the nucleation-and-growth template

**The idea.** Take $T\to0$ with the size growing as $e^{\theta/T}$, in the way the Ising theorems do, and prove that the line follows the rule with an independent exponential clock for each nucleus.

**What it rests on.**

- Cerf and Manzo (2013), Metropolis dynamics of the Ising model in $d$ dimensions at small field, $T\to0$. Relaxation time $e^{\beta\kappa_d}$ with $\kappa_d=(\Gamma_1+\dots+\Gamma_d)/(d+1)$ in infinite volume. In a box of side $e^{\beta L}$ the constant is $\max(\Gamma_d-dL,\ \kappa_d)$. So for moderate volumes the barrier is the single-droplet one reduced by the logarithm of the volume, and beyond a critical volume growth limits the time and the exponent changes. This extends Dehghanpour and Schonmann's two-dimensional result (as described by Cerf and Manzo; I did not open the original).
- Their tools: cycles and cycle compounds with exit estimates of Freidlin–Wentzell type; an induction over boundary conditions; a bound on the diameter of space–time clusters before nucleation; a control of the speed of growth by a coupling taken from bootstrap percolation. The two hypotheses they call essential are attractivity and reversibility.
- Bovier, den Hollander and Spitoni (2010): mean nucleation time $Ke^{\Gamma\beta}/|\Lambda_\beta|$, inversely proportional to the volume, by potential theory (abstract only).

**Restated.** The Langevin line preserves order at any temperature and is reversible at fixed $w$ (archive, A6). Those are the two essential hypotheses. The statement to aim at: for $N\le e^{\theta/T}$ with $\theta$ small, and $T\to0$ at fixed $\Gamma$, the state at each $w$ is the state of the rule in which trigger $i$ uses the level $\Gamma-T\ln E_i$ with independent unit exponentials. This is step 4 as a theorem in a growing volume. The box result above is the model for the dependence on $\theta$: the first passes crossed anywhere in a volume $n$ are at $\Gamma+T\ln n$.

**First concrete step.** A space–time cluster lemma for one block: for a block of $KL_\Gamma$ sites with boundary heights frozen, the probability that the Langevin dynamics leaves the basin of the rule's state before time $e^{(\Gamma-\epsilon)/T}$ is at most $e^{-c\epsilon/T}$, with $c$ depending on the landscape of the block only through finitely many pass heights. Then count the blocks of a line of $e^{\theta/T}$ sites for which $c$ is too small.

**The balance that fixes the form of the answer (mine).** In these theorems the length at which independently nucleated droplets meet comes from equating the growth time to the waiting time for another nucleus in the grown volume. For the line, growth to extent $\ell$ passes sub-barriers within $\ell^{-1/\nu}$ of $\Gamma$ (the finite-size shift of the threshold, as in de Geus et al.). The same balance gives $\ell^{-1/\nu}\sim T\,d\ln\ell$, that is $\ell_{av}\sim(T\ln(1/T))^{-\nu}$. This is the archive's exponent with a logarithm. It is not independent of step 6, since it uses the same finite-size shift.

**What would make it fail.**

- Quenched disorder. The Ising proofs use one landscape, the same in every box. Here every block has its own passes, and the worst blocks decide. Bodineau, Graham and Wouts (2011) prove for the dilute Ising model that rare regions act as catalysts and lower the exponent of the relaxation time by a factor that goes to zero at low temperature, however weak the dilution. Their bound is an upper bound on the time; they state that the lower bound is open.
- Continuous, unbounded heights and Gaussian forces: no finite local state space, no uniform bound on rates.
- The driven line is not relaxing to equilibrium. The landscape moves at speed $e^{-\Gamma/T}$. The closest general theory is for chains with rare transitions and a slowly varying temperature (simulated annealing); I found the titles and could not open the papers.

### 2.4 Step 6, the two-seed law: the generating function of Le Doussal and Thiery

**The idea.** The archive's open item 3 is the joint law of avalanches launched from two sites at the same moment. Le Doussal and Thiery (2019) built the field theory for two avalanches launched by two kicks, including kicks at two given points.

**What it rests on.**

- The exact relation, as printed in Thiery, Le Doussal and Wiese (2016) and again as Eq. 34 of Le Doussal and Thiery: $\langle S_1S_2\rangle^c_W/\langle S\rangle^2=-\Delta''(W)/(L^dm^4)$, with $\langle S\rangle=L^d$ in their normalisation. Both papers call it exact. With $N=L^d$ this is the archive's pair identity $\rho_2\langle S_1S_2\rangle=N^2-N\Delta''(W)/m^4$. **The identity quoted from memory in `step6_field_theory.md` 4.2 is confirmed, sign and prefactor.**
- Sign: anticorrelation at depinning. For random-bond statics the sign changes at large $W$.
- To first order in $\epsilon$ the connected density of pairs with given seeds is $-\tfrac14\Delta''(W)\,\delta^d(x_2-x_1)$ (their Eq. 65, as extracted): at this order the anticorrelation sits on coinciding seeds. The correlation of local sizes decays as $(1+m|x|)e^{-m|x|}$ in $d=1$ (their Eq. 55).
- $\tilde\Delta''(0^+)$ is finite at the fixed point; they give $\tfrac29\epsilon$ at one loop. They note that $W=0^+$ means the second avalanche starts after the first has stopped.
- They remark that in creep $\Delta''$ is large and positive inside the thermal layer, which by the same formula gives positive correlations between forward events, and that this fits the clustering seen by Ferrero et al.

**Restated.** Use their generating functional with one kick made of two local parts, at $x_1$ and $x_2$, applied at the same $w$. At tree level the response is a product. The term of order $\delta w_1\delta w_2$ at one loop is the two-seed function.

**First concrete step.** Take their expression for the generating function with local kicks and set $W=0$ before, not after, the first avalanche ends. Compute the connected part to order $\epsilon$ as a function of $|x_2-x_1|$. The expected form is $-\tilde\Delta''(0^+)$ times a kernel in $m|x|$.

**What would make it fail.** The simultaneous limit is not the successive one: two avalanches that overlap merge, and the definition of "two avalanches" is lost. The $\epsilon$ expansion may not be uniform there. The extraction covered most of the main text and not the appendices.

### 2.5 Step 5: the exact one-site case with drift, and band estimates

**The idea.** The nucleus tail is the probability that an energy profile stays in the band $[0,\Gamma]$ over a long stretch: the lower edge is rest, the upper edge is the level. For one site this is exactly solved in one case, and for a line in short-range disorder a rigorous version of the profile exists.

**What it rests on.**

- `continuum_nucleus.md` already cites Neveu and Pitman for a Brownian energy. New here: Faggionato (2007) proves that for Brownian motion **with drift** the slopes between extrema of depth $h$ form a stationary alternating marked point process, and recovers statistics first obtained by Le Doussal, Monthus and Fisher by renormalisation (abstract only). The drift is the tilt by the force. This is the rule at level $\Gamma=h$ for one site whose cell energies are independent, which is the random-field grid model of `hard_questions.md`, with the drive included.
- Fisher, Le Doussal and Monthus (1998): the real-space renormalisation of Sinai's walker, exact at long times, with a small uniform bias treated (abstract only).
- For a Brownian force the energy is an integrated Brownian path. Khoshnevisan and Shi (1998) solve its small-ball problem (abstract only; the rate and the constant I did not see). Groeneboom, Jongbloed and Wellner have a paper on integrated Brownian motion conditioned to be positive (title only), which is the one-sided half of "conditioned on rest" for one site.
- Ganguly and Hammond (2020), Brownian last-passage percolation: the "routed weight profile" (best energy of a path forced through a given point at mid-length) is close to a Brownian motion of rate two on the unit scale; they also bound how rare two distant near-optimal routes are (abstract only).
- Mikheev, Drossel and Kardar (1995): a barrier between two configurations of a line is at least the largest value, over the points the line must visit, of the best energy through that point. That is a routed profile.

**Restated.** For a line in short-range disorder, define the routed profile ahead of the state: for each height $h$ at a site, the least energy of a configuration ahead of the state that passes through $h$ there. A nucleus that advances by $h$ at that site needs this profile to stay in $[0,\Gamma]$ up to $h$. If the profile were Brownian with independent increments, the probability would be at most $p^{h/\Gamma^2}$ by the Markov property, which is the chaining the archive's window lemma lacks (Problem B).

**First concrete step.** One site with independent cells and linear drift: write the law of the nucleus at a trigger from Faggionato's point process (a slope of depth exactly $\Gamma$) and compare with the archive's numerical rate. Then the same for two sites to first order in $c$, to check the archive's $P_k=O(c^{k-1})$.

**What would make it fail.**

- The routed profile of a chain is a minimum over configurations. Its increments in $h$ are not independent, and Ganguly and Hammond's result is for ground states of an undriven polymer, not for a driven state at rest.
- A wide flat nucleus has small $h$ everywhere. The band estimate then says nothing (the archive's Problem D).
- The one-sided bound is weak. See Section 4.3.

## 3. Findings that bear directly on the exponent

| Source | System | Statement | Argument | Assumes local activation? |
|---|---|---|---|---|
| Chauve, Giamarchi, Le Doussal 2000 | interface, creep | abstract: motion is depinning-like from the thermal nucleus up to $R_V\sim T^{-\sigma}f^{-\lambda}$ | one-loop functional RG | no |
| Ferrero et al. 2017; review 2021 | line, $T\to0^+$ | events cluster; clusters above $S_{opt}$ have depinning statistics, cutoff only by system size; the review says the finite-temperature form of the length "was never tested in numerical simulation or experiments" | simulation with compact activated moves found by a windowed search | yes, by the algorithm |
| Russo et al. 2026 (v2, October 2026) | line, $L\le1024$, $f/f_c=0.1$ | $\ell_{av}\sim T^{-\nu_{dep}}$ with $\nu_{dep}=4/3$; lists as competitors the RG value $\nu/\beta$ and a value $T^{-1/(d\delta)}$, equal to $T^{-1}$ for a line | collapse of $S(q)$ and of the four-point susceptibility with the exponent put in; no free fit and no temperature range stated in the text I saw | yes: barrier $U(\ell)=\ell^{1/3}$ assigned to rearrangements of length $\ell\le50$ |
| de Geus, Rosso, Wyart 2024 | interface automaton | $T^{-\nu}$ | gap of the barrier law fluctuates as $\ell^{-1/\nu}$ (in the archive) | yes |
| Tahaei et al. 2023 | glass-forming liquids, elastoplastic | $\xi\sim T^{-1/(d\delta)}$, $\delta$ from the gap between the two lowest barriers in $N$ sites, $\sim N^{-\delta}$; they state a bound $\nu'\ge\nu$ for the exponent of finite-size threshold fluctuations | extremal dynamics holds while $T$ is below that gap | yes |
| Bustingorry, Kolton, Giamarchi 2008, 2012 | Langevin string at $f=f_c$ | $v\sim T^\psi$, $\psi=0.15\pm0.01$; thermal length $\xi_T\sim T^{-\psi\nu/\beta}$, seen in the structure factor over three decades of $T$ | $\xi\sim v^{-\nu/\beta}$ is taken to hold along the temperature axis | no |
| Jagla 2016 | threshold model, qEW and directed percolation | $\psi=\beta/[\alpha(d\nu-\beta)]$; for $\alpha=3/2$ about 0.15, as measured above; own simulation at $\alpha=1$ gives 0.17 against a predicted 0.22 | activation of one site starts a cluster; the next activation is the earliest among about $\xi_\perp$ sites with a $1/t$ law of waiting times | yes |
| Popović et al. 2021; Ferrero, Kolton, Jagla 2021 | yielding | $\dot\gamma\sim T^\psi g(\Delta\Sigma/T^{1/\alpha})$, $\psi=\beta/\alpha$; no thermal length derived | temperature acts as a stress of size $T^{1/\alpha}$ | yes |
| Kolton, Jagla 2020 | elastic line on a washboard, no disorder | leading power $\beta/\alpha$ at threshold with a logarithmic factor; no single scaling function on both sides of threshold; nucleus is a kink pair of width $O(1)$ at threshold and a patch $\sim\epsilon^{-1/4}$ below | droplet argument; nucleation events are not Poisson | computed, not assumed |
| Chattoraj, Caroli, Lemaître 2010 | sheared glass, fixed strain rate | temperature lowers the stress by an additive term $\propto(T\ln(1/\dot\gamma))^{2/3}$; avalanche size at given rate as at $T=0$ | activation acts on single zones near their thresholds | yes |
| ter Burg, Wiese 2022 | one particle, $T>0$, $v>0$ | force and correlator depend on $T$ and $v$ through $T\,m^{2/3}\ln(1/v)$; $f/f_c\approx\exp[-(\hat T/\hat T_c)^\phi]$, $\phi\approx0.55$ | Langevin simulation; boundary-layer and kernel fits | not applicable |
| Yao, Jack 2022 | 3D random-field Ising, field sweep | excess of small avalanches below $S_T\sim T^{d/\theta}$ | droplets below $S_T$ relax thermally | no |
| Vinokur, Marchetti, Chen 1996 | string, creep | waiting times $\Psi(\tau)\sim\tau^{-1-\alpha}$ with $\alpha\propto T$ | exponential tail of barriers, cut at the optimal barrier | not applicable |
| Grassi et al. 2018 | Pt/Co/Pt, experiment | cutoff of observed events grows as (time window)$^{1/2}$; the thermal nucleus is far below resolution | | not applicable |

**Readings (mine).**

- **At threshold the two candidate lengths coincide.** "Controlled by the velocity", $\xi\sim v^{-\nu/\beta}$, and "temperature acts as a force $\delta f$", $\xi\sim\delta f^{-\nu}$, are the same statement when $v\sim\delta f^\beta$. The thermal-rounding literature therefore says nothing about $\nu$ against $\nu/\beta$. What it tests is the size of the effective force. Bustingorry et al. give $T^{\psi/\beta}$ with $\psi/\beta\approx0.45$ to 0.6 (depending on $\beta$), against $T^{1/\alpha}=T^{2/3}$ for smooth pinning.
- **Jagla's formula** changes the effective force from $T^{1/\alpha}$ to $T^{1/[\alpha(d\nu-\beta)]}$. For a line $d\nu-\beta\approx1.08$, so the thermal length at threshold would go as $T^{-0.82}$ where the naive argument gives $T^{-0.89}$ (arithmetic with $\nu=4/3$, $\beta=1/4$, $\alpha=3/2$). The correction comes from counting the sites that compete to fire next. It is the threshold counterpart of the factor $T^{1/\alpha}$ in the prefactor of Purrello et al. If a similar count enters in deep creep it changes logarithms and prefactors. I see no way for it to turn $\nu$ into $\nu/\beta$.
- **Russo et al. is evidence for step 6 given step 5.** The activated move is local by construction, and the exponent is checked by collapse.
- **The one-particle result of ter Burg and Wiese** agrees with the archive's A3: speed enters through $T\ln(1/v)$.

## 4. Findings against the archive's position

None supports $\nu/\beta$ or a nucleus that grows with the avalanche. Six points cut against parts of the argument or against how safe its assumptions are.

### 4.1 The creep law itself is disputed at small force (step 1)

Monthus and Garel (2008) treat a driven directed polymer at finite temperature by a strong-disorder renormalisation in configuration space. They find that the renormalised barriers have an exponential law of width $B^*(F,T)$, hence trapping times with a power-law tail of exponent $\alpha(F,T)\propto F^\mu$, and for $\alpha<1$ a displacement growing as $t^\alpha$: zero velocity. They reject the cutoff at the optimal barrier used by Vinokur, Marchetti and Chen, on the ground that the same cutoff gives wrong results for Sinai's model. In the part I read, the polymer length is fixed while time grows, and the order of the two limits is not discussed. `literature.md` already lists this as a warning. What I add:

- The moving well of the archive removes the divergence by construction, since a barrier above $\Gamma$ is lowered by the drive instead of waited for. The objection then becomes a question about the limit $m\to0$: whether $f(\Gamma,m)$ converges and whether the weight of rare high barriers in the force vanishes. That is the weak form of step 5 seen from the other side.
- For one particle the zero-velocity phase is real (Sinai with bias). So any proof of step 1 must use the elasticity of the line.

### 4.2 The barrier exponent may not be $\theta$

Monthus and Garel (2007, the paper titled with the conjecture $\psi=d_s/2$) argue that barriers of a line grow as $L^{1/2}$, not $L^{1/3}$, because a local dynamics meets the larger fluctuations of energy and entropy separately; they cite a measured 0.49. Drossel and Kardar argue $\psi=\theta$ from matching lower and upper bounds, up to a possible logarithm. If $\psi\neq\theta$ the relation $L_\Gamma\propto\Gamma^{1/\theta}$ of `the_gap.md` Section 9 changes for short-range disorder. The choice between $\nu$ and $\nu/\beta$ is not affected.

### 4.3 No support in print for an exponential tail of broad nuclei

- Large rearrangements of low energy are only power-law rare. Hwa and Fisher (1994) attribute a power-law law of large thermally active excitations to the tilt symmetry. Monthus and Garel (2006) measure the density at zero energy of excitations of size $l$ as $l^{-1-\theta}$ in $d=1,2,3$.
- On barriers, the only information I found on the low side is one-sided. Drossel and Kardar report that the law of their lower bound on the barrier is close to a half-Gaussian, for two-dimensional domain walls in correlated disorder and for flux lines in three dimensions at fixed end-point distance. A half-Gaussian has a finite density at zero. So from the published bounds one gets at most $P(B<b\,L^\theta)\le Cb$, linear in $b$ **(mine)**.
- The archive's restatement G6 needs the law of the scaled barrier to vanish faster than $b^4$. Nothing I found gives that. An exponentially small probability needs the two-sided confinement of Section 2.5 (energy between 0 and $\Gamma$ all the way to the saddle), and the lower side of it is the conditioning on rest.

### 4.4 With quenched disorder, rare regions set the nucleation barrier

Bodineau, Graham and Wouts (2011): in the dilute Ising model nucleation happens in rare regions where the dilution has lowered the cost of a droplet, and the gain is weighed against the rarity. Their abstract says that "even an arbitrarily small dilution can dramatically reduce the relaxation time". In the creep problem the next trigger is chosen as an extreme over the correlated volume and is size-biased by $S^\ddagger$ (`conditioning_on_rest.md` 5.3). The numerics of the archive sample triggers, so they include this bias, but any argument from the typical landscape does not.

### 4.5 Near threshold, activation events are not independent

Kolton and Jagla (2020) find, for a line on a washboard at threshold, that nucleation is not a Poisson process: each event changes the rate at nearby sites, the thermal rounding carries a logarithm, and the two sides of the threshold need different exponents. Step 4 takes independent unit exponentials per trigger. The archive limits step 4 to shifts small against the spacing of interacting jumps, so this is a limit of validity, not a contradiction.

### 4.6 A solved minimax model where the explored region is critical

In invasion percolation the outlet of a pond is one edge, but the region invaded before the outlet is found has a power-law size. For the first pond in two dimensions the probability of radius at least $k$ is of the order of the critical one-arm probability (results of van den Berg, Járai and Vágvölgyi and of Damron, Sapozhnikov and Vágvölgyi, as summarised by Goodman 2012; I did not open the originals). This agrees with the archive's Proposition 1 (the basin is unbounded). It is also a warning: if $S^\ddagger$ behaved like the distance from the start to the outlet, its tail would be a power law. In invasion percolation the level tunes itself to the critical point. Whether the basin at a trigger is critical in that sense is the question, and the model has no elastic cost and no state at rest.

## 5. Leads checked and found not useful

- **Schonmann–Shlosman; Dehghanpour–Schonmann.** Seen only through Cerf–Manzo and Bodineau et al. The content needed is in 2.3.
- **den Hollander–Olivieri–Scoppola; Olivieri–Vares; Bovier–den Hollander's book.** Not opened. Finite volume or no disorder; nothing beyond 2.3 expected.
- **Catoni–Cerf; Olivieri–Scoppola; exit from cycles in simulated annealing.** Titles found. The annealing paper could not be opened. This is the general theory behind Theorem B′; it is for a finite state space.
- **Cirillo, Nardi, Sohier 2014.** Rare-transition chains beyond Metropolis (abstract). Finite state space.
- **Random-field and dilute Curie–Weiss (Bianchi–Bovier–Ioffe, title; Bovier–Marello–Pulvirenti 2019, abstract).** Mean field. No space, so no statement on locality.
- **Bootstrap percolation (Holroyd 2002, abstract; Aizenman–Lebowitz, title).** The lemma that growth passes through every scale is the natural model for "a broad nucleus contains nuclei at all smaller scales". The archive's projection lemma and block proposition already play this part, and the obstruction is the same (conditioning on rest favours the block events).
- **Minimum spanning trees, optimal paths in strong disorder (titles from search).** Same structure as invasion percolation; nothing on a driven state.
- **Persistence of random functions (Perez 2020, abstract).** Counts of bars for Markov processes and semimartingales in one variable. One coordinate only.
- **Level-set percolation of Gaussian fields; sprinkled decoupling (titles; one fetch failed).** Tools for increasing events of a field with decaying correlations. The law at rest is a conditioned law, not such a field.
- **Decision trees (Duminil-Copin, Raoufi, Tassion 2019, abstract).** Needs a monotonic measure. `hard_questions.md` Q3 shows the law at rest is not positively associated.
- **Liggett–Schonmann–Stacey 1997.** Title only (page blocked). Domination of finite-range dependent fields by product measures **(statement from memory, not verified)**. The cone walls of `hard_questions.md` are local, but under the law at rest they are not finite-range dependent.
- **Concentration–compactness for mountain passes (Tintarev 2005, abstract; Lions, from memory).** Compactness at the pass level holds when the problem far away is strictly worse than the local one. The splitting alternative is what the archive's "parked part plus atom" already handles; the vanishing alternative is the wide flat nucleus, and it comes back to the law of the gaps.
- **Localisation of the soft mode at depinning (Cao, Bouzat, Kolton, Rosso 2018, first part).** They state that below the upper critical dimension the epicentre of an avalanche is always localised, on the Larkin length for weak pinning, and that the soft mode is centred on it; whether the extended modes seen at weak disorder in finite systems are a finite-size effect is the question of the paper. The archive's G2 calls the unstable mode extended in weak pinning; if Cao et al. are right this means extended over one Larkin length. This is the zero-barrier end of step 5 and is consistent with it. It says nothing at barrier $\Gamma$.
- **Rigorous pinning and depinning (Dondl–Scheutzow and co-workers; Dondl, Jesenko, Scheutzow 2020; Coville–Dirr–Luckhaus; Lipschitz percolation; Armstrong–Cardaliaguet; Feldman).** Titles or abstracts. All at zero temperature. No statement on barriers.
- **Bodineau, Teixeira 2013.** Positive speed from a finite-size criterion plus multi-scale renormalisation, with a decoupling condition and no positive association. A possible scheme for the weak form of step 5 once a finite-size criterion at level $\Gamma$ exists. Zero temperature.
- **Frenkel–Kontorova depinning (titles from search).** Periodic potentials. Nothing with noise.
- **Dirr, Orlandi 2009.** Global minimisers of a Ginzburg–Landau energy in a random field. No critical points.
- **Balents–Le Doussal 2003, 2004 (abstracts).** Equilibrium dynamics; broad law of relaxation times; no driven case. Already the source of the archive's C1 to C3.
- **Non-perturbative functional RG (Balog–Tarjus 2015; Balog–Tarjus–Tissier 2017, abstracts).** Activated scaling with $\psi=\theta$ in equilibrium, and a separate zero-temperature driven fixed point. Nobody has combined drive and temperature. The published scheme keeps the second cumulant, which is the archive's failure 5.
- **Daviet, Dupuis 2021 (first part).** Two-copy chaos in the Bose glass, with a "chaos boundary layer" modelled on Duemmer and Le Doussal; overlap length $|\epsilon|^{-1/\alpha}$, $\alpha=1$. Equilibrium ground state. The archive's B4 and Section 5 of the step 6 note already show why the two-copy loop expansion misses the effect at depinning.
- **Dislocations (Zaiser 2002, abstract; Xu, Picu, full text; Péterffy et al. 2020).** Activation volume is defined from the rate sensitivity. Xu and Picu: single obstacles at low stress, correlated release of neighbours above a stress threshold, with the advance per event becoming stress dependent. No scaling of activation volume with slipped area. Ioffe–Vinokur, Labusch, Leyson–Curtin: not found as primary sources in this session.
- **Magnetic activation volume and fluctuation field.** Search returned nothing usable.
- **Random-field Ising hysteresis at finite temperature (Yao, Jack 2022, 2023).** A lower thermal scale $S_T$, not an upper cutoff. Their nucleation paper finds that nucleus size is a poor reaction coordinate at strong disorder and that location matters.
- **Frictional interfaces (de Geus et al., title only).** Nucleation there depends on velocity weakening. Not the overdamped problem.
- **Rodriguez-Lopez, Ferrero 2026 (abstract).** Thermal avalanches without drive in elastoplastic models; a temperature $T_c(L)$ falling as a power of size. The exponent is not in the abstract.
- **Bak–Sneppen, rigorous (Meester–Znamenski, titles).** Not opened.
- **Chaos for directed polymers (Ganguly, Hammond 2020, abstract).** Transition at noise $n^{-1/3}$ for the ground state. The mechanism is the sum of $n$ independent changes along the path. At depinning the first-order effect is one threshold per avalanche, so the exponent does not carry over; the method does (2.1).

## 6. Errors and limits

- **Extraction.** Almost every paper was read through an automated summary of the page. Equation numbers, exponents and theorem numbers above are as extracted and may be wrong. Long pages were cut at about 100 000 characters, so I saw only the first part of: Cerf–Manzo, Bodineau et al., Monthus–Garel 2008 and 2007, Drossel–Kardar, Daviet–Dupuis, Le Doussal–Thiery (about a tenth), Cao et al., Chatterjee, Ahlberg et al., Garban–Steif, the review of Ferrero et al., Wiese's review (table of contents only).
- **Not accessible.** Durin et al. 2024 (Phys. Rev. B 110, L020405): fetch failed. arXiv:2309.12898: only a supplement was returned, and I could not identify title or authors. Liggett–Schonmann–Stacey, the annealing paper and the sprinkled-decoupling paper on Project Euclid: blocked.
- **CGL.** I saw the abstract and introduction only. The value $\sigma=\nu/\beta$ is taken from Russo et al. and from the archive, not from CGL's text.
- **de Geus, Rosso, Wyart.** Abstract only in this session; the description of their argument is the archive's.
- **Section 2 is mine.** The restatements, the lemmas proposed and the balance in 2.3 are not in the papers. The identities in 2.1 for $\pm1$ jitter are elementary and I checked them on paper; nobody else has.
- **Aizenman–Grimmett.** I read the abstract. The description of the method is from memory.
- **Arithmetic.** The exponents 0.82 and 0.89 in Section 3 and the range 0.45 to 0.6 are mine.
- **Coverage.** I did not search the experimental literature on magnetic viscosity in depth, nor the mathematical literature on Aubry–Mather theory with noise. I found no paper on "locality of the activation nucleus" as such, in physics or in mathematics. A search not finding something is weak evidence.
- **Dates.** Russo et al. is cited from its second version (30 October 2026). The archive read an earlier one.

## 7. Sources

"Text" means the page was fetched and read through extraction; "part" means the extraction was cut; "abstract" means the abstract page only; "title" means the paper appeared in search results and was not opened. For title-only entries the author names are the ones I searched for; where the search result did not show them I did not confirm them.

**Creep, avalanches, exponent**

- E. E. Ferrero, L. Foini, T. Giamarchi, A. B. Kolton, A. Rosso, *Spatio-temporal patterns in ultra-slow domain wall creep dynamics*, 2016–17, https://arxiv.org/abs/1604.03726 — abstract; main text (part; supplement not seen).
- E. E. Ferrero, L. Foini, T. Giamarchi, A. B. Kolton, A. Rosso, *Creep motion of elastic interfaces driven in a disordered landscape*, 2021, https://arxiv.org/pdf/2001.11464 — part.
- G. Russo, E. E. Ferrero, A. B. Kolton, A. Rosso, D. Vandembroucq, *Activation and avalanche length scales in the finite-temperature creep of an elastic interface*, 2026, https://arxiv.org/abs/2604.17600 — abstract and text (supplement not seen).
- T. W. J. de Geus, A. Rosso, M. Wyart, *Dynamical heterogeneities of thermal creep in pinned interfaces*, 2024, https://arxiv.org/abs/2401.09830 — abstract.
- A. Tahaei, G. Biroli, M. Ozawa, M. Popović, M. Wyart, *Scaling description of dynamical heterogeneity and avalanches of relaxation in glass-forming liquids*, 2023, https://arxiv.org/pdf/2305.00219 — text.
- P. Chauve, T. Giamarchi, P. Le Doussal, *Creep and depinning in disordered media*, 2000, https://arxiv.org/abs/cond-mat/0002299 — abstract and introduction.
- M. P. Grassi, A. B. Kolton, V. Jeudy, A. Mougin, S. Bustingorry, J. Curiale, *Intermittent collective dynamics of domain walls in the creep regime*, 2018, https://arxiv.org/pdf/1804.09572 — text.
- G. Rodriguez-Lopez, E. E. Ferrero, *Thermal activation drives a finite-size crossover from scale-free to runaway avalanches in amorphous solids*, 2026, https://arxiv.org/abs/2602.22198 — abstract.
- V. M. Vinokur, M. C. Marchetti, L.-W. Chen, *Glassy motion of elastic manifolds*, 1996, https://arxiv.org/abs/cond-mat/9604184 — part.
- P. Le Doussal, V. M. Vinokur, *Creep in one dimension and phenomenological theory of glass dynamics*, 1995, https://arxiv.org/abs/cond-mat/9501131 — abstract.
- L.-W. Chen, M. C. Marchetti, *Interface motion in random media at finite temperature*, 1994–95, https://arxiv.org/abs/cond-mat/9408032 — abstract.
- K. J. Wiese, *Theory and experiments for disordered elastic manifolds, depinning, avalanches, and sandpiles*, 2021–22, https://arxiv.org/pdf/2102.01215 — table of contents and first sections only.
- Phys. Rev. B 110, L020405 (2024), https://journals.aps.org/prb/abstract/10.1103/PhysRevB.110.L020405 — returned by a search for Durin's work on creep avalanches in magnetic films; not read (fetch failed); authors and title not confirmed. Russo et al. cite a 2024 paper of Durin et al. as an experiment.
- arXiv:2309.12898, https://arxiv.org/abs/2309.12898 — supplement only; title and authors not retrieved.

**Thermal rounding and related systems**

- S. Bustingorry, A. B. Kolton, T. Giamarchi, *Thermal rounding of the depinning transition*, 2008, https://arxiv.org/abs/0707.0345 — part.
- S. Bustingorry, A. B. Kolton, T. Giamarchi, *Thermal rounding exponent of the depinning transition of an elastic string in a random medium*, 2012, https://arxiv.org/abs/1204.0772 — part.
- E. A. Jagla, *Scaling theory of thermal rounding phenomena in depinning and related transitions*, 2016, https://arxiv.org/pdf/1604.05537 — text (author as given by the extraction).
- A. B. Kolton, E. A. Jagla, *Thermally rounded depinning of an elastic interface on a washboard potential*, 2020, https://arxiv.org/abs/2008.00534 — text.
- M. Popović, T. W. J. de Geus, W. Ji, M. Wyart, *Thermally activated flow in models of amorphous solids*, 2021, https://arxiv.org/pdf/2009.04963 — text.
- E. E. Ferrero, A. B. Kolton, E. A. Jagla, *The yielding of amorphous solids at finite temperatures*, 2021, https://arxiv.org/pdf/2107.06365 — text.
- J. Chattoraj, C. Caroli, A. Lemaître, *Universal additive effect of temperature on the rheology of amorphous solids*, 2010, https://arxiv.org/pdf/1005.1179 — text.
- C. ter Burg, K. J. Wiese, *Force-force correlator for driven disordered systems at finite temperature*, 2022, https://arxiv.org/abs/2201.12652 — abstract and text.
- L. Yao, R. L. Jack, *Thermal vestiges of avalanches in the driven random field Ising model*, 2022, https://arxiv.org/abs/2210.16268 — abstract and text.
- L. Yao, R. L. Jack, *Heterogeneous nucleation in the random field Ising model*, 2023, https://arxiv.org/abs/2310.08480 — abstract.
- M. Zaiser, *Dislocation motion in a random solid solution*, accepted 2002 (journal name not shown on the page), https://informahealthcare.com/doi/abs/10.1080/01418610208240071 — abstract.
- Z. Xu, R. C. Picu, *Thermally activated motion of dislocations in fields of obstacles: effect of obstacle distribution*, https://arxiv.org/pdf/1807.09893 — text (year not stated in the text).
- G. Péterffy, P. D. Ispánovity, M. E. Foster, X. W. Zhou, R. B. Sills, *Length scales and scale-free dynamics of dislocations in dense solid solutions*, 2020, https://arxiv.org/pdf/2010.00393 — text.
- A. A. Middleton, *Thermal rounding of the charge-density-wave depinning transition*, 1992, https://arxiv.org/abs/cond-mat/9205011 — title.
- T. W. J. de Geus, M. Popović, W. Ji, A. Rosso, M. Wyart, *How collective asperity detachments nucleate slip at frictional interfaces*, 2019, https://arxiv.org/pdf/1904.07635 — title.

**Barriers, droplets, strong-disorder RG**

- B. Drossel, M. Kardar, *Scaling of energy barriers for flux lines and other random systems*, 1995, https://arxiv.org/abs/cond-mat/9508024 — two parts of three.
- L. V. Mikheev, B. Drossel, M. Kardar, *Energy barriers to motion of flux lines in random media*, 1995, https://arxiv.org/abs/cond-mat/9503020 — text.
- C. Monthus, T. Garel, *Driven interfaces in random media at finite temperature: existence of an anomalous zero-velocity phase at small external force*, 2008, https://arxiv.org/abs/0803.4125 — two parts of about four.
- C. Monthus, T. Garel, *Non-equilibrium dynamics of polymers and interfaces in random media: conjecture $\psi=d_s/2$ for the barrier exponent*, 2007–08, https://ar5iv.labs.arxiv.org/html/0712.3358 — part.
- C. Monthus, T. Garel, *Statistics of low energy excitations for the directed polymer in a $1+d$ random medium ($d=1,2,3$)*, 2006, https://arxiv.org/abs/cond-mat/0602200 — abstract.
- T. Hwa, D. S. Fisher, *Anomalous fluctuations of directed polymers in random media*, 1994, https://arxiv.org/abs/cond-mat/9309016 — abstract.
- D. S. Fisher, P. Le Doussal, C. Monthus, *Random walkers in one-dimensional random environments: exact renormalization group analysis*, 1998–99, https://arxiv.org/abs/cond-mat/9811300 — abstract.
- A. Faggionato, *The alternating marked point process of h-slopes of the drifted Brownian motion*, 2007, https://arxiv.org/abs/0708.0128 — abstract.
- J. Neveu, J. Pitman, *Renewal property of the extrema and tree property of the excursion of a one-dimensional Brownian motion*, 1989, https://www.numdam.org/item/SPS_1989__23__239_0 — title.
- D. Khoshnevisan, Z. Shi, *Chung's law for integrated Brownian motion*, 1998, https://www.ams.org/tran/1998-350-10/S0002-9947-98-02011-X/ — abstract.
- P. Groeneboom, G. Jongbloed, J. A. Wellner, *Integrated Brownian motion, conditioned to be positive*, https://www.projecteuclid.org/euclid.aop/1022677447 — title.
- X. Cao, S. Bouzat, A. B. Kolton, A. Rosso, *Localization of soft modes at the depinning transition*, 2018, https://arxiv.org/abs/1705.10289 — part.

**Field theory**

- T. Thiery, P. Le Doussal, K. J. Wiese, *Universal correlations between shocks in the ground state of elastic interfaces in disordered media*, 2016, https://arxiv.org/abs/1604.05556 — abstract and most of the text.
- P. Le Doussal, T. Thiery, *Correlations between avalanches in the depinning dynamics of elastic interfaces*, 2019–20, https://arxiv.org/abs/1904.12136 — abstract and parts.
- L. Balents, P. Le Doussal, *Broad relaxation spectrum and the field theory of glassy dynamics for pinned elastic systems*, 2003–04, https://arxiv.org/abs/cond-mat/0312338 — abstract.
- L. Balents, P. Le Doussal, *Field theory of statics and dynamics of glasses: rare events and barrier distributions*, 2002, https://arxiv.org/abs/cond-mat/0205358 — abstract.
- I. Balog, G. Tarjus, *Activated dynamic scaling in the random-field Ising model: a nonperturbative functional renormalization group approach*, 2015, https://www.arxiv.org/abs/1501.05770 — abstract.
- I. Balog, G. Tarjus, M. Tissier, *Criticality of the random field Ising model in and out of equilibrium: a nonperturbative functional renormalization group description*, 2017–18, https://arxiv.org/abs/1710.04032 — abstract.
- R. Daviet, N. Dupuis, *Chaos in the Bose-glass phase of a one-dimensional disordered Bose fluid*, 2021, https://ar5iv.labs.arxiv.org/html/2101.12487 — part.

**Metastability, nucleation, percolation**

- R. Cerf, F. Manzo, *Nucleation and growth for the Ising model in d dimensions at very low temperatures*, 2013, https://arxiv.org/abs/1102.1741 — part.
- A. Bovier, F. den Hollander, C. Spitoni, *Homogeneous nucleation for Glauber and Kawasaki dynamics in large volumes at low temperatures*, 2010, https://arxiv.org/abs/0806.0755 — abstract.
- T. Bodineau, B. Graham, M. Wouts, *Metastability in the dilute Ising model*, 2011, https://arxiv.org/abs/1109.0449 — abstract and part.
- A. Bovier, S. Marello, E. Pulvirenti, *Metastability for the dilute Curie–Weiss model with Glauber dynamics*, 2019–21, https://arxiv.org/abs/1912.10699 — abstract.
- E. Cirillo, F. Nardi, J. Sohier, *Metastability for general dynamics with rare transitions: escape time and critical configurations*, 2014, https://arxiv.org/abs/1412.7923 — abstract.
- A. E. Holroyd, *Sharp metastability threshold for two-dimensional bootstrap percolation*, 2002, https://arxiv.org/abs/math/0206132 — abstract.
- J. Goodman, *Exponential growth of ponds in invasion percolation on regular trees*, J. Stat. Phys. 147 (2012), https://link.springer.com/article/10.1007/s10955-012-0509-7 — text; source of the two-dimensional statements in 4.6.
- M. Aizenman, G. Grimmett, *Strict monotonicity for critical points in percolation and ferromagnetic models*, J. Stat. Phys. 63 (1991), https://link.springer.com/article/10.1007/BF01029985 — abstract.
- H. Duminil-Copin, A. Raoufi, V. Tassion, *Sharp phase transition for the random-cluster and Potts models via decision trees*, 2017–19, https://arxiv.org/abs/1705.03104 — abstract.
- K. Tintarev, *Concentration-compactness principle for mountain pass problems*, 2005, https://arxiv.org/abs/math/0505454 — abstract.
- D. Perez, *On the persistent homology of almost surely $C^0$ stochastic processes*, 2020, https://arxiv.org/abs/2012.09459 — abstract.
- N. Dirr, E. Orlandi, *Sharp-interface limit of a Ginzburg–Landau functional with a random external field*, SIAM J. Math. Anal. 41 (2009), https://orca.cardiff.ac.uk/13064/1/Dirr%202009.pdf — part.
- T. Bodineau, A. Teixeira, *Interface motion in random media*, 2013, https://arxiv.org/abs/1311.5138 — part.
- P. Dondl, M. Jesenko, M. Scheutzow, *Pinning of interfaces in a random medium with zero mean*, 2020, https://arxiv.org/abs/2002.00800 — abstract.
- Titles only, from search: Dehghanpour, Schonmann, *Metropolis dynamics relaxation via nucleation and growth*; Schonmann, Shlosman, *Wulff droplets and the metastable relaxation of kinetic Ising models*; Catoni, Cerf, *The exit path of a Markov chain with rare transitions* (https://www.numdam.org/item/PS_1997__1__95_0); Olivieri, Scoppola, *Markov chains with exponentially small transition probabilities* (https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=95-423); *On the problem of exit from cycles for simulated annealing* (Ann. Appl. Probab. 8, authors not retrieved); Bianchi, Bovier, Ioffe, *Sharp asymptotics for metastability in the random field Curie–Weiss model* (https://arxiv.org/pdf/0806.4478); Aizenman, Lebowitz, *Metastability effects in bootstrap percolation*; Liggett, Schonmann, Stacey, *Domination by product measures* (https://projecteuclid.org/euclid.aop/1024404279); Newman, Stein, *Ground state structure in a highly disordered spin glass model* (https://arxiv.org/abs/adap-org/9505005); Stein, Newman, *Broken ergodicity and the geometry of rugged landscapes*; *Limit theorems for 2D invasion percolation* (https://arxiv.org/pdf/1005.5696); *Lipschitz percolation* (https://arxiv.org/abs/0911.3384); Coville, Dirr, Luckhaus (https://arxiv.org/abs/1106.5138); Dondl, Scheutzow, *Positive speed of propagation…* (https://arxiv.org/abs/1102.5691); Armstrong, Cardaliaguet (https://arxiv.org/abs/1504.02045); Feldman, *Mean curvature flow with positive random forcing in 2-d* (https://arxiv.org/abs/1911.00488); *Depinning of discommensurations for tilted Frenkel–Kontorova chains* (https://arxiv.org/abs/2408.14124); papers on the Bak–Sneppen model returned by a search for Meester and Znamenski (for example https://link.springer.com/article/10.1007/s00220-004-1044-4; titles not shown in the results); Popov, Teixeira, *Soft local times and decoupling of random interlacements* (https://arxiv.org/abs/1212.1605); *A sprinkled decoupling inequality for Gaussian processes and applications* (Electron. J. Probab. 28; blocked).

**Noise sensitivity, chaos, variance bounds**

- S. Chatterjee, *Chaos, concentration, and multiple valleys*, 2008, https://arxiv.org/abs/0810.4221 — part.
- D. Ahlberg, M. Deijfen, M. Sfragara, *From stability to chaos in last-passage percolation*, 2023, https://arxiv.org/abs/2302.11379 — abstract and part. Their companion on first-passage percolation (https://arxiv.org/abs/2302.11367) — title.
- S. Ganguly, A. Hammond, *Stability and chaos in dynamical last passage percolation*, 2020, https://arxiv.org/abs/2010.05837 — abstract.
- S. Ganguly, A. Hammond, *The geometry of near ground states in Gaussian polymer models*, 2020, https://arxiv.org/abs/2010.05836 — abstract.
- C. Garban, J. E. Steif, *Lectures on noise sensitivity and percolation*, 2011, https://arxiv.org/pdf/1102.5761 — part (Chapters I to V).
- C. Deslandes, C. Houdré, *Variance bounds: some old and some new*, 2024, https://arxiv.org/html/2401.03063v2 — text.
- Titles only: *Quantitative relation between noise sensitivity and influences* (https://arxiv.org/abs/1003.1839; authors not shown in the results); Hammond, *Brownian regularity for the Airy line ensemble, and multi-polymer watermelons in Brownian last passage percolation* (https://arxiv.org/abs/1609.02971).

## Files

`literature_approaches.md` (this note). Nothing else was written or changed.
