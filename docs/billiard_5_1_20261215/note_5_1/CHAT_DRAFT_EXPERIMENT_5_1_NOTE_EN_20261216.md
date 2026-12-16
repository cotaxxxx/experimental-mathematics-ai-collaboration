# GeoEnclosure Experiment 5-1: Bouncing-Ball Orbits of a Convex Billiard over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and Neither Overclaims against the Sealed Closed Form
## A small third-order distortion brings in inverse-hyperbolic orbits, a six-orbit corner and a wide wedge in which 176 cells are undecided in both bundles — counted with the width function, interval Newton and the sine, cosine, arctangent and square root of the GeoEnclosure software package 0.3.2

2026-12-16 · DAYBREAK · Version 1.0

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 4-1 doi:10.5281/zenodo.25210756
- Experiment 4-2 doi:10.5281/zenodo.25231482
- Experiment 4-3 doi:10.5281/zenodo.25281607

## Summary

GeoEnclosure is a way of working built from existing theory: **decide what to measure**, **enclose the values with interval arithmetic**, **read the signs**, and **sort** every region into claimed, excluded or undecided, recording every decision in a ledger. This note is the first report of the fifth series of GeoEnclosure Experiments (the classical side of quantum chaos). No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

**Problem.** A point particle moves freely inside a plane convex table and reflects at the wall. The table is

  r(φ) = 1 + a cos 2φ + b cos 4φ + c cos 3φ

in polar coordinates. A **bouncing-ball orbit** (period 2) runs back and forth along a chord that meets the wall at right angles at both ends (a double normal). With chord length L and radii of curvature R₁, R₂ at the ends, put g_k = 1 − L/R_k. We classify the linearized return map, whose trace is 4g₁g₂ − 2: the orbit is **elliptic** (linearly stable) if 0 < g₁g₂ < 1, **hyperbolic** (positive real multipliers) if g₁g₂ > 1 and **inverse hyperbolic** (negative real multipliers) if g₁g₂ < 0 — the same condition as the stability of a two-mirror optical resonator [5]. Nonlinear stability is not assessed [10]. The plane (a, b) ∈ [0, 1/10] × [−1/40, 1/40] is cut into 64 × 64 closed cells. A cell is **counted** only if, for every (a, b) in it, the table is strictly convex and the numbers of elliptic, hyperbolic and inverse-hyperbolic orbits form one triple (n_e, n_h, n_i), with no orbit at g₁g₂ = 0 or 1; otherwise it is undecided. **Main model** c = 1/50 (a three-fold distortion that breaks the central symmetry). **Answer check** c = 0: for a centrally symmetric table every bouncing-ball orbit passes through the centre, and the triple has a closed form: away from the lines |b| = a/4 and 9a − 33b = 1, it is (1, 1, 0) for |b| < a/4 and (2, 2, 0) for |b| > a/4, and a closed cell meeting either line is undecided (§2).

**Two bundles, two implementations of one quantity.** A bundle is an independent implementation together with its records (code, committed headers, ledgers or cell tables). Both bundles had the same design and no cell-by-cell answer; the design contains the closed form of the answer check, and the primary maker saw its two aggregate counts beforehand (§8). Both measured the **width** W(θ) of the table in the direction θ — the design named it as a check (§2) — so the quantity is shared; the implementations are not.
- The **primary bundle** used the GeoEnclosure software package 0.3.2 through its public interface only (stdlib backend at 128 bits for the full runs; both backends in the trials). It encloses W′ and W″ on bands of θ over a whole parameter box, groups the bands where W′ may vanish, proves that W′ is monotone on each group and reads the end signs, so that each group holds one zero of W′ or none for every parameter in the box; a zero at an end of [0, π/2] is one orbit, and an interior zero, with its mirror image, is two.
- The **check bundle** was written without seeing the package, the primary bundle or its documents (binary64 with outward rounding; its own sine and cosine). It counts at the centre of a cell with interval Newton, and over the whole cell shows that no orbit can appear, vanish or change type.

**Results** (research PC, one run each):

| | main c = 1/50 | answer check c = 0 |
|---|---:|---:|
| counted by both | 3,283 | 3,625 |
| **conflicts** | **0** | **0** |
| primary bundle: counted / undecided | 3,448 / 648 | 3,702 / 394 |
| check bundle: counted / undecided | 3,383 / 713 | 3,633 / 463 |
| n_h = n_e + n_i, n_h ≥ 1 violated | 0 in both | 0 in both |
| overclaims against the sealed answer | — | **0 in both** |

