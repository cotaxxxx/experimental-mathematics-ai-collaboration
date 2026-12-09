# GeoEnclosure Worked Example 3: The Side That Removed the Centre from the Equation Won
## Counting the images of a gravitational lens: the GeoEnclosure version covered the range in 563,852 tests; the naive version used all 67,108,864 tests and still left boxes undecided

2026-12-10 · DAYBREAK · Version 1.0 · English translation; the Japanese text is the original.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note, doi:10.5281/zenodo.24421364; Worked Example 1 (Lagrange points), doi:10.5281/zenodo.25006930; Worked Example 2 (Roche limit), doi:10.5281/zenodo.25021789.

## Abstract

When a foreground galaxy bends the light of a distant source, several images of the same source can be seen. In the classical model in which the galaxy is a singular isothermal sphere and its surroundings act as an external shear γ, the number of images is 4, 2, 3 or 1 depending on the position of the source, and the boundaries between these regions are a star-shaped curve (the astroid caustic) and the unit circle. The region with three images appears only when γ > 1/3.

This table can be proved on paper. Two makers derived it independently along different routes, and both derivations close for every γ ∈ (0, 1) and every source position off the two boundaries. An external reviewer (Muse) judged both derivations correct as they stand. Computation is not needed to prove the theorem.

We then recounted the table by computing on boxes. Two versions that share the interval arithmetic, the rule for bisecting boxes and the upper limit on the number of tests were each run once on a research PC.

| Case | Version | Outcome | Tests | CPU time |
|---|---|---|---:|---:|
| M (γ ∈ [1/4, 1/2], the source plane) | GeoEnclosure version (measures the angular equation with r eliminated) | covered | 563,852 | 1.44 s |
| M | Naive version (encloses the lens equation as written) | **reached the test budget; 21.1% outside the bands undecided** | 67,108,864 | 150.9 s |
| T (around γ = 1/3, on the axis) | GeoEnclosure version | covered | 1,874,392 | 0.65 s |
| T | Naive version | **reached the test budget; 73.0% outside the bands undecided** | 67,108,864 | 11.9 s |

Because the naive version did not finish, the difference in the number of tests can only be stated as "at least 119 times (M) and 35 times (T)". The naive version got stuck at sources for which one image comes close to the centre. Every leaf read by the GeoEnclosure version carried the image count given by the table. In both cases, the leaves with three images lay only on the side γ > 1/3. The values and the table are classical, and this note claims no new theorem. The evidence grade is DIAGNOSTIC_ONLY.

## 1 The problem and the role of this example

**Model.** Image position x = (x₁, x₂) ≠ 0, r = |x|, source position y = (y₁, y₂), shear γ ∈ (0, 1). The Einstein radius is 1.

```latex
y_1=(1-\gamma)\,x_1-\frac{x_1}{r},\qquad y_2=(1+\gamma)\,x_2-\frac{x_2}{r}.
```

The number of solutions x for a given y is the number of images N(γ, y).

**The two boundaries.** The astroid caustic y₁ = −2γ cos³χ/(1+γ), y₂ = 2γ sin³χ/(1−γ), and the unit circle |y| = 1.

**The table.**

| Source position | Images |
|---|---:|
| inside the astroid, inside the unit circle | 4 |
| outside the astroid, inside the unit circle | 2 |
| inside the astroid, outside the unit circle | 3 |
| outside both | 1 |

In short, N = 1 + (1 if inside the unit circle) + (2 if inside the astroid). For γ ≤ 1/3 the astroid lies within the unit circle (at γ = 1/3 its vertical cusps touch the circle), and the three-image region first appears for γ > 1/3.

**Roles.** The work in this note was shared among four AI systems under the author's direction.

| Role | Done by | Called in this note |
|---|---|---|
| Making the primary bundle (derivation, code for the two versions) | Claude Code (Anthropic) | the maker of the primary bundle |
| Making the check bundle (a different derivation, different code) without seeing the primary bundle | ChatGPT (OpenAI) | the maker of the check bundle |
| Checking the plans and results, drafting this note | Claude (Anthropic) | the audit |
| Following the derivations by hand | Muse (Meta) | the review |

Each run was made once on the research PC, and the author decided what to adopt.

**Role of this example.** GeoEnclosure is a methodology made of three operations: decide what to measure (Measure), enclose its values (Enclose), and read signs (Read). The condition for a worked example is to run a naive version and a GeoEnclosure version under the same conditions and set them side by side. Unlike Worked Examples 1 and 2, here the claim itself closes on paper. What the computation adds is a check that the paper proof and the box computation agree, and the difference in the number of tests between two ways of measuring.

