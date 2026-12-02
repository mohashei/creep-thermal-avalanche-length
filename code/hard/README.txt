Code for hard_questions.md (28 November 2026).  Pure Python 3 (numpy for q2_seal.py and q6_cusp.py).
Run each as:  python3 -I <script> [arguments]      (each takes under a minute; q2_seal.py up to 50 s)

grid.py        tiny exact tools on a height grid: energy, step cost, basin (flood fill), rest, lowest escaping pass (minimax search).
               Heights are in grid steps; a system is given by its cell energies X[i][k], its bonds, and c_E/2.

q1_cor.py      Section 1.7.  Ring of 3, heights 0..4, 12 landscapes, 40 well positions: lattice property, B_q => q behind the state,
               the factorisation as a by-product, splitting of basins through a configuration at rest, nucleus below avalanche.
               output: q1_cor.out

q2_seal.py     Sections 2.6 and 4.2.  usage: q2_seal.py N box Gamma cE mean sE landscapes seed
               Sealing lemma (2.1), chain ratios (Lemma 2.2), measured height tail against the bound of Theorem 2.3
               (the script prints the bound for A=2, r=1; the note quotes the better choice found by q2_const.py),
               maximum principle for the front (Lemma 4.2).
               runs: a = "5 8 0.5 0.05 0.0 1.0 200000 3"; b = "6 8 1.0 0.3 0.3 1.0 60000 11"; c = "9 8 1.0 0.3 0.3 1.0 60000 13";
                     d = "3 8 1.0 0.3 0.3 1.0 30000 12".   outputs: q2_seal_a.out ... q2_seal_d.out
q2_const.py    Section 2.4.  usage: q2_const.py Gamma sE cE G_E.  Best (slab, slope, radius) and the constant 2/pi of Theorem 2.3.
               output: q2_const.out (four parameter sets)

q3_assoc.py    Section 3.  Two-valued cells, exhaustive over landscapes, exact fractions.  Two hand examples, a scan of a ring of 3
               with two cells per site (single-cell events), and 2 sites x 2 cells with all 168 increasing events.   output: q3_assoc.out

q4_nowall.py   Section 4.3.  The adversarial landscape: a strong block is crossed by the lowest pass.  Exact minimax search.
               output: q4_nowall.out

q6_cusp.py     Section 6.  Part 1: hop formula and Lemma 6.2 on random hops.  Part 2: small simulation of the cusp chain with
               memoryless spacings in the single-site range (conditional law of the margins, trigger rate, mean avalanche).
               Part 3: range of Theorem 6.3.     output: q6_cusp.out

Nothing here reads or runs anything from the archive.
