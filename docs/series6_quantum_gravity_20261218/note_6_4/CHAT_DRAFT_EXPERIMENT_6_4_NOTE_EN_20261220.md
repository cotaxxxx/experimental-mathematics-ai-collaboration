# GeoEnclosure Experimental Mathematics 6-4: Where Does a Black Hole Shadow Become Flat? — In the Counted Cells, No Flat Line Is Visible at 45°
## The quantum-corrected model of 6-1 was made to rotate, and two independent bundles counted, cell by cell, whether the extremal shadow edge has a flat line. They agree in every cell both counted, and neither counted a value different from the sealed answers for the check model. As far as the counted cells show, the larger γ is, the more the region with a flat line shrinks toward small w, and a wide region appears where a horizon exists but no flat line appears even at extremal spin

2026-12-20 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-1 doi:10.5281/zenodo.25415507
- Experimental Mathematics 6-2 doi:10.5281/zenodo.25416800
- Experimental Mathematics 6-3 doi:10.5281/zenodo.25429411

## Summary

GeoEnclosure is a way of working assembled from existing theory. The steps are:
1. **Decide what to measure.**
2. **Enclose the values with interval arithmetic.**
3. **Read the signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the fourth in series 6 (candidate theories of quantum gravity). It rotates the model of 6-1 and counts one property of the shadow's shape in each cell of the same plane. No number is claimed as proven. The evidence grade is DIAGNOSTIC_ONLY.

**Question.** Seen edge-on, one side of the shadow edge of a rotating black hole becomes straighter as the spin grows. For Kerr at extremal spin a = M, part of the edge becomes a truly straight line (the NHEKline [2, 3]), visible only to observers inclined more than about 47° from the spin axis [2]. What happens to this flat line when the quantum-corrected model of 6-1 [7] is made to rotate?

**Model.** Replace the Kerr mass M by the mass function m(r) of 6-1 (the Gürses–Gürsey form [4], a form often used for rotating regular black holes [5, 6, 8]). M = 1, and r is the Boyer–Lindquist radius.

  m(r) = r³ / (r³ + w(r + γ)),　Δ(r) = r² + a² − 2 m(r) r

At a = 0 this is the model of 6-1, and at w = 0 it is Kerr. The plane (w, γ) ∈ [0, 1] × [0, 8] is divided into 64 × 64 closed cells. Cell (i, j) is w ∈ [i/64, (i + 1)/64], γ ∈ [j/8, (j + 1)/8]. This way of rotating the model is one modelling choice; it is not a rotating spacetime derived from asymptotic safety (such as that of Reuter–Tuiran [9]). A metric of the same form was built by Torres with the Newman–Janis procedure [11], and Kumar et al. studied its shadow [12].

**Four numbers.** For each cell we count (k, e90, e60, e45).
- **k:** 1 if there is a non-degenerate horizon before rotation (a = 0), otherwise 0. Equivalently, 1 if there is a positive extremal spin a_e² > 0 (§2). At the boundary where the a = 0 horizon is exactly double (such as w = 1 at γ = 0), this definition gives 0, but cells containing that boundary are left undecided.
- **e90, e60, e45:** at extremal spin, 1 if the shadow edge seen by a distant observer at 90°, 60° or 45° from the spin axis has a flat line (a straight part of the edge) of positive length, otherwise 0. If k = 0, they are 0.

A cell is **counted** only if the four numbers are determined uniquely for every (w, γ) in the cell and the non-degeneracy conditions (collected in §2) are shown over the whole cell. Otherwise it is undecided.

**Check model.** The model with γ replaced by 0 in m(r) is counted on the same 4,096 cells. The γ coordinate of a cell is not used, so the answer depends only on w and the 64 cells of each column should have the same value. Its critical values are found exactly as roots of resultants. The audit turned them into cell-by-cell answers and sealed them with SHA-256 before receiving either result.

**Two bundles.** A bundle is an independently built implementation together with its record (code, a registration fixed before computing, ledgers and cell tables). Both bundles received the same design and re-derived the formulas from m(r) themselves. The audit made the cell-by-cell answers for the check model, sealed them, and gave them to neither bundle.
- **Primary bundle:** used only the public API of GeoEnclosure component 0.4.0 (not published on Zenodo; the same zip as in 6-3), with the stdlib backend. It decides whether there is a horizon from the sign of a polynomial value, finds r* with root windows from `roots1d.isolate`, and tightens enclosures with the mean-value form.
- **Checking bundle:** written without seeing the component, the primary bundle or their documents. It uses its own binary64 intervals, rounded outward at every operation, and shows over the whole cell a window for r* and that A is smaller outside the window. Standard library only.

**Consistency conditions.** Φ(c) decreases in c, so every counted cell should satisfy e45 ≤ e60 ≤ e90, and k = 0 should imply that all e are 0. Both bundles were built to stop if this broke. No cell broke it.

**Results** (research PC, one run each):