## 2 The proof on paper (two routes)

The two makers wrote their derivations without seeing each other's work.

**Counting with the angular equation (the maker of the primary bundle).** Write the image as x = r(cos χ, sin χ) and recombine the two lens equations to eliminate r.

```latex
\Phi(\chi)=2\gamma\sin\chi\cos\chi+(1+\gamma)\,y_1\sin\chi-(1-\gamma)\,y_2\cos\chi=0,
\qquad r=\frac{\rho(\chi)}{D(\chi)},\quad \rho=1+y_1\cos\chi+y_2\sin\chi,\quad D>0 .
```

Images correspond one to one with the angles at which Φ = 0 and ρ > 0. Φ is 2γ times the signed distance from the source point to the line of a "ladder" of length 1 with its ends on the two axes, and the envelope of these ladder lines is the astroid. Φ has 4 zeros inside the astroid and 2 outside (Lemma D). Of these, exactly one has ρ < 0 outside the unit circle, and none inside (Lemma C). The difference gives the table.

**Counting with the radius (the maker of the check bundle).** For each r > 0 there is exactly one candidate image, and images correspond one to one with the roots of F(r) = u²/(ar−1)² + v²/(br−1)² = 1 (a = 1−γ, b = 1+γ, u = |y₁|, v = |y₂|). On the three intervals of r, the inner one has 1 root only inside the unit circle, the outer one always has 1 root, and the middle one has 2 or 0 roots according as the minimum value k² is below or above 1 (k < 1 is the inside of the astroid). Together they give the table. A second proof, using the angular equations in the four quadrants of the image, is also included.

**γ = 1/3.** The tip of the vertical cusp of the astroid is at y₂ = 2γ/(1−γ), which exceeds 1 exactly when γ > 1/3.

**Review.** Muse followed both derivations by hand and judged both correct as they stand. Its notes on wording are listed in §7.

## 3 What the two versions share

**Range of the claim (the range checked by computation).**

- **Case M**: γ ∈ [1/4, 1/2], |y₁| ≤ 3/2, |y₂| ≤ 5/2, outside the boundary bands. The bands are "between the two astroids scaled by 1 ± η from the origin" and "between the two circles of radius 1 ± η", with η = 1/8.
- **Case T**: γ ∈ [5/16, 23/64], y₁ = 0, y₂ ∈ [7/8, 9/8], outside the bands (η′ = 1/256). This looks closely at the place, around γ = 1/3, where the vertical cusp crosses the unit circle.
- The computation is done for y₁, y₂ ≥ 0, and the other quadrants follow by symmetry. The computation says nothing about the inside of the bands or about the boundaries themselves (the paper proof covers the bands too).

**Classifying boxes (rational arithmetic).** Which side of the astroid and of the unit circle a parameter box (γ, y₁, y₂) lies on is decided exactly by the signs of polynomials at two corners, because the scale distance to each boundary is monotone on a box. A box that lies entirely in a band becomes a BAND leaf; a box that crosses a boundary is bisected without a test; otherwise the version's own method counts the images over the whole box, giving a DEC (decided) leaf if it succeeds and a bisection if not.

**Interval arithmetic and limits.** binary64, with one outward step after every operation. The bisection rule, the limit on bisecting inner boxes, and the limits on the number of tests (2²⁶ = 67,108,864 per version and case, 2¹⁴ per parameter box) were fixed before any code and are the same for both versions. Runs are not cut off by time.

**Pass criteria.** A version "covers" a case when its leaves tile the whole range of the computation (the box of case M or T, the starting point of the bisection) without gaps or overlaps, the BAND leaves lie in a band, no leaf is undecided, and the image count of every DEC leaf equals the table value.

## 4 What the two versions measure

**Naive version.**

- **Measure.** The lens equation as written: F(x) = ((1−γ)x₁ − x₁/r − y₁, (1+γ)x₂ − x₂/r − y₂).
- **Enclose.** The natural interval extension over an x box times a parameter box, with the derivatives of the formula as written.
- **Read.** Tile the x plane [−8, 8]² with boxes and close each box either because the interval of F excludes zero, or because it lies inside a box in which the Krawczyk condition proves exactly one solution (a K box). When all boxes are closed, the number of images is the number of K boxes.
- **Paper bound given to it.** Only the range of radii in which images can lie, r_min ≤ r ≤ r_max. Without it, boxes containing the origin would never close, which would make the comparison unfairly weak.

