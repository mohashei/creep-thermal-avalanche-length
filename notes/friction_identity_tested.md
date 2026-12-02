# The friction identity: a direct test of its hypothesis

25–26 November 2026. Written by Claude. A companion to `proposals_worked.md` Section 2. Each statement is marked **exact**, **proved**, **derived** (here, checked by nobody else), **numerical**, **argued** or **open**, as in the archive.

Nobody has checked this note.

**What I read for this.** `code/alltools/README.txt`, `tworeso.py`, `droplet3.c` (its usage and output only), `nucleus_locality.md` 3.2, and my own Section 2 of `proposals_worked.md`. Nothing else was reread.

## 0. Summary

**Step 5 is still a conjecture.** What this adds is a direct measurement of the one statement it was reduced to.

The reduction (`proposals_worked.md` 2.2): step 5, in the form that enters the friction, is equivalent to

> **(H)** as the well weakens, the force of the rule at resolution $\Gamma$ converges to a limit that depends on $\Gamma$.

By the friction identity, $-\partial f/\partial\Gamma=\varphi_m(\Gamma)$, the friction sum $\frac1{NW}\sum_{\rm activated}S_i/S_i^\ddagger$. So (H) says: **$\varphi_m$ does not go to zero as $m\to0$.** If nuclei grew with the avalanche as $\ell^{2-z}$, it would fall as $L_m^{-0.57}$.

| | What was run | Result | Level |
|---|---|---|---|
| A | The exact rule on a ring with random-field disorder, resolution 1, six well strengths | $\varphi_m$ **rises** from 0.41 to 0.60 as $L_m$ goes from 1.6 to 4.5 sites, then is **flat**: $0.599\pm0.019$, $0.619\pm0.013$, $0.607\pm0.020$ at $L_m=4.5$, 6.3, 8.9. Growth of nuclei as $L^{0.57}$ would give a ratio 0.68 over that last factor 2; measured $1.01\pm0.05$. | numerical |
| B | The same disorder at five resolutions, two well strengths | The difference of forces between $\Gamma=0.8$ and 1.2 is 0.228 at $m^2=0.02$ and 0.251 at $m^2=0.005$. **It does not shrink when the well is four times weaker; it grows by 10 %.** | numerical |
| C | The identity over a finite range of $\Gamma$ | The difference of forces is the integral of the friction sum to 0.5 % and 1.0 % (random field). So jumps of the force at rearrangements carry nothing measurable, and the floor of 2.2 holds as an equality. | numerical |
| D | Brownian forces, four well strengths | Flat within 10 % from $L_m=1.6$ to 4.5: 0.370, 0.328, 0.381, 0.371, each $\pm0.02$ to 0.04. Few events; the weakest stored well is not usable. | numerical |
| F | Wider nuclei (added after the first version of this note): the multi-scale search at $c=1.6$, six well strengths, windows of 4, 5 and 6 | Nuclei span about four sites. The friction sum is $0.343\pm0.015$, $0.339\pm0.010$, $0.371\pm0.016$, $0.354\pm0.019$ at $L_m=11$, 16, 23, 32: **flat**, where $L^{-0.57}$ would give a fall to 0.55 of the first. The window of the search is not converged for the nucleus, but its effect on the force is the same at two well strengths. | numerical |
| E | A one-sided form of (H) | The force at resolution $\Gamma$ is at most that of the rule restricted to single-site escapes. So (H) holds on windows that start at $\Gamma=0$ whenever softening single-site thresholds lowers the depinning force. The open part is a window away from zero. | derived |

**How far this goes.** Nuclei of two sites with the exact search (wells of 1.6 to 8.9 sites, avalanches up to 85 nucleus volumes on average), and of about four sites with the multi-scale search (wells of 5.7 to 32 sites, avalanches up to 270 nucleus volumes). Within that, (H) holds and the friction sum has converged. Wider nuclei than that are out of reach of these codes in a session.

## 1. What is tested

For the rule at resolution $\Gamma$ in a well $m^2$ (**exact**, `sandwich_attempt.md`; checked to 0.05 % at $\delta\Gamma=0.002$ in `nucleus_locality.md` 3.2):

