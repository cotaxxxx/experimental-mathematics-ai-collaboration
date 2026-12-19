# GeoEnclosure Experimental Mathematics 6-3: Counting Horizons, Light Rings and Circular Orbits of Regular Black Holes (Charged Hayward and Bardeen) Cell by Cell with the Same Six Numbers as 6-1 — Two Independent Bundles Agree in Every Cell Both Counted, and Neither Counted a Value Different from the Sealed Answers for the Check Model and the Two Lines
## In the counted cells, every model shows the same four bands in the same order, and in the counted cells of the charged Hayward model the three horizonless bands each have one more a and one more m₋. The primary bundle used only the public API of component 0.4.0 (not published on Zenodo)

2026-12-20 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-1 doi:10.5281/zenodo.25415507
- Experimental Mathematics 6-2 doi:10.5281/zenodo.25416800

## Summary

GeoEnclosure is a way of working assembled from existing theory. The steps are:
1. **Decide what to measure.**
2. **Enclose the values with interval arithmetic.**
3. **Read the signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the third in series 6 (candidate theories of quantum gravity) and continues 6-1. It keeps the measure of 6-1 (six numbers) and changes the model. No number is claimed as proven. The evidence grade is DIAGNOSTIC_ONLY.

**Problem.** Consider a static, spherically symmetric spacetime ds² = −f dt² + f⁻¹ dr² + r² dΩ² (mass M = 1, x = r/M). We count three models of "regular black holes", whose centre is not singular.
- **Main model: charged Hayward** [1, eq. (4.1)]

  f(x) = 1 − (2x − q²)x² / (x⁴ + (2x + q²)ℓ²)

  It becomes Reissner–Nordström as ℓ → 0 and Hayward [2] at q = 0. The plane (ℓ, q) ∈ [0, 5/4]² is divided into 64 × 64 closed cells. Cell (i, j) is ℓ ∈ [5i/256, 5(i + 1)/256], q ∈ [5j/256, 5(j + 1)/256].
- **Check model:** the main model at ℓ = 0, that is Reissner–Nordström f₀ = 1 − 2/x + q²/x², counted on the same cells of the same plane. Its answer depends on q only.
- **Two comparison lines:** the Hayward line (the main model at q = 0, ℓ ∈ [0, 5/4]) and the Bardeen line f = 1 − 2x²/(x² + g²)^{3/2} (g ∈ [0, 5/4]) [3, 4]. Each is divided into 64 intervals.

The 6-1 model (Bonanno–Reuter) can be written f = 1 − 2x²/(x³ + w(x + γ)). The Hayward line is the limit of that family as w → 0 with wγ → 2ℓ².

The outer region D is the region outside the outer horizon x₊ if there is a horizon, and all of x > 0 if there is none. The six numbers are those of 6-1:
- **h**: the number of horizons
- **p_u, p_s**: the numbers of unstable and stable light rings in D
- **a**: the number of static points (f′ = 0 and f > 0) in D
- **m₊, m₋**: within the region C where circular orbits exist, the numbers of points where stable circular orbits begin outward (ISCO type) and end outward (OSCO type)

A cell is **counted** only if, for every parameter in the cell, each of the six numbers is shown to take a single value and every root is shown to be simple. Otherwise it is undecided.

**Two bundles.** A bundle is an independently built implementation together with its record (code, a registration fixed before computing, ledgers and cell tables). Both bundles received the same design and re-derived the polynomials from f themselves. The audit made the cell-by-cell answers for the check model and the two lines, sealed them, and gave them to neither bundle.
- **Primary bundle:** used only the public API of the GeoEnclosure component 0.4.0. Version 0.4.0 adds a one-variable root-window tool `roots1d` and a few other parts to 1.0 (component 0.3.2), and is not published on Zenodo (§3, §8 item 7). Its maker belongs to the same AI model family as the outside reviewer of 0.4.0 (§Use of AI).
  - Using interval enclosures of the coefficients over the whole cell, it puts the roots of the four polynomials into windows with `roots1d.isolate`. It handles the neighbourhood of x = 0 and x ≥ 16 with lemmas it wrote itself.
  - Backend: arb (python-flint).
- **Checking bundle:** written without seeing the component, the primary bundle or its documents.
  - Interval arithmetic: its own binary64 intervals, rounded outward after every operation.
  - Counting: it separates the roots at the centre of the cell, then shows that those windows persist over the whole cell and that there is no root outside them.

**Consistency check.** By the topological count of light rings [5, 6], every counted cell should have p_u − p_s = 1 if h = 2 and p_u − p_s = 0 if h = 0. Both bundles were built to stop if this broke. No cell broke it. The horizon polynomial has the same form on the Bardeen and Hayward lines, so h on the two lines should agree at ℓ = g; this was also checked.