**GeoEnclosure version.**

- **Measure.** The angular quantity Φ with r eliminated, its derivative Φ′, and ρ. The search space changes from the plane to the circle, and the singularity at the centre (x/r) disappears from the formulas.
- **Enclose.** The natural interval extension over an arc of a dyadic division of the circle times a parameter box. Enclosures of cos and sin come from a table built only with the half-angle formulas.
- **Read.** Mark each arc: Z± when the sign of Φ is decided, M± when it is not but the sign of Φ′ is. When the circle is tiled by Z and M arcs, there is exactly one zero in each run of M arcs whose two neighbouring Z arcs have opposite signs. Read the sign of ρ on each run; the number of runs with ρ > 0 is the number of images.
- **Not used.** Lemma D (the astroid), Lemma C (the unit circle), and the bound of at most 4 zeros. Using them would leave nothing to compute.

The two versions differ only in what this section describes: the quantity measured, and how it is enclosed and read.

## 5 Results

Each case was run once on the research PC (AMD Ryzen 9 9900X).

| | M, GeoEnclosure | M, naive | T, GeoEnclosure | T, naive |
|---|---:|---:|---:|---:|
| Outcome | covered | out of budget | covered | out of budget |
| Tests | 563,852 | 67,108,864 | 1,874,392 | 67,108,864 |
| DEC leaves | 7,587 | 116,532 | 2,460 | 2,955 |
| of which N = 1 / 2 / 3 / 4 | 1,288 / 3,256 / 351 / 2,692 | 100,152 / 869 / 0 / 15,511 | 199 / 157 / 1,079 / 1,025 | 2,079 / 0 / 0 / 876 |
| BAND leaves | 5,764 | 32,725 | 1,149 | 1,162 |
| Undecided leaves | 0 | 1,155,453 | 0 | 40,563 |
| Undecided (fraction of the volume outside the bands) | 0 | 21.1% | 0 | 73.0% |
| Largest box depth (per direction) | 8 | 8 | 10 | 8 |
| CPU time | 1.44 s | 150.9 s | 0.65 s | 11.9 s |

**The GeoEnclosure version covered both cases.** Every leaf it read carried the image count of the table. All four image counts appeared.

**The naive version used up its budget in both cases.** Most of the leaves it could read lie in the one-image region (outside both boundaries), and it read no three-image leaf at all. Of its 1,409,809 counting attempts in case M, 1,288,510 failed because no K box could be established. Around an image that comes close to the centre, the K-box condition does not hold until the width of the parameter box is about the square of the image's distance from the centre.

**Comparing the two versions.** Wherever DEC leaves of the two versions overlap (116,532 pairs in M, 2,955 in T), no pair gives different image counts. Since the naive version does not eliminate r, this is also a check of the elimination.

**γ = 1/3.** The smallest lower end in γ of a three-image leaf is 199/512 ≈ 0.3887 in M and 10975/32768 ≈ 0.33493 in T. Both are above 1/3, and no three-image leaf reaches γ ≤ 1/3. In case T, the lowest γ at which a three-image region appears outside the bands is 257/767 ≈ 0.33507 on paper, so the computation can only bracket γ = 1/3 within (255/769, 257/767]. That the threshold is exactly 1/3 is a paper identity.

**Comparison with the paper estimates.** Before the runs, the GeoEnclosure version was estimated at 3×10⁶ to 2×10⁷ tests for M (actual: about 5.6×10⁵), and the naive version at 10⁹ tests or more, beyond the budget. The expectation that the naive version would "read the places far from the boundaries early" was wrong. The difficulty of an image approaching the centre had been expected only just inside the unit circle; in fact it acted over the whole inside of the unit circle. This miss was already visible in the trial runs on artificial inputs, before the real problem was run. The maker did not change the naive version and ran it as registered.

## 6 Entrance checks and trial runs on artificial inputs

**Artificial inputs.** Before running the real problem, both versions were tried on problems with modified deflection coefficients (which cannot be mapped to the real problem by rescaling coordinates). With a budget of 2²⁴, the GeoEnclosure version covered all three problems in 0.62 to 1.38 million tests; the naive version ran out of budget on every one (24% to 92% undecided).