| | Main model | Check model (γ = 0) |
|---|---:|---:|
| Cells | 4,096 | 4,096 |
| Counted by both | 3,571 | 3,776 |
| **Conflicts (four numbers)** | **0** | **0** |
| Primary bundle: counted / undecided | 3,571 / 525 | 3,776 / 320 |
| Checking bundle: counted / undecided | 3,790 / 306 | 3,840 / 256 |
| Sealed answer: counted / undecided | — (no answer) | 3,904 / 192 |
| Cells counted with a value different from the answer | — | 0 for both |
| Cells counted where the answer is undecided | — | 0 for both |
| Violations of the consistency conditions | 0 for both | 0 for both |

**Check against the sealed answer.** At γ = 0 there are three boundaries (there is none at 45°).
- **Edge-on (e90):** w = (14√3 − 15)/16 ≈ 0.57804 (the root of 256w² + 480w − 363).
- **60° (e60):** w ≈ 0.30812 (a root of 1679616w⁴ + 1386720w³ − 1163195w² + 223974w − 14283).
- **Horizon (k):** w = 1 (the same as γ = 0 in 6-1).
- **45°:** no flat line anywhere (e45 = 0, as for Kerr).

Neither bundle counted a value different from the answer, or any value where the answer is undecided. Cells that the answer counts but a bundle left undecided: 128 for the primary bundle (2 columns) and 64 for the checking bundle (1 column).

**There is no sealed answer for the main model.** The evidence for the main model is the agreement of two bundles built separately from a shared design, and that the column containing Kerr (w ∈ [0, 1/64]) has the Kerr tuple (1, 1, 1, 0). The checking bundle counted all 64 cells of this column and the primary bundle 13 of them, all as (1, 1, 1, 0).

**What we saw (by-products of the exploration).**
1. **Not visible at 45°.** No counted cell has e45 = 1. Among the counted cells where a flat line appears, the critical angle was never 45° or less. Nothing is said about the 306 cells of the main model undecided by both. For reference, in the floating-point check of review 2 (81 × 300 points), the critical angle was nowhere below the Kerr value 47.06°; this is not something the bundles counted. Since Φ decreases in c, a tuple gives the range of the critical angle (the angle from the spin axis beyond which the flat line is visible): between 45° and 60° for (1,1,1,0), between 60° and 90° for (1,1,0,0), and not visible even at 90° for (1,0,0,0).
2. **It shrinks with γ.** As far as the counted cells show, the region with a flat line shrinks toward small w as γ grows (Figure 1; this is not a proof of monotonicity). In the row j = 0 (γ ∈ [0, 1/8]), flat lines were counted up to w ≲ 0.23 at 60° and w ≲ 0.47 edge-on, but in the row j = 63 (γ ∈ [63/8, 8]) the only cells with a flat line were in the column containing Kerr (w ≤ 1/64).
3. **A horizon, but no flat line.** Even in the row j = 63 (γ ∈ [63/8, 8]) the horizon (k = 1) is counted up to the cells with w ≤ 1/8, and it disappears for w ≥ 9/64 ≈ 0.14. So a band of the tuple (1, 0, 0, 0), where no flat line appears on the shadow edge even at extremal spin, covers a wide part of the plane (597 of the cells counted by either bundle; since every cell counted by the primary bundle was also counted by the checking bundle, this equals the checking bundle's number. It is about 62 % of the 969 cells the checking bundle counted with a horizon. This is a share of cells in the chosen plane, not a physical likelihood). In the reference Figure 2, at w = 0.1 the left edge approaches a straight line for γ = 0, but some roundness remains for γ = 9/2 even close to extremal spin.
4. **Only four tuples.** The tuples in the counted cells are (0,0,0,0), (1,0,0,0), (1,1,0,0) and (1,1,1,0). Along every row as w increases, and along every column as γ increases, the tuple changes in the order (1,1,1,0) → (1,1,0,0) → (1,0,0,0) → (0,0,0,0) and never goes back (an ordering seen in the counted cells only).

**What we learned about the method.**
- **Coverage:** in the main model the primary bundle counted 87.2 % of the plane (3,571 cells) and the checking bundle 92.5 % (3,790 cells). Every cell counted by the primary bundle was also counted by the checking bundle.
- **The checking bundle counted more:** in the main model the checking bundle counted 219 more cells than the primary bundle, in 61 s against 202 s. The subdivision limits and implementations differ, so this alone does not rank the component itself, but under the conditions of this experiment the bundle's own interval arithmetic without the component counted more widely. Of the 219 cells, 51 are in the Kerr column (next item) and about 57 are explained by the same choice of interval end as i = 22 in §5 (the audit's floating-point check; see the note there).
- **The primary bundle's Kerr column:** in the column w ∈ [0, 1/64] of the main model, the primary bundle left 51 cells with large γ undecided. It counted all 64 cells of the same column in the check model (γ = 0), so we read that the stdlib enclosures widened where the w = 0 edge meets large γ.
- **What the component lacked:** the maker of the primary bundle wrote, outside the component, the bisection that tightens the r* window from both ends and the mean-value forms (SOFTWARE_FINDINGS). Also, Φ depends on the root r* of an equation, so it could not be written as an observation expression in the ledger.

![Figure 1](figure_6_4/figure_6_4_en.png)