**Results** (research PC, one run each):

| | Main model | Check model | Hayward line | Bardeen line |
|---|---:|---:|---:|---:|
| Cells | 4,096 | 4,096 | 64 | 64 |
| Both counted | 3,532 | 3,712 | 60 | 56 |
| **Disagreements (six numbers)** | **0** | **0** | **0** | **0** |
| Primary: counted / undecided | 3,620 / 476 | 3,712 / 384 | 60 / 4 | 58 / 6 |
| Checking: counted / undecided | 3,620 / 476 | 3,840 / 256 | 60 / 4 | 58 / 6 |
| Sealed answer: counted / undecided | — (no answer) | 3,840 / 256 | 60 / 4 | 60 / 4 |
| Cells counted with a value different from the answer | — | 0 for both | 0 for both | 0 for both |
| Cells counted where the answer is undecided | — | 0 for both | 0 for both | 0 for both |
| Violations of the light-ring identity | 0 for both | 0 for both | 0 for both | 0 for both |

(That the two bundles counted the same number of main cells, 3,620, is a coincidence; the sets differ by 88 cells each way.)

**Check against the sealed answer.** For the three answers (the Reissner–Nordström plane, the Hayward line and the Bardeen line), the critical values can be found exactly as roots of discriminants and resultants. The audit turned them into cell-by-cell answers by exact algebraic computation together with 80-digit numerical decisions with explicit margins (§2), and sealed them with SHA-256 values fixed before receiving either result.
- **Values different from the answer, and values counted where the answer is undecided:** 0 for both bundles.
- **Undecided where the answer counts:** on the check-model plane, 128 for the primary bundle and 0 for the checking bundle; on the Bardeen line, 2 for each bundle.
- The set of check-model cells counted by the checking bundle was exactly the set of cells counted by the answer.
- The critical values agree with the literature: Reissner–Nordström q = 1, √(9/8), √5/2 [7]; Hayward line ℓ ≈ 0.7698, 0.9509, 1.2279 [8] ([8] writes 1.2278…); Bardeen line g ≈ 0.7698, 0.8587, 0.9563 [9].

**There is no sealed answer for the main model.** The only evidence for the main model is the agreement of two bundles built separately from a shared design. Note that the design, the audit, the parts added in component 0.4.0 and the primary bundle all involve the same AI model family, so they are not independent of one another (§7).

**What we saw (by-products of the exploration).**
1. **The same four bands.** In the counted cells of the two lines and of the check-model plane, only the four kinds of tuple of the 6-1 main model appeared, in the same order:
   - black hole (2,1,0,0,1,0)
   - no horizon, two light rings (0,1,1,1,1,0)
   - no light ring; stable circular orbits begin and then end (0,0,0,1,1,1)
   - no light ring; the stability of circular orbits does not change (0,0,0,1,0,0)