**Entrance check (primary bundle).** Ten zero-width points of the real problem were measured once. The GeoEnclosure version counted the table value at all 10 points (16 to 84 tests per point); the naive version counted the table value at 9 points (133 to 3,579 tests per point). The point it could not count was γ = 11/32, y = (0, 65/64) (just outside the unit circle, table value 3), where its x boxes reached their lower size limit. Just outside the unit circle, the margin for deciding the sign of F around the origin is small, and the naive formulation hit its limit there. This criterion had been fixed beforehand as "record only".

**Entrance check (check bundle) and the change after preregistration.** The entrance check of the check bundle was measured once at 7 points, and its verdict was STOP (4 of 7 points). The image counts and the inside/outside classifications were right at all 7 points. The 3 failing points were those whose CPU time was recorded as 0.0 (the origin and points on the axes, which finished faster than the roughly 4-millisecond tick of the clock on the work machine): the implementation had added a lower bound "0 < CPU seconds" that was not in the plan. By the author's decision, only the verdict was returned to the wording of the plan, without measuring the original records again. The old verdict STOP and the revised verdict PASS (7 of 7 points) are recorded side by side for the same measurements.

A check at zero-width points does not predict the behaviour on boxes. That was seen in the trial runs on artificial inputs.

## 7 Audits and independent checks

| Check | Content | Result |
|---|---|---|
| Re-reading by the maker (primary bundle) | Without loading the runner or the kernel, recounts the DEC leaves with fixed-point integers at 2⁻¹²⁰, a different trigonometric table and a different arrangement of the formulas; at the midpoint of each leaf, also confirms the images with the lens equation as written | Agrees for M and T. Leaves read with a different count: 0; leaves that could not be read: 0 |
| Re-reading of the ledgers by the audit | Without the makers' code: the tiling of the four ledgers (volumes sum to exactly 1, no overlaps), the table value of every DEC leaf (rational decision from corner values), the BAND leaves, and image counts at 72,000 points inside DEC leaves (floating point, not a proof) | No discrepancy |
| Check bundle | below | covered, verified |
| Comparing the two bundles (audit) | Re-reads the 64 points of the check with the audit's own decision, and compares the 12 points that lie in the range of case M with the leaves of the primary bundle | No discrepancy |
| Review (Muse) | The two derivations | Both correct as they stand |

**Check bundle.** Its maker, ChatGPT, built it without seeing the primary bundle. Starting from the paper proof via the three intervals of the radius, it verifies the identities used in the proof by symbolic computation, verifies that a direction weight is positive on rational boxes, and counts roots exactly at 64 points to compare with the table. It consists of a solver, which produces the result, and a reader, which re-reads it with different formulas (the angular equations in the four quadrants of the image, and a signed remainder sequence).

| | Outcome | Tests (limit) |
|---|---|---:|
| solver | covered | 68 (512) |
| reader | verified; 3 bisections, depth 1 | 74 (1,024) |

The numbers match the paper estimates (68, 74) exactly. **These numbers do not mean the same as the test counts of the primary bundle or of Worked Examples 1 and 2.** The check is a paper proof plus exact point checks, not a covering by intervals.

**Wording notes from the review.** None affects the conclusions, the code or the pass criteria. The bundles were not changed; the notes are recorded here.

1. In the derivation of the check bundle, the sentence "the image for k = 1 can be written (−d cos³χ/b, d sin³χ/a)" refers to the source position on the caustic, not to an image position.
2. Lemma C in the derivation of the primary bundle assumes y ≠ 0. For y = 0 there are no such solutions, and the conclusion holds as stated.
3. In Lemma M of the primary bundle, a circle made entirely of M arcs cannot occur, because Φ′ would then have one sign all the way round, contradicting periodicity.

## 8 What this example shows and does not show

**Shows.**

1. With the interval arithmetic, the bisection rule and the test limit held the same, the choice of what to measure split the same recount of the table into "covered in 0.56 million tests" and "21% undecided after 67.1 million tests".
2. The difference came from eliminating r, which removed the singularity at the centre from the formulas. The naive version got stuck exactly where an image approaches the centre.
3. The paper proofs and the box computation did not disagree anywhere: across two versions, two derivations and two re-readings.

**Does not show.**

1. **The table holds without the computation.** The computation is not a proof of the theorem. It says nothing about the inside of the bands or about the boundaries.
2. **The difference in tests is a difference from "this naive version".** Another naive formulation (polar coordinates, other preprocessing, another way of choosing K boxes) would give other numbers. Since the naive version did not finish, only a lower bound on the ratio can be stated.
3. **That the threshold is exactly γ = 1/3 is not shown by the computation.** It is a paper identity.
4. γ and source positions outside the range, image positions and brightness, elliptical galaxies, models with a core, and external fields with convergence are not treated.
5. The values and the table are classical. This is one example.

