# GeoEnclosure Worked Example 1: 10 Slabs Undecided after 470 Seconds, All 13 Slabs Covered in 0.08 Seconds
## The Lagrange points as a test case: enclosing the gradient directly versus using symmetry and factorisation

2026-12-09 · DAYBREAK　/　**draft by chat (not yet confirmed by the Judge)** · English translation; the Japanese text is the original.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note, doi:10.5281/zenodo.24421364; Paper II (four zero curves of the triaxial ellipsoid), doi:10.5281/zenodo.24581453.

## Abstract

That there are exactly five Lagrange points can be proved on paper. How much difference does it make to bring the formulas of that classical proof into an interval computation? With the interval arithmetic, the rule for the direction of bisection and the limit on sign tests per slab held equal, two versions were each run once on the research PC.

| | Outcome | Sign tests | CPU time |
|---|---|---:|---:|
| Naive version (encloses the gradient directly) | reached the test budget on 10 of 13 slabs; undecided | 11,168,459 | 470.4 s |
| GeoEnclosure version (uses symmetry and factorisation) | all 13 slabs covered | 5,370 | **0.08 s** |

The limit was placed on the number of sign tests per slab, not on time. Both times are as measured by the runner; the independent re-check of the ledger was done separately. The range is the whole interval of mass ratios μ ∈ [10⁻⁴, 1/2]. The answer "five" is classical and this note does not claim it.

The difference comes neither from a faster machine nor from finer boxes. It comes from how the degeneracy at small μ is handled: by pushing through it with subdivision, or by removing it first with symmetry and a rearrangement of the formula.

An independent check built by a different maker did not finish within its budget. That fact and its cause are recorded too. The evidence grade is DIAGNOSTIC_ONLY.

## 1 The problem and the role of this example

Place the two bodies at P₁ = (−μ, 0) (mass 1−μ) and P₂ = (1−μ, 0) (mass μ). In the rotating frame the effective potential is

```latex
\Omega(x,y;\mu)=\tfrac12(x^2+y^2)+\frac{1-\mu}{r_1}+\frac{\mu}{r_2},\qquad
r_1=\sqrt{(x+\mu)^2+y^2},\quad r_2=\sqrt{(x-1+\mu)^2+y^2}.
```

The points with ∇Ω = 0 are the Lagrange points. The three collinear points go back to Euler (1767) and the two triangular points to Lagrange (1772). The proof that there are exactly five is in the textbooks (Szebehely 1967; Murray & Dermott 1999).

**Range of the claim.** μ ∈ [10⁻⁴, 1/2]. This contains Sun–Jupiter (μ ≈ 9.5×10⁻⁴), Earth–Moon (μ ≈ 0.01215) and Saturn–Titan (μ ≈ 2.4×10⁻⁴). The limit μ → 0 is not treated. The case μ > 1/2 is carried to μ ≤ 1/2 by the reflection x → −x.

**Role.** GeoEnclosure is a methodology of three operations: decide what to measure (Measure), enclose values (Enclose), read signs (Read). Each worked example consists of three parts: verification method, verification result, reproduction code. The condition for an example is that it shows effectiveness, that is, a naive version and a GeoEnclosure version are both run under the same conditions and set side by side. The answer "five" is the test case, not the result. The result is the difference between the two versions.

## 2 What the two versions share

Common to both versions are the end lemmas, the uniqueness test, the interval arithmetic, the rule for the direction of bisection and the test budget. The GeoEnclosure version rearranges the measured formulas, uses a one-dimensional equation for the tubes on the axis, and uses the mirror symmetry for the lower half-plane (Sections 3 and 4).

**End lemmas.** The far region and the neighbourhoods of the bodies are closed analytically.

| Lemma | Statement |
|---|---|
| F (far) | if \|z\| ≥ 2 then z·∇Ω ≥ 2; no zero |
| N1 (larger body) | if 0 < r₁ ≤ 1/3 there is no zero |
| N2 (smaller body) | if 0 < r₂ ≤ 1/10 and 4r₂³ ≤ μ there is no zero |

The exclusion radius in N2 is min{1/10, (μ/4)^{1/3}}. For μ ≤ 0.004 it is about 0.909 times the Hill radius (μ/3)^{1/3}; for larger μ it is fixed at 1/10. The bound reaches the Hill scale because the centrifugal force and the attraction of the larger body cancel exactly at P₂.

**Uniqueness test.** That a box X contains exactly one zero is shown by the contraction condition of Krawczyk. Such boxes, joined along μ, are called a tube.

**Interval arithmetic.** IEEE 754 double precision; after every operation both end points are moved outward by one unit. Box vertices are rational numbers, and membership in the analytic regions is decided in rational arithmetic only.

**Subdivision and budget.** The range of μ is cut into 13 slabs ([10⁻⁴·2ʲ, 10⁻⁴·2ʲ⁺¹], the last one ending at 1/2). The rule for the direction of bisection is common to both versions, and the limit is 2²⁰ sign tests per slab. All rules, constants and limits were fixed before the run.

