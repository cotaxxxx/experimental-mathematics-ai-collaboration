# GeoEnclosure Worked Example 4: Only One Side Reached the Ends
## Recounting the order in which the Roche lobes open, L₁ → L₂ → L₃, for mass ratios from 0 to 1/2 with interval arithmetic

2026-12-10 · DAYBREAK · Version 1.0 · English translation; the Japanese text is the original.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note, doi:10.5281/zenodo.24421364; Worked Example 1 (Lagrange points), doi:10.5281/zenodo.25006930; Worked Example 2 (Roche limit), doi:10.5281/zenodo.25021789; Worked Example 3 (image count of a gravitational lens), doi:10.5281/zenodo.25046672.

## Abstract

Around each star of a binary there is a region in which it can hold its material (the Roche lobe). When a star swells and fills its lobe, material flows to the companion from near the equilibrium point L₁ between the two stars. If it swells further, material leaves the system through L₂, and then through L₃. In the circular restricted three-body problem this order is the same as the statement that the Jacobi constants C_i at the equilibrium points satisfy

C₁ > C₂ > C₃ > C₄ = C₅ for 0 < μ < 1/2, and C₁ > C₂ = C₃ > C₄ = C₅ for μ = 1/2

(μ is the mass fraction of the lighter star).

This order can be proved on paper. Two makers proved it along different routes, down to μ near 0 and up to μ near 1/2, without any excluded band, and an external reviewer (Muse) judged both proofs correct as they stand. Computation is not needed for the proof.

We then recounted the order with two versions that share the interval arithmetic, the bisection rule and the limit on the number of tests. Each was run once on a research PC.

| Range | Version | Outcome | Tests |
|---|---|---|---:|
| Whole (μ ∈ [0, 1/2], no band) | GeoEnclosure version | covered | 572 |
| Whole | Naive version | **reached the test budget.** Undecided only in thin slivers: μ < 3.2 × 10⁻⁸ and within 5.5 × 10⁻¹² of 1/2 | 67,108,864 |
| Middle (both ends excluded as bands) | GeoEnclosure version | covered | 1,382 |
| Middle | Naive version (amended after preregistration) | covered | 816,084 |

The naive version did not reach the two ends (μ → 0 and μ = 1/2), where differences vanish. The GeoEnclosure version measures the differences divided by μ or by (1 − 2μ), so it read the ends as ordinary points. In the middle range, with the ends excluded, both versions covered, and the numbers of tests differed by a factor of about 130 to 590 (about 130 between versions using the same procedure). The values and the order are classical, and this note claims no new theorem. The evidence grade is DIAGNOSTIC_ONLY.

## 1 The problem and the role of this example

**Model.** The circular restricted three-body problem (planar). Two stars move on circular orbits; in the rotating frame the heavier star is at (−μ, 0) and the lighter at (1 − μ, 0) (0 < μ ≤ 1/2). The effective potential is

```latex
\Omega(x,y)=\frac{x^2+y^2}{2}+\frac{1-\mu}{r_1}+\frac{\mu}{r_2}.
```

For a small body, C = 2Ω − v² (the Jacobi constant) is conserved, and the body can move only where 2Ω ≥ C. The boundary of that region (the zero-velocity curve) is, for large C, a closed curve around each star; as C is lowered it opens at the equilibrium points one after another. The two halves of the figure eight joined at L₁ are the Roche lobes.

**Equilibrium points.** L₁ lies between the two stars, L₂ outside the lighter star, L₃ outside the heavier star, and L₄, L₅ form equilateral triangles with the two stars. Let C_i = 2Ω(L_i). C₄ = C₅ = 3 − μ + μ² follows from the formula.

**Claim.** C₁ > C₂ > C₃ > C₄ = C₅ for 0 < μ < 1/2, and C₁ > C₂ = C₃ > C₄ = C₅ for μ = 1/2. That is, the zero-velocity curves open in the order L₁ → L₂ → L₃ → L₄, L₅.

