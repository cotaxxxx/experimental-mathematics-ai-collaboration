# GeoEnclosure Experimental Mathematics 7-1: Deciding the Number of Bands of Stable Circular Orbits and Enclosing Their Widths in a Quantum-Corrected Model — 4,096 Cells per Model
## For γ = 0, once w exceeds 1 and the horizon disappears, the band of stable orbits splits in two; the inner band is born with width 0, and the gap between the bands closes to 0, leaving one band again. In the main model, too, the types of the measured cells never contradict this order. Two separately built implementations had 0 disagreements on the cells both measured, and 0 mismatches with the sealed answer for γ = 0

2026-12-22 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-1 doi:10.5281/zenodo.25415507
- Experimental Mathematics 6-6 doi:10.5281/zenodo.25486443

## Summary

GeoEnclosure is a way of working assembled from existing theory. The steps are:
1. **Decide what to measure.**
2. **Enclose the values with interval arithmetic.**
3. **Read the signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the first in series 7 (widths of stability). Series 6 counted the **numbers** of horizons, light rings and circular orbits. Series 7 measures where stable circular orbits lie and how **wide** the region is. This is the first time GeoEnclosure has been used to measure widths rather than numbers. The evidence grade of the computational records is DIAGNOSTIC_ONLY (for diagnosis; not treated as a mathematical proof).

**Question.** A particle orbiting a star or a black hole cannot follow a stable circle at every radius. For Schwarzschild, the stable circular orbits form one band (6, ∞), outside the innermost stable circular orbit (ISCO, x = 6). In the quantum-corrected model of 6-1 [1], as the strength w of the correction and the shape parameter γ vary, how many bands of stable orbits are there, and how large are the widths of the bands and the gap between them?

**Model.** The static, spherically symmetric spacetime of 6-1, ds² = −f dt² + f⁻¹ dr² + r² dΩ². M = 1, x = r/M (geometric units).

  f(x) = 1 − 2x²/N(x),　N(x) = x³ + w(x + γ)

This is exactly the formula of Bonanno and Reuter [1]: w is Ω = ω̃/(G₀M²) of [1], and γ is a parameter of [1]. Here we let both vary freely.

The plane (w, γ) ∈ [0, 8/5] × [0, 8] is divided into 64 × 64 closed cells. The edge w = 0 is Schwarzschild.

**What is measured.** In each cell we count the tuple (h, a, b, e) and enclose the widths of the finite bands.
- h: the number of horizons
- a: the number of static spheres (radii outside the horizon with f > 0 and f′ = 0, where a particle can stay at rest with zero angular momentum)
- b: the number of stable bands
- e: the sequence of the kinds of band ends. An end is S (static sphere), P (light ring; the radius of the photon sphere in spherical symmetry), I (σ goes from negative to positive, ISCO type), O (σ goes from positive to negative), or ∞
- ℓ₁: the width of the inner band; g₁: the gap between the bands. Both are enclosed in intervals valid at every point of the cell

A cell is **measured** only when it is shown that one tuple holds for every (w, γ) in the closed cell, that every end is a simple root, and that a window is established for each end. When a cell is examined by splitting it into subcells, this must be shown in every subcell and the tuple must be the same in all of them. Otherwise the cell is undecided.

**Answer check.** The model with γ = 0, f₀ = 1 − 2x/(x² + w), is examined on the same 4,096 cells. The audit (the role responsible for the design, the sealed answer and the comparisons; in this experiment, the AI Claude) decided the answer for each cell exactly, computed ℓ₁ and g₁ to high precision at both end values of w in each column, and sealed them with SHA-256 before any bundle's result.

**Two bundles.** A bundle is a separately built implementation together with its records.
- **Primary bundle:** uses only the public API of the GeoEnclosure 0.6.0 package.
- **Checker bundle:** written with its own interval arithmetic, without seeing the package.

The two bundles were built by AIs of different companies, and neither saw the other's code or results. The production runs on the research PC were each done once, by operators in separate conversations.

**Results.**

| | Primary bundle | Checker bundle |
|---|---:|---:|
| Answer check: cells measured (matching the sealed answer) | 3,520 (3,520) | 3,776 (3,776) |
| Answer check: mismatches with the sealed answer | 0 | 0 |
| Answer check: width endpoint checks (outside) | 3,584 (0) | 4,096 (0) |
| Main model: cells measured | 3,483 | 3,666 |
| Main model: disagreements on the 3,483 cells both measured | 0 | 0 |

