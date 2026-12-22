# GeoEnclosure Experimental Mathematics 7-2: Counting the Bands of Stable Circular Orbits, Prograde and Retrograde, and Enclosing Their Widths in a Rotating Quantum-Corrected Model — 4,096 Cells per Model
## Two separately built implementations and a sealed answer agreed on every cell compared. In both models, pairs of retrograde bands were measured in every row of a. Many pairs of prograde bands lie in regions too thin for the cells and remained among the undecided

2026-12-23 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-5 doi:10.5281/zenodo.25446954
- Experimental Mathematics 7-1 doi:10.5281/zenodo.25523451 (all versions)

## Summary

GeoEnclosure is a way of working assembled from existing theory. The steps are:
1. **Decide what to measure.**
2. **Enclose the values with interval arithmetic.**
3. **Read the signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the second in series 7 (widths of stability). Note 7-1 measured the number and the widths of the bands of stable circular orbits in a model without rotation. Here the same model is set rotating. The evidence grade of the computational records is DIAGNOSTIC_ONLY (for diagnosis; not treated as a mathematical proof).

**Question.** With rotation, orbits in the direction of the rotation (prograde) and against it (retrograde) have separate stable bands. As the strength w of the correction and the rotation a vary, how do the number of bands, the kinds of their ends, their widths and the gaps between them change?

**Model.** The same as in 6-5. We examine the equatorial plane of the metric obtained by rotating the mass function of Bonanno and Reuter [1] in the form of Gürses and Gürsey [2]. M = 1, and r is the Boyer–Lindquist radius.

  m(r) = r³/S(r),　S(r) = r³ + w(r + γ),　Δ(r) = r² + a² − 2m(r)r

The main model has γ = 9/2 (the value chosen in [1]); the answer-check model has γ = 0. The plane (w, a) ∈ [0, 8/5] × [0, 5/4] is divided into 64 × 64 closed cells. The edge w = 0 is Kerr, and the edge a = 0 is the model of 7-1.

**What is measured.** In each cell we count the tuple (h, n, e₊, e₋) and enclose the finite widths and gaps.
- h: the number of horizons
- n: the number of static rings (radii outside the horizon with K = 0 and U > 0; see §2)
- e₊, e₋: the sequence of the kinds of band ends, prograde and retrograde. An end is S (static ring), P (light ring), I (the point where stability begins, going outward; ISCO type), O (stability is lost), or ∞

A cell is **measured** only when it is shown that one tuple holds for every (w, a) in the closed cell, that every band end is a simple root, and that a window (an interval containing exactly one end radius) is established for each end. Otherwise it is undecided.

**Sealed answer.** In 7-1 a sealed answer could be made only for γ = 0. This time one was made **for the main model as well**. The audit (the role responsible for the design, the sealed answer and the comparisons; in this experiment, the AI Claude) enclosed the boundary curves on which the tuple can change, gave an answer to the cells the curves do not touch, and sealed the answers with SHA-256 before the production run of either bundle (§3).

**Two bundles.** A bundle is a separately built implementation together with its records. The primary bundle uses the public API of the GeoEnclosure 0.6.0 package; the checker bundle was written with its own interval arithmetic, without seeing the package. ("Checker bundle" is the name of an implementation; "answer check" is the name of the model with γ = 0.) They were built by AIs of different companies.

**Results.**

| | Main model (γ = 9/2) | Answer check (γ = 0) |
|---|---:|---:|
| Cells measured by the primary bundle | 3,471 | 3,258 |
| Cells measured by the checker bundle | 3,345 | 3,080 |
| Cells decided by the sealed answer | 3,662 | 3,683 |
| Tuple disagreements: primary and checker (cells compared) | 0 (3,201) | 0 (2,810) |
| Tuple disagreements: primary and sealed answer (cells compared) | 0 (3,420) | 0 (3,216) |
| Tuple disagreements: checker and sealed answer (cells compared) | 0 (3,335) | 0 (3,075) |