**Answer check.** The closed-form triples were computed by the audit cell by cell in exact rationals and sealed by a SHA-256 fixed before any result; 3,767 cells have a constant triple and 329 are touched by a boundary. **Neither bundle counted any cell wrongly.** The primary bundle counted 3,702 of the 3,767 (98.3 %), the check bundle 3,633 (96.4 %); every other cell was left undecided, on the safe side.

**What appears (a by-product of the exploration).** In the main model the answer check's boundary |b| = a/4 survives with a small bend (Figure 1b). Three triples appear that the answer check cannot have: (0, 2, 2), with two inverse-hyperbolic orbits, in a band along the top edge (55 cells in the primary bundle, 68 in the check bundle); (1, 2, 1) in the lower left corner (36 and 37); and (3, 3, 0), six bouncing-ball orbits, in the three cells (0, 31), (0, 32) and (1, 31) next to the origin (counted by the primary bundle; the check bundle leaves them undecided). In the lower right window 40 ≤ i < 64, 0 ≤ j < 32 (chosen after the runs), 245 cells are undecided in the primary bundle; 176 of them are undecided in both bundles and 69 are counted by the check bundle. A check added in review, in exact rational arithmetic and confirmed independently by the audit, shows that in the main model the vertical orbit never reaches g = 0: g < −1/200 on the whole plane, so the answer check's line 9a − 33b = 1 disappears. In the wedge g stays small and negative (in floating point at the 245 cell centres, from −0.21 to −0.007, with |g| < 0.05 at 216 of them), so g₁g₂ = g² is small but not zero; the horizontal orbit's boundary g₁g₂ = 1 passes through 36 of the cells (§6). These are observations of the map. The relation n_h = n_e + n_i ≥ 1 is not: it holds on every table of positive curvature whose orbits all have g₁g₂ ≠ 0, 1 (§2), and both bundles stopped if any counted cell broke it; none did.

**What this shows about the method.** The decisive step was again what to measure. Counting chords that meet the wall at right angles is a two-dimensional problem with a degenerate diagonal; the width turns it into the stationary points of one function on a circle, with no diagonal and no division by a small angle, and its second derivative W″ = R₁ + R₂ − W gives the stability almost for free. The sine, cosine, arctangent and square root of the package were used together in one full run, with no numerical defect found.

![Figure 1](figure_5_1/figure_5_1_en.png)

**Figure 1.** Bouncing-ball orbits of the table r = 1 + a cos 2φ + b cos 4φ + c cos 3φ over the plane (a, b). Each small square is one of the 64 × 64 closed cells; colours give the triple (n_e, n_h, n_i) of elliptic, hyperbolic and inverse-hyperbolic orbits; dark grey is undecided. The white dashed lines are |b| = a/4. (a) Answer check c = 0, primary bundle. The white dotted line 9a − 33b = 1 is where the vertical orbit has g = 0 (g₁g₂ = g² touches 0 without changing the type, so the cells it touches are undecided by definition). (b) Main model c = 1/50, primary bundle. The small purple patch at the left edge near b = 0 is the three cells (0, 31), (0, 32), (1, 31) with six orbits. (c) Main model, the two bundles compared: light grey, same triple in both; green, counted by the primary bundle only (165); blue, counted by the check bundle only (100); dark grey, undecided in both (548). No cell was counted by both with different triples.

## 1　Place of this note

Series 1–4 tested the method on celestial mechanics, structures, chemical engineering, molecular shape and quantum wells [6–9]. Series 5 turns to quantum chaos. Its central statistics — the spacing of energy levels — are not a sign read over a cell, so 5-1 measures the classical skeleton instead: periodic orbits. In the semiclassical approximation for isolated periodic orbits, the oscillating part of the density of quantum levels is approximated by a sum over classical periodic orbits [1], and some eigenfunctions of quantum billiards show "scars" along unstable periodic orbits [2]. Bouncing-ball orbits are the periodic orbits with the fewest reflections (period 2). Tables deformed from the circle by low Fourier terms have long served as examples of the passage from regular to chaotic motion [3, 4]; the stability of 2-periodic orbits of convex billiards has been studied in detail beyond the linear condition used here [10]. Two-parameter families of convex tables have been explored numerically, with the linear stability of the period-2 orbits along the symmetry axes written in closed form and the parameter lines where it changes [11]; the width h(θ) + h(θ + π) and its stationary points describe 2-periodic orbits in analytic work on tables deformed by the curvature flow [12]; and computer-assisted validation of invariant objects of perturbed tables is under way [13]. We have not found a map, over a whole parameter plane, of the number and type of all bouncing-ball orbits — including those off the symmetry axes — counted cell by cell with interval arithmetic; the search was not exhaustive. **No quantum computation is made, and nothing about levels, eigenfunctions or real devices is claimed.** What 5-1 tests is whether an explorer who is not a specialist can map the number and type of these orbits over a whole plane, with two independent bundles, and lose nothing on the way.

