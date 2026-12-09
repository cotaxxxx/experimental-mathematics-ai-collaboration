# GeoEnclosure Worked Example 2: Lost the First Round, Won the Rematch
## The Roche limit with interval arithmetic: naive version 41,112 tests, first GeoEnclosure version out of budget, amended version 969 tests

2026-12-09 · DAYBREAK　/　**draft by chat (not yet confirmed by the Judge)** · English translation; the Japanese text is the original.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note, doi:10.5281/zenodo.24421364; Worked Example 1 (Lagrange points), doi:10.5281/zenodo.25006930.

## Abstract

The Roche limit is the smallest distance at which a satellite can stay unbroken by the tide of its planet. In the classical setting it is fixed by the place where a quantity μ is largest along the sequence of equilibrium figures. We determined that this maximum is unique, and enclosed its value and position in intervals, with three versions that share the interval arithmetic, the rule for bisecting boxes and the limit on the number of sign tests. Each version was run once on the research PC.

| | Outcome | Sign tests | CPU time |
|---|---|---:|---:|
| Naive version (encloses the equilibrium formulas as written) | covered | 41,112 | 7.52 s |
| GeoEnclosure version, first (as preregistered) | **reached the test budget, 431,529 boxes undecided** | 1,048,576 | 221.6 s |
| GeoEnclosure version, amended (changed after preregistration) | covered | 969 | 0.48 s |

The first round was lost. Unlike Worked Example 1, the naive version closed, and the GeoEnclosure version as preregistered lost to that naive version. It had chosen the right quantity to measure, but when enclosing that quantity over a box it enclosed two integrals separately and then subtracted. In the rematch, with the subtraction moved to the corner points of the box only, the number of sign tests fell to about 1/42 of the naive version. The amended version is a change made after preregistration and is recorded side by side with the result of the first version. Because the lost version was kept and run under the same conditions, the cause of the loss could be pinned to one change.

The intervals obtained are: maximum of μ ∈ [0.09009299710, 0.09009299714], axis ratios a₂/a₁ ∈ [0.51134280425, 0.51134280429] and a₃/a₁ ∈ [0.48257359817, 0.48257359821], distance coefficient ∈ [2.45517564465, 2.45517564488]. The values are classical, and this note claims no new theorem. An independent check by a different maker succeeded after its reader was amended. The evidence grade is DIAGNOSTIC_ONLY.

## 1 The problem and the role of this example

**Setting.** Only the classical Roche problem is treated. The satellite is a homogeneous incompressible fluid whose mass is negligible compared with the planet. The planet is a rigid sphere and acts as a point mass. The orbit is circular and the satellite rotates synchronously. The figure of the satellite is an ellipsoid with semi-axes a₁ ≥ a₂ ≥ a₃, where a₁ points to the planet and a₃ lies along the rotation axis.

Let Ω be the orbital angular velocity and ρ the density of the satellite, and put μ = Ω²/(πGρ). With the index symbols

```latex
A_i=a_1a_2a_3\int_0^\infty\frac{du}{(a_i^2+u)\,\Delta},\qquad
\Delta=\sqrt{(a_1^2+u)(a_2^2+u)(a_3^2+u)}
```

the condition of equilibrium is

```latex
\bigl(A_1-\tfrac32\mu\bigr)a_1^2=A_2a_2^2=\bigl(A_3+\tfrac12\mu\bigr)a_3^2 .
```

Writing a₁ = 1, b = a₂/a₁ and c = a₃/a₁, this says that the two expressions

```latex
\mu=\mu_1:=\frac{2(A_1-c^2A_3)}{3+c^2},\qquad
\mu=\mu_2:=\frac{2(b^2A_2-c^2A_3)}{c^2}
```

give the same value. The set of figures (b, c) with μ₁ = μ₂ is called the Roche sequence. The sphere (1, 1) is an equilibrium with μ = 0.

**The Roche limit.** As the satellite comes closer to the planet, Ω grows and so does μ. If μ has a maximum μ_max along the sequence, there is no equilibrium figure at any smaller distance. When planet and satellite have equal densities, the limiting distance measured in planetary radii R′ is d/R′ = (4/(3μ_max))^{1/3}.

**Scope of the claims.**