**Acceptance.** If the ledger satisfies six conditions (covering, leaf kinds, tubes, separation, connection, identification), it follows that for every μ there are exactly five zeros: one in each of (−∞,−μ), (−μ,1−μ), (1−μ,∞), and the two points (1/2−μ, ±√3/2).

## 3 What the naive version measures

∇Ω = (Ω_x, Ω_y) is passed through interval arithmetic exactly as written.

- If the interval of Ω_x or of Ω_y on a box does not contain zero, the box has no zero.
- The tubes of all five points are built from the gradient and the Hessian of the potential Ω.
- Neither symmetry nor any rearrangement is used. The lower half-plane is covered by boxes like the upper one.

## 4 What the GeoEnclosure version measures

**Factor out y.** Ω_y = y·G with G = 1 − (1−μ)/r₁³ − μ/r₂³. On the x-axis Ω_y vanishes identically and carries no information. Factoring out y splits the problem into "on the axis" and "off the axis".

**Factor out μ(1−μ).** Ω_x = x·G + μ(1−μ)(1/r₂³ − 1/r₁³).

**Off the axis.** If y ≠ 0,

```latex
\nabla\Omega=0\iff Q_1=Q_2=0,\qquad Q_1=r_1^2-1,\quad Q_2=r_2^2-1 .
```

Q₁ and Q₂ are polynomials; there is no square root and no division. The off-axis zeros are the two points with r₁ = r₂ = 1, the vertices of the equilateral triangles.

**On the axis.** For φ(x) = Ω_x(x, 0) we have φ′ = 1 + 2(1−μ)/|x+μ|³ + 2μ/|x−1+μ|³ > 0. So φ is strictly increasing on each of the three intervals (−∞,−μ), (−μ,1−μ), (1−μ,∞). On each interval φ tends to −∞ at the left end and to +∞ at the right end. Hence each interval contains exactly one zero; from left to right they are L₃, L₁, L₂.

**Lower half-plane.** By mirror symmetry no boxes are made.

This is the classical proof itself. The GeoEnclosure version records in a ledger the quantities that the classical proof uses, as the quantities to be measured.

## 5 Result

The bundle was run once on the research PC (AMD Ryzen 9 9900X).

| | Status | Sign tests | CPU time | Slabs out of budget |
|---|---|---:|---:|---:|
| Naive version | BUDGET | 11,168,459 | 470.4 s | 10 / 13 |
| GeoEnclosure version | COVERED | 5,370 | 0.08 s | 0 / 13 |

**GeoEnclosure version.** 2,530 leaves (2,102 excluded by sign, 16 by N1, 29 by N2, 370 in tubes, 13 mirror rows). 435 tube segments. All six conditions hold.

**How the naive version stopped.** It stopped in three different ways, depending on the size of μ.

| Range of μ | Slabs | What happened |
|---|---|---|
| μ < 0.0008 | 0–2 | the budget was used up building the tube of L₄, before any box was processed |
| 0.0008 ≤ μ < 0.1024 | 3–9 | the tubes were built, but boxes with undecided sign remained (120–230 thousand per slab) |
| μ ≥ 0.1024 | 10–12 | covered (34 thousand to 460 thousand tests) |

**Why the gap appears.** On the circle r₁ = 1, along arcs that stay at least a fixed distance away from the smaller body P₂, we have ∇Ω = O(μ). The naive version tries to read, box by box, the sign of this almost-zero quantity. This was not a difficulty of the kind that finer boxes resolve.

At L₄ and L₅ the Jacobian determinant of the original gradient (the Hessian determinant of Ω) is (27/4)μ(1−μ), which tends to zero as μ decreases. At the same two points the Jacobian determinant of the rearranged system is det D(Q₁,Q₂) = 4y = ±2√3, whose size does not change as the mass ratio decreases.

**Comparison with the classical values (a check, not a claim).** For Earth–Moon and Saturn–Titan the five points were compared with the values published by JPL (15 digits). All five points were enclosed in boxes of width about 10⁻¹⁵, and the published values lie in the boxes within the rounding of the printed digits. The Morse indices, at seven values of μ, are two minima and three saddles; the alternating sum 2 − 3 = −1 agrees with the Euler characteristic of the plane with two points removed.

## 6 Audit and independent confirmation

| Check | What was done | Result |
|---|---|---|
| Re-reading by the maker's second code path | ledger of the GeoEnclosure version | COVERED, 0 disagreements |
| Independent re-check by chat | without loading any code of the bundle, in exact rational interval arithmetic only: all conditions for 408 tube segments (L₅ is the mirror image) and 2,530 leaves | 0 violations |
| Check bundle by a different maker | a separate implementation (832 slabs, pure Python) running both versions | **both versions BUDGET** |