## 2　What is measured

**Width.** For a direction θ, the support function h(θ) is the largest value of x·(cos θ, sin θ) on the table, and W(θ) = h(θ) + h(θ + π) is the distance between the two supporting lines with normal vectors ±u(θ), at angles θ and θ + π. If z₁ and z₂ are the points with outward normals θ and θ + π, then z₁ − z₂ = W u + W′ u^⊥, so **a bouncing-ball orbit is exactly a stationary point of W** on [0, π), and then L = W. Since h″ + h = R, **W″ = R₁ + R₂ − W**, and at an orbit

  g₁g₂ = 1 − L W″/(R₁R₂) = (R₁ − L)(R₂ − L)/(R₁R₂).

So a maximum of W (W″ < 0) is hyperbolic; a minimum is elliptic if (R₁ − L)(R₂ − L) > 0 and inverse hyperbolic if it is negative. On a table of positive curvature whose bouncing-ball orbits all have g₁g₂ ∉ {0, 1}, every stationary point of W is nondegenerate, and maxima and minima alternate on the circle of directions modulo π; hence **n_h = n_e + n_i ≥ 1 on every counted cell** — a check that both bundles enforced by stopping, in the role played by minima − saddles + maxima = 0 in 4-1.

**Convexity first.** The curvature numerator N = r² + 2r′² − r r″ must be positive. Both bundles prove N > 0 over every cell and every angle before counting, and stop if they cannot; neither stopped. Writing x = cos φ, the primary bundle encloses r and N as polynomials in x on a bisection of [−1, 1].

**Symmetry.** The table is symmetric under φ → −φ, so W(−θ) = W(θ) and W(π − θ) = W(θ): θ = 0 (the horizontal orbit) and θ = π/2 (the vertical orbit) are always stationary, and every stationary point inside (0, π/2) has a mirror image in (π/2, π). Both bundles count on [0, π/2], weighting the two ends by 1 and interior points by 2.

**Normal angle.** The normal direction of the point at polar angle φ is A(φ) = φ − arctan(r′/r), with A′ = N/(r² + r′²) > 0, so each θ has one support point φ(θ). Both bundles enclose φ(θ) by proving opposite strict signs at the ends of a candidate interval; floating point only proposes the candidate. Since r(φ + π) for c is r(φ) for −c, the opposite support point is the same problem with c replaced by −c.

**Answer check.** For c = 0, r′ = −2 sin 2φ (a + 4b cos 2φ): the orbits through φ = 0 and φ = π/2 always exist, and two more appear where cos 2φ = −a/(4b) when |a| < 4|b|. At each, L = 2r, R = r²/(r − r″) and g₁ = g₂ = g = 2r″/r − 1, so g₁g₂ = g² ≥ 0 and there is no inverse-hyperbolic orbit. The vertical orbit has g = (9a − 33b − 1)/(1 − a + b); the horizontal orbit g = −(1 + 9a + 33b)/(1 + a + b) < 0; the oblique pair g < 0 on the whole plane; and g = 1 is excluded by r − r″ > 0. So away from the lines |b| = a/4 (orbits born) and 9a − 33b = 1 (the vertical orbit at g = 0), the result is (1, 1, 0) for |b| < a/4 and (2, 2, 0) for |b| > a/4, and a closed cell meeting either line is undecided: 252 cells meet |b| = a/4, 80 meet 9a − 33b = 1 and 3 meet both, 329 in all. At a = b = 0 every diameter is a bouncing-ball orbit.

## 3　The two bundles