**Difficult places.** Differences vanish at both ends. As μ → 0, C₁ − C₂ ≈ (4/3)μ and C₃ − C₄ ≈ 2μ. As μ → 1/2, C₂ − C₃ → 0, with equality at μ = 1/2.

**Roles.** The work in this note was shared among four AI systems under the author's direction.

| Role | Done by | Called in this note |
|---|---|---|
| Making the primary bundle (derivation, code for the two versions) | Claude Code (Anthropic) | the maker of the primary bundle |
| Making the check bundle (a different derivation, different code) without seeing the primary bundle | ChatGPT (OpenAI) | the maker of the check bundle |
| Checking the plans and results, drafting this note | Claude (Anthropic) | the audit |
| Following the derivations by hand | Muse (Meta) | the review |

Each run was made once on the research PC, and the author decided what to adopt.

**Role of this example.** GeoEnclosure is a methodology made of three operations: decide what to measure (Measure), enclose its values (Enclose), and read signs (Read). The condition for a worked example is to run a naive version and a GeoEnclosure version under the same conditions and set them side by side. As in Worked Example 3, the claim itself closes on paper here. What the computation adds is a check that the paper proof and the box computation agree, and the difference between the two ways of measuring.

## 2 The proof on paper (two routes)

The two makers wrote their derivations without seeing each other's work. Both start from two facts.

- On each of the three intervals of the axis (between the stars, outside the lighter star, outside the heavier star), the potential is valley-shaped (strictly convex) with a single bottom; the bottoms are L₁, L₂, L₃. So the value at any trial point of an interval is at least the value at the bottom (a one-sided estimate).
- The distance form: 2Ω = (1 − μ) f(r₁) + μ f(r₂) − μ(1 − μ), with f(r) = r² + 2/r. f has its minimum 3 at r = 1.

**C₃ > C₄** (both). Since f ≥ 3 with equality only at r = 1, 2Ω ≥ C₄ everywhere in the plane. On the axis r₁ = r₂ = 1 cannot hold, so C₃ > C₄.

**C₁ > C₂** (both). Reflect L₁ through the lighter star. The distance to the lighter star is unchanged, the distance to the heavier star goes from 1 − ρ to 1 + ρ, and the value drops by 4(1 − μ)ρ³/(1 − ρ²). The reflected point lies in the same interval as L₂, so its value is at least C₂. Hence C₁ − C₂ ≥ 4(1 − μ)ρ³/(1 − ρ²) > 0.

**C₂ > C₃ (two routes).**

- **Maker of the primary bundle: a concave function and a chord.** Let m(ν) = inf_σ [(1 − ν) f(σ) + ν f(1 + σ)]. Then C₃ and C₂ equal m(μ) and m(1 − μ) (after subtracting the same quantity μ(1 − μ)). As an infimum of linear functions, m is concave, with m(0) = m(1) = 3. A tangent and a chord at one rational point (s₀ = 7/12, ν̂ = 499985/751404) give m(μ) < m(1 − μ) for μ < 1/2. At μ = 1/2, m(1/2) − m(1/2) = 0.
- **Maker of the check bundle: reflection through the centre of mass.** The reflection of L₂ through the centre of mass lies in the same interval as L₃, and the difference of values is 4μ(1 − μ)(1 − 2μ)/[(x² − (1−μ)²)(x² − μ²)]. Using L₂ < 2 gives C₂ − C₃ > 9μ(1 − 2μ)/64. At μ = 1/2 the reflection exchanges left and right, giving equality.

The maker of the check bundle gave explicit lower bounds for all three differences: C₁ − C₂ > μ/8, C₂ − C₃ > 9μ(1 − 2μ)/64, C₃ − C₄ > μ/4.

