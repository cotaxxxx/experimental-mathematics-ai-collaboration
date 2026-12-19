# GeoEnclosure Experimental Mathematics 6-2: Counting the Fixed Points of Asymptotically Safe Gravity Cell by Cell over the Matter Plane (N_S, N_D) ∈ [0, 64] × [0, 32] (N_V = 12) and Sorting Them by Critical-Exponent Type — Two Independent Bundles Agree in Every Cell Both Counted, and Neither Counted a Value Different from the Sealed Answer for the Perturbative Approximation
## Three combinations appear in the counted cells of the main model (no fixed point; one with both θ positive; one with both θ positive plus one with θ of opposite signs — the last counted by the check bundle only), separated by undecided bands. The primary bundle was built with GeoEnclosure software 1.0 through its public API only, by an AI that had no part in writing the package

2026-12-19 · DAYBREAK · draft (chat, English; intended as the authoritative version)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-1 doi:10.5281/zenodo.25415507

## Abstract

GeoEnclosure is a way of working built from existing theory:
1. **Decide what to measure.**
2. **Enclose the values** with interval arithmetic.
3. **Read the signs.**
4. **Sort** every region into claimed, excluded or undecided.
5. Record each decision in a ledger.

This note is the second in the sixth series (candidate theories of quantum gravity). Note 6-1 counted the shape of a spacetime. Note 6-2 counts the conditions under which a theory can hold. No number is claimed as proved. The evidence grade is DIAGNOSTIC_ONLY.

**Problem.** Asymptotic safety [2] needs a fixed point (a zero of the beta functions) with G̃ > 0 in the flow of the dimensionless Newton coupling G̃ and cosmological constant Λ̃. The number and character of such fixed points depend on the matter coupled to gravity.
- **Matter content:** N_S real scalars, N_D Dirac fermions and N_V gauge fields.
- **Donà, Eichhorn and Percacci [1] (DEP):** they derived the beta functions in the Einstein–Hilbert truncation and mapped where the fixed point survives as matter is added. They state that several zeros may exist and select the one continuously connected to the fixed point without matter.

Here no fixed point is selected. In each cell, every fixed point inside a fixed box B = {G̃ ∈ [1/16, 64], Λ̃ ∈ [−64, 15/32]} is counted.
- **Plane:** N_V = 12 (the gauge fields of the Standard Model) is fixed, and N_S and N_D are treated as continuous parameters. The plane (N_S, N_D) ∈ [0, 64] × [0, 32] is divided into 64 × 64 closed cells; cell (i, j) is N_S ∈ [i, i + 1], N_D ∈ [j/2, (j + 1)/2].
- **The six numbers:** the number n of fixed points and the number of each type of critical exponents θ₁, θ₂.
  - **r₊₊:** real, both positive
  - **r₊₋:** real, one positive and one negative
  - **r₋₋:** real, both negative
  - **c₊:** complex pair with positive real part
  - **c₋:** complex pair with negative real part

A cell is **counted** only if, for every (N_S, N_D) in it, every fixed point in the box is a simple root (nonsingular stability matrix) and the number and types are fixed. Otherwise it is undecided.
- **Main model:** the one-loop beta functions of DEP (type II cutoff; anomalous dimensions at one loop in the sense of their §IV.B.1).
- **Check model:** the perturbative approximation of DEP (eqs. (35), (36)). Apart from degenerate exceptions it has at most one fixed point with G̃ ≠ 0, in closed form, so the answer can be computed exactly (exceptions in §2).

**Two bundles.** A bundle is an independently built implementation with its records: code, a registration fixed before computation, and ledgers or cell tables. Both bundles received the same design and the DEP paper and transcribed the equations themselves. The audit computed the cell-by-cell answer for the check model and sealed it; neither bundle received it.
- **Primary bundle:** used GeoEnclosure software 1.0 (package 0.3.2) through its public API only. Its maker was an AI that had no part in writing the package.
  - Roots: boxes in (G̃, u = 1 − 2Λ̃) are bisected by relative width from dyadic initial boxes, and each root is certified with the package's two-dimensional Krawczyk test. Unresolved small boxes are joined and retested as hulls.
  - The parameters enter as the whole cell, as intervals.
  - Backend: stdlib (exact rationals).