2. **The four bands of the main model.** In the counted cells of the main model, too, only four kinds of tuple appeared, forming four bands in the same order (Figure 1). The black-hole band has the same tuple (2,1,0,0,1,0). In the three horizonless bands, a and m₋ are each one larger than on the lines: (0,1,1,2,1,1), (0,0,0,2,1,2), (0,0,0,2,0,1).
   - **Band boundaries:** the larger q, the more they move toward smaller ℓ; near ℓ = 0 they approach the Reissner–Nordström boundaries q = 1, √(9/8), √5/2.
   - **The q = 0 row:** the cells of the q = 0 row counted by the primary bundle (ℓ ∈ [0.020, 0.762], all with horizons) had the same tuple as the Hayward-line answer. Both bundles left the horizonless part of the q = 0 row undecided. On the q = 0 line itself (the Hayward line) a = 1, while in the cells just above it a = 2, so the tuple changes at q = 0.
   - **A reference reading (the audit's hand calculation and floating point; not a claim):** fix ℓ > 0, let q → 0⁺, put x = sq² with s fixed, and expand. To lowest order A ≈ ℓ²q⁴(1 − 2s − 4s²), so A has a root at x ≈ (√5 − 1)q²/4 ≈ 0.309q², where f has a local maximum. Likewise M ≈ ℓ⁴q⁶(4 − 6s − 36s² − 32s³), so M has a root at x ≈ 0.2415q². That point lies in C (A > 0, P > 0), and there M changes from positive to negative (m₋ type). Both points move into the centre as q → 0. In floating point, at (ℓ, q) = (1.1, 0.3), (0.9, 0.5) and (1.2, 0.1), the smallest positive roots of A and M agreed with these formulas to a relative difference below 0.03 %. This can be read as the charge creating, just outside the centre, one bump of f and one point where the stability of circular orbits ends outward (Figure 2).
3. **Hayward and Bardeen.** The horizon disappears at the same value ℓ = g ≈ 0.7698 (the horizon polynomials have the same form). The other two boundaries are smaller for Bardeen: the light rings disappear at 0.8587 versus 0.9509, and the ISCO-type and OSCO-type points disappear at 0.9563 versus 1.2279.

**What we learned about the method.**
- **Coverage:** in the main model each bundle counted 88.4 % of the plane (3,620 cells). Both counted 86.2 % (3,532 cells).
  - Of the 88 cells counted by the primary bundle alone, 84 lie in the ℓ = 0 column and the q = 0 row (cells with horizons). The checking bundle had registered that column and row as undecided in full.
  - The 88 cells counted by the checking bundle alone lie along band boundaries.
- **The light-ring band:** the primary bundle counted 295 cells of the main model's light-ring band (the checking bundle 343). In 6-1 the primary bundle counted no cell of this kind of band, because the component's two-dimensional test failed where roots move with the parameters and cross a bisection point. The `roots1d` tool added in 0.4.0 joins windows and counted such roots (§8 item 8).
- **What the component lacked:** the primary bundle's maker wrote the following outside the component (SOFTWARE_FINDINGS):
  - lemmas for the neighbourhood of x = 0 and for infinity
  - shrinking the two ends of a window separately
  - re-reading a cell by splitting it into sub-cells

  It also found that root windows cannot be written as ledger probe expressions (probe expressions can refer only to the parameter axes).

![Figure 1](figure_6_3/figure_6_3_en.png)

**Figure 1.** The six numbers (h, p_u, p_s, a, m₊, m₋) of regular black holes. Each small square is one closed cell of width 5/256.
- **Top row (main model, charged Hayward):**
  - Left: the value of a bundle that counted the cell (the checking bundle's value where it counted, otherwise the primary bundle's).
  - Right: which bundle counted the cell.
- **Middle row (check model, Reissner–Nordström):** the same. The pink dashed lines are q = 1, √(9/8), √5/2.
- **Bottom row (the two lines):** the sealed answer, the primary bundle and the checking bundle side by side. The pink dashed lines are the critical values.
- **Colours:** the black-hole band has the same tuple in all models. In the three horizonless bands, each tuple of the lines and the check model is given the same colour as the corresponding main-model tuple, which has one more a and one more m₋ (see the legend).
- **Grey:** undecided cells, not physical boundaries as such. In the top and middle rows grey means undecided by both bundles; in the bottom row it means undecided in that row. A grey cell may contain a boundary, or may only have stayed undecided because of the method's limits.
- **Disagreements:** no cell was counted by both bundles with different values.

![Figure 2](figure_6_3/figure_6_3_2_en.png)

**Figure 2 (reference figure, not a claim).** The structure the charge creates just outside the centre. Drawn by the audit in binary64 floating point; not a result of the cell-wise interval computation.
- **(a)** At ℓ = 1.1 and q = 0.5, 0.3, 0.1, f − 1 is multiplied by ℓ²/q⁴ and x is rescaled to s = x/q². The three curves nearly coincide with the q → 0 limit s²(1 − 2s)/(1 + 2s). The vertical lines mark the limiting positions as q → 0⁺: the top of the bump of f (a static point, a) at s = (√5 − 1)/4 ≈ 0.309, and the point where stable circular orbits end outward (m₋) at s ≈ 0.2415.
- **(b)** At ℓ = 1.1, the figure lays out along x the region C (where circular orbits exist), the parts of C where circular orbits are stable or unstable, the static points, m₊ and m₋ (x on a log scale). A band of C near the centre that does not exist at q = 0 (the Hayward line) appears at x < 0.028 for q = 0.3, and adds one a and one m₋.

## 1　Where this note stands

**Regular black holes.** Models of black holes without a curvature singularity at the centre begin with Bardeen [3].
- **The Bardeen model** was later reinterpreted as a solution sourced by a nonlinear-electrodynamics magnetic monopole [4].
- **The Hayward model [2]** was built to treat formation and evaporation.
- **The charged Hayward model [1]** was given by Frolov as a form satisfying conditions such as a bound on curvature.

These models are widely studied as phenomenological descriptions of how candidate theories of quantum gravity might resolve the singularity.

**What is known about geodesics.**
- **Hayward:** the critical values for horizons, light rings and marginally stable circular orbits have been found [8].
- **Bardeen:** the critical values for light rings and circular orbits have been found [9].
- **Reissner–Nordström:** it is known, including the naked-singularity side, that the ranges of stable circular orbits divide at q = 1, √(9/8), √5/2 [7].
- **General results on light rings:**
  - In a horizonless ultracompact object, light rings come in pairs, one of which is stable [5].
  - In a spacetime with a horizon, there is at least one light ring outside it [6].

**The focus of this note:**
- **What is not new:** the critical values of the two lines and of the check model themselves are not new (all agreed with the literature).
- **What is new:** the main-model plane (ℓ, q) was counted by two independent bundles, with interval arithmetic over whole cells.
- **What kind of experiment this is:** as in 6-1 and 6-2, the focus is not a physical discovery but an experiment in a method for making maps of conditions.
  - What stays the same, and what changes, when one measure is applied to a different model.
  - Whether a tool in the unpublished component 0.4.0 helps address the weakness found in 6-1.
- **Scope of the survey:** the survey of earlier work is not exhaustive. We have not checked whether earlier work has counted the geodesics of the charged Hayward model over this plane.

## 2　What is measured

**Polynomials.** The six numbers are measured by the positive roots and signs of four polynomials in x > 0. In the design the audit derived them from f, and both makers re-derived them (there was no discrepancy). For the main model the denominator Dₕ = x⁴ + 2ℓ²x + ℓ²q² is positive for x > 0.

| Quantity | Polynomial that fixes its sign (up to positive factors) |
|---|---|
| f | H = x⁴ − 2x³ + q²x² + 2ℓ²x + ℓ²q² |
| V′ (V = f/x²) | −P, P = x⁸ − 3x⁷ + 2q²x⁶ + 4ℓ²x⁵ + 2ℓ²q²x⁴ + 2ℓ²q²x³ + 4ℓ⁴x² + 4ℓ⁴q²x + ℓ⁴q⁴ |
| f′ | A = x⁵ − q²x⁴ − 4ℓ²x² − 2ℓ²q²x + ℓ²q⁴ |
| 3ff′ − 2xf′² + xff″ | M = x⁹ − 6x⁸ + 9q²x⁷ + (22ℓ² − 4q⁴)x⁶ + 3ℓ²q²x⁵ − 12ℓ²q²(q² + 1)x⁴ + (2ℓ²q⁴ − 32ℓ⁴)x³ − 36ℓ⁴q²x² − 6ℓ⁴q⁴x + 4ℓ⁴q⁶ |

- **Sign directions:** 2f − xf′ has the sign of P. At a root where P changes from negative to positive, V has a maximum (an unstable light ring); from positive to negative, a minimum.
- **The region C:** C = {f > 0, f′ > 0, 2f − xf′ > 0} is, within D, A > 0 and P > 0.
- **m₊, m₋:** within C, a root where M changes from negative to positive is m₊, and from positive to negative is m₋.
- **ℓ = 0:** H = x²(x² − 2x + q²), P = x⁶(x² − 3x + 2q²), A = x⁴(x − q²), M = x⁶(x³ − 6x² + 9q²x − 4q⁴), which return the Reissner–Nordström forms.

**Bardeen.** Put u = √(x² + g²). Then x > 0 and u > g correspond one to one, and u increases with x. The sign polynomials become polynomials in u:
- H_B = u³ − 2u² + 2g²
- P_B = u⁵ − 3u⁴ + 6g²u² − 3g⁴
- A_B = u² − 3g²
- M_B = u⁷ − 6u⁶ + 6g²u⁵ + 18g²u⁴ − 15g⁴u³ − 18g⁴u² + 6g⁶

H_B has the same form as H/x = x³ − 2x² + 2ℓ² on the Hayward line. The counting ranges differ, however (x > 0 for Hayward, u > g for Bardeen). For 0 < u ≤ g, u³ − 2u² + 2g² ≥ u³ − 2u² + 2u² = u³ > 0, so there is no root in (0, g]. Hence, as numbers of positive roots of the same cubic, h agrees on the two lines at ℓ = g. Root separation and sign decisions are done in u (the primary bundle uses t = u − g) and are not mapped back to x.

**Caveat (paths of photons).** The Bardeen and charged Hayward models are often built as solutions sourced by nonlinear electrodynamics. In that case photons of the electromagnetic field travel along an effective metric, not the background metric [10]. As in 6-1, this note counts **null geodesics of the background metric**. Light rings of the effective metric are not counted.

**How the sealed answer was made.** The audit made the answers for the three one-parameter models (Reissner–Nordström, the Hayward line and the Bardeen line) as follows.
- **Candidate boundaries:** the real roots in [0, 5/4] of the discriminants of the four polynomials and of the resultants between pairs of them, together with parameter 0.
- **Deciding boundaries:** for each candidate, the audit checked whether the tuples on the two sides differ, or whether two roots meet there inside the region (or on its edge). If either holds, the closed cells containing that value were made undecided. Where the meeting point lies was decided with 80-digit numerics, with an explicit margin; the script stops if the decision is ambiguous.
- **Counted cells:** every other cell records the tuple at its midpoint (an exact rational).

## 3　The two bundles

**Primary bundle (component 0.4.0, public API only).**
- **Component:** GeoEnclosure component 0.4.0, which adds to 0.3.2 `roots1d.isolate` (root windows in one variable), `Interval.midpoint`, `enclose.powi` and `enclose.horner`. It went through two outside reviews and a self-test on the research PC (Python 3.11 and 3.13 × stdlib and arb). Because it is not on Zenodo, the zip used is included in the package.
- **Coefficients:** the polynomial coefficients are enclosed over the cell's parameter intervals with the component's interval arithmetic.
- **Root windows:** `roots1d.isolate` is used only when it reports complete. Then, for every parameter in the cell, each window holds exactly one simple root and there is no other root. The two ends of each window are shrunk separately by bisection to points with the same strict sign as the end (its own code).
- **Near x = 0 (its own lemma):** read the coefficients from the constant term upward, and let k be the degree and s the sign of the first coefficient that excludes 0. If all lower coefficients allow 0 but have the same sign as s (≥ 0 if s > 0, ≤ 0 if s < 0), and the polynomial made of the terms of degree k and higher divided by x^k is strictly of sign s on [0, ε], then the polynomial is strictly of sign s on (0, ε] (ε = 2⁻⁴ … 2⁻²⁴).
- **Infinity (its own lemma):** if the leading coefficient is 1 and Σ sup|cₖ|·16^{k−n} < 1, there is no root at x ≥ 16.
- **D and C:** if there is a horizon, it shows that P, A and M have strict signs on the outermost window of H, and searches for roots beyond it. For C, the signs of A and P are either enclosed directly on the window of M, or decided by the parity of the number of windows of A (or P) above the window of M.
- **Splitting cells:** a cell that is not decided is re-read on closed sub-cells (at most 3 levels, 8 × 8). It is counted only if every sub-cell gives the same tuple.
- **Edges:** the ℓ = 0 column, the q = 0 row and the 0 interval of the lines are counted by the same rules. If the near-zero lemma fails, the cell is undecided.
- **Record:** ledgers were made with `cover.run`, and the probe expressions were replayed with `check.verify`. The probe expressions are the intervals of the polynomial coefficients used in the decisions (21 expressions for the main model).
- **Registration:** before computing, the method, the code hashes, the byte strings of the ledger headers and the cells of the small trial were fixed.

**Checking bundle.**
- **Separate at the centre:** at the centre of a cell (or sub-cell), the roots of each polynomial are separated by interval bisection. A box whose end signs are strictly opposite and whose derivative excludes 0 becomes a window with one root.
- **Keep the windows:** it shows that, over the whole cell, the end signs of each window are strictly opposite and the derivative excludes 0 on window × whole cell. Window widths are tried by growing geometrically from the root box at the centre.
- **Outside the windows:** on [0, X] minus the windows (X is an upper bound registered per polynomial), it shows by bisection in x that the polynomial excludes 0 over the whole cell.
- **D and C:** read from the relative positions of the windows and the signs on window × whole cell. Bardeen is counted in u, and roots with u ≤ g are also tracked as windows.
- **Interval arithmetic:** its own binary64 intervals, rounded outward with nextafter after every operation. Small boxes are evaluated in Taylor form about their centre. Standard library only.
- **Edges:** the ℓ = 0 column and q = 0 row of the main model, the q = 0 row of the check model and interval 0 of the lines were registered as undecided.
- **Splitting cells:** up to 8 × 8 for the main model, up to 64 in the q direction for the check model, and up to 32 for the lines.

## 4　The course up to the production run

**Preparation:** the design was approved on 2026-12-19 and given to the two makers. The sealed answer was sealed before either result. The SHA-256 of the comparison script was also committed beforehand.

**Checking bundle:** accepted at version 1.
- The method was sound. Its design document had three arithmetic slips that do not change any conclusion (§8 item 4).
- Small trial: it counted 15 of 24 cells of the main model, 18 of 24 cells of the check model, and 6 of 8 intervals on each line. Its 39 tests passed.

**Primary bundle:** accepted at version 1.
- The formulas, the lemmas, the handling of windows and the decision of C were sound.
- Its maker disclosed that it had looked at cells before registering (§8 item 2) and that it had looked at internal function names of the component (§8 item 3).
- The small trial was run with both stdlib and arb, and the CSV numbers were the same in every cell. The arb ledgers were byte-identical under Python 3.11 and 3.13.

**Production:** run on the research PC from 21:40 JST on 2026-12-19, isolated with bwrap (no network).
- Primary bundle (arb, python-flint 0.9.0, FLINT 3.6.0):
  - Before the run, the small trial in the bundle was rerun on the research PC, and the four ledgers were byte-identical.
  - The headers of the four production ledgers were byte-identical to the registered headers.
  - 19 min 9 s for the four models (main model 1,032 s). The probe expressions of the ledgers replayed in every leaf (the probe expressions are coefficient intervals only and do not include the root-window decisions; §7).
- Checking bundle: main model 16 min 46 s, check model 50 s, lines 5 s.

All exit codes were 0. The tables were opened after their hashes had been recorded, and compared with the sealed answer.

## 5　Results

**Main model:**

| Tuple (h, p_u, p_s, a, m₊, m₋) | Primary | Checking | Both |
|---|---:|---:|---:|
| (2,1,0,0,1,0) horizons | 1,415 | 1,351 | 1,331 |
| (0,1,1,2,1,1) no horizon, light-ring pair | 295 | 343 | 295 |
| (0,0,0,2,1,2) no light ring, m₊ = 1 | 555 | 565 | 551 |
| (0,0,0,2,0,1) no light ring, m₊ = 0 | 1,355 | 1,361 | 1,355 |
| Undecided | 476 | 476 | 388 (undecided by both) |

**Breakdown of cells:** all 3,532 cells counted by both had the same six numbers. 88 cells were counted by the primary bundle alone, 88 by the checking bundle alone, and 388 were undecided by both.
- **Primary alone:** 84 cells with horizons (46 in the ℓ = 0 column, 38 in the q = 0 row) and 4 cells of (0,0,0,2,1,2).
- **Checking alone:** 48 light-ring-pair cells, 20 with horizons, 14 of (0,0,0,2,1,2) and 6 of (0,0,0,2,0,1).

**The ℓ = 0 column and the q = 0 row (primary bundle).**
- **ℓ = 0 column:** the 46 cells counted by the primary bundle (q ∈ [0.078, 0.977]) all have horizons and the same tuple as the check-model answer.
- **q = 0 row:** the 38 counted cells (ℓ ∈ [0.020, 0.762]) all have horizons and the same tuple as the Hayward-line answer.
- In these cells the roots near the centre lie inside the horizon, outside D. That is why the tuple does not change even though the cells contain ℓ = 0 or q = 0.

**Reasons for undecided cells:**
- Primary: INNER_LIMIT 255 (root windows not decided within the limits; M 175, P 69, H 11), BOUNDARY 184 (position or sign relative to the horizon window or the edge of C not decided), SINGULARITY 37 (the near-zero lemma failed; A 36, H 1)
- Checking: WINDOW 308 (a root window could not be kept over the whole cell), ℓ = 0 column 64 and q = 0 row 63 (undecided by registration), SIGN 41 (a classification sign not decided)

**Check model and lines:**

| | Sealed answer | Primary | Checking |
|---|---|---|---|
| Check-model plane: counted | 3,840 | 3,712 | 3,840 |
| Check-model plane: undecided rows (j) | 0, 51, 54, 57 | 0, 50, 51, 52, 54, 57 | 0, 51, 54, 57 |
| Hayward line: undecided intervals | 0, 39, 48, 62 | 0, 39, 48, 62 | 0, 39, 48, 62 |
| Bardeen line: undecided intervals | 0, 39, 43, 48 | 0, 39, 43, 44, 48, 49 | 0, 1, 2, 39, 43, 48 |

- **Undecided cells of the sealed answer:** these are the cells containing parameter 0 and the cells containing a critical value.
- **Agreement with the sealed answer:** wherever the sealed answer counted, each bundle that counted gave the same tuple.
- **Values within a row:** on the check-model plane, neither bundle's value changed within a row (fixed q). The answer does not depend on ℓ.

**h on the two lines:** for each bundle, h agreed on the intervals counted on both the Hayward and Bardeen lines (57 intervals for each bundle; which intervals they are differs between bundles).

## 6　What was checked

- **Agreement:** no disagreement in the six numbers in the cells counted by both (main 3,532, check 3,712, Hayward line 60, Bardeen line 56).
- **Identity:** in every counted cell of all eight tables, h ∈ {0, 2} and p_u − p_s = h/2.
- **The sealed answer:**
  - **Checking the seal:** before opening, the audit confirmed that the hashes matched the seal (check 0508da6f…ce84, Hayward 66e7ce03…82dd, Bardeen 6c7124af…9ba6, script beeb52b0…38d7, zip 9ca5d898…4103). The comparison script (2cf75abc…0542) was used as committed before the results were received.
  - **Checks after making it:** the sealed answer was made twice with identical bytes. Every cell it counted was compared with a separate floating-point count that works directly from f(x) without the polynomials (Bardeen also in x), and all agreed. One cell that seemed to disagree did so because the checking grid did not reach the inner horizon; with a wider grid it agreed.
- **Hashes:** the SHA-256 values of the 8 tables received, the 4 ledgers of the primary bundle, `run_report.json` and `run.log` matched the research PC's report.
- **Ledgers:** the four ledgers of the primary bundle passed `check.verify` within the production run, and the probe expressions replayed in every leaf. The headers matched the registration.
- **Reproduction:** the small trial of the primary bundle gave byte-identical ledgers in the maker's environment and on the research PC.

## 7　What this shows and what it does not

**It shows:**
- that two bundles with different methods agreed in every cell both counted;
- that, for the check model and the two lines, neither bundle counted a value different from the sealed answer;
- that the light-ring identity holds wherever either bundle counted;
- that the counted cells of the main model show four kinds of tuple, and where in the plane they lie.

**It does not show:**
- **Boundaries:** it does not locate the band boundaries of the main model, and gives no formula for them.
- **Completeness of tuples:** the four kinds need not be all. Undecided cells may hold other tuples.
- **The answer for the main model:** there is no sealed answer for the main model, and agreement of two bundles is not a proof of correctness.
- **Limits of independence:** the parts added in component 0.4.0 were written by an AI of the same model family as the audit, and the primary bundle's maker and the outside reviewers of 0.4.0 are of the same family too (§Use of AI). The sealed answer was also made by the audit. For the main model, the only check outside this family is the checking bundle.
- **Replaying decisions:** the probe expressions in the primary bundle's ledgers are the intervals of the polynomial coefficients. Root windows, the signs on them, and sub-cells are not in the ledgers. The ledgers can confirm the cell division, the tally and the coefficients, but confirming each decision requires rerunning the frozen code. The checking bundle has no ledger.
- **The reference reading:** the reading in the Summary of where the extra a and m₋ lie comes from the audit's hand calculation and floating point (Figure 2). The bundles do not record root locations.

**It claims nothing about physics:**
- the physical correctness of regular-black-hole models, or the soundness of their sources (such as nonlinear electrodynamics)
- the paths of light along an effective metric (for nonlinear electrodynamics it has been argued that horizonless objects can have an odd number of light rings [10])
- comparison with observation (such as shadow sizes)
- rotating black holes
- change in time, such as evaporation or instability

A counted cell is a statement, made by interval arithmetic, about every parameter in the cell; it is not a proof. The evidence grade stays DIAGNOSTIC_ONLY.

## 8　Record of deviations, failures and stops

1. **An audit procedure slip.** While auditing the checking bundle, the audit began to compare in its head an interval left undecided in the lines' small trial (i = 48) with the critical values — for Hayward the literature value, for Bardeen the value in the record made when the sealed answer was built. The design said small trials were not to be compared with the answer until the production runs were done. The comparison was not used in any audit decision or request. It is the same kind of slip as 6-2 §8 item 2.
2. **The primary bundle looked at cells before registering.** Before writing its registration, the primary bundle's maker counted 8 cells directly to measure time, and saw the six numbers. Six of those cells overlap the small-trial cells.
   - **What changed:** after seeing the results, it added the shrinking of window ends and raised the splitting depth from 2 to 3.
   - **Relation to the answer:** the maker saw neither the sealed answer nor the checking bundle, so this was not tuning toward the answer.
   - **Relation to the rules:** measured against the design's "register before computing", it computed before registering. The cells looked at and the changes made are disclosed at the head of its registration.
3. **Internal function names of the component were looked at.** The request was to use only the public API. To check the spelling of function names, the primary bundle's maker looked at the list of function names in two internal files of the component. The audit confirmed that every name the bundle uses appears in the public API document.
4. **Slips in the checking bundle's design document.** There were three arithmetic slips that do not change any conclusion. The code evaluates the polynomials directly and does not use these values.
   - the coefficient bound in the main model's bound for A (written 125/32; correct is 625/128; the concluding inequality still holds)
   - M_B(g) (written g⁶(g − 9); correct is −8g⁷; both negative)
   - the bracket value in the bound for M_B (written 63909; correct is about 63924; both positive)
5. **Adjusting the isolation on the research PC.** Inside the primary bundle's isolation, the Python installation was not visible and the run could not start. The Python installation's folder was added read-only and the run started. Writing and network were not opened. This was not a rerun of production.
6. **Relaying the outputs.** The research PC packed the outputs into two zips, but what reached the audit was the files inside them, relayed one by one. The audit confirmed that the hashes of the 14 files received matched the research PC's report. The hashes of the zips themselves were not checked.
7. **Component 0.4.0 was not published.** 0.4.0 was to be published on Zenodo as software 1.1, but the Judge withdrew it: if fixes kept coming, versions would pile up one after another, so it will be published later together with the fixes found in 6-3. Therefore 6-3 counted with a component that has no version on Zenodo. The zip used (SHA-256 bf9363c2…9b29c8) is included in the package.
8. **Weaknesses of the component and material for fixes.** The `roots1d` tool in 0.4.0 helped address the weakness found in 6-1 (roots that move with the parameters and cross a bisection point). The primary bundle's maker recorded the following other gaps, which will be material for the next version:
   - **F-1:** root windows cannot be written to the ledger.
   - **F-2:** window shrinking (tighten) stops on windows whose root moves.
   - **F-3:** intervals with an end at 0 and half-infinite intervals cannot be handled.
   - **F-4:** enclosures with parameters in the coefficients are too wide for the degree-9 polynomial.

## 9　Reproduction

The package contains:
- this note, Figures 1 and 2, and their scripts
- the primary bundle (registration, code, small trial, SOFTWARE_FINDINGS) and the zip of component 0.4.0 it used
- the production tables, ledgers, CLAIMS, run_report and run.log of the primary bundle
- the checking bundle and its production tables
- the sealed answer, the script that made it, the audit's floating-point check, and the comparison script with its output
- the records of the design, rulings, requests, audits and the research PC

## Use of AI

- **GeoEnclosure software (1.0, component 0.3.2):** made by ChatGPT (OpenAI) on the author's instructions.
- **Parts added in component 0.4.0:** written by Claude (Anthropic). Both outside reviews were by Claude Code (Anthropic).
- **Primary bundle:** made by Claude Code (Anthropic), given only the component zip and its documents, the design and the request. It is the model family that reviewed 0.4.0 from outside, and the same family as the audit.
- **Checking bundle:** made by Muse (Meta) without seeing the component or the primary bundle.
- **Runs on the research PC:** a separate ChatGPT (OpenAI) conversation.
- **Experiment design, audit, sealed answer, comparison and drafts:** Claude (Anthropic).
- **Reviews of the note:**
  - Review 1: ChatGPT 6.2 (OpenAI), which re-checked the formulas and critical values with sympy.
  - Review 2: Gemini (Google). Its report reads as written after seeing review 1's points, so it is hard to call it independent of review 1.
  - Japanese/English checks: ChatGPT 6.2, and Claude Code (Anthropic; the same model family as the audit).

Judgement and responsibility rest with the author.

## References

(Identifiers and bibliographic data were checked by the audit through searches.)

[1] V. P. Frolov, Notes on nonsingular models of black holes, Phys. Rev. D 94, 104056 (2016). doi:10.1103/PhysRevD.94.104056, arXiv:1609.01758.
[2] S. A. Hayward, Formation and evaporation of nonsingular black holes, Phys. Rev. Lett. 96, 031103 (2006). doi:10.1103/PhysRevLett.96.031103, arXiv:gr-qc/0506126.
[3] J. M. Bardeen, Non-singular general-relativistic gravitational collapse, in Proceedings of GR5, Tbilisi (1968), p. 174.
[4] E. Ayón-Beato, A. García, The Bardeen model as a nonlinear magnetic monopole, Phys. Lett. B 493, 149–152 (2000). doi:10.1016/S0370-2693(00)01125-4, arXiv:gr-qc/0009077.
[5] P. V. P. Cunha, E. Berti, C. A. R. Herdeiro, Light-ring stability for ultracompact objects, Phys. Rev. Lett. 119, 251102 (2017). doi:10.1103/PhysRevLett.119.251102, arXiv:1708.04211.
[6] P. V. P. Cunha, C. A. R. Herdeiro, Stationary black holes and light rings, Phys. Rev. Lett. 124, 181101 (2020). doi:10.1103/PhysRevLett.124.181101, arXiv:2003.06445.
[7] D. Pugliese, H. Quevedo, R. Ruffini, Circular motion of neutral test particles in Reissner–Nordström spacetime, Phys. Rev. D 83, 024021 (2011). doi:10.1103/PhysRevD.83.024021, arXiv:1012.5411.
[8] T. Chiba, M. Kimura, A note on geodesics in the Hayward metric, Prog. Theor. Exp. Phys. 2017, 043E01 (2017). doi:10.1093/ptep/ptx037, arXiv:1701.04910.
[9] Z. Stuchlík, J. Schee, Circular geodesic of Bardeen and Ayón-Beato–García regular black-hole and no-horizon spacetimes, Int. J. Mod. Phys. D 24, 1550020 (2015). doi:10.1142/S0218271815500200, arXiv:1501.00015 (the arXiv version is titled "Circular geodesics …").
[10] S. Murk, I. Soranidis, Light rings and causality for nonsingular ultracompact objects sourced by nonlinear electrodynamics, Phys. Rev. D 110, 044064 (2024). doi:10.1103/PhysRevD.110.044064, arXiv:2406.07957.