$$-\frac{\partial f}{\partial\Gamma}\Big|_m=\varphi_m(\Gamma)=\frac1{NW}\sum_{\rm activated}\frac{S_i}{S_i^\ddagger}=\big(\text{activated share of the advance}\big)\times\big\langle1/S^\ddagger\big\rangle_S ,$$

where $\langle\cdot\rangle_S$ weights each activated avalanche by its size. Integrated: $f(\Gamma_1,m)-f(\Gamma_2,m)=\int\varphi_m\,d\Gamma$ when the force has no jumps in $\Gamma$.

- The size weighting puts the largest avalanches in charge. So $\varphi_m$ is the inverse nucleus volume **of the avalanches at the scale of the well**.
- (H) needs no saddle search to state: it is a property of forces. To run the rule one still needs the search.

**The code.** `droplet3.c` of `code/alltools`, unchanged except for one compile-time option that replaces the Brownian force by an independent Gaussian force in every grid cell (r.m.s. 1.58, the random-field ring of `proposals_worked.md` Section 5). The unchanged build reproduces the first 2000 events of the stored `tr_a.out`. Ring, $c=0.2$, grid 0.2; windows of 5 sites on a ring of 32 for the scan, of 4 on a ring of 16 for the two-resolution runs, as in the archive.

## 2. The friction sum against the well strength

Random field, $\Gamma=1$, ring of 32, window 5, seed 61. The first tenth of each run is dropped. Errors: bootstrap over 20 blocks of events.

| $m^2$ | $L_m$ | activated events | mean avalanche | activated share | $\langle1/S^\ddagger\rangle_S$ | $\varphi_m$ |
|---|---|---|---|---|---|---|
| 0.08 | 1.6 | 4363 | 13.9 | 0.821 | $0.505\pm0.009$ | $0.415\pm0.008$ |
| 0.04 | 2.2 | 5282 | 22.5 | 0.911 | $0.561\pm0.013$ | $0.511\pm0.011$ |
| 0.02 | 3.2 | 9231 | 39.5 | 0.959 | $0.559\pm0.011$ | $0.536\pm0.011$ |
| 0.01 | 4.5 | 4872 | 68.9 | 0.978 | $0.612\pm0.019$ | $0.599\pm0.019$ |
| 0.005 | 6.3 | 3519 | 128 | 0.989 | $0.626\pm0.013$ | $0.619\pm0.013$ |
| 0.0025 | 8.9 | 2512 | 242 | 0.994 | $0.611\pm0.020$ | $0.607\pm0.020$ |

(The row at 0.02 is the run of `proposals_worked.md` Section 5. A ring of 16 gives $0.543\pm0.006$ there and $0.597\pm0.015$ at 0.005.)

- **$\varphi_m$ rises, then is flat.** From $L_m=1.6$ to 8.9 it grows by a factor 1.46. Growth of nuclei as $L^{0.57}$ would give 0.37.
- Half of the rise at strong wells is the activated share: there a fifth of the motion is carried by reversible steps.
- **The last three points agree within their errors.** Between $L_m=4.5$ and 8.9: ratio $1.01\pm0.05$, against 0.68.
- **The larger avalanches do not have larger nuclei.** Splitting the activated motion into the half carried by the larger avalanches and the half carried by the smaller: $\langle1/S^\ddagger\rangle_S$ is 0.644 against 0.580 at $m^2=0.01$, 0.649 against 0.603 at 0.005, 0.650 against 0.571 at 0.0025. If anything the larger ones have the smaller nuclei.
- The unweighted mean nucleus volume goes from 3.09 to 2.84 over the scan.

## 3. The forces at two resolutions

Same disorder (seed 61), ring of 16, window 4, $\Gamma=0.8$, 0.9, 1.0, 1.1, 1.2. The force is taken over the range of well positions common to the five runs, as in `tworeso.py`.

**Random field:**

| $\Gamma$ | force, $m^2=0.02$ | $\varphi$ | force, $m^2=0.005$ | $\varphi$ |
|---|---|---|---|---|
| 0.8 | 0.4329 | 0.920 | 0.5469 | 1.034 |
| 0.9 | 0.3541 | 0.682 | 0.4581 | 0.735 |
| 1.0 | 0.2928 | 0.554 | 0.3901 | 0.612 |
| 1.1 | 0.2438 | 0.426 | 0.3372 | 0.472 |
| 1.2 | 0.2053 | 0.335 | 0.2957 | 0.373 |
| $f(0.8)-f(1.2)$ | **0.2276** | | **0.2511** | |
| $\int\varphi\,d\Gamma$ (Simpson) | 0.2266 | | 0.2487 | |
| ratio | 1.005 | | 1.010 | |