For the widths and gaps, no width or gap had disjoint intervals in the two bundles, and no sealed value fell outside a bundle's interval (§6).

**What we saw** (in the cells measured by at least one bundle: 3,615 in the main model, 3,528 in the answer check).
- **Pairs of retrograde bands were measured widely.** In the main model, 1,735 cells have two retrograde bands, and they occur in all 64 rows of a. Their number is 6 in the lowest row and 51 in the highest. In the answer check, 1,207 cells have two retrograde bands, also in all 64 rows.
- **Pairs of prograde bands could be measured only in part.** In the main model, 34 cells have two prograde bands, and the upper edge of every one of them is at a ≤ 105/256. **This is not an upper limit of where two bands occur.** A point calculation made after unsealing shows that the region with two prograde bands stretches as a thin strip just above the curve on which the horizon disappears, and that at small w it reaches a > 1 (purple in Figure 1; §7(c)). Where the strip is thinner than a cell, or w is close to 0, both bundles and the sealed answer left the cells undecided.
- **The inner band ends in two ways.** In the main model, the outer end of the inner retrograde band is a light ring (P) in 650 cells and a point where stability is lost (O) in 1,085 cells. At the same a, the former lie at smaller w.
- **At most two bands in the decided cells.** Neither the bundles nor the sealed answer had a cell with three or more bands. In the decided cells with a horizon, each direction had one band.

**What the formulas tell (§7).**
- **Whether there is a static ring does not depend on the rotation.** This is a property of the model, and the measured cells agree with it. Static rings exist only for w > w_e, and w_e is determined by γ alone (about 0.2041 for γ = 9/2, and 1 for γ = 0). It equals the value of w at which the horizon disappears in the model without rotation (§7).

![Figure 1](figure_7_2/figure_7_2_en.png)

**Figure 1.** Types of the stable bands. Each small rectangle is one closed cell, coloured by the result measured by at least one bundle. Left: prograde; right: retrograde; top: main model; bottom: answer check.
- **The lines and the purple region are not computed by the bundles.** The dashed line (w = w_e) and the solid line (the part, outside the horizon, of the curve on which two light rings merge) come from the formulas of §7. The dotted line (the curve on which the horizon disappears) and the purple region (two prograde bands) were drawn after unsealing by floating-point calculation at points. The purple is placed under the colours of the measured cells. At the left edge of (a) there is also a purple strip with a > 1, where w is below about 0.002; it is barely visible at this scale.
- **White means "not measured", not "nothing there".** It includes the boundaries between types and also places left undecided by the limits of the method. Because the prograde and retrograde tuple is decided together, a white strip in one panel may come from a boundary in the other direction.
- The colour "one band, no horizon" covers P–∞ and S–∞ in the prograde panels, and I–∞ and S–∞ in the retrograde panels. The type differs between the left and the right of the dashed line. In the same way, orange in the prograde panels covers P–O and I–∞ to the left of the line and S–O and I–∞ to the right.

## 1　Where this note stands

**What is already known.**
- The equatorial circular orbits of Kerr and their stable ranges have been classified both for black holes and for naked singularities (a > 1) by Pugliese, Quevedo and Ruffini [3]. The structure of the stable ranges is reported to be entirely different in the two cases.
- The same authors showed that, for Kerr–Newman naked singularities, a finite unstable region can divide the stable region in two [4].
- In regular spacetimes without rotation, too, the stable region is known to split in two when there is no horizon (Stuchlík and Schee [5, 6]).
- That the equatorial plane of a rotating spacetime can have a ring on which a particle stays at rest as seen by a distant observer was studied by Collodel, Kleihaus and Kunz [7].
- That two light rings merge and disappear at a critical parameter value in horizonless regular spacetimes was examined by Kumar and Ghosh for three mass functions [11].
- For another rotating metric (Manko–Novikov), Bambi and Lukes-Gerakopoulos discussed separate stable regions inside the ISCO [10].
- For rotating metrics of the same form with a general mass function M(r), Dymnikova, Dobosz and Sołtysek wrote the equations for equatorial circular orbits, light rings and marginally stable orbits, and classified the orbits around regular black holes and horizonless solitons [9]. In their example, with one density profile and one fixed value of the mass parameter, the horizon disappears at a = 0.314 and marginally stable prograde orbits exist only for a ≤ 0.3357. That they survive only in a narrow range of a just after the horizon has disappeared resembles what we find here, two prograde bands along the curve on which the horizon disappears (§7(c)).
- For general ultracompact objects, Delgado, Herdeiro and Radu showed that the stability of a light ring determines the existence and stability of the timelike circular orbits near it [8].
- For the rotating metric with this same mass function, bound orbits and the ISCO have already been studied (see the references in §1 of 6-5).