**Figure 1.** The four numbers (k, e90, e60, e45) of the rotated 6-1 model. Each small square is one closed cell.
- **(a) Main model:** the counted tuple (the checking bundle's value where it counted, otherwise the primary bundle's; where both counted, they are the same).
- **(b) Main model:** which bundle counted.
- **(c) Check model (γ = 0):** the sealed answer, the primary bundle and the checking bundle side by side. Colours as in (a). Pink dashed lines are the sealed boundaries.
- **White:** undecided cells, not a physical boundary as such. They may contain a boundary, or may only have been left undecided at the method's limits.
- **Conflicts:** no cell was counted by both with different values.

![Figure 2](figure_6_4/figure_6_4_2_en.png)

**Figure 2 (reference figure, not a claim).** Shadow edges seen edge-on, drawn by the audit in binary64 floating point; not a result of the cell-wise interval computation. In each panel the spin a approaches the extremal spin a_e. Left (Kerr) and middle (w = 0.1, γ = 0): the left edge approaches a straight line. Right (w = 0.1, γ = 9/2): some roundness remains on the edge even at a/a_e = 0.9999 (the exact limit itself is not drawn). The tuple in each title is the value both bundles counted in the cell containing the point (γ = 9/2 lies on the boundary between rows j = 35 and 36, and both bundles counted (1,0,0,0) in both cells). The small gap near β = 0 is a plotting artefact.

## 1　Where this note stands

**The flat line of the Kerr shadow.** The shadow edge of a rotating black hole was drawn by Bardeen [1]. At extremal spin, part of the edge becomes a vertical straight line. This line is made by light from the near-horizon geometry (NHEK) and is called the NHEKline [2, 3]. It is visible only when the observer is inclined from the spin axis by more than arctan((4/3)^{1/4}) ≈ 47° [2, §1].

**Rotating regular black holes.** Spacetimes obtained by putting the mass function of a spherically symmetric regular black hole into the Kerr form are widely used, through the Newman–Janis procedure or in the Gürses–Gürsey form [4, 5]. Their shadows have been studied for many models [6], and a formula for the shadow edge has been given for general m(r) [8].