The answer check depends on w only, so its 64 rows in γ repeat the same computation. Without the repetition, the tuples are checked on 55 columns (primary) and 59 columns (checker), and the width endpoints 56 and 64 times.

**What we saw.**
- **Exact structure of the answer check (γ = 0).** As w increases, the type of the stable bands changes in this order.
  - 0 < w < 1: with a horizon. One band (I, ∞).
  - 1 < w < w_P ≈ 1.2120: the horizon is gone, and a static sphere appears at x = √w. Two bands, [S, P) and (I, ∞).
  - w_P < w < w_m = 3/4 + 1/√2 ≈ 1.4571: the two light rings have merged and disappeared. Two bands, [S, O) and (I, ∞).
  - w > w_m: the gap between the bands has closed. One band [S, ∞).
- **The inner band is born with width 0, and the gap closes to 0.** As w → 1⁺, ℓ₁ → 0 and g₁ → 1 + √7 ≈ 3.646. As w → w_m⁻, g₁ → 0 and ℓ₁ → 1 + √2/2 ≈ 1.707. At w_P the outer end of the inner band changes from P to O, but ℓ₁ and g₁ are continuous.
- **In the main model, too, the measured cells showed these four types.** Three types appear in the 3,483 cells measured by both bundles, and all of them agree. The 148 cells of the remaining type, [S, P) and (I, ∞), rest entirely on the checker bundle. Adding the 183 cells measured by the checker bundle only gives 3,666 cells; in no row of γ does the order of the types, as w increases, contradict that of the answer check. The places where the type changes tend to move to smaller w as γ grows (Figure 1(a)).
- **After unsealing, the main model was also given an exact answer for each cell (§11).** The type can change only on three algebraic curves, and the type of 3,717 cells is decided exactly. All 3,483 cells of the primary bundle and all 3,666 cells of the checker bundle match it. The 148 cells are included.

**Figure 1.** (a) Type of the stable bands in the main model. Hatching marks the 183 cells measured by the checker bundle only (this includes every pink cell). The three white curves are the exact boundaries between types (after unsealing, §11). (b) Width ℓ₁ of the inner band and gap g₁ in the answer check (γ = 0). Each rectangle is an interval valid over the whole range of w in its column (outline: primary bundle; fill: checker bundle). The black lines are curves computed from the algebraic formulas. Columns 41 and 47 have no outline because the primary bundle left them undecided.

![Figure 1](figure_7_1/figure_7_1_en.png)

## 1　Where this note stands

**The splitting of the stable band.** This is a known phenomenon. For Reissner–Nordström naked singularities, the stable region splits in two for 1 < Q/M < √5/2, and there are orbits with zero angular momentum (a static sphere) at radius Q²/M [2]. At Q/M = √(9/8) the light rings disappear, and the outer end of the inner band changes from a light ring to a point where σ = 0. Beyond √5/2 there is one band. **The order of the types in this note is the same as this Reissner–Nordström order.**

Vieira et al. showed that the Kehagias–Sfetsos naked singularities of Hořava gravity are always accompanied by an "antigravity sphere" on which a particle can stay at rest, and that the circular orbits resemble those of the Reissner–Nordström case [5]. Stuchlík and Schee showed that static spheres also appear in the horizonless regular spacetimes of Bardeen and Ayón-Beato–García [3]. In the Ayón-Beato–García case (g/m > 2) another disc can be hidden inside the static sphere (this is different from the inner band of the model in this note). Berry et al. studied photon spheres, ISCOs and OSCOs in another regular spacetime [6]. Delgado et al. showed in general that the radial stability of a light ring determines whether timelike circular orbits exist near it and whether they are stable [7]; the behaviour at the end P is an instance of this result. The seed of this note was [3], found in the survey of earlier work for 6-5.

**The quantum-corrected model.** The model is the correction of Bonanno and Reuter based on asymptotic safety [1]. The authors of [1] choose γ = 9/2. For γ = 0 a curvature singularity remains at the centre, so we do not call every horizonless case "regular". Rayimbaev et al. studied the ISCO of this spacetime in the range with a horizon, and give 4.64575 for γ → 0 at the extremal horizon (w = 1 in this note) [4]. This agrees with 2 + √7 of §3. Bound orbits and orbital precession are studied by Lin and Deng [8].