1. Along the Roche sequence μ attains a maximum, and exactly one figure attains it. That figure, μ_max and the distance coefficient are given as intervals.
2. In the range a₃/a₁ > 1/32 the sequence has no other local maximum of μ.
3. (Only if the additional criterion 6 holds.) For a₃/a₁ ∈ [1/32, 1) there is exactly one equilibrium figure for each a₃/a₁, and μ increases up to the maximum and decreases from there to the sphere.

Claim 3 could not be made this time (Section 6). The case of a non-zero mass ratio is not treated.

**Role.** GeoEnclosure is a methodology with three operations: decide what to measure (Measure), enclose the value (Enclose), read the sign (Read). The condition for a worked example is that a naive version and a GeoEnclosure version are both run under the same conditions and set side by side. The values have been classical since Roche, Darwin and Chandrasekhar; they are the test case and not the result. What is recorded is the difference between the versions and where that difference comes from.

## 2 What the three versions share

**Unknowns and domain.** The unknowns are (b, c). The domain of the ledger is D = {1/32 ≤ c ≤ 1, c ≤ b ≤ 1} and the root box is [1/32, 1]². A box whose upper end in b is at most its lower end in c lies outside the domain.

**The needle end.** Lemma N: an equilibrium figure with c ≤ 1/32 has μ ≤ 3/100. It is proved analytically. Nothing is claimed in this range about the shape of the sequence or the monotonicity of μ.

**The sphere end.** No lemma is used; the ledger includes c = 1. At the sphere both sides of the equilibrium condition vanish, but the stationarity expression does not (its value at the sphere is 64/225).

**The stationarity condition.** At a point where φ has a local maximum on the curve {h = 0}, φ_b h_c − φ_c h_b = 0 holds (Lagrange multipliers). The maximum is therefore a point where the equilibrium expression and the stationarity expression vanish together.

**Reading a box.** If over a box the interval of one of the two expressions does not contain zero, the box contains no maximum. If the sign cannot be read, the box is bisected. A box at which bisection stops is called a leaf. Around the maximum, the two-dimensional Krawczyk condition gives one box that contains exactly one zero (the K box).

**Quadrature.** After a change of variable, the integrals that occur in the index symbols and their derivatives fall into the family

```latex
I(p;k_2,k_3)=\int_0^1 t^{2p}\,(1-e_2t^2)^{-k_2/2}\,(1-e_3t^2)^{-k_3/2}\,dt,\qquad e_2=1-b^2,\ e_3=1-c^2 .
```

All derivatives of the integrand are non-negative, so on each sub-interval the 3-point Gauss rule is a lower bound and the 4-point Lobatto rule an upper bound. The integrals also increase in the parameters e₂ and e₃, so the enclosure over a box comes from its corner values. The mesh is fixed at 192 sub-intervals.

**Interval arithmetic.** IEEE 754 double precision, with both ends moved outward by one unit after every operation. Derivatives are carried as an interval set of the value and the first and second derivatives (jets in two variables up to second order). Boxes are stored as integer indices and can be recovered exactly as rational numbers.

**Bisection and budget.** The wider direction is bisected. The limit on sign tests is 2²⁰ = 1,048,576 per version. The limit is on the number of tests, not on time. All rules, constants and limits were fixed before the run.

**Pass criteria.** If the ledger satisfies five criteria (cover, leaf kinds, exactly one K box, position box inside the domain, lower end of μ above 3/100), claims 1 and 2 follow. If the GeoEnclosure version also satisfies criterion 6 (every leaf is closed either by the sign of the equilibrium expression or by "Ψ_b < 0 and the stationarity expression is non-zero"), claim 3 follows.

The three versions differ only in what Sections 3 to 5 describe: the quantity measured and the way it is enclosed.

## 3 What the naive version measures

- **Measure.** N₁ = μ₁ − μ₂ (the equilibrium condition as written) and N₂ = ∂_bμ₁ ∂_cμ₂ − ∂_cμ₁ ∂_bμ₂ (the stationarity expression).
- **Enclose.** The natural interval extension, and automatic differentiation of the formulas as they stand. No factoring of differences and no cancellation.
- **Read.** A box is closed by the sign of N₁ or of N₂.

## 4 What the GeoEnclosure version (first, as preregistered) measures

**Factor the difference.** From a_i²/(a_i²+u) − a_j²/(a_j²+u) = (a_i²−a_j²) u / ((a_i²+u)(a_j²+u)),