**Review.** Muse followed both derivations by hand and judged both correct as they stand, recomputing the rational numbers of Lemma 23 (ν̂ = 499985/751404, f(1 + s₀) − f(s₀) = 1/798) and the margin polynomials of the three lower bounds.

## 3 What the two versions share

**Ranges.**

- **Whole W**: μ ∈ [0, 1/2], no band. A box containing μ = 0 is read as "for every μ > 0 in the box"; a box containing μ = 1/2 is read in the form "C₂ − C₃ ≥ (1 − 2μ) × a positive number". The equality at μ = 1/2 itself is stated on paper (reflection).
- **Middle M**: μ ∈ [2⁻¹⁴, 1/2 − 2⁻⁸], with both ends excluded as bands (2⁻¹⁴ ≈ 6.1 × 10⁻⁵, which includes the lower end 10⁻⁴ of Worked Example 1).

**Boxes and interval arithmetic.** The root box μ ∈ [0, 1/2] is bisected at midpoints. Interval arithmetic is binary64 with one outward step after every operation. The positions of the equilibrium points are enclosed by a common procedure that brackets them between two points of known sign.

**Limits.** 2²⁶ = 67,108,864 tests per version and range, 1,024 per μ box. Runs are not cut off by time. These were fixed before any code and are the same for both versions.

**Pass criteria.** A version "covers" a range when its leaves tile the root box without gaps or overlaps, no leaf is undecided, and no leaf was read with the opposite sign.

## 4 What the two versions measure

**Naive version.**

- **Measure.** The formulas as written: ∂Ω/∂x and 2Ω on the axis.
- **Enclose.** The natural interval extension over a μ box.
- **Read.** Bracket the three points by the sign of ∂Ω/∂x, enclose C_i over those intervals, and read the box when the lower ends of C₁ − C₂, C₂ − C₃ and C₃ − C₄ are all positive.
- **Paper facts given to it.** That each interval contains one equilibrium point, and the formula for C₄. Not given: the distance form, scaling, reflection.

**GeoEnclosure version.**

- **Measure.** The valley-shaped one-variable functions written in the distance form, in scaled coordinates (ρ = μ^{1/3}t near the lighter star, σ = 1 − μs outside the heavier star). The differences are measured in forms without cancellation: C₁ − C₂ ≥ μ × Λ₁₂, C₃ − C₄ = μ × Ψ₃, and C₂ − C₃ ≥ μ^{2/3} × (Ψ₂ − the value at a trial point), or (1 − 2μ) × h.
- **Enclose.** The natural interval extension over scaled coordinates times a μ box.
- **Read.** The box is read when the lower ends of Λ₁₂, Ψ₃, and the Ψ₂ form or the h form are all positive.
- **Structure used.** The distance form, the bottom of a valley (a trial point gives a one-sided estimate), reflected points, scaling, and the reflection factor (1 − 2μ). Scaling makes μ = 0 an ordinary point, and factoring out (1 − 2μ) moves the zero at μ = 1/2 outside the measured quantity.

**Stated plainly.** Two of the three readings of the GeoEnclosure version (C₁ > C₂, C₃ > C₄) enclose expressions already known to be positive before enclosing. Real computation remains only for C₂ > C₃. The maker wrote this at the start of the preregistration.

## 5 Results

Each range was run once on the research PC (AMD Ryzen 9 9900X). All four versions, including those amended after preregistration (§6), were run under the same conditions.

