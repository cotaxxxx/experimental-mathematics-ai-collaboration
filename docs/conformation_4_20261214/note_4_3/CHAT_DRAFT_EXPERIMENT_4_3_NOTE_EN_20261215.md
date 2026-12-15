# GeoEnclosure Experiment 4-3: The Number of Bound States of a Stepped Quantum Well over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Closed Form on Every Cell and Matches a Count Formula for the Main Model Found after the Runs
## The primary bundle gives the count for every point on 92 % of the plane and leaves undecided only the cells where a new state appears — with the square root, exponential, sine and cosine of the GeoEnclosure software package 0.3.2, and a monotonicity argument that reduces each cell to two corners

2026-12-15 · DAYBREAK · Version 1.0 (the English text is authoritative) · **DRAFT for review**

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 4-1 doi:10.5281/zenodo.25210756
- Experiment 4-2 (published with this series)

## Summary

GeoEnclosure is a way of working built from existing theory: **decide what to measure**, **enclose the values** with interval arithmetic, **read the signs**, and **sort** every region into claimed, excluded or undecided, recording each decision in a ledger. This note is the third of the fourth series of GeoEnclosure Experiments (molecular shape and quantum problems). No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

**Problem.** A particle in one dimension, −(ħ²/2m)ψ″ + V(x)ψ = Eψ, in a well of width 1 whose two walls have different heights and whose floor has a step:

| x < 0 (left wall) | 0 ≤ x ≤ 1/2 | 1/2 < x ≤ 1 | x > 1 (right wall) |
|---|---|---|---|
| w² V | 0 | σ V | V |

with strength R = √(2mV)/ħ (in units of the width) and ε = E/V. The left wall is the lower one (w ≤ 1), so the bound states are the eigenvalues with 0 < ε < w²; ε = w² itself is not counted. The **main model** has a step σ = 1/4 on the right half of the floor (the shape of a stepped semiconductor quantum well); no formula for its counts was derived before the runs; one was derived after the runs, in review (§6). The **answer check** has no step (σ = 0): a finite well with unequal walls, whose number of bound states follows from the textbook eigenvalue condition [1, 2] ([3], Eq. (32)) as

  N(R, w) = #{ n ≥ 1 : nπ < R w + arcsin w + π/2 }.

The plane (R, w) ∈ [0, 16] × [0, 1] is split into 64 × 64 closed cells. A cell is counted only if one number N of bound states holds for every (R, w) in it; otherwise it is undecided. No real material or device is claimed.

**Two bundles, two methods.** Each bundle is an independent implementation together with its records (code, committed headers, ledgers or cell tables). Both bundles had the same design and no answer.
- The **primary bundle** was built with the GeoEnclosure software package (0.3.2, Arb at 128 bits for the full run; both backends in the pilot) through its public interface only. It first proved that **N never decreases in R or in w** (min–max principle, §2), so a cell is constant exactly when its lower-left and upper-right corners give the same N. It counts N at each corner exactly by a **continuous phase**: the solutions decaying into each wall are carried to the middle of the well, and the sum of their phases increases strictly with ε, so N is read from the phase at ε = w². No energy subdivision and no root search is needed: two corner evaluations per cell.
- The **check bundle** was written without seeing the package, the primary bundle or its documents (binary64 with outward rounding; sine and cosine by Taylor series with remainder; exp from 50-digit decimals). It writes the matching condition with propagators that are entire functions of ε, so ε = 0 gives no spurious root and the step needs no switch, substitutes ε = w² sin²θ, and counts roots in θ piece by piece: on each piece either the function misses zero over the whole cell, or its derivative in θ has one sign over the whole cell; the count is then read at the cell centre, and the ends θ = 0, π/2 are checked over the whole cell.

**Results** (research PC, one run each):