Therefore, **the splitting of the stable band in two is not a new phenomenon, and the formula for the stability condition is also known for metrics of this form.**

**What this note did:**
- For each closed cell of a plane of two parameters, the types of the prograde and retrograde bands were decided with interval arithmetic.
- The widths of the finite bands and the gaps were enclosed in intervals valid at every point of the cell.
- A sealed answer was prepared for the main model as well, and the two bundles and the answer were compared three ways.

Our search of the literature was not exhaustive. We claim no priority.

## 2　What is measured

**Circular orbits.** K(r) = (m − rm′)/r = r²(r³ − wr − 2γw)/S². A real solution for the angular velocity needs K ≥ 0, and a circular orbit of a particle requires in addition U > 0 (defined below). Put k = s√K (prograde s = +1, retrograde s = −1). The angular velocity is Ω = k/(r + ak). For w > 0, K = 0 at exactly one positive radius, which we call r_S. There Ω = 0, and the prograde and retrograde families join. When r_S is outside the horizon and U(r_S) > 0, it is a static ring.

**Timelike condition.** U = Δ − (rk − a)² > 0. U = 0 is a light ring.

**Stability.** For the radial equation ṙ² = V(r; E, L), an orbit with V = V′ = 0 is stable against radial displacement where V″ < 0. We have V″ = −2σ/U with

  σ = −C₁Δ + (rk − a)²(C₁ − r²C₂),　C₁ = (m/r)″ + 3(m/r)′/r,　C₂ = (m/r³)″ + 3(m/r³)′/r

Stable means σ > 0. The audit derived this, and each bundle derived it again. For a general mass function, r³σ is the same as the left-hand side of equation (78) of [9] (the equation for marginally stable orbits), with prograde as k > 0; the audit confirmed this exactly at 1,000 points with arbitrary rational m, m′ and m″. For Kerr (w = 0), σ = 0 reduces to r² − 6r ± 8a√r − 3a² = 0.

**Stable band.** For each direction, a connected component of the set where K ≥ 0, U > 0 and σ > 0 inside D (outside the outer horizon if there is one, otherwise r > 0).

**Width.** From the windows of the ends, [lower end of the outer window − upper end of the inner window, upper end of the outer window − lower end of the inner window], rounded outward. What is measured is a difference of the Boyer–Lindquist r, not a proper distance.

**Caveats.** Only linear stability in the radial direction is examined, not displacement out of the equatorial plane. This way of adding rotation is one choice of model; we do not ask whether it solves field equations.

## 3　The sealed answer

**How it was made.** For w > 0 and at finite positive radius, the tuple can change only when one of the following five things happens (reasons in Appendix A). The limits r → 0 and r → ∞, and the edge w = 0, are treated separately.
1. Two horizons merge.
2. Two light rings of the same direction merge.
3. σ = 0 at r_S.
4. Two roots of σ merge.
5. U = 0 at r_S.

The (r, w, a) satisfying each condition are enclosed by subdivision into boxes with outward-rounded interval arithmetic. In any cell untouched by the boxes that may contain a curve, the tuple is taken to be the same throughout, and it was determined at the centre of the cell. At the centre, for each of six functions, interval arithmetic confirmed that, within the range searched, the number of clusters of intervals that may contain 0 equals the number of roots counted in floating point, and that the derivative has a constant sign on each cluster. The order of the roots of different functions and the signs between them were read in floating point. Part of the column of cells containing w = 0 was separately left undecided.

