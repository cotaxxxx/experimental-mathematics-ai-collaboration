# GeoEnclosure Experimental Mathematics 7-3: Counting the Pairs of Flux Values (n₁, g_eff) with a Positive-Energy Valley in an M-Theory de Sitter Model — 4,048 Pairs
## The formulas of De Luca, Silverstein and Torroba are used as they are, and two flux values are varied. Both bundles showed a positive-energy valley for 887 pairs; with those shown by the primary bundle alone, the number is 967

(Draft) 2026-12-23 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 7-1 doi:10.5281/zenodo.25523451 (all versions)
- Experimental Mathematics 7-2 doi:10.5281/zenodo.25559898 (all versions)

## Summary

De Luca, Silverstein and Torroba presented a valley with positive energy, a candidate for metastable de Sitter space, in a concrete model of M theory [1]. **The model, the mechanism, the valley at the reference flux, and the existence of positive valleys at neighbouring values of g are all the work of those authors.** This note takes the formula of their reference potential as it is, varies two flux values, and counts where, and for how many pairs, the same property holds.

**Range.** One pair means one distinct lattice point (n₁, g_eff) (§2). We take 22 values of n₁ (from −14 to 14) and, in each column, 184 values of g_eff: 4,048 pairs in all. n₂ = 2/3 and p′₃ = 20/3 are fixed at the values of [1].

**What is measured.** For each pair: is there a valley (a local minimum in the 11 variables) that can be reached by following the valley of [1], and is its energy V positive or negative? Every pair reported as having a valley carries interval-arithmetic evidence (for diagnosis).

**Results.** Two separately built implementations ("bundles") are compared.

| | Primary bundle | Checker bundle |
|---|---:|---:|
| Valley, V > 0 | 967 | 887 |
| Valley, V < 0 | 1,925 | 1,925 |
| No valley found (not a proof that there is none) | 1,156 | 1,156 |
| Undecided | 0 | 80 |

- The two labels are identical for 3,968 pairs. For the remaining 80, the primary bundle shows a valley with V > 0 and the checker bundle is undecided; in every column these are the last 3 or 4 of the primary bundle's positive valleys on the side of large g. There was no pair with opposite signs of V, and no pair for which one bundle showed a valley and the other found none.
- In the primary bundle, the positive valleys number 43 to 45 for each n₁ and are consecutive on the lattice points examined. At the lower end V crosses 0; at the upper end no valley is found any more.
- Among the 967 pairs the primary bundle labels positive, the smallest V is 0.1026 × 10⁻³⁶ M₄⁴, about 1/684 of the value at the reference flux of [1] (70.19 × 10⁻³⁶ as computed by the primary bundle).
- The curve of g at which V = 0 can be explained by a slope formula derived from the potential (§5). The columns at n₁ and −n₁ nearly coincide, so the 22 columns are in effect 11 curves.
- The values of V at neighbouring g, and their increments, agree with those printed in [1] to every digit given there.

**Cautions.** Only the reference potential of [1] was examined. The corrections that [1] estimates for the reference flux were not examined for the other pairs. 967 is not a number of vacua of M theory. The evidence grade of the computational records is DIAGNOSTIC_ONLY (for diagnosis; not treated as a mathematical proof).

![Figure 1](figure_7_3/map_7_3_en.png)

**Figure 1.** Results for the 4,048 pairs. Each small square is one pair, that is, one lattice point (n₁, g_eff). Blue: both bundles showed a valley with V > 0. Orange: only the primary bundle did. Gray: a valley with V < 0. White: no valley was found (not a proof that there is none). Red circle: the reference flux of [1]. Black circle: the smallest positive V among the 967 pairs. Black line: the curve fitted to the values of g at which V = 0 (§5).

## 1　Where this note stands

**What [1] already shows.**
- At the reference flux g = 79968, n₁ = n₂ = 2/3 there is a valley, with V ≈ 7.02 × 10⁻³⁵ M₄⁴. Near that valley the authors estimate corrections and discuss stability, stating their assumptions. Interval arithmetic is used for some of the checks; the energy comparison near the valley is in floating point.
- **Positive valleys also exist at neighbouring values, where only g is changed (§5.5).** The text gives values for g = 79976, 79864 and 79856, and the sign of V changes between 79856 and 79864. The code (`section5/check_flux_steps.py`) computes 16 points from 79856 to 79976. In this note, 15 of them have V > 0 in both bundles, and 1 has V < 0 in both bundles.
- **The mechanism by which the range of positive valleys has two ends (§4.3, equations (4.19)–(4.23)).** In a three-term formula that neglects the shears, the lower end is V = 0 and the upper end is where the valley and the pass merge.
- The six flux coefficients can each be shifted independently by 8 (Appendix A.5), and the step of n₁ is 4/3 (the supplement `Sector.md`).