**The focus of this note:**
- Decide the **number and type** of the bands by interval arithmetic, for each closed cell of the plane of two parameters.
- Enclose the **widths and gaps** in intervals valid at every point of the cell.
- For γ = 0, find exactly the points where the type changes and the limits of the widths there.

**On priority.** That the stable band can split in two is known. The author is not a specialist in this field and the literature survey is not exhaustive, so no priority is claimed for the results of this note. If there is an earlier report, we defer to it.

## 2　What is measured

**Formulas.** The audit derived them from f at the design stage, and each bundle derived them again (there was no discrepancy). H = N − 2x² (f = H/N). The search region D is the outside of the outer horizon x₊ if there is a horizon, and all x > 0 otherwise.

| Symbol | Formula | Meaning |
|---|---|---|
| H | x³ − 2x² + wx + t (t = wγ) | horizons (H = 0) |
| A | x³ − wx − 2t | f′ = 2xA/N². A = 0 is the static sphere |
| P | N² − 3x⁵ − wx³ | 2f − xf′ = 2P/N². P = 0 is a light ring |
| M | x⁶ − 6x⁵ + 6wx⁴ + (11t + 2w)x³ − 3w²x² − 9wtx − 8t² | σ = 3ff′ − 2xf′² + xff″ = 2xM/N³ |

Timelike circular orbits have E² = 2f²/(2f − xf′) and L² = x³f′/(2f − xf′), and exist where f > 0, f′ ≥ 0 and 2f − xf′ > 0. Where f′ = 0, L = 0 and the particle can stay at rest. A circular orbit is stable where σ > 0. This is linear stability against small radial displacements (because the spacetime is static and spherically symmetric, no instability arises out of the orbital plane).

**Stable set.** S = {x ∈ D : f > 0, A ≥ 0, P > 0, M > 0}. A connected component of S is called a **stable band**. With this definition, at the moment when the gap between two bands becomes 0 (a double root of σ), there are still two bands, because the marginal point is excluded. The end at the static sphere (A = 0) belongs to the band; the ends P, I and O do not. For Schwarzschild (w = 0), σ = 2(x − 6)/x³ and the band is (6, ∞) (x = 6 is marginal).

**Widths.** If the window for the root at each end is valid at every point of the cell, the width of a band lies in [lower end of the outer window − upper end of the inner window, upper end of the outer window − lower end of the inner window]. The interval widens by as much as the parameters move within the cell. What is measured is a difference in x, not a proper distance.

**Caveat.** We read the signs of the formulas for circular orbits of test particles. We do not address the physics of discs, radiation, or whether the model solves field equations.

## 3　The sealed answer (γ = 0)

For γ = 0 we have t = 0, A = x(x² − w), and the static sphere is x = √w. The numbers h, a, b and e depend on w only, and the points where the type changes are obtained exactly as roots of the discriminants and resultants of H, A, P and the numerator of σ. The audit enclosed these roots in rational intervals and decided the tuple of each cell.

| w | What happens |
|---|---|
| 1 | The two horizons merge (discriminant of H). At w = 1 one horizon remains; for w > 1 it is gone and the static sphere appears |
| w_P = 9/16 + 3√3/8 ≈ 1.2120190528 | The two light rings merge at x = 3/4 + √3/2 and are gone for w > w_P (discriminant of P). σ is also 0 at the same point (resultant of σ and P) |
| w_m = 3/4 + 1/√2 ≈ 1.4571067812 | Two roots of σ merge at x = 3/2 + √2. The gap becomes 0, and for w > w_m there is one band |

The discriminant of σ also vanishes at 3/4 − 1/√2 ≈ 0.0429, but this double root is at x = 3/2 − √2 ≈ 0.086, inside the horizon and outside D, so the type does not change.

The columns containing a point where the type changes (i = 39, 40, 48, 58) and the column containing w = 0 (i = 0), 320 cells in all, are undecided in the sealed answer too (no single tuple holds in the cell). The tuple was decided for the remaining 59 columns, 3,776 cells.