```latex
a_i^2A_i-a_j^2A_j=(a_i^2-a_j^2)\,B_{ij},\qquad
B_{ij}=a_1a_2a_3\int_0^\infty\frac{u\,du}{(a_i^2+u)(a_j^2+u)\,\Delta}>0 .
```

This is the form used in the classical literature. With B₁₃ = 2bc J₁₃ and B₂₃ = 2bc J₂₃,

```latex
J_{13}=\int_0^1\frac{t^2(1-t^2)\,dt}{(1-e_2t^2)^{1/2}(1-e_3t^2)^{3/2}},\qquad
J_{23}=\int_0^1\frac{t^2(1-t^2)\,dt}{(1-e_2t^2)^{3/2}(1-e_3t^2)^{3/2}} .
```

**Remove the positive factor.**

```latex
\mu_1-\mu_2=\frac{4b}{c\,(3+c^2)}\,\Psi,\qquad
\Psi=c^2(1-c^2)\,J_{13}-(3+c^2)(b^2-c^2)\,J_{23} .
```

The equilibrium condition is the same as Ψ = 0.

- **Measure.** Ψ, and S = Ψ_b m_c − Ψ_c m_b, where m = 4bc(1−c²)J₁₃/(3+c²) is the same quantity as μ₁.
- **Enclose.** The same kernel, interval extension and automatic differentiation as the naive version. Since J can be written J = I(p) − I(p+1), **the two integrals are enclosed separately over the box and then subtracted**.
- **Read.** A box is closed by the sign of Ψ or of S.

The preregistered document said of this version that "no subtraction of nearly equal quantities occurs". That was not correct (Section 5).

## 5 The amended GeoEnclosure version, and how the change came about

**What was seen before the change.** In trial runs after writing the code, the maker (Claude Code) ran a problem with artificial coefficients under a small budget. There the first version was seen to do worse than the naive version.

| Coefficients | Version | State (budget 32,768) | Sign tests | Undecided boxes |
|---|---|---|---:|---:|
| (1, 1) | naive | out of budget | 32,768 | 1,755 |
| (1, 1) | first | out of budget | 32,768 | 20,027 |
| (1, 1) | amended | covered | 1,302 | 0 |
| (16, 1) | naive | out of budget | 32,768 | 1,544 |
| (16, 1) | first | out of budget | 32,768 | 21,269 |
| (16, 1) | amended | covered | 792 | 0 |

The actual coefficients are (3, 1). What was seen were the runs with artificial coefficients and the widths of integrals that do not depend on the coefficients; Ψ, S, N₁, N₂ and μ of the actual problem were not evaluated.

**What was missing.**

1. If I(p) and I(p+1) are enclosed separately over a box and then subtracted, the width of the enclosure is the **sum** of the variations of the two integrals. The variation of J itself is their **difference**, which is far smaller on the needle side.
2. Even at a point of zero width, I(p) − I(p+1) is a subtraction of nearly equal quantities. At the needle end the integrals before subtraction are about 2.6×10⁵ and their difference about 2.5×10², a factor of about 10³.

**How it was changed.** J is treated as one weighted integral. Its integrand is non-negative and increasing in e₂ and e₃, so the enclosure over a box comes from the values at the corners of the box. Subtraction is done only at the corner points, where three ways of writing the same number,

```latex
\tilde I=I(p;k_2,k_3)-I(p+1;k_2,k_3)
=\frac{I(p;k_2,k_3-2)-(1-e_3)\,I(p;k_2,k_3)}{e_3}
=\frac{I(p;k_2-2,k_3)-(1-e_2)\,I(p;k_2,k_3)}{e_2}
```

are each enclosed; the largest lower bound and the smallest upper bound are taken. The second and third forms are used only when the divisor is positive and the exponent is at least 3 (at the sphere corner only the first is available). At every place, one of the available forms has little cancellation.

Only the way the integral J is enclosed was changed. The quantities measured (Ψ, S), the quadrature rule and mesh, the bisection of boxes, the budget and the pass criteria were not changed. After chat's audit, the Judge ruled that the first version be put back into the bundle and that the three versions be compared under the same conditions.

## 6 Result

The bundle was run once on the research PC (AMD Ryzen 9 9900X).

