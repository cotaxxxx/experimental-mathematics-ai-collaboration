# GeoEnclosure 1.0 Compendium
## Decide what to measure. Enclose the values. Read the signs. — A research note, five worked examples, five series of experiments, two research papers and a software package

2026-12-19 (planned) · DAYBREAK · Version 1.0 (the English text is authoritative; a Japanese reading copy accompanies it)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.

---

## About this compendium

GeoEnclosure is a way of working built from existing theory. **Decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger.** It is not a new theory of interval analysis. Every component already exists; what GeoEnclosure insists on is a design that includes the checking procedure and is shown and fixed before any computation (design supervision, as in building).

**Origin.** GeoEnclosure was found in dialogue with AI, in the course of a global study of a volume-preserving family of spheroids (the author, 2026-12-16). The research note (1.1) organizes the method using that study's records as an example.

This compendium gathers the records published between November and December 2026. Each chapter gives the abstract and the DOI; the full texts are read from each record's DOI. This record holds the compendium and GeoEnclosure software 1.0 (the software package, version number 0.3.2). The date given with each DOI is the date Zenodo displays (UTC). No result of the worked examples or experiments is claimed as a mathematical proof. Their evidence grade is DIAGNOSTIC_ONLY (a diagnosis by interval arithmetic). The two research papers are written as computer-assisted proofs; their scope and assumptions (the full-family classification of Paper I assumes six computational assertions C1–C6) are those stated in each paper.

| Part | Content | Items |
|---|---|---:|
| 1 | Research note | 1 |
| 2 | Worked examples (problems whose answer is known on paper; a naive version and a GeoEnclosure version side by side) | 5 |
| 3 | Experiments (problems whose answer is unknown or withheld; bundles by different makers side by side) | 5 series, 13 notes |
| 4 | Research (papers of the research on families of ellipsoids in which GeoEnclosure was found) | 2 |
| 5 | Summary | 1 |
| 6 | Corrections and additions (to the published records) | 1 |
| Appendix | GeoEnclosure software 1.0 (the software package, version number 0.3.2) | 1 |

---

## 1　Research note

### 1.1　GeoEnclosure: A Methodology of Interval Enclosure and Sign Determination Based on Structure (v1.0)
doi:10.5281/zenodo.24421364 (2026-11-22)

**Measure.** The quantity to test and the form of its expression, chosen by working backwards from the conclusion (an elementary two-variable example, and the quantities of the research record on a volume-preserving family of spheroids).  
**Enclose.** That quantity, with interval arithmetic over boxes.  
**Read.** A sign is decided when the enclosure excludes 0; on a box with a true zero the whole box cannot be shown strictly positive or negative, and the test switches to transversality at the zero (a record of 186 boxes).

**Abstract.** In computer-assisted proofs, once a candidate or a strategy has been found, the checking stage, the verification over a wide parameter region, easily becomes the bottleneck, all the more now that AI makes candidates easy to obtain. This note organizes, as GeoEnclosure, a methodology that works backwards from the desired conclusion and re-chooses the quantity to verify and the form of its expression to fit the structure of the problem. Its basic operations are three: decide what to measure, enclose the values, read the signs. With an elementary two-variable example and the research record on a volume-preserving family of spheroids, it shows that the same region yields different information depending on the quantity tested. In particular, on a box that contains a true zero, however finely it is subdivided, the whole box cannot be shown strictly positive or strictly negative, and a different kind of test, transversality at the zero, is needed in principle; this is confirmed on a record of 186 boxes. Verification conditions, two levels (A1, A2), scope and limits are also given.

---

## 2　Worked examples

On problems whose answer is known on paper, a naive version and a GeoEnclosure version with the same interval arithmetic, bisection rule and cap on the number of tests were each run once on a research PC and set side by side. All values and tables are classical; no new theorem is claimed.

### 2.1　Worked Example 1: Lagrange points (10 bands undecided in 470 s; all 13 bands covered in 0.08 s)
doi:10.5281/zenodo.25006930 (2026-12-09)

**Measure.** Not the gradient itself but the equations with y and μ(1 − μ) factored out: off the axis the polynomials Q₁ = r₁² − 1, Q₂ = r₂² − 1; on the axis φ(x) = Ω_x(x, 0) and φ′.  
**Enclose.** Q₁, Q₂, φ and φ′ over boxes in each band of μ, with outward interval arithmetic.  
**Read.** Boxes are discarded by a nonzero sign of Q₁ or Q₂; existence and uniqueness of the off-axis roots (the two equilateral-triangle vertices) are checked by the Krawczyk condition. On the axis, φ′ > 0 and the signs of φ at the ends of each interval give the three points (L₃, L₁, L₂).

**Abstract.** That the circular restricted three-body problem has exactly five Lagrange points was recounted over the whole mass-ratio range μ ∈ [10⁻⁴, 1/2]. The naive version, enclosing the gradient directly, reached the test budget undecided on 10 of 13 bands (11,168,459 tests, 470.4 s). The GeoEnclosure version, with the equations rearranged by symmetry and factorization, covered all 13 bands (5,370 tests, 0.08 s). The difference lies not in computer speed or box size but in whether the degeneracy at small μ was pushed through by subdivision or removed first by rearranging the equations. An independent check by another maker did not finish within its budget; that fact and its reason are recorded.

### 2.2　Worked Example 2: The Roche limit (lost the first round, won the rematch)
doi:10.5281/zenodo.25021789 (2026-12-10)

**Measure.** The equilibrium expression h and the stationarity expression φ_b h_c − φ_c h_b (Lagrange multipliers); the maximum of μ is where both vanish.  
**Enclose.** The integrals of the index symbols, bracketed by 3-point Gauss (lower) and 4-point Lobatto (upper) rules using that all derivatives of the integrand are non-negative, over boxes in (b, c). The losing version enclosed two integrals separately before subtracting; the corrected one subtracted at the corner points of a box.  
**Read.** If the enclosure of either expression excludes 0, the box holds no maximum; around the maximum a two-dimensional Krawczyk test gives one box with exactly one root of the joint equilibrium–stationarity system.

**Abstract.** The smallest distance at which a satellite survives tides (the Roche limit) was found as the point where μ is largest along the Roche sequence, and that this maximum is unique, with an enclosure of its value, was checked in three versions. The naive version covered (41,112 tests). The GeoEnclosure version as preregistered enclosed two integrals separately before subtracting, ran out of budget with 431,529 boxes undecided, and **lost to the naive version**. The version corrected to subtract at the corner points of a box covered in 969 tests, about 1/42 of the naive version. Because the losing version was kept and run under the same conditions, the cause of the loss could be narrowed to one. μ_max ∈ [0.09009299710, 0.09009299714]; distance coefficient ∈ [2.45517564465, 2.45517564488].

### 2.3　Worked Example 3: The number of images of a gravitational lens (removing the centre from the equation won)
doi:10.5281/zenodo.25046672 (2026-12-10)

**Measure.** The angular quantity Φ with the distance r from the centre eliminated, its derivative Φ′, and ρ; the search moves from the plane to the circle and the singularity x/r leaves the formulas.  
**Enclose.** Over dyadic arcs of the circle times parameter boxes; cos and sin from a table built only with half-angle formulas.  
**Read.** Arcs where the sign of Φ is decided are Z±; where it is not but the sign of Φ′ is, M±. A run of M arcs (adjacent closed arcs share an end, so Φ′ has one sign along the run) between Z arcs of opposite signs holds exactly one zero; the sign of ρ is read on each run, and the number of zeros with ρ > 0 is the number of images.