**Primary bundle.** Each original cell is a parameter box; if it cannot be decided it is halved along a, b, a (depth at most 3, 15 attempts, a parent counted only if both children are counted with the same triple). In each box, t = θ/π ∈ [0, 1/2] is bisected (depth at most 9, so at most 512 leaves; registered call budget 2,047); a band is excluded when W′ has one strict sign; W′ is tightened by the mean value form W′(mid) + W″(band)·π(t − mid), and at the two ends by the exact zero there. Consecutive bands that are not excluded form a group; on a group W″ must have one strict sign, so W′ is monotone there and the strict signs of the excluded neighbours decide whether the group holds one zero of W′ or none (one orbit at an end, two with the mirror image inside); the type must be the same on every band of the group. Intermediate enclosures are coarsened outward to a dyadic grid of 2⁻⁸⁰ to keep rational numerators small. The five quantities of the horizontal orbit (N at both ends, L, W″, g₁g₂) are the native observations of the ledger and must agree with the angular count; all other enclosures — supports, bands, groups — go to a companion certificate ledger, replayed by the bundle's verifier. Method, headers and trial cells were committed before any trial (716f34d), then the frozen source and both-backend headers (e5fbb83), the trials (9f48243) and the hand-over (9d34abf).

**Check bundle.** Its own interval arithmetic rounds each operation outward by one unit in the last place; sine and cosine come from a table on a grid of π/16384 and a Taylor series with a remainder bound; the square root is the correctly rounded one widened by one unit. Over the whole cell, θ ∈ [0, π/2] is cut into 64 pieces and bisected (depth at most 12, at most 20,000 tests); each piece must show either W′ ≠ 0 over the cell or a strict sign of W″ with a strict type. If that fails, the cell is split 2 × 2 and then 4 × 4. Then, at the centre of the cell, candidates from a floating-point scan are confirmed one by one with interval Newton, and the rest of [0, π/2] is shown to contain no stationary point; a missed candidate makes this fail, so it cannot count wrongly. Version 1 was audited and two roundings were made outward in version 2 (§8).

## 4　How the run came about

The design was approved on 2026-12-15 and sent to both makers. A floating-point preview of the main model had been committed before approval; both makers were asked not to view it and both state they did not. 5-1 was put on hold that evening and resumed on 2026-12-16. Each bundle registered its method and 24 trial cells per model before computing. The primary bundle chose its trial cells on the two sides of |b| = a/4 and near the origin; its tables were byte-identical between the two backends. The check bundle's version 1 was audited by reading only; version 2 (outward rounding of the scaling by 3 and 9 and of the series divisions) gave byte-identical trial tables. The audit's comparison script was committed before either full result. After the Judge's approval (65a9fc2), the research PC ran each bundle once, the check bundle first (about 15:20 JST on 2026-12-16; its tables stayed sealed) and the primary bundle second (15:35–18:10 JST); the tables were opened and compared at about 19:05 JST: the check bundle in 126 s (main) and 97 s (check model); the primary bundle in 3,624 s and 1,514 s, followed by its replay verifier, 3,028 s and 1,157 s, both PASS (4,096 leaves and 20,480 interval matches per model). All exit codes were 0.

## 5　Results

**Main model c = 1/50.**

| triple (n_e, n_h, n_i) | primary bundle | check bundle |
|---|---:|---:|
| (1, 1, 0) | 1,539 | 1,543 |
| (2, 2, 0) | 1,815 | 1,735 |
| (1, 2, 1) | 36 | 37 |
| (0, 2, 2) | 55 | 68 |
| (3, 3, 0) | 3 | 0 |
| undecided | 648 | 713 |

Counted by both 3,283, with the same triple on every one; primary only 165 (mostly along the bent boundary, and the three (3, 3, 0) cells); check only 100 (at the edges of the top band and of the lower right wedge); undecided in both 548. The primary bundle gives a triple on 84.2 % of the plane, the check bundle on 82.6 %.

**Answer check c = 0.** The primary bundle: (1, 1, 0) 1,872 and (2, 2, 0) 1,830 cells, undecided 394. The check bundle: (1, 1, 0) 1,876 and (2, 2, 0) 1,757, undecided 463. Counted by both 3,625 with no conflict; both agree with the sealed answer on every cell they count. Of the 329 cells the closed form leaves undecided, every one is undecided in both bundles.

**Undecided reasons.** The primary bundle marks SIGN when a group's W″ has no strict sign and BOUNDARY when the type is not strict or the cover never leaves the ends; the check bundle uses BOUNDARY for failed exclusion and SIGN for a failed centre count. The words do not mean the same in the two bundles. In the primary bundle a split parent whose first child is counted and whose second is not is also marked BOUNDARY, so the BOUNDARY count does not measure the cells that contain a bifurcation.

## 6　Checks