- **Check bundle:** written without seeing the package, the primary bundle or its documents.
  - Arithmetic: its own binary64 intervals, rounded outwards at each operation.
  - Counting: roots and their types at the cell centre; over the whole cell, box subdivision shows that no degeneracy (det = 0, discriminant = 0, zero real part of a complex pair) occurs.

**Check.** If β ≠ 0 on the boundary of the box, the sum of indices of the fixed points inside equals the winding number W of β along the boundary (§2). A simple root has index sign(det), so

  r₊₊ + r₋₋ + c₊ + c₋ − r₊₋ = W.

Both bundles computed W from signs on the boundary, independently of how they counted fixed points, and checked this identity in every counted cell. It never failed.

**Results** (research PC, one run each):

| | Main (one loop) | Check (perturbative) |
|---|---:|---:|
| Counted by both | 2,781 | 2,679 |
| **Conflicts (six numbers and W)** | **0** | **0** |
| Undecided by both | 294 | 469 |
| Primary: counted / undecided | 2,781 / 1,315 | 3,180 / 916 |
| Check: counted / undecided | 3,802 / 294 | 3,126 / 970 |
| Violations of the index identity | 0 in both | 0 in both |
| Sealed answer (3,802 counted) | — | Cells counted with a value different from the answer: 0 in both |