**Abstract.** For a singular isothermal sphere with external shear γ, the number of images (4, 2, 3, 1) and the fact that a three-image region appears only for γ > 1/3 were recounted on boxes. The table was derived on paper separately by two makers. The GeoEnclosure version, measuring an angle equation with the distance r from the centre eliminated, covered, outside the bands around the boundaries, the plane γ ∈ [1/4, 1/2] in 563,852 tests and the axes around γ = 1/3 in 1,874,392 (inside the bands, the paper proof covers). The naive version, enclosing the lens equation as written, reached the cap of 67,108,864 tests, leaving 21.1 % (plane) and 73.0 % (axes) outside the bands undecided. The naive version stalled at sources for which one image comes close to the centre.

### 2.4　Worked Example 4: The order in which Roche lobes open (only one version reached the ends)
doi:10.5281/zenodo.25047991 (2026-12-10)

**Measure.** One-variable valley-shaped functions in distance form, in scaled coordinates (ρ = μ^{1/3}t near the lighter star, σ = 1 − μs outside the heavier), and the differences in forms without cancellation: C₁ − C₂ ≥ μΛ₁₂, C₃ − C₄ = μΨ₃, and C₂ − C₃ with (1 − 2μ) factored out.  
**Enclose.** The natural interval extension over scaled coordinates times μ boxes.  
**Read.** A box is read when the lower ends of Λ₁₂, Ψ₃ and the Ψ₂ (or h) form are all positive.

**Abstract.** That the Roche lobes of a binary open in the order L₁ → L₂ → L₃ (Jacobi constants C₁ > C₂ > C₃ > C₄ = C₅ for 0 < μ < 1/2, and C₂ = C₃ at μ = 1/2) was recounted on boxes covering μ ∈ [0, 1/2], without excluding end bands; on boxes touching μ = 0, the part with μ > 0 was tested. The GeoEnclosure version, measuring the differences divided by μ or by (1 − 2μ), covered both ends in 572 tests. The naive version reached the cap of 67,108,864 tests and did not reach the thin parts μ < 3.2 × 10⁻⁸ and within 5.5 × 10⁻¹² of 1/2. In the middle, away from both ends, both covered, with about 130 to 590 times fewer tests for the GeoEnclosure version.

### 2.5　Worked Example 5: The shadow of a black hole (two outside, but one on a single straight line)
doi:10.5281/zenodo.25049180 (2026-12-10)

**Measure.** Using that R is linear in η = β², the edge value m(a, α) for each (a, α) column, in a form without 1/a; no bisection in β.  
**Enclose.** A lower bound L of the edge value (ρ_c bracketed between two points, mean-value form) and an upper bound U (the value at one point).  
**Read.** If U − L ≤ 5/16 the column is closed: β² ≤ L − 1/16 is inside the shadow (0 roots), U + 1/16 ≤ β² outside (2 roots). In the full run the box computation does not count the roots themselves; the number of roots on the closed interval [r₊, ∞), which includes the horizon, is read from the lemma derived on paper. Counted this way, there are 2 roots outside, and on the open interval excluding the horizon it is 1 on the exceptional line of the abstract.

**Abstract.** For a Kerr black hole (spin 0 ≤ a < 1) viewed edge-on from the equatorial plane, the roots (turning points) of the radial function R(r) of light traced back from each point of the screen were counted. Counted including the horizon, there are 0 inside the shadow and 2 outside; but on the line α = −2r₊/a (a > 0, outside the shadow), where the value at the horizon R(r₊) = (2r₊ + aα)² vanishes, one root sits on the horizon and the count on the open interval is 1. This line was found by two makers deriving on paper without seeing each other's work, and was invisible to a check with random points. The condition itself is in the literature, but its consequence for counting roots inside and outside the shadow is not written; it was raised as a gap in how the count is stated. The GeoEnclosure version covered in 3,089,598 tests (99.58 % of the volume of the box a ∈ [0, 1023/1024], α ∈ [−8, 8], β ∈ [0, 8] read, the rest a thin band at the edge); the naive version reached the cap with 45 % unread.

---

## 3　Experiments

On problems whose answer is not proved, or is withheld from the solvers, two bundles by different makers (a primary bundle and a check bundle) were run on the same problem set-up, with separate implementations and derivations, and their results were compared. In series 1, a check that does not rely on external results such as reflection symmetry was also prepared. The records of failures are published with the results.

### Series 1　Celestial mechanics: central configurations of 1 + N co-orbital satellites of equal mass

#### 3.1　Experiment 1-1: N = 4 as the answer check; N = 6 has three classes (with assumptions)
doi:10.5281/zenodo.25084628 (2026-12-11; published under the title "Experiment 1")

**Measure.** The equilibrium equations of the satellites, on reflection-symmetric configurations (for N = 4, one variable of type V and two of type E); the naive version uses the N − 1 angles left after fixing one satellite at 0.  
**Enclose.** Boxes on an integer grid of 2⁻⁴⁸ turn, with outward interval arithmetic.  
**Read.** Boxes whose enclosure excludes 0 are discarded; the Krawczyk condition gives boxes with exactly one root (root certificates); the distinct classes found here were told apart because the enclosures of their largest gaps do not overlap (an overlap would not show that two are the same class).

**Abstract.** The equilibria (central configurations) of N small satellites of equal mass on one circular orbit around a primary were counted, one class for configurations equal up to rotation, reflection and relabelling. N = 4 (three classes, proved by Albouy and Fu) served as the answer check, and N = 6 was counted. Every implementation found 3 classes for N = 4 and the same 3 classes for N = 6 (the regular hexagon, and classes whose largest gap is about 92° and about 199°), with 0 undecided in the ledgers. The GeoEnclosure version, lowering the search dimension by reflection symmetry, needed about 9.5 times fewer tests for N = 4 and about 74 times fewer for N = 6. To avoid relying on an external lower bound, the maker of the check bundle derived the gap bound 2π/(3N) on paper. The first full run of the check bundle discarded the regular hexagon by mistake; the disagreement between the two bundles found it.

#### 3.2　Experiment 1-2: Is N = 7 exhausted by five classes?
doi:10.5281/zenodo.25110440 (2026-12-12)

**Measure.** The same equations on reflection-symmetric configurations (three variables a, b, c of chart O); the naive version uses six angles.  
**Enclose.** As in 1-1 (boxes on an integer grid, outward interval arithmetic).  
**Read.** As in 1-1 (exclusion, root certificates, distinct classes separated by non-overlapping largest-gap enclosures).

**Abstract.** The same model for N = 7. The naive version (six dimensions) did not finish within the cap of 524,288 tests; the GeoEnclosure version (three dimensions, using reflection symmetry) reached 5 classes in 6,765 tests (the regular heptagon and 4 classes whose largest gap is about 69.3°, 179.4°, 60.55° and 60.39°), with 0 undecided; the ratio exceeds 77. The angle implementation of the check bundle, which does not assume reflection symmetry, reached the same 5 classes. Following an external reviewer, the audit also checked the parts the check bundle pruned (2,642,509 slabs).

#### 3.3　Experiment 1-3: N = 8, how many are found without giving candidates?
doi:10.5281/zenodo.25113435 (2026-12-12)

**Measure.** The same equations on reflection-symmetric configurations (three variables of chart V, four of chart E); the naive version uses seven angles. No candidates given.  
**Enclose.** As in 1-1.  
**Read.** Exclusion and root certificates as in 1-1; classes are decided by inclusion or separation of certificates transformed for the choice of origin and orientation, and left pending if undecided.