- **(H) read from forces alone.** The drop of the force across the window is 0.228 at $L_m=3.2$ and 0.251 at $L_m=6.3$. It does not vanish with the well; it grows by 10 %.
- **The force itself is still moving with the well** (0.293 to 0.390 at $\Gamma=1$), but by nearly the same amount at every $\Gamma$: 0.114 at $\Gamma=0.8$, 0.090 at 1.2. The dependence on $\Gamma$ is the part that has converged.
- **The identity holds over a finite range,** to 0.5 % and 1.0 %, while the force changes by a factor 2 and the number of activated events by 11 to 23 %. So rearrangements move the force continuously. The inequality of `proposals_worked.md` 2.1 is an equality to this accuracy, and the floor F2 stands as written.

**Brownian forces**, $m^2=0.02$ (the middle run is the stored `tr_a.out`): the force drops by 0.1621 and the Simpson integral is 0.1673, ratio 0.969. The five values of $\varphi$ are 0.463, 0.452, 0.403, 0.397, 0.354: jagged, because a few very large avalanches carry the sum (1160 to 1320 activated events against 5500 to 7100 for the random field). For the exact rule the ratio cannot be below 1. I read the 3 % as the error of a five-point rule on a rough function; I cannot exclude a contribution from the window of 4 sites, which makes the search approximate.

**Brownian forces, the scan in the well** ($\Gamma=1$, ring of 32, window 5; the row at 0.02 is the stored `rA_N32_W5.out`):

| $m^2$ | $L_m$ | activated events | mean avalanche | $\varphi_m$ | advance over the window / travel of the well |
|---|---|---|---|---|---|
| 0.08 | 1.6 | 439 | 57 | $0.370\pm0.021$ | 1.03 |
| 0.04 | 2.2 | 517 | 104 | $0.328\pm0.036$ | 0.91 |
| 0.02 | 3.2 | 1426 | 203 | $0.381\pm0.024$ | 0.97 |
| 0.01 | 4.5 | 532 | 341 | $0.371\pm0.027$ | 0.78 |

- Flat within the errors: last over first is $1.00\pm0.09$, against 0.55 for $L^{-0.57}$.
- The errors are 6 to 11 % because the avalanches are ten times larger than in the random field and the size-weighted sum rests on a few of them.
- The stored ring of 16 at $m^2=0.005$ gives $0.281\pm0.046$ from 409 events, with the advance at 0.53 of the well's travel. That window is not stationary and I do not use it.

## 4. Wider nuclei: the multi-scale search

**The code.** `ms.c` with the same one-line random-field option (`msrf.c`). The force per grid cell is scaled as $h^{-1/2}$, so the continuum strength is that of Sections 2 and 3. With one scale and unit steps it is the exact search: on the ring of 16 of Section 3 it gives the same type, position and size in 3000 of 3000 events and the same activation volume in 1473 of 1473 activated ones.

**Runs.** $c=1.6$, grid 0.05, hats of half-width 1, 2, 4 raised by 0.2, windows of 5 hats, $\Gamma=1$, seed 212. Each run was stopped by a time limit of 4 to 10 minutes. Analysis as in Section 2 (`ana_ms.py`).

| $m^2$ | $L_m$ | ring | activated events | mean avalanche | span of the saddle | $\langle S^\ddagger\rangle$ | activated share | $\langle1/S^\ddagger\rangle_S$ | $\varphi_m$ |
|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 5.7 | 32 | 1707 | 34 | 3.73 | 2.78 | 0.628 | $0.506\pm0.018$ | $0.318\pm0.010$ |
| 0.025 | 8.0 | 32 | 1826 | 60 | 3.83 | 2.87 | 0.663 | $0.463\pm0.010$ | $0.306\pm0.008$ |
| 0.0125 | 11.3 | 32 | 1710 | 104 | 3.82 | 2.82 | 0.695 | $0.494\pm0.015$ | $0.343\pm0.015$ |
| 0.00625 | 16.0 | 64 | 1360 | 201 | 3.76 | 2.82 | 0.712 | $0.476\pm0.014$ | $0.339\pm0.010$ |
| 0.003125 | 22.6 | 64 | 1029 | 386 | 3.78 | 2.77 | 0.725 | $0.513\pm0.020$ | $0.371\pm0.016$ |
| 0.0015625 | 32.0 | 128 | 570 | 740 | 3.72 | 2.73 | 0.762 | $0.465\pm0.022$ | $0.354\pm0.019$ |