**The focus of this note:**
- **Not new:** the 47° of Kerr, and the way to derive the condition for a flat line (expanding the constants of photon orbits near extremality). There is also work on the flat line of the extremal shadow beyond Kerr. For rotating black holes in a modified gravity (MOG), an analogue of the flat line appears and the critical inclination changes [14]. Near-extremal shadows and the flat line have also been studied for Kerr in a plasma [15] and for Kerr–Sen and Kerr–Newman [16]. For another quantum-corrected model (a rotating black hole of semiclassical gravity with a trace anomaly), the NHEKline has been reported to be easily disrupted by the coupling constant [10, §5].
- **Prior work on the same metric:** a metric of the same form as the rotated model of this note (m(r) = r³/(r³ + ζ(r + γM))) was built by Torres [11], and Kumar–Singh–Ghosh [12] studied the size and shape of its shadow. As far as the audit saw, the tables and figures of [12] use a ≤ 0.8 and do not treat extremal spin or the flat line. For another way of rotating in asymptotic safety, Held–Gold–Eichhorn [13] rotate with an angle-dependent form and show a "dent" on the prograde edge of the shadow (they do not treat the flat line).
- **What this note did:** counted whether the rotated 6-1 model has a flat line, with interval arithmetic over whole cells of the (w, γ) plane, with two independent bundles.
- **What kind of experiment:** as in 6-1 to 6-3, the focus is not a physical discovery. It is an experiment in a method for mapping conditions. This time we tried whether the sign of a quantity that depends on a root of an equation (the double horizon r*) can be read over whole cells.
- **Scope of the search:** the survey of prior work is not exhaustive (the audit's search on 2026-12-20). Within it, we found no work studying whether the extremal shadow of this rotated model has a flat line, or its critical angle.

## 2　What is measured

**Formulas.** In the design the audit derived them from m(r), and both makers re-derived them (there was no discrepancy). S(r) = r³ + w r + w γ is positive for r > 0.
- **Horizon:** Δ(r) = 0 ⇔ a² = A(r), with A(r) = 2r⁴/S − r² = r²(2r² − r³ − w r − w γ)/S.
- **Extremal spin:** put A_sup = sup_{r>0} A(r). When A_sup > 0, the supremum is attained at a positive radius; then a_e² = A_sup = max_{r>0} A(r), and the point attaining it is r* (the double horizon). Where there is no horizon, A < 0 and A → 0 as r → 0⁺, so the supremum 0 is not attained. At the boundary where the a = 0 horizon is double (such as w = 1 at γ = 0), the maximum 0 is attained at a positive radius. A′(r) = −2r E(r)/S², with

  E(r) = r⁶ − r⁵ + 2w r⁴ + (2γ − 3) w r³ + (w − 4γ) w r² + 2γ w² r + γ² w²

  r* is the positive root of E (crossing from negative to positive) at which A is largest. For r > 2, A < 0, so r* ∈ (0, 2]. k = 1 ⇔ A_sup > 0.
- **Δ″(r*):** at E(r*) = 0, Δ″(r*) = 2r* E′(r*)/S(r*)².
- **Flat line at extremality:** the constants of spherical photon orbits are given by the Kerr forms with Δ replaced by a general Δ(r), ξ(r) = ((r² + a²)Δ′ − 4rΔ)/(aΔ′) and η(r) = r²(16a²Δ − 16Δ² + 8rΔΔ′ − r²Δ′²)/(a²Δ′²) [8]. Letting a approach a_e from below and following orbits near r = r*, ξ tends to ξ_h = (r*² + a_e²)/a_e and η ranges over (−r*⁴/a_e², η_h], where η_h = r*²(8a_e²/Δ″(r*) − r*²)/a_e². The lower end is the value at the outer horizon, and the upper end the limit moving away from the horizon. This forms the vertical line on the shadow edge. A point on the line has β² = η + a_e²c − ξ_h²c/(1 − c), which increases in η, so whether the length is positive is decided by the value Φ(c) at η = η_h. With c = cos²θ_o, a flat line of positive length is seen from angle θ_o when

  Φ(c) = η_h + a_e² c − ξ_h² c/(1 − c) > 0.

  We count c = 0, 1/4, 1/2 (θ_o = 90°, 60°, 45°).
- **Check with Kerr:** at w = 0, r* = 1, a_e = 1, Δ″ = 2, ξ_h = 2, η_h = 3. Φ(c) = (3 − 6c − c²)/(1 − c) is positive for c < 2√3 − 3 (θ_o > 47.06°). This agrees with arctan((4/3)^{1/4}) in the literature [2].
- **Screen coordinates and the length of the line:** the screen coordinates of a distant observer are α = −ξ/sin θ_o and β = ±√(η + a² cos²θ_o − ξ² cot²θ_o). At extremality ξ = ξ_h, so α is constant and the line is vertical. At the upper end η_h of η, β² = Φ(c), so under the assumptions in the caveats of §2 the length of the line is 2√Φ(c). The bundles count the sign of Φ(c), not the length itself.
- **Non-degeneracy conditions (conditions for counting a cell):** a cell is counted only if the following are shown strictly for every (w, γ) in the cell.
  - For k = 1: A_sup > 0; the maximising point r* is unique and A there is strictly larger than at every other critical point; Δ″(r*) > 0; and Φ(c) ≠ 0 for each counted c.
  - For k = 0: A(r) < 0 for all r > 0.
  - Cells containing the boundary where the horizon disappears (where the maximum 0 is attained at a positive radius; the whole horizonless region also has A_sup = 0, so the value of the supremum does not distinguish them), Δ″(r*) = 0, Φ(c) = 0, or a place where the maximum is equal at two critical points are undecided.
- **Sign polynomial (primary bundle):** clearing denominators, the sign of Φ is the sign of N_Φ(c) = 8(1 − c)a_e² r*² − Δ″(r*)(c a_e² + r*²)² (the denominator (1 − c)a_e²Δ″ is positive).

**Caveats (design §6).**
- What is counted is null geodesics of the background metric and the shadow edge seen by a distant observer. It is not an image of luminous matter or a disk.
- The flat line is a property of **extremal spin**; for a < a_e the edge is slightly curved. How close to flat the edge becomes near extremality is not counted.
- The near-extremal analysis applies the derivation of the Kerr NHEKline to general m(r). That the edge closes as "main curve + flat line" and that there is no other branch of photon orbits are assumptions about the model, not something the bundles count.

**How the sealed answer was made.** At γ = 0, E factors as E = r²(r⁴ − r³ + 2w r² − 3w r + w²). The audit took as boundary candidates the real roots in [0, 1] of the resultants and discriminants of Q = r⁴ − r³ + 2w r² − 3w r + w² with A, Δ″ and the numerators of Φ(c), and checked for each candidate whether the tuples on its two sides differ. The candidate w ≈ 0.2224 (a root of the resultant with the numerator of Φ(1/2)) had the same tuple on both sides and is not a boundary. This root comes from the small root of Q, r ≈ 0.0775 (A ≈ −0.0019 < 0, Δ″ < 0); at the extremal horizon r* ≈ 1.1065, N_Φ(1/2) ≈ −2.05 is negative (pointed out by review 1 and checked by the audit in floating point). Cells containing a boundary value were left undecided, and for the other cells the tuple at the midpoint was recorded. Afterwards, 549 points were compared with a separate floating-point count, with 0 mismatches.

## 3　The two bundles

**Primary bundle (component 0.4.0, public API only, stdlib).**
- **k:** P_A(r) = 2r² − r³ − w r − w γ has a local maximum at r₊ = (2 + √(4 − 3w))/3, and P_A(0) = −wγ ≤ 0. Hence k = 1 ⇔ P_A(r₊) > 0. The sign of P_A(r₊) is read over the whole cell.
- **Range of r*:** since A(r) < 2r, for a lower bound a₀ of A(r₊), A < a_e² when r ≤ a₀/2. So r* lies inside [r_lo, 2], where r_lo is a negative power of 2 not exceeding a₀/2.
- **Window for r*:** `roots1d.isolate` is applied to E and E′, and windows with E′ > 0 under complete (the mark that, for every parameter in the cell, each window holds exactly one simple root and there is no other root) are the candidates for the maximum. If there are several, the one whose enclosure of A is strictly above the others is r*. The two ends of the window are tightened by bisection as long as the sign of E at a point is certain over the whole cell (its own code).
- **Enclosures:** A and Δ″ are enclosed by the intersection of the mean-value form and the natural enclosure (its own code).
- **e:** the sign of N_Φ(c) is read over the window × the cell.
- **Subdivision:** a cell not decided is bisected alternately in w and γ, up to 4 levels. It is counted only if all sub-cells have the same tuple.
- **Record:** `cover.run` made the ledgers, and `check.verify` checked the subdivision and accounting (within the production run it was called without selecting leaves; the observation expressions were replayed separately after the run, §6). The observation expressions are r₊ and P_A(r₊) (the quantity deciding k). The window for r* and Φ are not in the ledger. The ledger leaves are not the 64 × 64 cells themselves. The main-model ledger covers the plane with boxes no larger than one cell, split up to 4 more times inside a cell where needed (11,007 leaves); the cell table counts a cell when all of its leaves were decided with the same four numbers. The check model does not depend on γ, so its ledger is over w alone: the 64 columns, split where needed (105 leaves), with each column's result written to all 64 cells of that column.

**Checking bundle.**
- **Interval arithmetic:** its own binary64 intervals, rounded outward with nextafter at every operation. Partial derivatives come from dual numbers with interval coefficients, and the intersection of the mean-value form and the natural enclosure is used.
- **Window for r*:** at the centre of the cell a candidate r_c is made in floating point (not used for decisions), and on the window [r_c − h, r_c + h] it shows over the whole cell that E(left end) < 0 < E(right end) and E′ > 0 on the window. It takes the widest and the narrowest windows satisfying this.
- **k = 1:** shows a lower bound b_lo > 0 of A(r_c).
- **Global maximum:** shows A(r) − A(r_c) < 0 outside the wide window by bisection in r (near 0, A ≤ 2r ≤ b_lo/2; for r > 2, A < 0).
- **k = 0:** tried only when the lower end w_lo of w is positive. On (0, w_lo/4], A < 0 follows from the formula; elsewhere A < 0 is shown by bisection.
- **e:** Φ is enclosed over the narrowest window × the cell.
- **Subdivision:** up to 6 levels in w and 4 in γ for the main model, and 10 in w for the check model. If different tuples appear, the cell is undecided as MIXED.

## 4　The course up to the production run

**Preparation:** the design was approved on 2026-12-20 and given to the two makers. The sealed answer and the comparison script were sealed and committed before either result.

**Primary bundle:** accepted at version 2.
- **Version 1:** not accepted. The code in the zip differed from the code that ran the small trial (§8 item 1).
- **Version 2:** the counting is the same as in version 1, with the mean-value form and the window bisection added to the enclosures (§8 item 2). The small trial counted 18 of 24 main-model cells and 21 of 24 check-model cells.

**Checking bundle:** accepted at version 1. The formulas, interval arithmetic, windows and the argument for the global maximum were correct. The small trial counted 21 of 24 main-model cells and 20 of 24 check-model cells. All 17 tests passed.

**Production:** run on the research PC from 07:17 JST on 2026-12-20, isolated with bwrap (no network).
- **Primary bundle:** before the run, the small trial in the bundle was rerun and the two ledgers were confirmed byte-identical. Main model 202 s, check model 1 s.
- **Checking bundle:** before the run, the small-trial tables were confirmed byte-identical. Main model 61 s, check model 29 s.

All exit codes were 0. The tables were opened after their hashes were recorded and compared with the sealed answer.

## 5　Results

**Main model:**

| Tuple (k, e90, e60, e45) | Primary | Checking | Both |
|---|---:|---:|---:|
| (0,0,0,0) no horizon | 2,818 | 2,821 | 2,818 |
| (1,0,0,0) horizon, no flat line even at 90° | 567 | 597 | 567 |
| (1,1,0,0) flat line at 90°, not at 60° | 72 | 188 | 72 |
| (1,1,1,0) flat line at 60° and 90°, not at 45° | 114 | 184 | 114 |
| Undecided | 525 | 306 | 306 (undecided by both) |

**Breakdown of cells:** all 3,571 cells counted by both had the same four numbers. 0 cells were counted by the primary bundle alone, 219 by the checking bundle alone, and 306 were undecided by both.

**Boundaries by row (cells counted by either bundle):** the last column with value 1 and the first column with value 0 (i, w = i/64).

| Row j of γ (γ ∈ [j/8, (j+1)/8]) | e60: last 1 / first 0 | e90: last 1 / first 0 | k: last 1 / first 0 |
|---|---|---|---|
| 0 | 14 / 20 | 29 / 38 | 55 / none |
| 8 | 5 / 7 | 12 / 15 | 30 / 34 |
| 16 | 2 / 4 | 7 / 10 | 21 / 24 |
| 32 | 1 / 3 | 4 / 6 | 12 / 15 |
| 48 | 0 / 2 | 2 / 4 | 9 / 11 |
| 63 | 0 / 3 | 0 / 3 | 7 / 9 |

(The row j = 0 has no cell with k = 0 because, for γ ∈ [0, 1/8], the w where the horizon disappears moves from about 0.891 (γ = 1/8) to 1 (γ = 0) and crosses every cell with w ≥ 57/64. This row has no cell with k = 0 only. Cell i = 56 was undecided because of the enclosure width.)

**Reasons for undecided cells:**
- Primary bundle: main model SIGN 446 (a sign not decided within the limits), BOUNDARY 58 (different tuples in sub-cells), INNER_LIMIT 21 (a root window not decided within the limits). Check model SIGN 256, BOUNDARY 64.
- Checking bundle: main model PHI_SIGN 281 (the sign of Φ not decided), K_SIGN 25 (the sign of a_e² not decided). Check model PHI_SIGN 256.

**Check model (by column):**

| | Sealed answer | Primary | Checking |
|---|---|---|---|
| Cells counted | 3,904 | 3,776 | 3,840 |
| Undecided columns (i) | 19, 36, 63 | 19, 22, 36, 37, 63 | 19, 36, 37, 63 |

- **Undecided in the sealed answer:** the columns containing a boundary value. w ≈ 0.30812 is in i = 19, w ≈ 0.57804 in i = 36, and w = 1 in i = 63.
- **i = 37:** the left end of the column, 37/64 = 0.578125, is only 8.1 × 10⁻⁵ from the boundary 0.57804, and neither bundle could tighten its enclosures enough.
- **i = 22:** a column far from the sealed boundaries, but the primary bundle left all 64 cells undecided as SIGN (a sign not decided within the limits). The cause was not the width of the enclosures but the choice of the interval on which roots are counted. The primary bundle counts the roots of E on [r_lo, 2], with the left end r_lo the largest power of 2 not above half a lower bound of A(r₊). A small root of E that plays no part in the shadow (a local minimum of A, where A < 0) crosses r_lo = 1/8 exactly at w = 11/64 + √2/8 ≈ 0.3487, inside this column. When a root crosses an end, the sign of E there is not decided over the whole cell, so the component returns SIGN as specified, and splitting the cell always leaves the small cell containing the crossing. The audit read the primary bundle's code (without running it) and checked this with the floating-point script `endpoint_crossing_scan_6_4.py`. In the check model the only column where a root crosses the end is i = 22; in the main model there are 71 such cells, of which the primary bundle left 68 undecided (the script uses the exact value of A(r₊) in place of the primary bundle's enclosure and samples each cell on 41 × 41 points, so near a switch of r_lo the count can differ slightly; the recount in check 3, on 9 × 9 points, gave 69). Undecided cells claim nothing, so the counted values are not affected.
- **Values within a column:** neither bundle's value changed within a column (the same w). The answer does not depend on γ.