**Abstract.** From this note on, no bundle was given candidate solutions or the number of classes; every search started from the empty set. The GeoEnclosure version (12,750 tests) and the two implementations of the check bundle (no reflection assumption) reached, without candidates, the same 3 classes (the regular octagon and classes whose largest gap is about 92.30° and about 157.01°), each with 0 undecided. The naive version could not certify the regular octagon within the cap of 524,288 tests; the ratio exceeds 41.1. The audit checked the pruned parts as well (2,423,028 slabs).

#### 3.4　Experiment 1-4: N = 9, when the support of reflection symmetry runs out
doi:10.5281/zenodo.25114965 (2026-12-12)

**Measure.** The same equations restricted to reflection-symmetric solutions, on four variables of chart O, (0, a, b, c, d, 1 − d, 1 − c, 1 − b, 1 − a); the naive version uses eight angles.  
**Enclose.** Boxes on an integer grid of (27 × 2⁴⁸)⁻¹ turn, with outward interval arithmetic; the grid was changed in this note so that the gap bound of 1/27 turn is represented exactly.  
**Read.** As in 1-3 (root certificates; classes by inclusion or separation of certificates transformed for origin and orientation; pending if undecided).

**Abstract.** Since the theorem on reflection symmetry reaches only N = 8, the GeoEnclosure version restricted its search to reflection-symmetric solutions (diagnosing Z_sym ⊂ Z) and certified a single class, the regular nonagon, in 6,207 tests. The angle implementation of the check bundle, without the reflection assumption, covered the whole domain and also reached the regular nonagon alone. The naive version certified no class within 524,288 tests, and the gap implementation of the check bundle stopped at a memory wall (about 26 GiB). Whether the only central configuration for N = 9 is the regular nonagon (problem 14 of Albouy, Cabral and Santos) was left open.

#### 3.5　Experiment 1-5: Review of series 1
doi:10.5281/zenodo.25119593 (2026-12-12)

**Measure.** No new quantity; it rereads 1-1 to 1-4, where the two versions differed only in the variables and ranges searched (what was measured).

**Abstract.** The four notes covering N = 4, 6, 7, 8 and 9 were reread in one form: two versions differing only in their set-up (the variables and ranges searched), an independent check by another maker, the audit's rereading and the record of failures. Four lessons: (1) with a set-up that lowers the dimension, the difference in tests broadly widened with N; from N = 7 the naive version did not finish within the cap, while the GeoEnclosure version closed up to N = 9 within 13,000 tests. (2) The point where the theorem supporting the set-up runs out, N = 8, became visible. (3) Each stage of checking found a different kind of error (the two-bundle comparison found a maker's error, the prepublication review a hole in the audit, the audit a mismatch between preregistration and code, comparison with the OS logs an "abnormal termination with exit code 0"). (4) Where the work stopped could be recorded as well.

### Series 2　Structural mechanics: the shallow two-bar truss

#### 3.6　Experiment 2-1: The two-bar truss and the lens of two galaxies have the same equation
doi:10.5281/zenodo.25141560 (2026-12-13)

**Measure.** The force-balance equations on the plane of apex positions (x, y); the GeoEnclosure setting adds the force in elliptic coordinates (t = (r + s)/2, v = (r − s)/2) and a direction formula, and in ① narrows the range by the ±20 % length condition.  
**Enclose.** The force by both the elliptic and the direction formula, taking their intersection.  
**Read.** Boxes whose force enclosure excludes 0 are discarded, Krawczyk gives boxes with exactly one root, and equilibria are counted cell by cell.

**Abstract.** A load P was applied to two bars joined in a shallow arch (supports (±1, 0), height 1/5); the rectangle of loads was split into 64 × 64 cells and the number of equilibria was checked cell by cell, ① within strains of ±20 % (answer check: one or three) and ② on the whole plane except the supports. The first round of three versions with different set-ups stopped at the same cells. In a rematch with a revised common rule for search and certification, under the same cap, the undecided cells fell from 1,276 to 236 in ① and from 2,472 to 531–542 in ②, and cells with four equilibria were certified in ②. Where several routes gave a count, they disagreed on 0 cells. As a remark for researchers, the equilibrium equation divided by 2 is the lens equation of two singular isothermal spheres.

#### 3.7　Experiment 2-2: Changing what to measure gave a full run in about three minutes
doi:10.5281/zenodo.25152915 (2026-12-13)

**Measure.** A single bounded, closed one-parameter equation G, with the apex written by its distance to a support and one direction [c : d], on branches by the sign of an auxiliary quantity T (T ≠ 0).  
**Enclose.** At most three chart–branch combinations, each split into 256 fixed closed sectors (Arb at 128 bits).  
**Read.** Over the whole cell, the strict sign of the derivative at zeros and the admissibility conditions of each chart and branch are checked; then roots are counted from the signs at the two ends of each sector at the load of the cell centre. Admissible roots correspond one-to-one to equilibria; a cell is undecided if a solution with T = 0 cannot be excluded.

**Abstract.** On the same truss and cells as 2-1, what was measured was changed. The apex was written by its distance to a support and one direction, which turns the equilibrium into a single bounded, closed one-parameter equation; on the branch with the auxiliary quantity T ≠ 0, admissible roots correspond one-to-one to equilibria. Built with software package v0.1, all cells were run in about three minutes in Python and Arb. ① 3,704 cells were counted (392 undecided) and ② 3,376 (56 with four equilibria, 720 undecided), with 0 disagreements on the cells counted by both this and the published 2-1 (① 3,704, ② 3,234). In ②, of the 530 cells left undecided by every route of 2-1, 142 were newly classified, and the undecided cells of the two together fell to 388.

### Series 3　Chemical engineering: steady states of a cooled stirred tank

#### 3.8　Experiment 3-1: Two independent bundles drew the same map, including a band of five
doi:10.5281/zenodo.25185387 (2026-12-14)

**Measure.** One equation F in the temperature θ, reduced exactly from three (solutions in 0 < θ < 45); the primary bundle uses the slope at zeros F′ = (1 + β)(θH − 1).  
**Enclose.** On each temperature strip, the enclosures of X and Y are first shrunk with the identity that holds at zeros, then θH − 1 is enclosed (Arb at 128 bits).  
**Read.** A strict sign of θH − 1 fixes the direction in which zeros cross; a run of strips with one direction holds at most one zero, decided by the signs of F at its ends.

**Abstract.** The number of steady states of the consecutive exothermic reactions A → B → C in a cooled stirred tank was counted on 64 × 64 cells of the plane t = ln Da ∈ [−12, −2], β ∈ [0, 5/2]. The answer check is the single reaction A → B, whose count and boundary are known in closed form. Both bundles reduced the three equations exactly to one equation in temperature and counted by separate arguments. The primary bundle, built with the software package (0.2.0), and the check bundle, written without seeing the package, disagreed on 0 of the 3,708 cells both counted (one steady state 2,821, three 572, five 315). In the answer check, the primary bundle left undecided exactly the 193 cells that the closed-form boundary appears to touch and agreed with the formula elsewhere (a floating-point diagnosis). In the main model, a band of five crosses the region of three. This was the first use of the package on a problem whose answer its user did not know.

### Series 4　Molecular shape and quantum problems