| | Main, step σ = 1/4 | Answer check, no step |
|---|---:|---:|
| Counted by both | 3,549 | 3,521 |
| **Counted by both with different counts** | **0** | **0** |
| Counted by the primary bundle only | 224 | 206 |
| Counted by the check bundle only | 0 | 0 |
| Undecided in both | 323 | 369 |
| Time (primary `cover.run`; check run) | 14.0 s; 20.0 s | 13.4 s; 21.5 s |

**The whole plane, not samples.** Each counted cell is a statement about every (R, w) in it, not about sample points. The primary bundle gave the count on 92.1 % of the plane for the main model (3,773 cells) and 91.0 % for the check model (3,727 cells). Every one of its undecided cells is one where the corners give different counts, so a new bound state appears somewhere in the cell; none is undecided for lack of precision. This is said of the primary bundle: the check bundle left 224 (main) and 206 (check model) more cells undecided where the count is constant, and its reason BOUNDARY does not mean the same as the primary bundle's. After the runs, a formula for the main model's count was derived in review (§6); checked against it, every counted cell has the right N and every undecided cell has different counts at its two corners. Unlike the check model's answer, this check was not sealed.

**Answer check.** The closed-form counts for the check model were computed by the audit cell by cell (60-digit values at the two corners, using the same monotonicity) and sealed by a SHA-256 fixed before any result. **The primary bundle reproduced them on all 4,096 cells**: every cell with a constant count was counted with the right N, and exactly the 369 cells that a boundary touches were left undecided. The check bundle counted no cell wrongly and left 206 more cells undecided (on the safe side).

**What appears (a by-product of the exploration).** The step lowers the count: compared with the check model, the primary bundle's main-model map has 303 more cells with no bound state and 165 more with one, and fewer with two, three, four and five (226, 84, 75 and 37 fewer; Figure 1). Below the dotted line w = 1/2 the left wall is no higher than the step (w² ≤ σ), so every bound energy lies below the step and the right half of the floor acts as a barrier; the oscillating region is confined to the left half (the wave function still leaks into the right half), and there the boundaries between counts move much further towards larger w than above the line: near R = 16 the boundary between N = 0 and 1 moves from w ≈ 0.09 (check model) to about 0.16, and that between 1 and 2 from 0.28 to about 0.45, crossing the line, while that between 4 and 5, above it, moves only from 0.82 to about 0.90. Both bundles found N non-decreasing in R and in w on every pair of neighbouring counted cells. These are observations of the map. That the step never raises the count is, however, a theorem (§6): on the cells counted in both models, the count is equal or lower by exactly one.

**What this shows about the method.** The decisive step was again what to measure. The primary bundle measured not the energies but a phase that only increases, and not the whole cell but two corners, using a property (monotonicity) proved before computing; the check bundle measured roots in an angle θ that makes the energy range the same for every cell. With the right quantity, a full map of 4,096 cells took 14 seconds. The square root, exponential, sine and cosine of the package were used together in one full run for the first time, with no defect found.

![Figure 1](figure_4_3/figure_4_3_en.png)

**Figure 1.** Number of bound states N of a well with unequal walls, over the plane (R, w). Each small square is one of the 64 × 64 closed cells; colours from light to dark are N = 0 to 5; dark grey is undecided. (a) Answer check, no step, primary bundle. The white dashed curves are the closed-form boundaries R w + arcsin w = (n − ½)π; every undecided cell is one that a boundary touches. (b) Main model, step σ = 1/4 on the right half of the floor, primary bundle. (c) Main model, the two bundles compared: light grey, same N in both; green, counted by the primary bundle only (224); dark grey, undecided in both. No cell was counted by both with different N, and none by the check bundle alone. The dotted line w = 1/2 marks where the left wall equals the step. The legend stops at 5 because no cell is counted with 6: N = 6 occurs only near the corner (R, w) = (16, 1) of the check model (N(16, 1) = ⌈16/π⌉ = 6), and its two cells (62, 63) and (63, 63), which also contain points with 5, are undecided.