**The check bundle neither confirmed nor refuted the result.** It stopped at its limit of two million boxes, having covered 1.4×10⁻⁷ of the volume. It stopped in the first slab, just outside the tube of L₃. Its only root certificates are the five of the first slab; the five points computed separately lie inside those boxes. It did not reach the Earth–Moon slab. In chat's reading, the check bundle, even in its GeoEnclosure version, tried to push through the degeneracy near L₃ by subdividing boxes. Under the same name of the methodology, the outcome split according to whether the degeneracy was removed in the formula first.

The machine confirmation of "exactly five" therefore rests on two things: the primary bundle and chat's re-check. There is not yet an independent covering of the whole range by a separate implementation.

**The inconsistency that the re-reading attached to the naive version.** The re-reading could not confirm 51 tube segments of L₃ in the naive version. chat re-derived the condition in 60-digit interval arithmetic and found that it holds for all 51. The cause is a loose enclosure on the re-reading side, not an error of the runner. Two weaknesses of the bundle remain: the rule for the tube width leaves the condition close to its limit, and the re-reading calls an unconfirmed segment "inconsistent".

## 7 What this example shows and what it does not

**It shows:**

1. With the interval arithmetic, the bisection rule and the test budget held equal, rearranging the measured formulas separates "10 slabs undecided" from "the whole range in 0.08 seconds".
2. The difference comes from handling symmetry (factoring out y) and the degenerate factor (factoring out μ(1−μ)) in the formula, before entering the boxes.
3. It is one instance of the basic policy of GeoEnclosure: before increasing computation, think about how to reduce it.

**It does not show:**

1. **This theorem does not need interval arithmetic.** The formulas of Section 4 and monotonicity on the axis close the proof on paper. The GeoEnclosure version is fast because it transcribes the classical proof into measured quantities.
2. **GeoEnclosure does not find the reformulation for you.** In this problem the reformulation was known beforehand as a classical result. The methodology says "study the structure first"; what to measure is decided by a person, problem by problem.
3. **The failure of the naive version does not show a limit of naive methods in general.** With a larger budget or a different construction of the tubes the naive version would cover more. What was compared here are two versions under the same fixed conditions.
4. It is a single case.

## 8 Record of deviations and limits

- **Deviation by the maker.** The maker of the primary bundle (Claude Code) went beyond the approved scope (artificial inputs only on the working machine) and ran the real problem, in both versions, at values of μ just outside the claimed range. Formulas, constants and inputs are unchanged from an earlier commit, and there is no trace of the subdivision, budget or criteria having been changed after looking. The Judge recorded the deviation and accepted it.
- **Overnight controller stop.** After the check bundle had run, the sequencing controller stopped on a permission error, and the result was registered the next morning. The computation ran once; nothing was re-run.
- **Storage of sign ledgers.** The two sign ledgers of the check bundle (about 1.80 GB and 1.56 GB) stay on the research PC; only their SHA-256 values and byte counts are registered.
- **Evidence grade.** Everything is DIAGNOSTIC_ONLY. chat has not recomputed the leaves of the naive version (about 3.93 million). The naive version is the counterpart of the comparison, not a claim.

## 9 Reproduction

Repository: `cotaxxxx/GeoEnclosure`, `examples/lagrange-points/`.

| Item | Branch / commit |
|---|---|
| Primary bundle (verification method and reproduction code) | `claude-code/lagrange-points-20261208` @ `803a235` |
| Result of the primary bundle | `dig/lagrange-points-primary-result-20261208` @ `5ea35bb` |
| Check bundle | `chatgpt/lagrange-points-20261208` @ `3f173e8` |
| Result of the check bundle | `dig/lagrange-points-check-result-20261208` @ `1ed7e54` |
| Audit records and chat's checking code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/lagrange_20261208/` (`baacde8`, `7eb6f06`) |

For the primary bundle, run `bash build.sh`, then the runner and the re-reading in this order. Only a C compiler and Python 3 are needed.

## Use of AI

The derivation of the verification method and the reproduction code were made by Claude Code (Anthropic) under the author's direction. The check bundle was made by ChatGPT (OpenAI); neither maker saw the other's work. The end lemmas were also written separately by Muse (Meta), which pointed out that the theorem closes on paper. The runs were done on the research PC; the audits and the draft of this note are by Claude (Anthropic). The choice of range, the decisions on adoption and the responsibility for the content rest with the author.

## References

- L. Euler, *De motu rectilineo trium corporum se mutuo attrahentium*, Novi Comm. Acad. Sci. Petrop. 11 (1767).
- J.-L. Lagrange, *Essai sur le problème des trois corps* (1772).
- V. Szebehely, *Theory of Orbits: The Restricted Problem of Three Bodies*, Academic Press, 1967.
- C. D. Murray, S. F. Dermott, *Solar System Dynamics*, Cambridge University Press, 1999.
- R. Krawczyk, Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken, Computing 4 (1969).
- JPL Solar System Dynamics, Three-Body Periodic Orbits API (mass ratios and published values of L₁–L₅).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