**Exact limits** (checked by two reviewers with symbolic computation and by the audit numerically to 50–60 digits).
- For γ = 0, M = x²(x⁴ − 6x³ + 6wx² + 2wx − 3w²) and P = x²(x⁴ − 3x³ + 2wx² − wx + w²). At w = 1 they factor as x²(x − 1)²(x² − 4x − 3) and x²(x − 1)(x³ − 2x² − 1). Hence as w → 1⁺ the static sphere, the inner light ring and the outer end of the inner band all gather at x = 1, and ℓ₁ → 0. The inner end of the outer band is 2 + √7, so g₁ → 1 + √7.
- At w = w_m the static sphere is √w_m = 1/2 + 1/√2 and the double root of σ is 3/2 + √2. Hence ℓ₁ → 1 + √2/2 and g₁ → 0.
- At w_P the two light rings merge at x = 3/4 + √3/2 ≈ 1.6160, and the inner root of σ is there too (ℓ₁ ≈ 0.5151). ℓ₁ passes continuously from (root of P) − √w to (root of σ) − √w. To the left of w_P the light-ring root turns back, so ℓ₁ and g₁ have vertical tangents. The same happens to the left of w_m, where the two roots of σ turn back.

ℓ₁ and g₁ at both end values of w in each column were obtained as high-precision approximations from rational intervals enclosing the roots (width below 2⁻¹²⁰), and were sealed together with the tuples. The commit of the seal is 79da354 (2026-12-22 17:00:45, Japan time); the first production run started at 18:08:51.

**What can be said for general γ (after unsealing).** The boundary where the horizon disappears is, from the discriminant of H, the positive root of 4w² + (27γ² + 36γ − 4)w − 32γ = 0 (w = 1 for γ = 0). This formula is exact. At the four corners of every measured cell, the presence or absence of a horizon did not contradict it. On the boundary, f = f′ = 0 at the point where the two horizons merge, so A, P and σ also vanish at the same x. In numerical computations by the audit and by a reviewer, ℓ₁ → 0 as the boundary is approached from above (this is not a proof). At γ = 9/2, the choice of [1], the type changes at w of about 0.2041, 0.2950 and 0.4461 in turn (rounded from enclosures, by rational bisection, of the roots of D_H, D_P and D_M of §11).

## 4　Two bundles

**Primary bundle (package 0.6.0, public API only, standard backend).** For each cell it makes covers of four scans, H, A, P and M (ledger format 0.5). A cover is a record that divides the scanned range into root windows and pieces on which the sign is constant. H and A are scanned over [1/256, 16]; P and M from the left end of the window of the outer horizon (or of the static sphere) to 16. A cell is decided only when the order of the roots matches exactly one of four registered types (one band with a horizon; [S, P) and (I, ∞); [S, O) and (I, ∞); [S, ∞)); an order not in the table is left undecided rather than guessed. Bounds on the formulas, outside the ledger, show that for 0 < x ≤ 1/256 there are no circular orbits, because H > 0 and A < 0, and that for x ≥ 16 all of H, A, P and M are positive. Each root window is shrunk up to 10 times at each end, and an undecided cell is split up to 2 levels (4 subcells). The widths are obtained by rational subtraction from the hulls of the windows with the same number over the subcells, and rounded outward to 12 digits.

**Checker bundle (its own interval arithmetic, standard library only).** It uses floating-point interval arithmetic with outward rounding, and encloses polynomials by the intersection of the Horner form and the mean value form. It looks for candidates in floating point, and establishes the roots by windows (opposite signs at the two ends and a constant sign of the derivative on the window) and by exclusion outside the windows. A cell is bisected up to 7 levels (in the main model alternately in w and γ), and is measured only when all the small boxes have the same tuple. The width is the hull of the union of the intervals of the small boxes (from the smallest lower end to the largest upper end), rounded outward to 12 digits. One operation, the subtraction of one window end from another, is not rounded outward. Its error is at most 2⁻⁵⁰ (about 9 × 10⁻¹⁶), so **the recorded interval, widened by 10⁻¹² at each end, is valid at every point of the cell**. Whenever this note speaks of a width interval of the checker bundle, this proviso is included. The column w = 0 is left undecided because analysis shows that no single tuple holds there.

## 5　Course up to production