(That 3,802 also equals the check bundle's count in the main model is a coincidence.)

**Sealed answer.** The audit computed the cell-by-cell answer exactly from the closed form and sealed it with a SHA-256 fixed before any result was received. It counts 3,802 cells and leaves 294 undecided.
- **Different values:** neither bundle counted any cell with a value different from the answer.
- **Undecided where the answer counts:** 712 cells for the primary bundle, 766 for the check bundle.
- **Counted where the answer is undecided:** both bundles counted the same 90 cells, all as "no fixed point". The answer had cautiously left undecided every cell containing the line where the denominator q − 31 of Λ̃* vanishes, or the line G̃* = 64.
  - **Pre-fixed comparison:** the comparison script, committed in advance, counts these 90 cells as overclaims, by its definition.
  - **Post-hoc check:** after opening the seal, the audit verified with exact rational linear inequalities that none of these 90 cells has a fixed point in the box (§6).
  - **Conclusion:** after this post-hoc check, we conclude that the bundles' answers are correct and are not overclaims.

**What we saw (a by-product of the search).** Only three combinations (n, r₊₊, r₊₋, r₋₋, c₊, c₋) appear in the counted cells of the main model (Fig. 1).
1. **No fixed point** (0,0,0,0,0,0): the region to the right of and above the two-fixed-point band. It starts at N_S ≥ 13 in the row N_D = 0 and at N_S ≥ 10 in the row N_D = 28.
2. **One fixed point, both θ positive (two UV-attractive directions)** (1,1,0,0,0,0): the triangle with small N_S and large N_D.
   - **Standard Model point (4, 45/2):** lies in this region. Of the four cells having it as a vertex, the check bundle counted all four this way and the primary bundle one ((4, 44)). This agrees with Table III of DEP.
3. **Two fixed points, one with both θ positive and one with θ of opposite signs (a saddle)** (2,1,1,0,0,0): a band running diagonally from near (0, 0) (N_D ≲ 4.5 at N_S = 0) to near (29, 12).
   - **Confirmations:** counted by the check bundle only (409 cells).
   - **Relation to DEP:** DEP's selection discards saddles, so this type does not appear in their figures (§1).
   - **Index:** 1 − 1 = 0, matching W = 0.
   - **Boundary with the one-fixed-point region (upper edge of the band):** W changes from 1 to 0. Every path between the two regions therefore passes a parameter value where a fixed point lies on the box boundary.
     - **Reference computation:** in floating point, the saddle leaves the box across its upper edge G̃ = 64. At N_S = 5, for example, its G̃ is about 38, 44, 53, 60 and 71 at N_D = 5, 6, 7, 7.5 and 8.
     - **Reading:** this edge can be read as one set by the choice of box (G̃ ≤ 64), not as an edge where fixed points are created or annihilated.
   - **Boundary with the no-fixed-point region (right edge of the band):** W does not change.
     - **Reference computation:** in floating point, the two fixed points approach and disappear. At N_D = 1 their G̃ are about (0.42, 19.2), (2.29, 11.1) and (3.89, 7.54) at N_S = 9, 12 and 13, and none is found at N_S = 13.5. At N_D = 12 they are (1.30, 6.71) and (1.89, 2.87) at N_S = 27 and 30, and none is found at N_S = 31.
     - **Reading:** this can be read as the fixed point with both θ positive colliding with the saddle, after which both disappear.
   - **Status of the reference computations:** not claims.
     - **Source:** a multi-start floating-point search on the audit's transcription (`chat_checks/dep_transcription_6_2.py`), independent of the bundles but not of the audit.
     - **Agreement:** an outside reviewer (see Use of AI) obtained the same values with the same transcription, and the audit recomputed them.

Narrow undecided bands separate the three regions. There a fixed point may cross the box boundary, two fixed points may be created or annihilated, or the type may change. The bands also contain cells left undecided only because of interval overestimation or search limits.

**What this says about the method.**
- **Coverage:** the check bundle counted 92.8 % of the main plane, the primary bundle 67.9 %.
  - With roots present, the primary bundle counted only 139 cells, and none in the two-fixed-point band.
  - Most of its undecided cells hit its inner search limit (INNER_LIMIT).
  - **Presumed cause:** the two-dimensional Krawczyk test fails where a root moves with the parameters across a split of the box. This is inferred from the maker's findings (SOFTWARE_FINDINGS) and the audit's reading; it was not confirmed from per-cell search records.
  - It is likely the two-dimensional form of the weakness found in one dimension in 6-1 (§8, item 5).
- **Check model:** the coverage is similar. The primary bundle counted 501 cells, and the check bundle 447, where the other was undecided.

![Figure 1](figure_6_2/figure_6_2_en.png)

**Figure 1.** Number and type of fixed points in the box B for asymptotically safe gravity with N_V = 12, over the plane (N_S, N_D). Each small square is one of 64 × 64 closed cells. The pink frame marks the cells having the Standard Model point (4, 45/2) as a vertex.
- **Top row (main model, one loop):**
  - Left: the counted value (the check bundle's value where it counted, otherwise the primary bundle's).
  - Right: which bundle counted.
- **Bottom row (check model, perturbative):** the same.
- **Second confirmation:** cells counted by the check bundle only (purple on the right) have no second confirmation. The whole two-fixed-point band of the main model is among them.
- **Conflicts:** no cell was counted by both with different values.

## 1　Where this note stands

**Asymptotic safety [2]:** a candidate for quantum gravity in which the gravitational couplings approach a nontrivial fixed point at high energies, making the theory complete in the ultraviolet.

**Effect of matter:** adding matter moves the fixed point and can remove it.
- DEP [1] used the functional renormalization group to map which numbers of scalars, fermions and gauge fields are compatible with a fixed point. They reported that the Standard Model and small extensions are compatible, while many grand-unified models are disfavoured [1, 3].
- In another truncation (f(R) with matter) the fixed point is unique and the map is drawn in closed form [4].

**More than one fixed point** is not new in itself.
- **DEP:** they note that one matter content may have several fixed points. They select the one obtained by continuous deformation of the fixed point without matter, and discard those with G̃* < 0 and those with fewer than two relevant directions [1, §IV.B.2].
- **DEP's figures for N_V = 12:** they show a "second fixed point" with two relevant directions, in a disconnected island and in the N_D = 0 plane. The authors regard it as probably an artifact of the truncation [1, §IV.C.5].
- **Foliated Einstein–Hilbert gravity with matter [5]:** on a plane of two parameters summarizing the matter, regions with no fixed point, with one (UV-attractive, saddle or IR), and small regions with two or three are classified.

**What this note is about:**
- **Difference from DEP:** DEP selected one fixed point and studied it. This note selects none: it counts all fixed points in the box, over whole cells, with interval arithmetic, and confirms the counts with two independent bundles.
- **The two-fixed-point band:** the second fixed point in this band is a saddle (θ of opposite signs). DEP's selection discards this type, so it does not appear in their figures. It appears distinct from DEP's "second fixed point", which has two relevant directions. Whether that fixed point lies inside our box was not examined.
- **An experiment in method:** as with 6-1, the aim is not a discovery in physics but an experiment in a method for drawing maps of conditions.
- **Scope of the literature search:** not exhaustive (record in `PRIOR_WORK_6_2_20261219.md`).

## 2　What is measured

**Main model.** The beta functions of DEP eqs. (21), (22) (d = 4), with the anomalous dimensions of eqs. (23)–(34).
- **Anomalous dimensions:** as in eq. (48) of §IV.B.1, the leading term η⃗₁(Λ̃, G̃) with all η on the right-hand side set to 0.
- **Form:** with u = 1 − 2Λ̃, the denominators are powers of u and π only. The numerators of β_G̃/G̃ and β_Λ̃ are polynomials of degree 2 in G̃ and at most 8 in Λ̃, linear in N_S and N_D.
- **Checking the transcription:** both makers and the audit transcribed the equations independently and reproduced, to three digits, the fixed-point values and θ at six points of DEP Tables V, VI and III. For the Standard Model (4, 45/2, 12), for example, G̃* ≈ 1.762, Λ̃* ≈ −2.399 and θ ≈ (3.961, 1.644).
- **Primary bundle:** it counted the zeros of F = (β_G̃/G̃, β_Λ̃) for G̃ > 0, which are the zeros of β.

**Check model.** DEP eqs. (35), (36):

  β_G̃ = 2G̃ + G̃²A/(6π),  β_Λ̃ = −2Λ̃ + G̃B/(4π) + G̃Λ̃C/(6π),

with, for N_V = 12:
- A = N_S + 2N_D − 94
- B = N_S − 4N_D + 26
- C = N_S + 2N_D − 64

Let q = N_S + 2N_D − 48 (to distinguish it from the number n of fixed points). If A ≠ 0 and q ≠ 31, there is exactly one fixed point with G̃ ≠ 0:
- G̃* = −12π/A
- Λ̃* = −(3/4)B/(q − 31)
- θ₁ = 2, θ₂ = 4(q − 31)/(q − 46)

**Degenerate exceptions:**
- **A = 0:** no fixed point with G̃ ≠ 0.
- **q = 31:** substituting G̃ = G̃* gives β_Λ̃ = −4(q − 31)Λ̃/(q − 46) − 3B/(q − 46).
  - If B ≠ 0, there is no fixed point.
  - If B = 0, β_Λ̃ vanishes identically and the fixed points form a continuous line in the Λ̃ direction (not isolated).

  In the plane this happens only at (N_S, N_D) = (44, 35/2), where G̃* = 4π/5 lies in the box. The point is the common vertex of cells (43, 34), (44, 34), (43, 35) and (44, 35). The answer and both bundles leave all four undecided.

(Found by review 1. The docstring of the script that generated the answer says "at n = 31 there is no fixed point" (its n is our q) and missed the case B = 0. The answer leaves every cell containing the line q = 31 undecided, so its values are unaffected.)

**Condition for the box:** the fixed point lies in B only if G̃* ≤ 64 (q ≤ 46 − 3π/16) and Λ̃* ∈ [−64, 15/32]. The lower bound G̃* ≥ 1/16 always holds: a fixed point with G̃* > 0 has q < 46, and q ≥ −48 in the plane, so G̃* = 12π/(46 − q) ≥ 12π/94 ≈ 0.401 > 1/16.

**The sealed answer:** the audit built it from these formulas using exact signs at the four corners of each cell. A cell was left undecided if any of the following could happen inside it:
- it contains the line q = 31 (147 cells);
- it may contain the line G̃* = 64 (69 cells);
- Λ̃* may cross the box boundary (78 cells).

**Types and index.** θ are the eigenvalues of the stability matrix M = ∂β/∂(G̃, Λ̃) with signs reversed.
- **Reading the type:** from the signs of det M, tr M and the discriminant (tr M)² − 4 det M. det < 0 gives r₊₋. A negative discriminant gives c₊ or c₋ by the sign of tr. det > 0 with a positive discriminant gives r₊₊ or r₋₋ by the sign of tr.
- **Index identity:** if β ≠ 0 on the boundary, the sum of indices of the zeros inside equals the winding number along the boundary [6]. A simple zero has index sign(det M), which gives the identity in the abstract.

## 3　The two bundles

**Primary bundle (GeoEnclosure software 1.0, public API only).**
- **Boundary:** the four edges of ∂B are bisected from 42 dyadic nodes in G̃ and u until at least one of β_G̃, β_Λ̃ has a strict sign (depth at most 14 per segment). The sign pairs are mapped to eight sectors, and W is the sum of sector differences.
- **Roots:** B is bisected from 2 × 2 dyadic initial boxes along the axis of larger relative width. A box is excluded if the interval evaluation of some component of β excludes 0. On small boxes the package's `krawczyk.test` certifies UNIQUE_ROOT. Unresolved small boxes are retested as hulls of connected groups (up to 4 rounds).
- **Types:** the root box is contracted by its Krawczyk image (up to 6 times; on stdlib the ends are rounded outwards to a 2⁻⁴⁰ grid), and the signs of det, tr and the discriminant are read over the whole cell. If undecided, the type is fixed at the cell centre; then the cell is split to depth 2 and, on each subcell, over the root box contracted again for that subcell, det and the discriminant (and tr for a complex pair) are shown to be nonzero.
- **Cell splitting:** an undecided cell is split up to 2 levels. A cell is counted only if all subcells give the same combination.
- **Limits and records:**
  - 3,000 box evaluations, depth 16.
  - Ledgers written with `cover.run` and checked with `check.verify`.
  - For parallel runs, results per cell were computed first and looked up in `classify`. The package writes the ledger, so its form is unchanged.
  - The registration was fixed before computation.

**Check bundle.**
- **Counting at the centre:** at the centre of a cell (or subcell), B is divided into a geometric initial grid (120 boxes). Boxes are excluded by interval evaluation, and the Krawczyk test is applied once the logarithmic width is small. Root boxes are shrunk and the type is read.
- **Excluding changes over the cell:** over the whole cell, for each sub-box of B, either β excludes 0 or the Jacobian satisfies one of:
  - det < 0;
  - discriminant < 0 and tr excludes 0;
  - det > 0 and discriminant > 0.

  This rules out roots being created or annihilated, real and complex types exchanging, and a complex pair changing the sign of its real part. Together with β ≠ 0 on the boundary over the whole cell (no root crossing the box boundary, shown under W below), the number and types stay at their centre values over the whole cell.
- **W:** the boundary is subdivided on a logarithmic scale, and β ≠ 0 is shown over the whole cell; the angle intervals at the centre are then chained, fixing the winding number as an integer.
- **Arithmetic:** its own binary64 intervals, rounded outwards with nextafter at each operation. Derivatives use interval dual numbers. π is widened by 2 ulp.
- **Cell splitting:** subcells up to 8 × 8. Different combinations make the cell undecided.
- **Limits:** 20,000 boxes.

## 4　Course to the production runs

**Preparation:** the design was approved on 2026-12-19 and given to both makers. The answer for the check model was sealed before any result, and the SHA-256 of the comparison script was committed in advance.

**Check bundle:** accepted at version 3.
- Version 1 was correct in method, but the ends of the intersection of the Krawczyk image with the box were not rounded outwards. Version 2 fixed this.
- In version 2, a hole was found: because of the rounding of the centre and half-width that map the box to [−1, 1]², the image could fail to cover the box edge by about 1 ulp. The audit had missed this in version 1. Version 3 fixed it.
- The small-trial tables were byte-identical across the three versions.

**Primary bundle:** accepted conditionally at version 3.
- **Version 1:** correct formulas and logic, but the limits differed among registration, code and records, and equal-width splitting of the boundary stopped all 24 trial cells of the main model at the boundary.
- **Version 2:** logarithmic scales improved the check model, but every counted cell of the main model was "no fixed point".
- **Version 3:** higher limits. The main-model trial could not run within the time limit of the maker's workspace.
- **Acceptance trial:** run on the research PC against criteria fixed in advance by the audit: no exception, the ledger check passes, and at least one cell with roots counted. It counted 12 of 24 cells, one with roots, meeting the minimum.

**Production:** from 15:14 JST on 2026-12-19 on the research PC, isolated with bwrap.
- Primary bundle: both models in 361 s (10 parallel workers); ledger check OK for both.
- Check bundle: 1,164 s for the main model, 345 s for the check model.

All exit codes were 0. The tables were opened after their hashes were recorded and compared with the sealed answer.

## 5　Results

**Main model:**

| Combination (n, r₊₊, r₊₋, r₋₋, c₊, c₋) | Primary | Check |
|---|---:|---:|
| (0,0,0,0,0,0) no fixed point | 2,642 | 2,707 |
| (1,1,0,0,0,0) one, both θ positive | 139 | 686 |
| (2,1,1,0,0,0) two | 0 | 409 |
| Undecided | 1,315 | 294 |

**Breakdown:** the 2,781 cells counted by both had the same six numbers and W. No cell was counted by the primary bundle only. 1,021 cells were counted by the check bundle only, and 294 were undecided by both.

**W:** in both bundles, cells with no fixed point have W = 0, with one fixed point W = 1, and with two W = 0. W changes from 1 to 0 between the two-fixed-point band and the one-fixed-point region. The undecided band between them therefore contains parameter values with β = 0 on the boundary (a fixed point on the box edge).

**Reasons for undecided cells:**
- Primary: inner search limit 943, boundary 305, both 67.
- Check: degeneracy 169, boundary 125.

**Primary ledger:**
- Claimed: 3,637 leaves, volume 1465/2048.
- Undecided: 4,664 leaves.
- Calls: 16,601 / 50,000.

**Check model:**

| Combination | Sealed answer | Primary | Check |
|---|---:|---:|---:|
| (0,0,0,0,0,0) | 1,809 | 1,892 | 1,899 |
| (1,1,0,0,0,0) both θ positive | 1,800 | 1,288 | 1,035 |
| (1,0,1,0,0,0) θ of opposite signs | 193 | 0 | 192 |
| Undecided | 294 | 916 | 970 |
| Counted in total | 3,802 | 3,180 | 3,126 |

**Region of opposite signs:** the fixed point with θ of opposite signs appears for q > 31 (θ₂ = 4(q − 31)/(q − 46) < 0), in a band on the right of the plane. Only the check bundle counted it cell by cell. The primary bundle counted 33 such leaves inside cells but could not count any whole cell.

**Against the answer:** neither bundle counted any cell with a value different from the answer.
- Counted in agreement: primary 3,090, check 3,036.
- Undecided where the answer counts: primary 712, check 766.
- Counted where the answer is undecided: the same 90 cells in both, all "no fixed point"; see the abstract and §6.

## 6　What was checked

- **Agreement:** no conflict in the six numbers or W in cells counted by both (2,781 main, 2,679 check).
- **Identities:** in every counted cell of all four tables, n equals the sum of the types and r₊₊ + r₋₋ + c₊ + c₋ − r₊₋ = W.
- **Sealed answer:** before opening, the seal hashes were confirmed (answer 4509fa01…130f, script 7dc19ed1…b660, zip a4b0d9d5…396c). The comparison script (5bf6fc83…8b89) was used as committed before any result was received.
- **The 90 cells left undecided by the answer:**
  - **When:** checked by the audit after the seal was opened.
  - **Formulation:** the condition for a fixed point in the box (G̃* ≤ 64, Λ̃* ∈ [−64, 15/32]) becomes linear inequalities in the cell for each sign of q − 31.
  - **Method:** the feasible region was clipped from the cell square in exact rationals. For G̃* ≤ 64 the upper bound of 46 − 3π/16 was used; if the region is empty under this bound, the true region is empty.
  - **Closed inequalities:** all inequalities are closed (≤), so fixed points on the box boundary and points on the line q − 31 = 0 are included. The four cells around the degenerate point q = 31, B = 0 at (44, 35/2) therefore fall on the non-empty side (all four did).
  - **Result:** the region is empty in all 90 cells.
  - **Remaining cells:** the check covered 216 of the 294 cells left undecided by the answer: 147 containing the line q = 31 and 69 that may contain G̃* = 64. Of these, 90 are empty; in the other 126 the region is not empty, and both bundles left them undecided. The 78 cells undecided because Λ̃* crosses the box boundary were not counted by either bundle and are outside this check.
- **Hashes:** the SHA-256 of the six tables and ledgers received match the research PC's report.
- **Ledgers:** the primary ledgers passed `check.verify` on the research PC.

## 7　What this shows and what it does not

**It shows:**
- Two bundles with different methods agree, in the six numbers and W, in every cell both counted.
- Neither bundle counted any cell with a value different from the sealed answer for the perturbative approximation.
- The index identity holds wherever either bundle counted.
- Three combinations appear in the counted cells of the main model, and where they lie in the plane.

**It does not show:**
- **Boundaries:** it does not locate the boundaries of the regions or give their equations.
- **Completeness:** the three combinations need not be all; undecided cells may hold others (complex θ, for example).
- **Outside the box:** nothing is said about fixed points outside B.
- **Meaning of a boundary:** by the reference computation, the boundary between the two-fixed-point band and the one-fixed-point region is where the saddle crosses G̃ = 64, and so depends on the choice of box. Another box would move it.
- **Second confirmation:** in the main model, 2,781 cells have a second confirmation, and only 139 of them have roots. All 409 cells of the two-fixed-point band were counted by the check bundle only.
- **Replaying decisions:** the probes in the primary ledgers are linear combinations of the matter numbers (coefficients), not the quantities used to decide (signs of β, det, and so on). The ledgers allow checking the splitting, the accounting and the coefficients, but each decision can only be checked by rerunning the frozen code. The check bundle has no ledger.

**On physics, nothing is claimed about:**
- whether asymptotic safety is correct;
- the validity of the truncation, cutoff, gauge or one-loop approximation;
- which fixed points are physically meaningful (including DEP's selection);
- whether the second fixed point is an artifact of the approximation.

A counted cell is a statement, by interval arithmetic, about every (N_S, N_D) in the cell; it is not a proof. The evidence grade remains DIAGNOSTIC_ONLY.

## 8　Deviations, failures and stops

1. **Sealed answer sent with builder files.** The audit sent the sealed answer zip to the Judge in the same message as the files for the primary maker. The Judge attached it to the primary maker, and the package zip was missing.
   - **Maker:** reported that it had not opened the answer.
   - **Judge's ruling:** the maker restarted in a new conversation.
   - **Afterwards:** the sealed answer is never sent together with builder files.
2. **An audit slip.** While auditing version 3 of the primary bundle, the audit began to compare two trial cells of the check model with the answer's formulas in its head. The design forbade comparing trials with the answer before the production runs ended. Nothing from it was used in the audit records or requests.
3. **Rounding gaps in the check bundle (versions 1 and 2).** As in §4. The gap in version 2 had been missed by the audit in version 1.
4. **Registration and code of the primary bundle.** In version 1 the limits differed in three places. In version 2 the relative-width condition for calling Krawczyk differed between the registration (≤ 1/4) and the code (≤ 1 in the registration's terms). In version 3 the condition was missing from the registration; the audit recorded the code's condition as a supplement.
5. **Moving roots in two dimensions.** Most undecided cells of the primary bundle hit INNER_LIMIT. We presume the cause is roots moving with the parameters across splits of the box (inferred from the maker's findings and the audit's reading, not from per-cell search records). The maker retested hulls, which was not enough for the main model. This is likely the two-dimensional form of the package weakness found in 6-1 (fix log item 1). The `roots1d` tool added in package 0.4.0 works in one dimension and does not reach this case.
6. **Acceptance criterion.** The criterion for the primary bundle was a minimum fixed by the audit before the trial (at least one cell with roots counted). It counted one, and the audit expected most cells with roots to stay undecided in production. The criterion was not changed.
7. **Caution in the answer.** The comparison script counts "counted where the answer is undecided" as an overclaim. The 90 such cells arose from the answer's caution, and the post-hoc check showed the bundles correct (§6). The script's definition was kept and the post-hoc check recorded separately.
8. **A wrong remark in the answer's script.** The docstring of the script that generated the answer says "at n = 31 there is no fixed point" (its n is our q) and missed the case B = 0 (§2). The answer leaves every cell containing the line q = 31 undecided, so its values are unchanged. Found by review 1.
9. **Publication step.** The first push of the comparison record, results and opened answer was stopped by an automatic safety check. It was pushed again at the Judge's explicit request.

## 9　Reproduction

The package of records will contain:
- this note, Figure 1 and its script;
- the primary bundle, versions 1–3 (registration, code, small trials, SOFTWARE_FINDINGS), and the package used, 0.3.2 (GeoEnclosure software 1.0);
- the primary bundle's production tables, ledgers and CLAIMS;
- the check bundle, versions 1–3, and its production tables;
- the sealed answer, the script that generated it, the comparison script and its output;
- the two post-hoc check scripts;
- the design, rulings, requests, audits and research-PC records.

## Use of AI

- **GeoEnclosure software:** written by ChatGPT (OpenAI) under the author's direction.
- **Primary bundle:** written by Gemini (Google), given only the package zip and its documents, the design, the request and the DEP paper.
- **Check bundle:** written by Muse (Meta), without seeing the package or the primary bundle.
- **Runs on the research PC:** a separate ChatGPT conversation.
- **Design of the experiment, audit, sealed answer, comparison, post-hoc checks and drafts:** Claude (Anthropic).
- **Reviews of this note:** review 1 and its re-review by ChatGPT (OpenAI, 6.2); review 2 by Claude Code (Anthropic); review 3 by Gemini (Google; from the same AI model family as the maker of the primary bundle); the check that the English and Japanese versions agree by ChatGPT (OpenAI, 6.2).

Decisions and responsibility rest with the author.

## References

(Identifiers and bibliographic details were checked by the audit with web searches.)

[1] P. Donà, A. Eichhorn, R. Percacci, Matter matters in asymptotically safe quantum gravity, Phys. Rev. D 89, 084035 (2014). doi:10.1103/PhysRevD.89.084035, arXiv:1311.2898.
[2] M. Reuter, Nonperturbative evolution equation for quantum gravity, Phys. Rev. D 57, 971 (1998). arXiv:hep-th/9605030.
[3] P. Donà, A. Eichhorn, R. Percacci, Consistency of matter models with asymptotically safe quantum gravity, Can. J. Phys. 93, 988–994 (2015). doi:10.1139/cjp-2014-0574, arXiv:1410.4411.
[4] N. Alkofer, F. Saueressig, Asymptotically safe f(R)-gravity coupled to matter I: the polynomial case, arXiv:1802.00498.
[5] J. Biemans, A. Platania, F. Saueressig, Renormalization group fixed points of foliated gravity-matter systems, JHEP 05 (2017) 093. doi:10.1007/JHEP05(2017)093, arXiv:1702.06539.
[6] J. W. Milnor, Topology from the Differentiable Viewpoint, University Press of Virginia (1965).