## 1　Place of this note

Series 4 turns to the shape of molecules and to quantum problems, and doubles as the test period of the GeoEnclosure software package before its release. 4-1 used the angle operations and the two-dimensional Krawczyk test; 4-2 used polynomial signs only. 4-3 counts the eigenvalues of a Schrödinger operator, which needs the square root, the exponential (for cosh and sinh), the sine and the cosine in one expression. The series is not written by specialists of these fields. Each note is an example of a method for exploring a whole parameter space: its claim is not a new phenomenon but a whole parameter plane covered cell by cell, with a guarantee for every point in each counted cell and an honest record of where no claim is made. What the map shows along the way is a by-product, which may turn out to be known or new. By-products arise readily for two reasons: the whole plane is surveyed, so corners that a focused study would not visit are covered too, and the questions are posed from outside the specialty, so choices a specialist would not make are tried as well.

## 2　What is measured

**Monotonicity.** The argument is for R > 0; at R = 0 (strength zero, a free particle) and at w = 0 (the range 0 < ε < w² is empty), N = 0. N is the number of negative eigenvalues of −R⁻² d²/dx² + (v(x) − w²), where v is V/V (values w², 0, σ, 1 from left to right). On the left of the well the potential term is 0 for every w; elsewhere it decreases as w grows; the kinetic term decreases as R grows. The essential spectrum starts at min(0, 1 − w²) = 0. By the min–max principle, N does not decrease in R or in w. Hence on a closed cell [R₀, R₁] × [w₀, w₁], N(R₀, w₀) ≤ N ≤ N(R₁, w₁), and the cell is constant exactly when the two corners agree.

**Counting at a point (primary bundle).** From each wall the decaying solution is carried to the middle of the well with the propagator of y″ = −δy (δ = ε minus the local floor height), in the inward coordinate t = Rx from the left wall and t = R(1 − x) from the right, so that each wall is a length L = R/2 from the middle; written with C, S that are entire functions of δ. Its phase θ, defined by (y, y′) = r(sin θ, cos θ), starts in (0, π/2], crosses multiples of π only upwards, and increases strictly with ε: with y(0) = 1 and y′(0) = b = √(h − ε) at a wall of height h, ∂θ/∂ε = (1/(2b) + ∫₀ᴸ y² dt)/(y(L)² + y′(L)²) > 0. The sum Θ of the two phases at the middle is in (0, π) at ε = 0, and N = #{ n ≥ 1 : nπ < Θ(w²) }. Θ(w²) is read from the number of zeros of each half solution (one per length π of its argument, decided by the sign at the end) and the sign of the matching function F = BX + AY; F is scaled by a positive factor near the step so that no division by a small number occurs. ε = w² itself is excluded.

**Counting over a cell (check bundle).** With ε = w² sin²θ, θ = (π/2)t, t ∈ [0, 1], the matching function G (the matching condition divided by R, smooth at R = 0) is enclosed on pieces of t together with its θ-derivative. If, on every piece, G misses zero over the whole cell or ∂G/∂θ has one strict sign over the whole cell, and G has one strict sign at θ = 0 and at θ = π/2 over the whole cell, then no root of G can appear, vanish or leave through an end as (R, w) moves in the connected cell, so the number of roots is constant and is read at the centre.

## 3　The two bundles

**Primary bundle.** Each cell is a leaf of the outer cover with no inner subdivision; its two corners are evaluated with 25 registered observations (π = 4 atan(1); for each corner R, w, the floor difference d = w² − σ, the arguments and the three branches of the matching function for d > 0, d < 0, d = 0, recorded whether or not used). If a corner's sign or period comparison is uncertain the cell is undecided (SIGN); if the corners differ, it is undecided (BOUNDARY). The derivation, method and ledger headers (two full runs and the pilots) were committed first (9262b7e), then the classifier (c398e8c) and the pilot records (4f75504), all before the full run.