**Other prior work.**
- Bousso and Polchinski argued that choosing flux integers divides the vacuum energy finely [2]. Counting flux vacua and their distribution is the subject of a series of studies by Douglas and others [3, 4].
- **That a de Sitter band appears in the plane of two flux integers, between the line V = 0 and the line where vacua disappear, was drawn for a simple model by Brown, Dahlen and Masoumi ([5], Figure 2, right).** Figure 1 here is a map of the same kind. White in Figure 1, however, means "not found", not "does not exist".
- Schwartz uses the Krawczyk test and interval arithmetic to show the existence of flux vacua in other models [6] (a preliminary draft).

**What this note does:** it extends the calculation of [1] to 22 columns, examines the number and the position of the positive valleys for the 4,048 pairs of a fixed range, and compares two implementations. The evidence (for diagnosis) is in the ledgers (§8).

Within what we searched, we found no publication giving a map of this model with n₁ varied, the upper end in g, or the number of positive valleys. The search was not exhaustive. We claim no priority. The author is not a specialist in this field.

The authors of [1] were not involved in this note. Any error in how their formulas are used or read is the responsibility of this note.

Notes 7-1 and 7-2 examined circular orbits in quantum-corrected spacetimes. The model here is a different one. What they share is only the question: over how wide a range of the parameters does something stable remain?

## 2　Model

There are 11 variables: the lengths X, Y, U, V_ℓ, F, W, Z > 0, the shears d_x, d_y, d_w, and the wall amplitude b. Lengths are measured with ℓ₁₁ = 1, and q = (2π)³. V_ℓ is the length V of [1], renamed to keep it apart from the energy V (V_ref in [1]). Equations (4.7), (4.15) and (4.16) of [1] were rewritten in the following form.

- a = 4F/(XY),　ℓ = 8q/(U V_ℓ F Z)
- r₁ = q n₁/(X V_ℓ W Z),　r₂ = q n₂/(Y U W Z),　r₃ = q(g_eff + 16b²)/(X Y F Z)
- T = ¼[(a − ℓ)² + ℓ²(d_x² + d_y² + d_w²) + (r₁ − ℓd_w d_x)² + (r₂ + ℓd_w d_y)² + (r₃ − ℓd_x d_y)²] + (2q/Z)[1/(3X²U²) + 16b²/(X²Y²)]
- D = c Σ R⁻¹¹, c = 64(2π)⁸ Γ(11/2)/π^(11/2). The sum runs over all (u, v, t, s, z) ∈ (ℤ + ½)⁵, with R² = (Uu)² + (V_ℓ v)² + (F(t − 5s/6) + d_w W s)² + (W s)² + (Z z)²
- V/M₄⁴ = 8(2π)⁸ (T − D)/(X Y U V_ℓ F W Z)

The last formula is (4.7) of [1], which gives V_ref/M₄², converted to units of M₄⁴: V/M₄⁴ = κ₁₁²(T − D)/Vol₇ (Vol₇ = XYUV_ℓFWZ/16, 2κ₁₁² = (2π)⁸).

T collects the terms from curvature, fluxes, walls and so on; D is the Casimir energy term. At the reference flux of [1] the two nearly cancel, and the difference is about 1/1000 of D.

**The wall amplitude.** b enters only as b², so the first derivative in the direction of b is 0 at b = 0. In every valley examined, the curvature in the direction of b was positive (checked with intervals for each pair). At b = 0 the mixed second derivatives of b with the other variables are also 0. Hence a valley in the 10 variables, together with positive curvature in the direction of b, is a valley in the 11 variables, and a problem in 10 variables remains. Besides the 11 variables of [1], the potential has three flat directions (the wall angle θ_s and two axions). Below, "valley" means a minimum in the 11 variables.

