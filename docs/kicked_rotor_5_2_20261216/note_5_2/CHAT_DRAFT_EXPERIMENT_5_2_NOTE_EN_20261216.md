# GeoEnclosure Experiment 5-2: Fixed Points and Period-2 Orbits of a Kicked Rotor with a Second Harmonic over the Parameter Square [0, 2]² — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Cell-by-Cell Answer for c = 0
## Ten distinct count tuples on the counted cells of the main model, and two index identities, which give the number of period-2 orbits the parity of the number of inverse-hyperbolic fixed points, holding on every counted cell of both models; with the sine, cosine and arctangent of the GeoEnclosure software package 0.3.2 on the Arb backend

2026-12-17 · DAYBREAK · Version 1.0

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 5-1 doi:10.5281/zenodo.25285312
- Experiment 4-3 doi:10.5281/zenodo.25281607

## Summary

GeoEnclosure is a way of working built from existing theory: **decide what to measure**, **enclose the values with interval arithmetic**, **read the signs**, and **sort** every region into claimed, excluded or undecided, recording every decision in a ledger. This note is the second report of the fifth series of GeoEnclosure Experiments (the classical side of quantum chaos). No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY. No quantum computation is made.

**Problem.** The kicked rotor, on the torus (θ, p) ∈ [0, 2π)²:

  p′ = p + f(θ),　θ′ = θ + p′　(mod 2π),　f(θ) = K sin θ + L cos θ + c sin 2θ.

We count its **fixed points** and its **period-2 orbits** (orbits of exact period two: two distinct points, counted as one orbit) by linear-stability type, read from the trace of the linearized map M: **elliptic** if |Tr M| < 2, **hyperbolic** if Tr M > 2, **inverse hyperbolic** if Tr M < −2 (for a fixed point Tr M = 2 + f′(θ); for a period-2 orbit through θ₀, θ₁, Tr M = (2 + f′(θ₀))(2 + f′(θ₁)) − 2). Nonlinear stability is not assessed. The plane (K, L) ∈ [0, 2]² is cut into 64 × 64 closed cells. A cell is **counted** only if, for every (K, L) in it, the fixed points and the period-2 orbits each form one triple, (f_e, f_h, f_i) and (n_e, n_h, n_i), with no trace equal to ±2; otherwise it is undecided. **Main model** c = 3/2 (a second harmonic). **Answer check** c = 0: then f = R sin(θ + φ) with R = √(K² + L²), the map is the standard map shifted in θ, and on this plane, for 0 < R ≤ 2√2 < π, there are one hyperbolic and one elliptic fixed point and two period-2 orbits, (1, 1, 0) for R < 2 and (0, 1, 1) for R > 2 (§2). At R = 0 whole circles consist of fixed points or of points of period two, and at R = 2 one period-2 orbit has trace −2; the cells meeting R = 2, and the cell at the origin, are undecided.

**Two bundles, two formulations.** A bundle is an independent implementation together with its records (code, committed headers, ledgers or cell tables). Both bundles had the same design, which contains the closed form of the answer check; neither had the cell-by-cell answer computed from it, which was sealed.
- The **primary bundle** used the GeoEnclosure software package 0.3.2 through its public interface only (Arb backend at 128 bits for the full runs; both backends in the trials). It reduces period 2 to one variable: the second angle is y = x + f(x)/2 + kπ (k = 0, 1), and the remaining condition is f(x) + f(y) ∈ 2πℤ. On the branch through the diagonal it counts the zeros of B = 4 + ∫₀¹ f′(x + t f(x)/2) dt instead, the continuous extension of (f(x) + f(y)) / (f(x)/2), without dividing by an interval that contains zero; at a fixed point B = 4 + f′, so a diagonal zero survives only at trace −2.
- The **check bundle** was written without seeing the package, the primary bundle or its documents (binary64 with outward rounding; its own sine and cosine). It keeps the two-dimensional system in mean and half-difference angles, divides by the half-difference only on boxes touching the diagonal, counts at the cell centre with interval Krawczyk and excludes changes over the whole cell.

**Results** (research PC, one run each):

| | main c = 3/2 | answer check c = 0 |
|---|---:|---:|
| counted by both | 1,896 | 3,779 |
| **conflicts (six numbers)** | **0** | **0** |
| primary bundle: counted / undecided | 3,551 / 545 | 3,968 / 128 |
| check bundle: counted / undecided | 1,896 / 2,200 | 3,779 / 317 |
| f_h = f_e + f_i, n_h = n_e + n_i − f_i violated | 0 in both | 0 in both |
| against the sealed answer | — | primary: same status on all 4,096 cells, same six numbers on all 3,968 counted; check: 0 overclaims |