- **Invariant.** n_h = n_e + n_i with n_h ≥ 1 on every counted cell of all four tables.
- **Sealed answer.** 0 overclaims in both bundles (§5). The comparison script (fc6f6d02…944b) and the sealed answer (9357ff18…01cc) are in the package.
- **Replay.** The primary bundle's verifier replayed the native ledger and re-evaluated the companion certificate ledger for both models: PASS.
- **Probe of the wedge (not evidence).** A floating-point script (`float_probe_5_1.py`) reproduces the closed form at c = 0 (for (a, b) = (0.09, −0.02), g = 0.528 on the vertical orbit). At c = 1/50 the same point gives g = −0.016 on the vertical orbit and g₁g₂ = 1.04 on the horizontal one; at (0.09, −0.024) the horizontal orbit is elliptic and a hyperbolic pair has appeared. So at the points probed, the vertical orbit sits near g = 0, where g₁g₂ = g² is very small. A reviewer's probe at six points inside the wedge found g between −0.037 and −0.018 on the vertical orbit, g₁g₂ between 0.53 and 1.51 on the horizontal one (near 1 only close to the continuation of the bent boundary) and the triples (1, 1, 0) or (2, 2, 0), as if the boundary band passed straight through. A natural reading is that the wedge is wide because the vertical orbit's g stays close to 0 over a wide range, so that g² is too small to be separated from 0 by the enclosures.
- **The vertical orbit never reaches g = 0 in the main model (added in review).** With s = −cos φ and r = P(s), the top end of the vertical orbit is the root in (0, 1/2) of F = (1 − s²)P′ − sP, and there g = 1 + 2(1 − s²)²F′/P. So g < −1/200 exactly when J = (201/200)P + 2(1 − s²)²F′ < 0. F and J are affine in b, so H = F_b J − J_b F does not depend on b and is affine in a; on F = 0, H = F_b J. Exact Sturm counts show F_b < 0 and H > 0 for s in (0, 1/2] at a = 0 and a = 1/10, hence J < 0 and g < −1/200, g₁g₂ = g² > 1/40000 on the whole plane. A reviewer derived this; the audit re-derived the formula for g and checked it with its own script (`vertical_orbit_bound_5_1.py`, which also reproduces g = −0.0158 at (0.09, −0.02)). In floating point at the centres of the 245 wedge cells, g lies between −0.21 and −0.007 (|g| < 0.05 at 216) and the horizontal g₁g₂ between 0.41 and 1.78; the boundary g₁g₂ = 1 of the horizontal orbit passes through 36 of the cells. The wedge therefore looks like a region where g² is positive but small, plus the boundary of the horizontal orbit; the causes for the other 209 cells are not identified. At the centre of cell (0, 31) the probe finds six orbits in the order e, h, e, h, e, h as θ increases (near 0°, 30°, 65°, 90°, 115°, 150°); the primary bundle counts (3, 3, 0) throughout that cell, and the check bundle leaves it undecided. At (0.015, 0.024) and (0.005, −0.0235) the probe gives (0, 2, 2) and (1, 2, 1); both bundles give these triples on the corresponding cells (9, 62) and (3, 1). The probe script prints all these cases.
- **Why six orbits near the origin (added in review).** At a = b = 0 the main table r = 1 + c cos 3φ has rotational symmetry of order 3. The width already has period π, so it also has period π/3, and with the reflection W′(kπ/6) = 0: at least six directions. That six are all, or that the neighbouring cells have the same triple, does not follow from the symmetry alone.
- **Parity of inverse-hyperbolic orbits (added in review).** The two ends of the vertical orbit are mirror images, so its g₁g₂ = g² ≥ 0, and oblique orbits come in mirror pairs of one type. Hence n_i is odd exactly when the horizontal orbit is inverse hyperbolic. With s = 1 + a + b and d = 1 + 5a + 17b, its product is G_x = [(s + c)² − 2s(d + 10c)][(s − c)² − 2s(d − 10c)]/(s² − c²)². On every counted cell of both main-model tables, G_x < 0 at all four corners exactly when n_i is odd; the 21 cells whose corners straddle G_x = 0 and the 96 that straddle G_x = 1 are all undecided in both bundles. This is a check of a necessary condition in exact rationals, not a cell-wide proof.

## 7　What this shows and does not show