**The fluxes that are varied.** Equation (4.9) of [1] is n_i = p_i − p′_i p′₃/c₀, g_eff = g + p′₁p′₂/c₀ (c₀ = −8, p′₃ = 20/3). Keeping the rules of Appendix A.5 (p₁, p₂, p′₁, p′₂ leave remainder 4 on division by 8, and g is a multiple of 8) and fixing n₂ = 2/3:
- n₁ = 2/3 + 4k/3 (k an integer). We took the 22 values from k = −11 to 10.
- g_eff has step 8, and its remainder on division by 8 is 2 or 6, determined by n₁. We took the 184 values between 78800 and 80272.

The column of [1] is n₁ = 2/3, g_eff = g − 2. From here on g means g_eff, and the g of [1] is written "the g of [1]".

**The unit of counting.** What we count are distinct lattice points (n₁, g_eff). With p′₃ fixed, the reference potential depends on the original coefficients only through (n₁, n₂, g_eff). One set of representatives,
- p₁ = 4 + 8k, p′₁ = −4 − 8k, p₂ = 4, p′₂ = −4, the g of [1] = g_eff + 2 + 4k,

gives all 4,048 pairs (checked separately by the audit and by the reviewer Codex). More than one set of integers gives the same lattice point. For example, adding (40, −48, 24) to (p₁, p′₁, the g of [1]) gives the same point. So neither 4,048 nor 967 is a number of sets of integers, or a number of physically different solutions. When p′₁ is changed, the shears d are measured in the coordinates adapted to it (supplement `Sector.md` §4).

The range was cut for computational convenience; its edges are not natural ones. Pairs with |n₁| > 14, or with other values of n₂, were not examined. [1] states that steps of 8 preserve the data of the wall gauge fields and the field data fixed on the surfaces surrounding the OM5 planes (the links). We did not check any other condition pair by pair.

## 3　Decisions

| Label | Meaning | Evidence required |
|---|---|---|
| P | Valley with V > 0 | Exactly one stationary point in a box (Krawczyk test), Hessian positive definite on the whole box, interval of V positive |
| N | Valley with V < 0 | The same, with the interval of V negative |
| X | No valley found | The fixed search was carried to its end and found none. **Not a proof that there is none** |
| U | Undecided | An approximate valley exists but the evidence is incomplete, or the calculation failed |

We looked only for valleys that can be reached from the valley of [1] by changing g and n₁ little by little. Whether there are other valleys elsewhere was not examined. The infinite sum D is cut off, and bounds on the discarded part (value, first and second derivatives) are added to the intervals.

**Answer-check model.** V(t) = A t⁶ − B t⁷ + C t⁸ (t > 0; A, B, C > 0). Both the formula and the criteria are those of (4.19)–(4.23) in [1]; t corresponds to x = ρ⁻³ there. What was made for this note is the table of 4,048 integer triples A, B, C. A valley exists when 49B² > 192AC, and V > 0 there if in addition B² < 4AC, so the answers are decided exactly by integer arithmetic. The answers were sealed with SHA-256 before anything was handed to the makers, who were asked not to answer by these formulas. Because the model has one variable, it does not test the calculation in 10 variables or the infinite sum.

**Evidence grade.** The interval evidence assumes that the scripts and the package work correctly. Their correctness has not been formally verified, so we do not call the evidence a proof and grade it DIAGNOSTIC_ONLY.

**A sealed reference for the main problem.** The audit (the role responsible for the design, the audit and the comparisons; in this experiment, the AI Claude) computed the labels of the main problem in floating point with a separate script and sealed them before opening the results of the bundles. They carry no interval guarantee and serve only as a reference.

## 4　Two bundles

- **Primary bundle (the GeoEnclosure 0.6.0 package and parts written for this purpose).** For the test "exactly one stationary point in the box" it uses the package's Krawczyk function in 10 variables (11, with g added, where it encloses the g at which V = 0). The infinite sum is split between two representations (theta transformation). The scaled formulas, the derivatives up to second order, the rounding to significant digits and the ledger of the main problem were written by the maker.
- **Checker bundle (standard library only).** Written without seeing the package. The infinite sum is added directly. The central value of the lattice sum is computed in ordinary floating point, and a bound on the rounding error is added as a margin. It uses affine forms, which keep track of the relations between the variables.

Production ran on the research PC, in isolation without a network.