- **Design and seal:** the design was approved on 2026-12-22. The sealed answer was given to neither bundle and was sealed with SHA-256 before both production runs (§3).
- **Fix to the checker bundle:** in v1 the audit found one line where the offset from the centre in the mean value form was not rounded outward. With its own check the audit showed an example in which the unrounded value is not rigorous, and asked for a fix. The code of v2 differs only in that line (one line of record was added to the design document), and its trial output was byte-identical to that of v1.
- **Width rounding in the checker bundle:** the audit noticed already in v1 that the subtraction of window ends was not rounded outward, but judged that "the rounding to 12 digits absorbs it" and did not ask for a fix. A reviewer pointed out that this reasoning is wrong (it is not absorbed if the result is rounded exactly onto a grid point). The audit read the source again and handles the matter by the proviso in §4. The output has not been replaced.
- **Primary bundle:** the audit read it, checked the formulas at 300 rational points (0 mismatches), and checked the assignment of the four types against the definition of the stable set. Production requires the commit of the author's approval record (d4a5d5db, 18:38:16) as an argument; it was started with that commit at 18:41:35. The time written in the body of the approval record was a slip, and a correction has been appended.
- **Production:** run on the research PC, isolated with bwrap (no network).

| | Gates | Main model | Answer check |
|---|---|---:|---:|
| Primary bundle (1 process) | trial reproduced; 93 self-tests of the package | 162 s, plus 25 s for replay of all leaves and output | 201 s, plus 48 s for the same |
| Checker bundle (20 parallel) | 8,636 test checks; 4 trial files reproduced | 27 s | 9 s |

- **Unsealing:** the hashes of the checker bundle's results were written into the seal record before the results were opened. The primary bundle's results reached the audit, with their contents visible, after both production runs had finished. The audit wrote down their hashes before comparing them with the sealed answer or with the checker bundle.

## 6　Results

**Answer check (γ = 0) × sealed answer.**

| | Measured | Match | Mismatch | Measured where the seal is undecided | Missed | Width endpoint checks | Outside |
|---|---:|---:|---:|---:|---:|---:|---:|
| Primary bundle | 3,520 | 3,520 | 0 | 0 | 256 (columns 1, 2, 41, 47) | 3,584 | 0 |
| Checker bundle | 3,776 | 3,776 | 0 | 0 | 0 | 4,096 | 0 |

The 320 cells undecided in the sealed answer were undecided in both bundles.

**Main model: primary bundle × checker bundle.**

| | Cells |
|---|---:|
| Both measured, and agree | 3,483 |
| Both measured, and disagree | 0 |
| Measured by the checker bundle only | 183 |
| Measured by the primary bundle only | 0 |
| Undecided in both | 430 |

Types of the 3,666 cells measured by at least one bundle: [S, ∞) 2,554; (I, ∞) (with a horizon) 637; [S, O) and (I, ∞) 327; [S, P) and (I, ∞) 148. The last 148 cells were all measured by the checker bundle only. The 183 cells of the checker bundle alone consist of 148 of this type, 16 of (I, ∞), 15 of [S, O) and (I, ∞), and 4 of [S, ∞).

**Partial support for the 148 cells (after unsealing).** The ledger of the primary bundle contains 50 leaves (subcells) decided to be of the same type, in cells that remained undecided as a whole. All 50 lie in these 148 cells, and all 100 intervals for the width and the gap meet the intervals of the checker bundle.

**Widths.** Among the 624 common rows, no pair of intervals from the two bundles is disjoint (if both contain the true value, they must meet). The interval of the checker bundle is shorter in 621 rows. In the 1,792 common rows of the answer check, the checker bundle is shorter in 1,600 rows and the primary bundle in 192 (g₁ in columns 42–44). In all four outputs, the cells with a finite band and the width rows correspond exactly.

**Order of the types.** Among the measured cells, in every row of γ the types follow (I, ∞) → [S, P)|(I, ∞) → [S, O)|(I, ∞) → [S, ∞) as w increases, with 0 rows going back. In every column of w the types move in the same direction as γ increases, with 0 columns going back. Only the two rows of smallest γ (j = 0, 1) have no measured cell of type [S, P)|(I, ∞). This does not rule out a reversal or another type inside the undecided cells. The narrower a region is, the more its number of cells understates its area.