| | Naive | First | Amended |
|---|---:|---:|---:|
| State | covered | out of budget | covered |
| Sign tests | 41,112 | 1,048,576 | 969 |
| Undecided boxes | 0 | 431,529 | 0 |
| Leaves excluded by a sign | 20,406 | 308,191 | 451 |
| Box around the maximum (K box) | yes | yes | yes |
| Leaves settled as inside the K box | 59 | 0 | 6 |
| Leaves outside the domain | 211 | 636 | 31 |
| CPU time | 7.52 s | 221.6 s | 0.48 s |
| Width of the interval of μ over the K box | 1.1×10⁻¹⁰ | 4.2×10⁻¹⁰ | 2.4×10⁻¹¹ |

Intervals of the amended version:

| Quantity | Lower end | Upper end |
|---|---|---|
| Maximum of μ | 0.09009299710902523 | 0.09009299713349005 |
| a₂/a₁ | 0.5113428042552612 | 0.5113428042893731 |
| a₃/a₁ | 0.48257359817698153 | 0.482573598207369 |
| Distance coefficient d/R′ | 2.45517564465037 | 2.455175644872605 |

For every pair of versions the position boxes and the intervals of μ intersect. The naive and the amended version satisfy criteria 1 to 5, so claims 1 and 2 follow. The first version does not satisfy criterion 2 (every leaf closed).

**The naive version closed.** With artificial coefficients it left undecided boxes under a budget of 32,768, but with the actual coefficients it covered the domain in 41,112 tests. The paper estimate made beforehand was 6×10⁴ to 1.5×10⁵ tests for the naive version and 2×10³ to 5×10³ for the GeoEnclosure version. Both needed fewer. Chat's first guess, that the two sides vanishing together near the sphere would block the naive version, was wrong. The maker had expected as much in the preregistration.

**The first GeoEnclosure version lost.** It used up the budget and left 431,529 undecided boxes in the root box. The box around the maximum had been obtained at the 1,932nd test, and the interval of μ there was [0.0900929969, 0.0900929974]. So it could find and enclose the maximum. What it could not do was show that there is no maximum anywhere else. Large regions remained where the sign of Ψ could not be read however deeply the boxes were cut. The "width of the interval of μ" in the table is the value over the K box for all three versions.

**There is one difference from the amended version.** Whether J is enclosed as two separate integrals and subtracted, or as one weighted integral. That alone turned a computation that does not finish in 1,048,576 tests into one that finishes in 969. Compared with the naive version, this is about 1/42 in sign tests and about 1/16 in CPU time.

**Claim 3 could not be made.** Of the 451 leaves of the amended version excluded by a sign, 4 were closed by the sign of the stationarity expression S alone, without Ψ_b < 0 being read at the same time. All four lie on the needle side (c from 0.031 to 0.122, b from 0.046 to 0.152). As preregistered, criterion 6 is taken as not satisfied, and we do not claim that the sequence is a single curve or that μ is unimodal.

**The entrance check did not foretell the loss.** Before the production run, the widths of the enclosures were measured once at six points of zero width. The first version also met every criterion. At the point at the needle end its width was about 1,500 times that of the amended version, but inside the limit. A check at points of zero width did not tell whether the search over boxes of positive width would close.

## 7 Comparison with the classical values (a cross-check)

The comparison is not part of the pass criteria. Literature values were not used as interval centres or in any judgment.

| Literature value | Relation to the interval |
|---|---|
| μ_max = 0.090093 in Chandrasekhar (1969, book) | agrees within the rounding of the printed digits |
| μ_max = 0.090068 as printed in Chandrasekhar (1963, paper) | **does not agree** (difference 2.5×10⁻⁵) |
| Darwin (1906), coefficient 2.455 in the preface | agrees within rounding |
| Darwin (1906), coefficient 2.4553 in the abstract, 2.45539 and 2.45521 in the text | do not agree (the interval rounds to 2.45518) |
| Darwin (1906), axis ratios 10000 : 5114 : 4827 | differ by 1 in the last digit (the interval rounds to 5113 and 4826) |
| Roche, coefficient 2.44 | does not agree |

The coefficient varies in the literature: 2.44, 2.455, 2.4553 and others. The interval gives 2.45517564…. Darwin obtained 2.45539 and 2.45521 by two computations and adopted 2.4553. He attributes the difference from Roche's 2.44 to Roche's graphical computation. Of the two printed values 0.090068 and 0.090093, the one that fits the interval is the latter.

