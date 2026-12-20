# GeoEnclosure Experimental Mathematics 6-5: Horizons, Equatorial Light Rings and ISCO-Type Points of a Rotating Quantum-Corrected Model, Counted by Five Numbers in Each Cell of the Parameter Plane
## Two independent implementations examined 4,096 closed cells per model, and in every cell both counted, they gave the same tuple. In the check model, neither counted a tuple different from the sealed answer in the cells the sealed answer decided

2026-12-20 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-1 doi:10.5281/zenodo.25415507
- Experimental Mathematics 6-2 doi:10.5281/zenodo.25416800
- Experimental Mathematics 6-3 doi:10.5281/zenodo.25429411
- Experimental Mathematics 6-4 doi:10.5281/zenodo.25435590

## Summary

GeoEnclosure is a way of working assembled from existing theory. The steps are:
1. **Decide what to measure.**
2. **Enclose the values with interval arithmetic.**
3. **Read the signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the fifth in series 6 (candidate theories of quantum gravity). As in 6-4, it rotates the model of 6-1. This time it counts the structure of circular orbits in the equatorial plane by five numbers in each cell of a parameter plane. No number is claimed as proven. The evidence grade is DIAGNOSTIC_ONLY.

**Question.** In the equatorial plane of a Kerr black hole (0 < a < 1) there are two horizons, one light ring (circular photon orbit) for each sense of rotation, and one ISCO (innermost stable circular orbit) for each sense. When the quantum-corrected model of 6-1 [6] is made to rotate and the strength w of the quantum correction and the spin a are varied, where and how do these numbers change?

**Model.** As in 6-4. Replace the Kerr mass M by the mass function m(r) of 6-1 (the Gürses–Gürsey form [3], a form often used for rotating regular black holes [4, 5]). M = 1, and r is the Boyer–Lindquist radius.

  m(r) = r³ / S(r),　S(r) = r³ + w(r + γ),　Δ(r) = r² + a² − 2 m(r) r

γ is fixed at 9/2 (the Bonanno–Reuter value [6]). The plane (w, a) ∈ [0, 8/5] × [0, 5/4] is divided into 64 × 64 closed cells. Cell (i, j) is w ∈ [i/40, (i + 1)/40], a ∈ [5j/256, 5(j + 1)/256]. Along the edge w = 0 the model is Kerr, and along the edge a = 0 it is the unrotated model of 6-1. The range of a goes beyond the Kerr limit a = 1, into the region without a horizon. This way of rotating the model is one modelling choice; it is not a rotating spacetime derived from asymptotic safety, and we do not ask which field equations it solves. A metric of the same form was built by Torres [7].

**Five numbers.** For each cell we count (h, p₊, p₋, i₊, i₋). D is the region outside the outer horizon (r > r_h) if there is a horizon, and all of r > 0 otherwise.
- **h:** the number of horizons (positive roots of Δ = 0).
- **p₊, p₋:** the number of light rings in D with Δ > 0, counted separately for each branch of the light-ring equation (F₊ and F₋ of §2). The sign of the branch corresponds to the sign of the conserved angular momentum of the future-directed photon. In the ergoregion of a spacetime without a horizon, a light ring of the minus branch can still have a positive coordinate angular velocity. At a = 0 the two branches coincide, and the same radius is counted once in each branch.
- **i₊, i₋:** the number of simple roots of the energy slope dE/dr = 0 in D along the prograde (Ω₊ = k/(r + ak)) and retrograde (Ω₋ = −k/(r − ak)) families of timelike circular orbits (k² > 0, u > 0, §2). Here we call them ISCO-type points. We do not read from this number how the stable range splits or which orbit is the innermost stable one.

A cell is **counted** only if a single tuple is shown to hold for every (w, a) in the closed cell and every counted root is shown to be simple there. Otherwise it is undecided.

**Check model.** The model with γ replaced by 0 in m(r) is examined on the same 4,096 cells. The candidate curves on which the tuple can change can be found as algebraic curves in (w, a²) from discriminants and resultants of the horizon, light-ring and ISCO polynomials. The audit used them to make cell-by-cell answers (§2) and sealed them with SHA-256 before receiving either result.

**Two bundles.** A bundle is an independently built implementation together with its record (code, a registration fixed before computing, ledgers and cell tables). Both bundles received the same design and re-derived the formulas from m(r) themselves. The audit made the cell-by-cell answers for the check model, sealed them, and gave them to neither bundle.
- **Primary bundle (main implementation):** used only the public API of GeoEnclosure component 0.5.0 (not published on Zenodo; a candidate for GeoEnclosure 1.1). The ledger is in format 0.4: root windows (radius intervals that enclose exactly one root) are kept as "witnesses" on each leaf (the last sub-cell of the splitting), and sign "rules" for each tuple are written in the header. The backend is Arb (128 bits).
- **Checking bundle (independent implementation):** written without seeing the component, the primary bundle or its documents. It uses its own binary64 interval arithmetic and affine arithmetic, rounded outward at every operation. Standard library only.

**Reference values.** The design fixed values that counted cells should satisfy (not stopping conditions). For w = 0 (Kerr) with 0 < a < 1 the tuple is (2, 1, 1, 1, 1). At a = 0 the two branches coincide, so p₊ = p₋ and i₊ = i₋. No counted cell disagreed with these.

**Results** (research PC, one run each, 20 in parallel):

| | Main (γ = 9/2) | Check (γ = 0) |
|---|---:|---:|
| Cells | 4,096 | 4,096 |
| Counted by both | 2,536 | 867 |
| **Disagreements (five numbers)** | **0** | **0** |
| Primary bundle: counted / undecided | 2,539 / 1,557 | 871 / 3,225 |
| Checking bundle: counted / undecided | 3,484 / 612 | 3,436 / 660 |
| Sealed answer: counted / undecided | — (no answer) | 3,773 / 323 |
| Cells counted with a tuple different from the sealed answer where it decided | — | 0 for both |
| Cells counted where the answer showed that the tuple changes | — | 0 for both |
| Tuples different from the audit's floating-point preview (cell centres) | 0 (in the 3,487 cells counted by at least one) | — |