**Reasons for undecided cells.** Primary bundle, main model: no complete cover of the roots 467; order not in the table or windows overlapping 82; column w = 0, 64. Answer check: cover 448; hulls of the subcell windows overlapping 64; column w = 0, 64. Checker bundle, main model: failure of root windows or exclusion 366; column w = 0, 64. Answer check: roots 256; column w = 0, 64.

**Ledger.** The ledger of the primary bundle has 5,784 leaves for the main model and 5,760 for the answer check. All leaves were replayed, with 0 leaves without a rule and 0 rules without a witness. A leaf is a cell or a subcell of a cell, so the number of leaves differs from the number of cells.

## 7　What was checked

- The hashes of both bundles' results were written into the seal record before the comparison (§5). The individual hashes of the primary bundle's CSV files were not in the operator's report; the audit computed them on receipt. The 4 CSV files and 3 logs of the checker bundle match the hashes the operator reported right after production. The hash of the primary bundle's ledger matches the bundle's own replay record.
- For both bundles the trial output was reproduced byte for byte on the research PC before production.
- The comparison with the sealed answer and the comparison between the two bundles were done with the audit's own scripts (reading the values as rationals).
- The main model has no sealed answer. For the 3,483 cells measured by both, the support is the agreement of two separate implementations. For the 183 cells measured by the checker bundle only, the support is the computation of the checker bundle (some of the 148 cells have the partial support of §6). The exact answer made after unsealing (§11) also matches the types of all 183 of these cells.
- Inspection after unsealing (for reference): the audit computed 5 points in each of the 3,666 measured cells, 18,330 points, in floating point, and found 0 mismatches of type and 0 widths outside the intervals. One reviewer examined 9 points per cell with a separate script that certifies the roots, and also reported 0 mismatches. Both are checks at points, not proofs for whole cells.

## 8　What this shows and what it does not

**What it shows:**
- In the answer check, in every cell measured by either bundle, the tuple matched the sealed answer and the width intervals contained the sealed values.
- In the main model, on the cells measured by both bundles, the tuples of two separate implementations agreed and the width intervals met.
- Four types appeared in the measured cells of the main model, and in no row of γ does their order contradict that of the answer check. Of the four, [S, P) and (I, ∞) rests, in the main model, on the checker bundle only.

**What it does not show:**
- A proof that each cell of the main model is right. The main model has no sealed answer. The answer of §11 concerns the types only and was made by the audit after unsealing; it is not a proof of the width intervals.
- That there is no fifth type, from the results of the two bundles alone. The primary bundle is built to leave everything outside the four registered types undecided (in the answer of §11, no decided cell has a fifth type).
- That the boundaries between types are monotone in γ.
- Any check of the dependence on γ by the answer check, which depends on w only.
- The types of the undecided cells, from the results of the two bundles alone. Near the boundaries between types, both bundles are undecided (the analysis of §11 decides the type of 51 of these cells).
- The values of the widths inside a cell. What is recorded is an interval valid at every point of the cell, not an exact value.
- That the model of 6-1 solves field equations, or that a disc would actually sit in these bands.
- Priority (§1).