## 6　What was checked

- **Agreement:** in the cells counted by both, there is no conflict in the four numbers (main model 3,571, check model 3,776).
- **Consistency conditions:** in every counted cell of the four tables, k = 0 ⇒ e = 0 and e45 ≤ e60 ≤ e90 hold.
- **Sealed answer:**
  - **Checking the seal:** before opening, the hashes were confirmed to match the seal (answer 58259e35…, script 8116a791…, floating-point check script c4e07941…, its output 3dec5405…, log 7ff43204…, zip 20b2c317…). The comparison script (0966c48b…) was used as committed before the results were received.
  - **Checks after making it:** the sealed answer was compared at 549 points with a separate floating-point count, with 0 mismatches.
- **Hashes:** the SHA-256 of the 4 tables, the 2 ledgers of the primary bundle and the 3 logs received matched the research PC's report.
- **Ledgers:** the two ledgers of the primary bundle passed the structure and accounting checks of `check.verify` within the production run. The `limits` in the headers match the registered limits.
- **Ledger replay:** after the production run, on the research PC, every leaf of the two ledgers was passed to `check.verify`, which recomputed the observation expressions with the component's interval arithmetic (the audit's script `ledger_replay_6_4.py`, component 0.4.0, stdlib, in isolation with the network cut). All 22,224 observation expressions of the 11,112 leaves (11,007 for the main model, 105 for the check model) matched the intervals in the ledgers (0 mismatches, 3 s). This shows that the ledgers are consistent with themselves; it is not an independent proof.
- **Reproduction:** the small trials of both bundles were byte-identical in the makers' environments and on the research PC.