**Answer check.** From the closed form, the audit computed the answer cell by cell in exact rationals and sealed the table by a SHA-256 fixed before any result: 3,968 cells counted, 128 undecided. **The primary bundle matched the sealed answer on all 4,096 cells in counted or undecided status, and on all 3,968 counted cells in all six numbers** (the reason labels of the two tables differ and were not compared). The check bundle counted no cell wrongly and left 189 more undecided. The table was fixed beforehand and shown to neither maker; the audit's comparison of trial cells with it before the full runs is recorded in §8.

**What appears (a by-product of the exploration).** With the second harmonic c = 3/2, ten distinct six-number tuples occur on the 3,551 cells counted by the primary bundle (Figure 1b), in patches separated by thin undecided bands. The number of fixed points is 2 or 4, and the number of period-2 orbits is 2, 3 or 4. No counted cell has more than one inverse-hyperbolic fixed point; 1,464 have one, and these are exactly the cells with three period-2 orbits. Only the parity follows from the index identities (§2): the total number of period-2 orbits is 2(n_e + n_i) − f_i, which has the parity of f_i; that f_i is at most 1 everywhere on the square, undecided cells included, follows from a short argument given in review (§2); the rest is observation. On the main model the check bundle counted 74 % (1,543 of 2,087) of the primary bundle's counted cells without an inverse-hyperbolic fixed point but only 24 % (353 of 1,464) of those with one, and eight of the ten tuples; it never counted a cell the primary bundle left undecided.

**What this shows about the method.** The two bundles measured different things — a one-variable sum on two lifted circles, and a two-dimensional system in which each period-2 orbit appears twice — and still agreed on every cell both counted. The primary bundle's reduction made the near-diagonal region, where period-2 orbits can branch off fixed points, a matter of a mean-value integral rather than a division; it counted 86.7 % of the main plane. The sine, cosine and arctangent of the package were used on the Arb backend, with no numerical defect found.

![Figure 1](figure_5_2/figure_5_2_en.png)

**Figure 1.** Fixed points and period-2 orbits of the kicked rotor p′ = p + K sin θ + L cos θ + c sin 2θ, θ′ = θ + p′ over the plane (K, L). Each small square is one of the 64 × 64 closed cells; colours give the tuple (f_e, f_h, f_i | n_e, n_h, n_i) of elliptic, hyperbolic and inverse-hyperbolic fixed points and period-2 orbits; dark grey is undecided. The white dashed quarter circle is R = 2. (a) Answer check c = 0, primary bundle: (1,1,0 | 1,1,0) inside the circle, (1,1,0 | 0,1,1) outside; every undecided cell meets the circle or is the origin cell. (b) Main model c = 3/2, primary bundle. (c) Main model, the two bundles compared: light grey, same tuple in both; green, counted by the primary bundle only (1,655); dark grey, undecided in both (545). No cell was counted by both with different tuples, and none by the check bundle alone.

## 1　Place of this note