**On the package.** The primary bundle left more cells undecided than the checker bundle (by 256 in the answer check and 183 in the main model), and its width intervals were longer in most rows. However, the limits on splitting a cell differ (at most 4 subcells against 128 small boxes), so this does not rank the package. The ledger does not yet check quantities (widths) read from witness windows. We recorded candidates for improvement: a form in which quantities can be declared in the ledger, a form that keeps partial covers in undecided leaves, and a tool that narrows root windows over a parameter box (fix log #32–34).

## 9　Record of deviations, failures and stops

- While the sealed answer was being made, column 1 was undecided at one point. We confirmed that the double root of σ (w ≈ 0.0429, x ≈ 0.086) is inside the horizon and outside D, added a rule, and restored the column (§3).
- The audit's first floating-point exploration was stopped on a time limit and replaced by computing the roots of polynomials.
- The rounding that was not outward in v1 of the checker bundle (§5). After its trial, the checker bundle restricted the region of certification to D and limited the splitting for widths to depth 4 (disclosed in its design document; what is counted did not change).
- The reviews found errors in the notation of the band ends, the Reissner–Nordström range, the description of the origin of the model, and the reasoning about rounding (§5). They have been corrected. The numbers in the results did not change.
- A third bundle was requested from another maker (Perplexity). The audit read the code of v1 and found no hole that would produce a wrong decision, and the 18 cells measured in its trial did not disagree with the two bundles. However, it was built not to split cells, and it measured no width in the main model. Since §11 gave the exact types for the main model, it was ended without a production run. The results of this note rest on the two bundles only.

## 10　Reproduction

The following are in the research repository under `docs/series7_stability_width_20261221/`.
- Design: `DESIGN_EXPERIMENT_7_1_20261221.md`
- Seal: `CHAT_SEAL_EXPERIMENT_7_1_20261222.md`
- Audit records: `CHAT_AUDIT_*_7_1_*`; approval record `APPROVAL_EXPERIMENT_7_1_PRIMARY_20261222.md`
- Results: `result_7_1/` (cell tables and widths of the two bundles, comparison scripts and outputs, hashes)
- Exact answer after unsealing: `exact_map_7_1/`
- Figure: `note_7_1/figure_7_1/make_figure_7_1.py`
- Reviews and responses: `review_7_1/`, `CHAT_AUDIT_REVIEW_7_1_JA_20261222.md`

The sealed answer with its script, the two bundles and the ledgers are in the reproduction package published with this note.

## 11　What we found after unsealing

This section is an analysis made by the audit after the results were opened. It is not an answer check under the rules of the seal. An AI of the same family as the audit (Claude Code) recomputed it without seeing the audit's scripts, and the identity, the formulas of the curves and the cell counts agreed. The proof for cell (1, 0) and the reason why the end O remains were added following its remarks. An AI of a different family (Gemini) also reviewed it: it recomputed the identity, the four discriminants and the six resultants symbolically and found agreement, and proved cell (1, 0) with the same conclusion. Only the former reproduced all 3,717 cells.

**An identity on light rings.** Put p = 2f − xf′. For any f,

  σ = p · (3f′ + xf″)/2 − (xf′/2) · p′

(expand the right-hand side to check). On a light ring (p = 0) this gives σ = −(xf′/2) p′. If f′ > 0, then:
- The sign of σ is opposite to that of p′. This is a short form, for the static and spherically symmetric case, of the general result of [7].
- Where two light rings merge (p = p′ = 0), σ is necessarily 0. Moreover, σ′ = −(xf′/2) p″ there. If p″ > 0 (p touches 0 and lifts off), σ crosses that point simply from positive to negative, so an end O remains after the light rings have disappeared. That the outer end of the inner band passes from P to O without a break (w_P in §3) is therefore not special to this model. It is part of the reason why the order of the types is the same as for Reissner–Nordström.

**The type can change only on three curves.** Let w > 0 and t = wγ > 0. The number and order of the positive roots of H, A, P and M can change only when a double root forms or when roots of two of the polynomials coincide (the leading coefficients are 1 and the values at x = 0 are not 0). The discriminants and resultants, obtained exactly by rational interpolation, all factor into powers of w and t, constants, and the following.
- D_H = −4w³ + 4w² − 36wt − 27t² + 32t (the two horizons merge)
- D_P = −4096w⁹ + 4608w⁸ − 46080w⁷t + 432w⁷ − 82944w⁶t² + 48384w⁶t − 32832w⁵t² + 2916w⁵t − 622080w⁴t³ + 116640w⁴t² − 559872w³t⁴ + 602640w³t³ + 277020w²t⁴ − 2099520wt⁵ − 1259712t⁶ + 2278125t⁵ (the two light rings merge)
- D_M = −3732480w⁹ + 5598720w⁸ − 40684032w⁷t − 233280w⁷ + 100683648w⁶t² + 55893888w⁶t − 261436896w⁵t² − 1492992w⁵t + 790889184w⁴t³ + 126904320w⁴t² − 1573114932w³t⁴ − 1076820480w³t³ + 2811490560w²t⁴ − 14419503360wt⁵ − 6188965056t⁶ + 18662400000t⁵ (two roots of σ merge)
- 4w³ + 27t² (positive, so never 0), and w³ − 27t² (a double root of A, on the side x < 0 and therefore irrelevant)

As γ → 0, D_P reduces to 256w² − 288w − 27 and D_M to 16w² − 24w + 1, up to powers of w and constants, which gives w_P and w_m of §3. No positive root in x tends to 0 even in the limit γ → 0 (near x → 0, H is dominated by wx + t > 0, A by −wx − 2t < 0 and P by (wx + t)² > 0, and M is negative).

**The answer for each cell of the main model.** If rational Bernstein coefficients show that none of the three curves vanishes on the closed cell, one type holds in the whole cell, and it is enough to determine it exactly at one point inside.

| | Cells |
|---|---:|
| One type is decided | 3,717 |
| A boundary curve between types passes through | 315 |
| Column w = 0 | 64 |

- The curve D_M passes through cell (1, 0), but the type there is still decided to be (I, ∞). Rational intervals show that, at every point of this cell, the outer horizon lies at x > 19/10, A > 0 for x ≥ 1, M is negative for 1 ≤ x < 28/5 and has exactly one simple positive root beyond, and P > 0 there (the double root of σ is at x < 1 and does not affect the bands).
- Types of the 3,717 decided cells: [S, ∞) 2,556; (I, ∞) 644; [S, O) and (I, ∞) 330; [S, P) and (I, ∞) 187. There was no fifth type.
- **All 3,483 cells measured by the primary bundle match this answer. All 3,666 cells measured by the checker bundle match it as well.** This includes the 148 cells of type [S, P) and (I, ∞), which in production rest on the checker bundle only.
- In each of the 315 cells crossed by a boundary curve, two or more types actually occur, so no single type can be decided (confirmed by exact computation; in cell (40, 0) alone, the curve only touches the corner w = 1, γ = 0). Both bundles had left all 315 cells undecided.
- Of the 3,717 decidable cells, 51 were measured by neither bundle. Of these, 39 lie in the narrow region of [S, P) and (I, ∞).
- The 46 cells decided in the row containing γ = 0 (j = 0) also match the sealed answer.

This answer concerns the types only; it does not cover the correctness of the width intervals. The scripts and the table are in `exact_map_7_1/`.

## Use of AI

- Audit, design, sealed answer, comparison, the analysis of §11 and drafting of this note: Claude (Anthropic)
- Primary bundle: Codex (OpenAI, ChatGPT 6.2)
- Checker bundle: Muse (Meta)
- Third bundle, ended at the trial stage: Perplexity
- Operation of the research PC (separate conversations for the two bundles): ChatGPT (OpenAI)
- Reviews of the Japanese draft: Claude Code (Anthropic; same family as the audit and drafting) and ChatGPT (OpenAI; same family as the primary bundle and the operation)
- Review of the second version in both languages and recomputation of §11: Claude Code (Anthropic)
- Review of §11 and comparison of its two language versions: Gemini (Google)
- Judgements and rulings: the author

## References

[1] A. Bonanno, M. Reuter, Renormalization group improved black hole spacetimes, Phys. Rev. D 62, 043008 (2000).
[2] D. Pugliese, H. Quevedo, R. Ruffini, Circular motion of neutral test particles in Reissner–Nordström spacetime, Phys. Rev. D 83, 024021 (2011), arXiv:1012.5411.
[3] Z. Stuchlík, J. Schee, Circular geodesic of Bardeen and Ayon-Beato-Garcia regular black-hole and no-horizon spacetimes, Int. J. Mod. Phys. D 24, 1550020 (2015), arXiv:1501.00015.
[4] J. Rayimbaev, A. Abdujabbarov, M. Jamil, B. Ahmedov, W.-B. Han, Dynamics of test particles around renormalization group improved Schwarzschild black holes, Phys. Rev. D 102, 084016 (2020), arXiv:2010.15079.
[5] R. S. S. Vieira, J. Schee, W. Kluźniak, Z. Stuchlík, M. Abramowicz, Circular geodesics of naked singularities in the Kehagias–Sfetsos metric of Hořava's gravity, Phys. Rev. D 90, 024035 (2014), arXiv:1311.5820.
[6] T. Berry, A. Simpson, M. Visser, Photon spheres, ISCOs, and OSCOs: astrophysical observables for regular black holes with asymptotically Minkowski cores, Universe 7, 2 (2021), arXiv:2008.13308.
[7] J. F. M. Delgado, C. A. R. Herdeiro, E. Radu, Equatorial timelike circular orbits around generic ultracompact objects, arXiv:2107.03404.
[8] H.-Y. Lin, X.-M. Deng, Bound orbits and epicyclic motions around renormalization group improved Schwarzschild black holes, Universe 8, 278 (2022).