The sources were not all confirmed to the same degree. The 1963 paper, three pages of Roche's memoir and Darwin's abstract were read on page images. The body of Darwin's paper (preface and text) was read only as OCR text, and the 1969 book only as search snippets.

## 8 Audit and independent confirmation

| Check | Content | Outcome |
|---|---|---|
| Re-reading by the bundle (the maker's separate path) | Without loading the runner or the kernel, re-reads the 329,048 leaves excluded by a sign with a different quadrature rule, a different arrangement of the formulas and fixed-point integers | no contradiction, agrees |
| Re-run on chat's machine | The runner with the same bundle and the same inputs | for all three versions the ledgers and the K-box records agree with the research PC |
| Chat's reference value | The defining integrals computed separately (not a guaranteed enclosure) | μ = 0.0900929971 lies inside the intervals of all three versions |
| Review by Muse (Meta) | Eight items of the derivation | no error and no counterexample; four corrections of wording (below) |
| Check bundle by a different maker | Different formulas and different code (below) | succeeded after its reader was amended |

**The check bundle.** The maker is ChatGPT (GPT-6.2 Astra), working without sight of the primary bundle. It treats the equilibrium figure as the graph of a function of the single variable x = (a₃/a₁)² and shows, leaf by leaf, one of "μ is low", "increasing", "decreasing" or "concave" to obtain the uniqueness of the maximum. It consists of a solver that produces the result and a reader that re-reads it with a different panel division and integer arithmetic.

| | Outcome | Calls |
|---|---|---:|
| solver | covered | 1,335 |
| reader (as preregistered) | **unconfirmed**: on 2 of 76 leaves the reader's own enclosure could not read the sign | 22 |
| reader (amended after preregistration) | confirmed, all 76 leaves; 2 bisections | 1,381 |

- The reader as preregistered was unconfirmed. On no row were the solver's and the reader's intervals disjoint; the reader's enclosure was slightly wider.
- The amended reader was written after those two leaves had been seen. Its rule is general: a leaf that cannot be confirmed is bisected by the reader itself and read again. The two leaves are not singled out. The limits (depth 4, 8,192 calls) and the estimate were registered before the code. The reader's intervals are not narrowed by the solver's record.
- The two readers were each run once on the same registered ledger and set side by side. The solver was not run again.
- The intervals confirmed by the check are: maximum of μ ∈ [0.0900928974, 0.0900931358], a₂/a₁ ∈ [0.5113427639, 0.5113430023], a₃/a₁ ∈ [0.4825735092, 0.4825737476], distance coefficient ∈ [2.4551756382, 2.4551758766]. All four intervals of the primary bundle lie inside them. The check intervals are about four digits coarser than those of the primary bundle.
- The value 0.090068 printed in the 1963 paper lies outside the check interval as well.

**Corrections of wording from Muse's review.** None of them affects the conclusions, the code or the pass criteria. The bundle is not changed; they are recorded here.

1. In the proof of claim 3, a sentence was missing for the case where a zero lies at the left end of a leaf. It suffices to add that the neighbouring leaf on the left is of the same kind.
2. In the same proof, "the only equilibrium where the stationarity expression vanishes is the maximum" should be stated for the interior of the interval, excluding the end point c = 1/32.
3. The rough estimate of the cancellation factor, "the ratio of the two terms is (n−1)/(n−2)", holds in that form for n ≥ 3. For J₁₃ (n = 2) the behaviour on the needle side is logarithmic.
4. The factor (2p+3)/2 on the sphere side is the value of "term / difference"; under the definition in another section of the document (sum / difference) it is 2p+2.

Items 1 and 2 concern the wording of the proof of claim 3, which could not be made this time.

## 9 What this example shows and what it does not

**What it shows.**

1. Even with the interval arithmetic, the bisection rule and the test budget held equal, the choice of the measured quantity and of the enclosure splits the number of sign tests into 41,112 and 969.
2. Choosing the right quantity was not enough. With the same quantity, doing the subtraction over the box or at the corner points of the box split the outcome into "out of budget" and "969 tests". Structure can be used not only in Measure but also in Enclose.
3. **Because the lost version was kept and run under the same conditions, the cause could be pinned to one change.** Only the enclosure of the integral was changed; everything else is the same. The first version could enclose the maximum but could not discard the rest. Had the lost version been deleted, the cause would have remained a guess.
4. The difference was decided by whether boxes could be discarded while they were still wide. At points of zero width the enclosures of all three versions were narrow. The amended version discarded wide boxes as they were and finished with 451 leaves at depth 12. The naive version needed 20,406 leaves and depth 18. The first version could not read the sign on wide boxes and still had undecided boxes at depth 13.
5. The entrance check at points of zero width did not foretell the behaviour over boxes.

**What it does not show.**

1. **This is not an example of "the naive version stops".** The naive version closed in 7.5 seconds. What can be compared is the ratio of test counts.
2. **The GeoEnclosure version as preregistered lost.** The winner is a version changed after preregistration. One cannot say that giving a computation the name of the methodology makes it fast.
3. **GeoEnclosure did not find the fix.** The maker saw the loss with artificial coefficients, looked for the cause and made the change.
4. **Claim 3 is not shown.**
5. The values are classical. This is one case.

## 10 Record of deviations and limits

- **Change after preregistration (primary bundle).** The amended GeoEnclosure version was written after the trial runs with artificial coefficients had been seen. The first version was kept, run under the same conditions, and its loss left in the record.
- **Change after preregistration (check bundle).** The amended reader was written after the result of the first run on the research PC had been seen. The result of the reader as preregistered was kept as well.
- **The first launch stopped.** The first launch of the primary bundle stopped at a check before the production run (the interrupt test). Because of the way it was launched, the interrupt signal was ignored. Since the production run had never started, the Judge allowed a relaunch with the bundle unchanged. The result above comes from the second launch, with the handling of the signal restored to the default.
- **Chat's lapses.** In the audit of the check bundle, chat did not estimate whether the reader could read the actual leaves. In the ruling, chat wrote the literature value 0.090093 as that of the 1963 paper (the maker checked the page images and corrected it). In the audit of the primary result, chat wrote that "the first version could not obtain a K box"; this was wrong, it had obtained one. Muse pointed out the inconsistency in the draft of this note, and it was corrected against the record.
- **What chat did not verify.** Chat did not re-run the bundle's re-reading on the production output on its own machine (it relies on the record of the research PC). That the two makers did not see each other's work rests on their own statements.
- **Evidence grade.** Everything is DIAGNOSTIC_ONLY.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`, `examples/roche-limit/`.

| Item | Branch / commit |
|---|---|
| Primary bundle (verification method and reproduction code, three versions) | `claude-code/roche-limit-20261209` @ `2e9dbbb` |
| Result of the primary bundle | `dig/roche-limit-primary-result-20261209` @ `a819c22` |
| Check bundle (including the amended reader) | `astra/roche-limit-check-20261209` @ `151f1f0` |
| Result of the check bundle | `dig/roche-limit-check-result-20261209` @ `802c4a0` |
| Rulings, audit records and chat's checking code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/roche_20261209/` |

For the primary bundle, run `bash build.sh`, then the runner and the re-reading in turn. A C compiler and Python 3 are enough.

## Use of AI

The primary bundle (derivation of the verification method and reproduction code) was made by Claude Code (Anthropic) under the author's direction. The check bundle was made by ChatGPT (OpenAI) without sight of the primary bundle. The derivation was reviewed by Muse (Meta). The runs were done on the research PC; the audits and the draft of this note are by Claude (Anthropic). The choice of scope, the decisions on adoption and the responsibility for the content rest with the author.

## References

- É. Roche, Mémoire sur la figure d'une masse fluide, soumise à l'attraction d'un point éloigné, Académie des Sciences et Lettres de Montpellier, Mémoires de la Section des Sciences, tome 1 (1847–1850), p. 243 (three page images read).
- G. H. Darwin, On the Figure and Stability of a Liquid Satellite, Phil. Trans. R. Soc. A 206 (1906), 161–248 (read as OCR text only); abstract in Proc. R. Soc. A 77 (1906), 422–425.
- S. Chandrasekhar, The Equilibrium and the Stability of the Roche Ellipsoids, Astrophys. J. 138 (1963), 1182–1213.
- S. Chandrasekhar, *Ellipsoidal Figures of Equilibrium*, Yale University Press, 1969, chapter 8 (the book itself was not seen; search snippets only).
- G. Iurato, arXiv:1409.3858 (historical account).
- R. Krawczyk, Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken, Computing 4 (1969).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25006930.