**Check model.** The cells that could be compared with a decided cell of the sealed answer (COUNTED) were 848 for the primary bundle and 3,365 for the checking bundle; in each of them, the bundle's tuple was the same as the sealed answer's. The 323 cells the sealed answer left undecided have three reasons.
- **KEY_TUPLES (241):** cells where two points with different tuples were shown. Neither bundle counted any of them.
- **KEY_SPECIAL (60):** the tuple agrees on all four edges of the cell, but the cell contains a special point such as an intersection of candidate curves. The tuples at 5 × 5 interior points were recorded. The primary bundle counted 23 and the checking bundle 50 of these cells; in each, the tuple was the one given by all 25 interior samples.
- **KEY_DEGENERATE (22):** cells where the 80-digit evaluation detected, within its tolerance, coinciding roots, a root approaching the edge of the domain, branches that could not be told apart, and the like. There is no decided answer to compare with here. The checking bundle counted 21 of these cells, all as (0, 0, 2, 0, 1). These 21 cells form a slanted band at w ≈ 0.10–0.23, a ≈ 0.92–1.25. Candidate curve 6 (a factor of the resultant of the degree-12 ISCO polynomial and the factor I₅ obtained from r − ak = 0, where the denominator of Ω₋ vanishes) passes through all 21 cells, and curve 8 (the resultant of the degree-12 ISCO polynomial and the factor from the timelike boundary u = 0) also passes through one of them, (5, 47). Curve 6 is a candidate of the retrograde branch (review 1 confirmed this by factoring the resultant), and at r = ak a retrograde circular orbit is not timelike (lemma of §2), so it cannot be a counted root. Curve 8 also gives no common zero of the numerator of dE/dr and u on the same branch in this cell (review 1's computation). The undecided status of this band can be read as coming from a decision that collects candidates broadly. The audit's separate floating-point count (9 × 9 points per cell) and review 1's floating-point root finding (9 × 9 points per cell) also gave (0, 0, 2, 0, 1) in all 21 cells. This is not a proof over the whole cell. The remaining cell, (40, 0), is undecided in both bundles.

**The main model has no sealed answer.** The evidence for the main model is the agreement of two bundles built separately from a common design (2,536 cells counted by both), and agreement with the audit's floating-point preview (cell centres, sealed before the results). In all 3,487 cells counted by at least one bundle, the tuple matched the preview. The preview is not a proof.

**What came into view (by-products of exploration).**
1. **In the counted cells, those with horizons are confined to the lower left.** At γ = 9/2, every cell counted as having horizons (tuple (2, 1, 1, 1, 1), 189 cells) lay within w ≤ 1/5, a ≤ 215/256 ≈ 0.84. Of the 3,487 cells counted by at least one bundle, 3,298 (94.6 %) had no horizon. In the check model (γ = 0), cells with horizons were counted up to w ≤ 39/40 near a = 0 (1,094 cells). No upper bound on the extent of horizons, including the undecided cells, is shown (figure 1a).
2. **In the counted cells without a horizon, light rings come as 0 or 2 per branch.** In every counted cell, p₊ and p₋ were 0 or 2 in cells without a horizon, and p₊ = p₋ = 1 in cells with horizons. Whether the number is even or odd is fixed by the signs of F_σ at the two ends of the counting range (when all roots are simple), so what the data newly show is that "no branch exceeded 2". For the same reason, the number of horizons h is even when the roots are simple, and the absence of cells with h = 1 follows from the way of counting. These counts are consistent with the result that light rings come in pairs for smooth horizonless ultracompact objects [8] and the result that a stationary black hole has at least one standard light ring for each sense of rotation [9]. However, this note does not check the assumptions of either result or the stability of the light rings, and neither result determines these equatorial counts. The check model (γ = 0) has a curvature divergence at r = 0 (m ≈ r²/w), so it does not satisfy the smoothness assumption of [8].
3. **A pair of light rings left only on the minus branch.** One of the most common tuples in cells without a horizon is (0, 0, 2, 0, 1): there is no light ring on the plus branch and two on the minus branch, and there is no ISCO-type point on the prograde family and one on the retrograde family (743 cells in the main model, 2,218 in the check model). Light rings of the minus branch have negative conserved angular momentum, but the inner ring inside the ergoregion can have a positive coordinate angular velocity (at the centre of cell (4, 51), +0.112 for the inner ring and −0.144 for the outer ring). In the main model, this band lies at a ≳ 0.2 and w ≈ 0.05–0.8; to its right comes (0, 0, 0, 0, 2) (two ISCO-type points on the retrograde family, 1,063 cells), and further to the lower right (0, 0, 0, 0, 0) (no light ring and no ISCO-type point, 1,462 cells).
4. **Only seven tuples.** The tuples that appeared in counted cells were the same seven in both the main and the check model: (2,1,1,1,1), (0,2,2,1,1), (0,0,2,2,1), (0,0,2,0,1), (0,0,0,2,2), (0,0,0,0,2), (0,0,0,0,0).

**What this says about the method.**
- **Range counted:** in the main model, the primary bundle counted 62.0 % of the plane (2,539 cells) and the checking bundle 85.1 % (3,484 cells). In the check model, 21.3 % (871) and 83.9 % (3,436).
- **A tuple the primary bundle could not count:** in the check model, the primary bundle did not count a single (0, 0, 2, 0, 1) cell (the checking bundle counted 2,218). In the main model it counted 15 (the checking bundle 742). One constraint identified by the implementation audit is the observable for the lower end of the window of the inner minus-branch light ring: the component's `clip` passes on the status of one side (an undetermined sign) unchanged, so the intersection with the rationalized form could not be written conditionally (§8, item 6). No breakdown by place of failure was taken.
- **Ledger format 0.4 used in production for the first time:** the primary bundle's ledgers have 16,211 leaves (4,908 claimed) for the main model and 27,331 leaves (2,022 claimed) for the check model. Every claimed leaf was replayed on the research PC and checked against the rules, giving `unruled = 0`. However, the rules check local facts of each window (sign change at the ends, sign of the derivative, domain conditions, order of windows); "there is no root outside the windows" is not left in the ledger. Also, of the 4,908 leaves in the main model, 1,818 (about 37.0 %) pass by the rule attached to the tuple (0, 0, 0, 0, 0). This rule imposes no condition on counted roots and only requires w + 1 > 0, which is true everywhere (§7).
- **An undecided band in the checking bundle:** the checking bundle left all of the three columns near w ≈ 1 in the check model (i = 39–41, 192 cells) undecided (SIGN). The sealed answer counts 169 of these cells (the other 23 are KEY_TUPLES 18, KEY_SPECIAL 4, KEY_DEGENERATE 1). The reason was not investigated (review 2's hypothesis: at w = 1 a root of E = 0 lies exactly at the end r = 1 where k² = 0).

![Figure 1](figure_6_5/figure_6_5_en.png)

**Figure 1.** The five numbers (h, p₊, p₋, i₊, i₋) of the rotated model of 6-1. Each small square is one closed cell.
- **(a) Main model (γ = 9/2):** the tuple counted by at least one bundle (where both counted, it is the same).
- **(b) Main model:** which bundle counted.
- **(c) Check model (γ = 0):** the sealed answer, the primary bundle and the checking bundle side by side. Colours as in (a). For the sealed answer, only cells to which it assigns one tuple for the whole cell (COUNTED) are filled.
- **White:** undecided cells, not physical boundaries themselves. They may contain a boundary, or may only be undecided at the limits of the method.
- **Disagreements:** there is no cell that both counted with different tuples. Compared with the cells the sealed answer decided, there is no different tuple either.

## 1　Where this note stands

**The Kerr equatorial plane.** The circular orbits in the equatorial plane of a Kerr black hole were given by Bardeen–Press–Teukolsky [2] (for photon orbits see also [1]). The light rings are roots of r(r − 3)² = 4a², the ISCOs are roots of r² − 6r ± 8a√r − 3a² = 0, and the values differ between prograde and retrograde.

**Rotating regular black holes.** Spacetimes made by putting the mass function of a spherically symmetric regular black hole into the Kerr form are widely used, as the Gürses–Gürsey form or the Newman–Janis procedure [3, 4]. The metric obtained by rotating the Bonanno–Reuter model [6] of 6-1 was built by Torres [7], and 6-4 counted the shadow of its extremal case.

**The focus of this note:**
- **What is not new:** the Kerr formulas for light rings and ISCOs. General results on the number of light rings: that light rings come in pairs for smooth horizonless ultracompact objects (Cunha–Berti–Herdeiro [8]), and that a stationary, axisymmetric, asymptotically flat black hole with a non-extremal horizon has at least one standard light ring outside the horizon for each sense of rotation (Cunha–Herdeiro [9]). Both assume smoothness and other conditions.
- **Earlier work on rotating metrics with the same mass function:** for rotating metrics with the same form of running coupling, null geodesics and shadows (Kumar–Singh–Ghosh [13]), equatorial circular orbits and ISCOs including particle spin (Ladino–Larrañaga [14]), and bound orbits and prograde and retrograde ISCOs (Li–Kuang [15]) have already been studied. For a metric of another form (the renormalization-group improved Kerr metric in the limit toward infinity), Sánchez studied accretion-disk properties and the ISCO [10], and Enríquez–Sánchez the escape of light from the ISCO [11], both only in the non-extremal case with two horizons. For spherically symmetric regular spacetimes, it has been reported that a new inner stable circular orbit appears when the horizon disappears (Boos–Wunsch [12]; rotation not treated). It has also been studied that when a regular spacetime loses its horizon the photon spheres become two or zero and a set of inner photon rings appears in the image (Eichhorn–Held–Johannsen [16]; images of regular spacetimes that lose their horizon by over-spinning, Eichhorn–Gold–Held [17]).
- **Classifications of circular orbits across spacetimes with and without horizons:** the equatorial circular orbits of Kerr have been classified, down to the structure of the stable ranges, for both black holes and naked singularities (a > 1) (Pugliese–Quevedo–Ruffini [18]). For spherically symmetric regular spacetimes (Bardeen, Ayon-Beato–García) there is a study that classifies the cases with and without a horizon by the presence of circular photon orbits and marginally stable orbits (Stuchlík–Schee [19]). For rotating regular spacetimes, the boundary between black holes and spacetimes without a horizon has been found (Toshmatov–Stuchlík–Ahmedov [20]), and it has been shown that circular photon orbits remain and a closed photon ring can form in rotating regular spacetimes without a horizon (Kumar–Ghosh [21]). In the general theory of light rings there are results such as: a non-extremal black hole has at least two light rings in opposite directions, the outermost of which is radially unstable (Guo–Gao [22]); and a horizonless object whose outer light ring has the same properties as that of Kerr has at least one stable inner light ring for each sense of rotation (Di Filippo [23]).
- **What this note did:** for the rotated model of 6-1, it decided the numbers of horizons, light rings and ISCO-type points simultaneously with interval arithmetic over whole closed cells of the plane (w, a), including regions with and without horizons, and recorded the range where two independently built implementations agree and the range left undecided.
- **What kind of experiment:** as in 6-1 to 6-4, the focus is not a physical discovery. It is an experiment on a method for making maps of conditions. This time the aims were to count roots of expressions containing square roots over whole cells, and to try ledger format 0.4 (witnesses and rules) of component 0.5.0 at production size.
- **Scope of the search:** the search for earlier work is not exhaustive (the audit searched on 2026-12-20, and review 1 added to it). Within that range, no work reporting a closed-cell map of these five numbers was found. We do not claim to be first.

## 2　What is measured

**Formulas.** The audit derived them from m(r) in the design, and both makers re-derived them (with no disagreement). S(r) is positive for r > 0. The equatorial (θ = π/2) metric is g_tt = −(1 − 2m/r), g_tφ = −2ma/r, g_φφ = r² + a² + 2ma²/r, g_rr = r²/Δ.
- **Horizons:** Δ = 0 ⇔ H(r) := ΔS = r⁵ − 2r⁴ + (a² + w)r³ + γw r² + a²w r + a²γw = 0 (S > 0). For r > 2, Δ ≥ r² − 2r > 0 (0 ≤ m ≤ 1), so horizons lie at r ≤ 2.
- **Light rings:** with G(r) := rΔ′ − 4Δ, a light ring is F_σ(r) := G − 4σa√Δ = 0 (Δ > 0, σ = ±1 the branch of the light-ring equation). One can write F_σ = 2[r²k² − (√Δ + σa)²] (k² is the circular-orbit quantity below). For future-directed photons the sign of the branch equals the sign of the conserved angular momentum L. The coordinate angular velocity of a light ring is Ω^ph_σ = (a + σ√Δ)/(r² + a² + σa√Δ), which can be positive even on the minus branch in the ergoregion (√Δ < a). For Kerr this becomes r(r − 3)² = 4a². Squaring and clearing denominators gives G² − 16a²Δ = 4r⁴P₁₂(r)/S⁴ (P₁₂ a polynomial of degree 12 in r). At a = 0 the squared equation becomes G², so each simple root of G becomes a double root; squaring also loses the distinction between branches. Both bundles therefore counted with F_σ before squaring. No timelike condition is imposed on light rings.
- **Circular orbits:** k² := (m − r m′)/r = r²A_k(r)/S², A_k = r³ − wr − 2γw. For the two families of circular orbits counted here we require k² > 0 (the timelike condition is given below). The angular velocities are Ω₊ = k/(r + ak) and Ω₋ = −k/(r − ak) (for Kerr, Ω₊ = 1/(r^{3/2} + a)). Both makers and the audit confirmed that these satisfy the circular-orbit condition g_tt′ + 2g_tφ′Ω + g_φφ′Ω² = 0.
- **Timelike condition and energy:** where u_s := −(g_tt + 2g_tφΩ_s + g_φφΩ_s²) > 0, E_s = −(g_tt + g_tφΩ_s)/√u_s (s = +1 is the prograde and −1 the retrograde family of timelike circular orbits). An ISCO-type point is a simple root of dE_s/dr = 0 (in D, k² > 0, u_s > 0). The end k² = 0 (where a circular orbit with Ω = 0 can remain) is excluded from counting by definition. For Kerr this becomes the Bardeen–Press–Teukolsky equation r² − 6r ± 8a√r − 3a² = 0 [2].
- **Lemma (retrograde denominator):** writing the numerator of u_s as D_{u,s} = U₀(r) + 2saS√A_k (U₀ = S² − r³(3r² + w)), we have U₀ − 2S² = −S² − r³(3r² + w) < 0. Hence if a retrograde circular orbit is timelike (D_{u,−} > 0), then 2aS√A_k < U₀ < 2S² gives S − a√A_k > 0, that is, r − ak > 0. This conclusion is limited to retrograde timelike circular orbits. A light ring can lie on r = ak (example: γ = 0, w = 3402/28561, a = 189/169, r = 63/169, where k = 1/3, r = ak, F₋ = 0 and F₋′ ≠ 0; this is a simple root of a counted light ring).
- **Equations for ISCO-type points:** the primary bundle split the numerator of dE_s/dr into even and odd parts in √A_k, and since the even part factors as 8arA_k², counted Ĝ_s(r) = I_o(r) + 8sarA_k√A_k = 0 without squaring (I_o a polynomial of degree 7 in r; E_s′ = Ĝ_s/(2D_{u,s}^{3/2})). The checking bundle derived d(E_s²)/dr = I_s/(k r³(Y + 2sak)²), I_s = Bk + sA (Y = r − 3m + rm′), factored I_s = kJ_s from A = −ak²T, and counted the roots of J_s = B − sakT in windows. Since (E²)′ = 2EE′, the roots of J_s also include points with E_s = 0. The checking bundle requires E_s ≠ 0 in a window, tries to exclude boxes that may contain E_s = 0 with an enclosure of dE_s/dr itself, and leaves them undecided if it cannot (the audit confirmed this by reading the code). E_s = 0 and dE_s/dr = 0 can occur together: on the prograde family at w = 0, a = √(32/27), r = 2/3 we have u = 1/18, E = E′ = 0 and E″ ≠ 0, so E′ has a simple root there that meets the counting definition. The checking bundle requires E_s ≠ 0 in a window, so it cannot accept a window containing this point. Cell (0, 55), which contains this example, was undecided in both models and both bundles. Both equations were checked against Kerr and a = 0 (the formulas of 6-1). The audit confirmed the checking bundle's identities for P₁₂ and I_s with sympy.
- **Range of roots:** horizons lie at r ≤ 2. Light rings do not lie at r ≥ 8 (from G ≤ −2r² + 6r − 4a² and √Δ ≤ r + 0.1). For ISCO-type points, the checking bundle showed there are none at r ≥ 32, from the positivity of the coefficients of the polynomial J_s on the box of the cell (the audit confirmed it in the same form). The primary bundle showed upper bounds with `poly.tail` for each polynomial. Near r → 0, the primary bundle used `poly.near_zero` and the checking bundle an evaluation in factored form for r < 1/64.
- **Non-degeneracy conditions (conditions for counting a cell):** for every (w, a) in the cell, all counted roots are simple and do not lie on the boundaries of the other conditions: for light rings, the edge of D (r_h) and Δ = 0; for ISCO-type points, r_h, k² = 0 and u_s = 0 (the retrograde r = ak lies outside u_− > 0 by the lemma above). A cell for which this cannot be shown is undecided.

**Caveats (design §2).**
- What is counted is equatorial circular geodesic orbits. Orbits off the equatorial plane, particle spin and luminous matter are not counted.
- i₊ and i₋ are the numbers of simple roots of dE_s/dr = 0 in the respective admissible domains. Radial and vertical stability, how the stable range splits, and which orbit is "the innermost stable orbit" are not claimed from this number.
- The rotated metric was given as a metric and counted, regardless of which field equations, if any, it solves (see the caveat under "Model" in the Summary).
- In spacetimes without a horizon, the treatment near r → 0 depends on the model. Taking D as all of r > 0 is a choice of the design. The cells of the check model (γ = 0) without a horizon are naked-singularity spacetimes whose curvature diverges at r = 0. In the main model (γ = 9/2), m ∝ r³ gives a centre of regular form, but the regularity of the rotated spacetime is not examined in this note.

**How the sealed answer was made.** The audit's script (research PC, sympy and mpmath, 80 digits) made the cell-by-cell answers as follows.
1. **Candidate curves:** from the discriminants of H, the degree-9 light-ring polynomial L₉ (the form of P₁₂ at γ = 0) and the degree-12 ISCO polynomial I₁₂, their resultants with H, the resultants of I₁₂ with the extra factors (r² − w, and B₈, U₉ and I₅ = r(r² + w)² − a²(r² − w), which come from squaring and from denominators), and the irreducible factors of the constant terms, nine curves in (w, b = a²) were made. Every point where the tuple changes, and every point where a counted root becomes multiple or lies on the edge of the domain, lies on these curves.
2. **Grid lines:** on 65 vertical and 65 horizontal lines, the intersections with the curves were separated exactly by rational intervals, and the tuple was evaluated with 80-digit arithmetic at the intersections, the grid points, and rational points in the open intervals between them.
3. **Special points:** cells containing singular points or points of vertical tangency of each curve, or intersections of curves, were marked "special".
4. **Decision:** cells whose tuple agrees on all four edges and that contain no special point were counted (with a check that the tuple at the cell centre also agrees). Other cells were left undecided with a reason. KEY_TUPLES are cells where two points of the cell were shown to have different tuples; KEY_SPECIAL are cells whose four edges agree but that contain a special point; KEY_DEGENERATE are cells where the 80-digit evaluation detected, within its tolerance, coinciding roots, a root approaching the edge of the domain, branches that could not be told apart, and the like. The separation of intersections by rational intervals is exact, but the evaluation of tuples relies on 80 digits and a tolerance.
5. **Check after making:** a separate floating-point count (counting on an r grid from the metric, without the polynomials) was compared at 33,957 points in counted cells and 540 points in KEY_SPECIAL cells, with 0 disagreements.

## 3　The two bundles

**Primary bundle (main bundle; component 0.5.0, public API only, Arb 128 bits).**
- **Root windows:** the roots of H, of F̂_σ = Q_ph + 2σaS√(SH) (F_σ multiplied by −S²/2) and of Ĝ_s were separated with `roots1d.isolate` and tightened with `roots1d.shrink` and `roots1d.clear_end`. r → 0 and r → ∞ were excluded with `poly.near_zero` and `poly.tail`.
- **Cancellation:** the minus-branch F̂₋ was enclosed by the intersection (`enclose.clip`) of the direct form and the form rationalized with F̂₊F̂₋ = r⁴P₁₂. The retrograde timelike condition D_{u,−} was also intersected with its rationalization by D_{u,+}D_{u,−} = P₁₂.
- **Ledger (format 0.4):** 9 witnesses (root windows of the outer horizon, 4 light rings and 4 ISCO-type points), 52 observables and 432 rules. For each tuple the rules require opposite signs at the two ends of each window, the sign of the derivative on the window, the domain conditions (H > 0, A_k > 0, D_{u,s} > 0, S + sa√A_k > 0), and the order of windows (outside the horizon window, the order of two windows).
- **Splitting of cells:** undecided cells are split up to 3 levels in the order w, a, w (w first for cells touching w = 0). A cell is counted only if all its leaves have the same tuple. A leaf where any number was found to be 3 or more is left undecided without splitting (TOO_MANY). In production, TOO_MANY was 0.

**Checking bundle (own interval arithmetic, standard library only).**
- **Interval arithmetic:** binary64 intervals, rounded outward with nextafter at every operation. On a box in r it encloses with automatic differentiation with interval coefficients, and additionally with affine arithmetic with three noise symbols for r, w and a, and takes the intersection with the interval enclosure.
- **Counting:** floating-point candidate roots are made at the cell centre (not used for decisions). For each candidate a window is taken, and it is shown that the signs at the two ends of the window are determined and opposite over the whole cell, that the sign of the derivative on the window is determined, and that the admissibility conditions (Δ > 0 for light rings; k² > 0, u_s > 0, E_s ≠ 0 for ISCO-type points, and r − ak ≠ 0 for retrograde) hold on window × cell. Outside the windows, boxes in r are bisected and excluded by showing that the enclosure of the function does not contain 0 or that the box is not admissible. Exclusion for ISCO-type points is read from the enclosure of dE_s/dr (or the sign of I_s paired with the sign of E_s), so if there is a genuine root near a point with E_s = 0, the exclusion fails and the cell becomes undecided. Candidates are not used for completeness (the exclusion carries completeness).
- **Splitting of cells:** undecided cells are bisected alternately in w and a, normally up to 3 levels (up to 6 levels in w for cells touching w = 0, and up to 6 levels in a for cells touching a = 0), with at most 96 splits per cell. If different tuples appear the cell is undecided as MIXED, and at the limit as LIMIT.

## 4　The course up to the production run

**Preparation:** the design was approved on 2026-12-20 and given to the two makers. The sealed answer, the audit's floating-point preview and the comparison script were sealed and committed before either result.

**Sealed answer:** version 2 was used. Version 1 also left cells undecided for coinciding roots outside the counting range (inside the horizon, or where k² < 0), so it had too many undecided cells. Before receiving results, it was fixed to exclude candidates inside the horizon or with k² < 0, and the like, from the coincidence test, and remade (the output of version 1 is not used).

**Primary bundle:** accepted at version 2.1.
- **Version 1:** the audit pointed out that the rules support only local facts, that a rule imposing no condition on counted roots (a rule requiring only w + 1 > 0, true everywhere) is counted in `ruled`, and that the splitting of cells was shallow (1 level).
- **Version 2:** rules for the order of windows and for the circular-orbit denominator, a separate tally of those rules, and the TOO_MANY reason were added. However, to fit the time limits of the maker's working environment, the splitting had been lowered to 2 levels (the ruling was 3).
- **Version 2.1:** only the default splitting was returned to 3 levels (the files of the computational core are byte-identical to version 2). The small trial was run on the research PC: 13 of 24 cells were counted for the main model and 9 of 24 for the check model (the trial cells were chosen near edges and boundaries).

**Checking bundle:** accepted at version 2.
- **Version 1:** the first small trial gave 0/24 for the main model, and the maker changed the form of the enclosures without seeing any answer (adding affine arithmetic, the factorization I_s = kJ_s, rationalization of F₋, the handling of candidates, and the exclusion for r < 1/64). This is disclosed in the design document. The later trial gave 16/24 for the main model and 19/24 for the check model. Reading the code, the audit found one soundness hole (§8, item 3).
- **Version 2:** the hole and three small points were fixed. The small trial was byte-identical to version 1. 562 tests passed.

**Production run:** from 15:42 JST on 2026-12-20 on the research PC, isolated with bwrap (no network, 20 in parallel).
- **Primary bundle:** after the trial passed the gates (selftest, exit codes, depth, unruled = 0), 310 seconds for the main model and 611 seconds for the check model.
- **Checking bundle:** before running, it was confirmed that the small-trial tables were byte-identical. 465 seconds for the main model and 854 seconds for the check model.

All exit codes were 0. The tables were opened after their hashes were recorded. The check-model results were compared with the sealed answer, and the main-model results with the sealed floating-point preview.

## 5　Results

**Main model (γ = 9/2):**

| Tuple (h, p₊, p₋, i₊, i₋) | Primary | Checking | At least one |
|---|---:|---:|---:|
| (2,1,1,1,1) two horizons | 135 | 189 | 189 |
| (0,2,2,1,1) | 3 | 2 | 4 |
| (0,0,2,2,1) | 0 | 14 | 14 |
| (0,0,2,0,1) | 15 | 742 | 743 |
| (0,0,0,2,2) | 4 | 12 | 12 |
| (0,0,0,0,2) | 924 | 1,063 | 1,063 |
| (0,0,0,0,0) | 1,458 | 1,462 | 1,462 |
| Undecided | 1,557 | 612 | 609 (undecided in both) |

**Breakdown of cells:** in each of the 2,536 cells counted by both, the two bundles gave the same tuple. The primary bundle alone counted 3 cells ((9, 0), (9, 1), (9, 20)), the checking bundle alone 948, and 609 were undecided in both.

**Check model (γ = 0):**

| Tuple | Sealed answer | Primary | Checking | At least one |
|---|---:|---:|---:|---:|
| (2,1,1,1,1) | 1,104 | 816 | 1,090 | 1,094 |
| (0,2,2,1,1) | 31 | 7 | 15 | 15 |
| (0,0,2,2,1) | 48 | 0 | 21 | 21 |
| (0,0,2,0,1) | 2,494 | 0 | 2,218 | 2,218 |
| (0,0,0,2,2) | 12 | 1 | 11 | 11 |
| (0,0,0,0,2) | 77 | 40 | 74 | 74 |
| (0,0,0,0,0) | 7 | 7 | 7 | 7 |
| Undecided | 323 | 3,225 | 660 | 656 (undecided in both) |

**Comparison by class of the sealed answer:**

| Class in the sealed answer | Cells | Counted by primary | Counted by checking | Meaning of the comparison |
|---|---:|---:|---:|---|
| COUNTED | 3,773 | 848 | 3,365 | all agree with the decided tuple |
| KEY_TUPLES | 241 | 0 | 0 | cells where two points with different tuples were found |
| KEY_SPECIAL | 60 | 23 | 50 | agree with the recorded tuples of the 5 × 5 sample |
| KEY_DEGENERATE | 22 | 0 | 21 | no decided answer to compare with |
| Total | 4,096 | 871 | 3,436 | |

(The sealed-answer column counts only COUNTED cells. The tuples of the 5 × 5 interior points of the 60 KEY_SPECIAL cells are not included.)

**Reference values:**
- **The column touching w = 0 (i = 0):** the checking bundle counted 21 cells in the main model and 36 in the check model, all with 0 < a < 1 and (2, 1, 1, 1, 1). The primary bundle counted 0 cells in the main model and 9 in the check model, with the same tuple. For a > 1, m ≤ 1 gives Δ ≥ (r − 1)² + a² − 1 > 0, so there is no horizon for any w. Even so, the tuple changes within a closed cell. At w = 0 (the Kerr naked singularity) it is (0, 0, 1, 1, 1), where F₋ has a single root, at r > 4. For sufficiently small positive w, k² < 0 near r → 0 gives F₋ < 0, which together with F₋(1) > 0 gives F₋ at least two roots. i₊ also changes with w (audit's floating-point reference: for a = 1.02–1.2, (0, 0, 2, 2, 1) at w = 10⁻⁶–10⁻³, and (0, 0, 2, 0, 1) at w = 0.01 with γ = 9/2). So it is correct for these cells to be undecided (neither bundle counted them). The cells of j = 51 straddle a = 1.
- **The row touching a = 0 (j = 0):** in every counted cell, p₊ = p₋ and i₊ = i₋. In the main model, increasing w gave the sequence (2,1,1,1,1) → (0,2,2,1,1) → (0,0,0,2,2) → (0,0,0,0,0).

**Reasons for undecided cells:**
- Primary bundle (per cell, the first reason it stopped): main model SIGN 1,237, INNER_LIMIT 286, DEPTH 34; check model SIGN 2,828, INNER_LIMIT 287, DEPTH 110. TOO_MANY was 0 in both.
- Checking bundle: main model SIGN 585, LIMIT 17, DOMAIN 10; check model SIGN 636, DOMAIN 15, LIMIT 9.

## 6　What was checked

- **Agreement:** in cells counted by both, there is no disagreement in the five numbers (2,536 in the main model, 867 in the check model).
- **Sealed answer:**
  - **Check of the seal:** before opening, the files were confirmed to match the sealed hashes (answer af86cf4b…, curves 0786ebb0…, log 2b415077…, output of the floating-point check cd0dd047…, preview 90c86bf6…, script 165bf868…, floating-point script 9ea8e93c…). The comparison script (2d84265d…) was used as committed before the results were received.
  - **Check after making:** a separate floating-point count was compared at 34,497 points, with 0 disagreements (§2).
- **Hashes:** the SHA-256 of the four tables received, the two ledgers of the primary bundle and the four logs matched the research PC's report.
- **Ledger replay:** after production, on the research PC, every claimed leaf of the primary bundle's two ledgers (4,908 for the main model, 2,022 for the check model) was passed to `check.verify`, the observables were recomputed with the component's interval arithmetic and checked against the rules (the audit's script `verify_all_6_5.py`). Both gave `PASS unruled=0`. This checks that the ledger is consistent with itself and its rules; it is not an independent proof.
- **Reproduction:** the small trials of both bundles were re-run on the research PC and passed the gates (for the checking bundle, byte-identical to the maker's environment).
- **The audit's reading:** the audit read the code of both bundles and confirmed, with its own sympy scripts, the checking bundle's formulas for P₁₂ and the ISCO, the argument for r ≥ 32, and the small-r table at γ = 0. The bundles' code was not run in the audit's environment.

## 7　What this shows and what it does not

**What it shows:**
- Two bundles with different methods agreed in every cell both counted.
- In the check model, in the cells the sealed answer decided, neither bundle counted a tuple different from the sealed answer.
- For the main model, seven distinct tuples appear in the counted cells, and where each lies in the (w, a) plane.

**What it does not show:**
- **Location and formula of boundaries:** the location of the boundaries in the main model (the curves in (w, a) where the tuple changes) is not determined, and no formula is given.
- **Exhaustiveness of tuples:** the seven kinds need not be all. Undecided cells may contain other tuples.
- **The answer for the main model:** the main model has no sealed answer, and agreement between the two bundles and with the preview is not a proof of correctness. The check model (γ = 0) does not test the terms containing γ.
- **The common design:** agreement of the two bundles and the check model test whether the implementations counted the design's formulas correctly. Errors in the design's formulas themselves (the light-ring and circular-orbit conditions) would not be found by agreement or by the check model. The formulas were checked against Kerr and a = 0, by both makers' re-derivations, and by the audit's sympy.
- **What the ledger shows:** the rules of format 0.4 check local facts of each window (signs at the ends, sign of the derivative, domain conditions, order of windows). That there is no root outside the windows, and the exclusions at r → 0 and r → ∞, are inside the classifier and are not left in the ledger. So `unruled = 0` does not mean that the ledger shows "the numbers are exactly these values". Of the 4,908 claimed leaves of the main model, 1,818 pass by the rule attached to the tuple (0, 0, 0, 0, 0). This rule imposes no condition on counted roots and only requires w + 1 > 0, which is true everywhere. For the other 3,090 leaves too, what was checked is the replay of local conditions, not a guarantee of the number of roots including the exclusions outside the windows.
- **Limits of independence:** the parts added in component 0.5.0 were written by an AI of the same family as the audit. The sealed answer and the preview were also made by the audit. For the main model, the checks from outside the audit's family are the two bundles (see "Use of AI").
- **Physical meaning of the numbers:** the number of ISCO-type points is the number of points with dE/dr = 0; the position of the innermost stable orbit and how the stable range splits were not counted.

**What is not claimed about physics:**
- that this rotated model represents a rotating black hole of asymptotic safety
- that the spacetimes of cells without a horizon can be formed physically, or are stable
- accretion disks, quasi-periodic oscillations, comparison with observation
- orbits off the equatorial plane

A counted cell is a statement, by interval arithmetic, about all parameters in the cell, and is not a proof. The evidence grade remains DIAGNOSTIC_ONLY.

## 8　Record of deviations, failures and stops

1. **Remaking the sealed answer.** The first run stopped in the search for special points, because the numerical root solver did not converge at a multiple root. Version 1, run after fixing this, also left cells undecided for coinciding roots outside the counting range. This was fixed in version 2, and the answer was remade before results were received. The output of version 1 (and a zip run separately from version 1 with only the floating-point check added) is not used.
2. **The audit's floating-point script.** While privately checking the primary bundle's version-1 trial, it was found that the audit's floating-point script suffered cancellation in F₋ as r → 0 where there is no horizon (counting 7 to 40 light rings). It was changed to the rationalized form. The preview and the check after making were made with the corrected script.
3. **A soundness hole in the checking bundle (version 1).** In the mean-value form used to tighten exclusion boxes, when the evaluation at the box midpoint was a "sign-only value" (when the enclosure of dE/dr for ISCO-type points contains 0, only the sign of I_s is returned, as [1, 2] or [−2, −1]), it was used as an enclosure of the value. This was a path by which a box containing a genuine root could be excluded, so a cell could be counted with too few ISCO-type points. In version 2, the mean-value form is not used when the midpoint is a sign-only value. Rounding at the last end point of the 32-way subdivision, a gap in the argument for r ≥ 32, and how one test was written were also fixed. The small trial of version 2 was byte-identical to version 1, and the output table of these 24 cells showed no difference (because several fixes were put in at once, whether the internal path was used is not known).
4. **Depth of splitting in the primary bundle.** Version 2 of the primary bundle lowered the splitting to 2 levels to fit the time limits of the maker's working environment, and fixed the registration three times (4, 3 and 2 levels). All of these were fixed before any cell was counted. The ruling was 3 levels with the trial run on the research PC, so version 2.1 returned only the default to 3 levels.
5. **On the audit's side.** The audit checked the 10 cells of the main model counted in the primary bundle's version-1 trial with its own floating point (0 disagreements; not given to the maker). The check-model trials of neither bundle were compared with the sealed answer. The acceptance decisions rest only on reading the code and documents.
6. **Material for fixing the component.** Material for the next version (before publishing 1.1) (GE fix log items 19–22):
   - observables have no mean-value form, so enclosures widen with the width of the parameters (19);
   - rules support only local facts, and the ledger cannot show that the number of roots is "exactly n" (20);
   - a rule imposing no condition on counted roots is counted in `ruled` (21);
   - when one side of `clip` becomes a status, that status is passed on, and rules have no "or", so the intersection with the rationalized form cannot be written conditionally (22). The implementation audit identified this as one constraint relevant to the primary bundle's failure to count any (0, 0, 2, 0, 1) cell in the check model; no breakdown by cause was recorded.
7. **Component 0.5.0 is not published.** As in 6-3 and 6-4, counting was done with a component that has no version on Zenodo. The zip used (SHA-256 da05664f…8193c3) is to be included in the package.

## 9　Reproduction

The package is planned to contain:
- the note, figure 1 and its script
- the primary bundle (registration, code, small trial, SOFTWARE_FINDINGS) and the zip of component 0.5.0 that was used
- the primary bundle's production tables, ledgers, CLAIMS and logs, and the script for replaying all leaves with its output
- the checking bundle (design document, code, tests, small trial) and its production tables and logs
- the sealed answer, the script that made it, its curves and logs, the audit's floating-point check and preview, and the comparison script with its output
- records of the design, rulings, requests, audits and the research PC

## Use of AI

- **GeoEnclosure software (1.0, component 0.3.2):** made by ChatGPT (OpenAI) on the author's instructions.
- **Parts added in components 0.4.0 and 0.5.0:** written by Claude (Anthropic).
- **Primary bundle:** made by Gemini (Google), given only the component zip and its documents, the design and the request.
- **Checking bundle:** made by Muse (Meta), given only the design and the request, without seeing the component or the primary bundle.
- **Runs on the research PC:** a separate ChatGPT (OpenAI) conversation.
- **Experiment design, audit, sealed answer, preview, comparison, drafts and figures:** Claude (Anthropic).
- **Reviews of the note:**
  - Review 1: ChatGPT 6.2 (OpenAI), which re-derived the formulas with sympy, confirmed counterexamples with rational numbers, and checked the intersections of candidate curves with cells, the tallies and the figure.
  - Review 2: Claude Code (Anthropic; the same model family as the audit), which checked the formulas with sympy and checked points inside counted cells with its own floating-point classifier written from the metric.
  - Review 3: Gemini (Google; the maker of the primary bundle, so this review covers a note that includes its own bundle), which checked the formulas and tallies with sympy and checked the figure.
  - Japanese/English check 1: Claude Code (Anthropic; the same model family as the audit).
  - Japanese/English check 2: Codex (OpenAI), which also read the figures cell by cell against the text.
  - Audit of the English version and figure: Muse (Meta; the maker of the checking bundle, so this audit covers a note that includes its own bundle).

Judgement and responsibility rest with the author.

## References

(Identifiers and bibliographic data were checked by the audit and review 1. Items not checked are marked as such.)

[1] J. M. Bardeen, Timelike and null geodesics in the Kerr metric, in Black Holes (Les Astres Occlus), eds. C. DeWitt and B. S. DeWitt, Gordon and Breach, New York (1973), pp. 215–239.
[2] J. M. Bardeen, W. H. Press, S. A. Teukolsky, Rotating black holes: locally nonrotating frames, energy extraction, and scalar synchrotron radiation, Astrophys. J. 178, 347–369 (1972). doi:10.1086/151796.
[3] M. Gürses, F. Gürsey, Lorentz covariant treatment of the Kerr–Schild geometry, J. Math. Phys. 16, 2385–2390 (1975). doi:10.1063/1.522480.
[4] C. Bambi, L. Modesto, Rotating regular black holes, Phys. Lett. B 721, 329 (2013). doi:10.1016/j.physletb.2013.03.025, arXiv:1302.6075.
[5] A. Abdujabbarov, M. Amir, B. Ahmedov, S. G. Ghosh, Shadow of rotating regular black holes, Phys. Rev. D 93, 104004 (2016). doi:10.1103/PhysRevD.93.104004, arXiv:1604.03809.
[6] A. Bonanno, M. Reuter, Renormalization group improved black hole spacetimes, Phys. Rev. D 62, 043008 (2000). doi:10.1103/PhysRevD.62.043008, arXiv:hep-th/0002196.
[7] R. Torres, Non-singular quantum improved rotating black holes and their maximal extension, Gen. Relativ. Gravit. 49, 74 (2017). doi:10.1007/s10714-017-2236-5, arXiv:1702.03567 (journal data from review 1's check).
[8] P. V. P. Cunha, E. Berti, C. A. R. Herdeiro, Light-ring stability for ultracompact objects, Phys. Rev. Lett. 119, 251102 (2017). doi:10.1103/PhysRevLett.119.251102, arXiv:1708.04211.
[9] P. V. P. Cunha, C. A. R. Herdeiro, Stationary black holes and light rings, Phys. Rev. Lett. 124, 181101 (2020). doi:10.1103/PhysRevLett.124.181101, arXiv:2003.06445.
[10] L. A. Sánchez, Quantum gravity modifications to the accretion onto a Kerr black hole, Eur. Phys. J. C 84, 635 (2024). doi:10.1140/epjc/s10052-024-12974-5, arXiv:2404.05028 (article number from review 1's check).
[11] M. A. Enríquez, L. A. Sánchez, Photon escape from the ISCO of a rotating black hole in Asymptotic Safety, Ann. Phys. 494, 170629 (2026). doi:10.1016/j.aop.2026.170629, arXiv:2603.29156 (journal data from review 1's check; the title of the first arXiv version is Photon emission …).
[12] J. Boos, F. Wunsch, Novel very-high-frequency quasi-periodic oscillations of compact, non-singular objects, J. Cosmol. Astropart. Phys. 03 (2026) 020. doi:10.1088/1475-7516/2026/03/020, arXiv:2510.00986.
[13] R. Kumar, B. P. Singh, S. G. Ghosh, Shadow and deflection angle of rotating black hole in asymptotically safe gravity, Ann. Phys. 420, 168252 (2020). doi:10.1016/j.aop.2020.168252, arXiv:1904.07652.
[14] J. M. Ladino, E. Larrañaga, Motion of a spinning particle around an improved rotating black hole, Int. J. Mod. Phys. D 31, 2250091 (2022). doi:10.1142/S0218271822500912, arXiv:2302.12213 (authors and journal data from review 1's check).
[15] Y.-Z. Li, X.-M. Kuang, The bound orbits and gravitational waveforms of timelike particles around renormalization group improved Kerr black holes, Eur. Phys. J. C 86, 261 (2026). doi:10.1140/epjc/s10052-026-15510-9, arXiv:2509.07333 (volume and article number from review 1's check).
[16] A. Eichhorn, A. Held, P.-V. Johannsen, Universal signatures of singularity-resolving physics in photon rings of black holes and horizonless objects, J. Cosmol. Astropart. Phys. 01 (2023) 043. arXiv:2204.02429.
[17] A. Eichhorn, R. Gold, A. Held, Horizonless spacetimes as seen by present and next-generation Event Horizon Telescope arrays, Astrophys. J. 950, 117 (2023). doi:10.3847/1538-4357/accced, arXiv:2205.14883.
[18] D. Pugliese, H. Quevedo, R. Ruffini, Equatorial circular motion in Kerr spacetime, Phys. Rev. D 84, 044030 (2011). doi:10.1103/PhysRevD.84.044030, arXiv:1105.2959.
[19] Z. Stuchlík, J. Schee, Circular geodesic of Bardeen and Ayon-Beato–Garcia regular black-hole and no-horizon spacetimes, Int. J. Mod. Phys. D 24, 1550020 (2015). doi:10.1142/S0218271815500200, arXiv:1501.00015.
[20] B. Toshmatov, Z. Stuchlík, B. Ahmedov, Generic rotating regular black holes in general relativity coupled to nonlinear electrodynamics, Phys. Rev. D 95, 084037 (2017). doi:10.1103/PhysRevD.95.084037, arXiv:1704.07300.
[21] R. Kumar, S. G. Ghosh, Photon ring structure of rotating regular black holes and no-horizon spacetimes, Class. Quantum Grav. 38, 085010 (2021). doi:10.1088/1361-6382/abdd48, arXiv:2004.07501.
[22] M. Guo, S. Gao, Universal properties of light rings for stationary axisymmetric spacetimes, Phys. Rev. D 103, 104031 (2021). doi:10.1103/PhysRevD.103.104031, arXiv:2011.02211.
[23] F. Di Filippo, On the nature of inner light-rings, Phys. Rev. D 110, 084026 (2024). doi:10.1103/PhysRevD.110.084026, arXiv:2404.07357.