It shows that two bundles written independently agree on every cell that both count, that neither counts a cell wrongly where the answer is known, and that the relation n_h = n_e + n_i holds wherever they count. It shows the shape of the map: where a three-fold distortion of size 1/50 brings in inverse-hyperbolic orbits and a sixth orbit. It does not show the boundaries of the main model as formulas, explains the wedge only in part, and does not claim anything about quantum levels, eigenfunctions or real tables. The two bundles measured the same function W, chosen from the design's hint; their agreement tests the implementations, not the choice of quantity. Counted cells are statements about every (a, b) in the cell, made with interval arithmetic; they are not proofs, and the grade stays DIAGNOSTIC_ONLY.

## 8　Record of deviations, failures and stopping points

1. The floating-point preview of the main model (figure and script) entered the public repository before the design was approved. The makers were asked not to view it; the design text was cleared of its description.
2. The audit wrote the two aggregate counts of the sealed answer (cells counted and undecided) into the ruling record that the primary maker was asked to read. The primary maker disclosed this in its registration; no cell answers or boundary positions were seen. The closed form is in the design, so the counts add little; still, the primary bundle is not described as blind to aggregate statistics. The counts were removed from the record on 2026-12-16 and remain in its history.
3. The check bundle's version 1 rounded the scaling by 3 and 9 and three series divisions to nearest. Version 2 rounds them outward; its trial tables are byte-identical to version 1's.
4. 5-1 was held on 2026-12-15 and resumed on 2026-12-16.
5. The package's fixed probes cannot take observations that are found during the search, so the primary bundle records only the horizontal orbit in the native ledger; checking the whole count needs the companion ledger and the bundle's verifier as well. sin(x)/x near 0 was not exercised, because the width avoids the division.
6. The primary bundle's own summary file keeps "verification: NOT_RUN" as written at generation; the PASS is in the execution records. The research PC adjusted its supervisor's count extraction after the check bundle's tests, reading the sealed logs again without rerunning anything.

## 9　Reproduction

The package contains the note, Figure 1 with its script, the primary bundle (GeoEnclosure branch astra/billiard-5-1-20261216 at 9d34abf) with the package source 0.3.2 as run, the primary bundle's full-run output with both ledgers and execution records, the check bundle (versions 1 and 2) and its full-run tables, all cell tables, the comparison and answer-key scripts with the answer and their outputs, the floating-point probe, and the rulings, requests, audits and review log.

## Use of AI

GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison, probe and draft by Claude (Anthropic); reviews of the note by ChatGPT (OpenAI, in the conversation that built the primary bundle), Claude Code (Anthropic), Muse (Meta) and Codex (OpenAI), the last also showing that the vertical orbit of the main model has g < −1/200, which the audit re-derived and checked (§6). Decisions and responsibility rest with the author.

## References

1. M. C. Gutzwiller, Periodic orbits and classical quantization conditions, J. Math. Phys. 12, 343–358 (1971). doi:10.1063/1.1665596
2. E. J. Heller, Bound-state eigenfunctions of classically chaotic Hamiltonian systems: scars of periodic orbits, Phys. Rev. Lett. 53, 1515 (1984). doi:10.1103/PhysRevLett.53.1515
3. M. V. Berry, Regularity and chaos in classical mechanics, illustrated by three deformations of a circular 'billiard', Eur. J. Phys. 2, 91–102 (1981).
4. M. Robnik, Classical dynamics of a family of billiards with analytic boundaries, J. Phys. A: Math. Gen. 16, 3971 (1983).
5. H. Kogelnik and T. Li, Laser beams and resonators, Appl. Opt. 5, 1550–1567 (1966). doi:10.1364/AO.5.001550
6. GeoEnclosure research note. doi:10.5281/zenodo.24421364
7. GeoEnclosure Experiment 4-1. doi:10.5281/zenodo.25210756
8. GeoEnclosure Experiment 4-2. doi:10.5281/zenodo.25231482
9. GeoEnclosure Experiment 4-3. doi:10.5281/zenodo.25281607
10. S. Oliffson Kamphorst and S. Pinto-de-Carvalho, The first Birkhoff coefficient and the stability of 2-periodic orbits on billiards, Experimental Mathematics 14(3), 299–306 (2005). arXiv:nlin/0410019
11. H. R. Dullin, P. H. Richter and A. Wittek, A two-parameter study of the extent of chaos in a billiard system, Chaos 6, 43 (1996).
12. J. G. Damasceno, M. J. Dias Carneiro and C. Salazar, Bifurcations in the family of billiards associated with the curvature flow, arXiv:2410.02509 (2024).
13. P. R. Bishop, S. Chenoweth, E. Fleurantin, E. Sander and J. D. Mireles James, Dynamics of perturbed elliptical billiard tables, arXiv:2602.15272 (2026).