**Range searched.** r goes up to 16. For r ≥ 16, U > 0 and σ > 0 everywhere with |a| ≤ 5/4 and w ≤ 8/5, so there are no ends there (Appendix A). For the columns with w ≥ 1/40 the lower end is 0.0117, and there is neither a horizon nor a band below it. In the column w ≤ 1/40, answers were given only to cells with a horizon; the outer horizon is at r > 1, so it is enough to look for band ends at r ≥ 0.9.

| | Main model | Answer check |
|---|---:|---:|
| Cells with a decided tuple | 3,662 | 3,683 |
| Cells where different tuples were obtained numerically at sample points inside | 357 | 341 |
| Cells undecided because a box possibly containing a curve touches them (of these, in the column w = 0) | 60 (25) | 58 (16) |
| Cells in the column w = 0 separately left undecided | 17 | 14 |

The widths and gaps were computed by floating-point bisection at 9 points of each cell: the corners, the midpoints of the edges and the centre (except points with w = 0). The comparison with the bundles allowed a tolerance of 10⁻⁹; in the event no tolerance was needed.

There was no cell in which the tuples at the sample points differed although no candidate curve touched the cell.

**Weak points of the sealed answer.**
- The answer in 7-1 was an exact calculation in rational numbers. This one is floating-point interval arithmetic, and the tuples at the centres also use ordinary floating-point calculation. The widths are approximate values at sample points and are not guaranteed over the whole cell.
- When the answer was sealed, the audit had already received the trial of the checker bundle (24 cells per model). It was not compared with the answer. That there are no ends at r ≥ 16 had, at that time, been accepted by reading the argument of the checker bundle. The argument in Appendix A was given by a reviewer after unsealing.
- At the design stage the audit had made a preview, a floating-point calculation at the cell centres. It knew this preview when it audited the checker bundle, and knew the sealed answer as well when it audited the primary bundle. Both bundles were accepted without asking for changes.
- When the answer was sealed, no third party had checked it. After unsealing, one of the reviewers reran the script and obtained the same CSV files.

The commit of the seal record is e8dd934 (21:32, Japan time); the first production run started at 21:40:23.

## 4　Two bundles

**Primary bundle (package 0.6.0, standard backend, 96 bits).** For each leaf it builds covers (ledger format 0.5) of six scans, for the horizon, K, U and σ. It does not square both sides of an equation to remove the square root. Where there is no horizon, it first encloses the radius b = r_S and scans U as a function of t = √(r − b). The function is then smooth even at t = 0, and a light ring just outside r_S is not missed. A cell is bisected to at most 9 levels and 47 decisions.

**Checker bundle (its own interval arithmetic, standard library only).** Every operation is rounded outward. The argument of the square root is cut at 0 before the root is taken; nothing is squared. Roots are shown by windows (opposite signs at the two ends and a constant sign of the derivative over the window) and by exclusion outside the windows. A cell is bisected to at most 6 levels. The whole column w = 0 is left undecided.

In both bundles a cell counts as measured only when the same tuple is shown in all subcells, and the width is the interval enclosing the intervals of the subcells.

## 5　Course up to production

- **Design and seal.** The approval of the design, the seal and the two production runs all took place on 2026-12-22.
- **Audit.** The audit read the code of both bundles and compared the formulas with those of the design using its own scripts (checker bundle: agreement at 400 rational points; primary bundle: relative difference at most 3.0 × 10⁻⁵⁷ at 2,000 points). Both were accepted as v1.
- **Production.** Each bundle was run once on the research PC, isolated with bwrap (no network, 20 parallel processes).

| | Gate before production | Main model | Answer check |
|---|---|---:|---:|
| Checker bundle | 6,618 tests; 4 trial files reproduced | 82 s | 77 s |
| Primary bundle (including replay of all leaves) | ledger replay; 4 trial files reproduced; 48 ledgers identical | 257 s | 228 s |