5-1 counted the bouncing-ball orbits of a billiard. 5-2 turns to the kicked rotor, whose classical map is the standard map [1] and whose quantum version is a central model of quantum chaos [2], with dynamical localization [3]. The stability of periodic orbits of such maps is read from the trace of the linearized map (Greene's residue [4] is (2 − Tr)/4). Standard maps with two harmonics have been studied as a two-parameter family: the fixed points and the lines of their isochronous bifurcations derived analytically and the routes between them mapped numerically [5, 6]. We have not found a map, over a whole parameter plane, of the numbers and types of fixed points and period-2 orbits counted cell by cell with interval arithmetic and checked by two independent bundles; the search was not exhaustive. **No quantum computation is made**; nothing about quantum levels, localization or experiments is claimed.

## 2　What is measured

**Fixed points.** T(θ, p) = (θ, p) means p ≡ 0 and f(θ) ≡ 0 (mod 2π). On this plane |f| ≤ R + c < 2π, so f(θ) = 0. The trace is 2 + f′(θ).

**Period 2.** With θ₀, θ₁ the two angles and p₀ ≡ θ₀ − θ₁, the conditions are f(θ₀) ≡ 2(θ₁ − θ₀) and f(θ₁) ≡ 2(θ₀ − θ₁). The diagonal θ₀ = θ₁ is the set of fixed points. A period-2 orbit appears twice as an ordered pair.

**Index identities.** T and T² are homotopic on the torus to the shear (θ, p) ↦ (θ + p, p) and its square, whose Lefschetz numbers are det(I − A) = det(I − A²) = 0. Since det M = 1, det(I − M) = 2 − Tr M, so a nondegenerate fixed point has index sign(2 − Tr M). For T this gives 0 = f_e − f_h + f_i, that is **f_h = f_e + f_i**. For T², a fixed point of T has trace (Tr M)² − 2, so an elliptic one counts +1 and a hyperbolic or inverse-hyperbolic one −1, and each period-2 orbit contributes two points of its own type: 0 = f_e − f_h − f_i + 2(n_e − n_h + n_i). With the first identity, **n_h = n_e + n_i − f_i**; so the number of period-2 orbits, n_e + n_h + n_i = 2(n_e + n_i) − f_i, has the parity of f_i. Both bundles stopped if a counted cell broke either; none did. They play the role of n_h = n_e + n_i in 5-1 and minima − saddles + maxima = 0 in 4-1, and here the second couples the period-2 orbits to the fixed points.

**At most one inverse-hyperbolic fixed point.** For c = 3/2 and every (K, L) ∈ [0, 2]², f has at most one zero with f′ < −4, so f_i ≤ 1 on the whole square, undecided cells included. Here f′ = K cos θ − L sin θ + 3 cos 2θ. On [π, 3π/2], K cos θ ≥ 2 cos θ and −L sin θ ≥ 0, so f′ ≥ 6 cos²θ + 2 cos θ − 3 ≥ −19/6; on [3π/2, 2π], f′ ≥ 3 cos 2θ ≥ −3; at θ = 0 and θ = π, f′ = 3 + K and 3 − K. So f′ < −4 only on (0, π), where |K cos θ − L sin θ| ≤ 2√2 forces cos 2θ < (2√2 − 4)/3 ≈ −0.39, an open interval I ≈ (0.314π, 0.686π). On I, (f′)″ = −K cos θ + L sin θ − 12 cos 2θ > 16 − 10√2 > 0, so f′ is strictly convex there, the set where f′ < −4 is one interval, and f decreases strictly on it, so it holds at most one zero of f. The argument was given in review and re-derived by the audit; a check on an 81 × 81 grid (in the package) found the same. Whether the cells with f_i = 1 always have exactly three period-2 orbits is not settled by it.

**Answer check.** For c = 0, put ψ = θ + φ, so f = R sin ψ with R ≤ 2√2 < π on the plane. At R = 0 the map is (θ, p) ↦ (θ + p, p): the circle p = 0 consists of fixed points and the circle p = π of points of period two, so there is no finite count. Let 0 < R. Fixed points: ψ = 0 (Tr = 2 + R, hyperbolic) and ψ = π (Tr = 2 − R, elliptic for 0 < R < 4). Period 2: f(ψ₀) + f(ψ₁) ≡ 0 with |f(ψ₀) + f(ψ₁)| ≤ 2R < 2π forces R(sin ψ₀ + sin ψ₁) = 0, so, as R > 0, ψ₁ = ψ₀ + π or ψ₁ = −ψ₀. The first gives ψ₀ ∈ {0, π}, one orbit with Tr = 2 − R²: elliptic for R < 2, trace −2 at R = 2, inverse hyperbolic for R > 2. The second, with ψ₁ = −ψ₀ = x, gives g(x) = R sin x + 4x ∈ 2πℤ. Since g′ ≥ 4 − R > 0, g(0) = 0 and g(2π) = 8π, on [0, 2π) g takes each of 0, 2π, 4π, 6π once: x = 0 and x = π are the fixed points, and the other two roots, x₁ and 2π − x₁, give one orbit. As g(π/2) = 2π + R > 2π, x₁ ∈ (0, π/2), so cos x₁ > 0 and Tr = (2 + R cos x₁)² − 2 > 2: hyperbolic.

## 3　The two bundles

**Primary bundle.** From 2(y − x) ≡ f(x), the second angle is y_k = x + f(x)/2 + kπ, k = 0, 1; the remaining condition is S_k(x) = f(x) + f(y_k) = 2πm with m ∈ {−1, 0, 1} (|S_k| ≤ 2(R + c) < 4π), and m = 0 alone when R + c < π is shown. The trace is P_k − 2 with P_k = (2 + f′(x))(2 + f′(y_k)), and S′_k = (P_k − 4)/2, so the sign of P_k − 4 is the crossing direction of a zero. On the branch k = m = 0, which contains the diagonal, it counts the zeros of B = 4 + ∫₀¹ f′(x + t f(x)/2) dt (S₀ = f·B/2), enclosed by the mean-value bound |B − (4 + f′(x))| ≤ D₂|f(x)|/4 with D₂ = R + 4c ≥ |f″|; a zero of B is accepted only where f ≠ 0 is shown, and at such a zero B′ = (P₀ − 4)/f (from f B′ = P₀ − 4 − f′B). At a fixed point f = 0 and B = 4 + f′, so B keeps a zero on the diagonal only at trace −2; this is a necessary condition for a period-doubling bifurcation and does not show that one occurs. Each circle of x is bisected from [0, 2π) (depth at most 13, 2,047 calls); a band is excluded when its function has one strict sign; on a group of consecutive remaining bands every possible zero must have one strict type and one strict crossing direction. Consecutive simple zeros of a differentiable function cross in alternating directions, so the group holds one zero or none, decided by the signs of the excluded neighbours. The ends 0 and 2π of each circle are one point, so groups are taken cyclically around the whole circle; on a circle with no excluded band, a zero count of 0 is accepted only if every possible zero has the same type and direction, since zeros on a closed circle alternate in direction. The verifier walks the gaps between excluded bands in the same cyclic way. Reversing the order of the pair maps (k, m) to ((k + m) mod 2, m); the bundle checks the even and paired counts this implies before halving. Each cell is tried as a box and, if undecided, halved along K, L, K, L to depth 4, a parent counted only if both children give the same six numbers. For c = 0 it also used identities of that model to sharpen the enclosures (a product form of S₁ and closed forms of P at the roots), and treated every box containing K = L = 0 as undecided from the outset. Eleven fixed observations per box (π, R, M = R + c, the bounds, and f, f′, S, P at x = 0) are in the native ledger; the angle bands, signs and witnesses of every circle are in a companion angle ledger, replayed by the bundle's verifier. Method, headers and trial cells were committed before any trial (ba8194b), then the frozen source (b135f6f), the trials (396e839) and the hand-over (568f9ae).

**Check bundle.** With u = (θ₀ + θ₁)/2 and d = (θ₁ − θ₀)/2, the conditions f(θ₀) − 4d = 2πm₀ and f(θ₁) + 4d = 2πm₁ become G₁ = A(u) cos d + c sin 2u cos 2d = πM and H₂ = −A′(u) sin d − c cos 2u sin 2d − 4d = πN (A = K sin u + L cos u), with M = m₀ + m₁ and N = m₀ − m₁; since |f| < 2π and 0 ≤ d ≤ π, the nine pairs m₀ ∈ {−2, −1, 0}, m₁ ∈ {0, 1, 2} exhaust the lifts. On (u, d) ∈ [0, 2π) × [0, π], each ordered pair off the diagonal occurs once, and each period-2 orbit twice, under the involution (u, d, M, N) ↦ (u + π, π − d, M, −N − 4), which swaps θ₀ and θ₁; the count of each type is checked to be even and then halved. Only the branches (0, 0) at d = 0 and (0, −4) at d = π meet the diagonal; on boxes touching it, H₂/d and (H₂ + 4π)/(π − d) are used, whose values there are −(f′ + 4) and f′(u + π) + 4. With P = (2 + X)² − Y², where X ± Y = f′(θ₀,₁), the Jacobian determinant of (G₁, H₂) in (u, d) is 4 − P = 2 − Tr M. Over the whole cell every (u, d) box must exclude its branch value or have P away from 0 and 4, so no root can appear, vanish or change type inside the cell, and the divided forms keep roots from reaching the diagonal; then the count is made at the cell centre with interval Krawczyk, and fixed points by monotone end signs; the cell is split 2 × 2, then 4 × 4. Its own interval arithmetic rounds each operation outward by one unit; sine and cosine come from a table on a grid of π/16384 with Taylor remainders. Version 1 was audited and one derivative was corrected in version 2 (§8).

## 4　How the run came about

The design was approved on 2026-12-16 and sent to both makers, with the closed form of the answer check and no floating-point preview (a preview made by the audit stayed outside the public repository). The check bundle's version 1 arrived first and was audited by reading; version 2 corrected one factor and gave byte-identical trial tables; on the answer check its 19 counted trial cells agreed with the sealed answer (§8). The primary bundle registered its method, both-backend headers and 24 trial cells before computing; its trial tables were byte-identical between the backends, and on the answer check its 17 counted trial cells agreed with the sealed answer (a comparison made by the audit before the full runs; §8). The audit's comparison script and the sealed answer's SHA-256 were committed before either full result. After the Judge's approval (e7f04eb), the research PC ran the check bundle first (76 s for the main model, 19 s for the answer check; tables sealed) and then the primary bundle (search 170 s and 56 s, followed by its verifier, 97 s and 29 s, both PASS). All exit codes were 0. The tables were opened and compared afterwards.

## 5　Results

**Main model c = 3/2** (fixed points | period-2 orbits):

| tuple (f_e, f_h, f_i \| n_e, n_h, n_i) | primary bundle | check bundle |
|---|---:|---:|
| (2,2,0 \| 0,1,1) | 1,073 | 795 |
| (0,1,1 \| 1,1,1) | 562 | 60 |
| (1,2,1 \| 1,1,1) | 548 | 186 |
| (1,1,0 \| 0,1,1) | 522 | 389 |
| (2,2,0 \| 1,1,0) | 445 | 350 |
| (0,1,1 \| 0,1,2) | 334 | 103 |
| (2,2,0 \| 0,2,2) | 31 | 9 |
| (1,2,1 \| 0,1,2) | 20 | 4 |
| (2,2,0 \| 1,2,1) | 13 | 0 |
| (2,2,0 \| 2,2,0) | 3 | 0 |
| undecided | 545 | 2,200 |

Counted by both 1,896, with the same six numbers on every one; primary only 1,655; check only 0; undecided in both 545. The primary bundle gives a tuple on 86.7 % of the plane, the check bundle on 46.3 %. Every undecided cell of the primary bundle is marked SIGN (a band whose type or direction could not be fixed at the registered depth); the check bundle's are all BOUNDARY (exclusion or centre count failed at its limits). An example is the cell (0, 32), undecided in both: at its corner K = 0, L = 1 the fixed point θ = π/2 has f = cos θ + (3/2) sin 2θ = 0 and f′ = −4 exactly, so its trace is −2. The two tuples counted by the primary bundle alone lie in the lower right of Figure 1b, near the edge L = 0: (2,2,0 | 1,2,1) on 13 cells in a thin diagonal strip from K = 53/32, L = 1/32 to K = 2, L = 10/32, and (2,2,0 | 2,2,0) on 3 cells with K ∈ [49/32, 52/32], L ∈ [0, 1/32].

**Answer check c = 0.** Primary bundle: (1,1,0 | 1,1,0) on 3,148 cells and (1,1,0 | 0,1,1) on 820, undecided 128 (127 SIGN on the circle, 1 BOUNDARY at the origin). Check bundle: 3,018 and 761, undecided 317. Counted by both 3,779 with no conflict.

## 6　Checks

- **Identities.** f_h = f_e + f_i and n_h = n_e + n_i − f_i on every counted cell of all four tables, including the 1,464 main-model cells with an inverse-hyperbolic fixed point, where n_h = n_e + n_i − 1.
- **Sealed answer.** The primary bundle's answer-check table has the same status as the sealed answer on all 4,096 cells and the same six numbers on all 3,968 counted cells; the reason labels differ (for example SIGN against BOUNDARY_R2). The check bundle has 0 overclaims. The comparison script (dd708233…80c5) and the sealed answer (eb77a755…c6ee) are in the package.
- **Replay.** The primary bundle's verifier replayed both ledgers for both models: PASS.
- **Trials.** The primary bundle's main-model trial and the check bundle's main-model trial share 8 cells; on the 5 that both counted, the six numbers agree.

## 7　What this shows and does not show

It shows that two bundles with different formulations agree on every cell that both count, that the primary bundle reproduces the cell-by-cell answer of the answer check in status and counts, and that the index identities hold wherever either counts. With a second harmonic, it shows where the observed count tuples lie on the square and the undecided cells between them. It does not locate or classify bifurcations or follow individual orbits. The ten observed tuples need not be all that occur, since undecided cells may hold others, and the connected regions of each tuple are not determined (the same tuple appears in several patches). An undecided cell need not contain a bifurcation; it may be undecided only at the registered limits. Independent agreement on the main model covers 1,896 cells and eight of the ten tuples; the 1,655 cells counted by the primary bundle alone (47 % of its counted cells, 40 % of the square), including all 16 cells of the other two tuples, have no second check. The difference in coverage between the bundles cannot be attributed to the formulations alone, since precision, interval arithmetic, splitting limits and implementation also differ, and this note does not explain why the check bundle leaves most cells with an inverse-hyperbolic fixed point undecided. The identities of the answer-check model that sharpened the primary bundle's enclosures for c = 0 were not used on the main model, so the exact reproduction of the sealed answer does not by itself test the main run's code path; there the test is the agreement with the check bundle. It does not give the boundaries of the main model as formulas and does not claim anything about quantum levels, localization or experiments. Counted cells are statements about every (K, L) in the cell, made with interval arithmetic; they are not proofs, and the grade stays DIAGNOSTIC_ONLY.

## 8　Record of deviations, failures and stopping points

1. The check bundle's version 1 omitted the factor sin e / e (e = π − d) in the c-term, 2c cos 2u sin e, of the derivative in d used by Krawczyk on boxes touching d = π (branch (0, −4)); the term vanishes for c = 0. Version 2 adds the factor and a test comparing the derivative with a difference quotient; its trial tables are byte-identical to version 1's. The full runs used version 2.
2. The audit's request to the research PC asked that every Python file be unchanged since the frozen source; the primary bundle had added a test file (`test_smoke.py`, which reads only the saved trials) after the freeze. The research PC stopped before any computation. The Judge ruled that the computing files must be unchanged (they were), and the run went ahead under the same approval. The error was in the audit's wording.
3. The research PC could not attach the output zips to the conversation; it passed them through a private repository, and their SHA-256 matched its reports.
4. The design said the sealed answer would not be opened until both full runs had ended. The audit, which had made it, nevertheless compared both bundles' answer-check trial cells with the sealed table before the full runs (17 and 19 counted cells, all equal; no overclaim), to check the trials before recommending the full runs, a use the design had not foreseen. Nothing from the table or the comparison reached either maker, and the records stayed outside the public repository until both full runs had ended. The comparison script and the table's SHA-256 had been committed before these comparisons (879bf83) and did not change.

## 9　Reproduction

The package contains the note, Figure 1 with its script, the primary bundle (GeoEnclosure branch astra/kicked-rotor-5-2-20261216 at 568f9ae) with the package source 0.3.2 as run, the primary bundle's full-run output with its ledgers, the check bundle (versions 1 and 2) and its full-run tables, all cell tables, the comparison and answer-key scripts with the answer and their outputs, the grid check of §2, the audit's floating-point preview scripts (given to neither maker), and the design, rulings, requests, audits and review log.

## Use of AI

GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic); reviews of the note by Codex (OpenAI), Claude Code (Anthropic), Muse (Meta, given the note only), ChatGPT (OpenAI, in the conversation that built the primary bundle) and Gemini (Google), the last also giving the argument that f_i ≤ 1 (§2), which the audit re-derived. Decisions and responsibility rest with the author.