| Range | Version | Outcome | Tests | Read / undecided leaves | Undecided (fraction of the volume outside the bands) | CPU time |
|---|---|---|---:|---|---|---:|
| W | GeoEnclosure (registered) | covered | 572 | 8 / 0 | 0 | 0.00 s |
| W | GeoEnclosure (amended) | covered | 2,816 | 8 / 0 | 0 | 0.00 s |
| W | Naive (registered) | out of budget | 67,108,864 | 161,673 / 151,731 | 6.8 × 10⁻⁸ | 9.91 s |
| W | Naive (amended) | out of budget | 67,108,864 | 87,876 / 82,331 | 1.5 × 10⁻⁷ | 7.75 s |
| M | GeoEnclosure (registered) | covered | 1,382 | 21 / 0 | 0 | 0.001 s |
| M | GeoEnclosure (amended) | covered | 6,277 | 21 / 0 | 0 | 0.001 s |
| M | Naive (registered) | undecided leaves left (depth limit) | 365,170 | 1,868 / 12 | 4.3 × 10⁻¹⁴ | 0.087 s |
| M | Naive (amended) | covered | 816,084 | 1,457 / 0 | 0 | 0.097 s |

**Whole W: the naive version did not reach the ends.** The leaves read by the naive version (registered) lie in μ ∈ [3.2 × 10⁻⁸, 1/2 − 5.5 × 10⁻¹²], and the undecided volume is only 6.8 × 10⁻⁸ of the volume outside the bands. The budget was spent on the thin slivers at the two ends. As μ → 0 the differences vanish in proportion to μ, so the naive version, which encloses C₁ and C₂ separately and subtracts, has to refine boxes without end. Boxes containing μ = 0 or μ = 1/2 can never be read by the naive version. The GeoEnclosure version read the whole of [0, 1/2] with 8 leaves. **The ratio of tests (about 117,000) is the result of the naive version spending its budget at the ends; it is not a ratio of speed.**

**Middle M: both covered, and the numbers of tests differed.** With the ends excluded, the naive version (amended) covered the range in 816,084 tests. The GeoEnclosure version needed 1,382 (registered) and 6,277 (amended). Between versions using the same procedure (the amended ones) the ratio is about 130; against the registered GeoEnclosure version it is about 590.

**Comparing the two versions.** Wherever leaves read by both versions overlap (161,673 and 87,876 pairs in W; 1,868 and 1,457 in M), no pair is inconsistent. Since the naive version uses neither the distance form nor scaling, this is also a check of both.

**Values at small μ.** At μ = 2⁻⁴⁰ the GeoEnclosure version read the lower bounds (C₁ − C₂)/μ ≥ 1.333 and (C₃ − C₄)/μ = 2.000, matching the leading terms 4/3 and 2.

## 6 Entrance checks, trial runs on artificial inputs, and the amendment after preregistration

**Artificial inputs.** Before running the real problem, the four versions were tried with budgets 2¹⁴, 2¹⁸ and 2²² on problems in which f is replaced by f_q(r) = f(r) + q(r − 1)² (q = 1 and q = −1/4; these cannot be mapped to the real problem by a change of variables). The GeoEnclosure versions covered every case; the naive versions ran out of budget on every whole range W.

**Amendment after preregistration.** On the middle range M of the artificial inputs, the registered naive version left undecided leaves. The cause was in the common procedure. The rule stopping the second phase of the bracketing procedure after 6 steps per side meant that, for μ where a midpoint of the bracketing happens to fall very close to the equilibrium point, the position interval does not shrink enough. The naive version needs narrow position intervals, so it was hit; the GeoEnclosure version reads only signs, so it was not. The common procedure was handicapping only the naive version. The maker added versions with 40 steps for the second phase, kept the registered versions, and ran all four under the same conditions. Only artificial inputs were seen when making the change; the real problem had not been run at all. **In the production run too, the registered naive version left 12 undecided leaves on the middle range M for the same reason** (§5).

**Entrance check (primary bundle).** Ten zero-width points of the real problem were measured once. The GeoEnclosure version read all 10 points (103 to 180 tests per point); the naive version could not read the two points μ = 2⁻⁴⁰ and μ = 1/2 (as expected beforehand). All stop criteria were met.

**Entrance check (check bundle).** Five points (μ = 2⁻²⁴, 1/1024, 1/5, 1/2 − 2⁻²⁴, 1/2) were measured once, and all passed. The time condition was only an upper bound, as in the plan; the problem of Worked Example 3, where the implementation added a condition not in the plan, did not recur.