- **Unsealing.** After the hashes of the results of both bundles had been recorded, all three were compared at once. The comparison script was written before either set of CSV files had been looked at.

## 6　Results

**Tuples.** There were 0 disagreements in every pairing of the three (table in the summary). No bundle measured any of the cells in which the sealed answer had obtained different tuples at its sample points (357 in the main model, 341 in the answer check). Of the cells measured by at least one bundle, 3,564 in the main model and 3,486 in the answer check could be compared with the sealed answer; the remaining 51 and 42 are cells that the sealed answer left undecided.

**Types.** Number of cells measured by at least one bundle.

| h | n | Prograde | Retrograde | Main model | Answer check |
|---:|---:|---|---|---:|---:|
| 2 | 0 | I–∞ | I–∞ | 209 | 1,129 |
| 0 | 0 | P–∞ | I–∞ | 207 | 1,176 |
| 0 | 0 | P–O and I–∞ | I–∞ | 2 | 9 |
| 0 | 1 | S–P and I–∞ | S–P and I–∞ | 4 | 17 |
| 0 | 1 | S–O and I–∞ | S–P and I–∞ | 15 | 32 |
| 0 | 1 | S–∞ | S–P and I–∞ | 631 | 1,068 |
| 0 | 1 | S–O and I–∞ | S–O and I–∞ | 13 | 12 |
| 0 | 1 | S–∞ | S–O and I–∞ | 1,072 | 78 |
| 0 | 1 | S–∞ | S–∞ | 1,462 | 7 |

In the answer check, the sealed answer decided one further type (prograde P–P and I–∞, retrograde I–∞) in a single cell. Neither bundle measured that cell.

**Widths and gaps.**

| | Main model | Answer check |
|---|---:|---:|
| Rows present in both bundles | 3,132 | 1,888 |
| Rows whose two intervals are disjoint | 0 | 0 |
| Sealed values compared with the intervals of the primary bundle (outside) | 28,818 (0) | 17,820 (0) |
| Sealed values compared with the intervals of the checker bundle (outside) | 30,726 (0) | 21,762 (0) |
| Median interval length (rows present in both): primary bundle | 0.218 | 0.101 |
| Median interval length (rows present in both): checker bundle | 0.204 | 0.109 |

Much of the interval length comes from the change of the width itself as w and a move within the cell, and from overestimation in the enclosures.

**Undecided.** The primary bundle left 625 cells undecided in the main model and 838 in the answer check; the checker bundle left 751 and 1,016. The sealed answer alone decided 98 and 197 cells that neither bundle measured. Where the inner band is very thin, the windows of its two ends cannot be kept apart over the whole cell, which is probably one reason for undecided cells (the white strip just to the right of w_e in Figure 1).

**Ledgers.** A ledger is the record of the decisions that the primary bundle left for each cell. There are 8,192 of them, with 11,309 subcells (leaves) in the main model and 14,677 in the answer check. For each leaf they list, without gaps, on which ranges of r each function has a constant sign and which windows contain exactly one root (a cover).
- **During production:** the package recomputed and checked every leaf.
- **After unsealing:** the audit read all the ledgers with its own script, using neither the package nor the maker's code. It checked that the leaves fill each cell without gaps or overlaps, that the covers have no breaks, and that the tuples and widths assembled from the root windows agree with the CSV files; there were 0 problems. It also examined the sign written for each range of the covers, in floating point, at the corners and centre of the subcell and at the ends and an interior point of the range (about 11.92 million evaluations); there were 0 opposite signs. This is a check at points, not a proof over the whole intervals.

## 7　What the formulas and point calculations show

All of this was put together after unsealing. The facts underlying (a) and (b) are already in the literature. (c) was pointed out in review. The property of light rings in (b) had been used by the audit when it chose the curves for the sealed answer.

**(a) Static rings exist only for w > w_e, and w_e does not depend on a.** Let w > 0. The radius r_S where K = 0 is determined by w and γ alone and increases with w. There k = 0, so U = r² − 2mr and a drops out. Combining K = 0 with r = 2m gives

  2r² + (3γ − 2)r − 4γ = 0,　w_e = r³/(r + 2γ)