| | Parallel processes | Time |
|---|---:|---:|
| Primary bundle | 20 | 4 min 35 s (plus 4 min to replay the ledger) |
| Checker bundle | 10 | 1 h 50 min |

The rules and the script for the comparison were fixed before the results of either production run were opened. The two bundles were built separately, but the audit passed on some information while they were being made (§7).

## 5　Results

**Comparison.**
- Main problem: the labels are identical for 3,968 pairs; for 80 pairs the primary bundle has P and the checker bundle U. No pair has P in one and N in the other, and no pair has a valley (P or N) in one and X in the other. For the 2,812 pairs where both show a valley, the interval of V of the primary bundle always lies inside that of the checker bundle. The audit's sealed reference has the same label as the primary bundle for all 4,048 pairs.
- Answer check: both bundles have 0 errors in the 4,025 cases they decided. The undecided cases are 23: the 22 in which V is exactly 0 and the 1 in which the valley disappears exactly. "Cannot be decided" is the right answer there.
- The median width of the interval of V is 1.3 × 10⁻⁷ for the primary bundle (over its 2,892 pairs P and N) and 0.074 for the checker bundle (likewise 2,812 pairs), in units of 10⁻³⁶ M₄⁴.
- Reading of the ledger: the audit read the production ledger of the primary bundle (8,120 lines) again with its own script, in exact integer arithmetic. For all 2,892 pairs of the main problem, the 22 enclosures of the g at which V = 0, and 3,180 cases of the answer check, it derived once more, from the numbers in the ledger, that there is exactly one stationary point in the box, that the Hessian is positive definite on the whole box, and the sign of V (for the g at which V = 0, that the interval of V contains 0). There were 0 errors. The intervals of the derivatives and of the infinite sum recorded in the ledger, however, are the primary bundle's own calculation, and this reading did not derive them again. For 238 pairs, V, the gradient and the curvature at the center of the box were compared with the audit's floating-point calculation, and they agreed.
- Recomputation: after the first draft, the AI Claude that had reviewed it (in a conversation separate from the audit) wrote another script from the formulas of §2 and recomputed the 4,048 pairs in floating point. We call this "the recomputation" below. It followed the valley to every lattice point below the g at which it calculated that the valley disappears, and gave X to all points above that g without searching each of them. Its labels are the same as those of the primary bundle for all 4,048 pairs, and its values of V agree with the primary bundle's intervals to within 5 × 10⁻⁷ (in units of 10⁻³⁶ M₄⁴; compared by the audit). It has no interval guarantee, and it was made after the results were known.

**Comparison with the values in [1]** (in units of 10⁻³⁶ M₄⁴; column n₁ = 2/3).

| g of [1] | [1] | This note (primary bundle) |
|---|---:|---:|
| 79856 | −1.15 | −1.151 |
| 79864 | +4.42 | +4.423 |
| 79968 | 70.2 | 70.188 |
| Increase from 79968 to 79976 | 4.55 | 4.548 |

**Shape of the band.** In the primary bundle, as g increases, N, P and X appear once each in this order in every column (in the checker bundle, 3 or 4 U come between P and X). The number of P in the primary bundle is 43 (3 columns), 44 (17 columns) or 45 (2 columns), 967 in all. In the column of [1] it is 43, from 79864 to 80200 in the g of [1].

**The lower end.** The g at which V = 0 (treating g as a continuous variable) was enclosed in all 22 columns. In the column of [1] it lies in [79855.64323, 79855.64327] (primary bundle; add 2 to both ends for the g of [1]). The values of the 22 columns fit the following formula to within 0.08.

  g₀ ≈ 79857.85 − 5.100 n₁² + 0.00081 n₁⁴

The coefficients were determined by fitting, but the shape of the curve can be explained from the formula of the potential. In a valley the first derivatives of V are 0, so the slope of the line V = 0 is determined only by the terms that contain n₁² and g directly. Neglecting the shears d,

  dg₀/d(n₁²) ≈ −(Y F/(V_ℓ W))²/(2g₀).

The right-hand side is −5.106 at n₁ = 2/3 and −4.789 at n₁ = 14 (recomputation). Joining the slopes at the points V = 0 by a polynomial of degree 4 in n₁² and integrating from n₁ = 2/3 reproduces g₀ to within 0.0005 in all 22 columns (floating point; about 0.0003 in the 11 columns with n₁ > 0). The fitted formula above may be regarded as a summary of this.