(Span: sites displaced by more than a tenth of the largest displacement in the saddle. At $c=0.2$ it is 2.1.)

- **The friction sum does not fall.** Over the factor 5.6 in $L_m$ it goes from 0.318 to 0.354, a ratio 1.11; $L^{-0.57}$ would give 0.37. The four weakest wells agree within their errors; 32 against 16 is $1.04\pm0.07$, against 0.67.
- **$\langle1/S^\ddagger\rangle_S$ has no trend** (0.46 to 0.51). The slow rise of $\varphi_m$ is the activated share, 0.63 to 0.76.
- **The nucleus does not grow with the avalanche.** In the two weakest wells the mean $S^\ddagger$, in units of its overall mean, is 1.00, 1.04, 1.00, 1.02, 1.01 for avalanches of 3 to 10, 10 to 30, 30 to 100, 100 to 300 and above 300 nucleus volumes (errors 0.03).
- **A second disorder seed** (213) gives $0.344\pm0.015$ at $L_m=11.3$ and $0.338\pm0.017$ at 16, against 0.343 and 0.339.
- The activated share is lower than at $c=0.2$ (0.96 to 0.99). On the finer grid more of the advance is in steps that need no activation. **Argued**; I did not look into it.

**The window, which is the weak point.** 1694 of the 1710 triggers at $m^2=0.0125$ fired at the finest scale, hats of one site. On this rough landscape the coarser hats almost never find the exit. So the search acts as an exact search in a window of five sites, and a rule restricted to a window cannot show a nucleus wider than the window. What decides is convergence in the window. Same disorder, windows of 4, 5 and 6 (`ana_window.py`):

| | window 4 | 5 | 6 |
|---|---|---|---|
| $L_m=11.3$: mean $S^\ddagger$ | 2.41 | 2.80 | 3.05 |
| share of saddles as wide as the window | 0.50 | 0.34 | 0.21 |
| force, change from the window before | | $-0.0277$ | $-0.0084$ |
| $L_m=22.6$: mean $S^\ddagger$ | 2.36 | 2.75 | 3.01 |
| share of saddles as wide as the window | 0.46 | 0.30 | 0.19 |
| force, change from the window before | | $-0.0251$ | $-0.0104$ |

- **The nucleus is not converged in the window.** Its volume still grows by 9 % from 5 to 6, and a fifth of the saddles reach the edge of a window of 6. The increments shrink by about 0.65 per site, which points to a converged volume near 3.5 and a span of 4 to 5.
- **The force nearly is.** Going from 5 to 6 lowers it by 0.008 to 0.010, as much as raising $\Gamma$ by 0.03. The step before was two to three times larger.
- **The dependence on the window is the same at the two well strengths.** At each window the nucleus is no larger at the weaker well (2.36 against 2.41, 2.75 against 2.80, 3.01 against 3.05), and the force moves by the same amount within the scatter of the two halves of the range ($-0.025$ against $-0.028$; $-0.010$ against $-0.008$). So the window is not hiding a dependence on the well. That is the statement (H) needs.
- With a window of 6, $\varphi=0.351\pm0.025$ at $L_m=11.3$, against $0.343\pm0.015$ with 5.

**$c=6.4$.** One probe of 75 seconds (grid 0.025, ring of 64): 45 activated events, span 5.4 sites, triggers shared between hats of one and two sites. At that rate a usable scan needs hours. Not run.

## 5. A one-sided form of (H)

**Statement (derived).** Let $f_1(\Gamma,m)$ be the force of the rule in which only single-site escapes with barrier at most $\Gamma$ are allowed. Then

$$f(\Gamma,m)\ \le\ f_1(\Gamma,m)\ \le\ f(0,m)=f_c(m).$$