with exactly one positive root. U > 0 for w > w_e and U < 0 for w < w_e. For γ = 9/2, w_e ≈ 0.2041; for γ = 0, w_e = 1. Since r = 2m and K = 0 are f = 0 and f′ = 0 of the model without rotation, w_e **equals the w at which the horizon disappears in 7-1**. Moreover, f = 1 − 2m/r satisfies f′ = 2K/r, and K is negative for r < r_S and positive for r > r_S, so f is smallest at r_S. Hence for w > w_e we have r > 2m at every r > 0. On a horizon, r² − 2mr = −a² ≤ 0, that is r ≤ 2m, so for w > w_e there is no horizon for any a. Among the measured cells, every cell with n = 1 lies entirely to the right of w_e, and every cell with n = 0 entirely to the left.

That the radius of the static ring does not depend on the angular momentum was stated for Kerr–Newman (r = Q²/M) by Collodel et al. [7]. The condition K = 0, that is m = rm′, does not contain a, so the same holds for metrics of this form whatever the mass function. For Kerr–Newman (m = M − Q²/(2r)) it gives back r = Q²/M.

**(b) The radius at which two light rings merge is given by an equation without a.** Let w > 0. For light, V″ + 3V′/r is proportional to C₂. So where two light rings merge (V′ = V″ = 0) we must have C₂ = 0, that is

  3r⁵ − 6wr³ − 15γwr² − w²r − 3γw² = 0

The coefficients change sign once, so there is exactly one positive root r for each w. Solving U = 0 for a there with k = +√K gives a signed value a(w); a positive value is the merging curve for prograde orbits and a negative one that for retrograde orbits. The solid line in Figure 1 is |a(w)|. Moreover, where U = 0 we have σ = −r²C₂(rk − a)², so σ is also 0 at the merging point. This is the rotating form of what we saw in 7-1, where the outer end of the inner band passes from P to O.

For a general mass function, C₂ = 0 can be written 3m − 3rm′ + r²m″ = 0. This is the same equation as (54) of [9] (V″ = 0 for light; it does not contain a). What this note did was to draw it as a curve in the plane (w, a) and compare it with the measured map.

**(c) The region with two prograde bands stretches along the curve on which the horizon disappears.** Examining the undecided cells at points shows that, to the left of w_e, the region with two prograde bands continues as a thin strip just above the curve a_H(w) on which the horizon disappears. In the main model its extent, measured from a_H, shrinks from about 0.30 at w = 0.2 to about 0.036 at 0.1 and about 0.005 at 0.05 (floating point). Over the width 1/40 of a cell in w, a_H itself moves by about 0.1, so such thin parts do not fit into a closed cell.

At still smaller w the region widens again and reaches a > 1. At every point of the following rectangles there are at least two prograde bands (confirmed by the audit with its own outward-rounded interval arithmetic).
- γ = 9/2: w ∈ [1/2000, 1/1000], a ∈ [1, 5/4]
- γ = 0: w ∈ [1/100, 1/40], a ∈ [1, 5/4]

A third reviewer (Gemini) computed eight points independently, from the definitions of §2 and with exact root isolation. Six of them, four with a = 1 or 5/4 and two just above a_H, have two prograde bands (P–O and I–∞), and two comparison points at slightly larger a have one.

The preview made at the design stage (a point calculation at the centres of the cells) also contained cells with two prograde bands above the measured range, 13 in the main model and 41 in the answer check, all of them left undecided by the bundles and the sealed answer. The audit had this preview but overlooked it when summarising the results, and wrote in the first draft that pairs of prograde bands occur only at small rotation. This was corrected after a reviewer pointed it out. **If a trend is read only from the cells that could be measured, what lies where measurement is hard is mistaken for something that is not there.**

The audit checked the formulas of (a) and (b) with 50-digit calculation (`chat_check_lemmas_7_2.py`). The agreement with the equations of [9] was checked with `chat_check_prior_formulas_7_2.py`.