**Left and right columns.** The columns at n₁ and −n₁ nearly coincide. The centers of the intervals enclosing the g at which V = 0 differ by at most 0.00016 (primary bundle); allowing for the widths of the intervals, the difference is at most 0.00019. The two columns are not exactly the same, because n₂ is fixed. The 22 columns are in effect 11 curves.

**The upper end.** The g at which the valley disappears could not be enclosed rigorously. In floating point it is 80204.49 in the column of [1] (the audit's calculation and the recomputation agree). If it lies between the last pair for which a valley was shown and the first for which none was found, its distance from the lower end is between 342 and 362 in every column. As n₁ moves from near 0 out to ±14, the lower end of the band falls by 966. The distance between the ends varies little, from 348.8 to 354.7 depending on the column (recomputation).

**Small V.** The pairs with the smallest positive V.

| n₁ | g (g_eff) | V (10⁻³⁶ M₄⁴, primary bundle) | Interval of the checker bundle |
|---:|---:|---:|---:|
| 22/3 | 79586 | 0.1026 | [0.046, 0.151] |
| −2 | 79838 | 0.3490 | [0.292, 0.398] |
| −14 | 78890 | 0.4692 | [0.411, 0.518] |

The smallest is about 1/43 of 4.42, the smallest positive value printed in [1]. When only g is changed, V changes by about 5.3 to 5.6 in the single step in which it crosses 0 (from the last N to the first P). When n₁ is changed as well, the crossing falls at a different place in each column, and smaller values appear. This can be seen as a small example of the idea of [2].

**Compared with the corrections.** For corrections of the same size, the smaller V is, the larger their relative effect. For the reference flux, [1] estimates the corrections to be within 279 ppm of D (equation (5.44)). This is not an estimate for the other pairs; but if, as a rough guide, the same proportion is applied to all of them, V is smaller than that amount for 91 of the 967 pairs (the audit's calculation and the recomputation agree). The three pairs in the table above are among them. We cannot say that the true energy of these pairs is positive.

## 6　What this shows and what it does not

**It shows:**
- For the reference potential of [1], the positive valleys that [1] showed in one column are present in all 22 columns examined. Of the 4,048 pairs of the fixed range, positive valleys were shown for 967 by the primary bundle, and for 887 by both bundles.

**It does not show:**
- That these pairs are solutions of M theory. [1] estimates the corrections for the reference flux (its supplement also has a comparison covering |n₁| ≤ 2/3, 79964 ≤ g_eff ≤ 79972 together) and states that for other fluxes one must examine again whether the valley remains. This note has not done so.
- A number of vacua, or a probability. We counted only the lattice points (n₁, g_eff) of a fixed range.
- Stability in directions other than the 11 variables (the three flat directions, or deformations that are not uniform over the internal space).
- The lifetime of a valley. Near the upper end the barrier between the valley and the pass becomes low. Neither the height of the barrier nor the rate of decay was examined.
- That there is no valley where none was found, or that there are no valleys other than the ones followed.
- Any relation to the value in the observed universe.

## 7　Record of deviations, failures and corrections

- **The primary bundle is its second version.** In the trial of the first version, all 17 pairs of the main problem were undecided, because the reciprocals of numbers of about 7 × 10²¹ were rounded with a coarse absolute step. The maker stopped on its own and named the cause. Scaling the formulas and rounding to significant digits solved it.
- **The checker bundle is its third version.** In the first version the infinite sum used in the search for valleys was coarse, and the g at which the valley disappears was off by about 4. The proof of the bound on the tail of the infinite sum also contained an inequality that does not hold in general. The second version corrected the proof, but it restarted the search from a valley that was about to vanish, so a defect remained: X was returned where a valley exists. The third version removed it.
- **What the audit told the maker of the checker bundle.** When asking for corrections, the audit said that the g at which the valley disappears was off by about 4, and that valleys exist beyond g = 80200 in the column n₁ = 2/3. It did not give the correct value. The approximate value of the third version was 80204.38–80204.52. The audit's value at that time, 80204.44, was slightly off because its cut-off of the lattice sum was coarse; recalculated, it is 80204.49, still within this range. (Every g in this item is g_eff. The last pair for which a valley was shown has g_eff = 80198, which is 80200 in the g of [1].)
- **Gaps in the specification.** The specification written by the audit did not separate X and U well enough, and under the rules of the first version of the primary bundle X could never appear. This was made good in the request for corrections.
- **The production run of the checker bundle stopped once.** With 20 parallel processes the memory ran out and the run was killed. No results came out. The audit wrote a script that runs the bundle with less memory, without changing its calculation, and the run was repeated with 10 processes. The audit had not estimated the memory before the run.
- **The audit's preview.** At the design stage the audit made a floating-point preview (which predicted 967 positive valleys) and knew it when auditing the two bundles. The preview was in the public research repository. The makers were asked in writing not to look at it.
- **The code of [1].** The audit read the code of [1] during preparation (without running it). It was not given to the makers, who were asked not to look at it.
- **How [1] was read.** The audit read the text of [1] through a summarising tool, only the sections it needed. Equation (4.9) and Appendix A.5 were also compared with a transcription from the original made by the AI used for searching. For the rewriting of the potential (equations (4.7), (4.15), (4.16)), the audit's check was that the table in §5 reproduces the values of [1] to every printed digit. Later the reviewer Codex confirmed by algebraic calculation that the formulas are the same as in the original, including the coefficients, the signs and the ranges of the sums.
- **Corrections to the first draft.** Three reviews (Gemini, Claude Code, Codex) led to corrections. The main errors were: writing of the neighbouring valleys, which [1] had already shown, as if they were a result of this note; not giving the source of the formula used in the answer check; leaving the unit of counting vague; and writing only "0 disagreements" although 80 pairs were undecided. The results of the bundles were not changed.
- **What is not independent.** The Claude that made the review and the recomputation is the same product as the audit, and also wrote the second draft. The Codex that made a review is the same product as the maker of the primary bundle. Each worked in a separate conversation.

## 8　Reproduction

The design, the specification, the requests, the audit records, the results of the two bundles, the sealed answers, and the scripts for the comparison and the figure are in the research repository github.com/cotaxxxx/experimental-mathematics-ai-collaboration, under `docs/series7_stability_width_20261221/` (results in `result_7_3/`; the script and the tables of the recomputation in `note_7_3/recompute/`, which also give the range in each column and representative integers for each pair). The two bundles, the ledgers, and the script and tables of the recomputation are included, with an explanation of how to read them, in the reproduction package to be published with this note.

## Use of AI

- Design, audit, sealed answers, comparison, the script that ran the checker bundle, the figure, the first draft, the final editing and the English version: Claude (Anthropic)
- Primary bundle: Codex (OpenAI)
- Checker bundle: Muse (Meta)
- Operation of the research PC: ChatGPT (OpenAI; a conversation separate from the maker)
- Reviews of the Japanese draft: Gemini (Google), Claude Code (Anthropic) and Codex (OpenAI; the same product as the maker of the primary bundle, in a separate conversation)
- Review of the English version and its figure: Gemini (Google), and Codex (OpenAI; a separate conversation, which reached its usage limit before the report was finished; its interim findings were used)
- Writing of the second draft, and "the recomputation" of §5: Claude Code (Anthropic; the same conversation as the review)
- Search for prior work: Perplexity and Claude
- Question, policy, rulings and the decision to publish: the author
- The model of [1] was itself developed by its authors with a model of OpenAI and checked by them, as section 1.2 of [1] states

## References

[1] G. B. De Luca, E. Silverstein, G. Torroba, "A Frontier de Sitter model in M theory", arXiv:2612.30255 (2026). Code: github.com/gbdl/ds-frontier
[2] R. Bousso, J. Polchinski, "Quantization of Four-form Fluxes and Dynamical Neutralization of the Cosmological Constant", JHEP 06 (2000) 006, hep-th/0004134
[3] M. R. Douglas, "The statistics of string/M theory vacua", JHEP 05 (2003) 046, hep-th/0303194
[4] S. Ashok, M. R. Douglas, "Counting flux vacua", JHEP 01 (2004) 060, hep-th/0307049
[5] A. R. Brown, A. Dahlen, A. Masoumi, "Flux compactifications on (S²)^N", Phys. Rev. D 90, 045016 (2014), arXiv:1401.7321
[6] M. D. Schwartz, "Exact methods for string flux vacua", preliminary draft dated October 1, 2026 (the author states that it is still being checked), bootloops.ai/stringvac.pdf
