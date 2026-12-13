# GeoEnclosure Experiment 2-1: Two Bars in a Shallow Arch and a Gravitational Lens Made of Two Galaxies Obey Equations of the Same Form
## The number of equilibria was checked with interval arithmetic for each load cell. Revising the shared search and certification rules cut the undecided cells to about one fifth under the same caps

2026-12-13 · DAYBREAK · Version 1.0 (the Japanese text is authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Worked Examples 1–5 (doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180)
- Experiments 1-1 to 1-5 (the coorbital satellite series; the review 1-5 is doi:10.5281/zenodo.25119593)

## Summary

This note is an experiment with GeoEnclosure. GeoEnclosure is a tool built from existing theory, with three steps:

1. **Decide what to measure.**
2. **Enclose the values** (split the range into boxes and enclose them with interval arithmetic).
3. **Read the signs** (decide which boxes contain no solution and which contain one, and record every decision in a ledger).

After the coorbital satellite series (1-1 to 1-5), the second series takes a problem from structural mechanics. The aim is not to prove the number of equilibria. It is to measure which parts of the design help, and by how much. The evidence grade is DIAGNOSTIC_ONLY (a diagnosis by interval arithmetic, not a claim of proof).

Terms: a **bundle** is the set of preregistration, run code, reader (the procedure that re-reads the ledger) and so on. The primary bundle kept its whole search tree in the ledger; the check bundle kept a record per cell. No search was given a list of candidate solutions (but the rematch was told how the first round stopped, and the maker of the check bundle saw the count of one cell in advance; §6, §11). Equilibria are counted one by one by position, stable or not.

**The test problem.** Two bars form a shallow arch, and a load acts at the apex (the von Mises truss).
- The supports are at (−1, 0) and (1, 0); the height of the arch is 1/5.
- Each bar is a spring whose force is proportional to its change in length, with spring constant 1 and natural length √(26/25).
- The apex moves both horizontally and vertically (2 degrees of freedom).
- As the direction and size of the load P = (Px, Py) vary, we count how many equilibria there are.

There are two counting ranges. Each splits its load rectangle into 64 × 64 = 4,096 cells. A cell is counted only if "there are exactly k equilibria for every load in the cell" was confirmed; otherwise it is "undecided".

| Range | Loads | Equilibria counted | Role |
|---|---|---|---|
| (1) physical range | \|Px\| ≤ 3/10, \|Py\| ≤ 3/400 | both bars within ±20% of their natural length | check against a known answer (the classical snap-through; 1 or 3 away from the fold) |
| (2) whole plane | \|Px\|, \|Py\| ≤ 3/2 | all, except the supports themselves | cell-by-cell interval checks not previously confirmed |

**Results.** Number of decided cells (out of 4,096).

| Track | (1) physical range | (2) whole plane |
|---|---|---|
| Primary bundle, first round (same for the three settings) | 2,820 (undecided 1,276) | 1,624 (undecided 2,472) |
| Check bundle, implementation 1 | 3,506 (undecided 590) | 2,148 (undecided 1,948) |
| Check bundle, implementation 2 | 3,700 (undecided 396) | 1,834 (undecided 2,262) |
| Primary bundle, rematch (three settings) | **3,860 (undecided 236)** | **3,554–3,565 (undecided 531–542)** |

- When more than one track assigned a count to the same cell, the counts disagreed in **0** cells (the tracks are one representative of the first round, the three settings of the rematch and the two implementations of the check bundle; they are not claimed to be independent).
- The counts assigned to whole cells were 1 or 3 in (1), and 1, 2 or 4 in (2).
- Cells decided by no track: 236 in (1), 530 in (2).
- Figure 1 (`figure_2_1_en.png`) shows the maps of the GeoEnclosure setting of the primary bundle in the first round and the rematch, with a sketch of the model.

**What we found.**
1. **Narrowing the starting range reduced the decisions in both rounds and both ranges. The effect of changing the force enclosure depended on what was counted and how.**
   - On the cells counted by all three settings, narrowing the range cut the number of decisions to about 1/2.4 in (1) and 1/1.9 in (2). The effect was of the same size in the first round and the rematch, on each round's common cells.
   - On top of the narrowed range, changing the force enclosure made a difference within 1% in both ranges on the cells counted by all three settings in the rematch. On the common cells of (2) in the first round it reduced the decisions by about 24%.
   - Counted over all cells including the undecided ones, the decisions in (1) in fact increased (§8).
   - The changed force enclosure combines the elliptic formula and the direction formula; the effect of the elliptic formula alone was not measured.
2. **The three settings of the first round stopped in the same cells, and revising the shared rules resolved most of them.**
   - The three settings of the first round, though their setups differ, left exactly the same cells undecided.
   - Reading the ledger of representative cases showed weaknesses in how root candidates were made and in certification near the supports.
   - In the rematch, which revised the search and certification rules shared by the three settings, the undecided cells fell under the same caps from 1,276 to 236 in (1) and from 2,472 to 531–542 in (2). In (2), a change that measures near the supports by distance and direction was made at the same time, so the contributions of the changes were not separated.
3. **A note for researchers: these equilibrium equations have the same form as the equation of a gravitational lens made of two galaxies (§9).**
   - The "circle across which equilibria increase one at a time", seen in (2), corresponds to what lensing theory calls a "pseudo-caustic".
4. **There were two kinds of undecided cell.** At zero load there are 5 equilibria, and the 4 cells around the origin contain loads with 3, 4 and 5 equilibria (a hand calculation after the fact, §9). These 4 cells have no single count valid for the whole cell. Among the undecided cells of the first round, some could be given a single count once the rules were revised, and some cannot be given one because the count changes within the cell.

**Failures and stopping points are included.** Seven items are collected in §11. Undecided cells in the computation, a stop when reading after a measurement, stops before the production runs, and contact with prior information are written separately.

## 1　The problem and its place

**Model.** Let the apex be p = (x, y) and the supports A = (−1, 0), B = (1, 0). Let the bar lengths be r = |p − A| and s = |p − B|, and the natural length L₀ = √(26/25). The potential energy is

V(p) = ½(r − L₀)² + ½(s − L₀)² − P·p.

Equilibrium is ∇V = 0, which is equivalent to

F(p) = 2p − L₀(e_A + e_B) = P,

where e_A and e_B are the unit vectors from the supports to the apex. Once the apex position is chosen, the load that holds it there follows directly from the formula. Counting equilibria is the same as counting apex positions that produce the load P.

**Singular points.** At a support itself (bar length 0), the direction of the force is not defined. This plays the role of a "collision" in the coorbital satellite problem; it is not counted as an equilibrium.

**Place of this problem.**
- It was chosen to answer with numbers the question left by the coorbital satellite series, "which parts of the design helped, and by how much" (question 3 of the review 1-5).
- It is a classical model in mechanics; (1) corresponds to the textbook snap-through. Under the length condition of (1), every equilibrium with zero horizontal load lies on x = 0, and there are 3 equilibria when the vertical load lies between the two extremal values ±2(L₀^{2/3} − 1)^{3/2} ≈ ±0.00302, 1 outside them, and 2 exactly at them.
- (2) has been studied algebraically in work on planar two-spring mechanisms (Pigoski & Duffy 1995; Hines et al. 1996, 1998). We did not find a map in which the count was checked per load cell with interval arithmetic.

**Roles.**

| Role | Assigned to |
|---|---|
| Maker of the primary bundle (derivation and reproduction code, first round and rematch) | ChatGPT (OpenAI) |
| Maker of the check bundle (built without seeing the primary bundle) | Muse (Meta) |
| Runs on the research PC and registration | a separate ChatGPT conversation |
| Audit and drafting of this note | Claude (Anthropic) |
| Decisions | the author |

## 2　The paper part: existing theory and how it was tailored

| Component | Content | Used in |
|---|---|---|
| Starting range | \|p_j\| ≤ \|P_j\|/2 + L₀ (components of unit vectors are at most 1) | all bundles |
| Support hole | for a support C and H = (2 − L₀)C, \|p − C\| ≥ ½·\|\|P − H\| − L₀\| | all settings of the primary bundle |
| Force in elliptic coordinates | with t = (r + s)/2, v = (r − s)/2: Fx = 2x[1 − L₀(t² − 1)/(t·rs)], Fy = 2y[1 − L₀t/(rs)] | GeoEnclosure setting of the primary bundle |
| Narrowing in (1) | the ±20% length condition gives \|x\| < 1/4, \|y\| < 1/2; the sign of the horizontal load fixes the side of x | domain-only and GeoEnclosure settings of the primary bundle |
| Krawczyk method over a whole cell | the load enters as an interval; a unique zero is certified for every load in the cell | all bundles |
| Signs on opposite faces (rematch) | for a nonsingular approximate inverse M, if the components of M(F − P) have strictly opposite signs on the lower and upper faces of each axis for all loads, there is a zero inside (Poincaré–Miranda form). Uniqueness is checked by nonsingularity of every matrix in the interval Jacobian over the box, or by contraction | rematch of the primary bundle |
| Local coordinates at a support (rematch) | p = C + ρ·u(τ) (ρ the distance from the support, τ the tangent of the half angle of the direction). The factor 1/ρ disappears from the formulas. Even where the formulas are extended past ρ = 0, certified roots are confirmed to have ρ > 0 | rematch of the primary bundle |
| Rewriting near a support | rewrite as (L₀ − r)u = g(p) and certify in a form that is smooth at the support | check bundle |

**On the support hole.** Very close to a support, F is approximately H − L₀·(direction of the apex seen from the support). So an equilibrium can touch the support only when the load P lies on the circle with centre H and radius L₀. The bound holds by its derivation. In the audit's sampling of 200,000 points in the plane it was sharp, close to equality. This circle is the "pseudo-caustic" of §9.

## 3　The three settings of the primary bundle

Three settings were built that differ only in the setup. In all three, the search tree is in Cartesian coordinates, and the point force and derivatives, certification conditions, interval arithmetic (outward rounding), bisection rule and caps (8,191 decisions and depth 32 per cell) are the same. One decision is the whole processing of one position box taken from the search tree (including the case where no support bound is available at the start). It is not the number of Newton updates.

| Setting | Starting search range | Force enclosure used to exclude position boxes |
|---|---|---|
| Naive | one box common to the whole load rectangle | sum of "stretch × direction" per bar |
| Domain-only | a box narrowed per cell | same as naive |
| GeoEnclosure | same as domain-only | enclosed both by the elliptic formula and the direction formula, using their intersection |

- The domain-only setting was added before the production run by the Judge's ruling, after the first audit pointed out that the GeoEnclosure setting introduced two changes at once; it separates their effects.
- The difference naive → domain-only is read as the effect of (a) "narrowing the range", and domain-only → GeoEnclosure as that of (b) "changing the measurement". (b) is "an addition on top of (a)".

## 4　Results of the primary bundle: first round

The three settings × two ranges were run once on the research PC (32.4 s elapsed in total, including the readers).

| Range | Counted cells | By k | Undecided |
|---|---:|---|---|
| (1) | 2,820 | 1: 1,340; 3: 1,480 | 1,276 (depth cap; in the domain-only setting 4, in the GeoEnclosure setting 26 hit the decision cap) |
| (2) | 1,624 | 1: 1,612; 2: 12 | 2,472 (224 stopped at the start by rule because no positive bound on the distance to a support was available; 2,248 at the depth cap) |

- In the three settings, both the counted and the undecided cells were exactly the same.
- **How it stopped (the audit read the ledger of representative cases).**
  - The undecided cells in (1) formed a thick band between the cells with 3 and those with 1. For example, in cell (32, 40) of the naive setting, the leaf where it stopped was a box about 3×10⁻⁵ wide, at depth 32, next to the valley-shaped equilibrium. No certificate had been accepted in that cell (of the 1,276 undecided cells of the naive setting, 494 had 0 accepted certificates; the number accepted along the way says nothing about the count).
    - Where the vertical stiffness is small, the equilibrium moves by a few × 10⁻³ as the load moves within the cell. The set of zeros over the whole cell is much larger than a deep box.
    - The rule for making root candidates was "run Newton from the midpoint of the box, and discard the candidate if it leaves the neighbourhood of the box". So candidates from small boxes were discarded, and splitting continued down to the depth cap.
  - Most undecided cells in (2) lay inside the circles around the supports. For example, in cell (48, 40) of the naive setting, the leaf where it stopped lay next to an equilibrium in which one bar is squashed to within about 0.07 of the support. Near a support the direction of the force changes like the inverse of the distance, and the Krawczyk method in Cartesian coordinates does not contract.

## 5　The check bundle

A different maker built it without seeing the primary bundle. It contains two implementations.

| Implementation | Variables | Bisection | Features |
|---|---|---|---|
| Implementation 1 | Cartesian coordinates of the apex | bisect the longest edge | certifies by inflating boxes (ε-inflation); near a support, certifies in the rewritten form |
| Implementation 2 | rescaled coordinates (2x, y/2) | bisect the direction with the largest contribution | same (code not shared with implementation 1) |

It was run once on the research PC (7 min 47 s elapsed for the four searches and the comparison together; one decision weighs differently in each implementation, so decision counts are not compared with the primary bundle).

| Range | Implementation | Counted cells | By k | Undecided |
|---|---|---:|---|---:|
| (1) | 1 | 3,506 | 1: 1,336; 3: 2,170 | 590 |
| (1) | 2 | 3,700 | 1: 1,336; 3: 2,364 | 396 |
| (2) | 1 | 2,148 | 1: 1,612; 2: 536 | 1,948 |
| (2) | 2 | 1,834 | 1: 1,572; 2: 262 | 2,262 |

- Between the two implementations, the counts disagreed in 0 cells.
- The check bundle counted most of the band in (1) where the first round of the primary bundle stopped, and part of the inside of the circles in (2). That is, a different implementation with inflating certification and the rewriting near the supports counted beyond the hard spots of the first round.

## 6　The rematch of the primary bundle

After the first-round results were adopted, the same maker was asked for a rematch.
- It was told only how the first round stopped, as the audit read it from representative cases in the ledger. The code, design and results of the check bundle were not shown.
- The first round already estimated the motion of the zero over the whole cell and used a box that certifies the zero and an expanded box that confirms uniqueness. In the rematch the following rules were revised, in common for the three settings.
  - (i) The condition that discards a Newton candidate by its distance from the small box being searched was removed and replaced by a wide guard per coordinate (±4 on each axis). The rule that enlarges all axes by the same factor was changed to enlarge only the axes that need it. Besides the Krawczyk method, existence by the signs on opposite faces and uniqueness by an injectivity check were added.
  - (ii) Only near the supports in (2) (within distance 3/4), exclusion by the length of the short bar and local certification in distance and direction coordinates (\|ρ\| ≤ 1, \|τ\| ≤ 7/8) were added. This local rule is not used in (1).
  - In (2) the two changes were made together, so no experiment measured their contributions separately.
- The model, ranges, cells, caps and arithmetic are the same as in the first round. It proceeded in the order preregistration → code → artificial tests → entry check, and was run once on the research PC (28.2 s elapsed including the readers).

| Range | Setting | Counted cells | By k | Undecided |
|---|---|---:|---|---:|
| (1) | same for the three | 3,860 | 1: 1,340; 3: 2,520 | 236 |
| (2) | naive | 3,565 | 1: 1,612; 2: 1,929; 4: 24 | 531 |
| (2) | domain-only and GeoEnclosure | 3,554 | 1: 1,612; 2: 1,918; 4: 24 | 542 |

- The rematch recounted every cell counted in the first round and newly decided 1,040 cells in (1) and 1,930–1,941 cells in (2).
- The remaining undecided cells in (1) form only a thin band seen along the snap-through load (the fold). It is not shown that every grey cell actually contains the fold.
- In (2), cells with **4** equilibria were confirmed for the first time (24 cells, horizontal load about ±0.85 to ±1.0, vertical load near 0).
- The remaining undecided cells in (2) are the cells touching the support circles (224 cells; no positive bound on the distance to a support was available, so they stopped at the start by the preregistered rule; solutions on a support itself are not counted), the neighbourhood of the line of zero vertical load, and the surroundings of the cells with 4.
- In (2), 3,553 cells were counted by all three settings. In addition, 12 cells were counted only by the naive setting (near the edges of the horizontal load), and 1 cell (cell (5, 28)) was counted by both the domain-only and the GeoEnclosure settings while the naive setting left it undecided. All 13 of these cells were assigned 2. On balance the naive setting counted 11 cells more. The settings with a narrowed range hit the depth cap in those 12 cells. This is probably because a different starting box shifts the bisection positions, but it was not checked.

## 7　Audit and cross-checks

- **Cross-checks between tracks.** The first round of the primary bundle (the three settings give the same map), the three settings of the rematch and the two implementations of the check bundle were compared cell by cell. When more than one track assigned a count to the same cell, the counts disagreed in 0 cells. The number of decided cells differs from track to track.
- **The audit's own floating-point check.** Five loads were taken from each counted cell, and the audit's code recounted the equilibria with Newton's method. Disagreements with the bundle's k: 0. This is a spot check, not a proof.

| Target | Points in (1) | Points in (2) | Disagreements |
|---|---:|---:|---:|
| Cells counted in the first round | 14,100 | 8,120 | 0 |
| Cells undecided in the first round and counted by the check bundle | 4,420 | 2,660 | 0 |
| Cells newly counted in the rematch (counted by any of the three settings; 1,942 cells in (2); including the cells with 4) | 5,200 | 9,710 | 0 |

- The targets of the three rows partly overlap. Do not add them up as a number of distinct points.
- **Readers.** In the six pairs per round of the primary bundle (twelve in total), the result of the reader re-reading the ledger (state, k, number of decisions) agreed with the search in every cell. The reader is not an independent implementation that replays the Newton paths. It is an internal check that re-examines the exclusions, certifications and coverings in the ledger with the shared arithmetic. Independent checking is the role of the check bundle.
- **Checks of the derivations.** The support hole, the elliptic formula, the narrowing in (1), the enclosures of derivatives, the signs on opposite faces, and the local coordinates at a support with the exclusion of their extension were followed by hand by the audit.

## 8　Effects of the design

The decisions were compared in two tallies. One counts only the cells counted by all three settings in each round, comparing the weight of the same work. The other counts all 4,096 cells including the undecided ones; this is the total number of decisions specified by the preregistration. In an undecided cell the search stops at the first unresolved leaf, so how far it goes before stopping differs between settings. The decisions spent before the stop still cost something.

**Cells counted by all three settings** (ratios: (a) naive ÷ domain-only, (b) domain-only ÷ GeoEnclosure; above 1 means the latter needs fewer decisions)

| | Cells | Naive | Domain-only | GeoEnclosure | (a) narrowing | (b) added measurement |
|---|---:|---:|---:|---:|---:|---:|
| First round (1) | 2,820 | 511,468 | 211,308 | 209,380 | 2.42× | 1.01× |
| First round (2) | 1,624 | 221,708 | 120,004 | 90,748 | 1.85× | 1.32× |
| Rematch (1) | 3,860 | 689,830 | 281,612 | 279,108 | 2.45× | 1.01× |
| Rematch (2) | 3,553 | 459,319 | 245,247 | 246,677 | 1.87× | 0.99× |

**All cells including undecided ones (4,096 cells)**

| | Naive | Domain-only | GeoEnclosure | (a) | (b) |
|---|---:|---:|---:|---:|---:|
| First round (1) | 812,824 | 744,193 | 1,557,038 | 1.09× | 0.48× |
| First round (2) | 730,211 | 617,196 | 453,889 | 1.18× | 1.36× |
| Rematch (1) | 778,523 | 474,589 | 740,228 | 1.64× | 0.64× |
| Rematch (2) | 537,653 | 314,752 | 323,727 | 1.71× | 0.97× |

- **(a) Narrowing the range**: on the common cells, it helped by about the same factor in the first round and in the rematch (an observation on each round's common cells; the sets of cells differ between rounds). It also reduced the decisions over all cells.
- **(b) Changing the force enclosure**: in (1), switching from the domain-only to the GeoEnclosure setting reduced the decisions by about 1% in both rounds on the cells counted by all three settings. But the decisions spent in undecided cells increased by 814,773 in the first round and 268,143 in the rematch, so the decisions over all cells became about 2.1× and 1.6× respectively. Among the undecided cells of (1), there were 0 cells in either round where the maximum depth of the GeoEnclosure setting exceeded that of the domain-only setting. Where in the tree and why the work increased cannot be decided from the decision counts and maximum depths alone. On the common cells of (2), the decisions fell by about 24% in the first round and rose by about 0.6% in the rematch. The effect of the elliptic formula alone added to the naive setting was not measured (§3).
- **Search and certification rules**: from the first round to the rematch, the undecided cells fell to about 1/5.4 in (1) and 1/4.6–1/4.7 in (2). In the first round, changing the setup (the three settings) did not change the undecided cells; revising the shared rules moved them a lot.
- In the coorbital satellite series, changing the variables also changed the shape of the starting range, so the two effects could not be separated (correction item 1 of 1-5). Here, with three settings side by side and the first round beside the rematch, the effects of range, measurement and process could be read separately.

## 9　A note for researchers: the truss and a gravitational lens made of two galaxies

Dividing the equilibrium equation by 2 gives

P/2 = p − (L₀/2)·e_A − (L₀/2)·e_B.

This has the same form as the equation of a gravitational lens made of two galaxies modelled as singular isothermal spheres (SIS):

β = θ − E₁·(θ − x₁)/|θ − x₁| − E₂·(θ − x₂)/|θ − x₂|.

Reading half the load as the source position β, the apex as the image position θ, the supports as the galaxy centres x₁, x₂, and setting E₁ = E₂ = L₀/2, the two coincide.
- Split the force of the two springs into a part proportional to the length and a part proportional to the natural length. In the equilibrium equation the first parts add up to 2p. The second parts leave two terms of fixed size (L₀) whose direction alone changes. The deflection angle of an SIS galaxy likewise has fixed size and changing direction. Because these fixed-strength terms match, the equations are the same.
- Conditions for comparing like with like: the two SIS lie in the same lens plane, there is no external shear, and images at the centres themselves are not counted. In (2) all configurations correspond; in (1) only the part selected by bar length is concerned.
- The singular isothermal sphere lens considered here has a "pseudo-caustic". Crossing it where it meets no other boundary, an image is added or removed, and the new image is born at the central singularity (Evans & Wilkinson). At an ordinary fold they change two at a time; that is the difference.
- For two galaxies, the pseudo-caustic around each galaxy is a circle (Shin & Evans). Putting the values of this problem into its centre and radius and converting back to loads gives exactly the "support hole" circle of §2 (centre (2 − L₀)C, radius L₀).
- With the values of this problem, however, the two circles overlap (E₁ + E₂ = L₀ > 1, half the separation of the supports). In the classification of Shin & Evans this is past the first metamorphosis, where the two astroids have merged into a caustic with six cusps. The circles alone do not determine the count. Sorting the cells of the rematch (GeoEnclosure setting) by their position relative to the circles gives the following (an after-the-fact tally).

| Position of the cell relative to the circles | 1 | 2 | 4 | Undecided |
|---|---:|---:|---:|---:|
| outside both circles | 1,612 | 0 | 0 | 0 |
| inside one circle, outside the other | 0 | 1,918 | 24 | 318 |
| touching at least one circle | 0 | 0 | 0 | 224 |

  - Among counted cells, every cell outside both circles has 1, and every cell inside one circle and outside the other has 2 or 4 (318 undecided cells remain in the latter). The cells with 4 appear to lie inside the caustic. The reason for the change across the circles comes from the literature; this table only shows that the cells agree with it.
  - The 224 cells touching a circle are the cells that stopped at the start by rule. The grey of the map is not taken as an independent check of the circles.
  - On this grid no cell lies entirely inside the overlap of the two circles.
- Moreover, with the dimensionless arrival-time function (Fermat potential) T(p; β) = \|p − β\|²/2 − (L₀/2)(r + s), we have V(p) = 2T(p; P/2) + c(P), where c(P) does not depend on position. The tangent stiffness matrix of the truss, K = ∇²V, is twice the Jacobian J of the lens map p ↦ β, so det K = 4 det J. At regular points, defining the signed magnification of each image as μ = 1/det J gives det K = 4/μ (for example, at zero load and p = (0, 0), K = diag(2, 2 − 2L₀) and the determinant is negative; with the positive magnification as a brightness factor, \|det K\| = 4/\|μ\|). Positions where the stiffness matrix has a zero eigenvalue correspond to the critical curves in the lens plane, and half the load there to the caustics in the source plane. At an ordinary fold (the snap-through) one eigenvalue becomes 0. Stable equilibria at a minimum of the energy correspond to images at a minimum of the arrival time. The pseudo-caustic circle comes from the singularity at the support and arises by a different mechanism from the image of an ordinary critical curve. All of this can be checked by rewriting the equations (the audit also checked it numerically by sampling).

**To astronomers.** Build a shallow arch from two springs on a desk, and you may be able to check by hand how the stable equilibria (images at a minimum of the arrival time) appear and disappear.

**To structural engineers.** The number of equilibria of the truss, and the boundaries where they are born and vanish, may already have been studied in the theory of lenses.

**Points not confirmed.**
- The correspondence of the two equations follows from rewriting them. We found no literature stating it, but we do not claim priority.
- The maximum counts do not agree. For two galaxies in the singular case, 1 to 5 images are reported (Shin & Evans). For planar two-spring mechanisms, there is a report of deriving a sextic and obtaining six real solutions for the point of application of the force (abstract of Pigoski & Duffy).
  - Even with different spring constants k₁, k₂ or natural lengths L₁, L₂, setting K = k₁ + k₂, β = (P + k₁A + k₂B)/K and E_i = k_iL_i/K gives an equation of the same kind. No term corresponding to external shear appears.
  - The definition of the six-solution example, the treatment of the sign of bar length, and substitution into the original force equation were not checked. The discrepancy between the sources is left open.
- The largest count assigned to a whole closed cell in (2) is 4, in 24 cells of the rematch (16 of them touch the line of zero vertical load).

**Hand calculation after the fact: 5 at zero load, and no single count in the 4 cells at the origin.** The following was solved by hand from the original equations after the production runs, and the audit also checked it with its own numerics. It is not mixed into the cell tallies.
- At zero load the equilibria are (0, 0), (0, ±1/5) and (±L₀, 0), five in all. In the two outer ones one bar is short, L₀ − 1 ≈ 0.0198, so they are not in (1).
- Each of the 4 cells in (2) with a corner at the origin (side 3/64) contains the origin (5 equilibria) and the two corners on the axes with the signs of that cell, (±3/64, 0) (4) and (0, ±3/64) (3). None of these cells has a single correct k for the whole cell. These 4 cells were undecided in every track.
- So among the undecided cells of the first round, some could be given a single count once the rules were revised, and some cannot be given one because the count changes within the cell. The 4 central cells, too, stopped at the start by rule. Raising the caps cannot give a single k to the latter. The other grey cells have not been sorted into either kind.
- The largest count realized at a single point cannot be determined from the records of whole cells.

## 10　What this problem shows and does not show

**Shows.**
- When more than one track assigned a count to the same cell, the counts did not disagree, and they agreed with the audit's spot checks.
- The effects of the design could be measured separately for range, measurement and rules. For this problem, these caps, these rules and this grid (64 × 64 closed cells, stopping at the first unresolved leaf), narrowing the starting range reduced the decisions in both rounds and both ranges. The effect of changing the force enclosure depended on what was counted and how, and was within 1% on the common cells of the rematch. One decision does not have a constant weight.
- The cells where the first round stopped were the same in the three settings, and the weaknesses could be read from representative cases in the ledger. Revising the shared rules got past most of them.
- Among the undecided cells of the first round, some could be given a single count once the rules were revised, and some cannot because the count changes within the cell (example: the 4 cells at the origin).

**Does not show.**
- A proof of the number of equilibria. It is a diagnosis that assumes the outward rounding of the interval arithmetic, the implementation and the ledger.
- The number of equilibria inside undecided cells, or whether the count really changes there. This cannot be said from the ledger alone (the 4 cells at the origin were shown separately by the hand calculation).
- A safety assessment for structural design. The springs here are an ideal model with force proportional to the change in length; neither buckling nor yielding of the bars is included.
- The general conclusion that "the elliptic formula is useless". It is a measurement for this problem, these caps and these rules.

## 11　Record of deviations, failures and stopping points

| Item | What happened | How it was handled |
|---|---|---|
| 1. Undecided band in the first round | The three settings left the same cells undecided. From representative leaves, weaknesses were found in the rule for root candidates and in certification near the supports | Adopted (recorded as the first round). A rematch with revised shared rules was preregistered separately |
| 2. Stop when reading the entry record (first round) | The measurement was done once, but the reader of the record (Python's Fraction) could not parse the notation `2^-14` and stopped | The measurement was not repeated; one line was fixed and the saved record was re-read. Both the stop and the re-read were recorded and adopted |
| 3. Stop in the operator's procedure | Before the production run, a device-information step that the operator had added (`systemd --version`) failed and stopped. Production runs: 0 | Changed to `systemd-run --version`; after a ruling to resume, the production run was done once |
| 4. The check-bundle maker saw one cell's count | In a prototype before preregistration, it tried 5 cells of the production grid and saw the count of 1 corner cell in (2). The maker disclosed this itself | Accepted as disclosed. That cell was also recounted by the bundle's code |
| 5. Floating-point enclosure (check bundle) | The force at the centre was computed in floating point and only slightly widened afterwards. Near x ≈ 0 the enclosure might have been insufficient (no wrong count was produced) | Changed to interval evaluation before production (fix1). The artificial-test results were the same as before the fix |
| 6. Environment of the research PC | The check before start-up found no numpy in the usual Python. Production runs: 0 | After a ruling, run in the existing isolated environment (Python 3.12.16, NumPy 2.3.5) approved retroactively the day before. Nothing new was installed |
| 7. Stop in the smoke test (rematch) | For an endpoint d near 0 produced by rounding an axis outward, an unnecessary extremum candidate 2/(3√3 d) was evaluated first, overflowed and stopped as an invalid interval (a stop on the safe side) | Fixed before the entry check to evaluate it only when the critical point can lie on the edge. This stop did not occur in the first-round production run |

In addition, the check bundle revised part of its preregistration during its artificial tests (it replaced a rotation of coordinates by rescaling, added the centred form to the Jacobian, and changed the minimum width from 2⁻¹³ to 2⁻¹⁰). All of this was before production and is recorded with the reasons.

## 12　Reproduction

| Bundle | Location | SHA-256 |
|---|---|---|
| Primary bundle, first round (three settings) | GeoEnclosure branch `astra/truss-2-1-20261213` @ 95a664c | `truss-2-1-primary.tar.gz`: `52b177dbbac7614cb7c5f3420e62324c1e968e1beb2145ee53368afa09982208` |
| First-round results | `dig/truss-2-1-primary-result-20261213` @ a71642d | — |
| Check bundle (fix1) | `muse/truss-2-1-check-20261213` @ 2ef006a | `truss-2-1-check-20261213-fix1.zip`: `851a0631a74e9d1017b9443f941ca7e56188f621d0b56eba3e0ee403c29f351a` |
| Primary bundle, rematch | `astra/truss-2-1-v2-20261213` @ 132c3cf | `truss-2-1-v2-primary.tar.gz`: `ce6a7031f10a3f65f96cbcf1818072d13d460090f6cae94cd25545d694c196f5` |
| Rematch results | `dig/truss-2-1-v2-result-20261213` @ 5ff4905 | — |

- Research PC: Ryzen 9 9900X, 29 GiB memory, Ubuntu. Every production run had a memory limit of 8 GiB and no swap. Peak resident memory was at most 95 MiB.
- The audit's check scripts and outputs are in the process-record repository (experimental-mathematics-ai-collaboration), `docs/truss_20261213/chat_checks/`.

## Use of AI

- The primary bundle (derivation and reproduction code, first round and rematch) was made by ChatGPT (OpenAI) under the author's direction.
- The check bundle was made by Muse (Meta) without seeing the primary bundle.
- Runs on the research PC and registration were done by a separate ChatGPT conversation.
- The audit and the draft of this note were done by Claude (Anthropic).
- The choice of topic and range, the decisions on adoption, and responsibility for the content lie with the author.

## References

- T. M. Pigoski, J. Duffy, An inverse force analysis of a planar two-spring system, *ASME Journal of Mechanical Design* 117(4) (1995) 548–553, doi:10.1115/1.2826717.
- R. Hines, J. Duffy, E. J. F. Primrose, Inverse analysis of a planar two-spring system, *Journal of Robotic Systems* 13(10) (1996) 679–684.
- R. Hines, D. Marsh, J. Duffy, Catastrophe analysis of the planar two-spring mechanism, *International Journal of Robotics Research* 17(1) (1998) 89–101, doi:10.1177/027836499801700108.
- L. Kwasniewski, Complete equilibrium paths for Mises trusses, *International Journal of Non-Linear Mechanics* 44(1) (2009) 19–26, doi:10.1016/j.ijnonlinmec.2008.08.011.
- Zs. Gáspár, G. Domokos, I. Szeberényi, A parallel algorithm for the global computation of elastic bar structures, *Computer Assisted Methods in Engineering and Science* 4(1) (1997) 55–68 (a global computation method; not compared here).
- N. W. Evans, M. I. Wilkinson, Lens models with density cusps, *Monthly Notices of the Royal Astronomical Society* 296 (1998) 800, arXiv:astro-ph/9712087.
- E. M. Shin, N. W. Evans, Lensing by binary galaxies modelled as isothermal spheres, *Monthly Notices of the Royal Astronomical Society* (2008), arXiv:0804.3743 (§§4.1–4.3).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 3* (number of images of a gravitational lens), Zenodo, 2026. doi:10.5281/zenodo.25046672.
- K. Furuta, *GeoEnclosure Experiment 1-5*, Zenodo, 2026. doi:10.5281/zenodo.25119593.