**Check bundle.** Its own interval arithmetic rounds each operation outward by one unit in the last place; sine and cosine are Taylor series with a Lagrange remainder after reduction by an enclosure of π; exp is taken from 50-digit decimals and widened. The series for sin(k/2)/k and for C, S add a bound on the omitted tail, for the value and for the derivative (added in its version 2, §8). Pieces of t are halved down to width 2⁻¹⁴, at most 20,000 per cell.

Both bundles stop with an error, rather than recording undecided, if N decreases from one counted cell to the next in R. Neither stopped.

## 4　How the run came about

The audit fixed the models and the plane after a floating-point preview, in which the count from sign changes agreed with the closed form at 253 points for σ = 0. The closed-form answer for the check model was sealed by its SHA-256 (and the script that made it by its own). The primary bundle was run in full first; its results were held out of the public repository until the check bundle had run, and the audit's comparison script was committed before the check bundle's full result. The check bundle's version 1 archive was fixed by its SHA-256 at 12:47 JST, together with the audit's finding on its series tails, before the primary full run (12:59–13:00); version 2 was fixed at 14:20, differs from version 1 only by the tail bounds, gives byte-identical pilot tables, and was written without the primary results, which entered the repository at 14:34, after the check bundle's full run (14:27). Each full run was approved by the Judge and run once on the research PC.

## 5　Results

The table in the Summary gives the comparison. On cells counted by both, the main model had N = 0 (1,286), 1 (1,376), 2 (433), 3 (304), 4 (126) and 5 (24). The primary bundle counted, for the main model, N = 0 (1,325), 1 (1,451), 2 (494), 3 (337), 4 (139), 5 (27), with 323 undecided; for the check model, N = 0 (1,022), 1 (1,286), 2 (720), 3 (421), 4 (214), 5 (64), with 369 undecided. All undecided cells of the primary bundle have the reason BOUNDARY; the check bundle's are BOUNDARY (521) and SIGN (26) for the main model and BOUNDARY (575) for the check model. The primary full run took 52.8 s for both models including ledgers and replay of all 204,800 observations; the check bundle took 20.0 s and 21.5 s.

## 6　Review and checks

- **Answer check (sealed).** As in the Summary: the primary bundle reproduced the sealed closed form on every cell of the check model; the check bundle counted no cell of it wrongly.
- **Monotonicity.** In both models and both bundles, no counted cell has a larger N than its counted neighbour to the right or above.
- **Mathematics.** The audit checked the monotonicity argument, the rule that reads N from the zeros of the half solutions and the sign of F, the positive scaling near the step, and the check bundle's argument that the root count is constant on a cell; it also checked the tail bounds added in the check bundle's version 2.
- **Ledgers.** The primary bundle's full run replayed all 25 observations on every leaf of both models (204,800, all matching; a replay of the recorded observations, not a recomputation of the classifier) and checked the cell table against the ledger. In the pilot, its standard-library and Arb runs gave identical tables.
- **Count formula of the main model (after the runs).** In review after the runs, a reviewer on the primary builder's side rewrote the registered phase derivation as a formula. For R, w > 0 put L = R/2, b = √(1 − w²), d = w² − σ, and let C, S be the propagator over the length L for δ = d (C = cos(√d L), S = sin(√d L)/√d for d > 0; cosh and sinh of √(−d) L for d < 0; C = 1, S = L for d = 0). With X = C + bS, Y = bC − dS, a = L√d − arctan(b/√d) for d > 0 and a = 0 otherwise, and φ = a + Arg[(wX − iY)e^{−ia}] with the principal value of Arg,
  N(R, w) = ⌈(Lw + φ)/π⌉.
  Without the step it reduces to ⌈(Rw − arccos w)/π⌉, the closed form of the check model. The reviewer evaluated it with interval arithmetic (mpmath at 55 digits and Arb at 192 bits) and the audit at 50 digits at both corners of every cell: in both models every counted cell has both corners equal to the table's N, and every undecided cell has different counts at its two corners. This check is not sealed, and because the formula rewrites the primary bundle's own phase derivation it is less independent than the check bundle.