## 7 Audits and independent checks

| Check | Content | Result |
|---|---|---|
| Re-reading by the maker (primary bundle) | Without loading the runner or the kernel, re-reads the read leaves with integers and rationals only, and checks the formulas as written at leaf midpoints | Agrees for W and M. Leaves read with the opposite sign: 0; leaves that could not be read: 0 |
| Re-reading of the ledgers by the audit | Without the makers' code: the tiling of the eight ledgers, the lower bounds on every read leaf of the GeoEnclosure versions (1,912 points inside leaves), and the intervals at 4,000 points sampled from read leaves of the naive versions (high-precision floating point, not a proof) | No discrepancy |
| Check bundle | below | covered, verified |
| Comparing the two bundles (audit) | Compares the C intervals at the 16 points of the check with the audit's values, and with the leaves of the primary bundle containing those points | No discrepancy |
| Review (Muse) | The two derivations | Both correct as they stand |

**Check bundle.** Its maker, ChatGPT, built it without seeing the primary bundle. It checks on rational boxes that the margin polynomials of the three lower bounds are positive over the whole range of μ, and encloses the five C values at 16 masses by two separate methods. It consists of a solver, which produces the result, and a reader, which re-reads it with different formulas.

| | Outcome | Tests (limit) |
|---|---|---:|
| solver | covered | 18 (128) |
| reader | verified; 4 bisections, depth 4 | 26 (256) |

The numbers match the paper estimates (18; at most 26; at most 4 levels). **These numbers do not mean the same as the test counts of the primary bundle.** The check confirms the paper inequalities and encloses points; it is not a covering by intervals.

## 8 What this example shows and does not show

**Shows.**

1. With the interval arithmetic, the bisection rule and the test limit held the same, the choice of what to measure split the same recount of the order into "covered including both ends with 8 leaves" and "out of budget without reaching the ends".
2. The difference came from measuring the vanishing differences divided by μ or by (1 − 2μ). The naive version failed to reach exactly the ends where the differences vanish.
3. With the ends excluded, the numbers of tests still differed by a factor of about 130 to 590.
4. The paper proofs and the box computation did not disagree anywhere: across two versions, two derivations and two re-readings.

**Does not show.**

1. **The order holds without the computation.** The computation is not a proof of the theorem. Two of the three readings of the GeoEnclosure version enclose expressions known to be positive before enclosing.
2. **The ratio of tests on the whole range W (about 117,000) is not a ratio of speed.** The naive version spent its budget on the thin slivers at the ends.
3. **The difference in tests is a difference from "this naive version".** Another naive formulation would give other numbers.
4. **The equality at μ = 1/2 is not shown by the computation.** It is the paper reflection.
5. The volume of the lobes and Eggleton's (1983) approximation, the three-dimensional shape, elliptical orbits, and the amount of mass transfer are not treated.
6. The values and the order are classical. This is one example.

## 9 Record of deviations and limitations

- **Amendment after preregistration (primary bundle).** The number of steps in the second phase of the bracketing procedure (§6). The registered versions were kept and all four were run under the same conditions.
- **An implementation detail not in the plan (primary bundle).** Bisection stops when no double-precision number lies between the two bracketing points. This is not a pass criterion but the way the procedure ends where it cannot bisect further, and it is written in the amendment record.
- **The two bundles ran at the same time on the research PC.** The check bundle was run while the re-reading of the primary bundle was in progress. Until then the practice had been "one bundle at a time on the research PC". The runner of the primary bundle had finished before the overlap, so its test counts and times are not affected. The times of the check bundle may be affected (its decisions and results do not depend on time).
- **A miss in the paper estimates.** The re-reading was slower than estimated (1 to 5 ms per leaf estimated; about 14 ms per leaf on artificial inputs).
- **Lapses of the audit.** The audit's checking scripts had three errors: (1) an inequality "margin ≥ 3/2" was checked as an equality; (2) at μ = 1/2, where L₁ lies at an end of the bisection interval, a wrong reference value was produced; (3) a term −μ(1 − μ), not in the definition, was added to φ₂ of the primary derivation. Each script was fixed and the check repeated; the derivations and records had no error.
- **What the audit did not check.** The audit did not reproduce the research-PC runs on its own machine (it re-read the registered ledgers), and did not reproduce the trial runs on artificial inputs (48 rows). That the two makers did not see each other's work rests on their own statements. The audit did not read the literature pages itself.
- **Evidence grade.** Everything is DIAGNOSTIC_ONLY.