## 8　What this shows and what it does not

**It shows:**
- For any two of the primary bundle, the checker bundle and the sealed answer, there were 0 tuple disagreements on the cells both decided. All three decided 3,191 cells in the main model and 2,805 in the answer check.
- In both models, cells with two retrograde bands were measured in every row of a.

**It does not show:**
- The types of the undecided cells. The measured cells with two prograde bands lie at a ≤ 105/256 (main model) and a ≤ 95/256 (answer check), but these numbers are not the positions of a bifurcation. Beyond them there **are** places with two bands (§7(c)).
- The exact shape of the purple region in Figure 1. Only the two rectangles of §7(c) were confirmed with intervals, and that by the audit alone, after unsealing.
- That three or more bands occur nowhere.
- Stability against displacement out of the equatorial plane.
- That this metric follows from asymptotic safety, or that it is realised as an astronomical object.

## 9　Record of deviations, failures and stops

- **Bands missed by the preview.** The preview at the design stage (cell centres, floating point) missed thin bands of width 1.2–1.4 × 10⁻⁴ in 6 cells of the answer check. This was found by comparison with the sealed answer, and a finer grid gave agreement. The preview is not used as a basis for the results.
- **Two stops at the gate of the primary bundle.** The first time, the operator ran it in a cloud environment instead of the research PC, and the ledger replay failed (the cause was not investigated). The second time, on the research PC, a command written by the audit to list the ledger hashes did not work inside the isolation. The command was corrected, and production started after the remaining gate had been passed. Production had not started at either stop.
- **Misread trend.** The first draft was written so that pairs of prograde bands seemed to occur only at small rotation. Review showed this to be wrong, and it was corrected (§7(c)).
- **Reviewers and makers.** One reviewer is the same product (Codex) that built the primary bundle. The other is a separate conversation of the same product (Claude) as the audit.
- **Misreading in the registration.** The registration of the primary bundle misread a formula of the design in its description of the Kerr limit. The frozen registration was not changed, and the correction was given in the report. It does not affect the formulas or the calculation.
- **Disclosure by the maker of the checker bundle.** The maker disclosed that it had read the draft of 7-1 as an auditor and knew the results of 6-5. It states that it did not use them in the calculation of this bundle.
- **A check outside the audit.** A conversation of Claude separate from the audit ran the code of the primary bundle before production (no disagreement was reported). The audit does not count this as evidence.
- **Receipt of the checker results.** The results of the checker bundle reached the audit as separate files, not as a zip archive. The hash of each file matched the record.

## 10　Reproduction

The design, the seal record, the audit records, the results of the two bundles, the sealed answer and its script, the comparison script and the figure script are in the research repository, under `docs/series7_stability_width_20261221/` (results in `result_7_2/`). The two bundles and the ledgers are in the reproduction package published with this note.

## Use of AI

- Design, audit, sealed answer, comparison and drafting of this note: Claude (Anthropic)
- Primary bundle: Codex (OpenAI)
- Checker bundle: Muse (Meta)
- Operation of the research PC: ChatGPT (OpenAI; a conversation separate from the maker)
- Reviews of the Japanese draft: Claude (Anthropic; a conversation separate from the audit) and Codex (OpenAI)
- Second review, of the parts written after the first reviews: Gemini (Google)
- Search for prior work: Perplexity (its verdicts were corrected by the audit against the sources)
- Question, policy, rulings and the decision to publish: the author

## Appendix A　Why five cases are enough

This combines arguments given independently by the first two reviewers, with additions by the third. Let w > 0 and X = rk − a.