**Preface to the series.** A non-specialist decides, from known theory, what to measure, and surveys the whole plane without leaving a cell. What is new is not a phenomenon but that every cell is examined and that, on the counted cells, the classification is guaranteed constant over the whole cell. The fourth series drew maps over a plane of values for molecular shape (4-1), quantum entanglement (4-2) and the number of bound states (4-3), and also served as the test period of the software package before its release. In every note, on the counted cells, a constant classification was diagnosed with interval arithmetic for every point, and cells that could not be decided were recorded as undecided. In the answer check of 4-1 and in 4-2 and 4-3, comparison with formulas also confirmed that the primary bundle's undecided cells coincide with the cells a boundary crosses. In the main model of 4-1, every undecided cell is one where degeneracy could not be excluded; exact coincidence with the boundary was not checked. Each note is an experiment in a method of exploring a parameter space; the phenomena a map shows along the way (the bands with five and seven minima in 4-1; in 4-2, that the direction of the noise moves both boundaries to the same side; in 4-3, that the step never raises the count, and that on the cells counted in both models the count was equal or lower by exactly one) are by-products of the exploration. A by-product may be known or new. By-products arise readily for two reasons: because the whole plane is surveyed, the survey always passes through corners a targeted study would not visit; and because the questions come from outside the speciality, choices a specialist would not make are tried. (The author, 2026-12-15: 「副産物が出やすいには全域調査と専門研究じゃない方向から実験するからよ」 — "by-products come easily because the experiments survey the whole area and come from a direction other than specialist research"; 「専門じゃないから全区間調べた事が大切」 — "because I am not a specialist, what matters is that every interval was examined"; 「空間探索の方法論の実験例の位置づけで、偶然副産物が出る事もある」 — "these are positioned as experiments in a methodology of space exploration, and by-products sometimes arise by chance".)

**What the reviews of series 4 showed.** The main-model maps of 4-2 and 4-3 were made without knowing their boundary formulas. In review, the maker of the primary bundle derived the formulas; checked against them afterwards, every counted cell was right and the undecided cells lay exactly on the boundaries. It is as if a map of land without drawings, surveyed plot by plot, were later matched by the official plan down to the boundary markers: making the map without the formula turned it into a blind test. This check is, however, to be distinguished from an answer check sealed in advance; in particular, the formula of 4-3 rewrites the primary bundle's own phase derivation and differs in kind from an independent check bundle. The notes' statement that "the main model has no closed form" overstated "we had not looked for one", an error that comes easily to someone entering from outside the field. A survey of the whole and the specialist's formula are not rivals; they check each other from both sides. Reviews of three different kinds (rechecking the numbers, checking against the records, mathematics) each closed a different hole. In one line: a whole-area survey made from outside the field was confirmed afterwards, cell by cell, by the specialist's formula.

#### 3.9　Experiment 4-1: A conformation map of a chain with two torsion angles (coupling creates bands with five and seven minima)
doi:10.5281/zenodo.25210756 (2026-12-14)

**Measure.** Stationary points of the energy with each angle written as its cosine and the sign of its sine (rewritten in T = c₁ + c₂, P = c₁c₂), and degeneracy of the Hessian.  
**Enclose.** Over the whole cell, the curve of degeneracy is enclosed with intervals and excluded; at the cell centre, stationary points are isolated exactly in rational arithmetic and representatives are checked by a two-dimensional Krawczyk test on the original gradient and Hessian (Arb at 128 bits).  
**Read.** That no stationary point degenerates anywhere in the cell, and the numbers of minima, saddles and maxima; minima − saddles + maxima = 0 on every counted cell.

**Abstract.** A chain with two torsion angles (like n-pentane) was placed on the torus with the shape-only energy E = V(φ₁) + V(φ₂) − κ sin φ₁ sin φ₂ (three-term torsion of OPLS type), and the numbers of minima (stable shapes), saddles and maxima were counted for every point of each of 64 × 64 cells of the coefficient plane (u, v) ∈ [−8, 8] × [−4, 4]. Main model: coupling κ = 1/2; answer check: κ = 0 (counts in closed form, sealed before any result). The primary bundle, built with the software package (beta 0.3.0, Arb at 128 bits), and the check bundle, written without seeing the package, disagreed on 0 of the cells both counted (main 2,862, answer check 3,746). In the answer check, the primary bundle counted all 3,750 cells with a constant closed-form count, all as the formula says, and left undecided exactly the 346 cells the boundary touches. With coupling, bands with 5 minima (5/14/9) and 7 minima (7/11/4), which no product can give, appear in pairs with mirror bands in which minima and maxima are exchanged. On every counted cell, minima − saddles + maxima = 0. Measuring the cosine and the sign of the sine rather than the angles themselves avoided enclosing the irrational period 2π in a box.

#### 3.10　Experiment 4-2: An entanglement map of two qubits with coloured noise
doi:10.5281/zenodo.25231482 (2026-12-15)

**Measure.** Not eigenvalues but det ρ^{T_B} and the seven principal minors of W = U − sI, with U = TᵀT (T_{kl} = Tr[ρ σ_k ⊗ σ_l]) and s = Tr U − 1.  
**Enclose.** Those polynomials over each cell of (p, q), on two backends (standard library and Arb).  
**Read.** With D = det ρ^{T_B}: not entangled if D > 0; entangled without CHSH violation if D < 0 and the three leading principal minors of W are all positive; CHSH-violating if D < 0 and at least one of the seven principal minors of W is negative. A class is recorded only when the strict signs it needs show that the whole cell has that class.

**Abstract.** Two qubits ρ = pΦ⁺ + (1 − p)[qN + (1 − q)I/4] were classified, for every state in each of 64 × 64 closed cells of (p, q) ∈ [0, 1]², as not entangled, entangled without CHSH violation, or CHSH-violating, by the signs of det ρ^{T_B} and of the principal minors of W = U − sI only; no eigenvalue or root is computed. Main model: noise N = |+0⟩⟨+0|; answer check: N = |01⟩⟨01| (closed form sealed before any result). The primary bundle, built with software package 0.3.2 and run on both backends (byte-identical tables), and the check bundle, written without seeing the package, gave the same status and class on all 8,192 cells (7,881 counted, 311 undecided). The main model was counted on 3,938 cells (96.1 %) and the answer check on 3,943 (96.3 %); in the answer check it agreed with the sealed formula on every cell. The main map was made without knowing its boundaries; closed forms were derived in review after the runs. Checked against them (not sealed), every counted cell is right and the 158 undecided cells are exactly those a boundary crosses. Noise along |+0⟩ moves both boundaries to smaller p.

#### 3.11　Experiment 4-3: The number of bound states of a stepped quantum well over a whole parameter plane
doi:10.5281/zenodo.25281607 (2026-12-16)

**Measure.** Not the inside of a cell but the number of bound states at its lower-left and upper-right corners (by operator monotonicity N does not decrease in R or w, so these two corners decide the cell); at the corners, counting by a continuous phase.  
**Enclose.** At each corner, the quantities the phase count needs — π, the oscillation arguments, the values of the left and right solutions at the middle, and the matching expression — with interval arithmetic (Arb; sqrt, exp, sin, cos).  
**Read.** The number of bound states at each corner is decided from the zero counts of the left and right solutions and the sign of the matching expression. If the same count is certified at the lower-left and upper-right corners, the whole cell has that count; if different counts are certified, or a corner count cannot be certified, the cell is undecided.