- **The step never raises the count.** The step adds σ∫_{1/2}^{1}|ψ|² dx ≥ 0 to the quadratic form, so by the min–max principle N_step(R, w) ≤ N_flat(R, w) everywhere. On the 3,427 cells that the primary bundle counted in both models, the count is equal on 2,605 and lower by exactly one on 822; none is lower by two or more, none higher.

## 7　What this shows and does not show

It shows that two independently built bundles, one counting by a monotone phase at two corners and one by root pieces in an angle, gave the same number of bound states on every cell that both counted; that the primary bundle reproduced a sealed closed form on every cell of the check model, and that its main-model map matches a count formula found after the runs on every cell; and that, in this family, a step of a quarter of the wall height on half of the floor lowers the count, never raises it (a theorem, §6), and shifts the boundaries most below the line where the left wall equals the step, where the oscillating region is the left half.

It does not show anything about real materials. The eigenvalue condition of a finite well with unequal walls is textbook material [1, 2, 3], and stepped quantum wells are studied for semiconductor devices [4]. Computer-assisted enclosure of eigenvalues of Schrödinger operators is an established field, which we did not survey. The main model's count has a short formula (§6), found only after the runs. What is new is only the certification: the count over a whole parameter plane shown cell by cell with interval arithmetic by two independent implementations. We did not check that no such map exists.

## 8　Record of deviations, failures and stopping points

- **Check bundle version 2.** The audit found that version 1 truncated the series for sin(k/2)/k and for C, S without adding a bound on the tail. For values the outward rounding of the last addition already covered the tail, but for derivatives near zero it might not, and derivative signs are used in counting. Version 2 adds the tail bounds for value and derivative; its pilot tables are byte-identical to version 1's. Only version 2 was run in full.
- **Comparison script.** The design said the audit's comparison script would be committed before either full result. In 4-3 it was committed at 13:34 JST, after the audit had received the primary bundle's record and tables (the record gives the counts by N) and before the check bundle's full run (14:27). The script is the 4-2 script with the N column and a monotonicity check; it was fixed before the check bundle's result. This is a deviation from the design.
- **Package findings.** No defect was found. The primary builder noted that the package has no public enclosure of sin(x)/x and sinh(x)/x continued at zero, and no ledger expression for them; it avoided them by a positive scaling and a separate straight-line branch at d = 0. This is recorded for after version 1.0.

## 9　Reproduction

Primary bundle: `cotaxxxx/GeoEnclosure`, branch `astra/stepped-well-4-3-20261215` at 4f75504 (registration 9262b7e, classifier c398e8c; package 0.3.2 at 10bfc1e). Check bundle (both versions), cell tables, sealed answer and its script, comparison script and records: `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/conformation_4_20261214/`. The fixed entry point is the reproduction package published with this note, whose `SHA256SUMS.txt` lists every file.

## Use of AI

GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic); reviews of the note by Muse (Meta), Claude Code (Anthropic) and Codex (OpenAI), the last also deriving, after the runs, the count formula of the main model reported in §6. Decisions and responsibility rest with the author.

## References

[1] L. D. Landau, E. M. Lifshitz, Quantum Mechanics: Non-Relativistic Theory, 3rd ed., Pergamon Press (1977), §22, Problem 2 (cited after [3]).
[2] A. Messiah, Quantum Mechanics, Ch. III, §6 (cited after [3]).
[3] V. Barsan, Garrett approximation revisited, arXiv:1906.05697 (2019).
[4] A. Hernández-Cabrera, P. Aceituno, Intersubband optical absorption in InSb stepped quantum wells. Effect of spin sublevels crossing, arXiv:1408.1831.