1. **When U = 0 and σ = 0 happen together.** Where K > 0 and U = 0, σ = −r²C₂X² and U′ = (r⁴/k)XC₂. (K = 0 belongs to cases 3 and 5.) So both vanish only if C₂ = 0 (then U′ = 0, case 2) or X = 0 (then Δ = 0, on a horizon).
2. **When a band end reaches a horizon.** On a horizon, U = −X² ≤ 0. If U = 0, then X = 0 and Δ′ = 2(r²K − a²)/r = 0, so two horizons merge (case 1). If only σ = 0 passes through the horizon, U < 0 there and the bands do not change.
3. **Everything else.** Two roots of U or two roots of σ merge in cases 2 and 4; a root passes r_S in cases 3 and 5. For w > 0 the zero r_S of K is always unique and simple. If r_S lies on a horizon, U(r_S) = −a². For a > 0 this is negative, so there is no static ring and no band end on either side; for a = 0 it is 0 and Δ′ = 0, which is in cases 1 and 5. If none of these happens, the order of the roots and the signs between them do not change. At a = 0 the two directions merely coincide, and no new case arises.
4. **The edge w = 0.** As a decreases to 0, the inner horizon of Kerr escapes to r = 0. This is not among the five, so the cell containing the origin was left undecided.
5. **r → 0.** For w > 0, r_S > 0 and there are no circular orbits below it. Δ = a² + r²(1 − 2r²/S), and 2r²/S → 0 as r → 0, so Δ > 0 near r = 0 even for a = 0. Neither a horizon nor a band end escapes to r = 0.
6. **r ≥ 16** (0 ≤ w ≤ 8/5, |a| ≤ 5/4, 0 ≤ γ ≤ 9/2). K > 0. U ≥ r² − 3r − 2.5√r > 0, and so Δ = U + X² > 0. The quantity σS³/r⁸, σ times a positive factor, is at least 1 − 6/r − 3w²/r⁴ − 9γw²/r⁵ − 8γ²w²/r⁶ − 3a²/r² − 8|a|/r^{3/2}, which is greater than 0.44.

## References

[1] A. Bonanno, M. Reuter, Renormalization group improved black hole spacetimes, Phys. Rev. D 62, 043008 (2000).
[2] M. Gürses, F. Gürsey, Lorentz covariant treatment of the Kerr–Schild geometry, J. Math. Phys. 16, 2385 (1975).
[3] D. Pugliese, H. Quevedo, R. Ruffini, Equatorial circular motion in Kerr spacetime, Phys. Rev. D 84, 044030 (2011), arXiv:1105.2959.
[4] D. Pugliese, H. Quevedo, R. Ruffini, Equatorial circular orbits of neutral test particles in the Kerr–Newman spacetime, Phys. Rev. D 88, 024042 (2013), arXiv:1303.6250.
[5] Z. Stuchlík, J. Schee, Circular geodesic of Bardeen and Ayon-Beato-Garcia regular black-hole and no-horizon spacetimes, Int. J. Mod. Phys. D 24, 1550020 (2015), arXiv:1501.00015.
[6] J. Schee, Z. Stuchlík, Gravitational lensing and ghost images in the regular Bardeen no-horizon spacetimes, JCAP 06 (2015) 048, arXiv:1501.00835.
[7] L. G. Collodel, B. Kleihaus, J. Kunz, Static orbits in rotating spacetimes, Phys. Rev. Lett. 120, 201103 (2018), arXiv:1711.05191.
[8] J. F. M. Delgado, C. A. R. Herdeiro, E. Radu, Equatorial timelike circular orbits around generic ultracompact objects, Phys. Rev. D 105, 064026 (2022), arXiv:2107.03404.
[9] I. Dymnikova, A. Dobosz, B. Sołtysek, Classification of circular equatorial orbits around regular rotating black holes and solitons with the de Sitter/phantom interiors, Universe 8, 65 (2022), doi:10.3390/universe8020065.
[10] C. Bambi, G. Lukes-Gerakopoulos, Testing the existence of regions of stable orbits at small radii around black hole candidates, Phys. Rev. D 87, 083006 (2013), arXiv:1302.0565.
[11] R. Kumar, S. G. Ghosh, Photon ring structure of rotating regular black holes and no-horizon spacetimes, Class. Quantum Grav. 38, 085010 (2021), arXiv:2004.07501.