## 7　What this shows and what it does not

**It shows:**
- That two bundles with different methods agreed in every cell both counted.
- That in the check model neither bundle counted a value different from the sealed answer.
- That the consistency conditions hold wherever either bundle counted.
- That four tuples appear in the counted cells of the main model, and where they lie in the plane.

**It does not show:**
- **Location and formula of the boundaries:** it does not fix the location of the main model's boundaries (the relation between w and γ where the flat line disappears) and gives no formula for them.
- **Completeness of the tuples:** the four tuples need not be all. Undecided cells may hold other tuples.
- **The main model's answer:** there is no sealed answer for the main model, and agreement of two bundles is not a proof of correctness. The check model (γ = 0) does not test the terms of the model containing γ (2γw r³, −4γw r², 2γw² r and γ²w² in E, and wγ in S). Review 2 separately compared the table of boundaries by row with a floating-point computation and found no contradiction (for reference).
- **Shared design:** the agreement and the check model test whether the implementations counted the design's Φ correctly. An error in the design's formula for Φ itself would not be found by either. The formula for Φ was checked by the Kerr values and by the two reviews (re-derivation with sympy and numerical checks).
- **Limits of independence:** the parts added in component 0.4.0 were written by the same AI model family as the audit. The sealed answer was also made by the audit. For the main model, the checks outside the audit's family are the two bundles (§Use of AI). The floating-point checks of review 2 cited for reference in the text are also by the same model family as the audit.
- **Reproducing the decisions:** the observation expressions in the primary bundle's ledgers are only the quantity deciding k; the r* window and the sign of Φ are not in the ledger. The ledger can check the subdivision, accounting and the quantity deciding k, and the full replay did so (§6), but checking the decisions on e requires rerunning the frozen code. The checking bundle has no ledger.
- **Near-extremal assumptions:** the flat-line condition Φ > 0 rests on the near-extremal expansion and on assumptions about the shape of the edge (caveats of §2). The bundles counted the sign of Φ, not the shape of the edge itself.