## 10 Comparison with the classical literature (a check)

The comparison is not part of the pass criteria, and no literature value was used in any decision. The makers confirmed the following on page images of arXiv versions and similar sources (the journal pages and the classical books were not read).

| Content | Source (place confirmed) |
|---|---|
| The order C₁ > C₂ > C₃ > C₄ = C₅ and the equality at μ = 1/2 | Broćić & Frauenfelder, *Wrapped Floer homology and the restricted three-body problem*, §3.2, p. 11 (states the order) |
| Proofs of C₁ > C₂ and C₁ > C₃; C₄ = C₅ = 3 − μ + μ² (L₄, L₅ are the maximum) | Nicholls (2018), arXiv:1807.06351, pp. 4–5, Lemma 2 |
| Expansions at small μ (C₁ ≈ 3 + 3^{4/3}μ^{2/3} − 10μ/3, and so on) | Morais & Giuppone (2012), arXiv:1204.4718, eqs. (29)–(31) |

Neither maker found a paper proving C₂ > C₃ for all mass ratios. Whether the two proofs in this note (a concave function and a chord; reflection through the centre of mass) appear in the literature is not known. Szebehely (1967) and Murray & Dermott (1999) were not checked.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`, `examples/roche-lobe/`.

| Item | Branch / commit |
|---|---|
| Primary bundle (derivation, reproduction code, four versions) | `claude-code/roche-lobe-20261210` @ `ee41074` |
| Results of the primary bundle | `dig/roche-lobe-primary-result-20261210` @ `f706bb2` |
| Check bundle | `astra/roche-lobe-check-20261210` @ `0bfc30d` |
| Results of the check bundle | `dig/roche-lobe-check-result-20261210` @ `7503d41` |
| Rulings, audit records, reviews, the audit's check scripts | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/roche_lobe_20261210/` |

For the primary bundle, run `./build.sh`, then `run_case.py` and `verify_certificate.py` in turn. A C compiler and Python 3 are needed. The check bundle runs with the Python 3 standard library only.

## Use of AI

The primary bundle (derivation and reproduction code) was made by Claude Code (Anthropic) under the author's direction. The check bundle was made by ChatGPT (OpenAI) without seeing the primary bundle. The derivations were reviewed by Muse (Meta). The runs were made on a research PC, and the audits and the draft of this note were done by Claude (Anthropic). The choice of subject and range, the decisions on adoption, and responsibility for the content rest with the author.

## References

- Broćić & Frauenfelder, *Wrapped Floer homology and the restricted three-body problem*, doiserbia.nb.rs ft.aspx?id=0350-13022532001B (§3.2, p. 11 confirmed by the maker of the check bundle).
- Nicholls (2018), arXiv:1807.06351 (pp. 4–5 and Lemma 2 confirmed by the maker of the primary bundle).
- Morais & Giuppone (2012), arXiv:1204.4718 (eqs. (29)–(31) confirmed by the maker of the primary bundle).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25006930.
- K. Furuta, *GeoEnclosure Worked Example 2* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25021789.
- K. Furuta, *GeoEnclosure Worked Example 3* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25046672.