**Abstract.** For a quantum well with left wall w²V, a flat floor of width 1/2, a step σV and right wall V, the number N of bound states was counted for every point of each of 64 × 64 cells of (R, w) ∈ [0, 16] × [0, 1]. Main model: step σ = 1/4; answer check: no step, σ = 0 (closed form sealed before any result). The primary bundle, built with software package 0.3.2, proves by operator monotonicity that N does not decrease in R or in w, reduces each cell to two corners, and counts at the corners with a continuous phase. The check bundle, written without seeing the package, counts roots on pieces of an angle variable. The two entirely different measurements disagreed on 0 of the cells both counted (main 3,549, answer check 3,521). The primary bundle counted 92.1 % of the main plane, every one of its undecided cells being a cell where a new state appears, and reproduced the sealed formula on every cell of the answer check. A count formula for the main model was derived in review after the runs; checked against it (not sealed; a rewriting of the primary bundle's own derivation), it agrees on every cell. The step never raises the count (a theorem by the min–max principle); on cells counted in both models the count is equal or lower by exactly one.

### Series 5　The classical skeleton of quantum chaos

**Preface to the series.** The central statistics of quantum chaos (the spacing of levels) are not a sign read over a cell. So the fifth series makes no quantum computation and counts, over whole parameter planes, the number and stability of short periodic orbits — the classical skeleton.

#### 3.12　Experiment 5-1: Bouncing-ball orbits of a convex billiard over a whole parameter plane
doi:10.5281/zenodo.25285312 (2026-12-16)

**Measure.** The stationary points of the width W(θ) = h(θ) + h(θ + π) of the table in direction θ (one-to-one with bouncing-ball orbits); the type from the signs of W″ = R₁ + R₂ − W and (R₁ − W)(R₂ − W).  
**Enclose.** Support angles by interval Newton; W′, W″ and (R₁ − W)(R₂ − W) over bands of θ × parameter boxes (sine, cosine, arctangent, square root; stdlib at 128 bits). Convexity first, as a polynomial in x = cos φ.  
**Read.** Bands where W′ has a strict sign are excluded. On a group of remaining bands with one strict sign of W″, W′ is monotone and the neighbours' signs decide one zero or none; by symmetry a zero at an end of [0, π/2] is one orbit and an interior zero, with its mirror image, is two; the type must be one on the whole group. A break of n_h = n_e + n_i stops the run.

**Abstract.** The bouncing-ball (period-2) orbits of the table r(φ) = 1 + a cos 2φ + b cos 4φ + c cos 3φ were counted by linear-stability type (elliptic, hyperbolic, inverse hyperbolic) on 64 × 64 closed cells of (a, b) ∈ [0, 1/10] × [−1/40, 1/40], for every point in a cell; main model c = 1/50, answer check c = 0 (closed form sealed before any result). Both bundles measured the width (named in the design as a check), so what is independent is the implementation. On every cell that both count (main 3,283, answer check 3,625) there is no conflict, and against the sealed answer neither bundle overclaims (the primary bundle counts 3,702 of the 3,767 countable cells). At c = 1/50, (0, 2, 2) with two inverse-hyperbolic orbits and (1, 2, 1) appear, which do not occur in the answer check. Next to the origin, only the primary bundle counted (3, 3, 0), with six orbits. In a lower-right wedge 176 cells are undecided in both bundles. In review, the main model's vertical orbit was shown to have g < −1/200 on the whole plane (confirmed independently by the audit), so there g² is small but not zero.

#### 3.13　Experiment 5-2: Fixed points and period-2 orbits of a kicked rotor with a second harmonic over the parameter square [0, 2]²
doi:10.5281/zenodo.25306626 (2026-12-17)

**Measure.** Fixed points as the zeros of f(θ); orbits of minimal period two (fixed points excluded) as the points where the one-variable sum S_k(x) = f(x) + f(y_k) lies in 2πℤ, left after eliminating the second angle y_k = x + f(x)/2 + kπ (k = 0, 1); the type by comparing the trace (2 + f′ for fixed points, P_k − 2 for period two, with P_k = (2 + f′(x))(2 + f′(y_k))) with −2 and 2. Near the diagonal, so as not to divide by an interval containing zero, the mean-value integral B = 4 + ∫₀¹ f′(x + t f(x)/2) dt (S₀ = f·B/2).  
**Enclose.** f, f′, S_k, P_k and B over bands of x × parameter boxes (sine, cosine, arctangent; Arb at 128 bits).  
**Read.** Bands with a strict sign are excluded. On a group of remaining bands with one strict type and crossing direction there is one zero or none, decided by the neighbours' signs (the circle closed at 0 = 2π). A break of f_h = f_e + f_i or n_h = n_e + n_i − f_i (from Lefschetz numbers) stops the run.

**Abstract.** The fixed points and orbits of minimal period two of the kicked rotor p′ = p + f(θ), θ′ = θ + p′ with f = K sin θ + L cos θ + c sin 2θ were counted by linear-stability type on 64 × 64 closed cells of (K, L) ∈ [0, 2]², for every point in a cell; main model c = 3/2 (a second harmonic), answer check c = 0, the standard map (the cell-by-cell answer computed from the closed form sealed before any result). The primary bundle reduced period two to one variable on lifted circles; the check bundle, written without seeing the package, kept the two-dimensional system in mean and half-difference angles. On every cell that both count (main 1,896, answer check 3,779) there is no conflict, and the primary bundle reproduced the sealed answer on every cell of the answer check (status and six numbers). On the 3,551 main-model cells counted by the primary bundle ten kinds of tuples occur, and the 1,464 cells with one inverse-hyperbolic fixed point are exactly those with three period-2 orbits; the parity follows from the index identities, and that there is at most one such fixed point was shown in review for the whole square. The check bundle counted 74 % of the primary bundle's counted cells without an inverse-hyperbolic fixed point but 24 % of those with one. The audit's comparison of trial cells with the sealed answer before the full runs is recorded as a deviation.

---

## 4　Research

The two papers of the author's research on families of ellipsoids, in the course of which GeoEnclosure was found. Unlike the notes of the worked examples and experiments, they are written as computer-assisted proofs; their scope and assumptions are those stated in each paper.

### Series 1　Stationary points of an angle energy on volume-preserving families of ellipsoids

**Preface to the series.** For a convex body K and a point p inside it, the angle energy E_K(p) is the mean square, with respect to cone volume, of the angle between the line of sight from p to a boundary point and the outer normal there. It vanishes only when K is a ball centred at p, and measures how far K is from looking round when seen from p. On families that change shape at constant volume, the papers ask where its stationary points lie and where they enter or leave as the shape changes. GeoEnclosure was found in the course of this research, in dialogue with AI.

#### 4.1　Research 1-1: The global proof for the volume-preserving family of spheroids (saddle pairs, a saddle circle, and nothing else)
doi:10.5281/zenodo.24495446 (2026-11-24, Paper I)

**Measure.** The stationary set of the angle energy over the whole range of the aspect ratio λ (λ < 1 oblate, λ = 1 sphere, λ > 1 prolate). Rotation turns an entire critical orbit (the equatorial circle) into one scalar root, and a fourth derivative in a tangential direction determines its radial crossing. The windows are bounded by changes in a central curvature sign and a boundary trace sign.  
**Enclose.** The tangential fourth derivative by interval arithmetic (Arb), in two representations, on 731 equatorial boxes for aspect ratios from two to five; a second implementation encloses the same boxes with 1,043 terminal pieces.  
**Read.** A negative upper bound gives strict radial monotonicity, which reduces the existence of a saddle circle to two endpoint signs. The full-family statement is read from six explicit finite computational assertions C1–C6 together with analytic endpoint estimates.

**Abstract.** Where do the stationary points of the angle energy sit inside a spheroid, where do they enter or leave through the boundary, and is there anything else? Across all aspect ratios λ: besides the centre there is an axial pair of saddles for c_o < λ < b_o (about 0.408 to 0.644), an equatorial circle of saddles for b_p < λ < c_p (about 2.065 to 4.724), and nothing else. The pair reaches the poles at b_o; the circle enters from the boundary equator at b_p. Consequently an interior local minimizer exists exactly for c_o < λ < c_p, and there it is the centre alone. The bifurcation patterns themselves are classical; what does not follow from general bifurcation theory is where they occur, the boundary events and the absence of any further stationary component. The full-family classification is conditional on C1–C6; the oblate window λ ∈ [2/5, 33/50] has a separate verification record, and the sphere λ = 1 is proved analytically without computational input. Constrained minimizers on the boundary are not classified. A first box search left 21,254 of 31,340 boxes undecided; the assertions became checkable only after a reduction to one-dimensional problems. That method was published separately as GeoEnclosure.

#### 4.2　Research 1-2: The family of triaxial ellipsoids (four threshold curves on the map of the angle energy)
doi:10.5281/zenodo.24581453 (2026-11-27, Paper II)

**Measure.** On the rectangle of shapes R = [1/4, 1] × [1, 7], with the middle semi-axis 1 and the others y ≤ 1 ≤ z, four quantities: the second derivatives A_y, A_x of the energy at the centre along the two axes other than the longest, and the derivatives T_y, T_x at the ends of these axes, taken from inside along the axis.  
**Enclose.** Surface integrals without closed form, over boxes of shapes, by interval arithmetic in MPFR; exact rational ledgers and a checker independent of the numerical code.  
**Read.** A strip with opposite signs on two faces and strict monotonicity in the direction joining them contains one graph of the zero set; strips are linked through shared faces; a crossing is caught by the Poincaré–Miranda theorem and made unique by a bound on slopes.

**Abstract.** In R the zero set of each quantity is a single arc; the four arcs meet only at the two prolate threshold shapes on the edge y = 1 and at exactly one further point, an interior transversal crossing at y ≈ 0.6382, z ≈ 2.2966; the four thresholds of the spheroid case are end points of these arcs, the other two ends lying on the edge y = 1/4. Each arc is a threshold for stationary points: when the shape crosses it, exactly one pair of stationary points enters or leaves through the centre, or through a pair of opposite poles, and the side is determined (at the two prolate threshold shapes, one stationary circle enters or leaves instead of a pair). The proofs are computer-assisted and follow GeoEnclosure. The proof of the first statement closed in four runs (v1 to v4) with an unchanged numerical kernel, by changing the statement to be certified and not by adding precision. The number of stationary points in each region of the map is not determined.

---

## 5　Summary

The 5 worked examples, 13 experiments and 2 research papers differ in subject and field but were made in the same way. Read together, they show the following.

### 5.0　What was measured, enclosed and read

Before any conclusion: what each record measured, what it enclosed, and which signs it read.

| Record | Measured | Enclosed | Signs read |
|---|---|---|---|
| Research note 1.1 | The quantity and form chosen backwards from the conclusion | Interval arithmetic over boxes | Signs of the enclosure; transversality on boxes with a zero |
| WE1 Lagrange points | Equations with y and μ(1 − μ) factored out (Q₁, Q₂, φ) | Boxes in bands of μ | Exclusion by nonzero Q₁, Q₂; off-axis roots by Krawczyk; on the axis φ′ > 0 and signs of φ at the ends |
| WE2 Roche limit | Equilibrium and stationarity expressions | Integrals bracketed by Gauss and Lobatto (using the signs of the integrand's derivatives); the corrected version subtracts at corners | Exclusion if either excludes 0; the root of the equilibrium–stationarity system certified unique by 2-D Krawczyk |
| WE3 Lens | The angular quantity Φ with the centre eliminated, Φ′, ρ | Arcs of the circle × parameter boxes | Signs of Φ and Φ′ isolate zeros; the sign of ρ counts images |
| WE4 Roche lobes | Differences divided by μ or (1 − 2μ) (Λ₁₂, Ψ₃, Ψ₂) | Scaled coordinates × μ boxes | All lower ends positive: the order holds |
| WE5 Black-hole shadow | The edge value m(a, α) per column (no 1/a) | Lower and upper bounds of the edge value | β² against the bounds: inside or outside (roots counted on the closed interval including the horizon) |
| 1-1 N = 4, 6 | Equilibrium equations on reflection-symmetric configurations | Boxes on an integer grid | Exclusion, Krawczyk root certificates; non-overlapping largest-gap enclosures separate classes |
| 1-2 N = 7 | Three variables of chart O | As in 1-1 | As in 1-1 |
| 1-3 N = 8 | Charts V (3) and E (4) | As in 1-1 | Exclusion and certificates as in 1-1; classes by inclusion or separation of transformed certificates |
| 1-4 N = 9 | Four variables of chart O (symmetric only) | Boxes on an integer grid of (27 × 2⁴⁸)⁻¹ turn | As in 1-3 |
| 1-5 Review | (Review of 1-1 to 1-4) | — | — |
| 2-1 Two-bar truss | Force equations on the apex plane | Intersection of the elliptic and direction formulas | Exclusion; roots by Krawczyk |
| 2-2 Two-bar truss | One-parameter equation in distance and direction | 256 fixed sectors | Roots by the derivative at zeros and the signs at sector ends; undecided if T = 0 cannot be excluded |
| 3-1 Stirred tank | One equation in temperature and its slope at zeros | θH − 1 on temperature strips (the enclosures of X and Y shrunk by the identity at zeros) | Sign of θH − 1 for direction; signs of F at run ends |
| 4-1 Conformations | Stationary points in the cosine and the sign of the sine | Degeneracy curve over the cell; gradient and Hessian at the centre | Non-degeneracy; numbers of minima, saddles, maxima |
| 4-2 Entanglement | det ρ^{T_B} and principal minors of W | Polynomials over the cell (two backends) | D > 0: not entangled; D < 0 with 3 leading minors positive: entangled without CHSH violation; D < 0 with any of 7 minors negative: CHSH-violating |
| 4-3 Bound states | The count at the lower-left and upper-right corners (monotonicity) | At the corners: π, oscillation arguments, left and right solution values at the middle, matching expression | Zero counts and the matching sign give each corner's count; equal corners decide; different or uncertified: undecided |
| 5-1 Bouncing-ball orbits | Stationary points of the width W(θ) (one-to-one with the orbits) | W′, W″ and (R₁ − W)(R₂ − W) over bands of θ × parameter boxes; supports by interval Newton | Exclusion by the sign of W′; one zero or none on groups with one sign of W″; type from the signs of W″ and (R₁ − W)(R₂ − W) |
| 5-2 Kicked rotor | Zeros of f (fixed points) and the points where the one-variable sum S_k = f(x) + f(y_k) lies in 2πℤ (period two); near the diagonal the mean-value integral B | f, f′, S_k, P_k, B over bands of x × parameter boxes | Exclusion by strict sign; one zero or none on groups with one type and direction; type by comparing the trace (2 + f′, P_k − 2) with −2 and 2 |
| Research 1-1 Spheroids | Stationary set of the angle energy; rotation turns a circle into one scalar root; a tangential fourth derivative decides its radial crossing | The fourth derivative on 731 equatorial boxes (two representations; a second implementation with 1,043 pieces) | A negative upper bound gives strict radial monotonicity; the circle from two endpoint signs; the full family assumes C1–C6 |
| Research 1-2 Triaxial ellipsoids | Centre second derivatives A_y, A_x and pole derivatives T_y, T_x | Surface integrals over boxes of shapes (MPFR, rational ledgers, independent checker) | Opposite face signs and a monotone direction give one arc; crossings by Poincaré–Miranda and a slope bound |

### 5.1　What to measure decided the result

The speed and certainty of GeoEnclosure were decided, before any computer, by the choice of what to measure. Five patterns appear in the records: ① divide out the known zeros and singularities first (in Worked Example 1, the naive version left 10 bands undecided after 470 s, while symmetry and factorization covered all 13 bands in 0.08 s; in Worked Example 4, differences divided by μ or (1 − 2μ) needed 572 tests where the naive version hit its cap of 67 million; in 5-2, the factor f/2 belonging to the fixed points was taken out with a mean-value integral, so that no interval containing zero is divided by); ② turn the question into signs (in 4-2, a determinant and principal minors made eigenvalues unnecessary); ③ change the variables (in 2-2, distance and direction gave a full run in about three minutes; in 4-1, the cosine and the sign of the sine; in Worked Example 3, the angle equation without the centre; in 5-1, the width, which turned the two-dimensional problem of chords meeting the wall at right angles into the stationary points of one function on a circle); ④ reduce the number of equations (in 3-1, three equations to one in temperature; in 5-2, the two angle equations of period two to one equation in one variable); ⑤ use monotonicity to reduce the points to test (in 4-3, two corners per cell; in Research 1-1, the existence of a circle to two endpoint signs). In Research 1-2, with the same numerical kernel, changing only the statement to be certified closed in minutes a proof that most of the computing time had not closed. It is like checking that a floor is level: one does not measure the height of every point, one chooses a spirit level.

**How to find it.** What to measure is the hardest part for a newcomer. Put these questions to your own problem in order. ① Can the conclusion be turned into a question about the sign of some quantity (a number, existence, an order, a type)? ② Where does something always vanish, or become singular, and can that be divided out first? ③ Does a change of variables make the range bounded and closed, or remove a period or a centre? ④ Can the number of equations be reduced? ⑤ Is something monotone, so that fewer points need testing? If nothing is found, look first with floating point at where the signs are not decided; the places that stay undecided are the clue to measuring something else. These questions can also be handed to an AI as they are, to think them through together; many of the quantities measured in this compendium were found in such dialogue.

### 5.2　Losses and failures worked as records

In Worked Example 2, the GeoEnclosure version as preregistered lost to the naive version. Because the losing version was kept and set beside the corrected one under the same conditions, the cause (enclosing two integrals separately before subtracting) could be narrowed to one. In Experiment 1-1, the disagreement between the two bundles found the first full run of the check bundle discarding the regular hexagon. In 1-4, the theorem on reflection symmetry ran out at N = 8, and one implementation of the check bundle stopped at a memory wall; where the work stopped was recorded with the reason. In 4-3, committing the comparison script after receiving the primary bundle's record was written into the note as a deviation from the design. In 5-2, the audit's opening of the sealed answer before the full runs, to compare the trials, was written into the note as a deviation. Kept rather than erased, losses and failures became material for correcting the next design.

### 5.3　Errors were found by each stage of checking, each of a different kind

As counted in the review of series 1 (1-5), the two-bundle comparison found a maker's error, the prepublication review a hole in the audit, the audit a mismatch between preregistration and code, and comparison with the OS logs an "abnormal termination with exit code 0". In series 4, reviews of three different kinds (rechecking the numbers, checking against the records, mathematics) each closed a different hole: checking against the records found a misstatement of the order of the full runs; the mathematical review pointed out the overstatement "the main model has no closed form", and the boundary formulas were also derived. In series 5, mathematical reviews gave the bound on the vertical orbit in 5-1 and turned a property written as an observation in 5-2 (at most one inverse-hyperbolic fixed point) into a proof for the whole square. No stage could replace another.

### 5.4　Where the tools did not reach

The naive versions reached their caps in Worked Examples 1, 3, 4 and 5 and for N = 7 to 9 in series 1, leaving thin parts and neighbourhoods of degeneracy unread. For N = 9 in series 1, the GeoEnclosure version restricted its search to reflection-symmetric solutions (the check bundle searched without that restriction), and whether the only central configuration is the regular nonagon was left open. Every map keeps a band of undecided cells where a boundary crosses. Finer cells make the band thinner but never remove it, as the research note's principle says: on a box that contains a true zero, the whole box cannot be shown strictly positive or strictly negative. Undecided cells also arise from coarse enclosures or the test budget, not only from true boundaries. The number of boxes grows exponentially with dimension. The cell maps in this compendium are of two-dimensional parameter planes. This differs from the dimension of the space searched for solutions: in series 1 the GeoEnclosure version reduced it by symmetry to at most four variables, and the implementations without the reflection assumption handled up to eight. This compendium does not compare GeoEnclosure with other tools (other interval-arithmetic tools or methods of validated numerics); the worked examples compare it only with a naive version of the same problem. No claim is made that it is faster or reaches further than other tools.

### 5.5　It applies across fields

The GeoEnclosure method applies across fields (the author, 2026-12-15); the worked examples and experiments here are examples of it.

| Field | Worked examples, experiments and research | What was examined |
|---|---|---|
| Celestial mechanics | Series 1 (N co-orbital satellites), Worked Example 1 (Lagrange points) | Numbers of equilibrium configurations |
| Structures | 2-1, 2-2 (two-bar truss) | Equilibrium shapes and their number |
| Astrophysics | 2-1 (lens of two galaxies), Worked Examples 2–5 (Roche limit, lens images, Roche lobes, black-hole shadow) | Numbers of images, positions of limits |
| Chemical engineering | 3-1 (cooled stirred tank) | Numbers of steady states |
| Molecules | 4-1 (conformations) | Minima, saddles, maxima |
| Quantum information | 4-2 (entanglement) | Regions of entanglement and CHSH violation |
| Quantum mechanics | 4-3 (stepped well) | Numbers of bound states |
| Geometry (shapes of ellipsoids) | Research 1-1, 1-2 (spheroids, triaxial ellipsoids) | Stationary points of the angle energy and the thresholds where they enter or leave |
| Classical mechanics (the skeleton of quantum chaos) | 5-1 (convex billiard), 5-2 (kicked rotor) | Numbers and types of bouncing-ball orbits; of fixed points and period-2 orbits |

Whatever the field, the procedure is the same: decide from known theory what to measure, enclose the values with interval arithmetic and read the signs, sort the whole parameter plane, without leaving a cell, into claimed, excluded and undecided, record it in a ledger, and check it with an independent bundle and, where there is one, a sealed answer. It is like building: whatever the type of building, the procedure of survey, drawings, inspection records and third-party inspection is the same.

It applies when the question can be turned into the signs of continuous quantities on boxes and the parameters are few (at present a two-dimensional plane). It is weak when the parameters grow and the number of cells grows exponentially, in problems dominated by probability or scatter in data, and when no good quantity to measure is found (in 2-2 a full run in about three minutes came only after changing what was measured). Both sides are written so that an AI reader can judge quickly whether its own problem fits.

### 5.6　Who decided what to measure

"However far AI advances, there are things that cannot be done without joint research by humans and AI" — this is a conviction the author holds about the relation between humans and AI in the research to come.

In these experiments, the first questions were asked by the human: which family to study; which range of the parameter plane to examine over its whole extent; what to use as the answer check; and where to stop the computation.

To answer those questions, AI proposed, one after another, the quantities used for the decisions and the ways of writing the equations. In 4-2, deciding entanglement was turned into reading the signs of a determinant and of principal minors, without computing eigenvalues. In 4-3, by seeing a monotonicity, the examination of a whole cell was reduced to computations at two corners of the cell.

Through this exchange, "what to measure, and how to check it" became clear. Reviews and corrections by other AIs then strengthened the argument. In 4-2 and 4-3, after the full runs, formulas for the boundaries of the main models were derived at the review stage.

### Closing

The encounter with GeoEnclosure was thaumazein (θαυμάζειν) — the wonder said to be the beginning of knowledge.

Its principle is very simple: decide what to measure, enclose the values in intervals, read the signs, and record each decision, one by one, in a ledger.

The software used as tools will be replaced with the times, and AI will go through generation after generation. Even so, this way of working does not change.

---

## 6　Corrections and additions (to the published records)

Published records are not given new versions; errors and omissions found after publication are reported together in this compendium (the author, 2026-12-16). In no item do the computations, bundles or results of the full runs change.

| # | Record | As published | Correction or addition |
|---|---|---|---|
| 1 | Experiments 1-1 and 1-2 (Version 1.0) | Eight omissions and misstatements found after publication | Listed in §11 of 1-5, "Corrections to 1-1 and 1-2 (Version 1.0)". In short: how to read the ratio (the effect of lowering the dimension is mixed with the effect of the fraction of the starting box that satisfies the ordering condition); the inclusion for class marks was stated the wrong way round (correctly: "the image of the box is contained in the certificate box of a root of some class"); the lemma is used for N ≥ 3; breakdowns of leaves and tests; the starting ranges and bisection rules of the check bundle; that the caps matched the preregistration; and a post-publication audit of the pruned parts (0 slabs that could not be checked) |
| 2 | Experiment 4-1 | "The angle operations of the package were used in full runs for the first time … with no defect found" (beta 0.3.0) | True at the time of 4-1. A later external software review found defects in 0.3.0, fixed in 0.3.1 and 0.3.2. Of the defects found in that review, the only one that makes an enclosure miss the true value was an overflow in fractions with fixed-width integer numerators and denominators. The audit examined the code of the published computations that used the package and recorded that no effect of this defect was found. The published results of 4-1 do not change |
| 3 | Title of Experiment 1-1 | The Zenodo title is "Experiment 1" | After the series were numbered it is called 1-1; the Zenodo title is not changed |
| 4 | Dates given with the DOIs | The date Zenodo displays (UTC) | It can differ by one day from the publication date in Japan (for example, 4-1 is shown as 2026-12-14 and was published on 2026-12-15 in Japan) |
| 5 | The sealed answers of Experiments 4-1 to 5-1 | Not reported in the notes as a deviation (the 4-1 note reported only the comparison) | The audit opened the seal before the full runs and compared trial cells. A deviation in procedure: the cell-by-cell answer did not reach the makers and no result changes. See "On item 5" below the table |

**On item 5 (handling of the sealed answers)**

- **What was done.** In each experiment from 4-1 to 5-2, the audit opened the sealed answer table on its own side before the full runs and compared it with the answer-check cells counted by the two bundles in their small trial runs. In every experiment there was no conflict and no overclaim.
- **What was not done.** Neither the cell-by-cell answer table nor the result of the comparison was given to the makers of either bundle (in 5-1, however, the audit wrote the two aggregate counts of the answer, cells counted and undecided, into the ruling record, and the primary maker saw them; the 5-1 note reports this in §8), and no request to the makers mentioned anything about the answer. Every correction made before the full runs came from errors found by reading the code, not from the comparison.
- **Why no effect on the full-run results is found.** In every experiment the SHA-256 of the answer table was recorded before the trial cells were compared, so any later change to the answer would be detected against the recorded hash. The comparison script was committed after the primary full run in 4-3 (reported as a deviation in the 4-3 note). No correction was requested and no run was stopped because of a comparison. The answer-check results reported in each note remain valid.
- **What was wrong.** The designs said the answer would not be opened until both full runs had ended. Not keeping to this, and not reporting it as a deviation in the notes before 5-2 (the 4-1 note reported only the comparison; the 4-2, 4-3 and 5-1 notes did not mention it), were errors. The error lies in the procedure of the record, not in the numerical results. The 5-2 note records it as a deviation in its §8.

That errors and omissions were found in published records afterwards is itself part of the record of this way of working.

---

## Appendix　GeoEnclosure software 1.0 (the software package, version number 0.3.2)

GeoEnclosure software 1.0 is the name under which version number 0.3.2 of the software package, used in the later experiments, is published with this compendium as GeoEnclosure 1.0. Its content is version 0.3.2 unchanged, the same that the records describe as computed with 0.3.2. Its main points follow. For details, the README, API.md and LEDGER_FORMAT.md shipped with the package are authoritative.

- **Contents.** Seven components: `box` (intervals and boxes), `enclose` (enclosing the values of expressions), `read` (reading signs), `krawczyk` (a test that exactly one root exists), `cover` (dividing a region and sorting it into claimed, excluded and undecided), `ledger` (writing the ledger) and `check` (rereading and checking a ledger).
- **Backends.** Arb (optional, python-flint 0.9.0) and a version using the Python standard library only; both enclose with outward rounding. Python 3.10 or later.
- **Operations.** + − × ÷, abs, sq, sqrtp, exp, logp, sin, cos, atan. No tan, general power or further special functions. Angles in radians.
- **Ledger.** JSON Lines; the writer emits format 0.3. The 0.3.2 verifier reads formats 0.1 (including the published ledgers of 2-2), 0.2 and 0.3 under their original rules. Every result is DIAGNOSTIC_ONLY; passing a check does not make it a proof.
- **What rereading checks.** `check` inspects the structure and accounting of a ledger and replays the observations of selected leaves; it does not rerun the original classifier. Check the argument of the classifier separately, and compare the ledger with its published SHA-256.
- **14 warnings and 7 cautions.** In short: always quote claimed, excluded and undecided together; commit the header and classifier before computing; never read undecided as evidence of no root; read other people's ledgers and scripts first and run them only in isolation; what to measure is the user's choice.
- **Self-test.** 60 tests: `python -m geoenclosure.selftest` (`--backend stdlib` for the standard library alone).
- **History.** The beta 0.3.0 was given an external software review, and the defects found were fixed in 0.3.1 and 0.3.2. Of these, the only one that makes an enclosure miss the true value was an overflow in fractions with fixed-width integer numerators and denominators. The audit examined the code of the published computations that used the package and recorded that no effect of this defect was found.
- **Obtaining and checking.** From the ZIP included in the Zenodo record of this compendium (`GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`), and from the GitHub repository (cotaxxxx/GeoEnclosure), at the commit tagged `software-1.0`. The package has no DOI of its own; it is identified by the DOI of this compendium. The SHA-256 of the ZIP is `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596` (275,411 bytes); comparing a copy with this value shows whether it has been altered.
- **Contact.** GitHub Issues.
- **No warranty.** The package and documents come as is, without warranty. Whoever uses the output is responsible for checking it.
- **Licences.** Code MIT; documents CC BY 4.0.

---

## Roles and use of AI

Decisions and responsibility rest with the author (Katsushi Furuta). The work was divided among several AIs.

- **Software package and primary bundles of the experiments**: ChatGPT (OpenAI), under the author's direction.
- **Primary bundles of Worked Examples 1–5**: Claude Code (Anthropic).
- **Check bundles**: a separate maker who did not see the primary bundle; ChatGPT (OpenAI) for Worked Examples 1–5, Muse (Meta) for the experiments. The "Use of AI" section of each record is authoritative for roles and conditions of independence.
- **Full runs on the research PC**: a separate ChatGPT (OpenAI) conversation.
- **External software review**: Codex (OpenAI).
- **Design, audit, comparison, drafts of the notes and of this compendium**: Claude (Anthropic).
- **Research 1-1 and 1-2**: makers and reviewers as stated in the AI-use disclosure of each paper.
- **Reviews of the series-4 and series-5 notes**: Muse (Meta), Claude Code (Anthropic), Codex (OpenAI); for 5-1 and 5-2 also the ChatGPT (OpenAI) conversation that built the primary bundle, and for 5-2 Gemini (Google).