**It claims nothing about physics:**
- That this rotated model represents a rotating black hole of asymptotic safety
- Images of luminous matter or disks, or comparison with observations (such as the Event Horizon Telescope)
- The shape of the edge at non-extremal spin
- Changes in time such as evaporation or instability

A counted cell is a statement, by interval arithmetic, about all parameters in the cell, not a proof. The evidence grade remains DIAGNOSTIC_ONLY.

## 8　Record of deviations, failures and stops

1. **Version 1 zip of the primary bundle.** The code in the zip differed from the code that ran the small trial. The code inside was the version before the fixes; it wrote an evidence grade the component does not accept, so it could not run as it was. The ledgers inside had been produced by the fixed code. We read that the maker's working environment had been reset partway and the zip was assembled from old files. The audit did not accept it, and asked that version 2 be confirmed by extracting the assembled zip again, rerunning the trial and checking that the ledgers are the same.
2. **Change of limits in the primary bundle.** In version 1, after a trial timed out once, the maker lowered the subdivision levels from 6 to 4 and the window tightening from 20 to 10, and added rounding of r_lo down to a negative power of 2. Version 2 added the mean-value form and the window bisection after seeing the results of the version-1 trial (almost no k = 1 cells counted). The changes were made by looking at whether cells could be decided, not at the cells' answers. Both are disclosed at the top of the registration.
3. **The audit's side.** The audit produced the check model's boundary values at design time, so it read both bundles' small-trial tables knowing them. No comparison was made. The acceptance decisions rest only on reading the code and documents.
4. **Estimate of the production time.** The audit estimated the primary bundle's production run at about 3 hours from the trial; it took 3 min 24 s. This is because the 24 trial cells were concentrated near boundaries and the research PC is fast.
5. **Relay of the outputs.** The research PC packed the outputs into 2 zips, but what reached the audit was the files inside, relayed one by one, with the table contents displayed in the conversation. The audit then checked the hashes, which all matched. The hashes of the zips themselves were not checked.
6. **Component 0.4.0 not published.** As in 6-3, the counting uses a component with no version on Zenodo. The zip used (SHA-256 bf9363c2…9b29c8) is included in the package.
7. **Material for fixing the component.** To be used for the next version (GE fix log rows 14–18).
   - A quantity that depends on a root of an equation (Φ) cannot be written as an observation expression in the ledger.
   - With stdlib, passing an end point obtained from a square root directly to `roots1d.isolate` makes rational denominators blow up and the computation extremely slow.
   - The error message for the evidence grade does not say which value is accepted.
   - In cells containing the w = 0 edge, the enclosures widen where γ is large.
   - In column i = 22 of the check model, a root moving with the parameters crossed an end of the `roots1d.isolate` interval, so the whole call returned SIGN (§5). The reason code did not say where it stopped (the cause was found by reading the code).

8. **Errors in drafts of the note.** In a draft, the note to the table of boundaries by row in §5 (why the row j = 0 has no cell with k = 0) wrongly said that "neither bundle could show it"; corrected after review 2. The gap 8.1 × 10⁻⁵ in §5 written as 8.5, and the wording on the supremum and maximum in §2, were also corrected after reviews.

## 9　Reproduction

The package contains:
- the note and Figures 1 and 2, with their scripts
- the primary bundle (registration, code, small trial, SOFTWARE_FINDINGS) and the component 0.4.0 zip used
- the primary bundle's production tables, ledgers, CLAIMS and run.log
- the checking bundle (design document, code, tests, small trial) and its production tables and logs
- the sealed answer, the script that made it, the audit's floating-point check, the comparison script and its outputs, the ledger replay script and its output
- the records of the design, rulings, requests, audits and the research PC