## References

1. B. V. Chirikov, A universal instability of many-dimensional oscillator systems, Physics Reports 52, 263 (1979).
2. G. Casati, B. V. Chirikov, F. M. Izrailev and J. Ford, Stochastic behavior of a quantum pendulum under a periodic perturbation, in Stochastic Behavior in Classical and Quantum Hamiltonian Systems, Lecture Notes in Physics 93, 334–352 (Springer, 1979). doi:10.1007/BFb0021757
3. S. Fishman, D. R. Grempel and R. E. Prange, Chaos, quantum recurrences, and Anderson localization, Phys. Rev. Lett. 49, 509 (1982). doi:10.1103/PhysRevLett.49.509
4. J. M. Greene, A method for determining a stochastic transition, J. Math. Phys. 20, 1183 (1979).
5. M. Mugnaine, B. B. Leal, I. L. Caldas, A. M. Ozorio de Almeida and R. L. Viana, Isochronous bifurcations in a two-parameter twist map, Phys. Rev. E 110, 024206 (2024). doi:10.1103/PhysRevE.110.024206
6. M. Mugnaine, R. L. Viana, A. M. Ozorio de Almeida, Y. Elskens and I. L. Caldas, Dependence of isochronous bifurcations on the driving-mode phase shift in two-harmonic standard maps, Phys. Rev. E 112, 034216 (2025). doi:10.1103/6v36-6h3s (arXiv:2505.00179)
7. GeoEnclosure research note. doi:10.5281/zenodo.24421364
8. GeoEnclosure Experiment 5-1. doi:10.5281/zenodo.25285312