## 9 Record of deviations and limitations

- **Change after preregistration (check bundle).** The lower bound "0 < CPU seconds", which was not in the plan, was removed from the entrance verdict (§6). The original measurements were not repeated; the old verdict STOP and the revised verdict PASS are kept side by side.
- **Misses of the paper estimates (primary bundle).** The extent of the region where the naive version gets stuck, and the number of tests of the GeoEnclosure version (nearly an order of magnitude fewer). Versions, budget and band widths were kept as registered. A proposal to narrow the bands would have meant changing the range after seeing the trial runs, and the author kept them as registered.
- **Environment on the research PC.** An attempt to create a new virtual environment for the check bundle failed (`ensurepip` missing). An existing environment on the research PC (Python 3.13.14, SymPy 1.14.0) was used. No new package was installed. The failure is kept in the records.
- **A lapse of the audit.** In the audit of the results, the audit's own script for checking that ledger leaves do not overlap at first walked the bisection rule backwards incorrectly (it reported "no ancestor determined" for every leaf). The script was fixed and the check repeated: no overlaps.
- **What the audit did not check.** The audit did not reproduce the research-PC runs on its own machine (it re-read the registered ledgers). That the two makers did not see each other's work rests on their own statements. The audit did not read the literature pages itself (the levels of confirmation in §10 come from the maker's records).
- **Evidence grade.** Everything is DIAGNOSTIC_ONLY.

## 10 Comparison with the classical literature (a check)

The comparison is not part of the pass criteria, and no literature value was used in any decision. The maker of the primary bundle confirmed the following on page images of the arXiv versions and similar sources (the journal pages were not read).

| Content | Source (place confirmed) |
|---|---|
| Formula of the astroid caustic and its cusp tips | Kochanek 2004, eq. (B.32), p. 26; Finch et al. 2002, eq. (13), p. 7 |
| An image disappears into the centre at the unit circle (the cut) | Kochanek 2004, p. 26 |
| The astroid lies inside the unit circle for γ < 1/3; for 1/3 < γ < 1 its cusp extends outside | Kochanek 2004, p. 28; Finch et al. 2002, p. 7 |
| Regions with 4, 2, 3 and 1 images | Finch et al. 2002, Fig. 1 (γ = 0.2 and 0.45) |

No proof in the form of §2 of this note has been found in the literature read. Which paper first derived the table has not been checked.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`, `examples/lens-image-count/`.

| Item | Branch / commit |
|---|---|
| Primary bundle (derivation, reproduction code, the two versions) | `claude-code/lens-image-count-20261210` @ `a125187` |
| Results of the primary bundle | `dig/lens-image-count-primary-result-20261210` @ `6f1315e` |
| Check bundle (including the change of the entrance verdict) | `astra/lens-image-count-check-20261210` @ `698e5b5` |
| Results of the check bundle | `dig/lens-image-count-check-result-20261210` @ `378a75b` |
| Rulings, audit records, reviews, the audit's check scripts | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/lens_20261210/` |

For the primary bundle, run `./build.sh`, then `run_case.py` and `verify_certificate.py` in turn. A C compiler and Python 3 are needed; no external libraries.

## Use of AI

The primary bundle (derivation and reproduction code) was made by Claude Code (Anthropic) under the author's direction. The check bundle was made by ChatGPT (OpenAI) without seeing the primary bundle. The derivations were reviewed by Muse (Meta). The runs were made on a research PC, and the audits and the draft of this note were done by Claude (Anthropic). The choice of model and range, the decisions on adoption, and responsibility for the content rest with the author.

## References

- C. S. Kochanek, Strong Gravitational Lensing, Part 2 of Saas-Fee Advanced Course 33; arXiv:astro-ph/0407232 (page images of the arXiv version confirmed).
- T. K. Finch, L. P. Carlivati, J. N. Winn, P. L. Schechter, Analytic expressions for mean magnification by a quadrupole gravitational lens, ApJ 577 (2002), 51–56; doi:10.1086/342163; arXiv:astro-ph/0205489 (page images of the arXiv version confirmed; journal version not checked).
- R. Krawczyk, Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken, Computing 4 (1969).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25006930.
- K. Furuta, *GeoEnclosure Worked Example 2* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25021789.