## Use of AI

- **GeoEnclosure software (1.0, component 0.3.2):** made by ChatGPT (OpenAI) on the author's instructions.
- **Parts added in component 0.4.0:** written by Claude (Anthropic). Both outside reviews of component 0.4.0 were by Claude Code (Anthropic).
- **Primary bundle:** made by Gemini (Google), given only the component zip and its documents, the design and the request.
- **Checking bundle:** made by Muse (Meta), given only the design and the request, without seeing the component or the primary bundle.
- **Runs on the research PC:** a separate ChatGPT (OpenAI) conversation.
- **Experiment design, audit, sealed answer, comparison, drafts and figures:** Claude (Anthropic).
- **Reviews of the note:**
  - Review 1: ChatGPT 6.2 (OpenAI), which re-checked the formulas and critical values with sympy.
  - Review 2: Claude Code (Anthropic; the same model family as the audit), which checked the formulas, the boundaries and the table of boundaries by row with sympy and floating point.
  - Japanese/English check and final review: ChatGPT 6.2 (OpenAI).
  - Japanese/English check 2: Gemini (Google; the maker of the primary bundle, so this check covers a note that includes its own bundle).
  - Japanese/English check 3: Claude Code (Anthropic; the same model family as the audit; English version 1.0 only; also a re-check of review 2).

Judgement and responsibility rest with the author.

## References

(Identifiers and bibliographic data were checked by the audit by search.)

[1] J. M. Bardeen, Timelike and null geodesics in the Kerr metric, in Black Holes (Les Astres Occlus), eds. C. DeWitt and B. S. DeWitt, Gordon and Breach, New York (1973), pp. 215–239.
[2] S. E. Gralla, A. Lupsasca, A. Strominger, Observational signature of high spin at the Event Horizon Telescope, Mon. Not. R. Astron. Soc. 475, 3829–3853 (2018). doi:10.1093/mnras/sty039, arXiv:1710.11112.
[3] A. Lupsasca, A. P. Porfyriadis, Y. Shi, Critical emission from a high-spin black hole, Phys. Rev. D 97, 064017 (2018). doi:10.1103/PhysRevD.97.064017, arXiv:1712.10182.
[4] M. Gürses, F. Gürsey, Lorentz covariant treatment of the Kerr–Schild geometry, J. Math. Phys. 16, 2385–2390 (1975). doi:10.1063/1.522480.
[5] C. Bambi, L. Modesto, Rotating regular black holes, Phys. Lett. B 721, 329 (2013). doi:10.1016/j.physletb.2013.03.025, arXiv:1302.6075.
[6] A. Abdujabbarov, M. Amir, B. Ahmedov, S. G. Ghosh, Shadow of rotating regular black holes, Phys. Rev. D 93, 104004 (2016). doi:10.1103/PhysRevD.93.104004, arXiv:1604.03809.
[7] A. Bonanno, M. Reuter, Renormalization group improved black hole spacetimes, Phys. Rev. D 62, 043008 (2000). doi:10.1103/PhysRevD.62.043008, arXiv:hep-th/0002196.
[8] N. Tsukamoto, Black hole shadow in an asymptotically flat, stationary, and axisymmetric spacetime: The Kerr–Newman and rotating regular black holes, Phys. Rev. D 97, 064021 (2018). doi:10.1103/PhysRevD.97.064021, arXiv:1708.07427.
[9] M. Reuter, E. Tuiran, Quantum gravity effects in the Kerr spacetime, arXiv:1009.3528 (journal publication not checked).
[10] Z. Zhang, Y. Hou, M. Guo, Observational signatures of rotating black holes in the semiclassical gravity with trace anomaly, Chinese Physics C (volume and pages not checked). doi:10.1088/1674-1137/ad432b, arXiv:2305.14924.
[11] R. Torres, Non-singular quantum improved rotating black holes and their maximal extension, arXiv:1702.03567 (journal publication not checked).
[12] R. Kumar, B. P. Singh, S. G. Ghosh, Shadow and deflection angle of rotating black hole in asymptotically safe gravity, arXiv:1904.07652 (journal publication not checked).
[13] A. Held, R. Gold, A. Eichhorn, Asymptotic safety casts its shadow, J. Cosmol. Astropart. Phys. 06 (2019) 029. doi:10.1088/1475-7516/2019/06/029, arXiv:1904.07133.
[14] M. Guo, N. A. Obers, H. Yan, Observational signatures of near-extremal Kerr-like black holes in a modified gravity theory at the Event Horizon Telescope, Phys. Rev. D 98, 084063 (2018). doi:10.1103/PhysRevD.98.084063, arXiv:1806.05249.
[15] H. Yan, Influence of a plasma on the observational signature of a high-spin Kerr black hole, Phys. Rev. D 99, 084050 (2019). arXiv:1903.04382.
[16] M. Guo, S. Song, H. Yan, Observational signature of a near-extremal Kerr–Sen black hole in the heterotic string theory, Phys. Rev. D 101, 024055 (2020). arXiv:1911.04796.