*Argument.* A state at rest for the full rule is at rest for the restricted one. For forward single-site moves the configurations at rest ahead of a given one are closed under the site-wise minimum (pulling the neighbours back raises every forward barrier of a site), so the restricted rule has a smallest state ahead, and it is not ahead of the full rule's. By induction along the well the restricted state stays behind, so its force is the larger. The second inequality is the same argument with no escapes.

- The restricted rule is a zero-temperature threshold model with softened thresholds. If its depinning force $f_{c,1}(\Gamma)$ is below $f_c$, then $f_\infty(0)-f_\infty(\Gamma)\ge f_c-f_{c,1}(\Gamma)>0$: **(H) holds on $[0,\Gamma]$.** For the cusp chain $f_c-f_{c,1}=\kappa\sqrt{2G_0\Gamma}$ in the single-site range, where Theorem 1 gives equality.
- It does not give (H) on a window $[\Gamma_1,\Gamma_2]$ away from zero. The average of $\varphi_m$ over $[0,\Gamma]$ can be carried by small resolutions, where nuclei are single sites. That is why Sections 2 to 4 measure at $\Gamma$ near 1, where nuclei have two to four sites.
- I rely on the lattice property of Theorem A for the full rule, which I did not reread.

## 6. What this does to step 5

| | Before | Now |
|---|---|---|
| (H) | stated; two stored numbers bore on it | measured: friction sum flat within 5 % over the last factor 2 in $L_m$ (two-site nuclei) and within 9 % over the last factor 3 (four-site nuclei); drop of the force across a window of $\Gamma$ grows 10 % for a well four times weaker |
| identity over a finite range of $\Gamma$ | inequality exact, equality at $\delta\Gamma=0.002$ | equality to 0.5 to 1 % over $\Delta\Gamma=0.4$ |
| (H) from $\Gamma=0$ | — | follows from a comparison with single-site escapes |
| step 5 for every avalanche, wide nuclei, random bond | conjecture | unchanged |

**Why it is not more.** The alternative needs room to show itself: a nucleus that grows as a power of the avalanche starts from the natural nucleus, two to four sites here, and the wells reach four to eight times its span. A fall as $L_m^{-0.57}$ over the measured factor 5.6 in $L_m$ would be a factor 2.7; it is excluded in both sets of runs. A fall that sets in only beyond some larger scale is not. And for the four-site nuclei the search window is not converged.

**What would extend it.**

1. Windows of 7 and 8 at $c=1.6$, to converge the nucleus. Each added site costs a factor 2 to 3 in time. And $c=6.4$, which needs hours.
2. The same scan with a short-range potential (random bond).
3. For Brownian forces, ten times the events and longer windows: the size-weighted sum is carried by a few avalanches.

## 7. Errors and limits

- One disorder seed throughout, except two wells of Section 4. The errors are within one realisation.
- Windows of 4 and 5 sites. Nuclei wider than the window are missed; at $c=0.2$ the archive found the window converged (`droplet_brownian.md`), and I did not recheck for the random field beyond ring size.
- The run at $\Gamma=1.2$, $m^2=0.005$ hit its time limit at 8400 events; the common range is set by it.
- The well-strength runs were stopped by time limits, so the weaker wells have fewer events.
- I proposed the multi-scale code as reaching nuclei 4 to 7 sites wide. For the random field it reached about 4, and its coarse scales turned out to be idle, so it is a window search. I had also expected a missed exit to matter little for (H); Section 4 tests that instead of assuming it.
- Section 5 is an argument, not a proof.
- For Brownian forces the windows are too short at the weaker wells: the advance over the window is 0.78 of the well's travel at $m^2=0.01$. The block errors do not include that.

## Files

- `friction_identity_tested.md`: this note.
- `code/hyp/`: `droplet3rf.c` (the one-line option), `jobsA.sh`, `jobsB.sh`, `jobsC.sh`, event files `A_*`, `B_*`, `C_*`, `ana_hyp.py`, `ana_hyp.out`.
- `code/msrf/`: `msrf.c`, job scripts, event files `s16_*` (scan), `u16_*` (second seed), `w4_*`, `w6_*` (windows), `ana_ms.py`, `ana_window.py` and their outputs.

Nothing in the archive or in the earlier notes is changed.
