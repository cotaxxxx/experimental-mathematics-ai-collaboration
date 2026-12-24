# GeoEnclosure Experimental Mathematics 7-4: How Close to Zero Can the Positive Energy Come in an M-Theory de Sitter Model? — An Additional Report to 7-3
## Widening the range from 22 to 200 columns of flux lowered the smallest positive value from 0.103 to 0.0061 (×10⁻³⁶ M₄⁴)

2026-12-24 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043

## Summary

Note 7-3 [2] counted the valleys with positive energy in the reference potential of the M-theory model of De Luca, Silverstein and Torroba [1]. This short additional report widens the range of the flux n₁ from 22 columns to 200 and **encloses in intervals, for each column, the first energy that is positive when g increases along the valley followed from [1].**

- In all 200 columns, both bundles showed the two neighbouring points between which V changes from negative to positive (400 points; 0 disagreements, 0 undecided). The points were chosen by a calculation with the primary bundle, and the same points were given to both.
- The smallest positive value is **V = 0.006145 × 10⁻³⁶ M₄⁴** (n₁ = −202/3, g_eff = 64466). It is about 1/17 of the smallest value in 7-3 and about 1/11,400 of the value at the reference flux of [1].
- It is about one sixth of the expected scale (about 0.035) if the lattice points of the flux hit the line V = 0 at random. Under that assumption, the chance of a value this small or smaller is about 16%. As the outcome of a search over 200 columns, it is not unusually small. (The range was chosen after the preview, so the 16% is a guide, not a statistical test.)

**The model and the mechanism are the work of the authors of [1].** They were not involved in this report. Only the reference potential was examined, without corrections. The smallest V is about 1/4,000 of the size of the corrections that [1] estimates for the reference flux, so **it is not known whether the energy with corrections is positive.** 200 is not a number of vacua. The evidence grade is DIAGNOSTIC_ONLY (for diagnosis).

![Figure 1](figure_7_4/fig_7_4_en.png)

**Figure 1.** Left: one point is one column; the height is the first positive V in that column (primary bundle, logarithmic scale). The red point is the smallest of the 200 columns, the black point the smallest of 7-3, and the yellow band the range of 7-3. Right (both axes logarithmic): the smallest value as columns are added from the center outward, one left and one right at a time (red), and the expected scale if the hits are random (gray dashed line). The vertical line marks the 22 columns of 7-3.

## 1　Question and range

The model, the symbols, the decisions and the two bundles are those of 7-3. A pair of flux values (n₁, g_eff) counts as one point, and n₂ = 2/3 and p′₃ = 20/3 are fixed at the values of [1]. As in 7-3, V is in units of 10⁻³⁶ M₄⁴. Written alone, g means g_eff.

- **Columns**: n₁ = 2/3 + 4k/3 with k = −100 to 99, 200 columns (|n₁| up to 398/3 ≈ 132.7). The 22 columns of 7-3 are in the middle.
- **Points**: g_eff has step 8. Following the valley of [1] while g increases, V changes from negative to positive. In each column we enclose two points: the one with V < 0 and its neighbour with V > 0.

The range was cut here because the internal space becomes smaller further out, and the assumptions of the model become weaker. In the audit's floating-point calculation the valley continues at least to |n₁| = 268.

The question of how close to 0 the energy can come by a choice of flux integers goes back to Bousso and Polchinski [3], and there is much work on it: ways of counting values near 0 [4], the difficulty of the search and fast methods for it [5], the arrangement of the values in another model [6], the statistics of vacua in other compactifications of M theory [7], and more. We claim nothing new in the idea. This is a record of an actual count in the model of [1].

## 2　Results

**Small V.** The five smallest of the first positive values.

| n₁ | g_eff | Primary bundle | Interval of the checker bundle |
|---:|---:|---:|---:|
| −202/3 | 64466 | 0.006145 | [0.0009, 0.0092] |
| −54 | 68906 | 0.07429 | [0.020, 0.120] |
| 22/3 (smallest of 7-3) | 79586 | 0.1026 | [0.046, 0.151] |
| −314/3 | 51282 | 0.1629 | [0.121, 0.197] |
| 254/3 | 58410 | 0.1698 | [0.123, 0.209] |

The interval of the smallest point is [0.0061449, 0.0061451] in the primary bundle. In both bundles, the interval of the smallest point lies below those of all the other 199 columns. The seven lengths of the internal space in that valley all differ by less than 20% from those in the valley at the reference flux of [1] (floating point).

**Overlap with 7-3.** At the 44 points of the 22 shared columns, the labels of the primary bundle are the same as in 7-3 and the intervals overlap.

**The scale expected for random hits.** Where V crosses 0, a step of 8 in g changes V by 4.8 to 41.4, depending on the column (4.8 to 5.9 in the 100 inner columns). If the lattice points hit the line V = 0 at random, the smallest value is on average about 1/Σ(1/s), where s is this change in each column (a guide for many columns). In detail: assume that the position u = (first positive V)/s is spread uniformly from 0 to 1 and that the columns are independent; then the chance that the smallest value is m or less is 1 − Π(1 − min(1, m/s)). Here s is measured as (first positive V) − (last negative V). The actual columns are fixed by formulas; they are not a lottery. Columns are added from the center, one left and one right at a time.

| Number of columns (from the center) | Smallest found | Expected scale |
|---:|---:|---:|
| 22 (7-3) | 0.103 | 0.25 |
| 50 | 0.103 | 0.10 |
| 100 | 0.074 | 0.051 |
| 200 | 0.0061 | 0.035 |

**"At random" is a rule of thumb.** The left and right columns (n₁ and −n₁) lie on nearly the same curve, and their lattices are only shifted by 4 (half a step). The 200 columns are therefore not independent, and the right count is 100 pairs. For the pairs, the place where the lattice points straddle the line V = 0 is at the border of a visible deviation from uniformity (Kolmogorov–Smirnov distance 0.136, probability 4.6%). Indeed, near n₁ ≈ ±98 on the left of Figure 1, points line up in smooth arcs. There the g at which V = 0 changes from one column to the next by very nearly 476, a multiple of 4, so the lattice points fall in almost the same way in each column. Even so, the expected scale above and the chance of 16% do not change when the pairs are taken into account.

This expectation was formed after looking at the 200 columns in floating point. We therefore fixed it first in the public record and then tested it on 103 columns with n₂ = 2, which had not been looked at. In 51 pairs no deviation from uniformity was seen (distance 0.090, probability 77%). The smallest value, 1.18 × 10⁶, is consistent with the expected scale, 1.63 × 10⁶ (for n₂ = 2 the internal space is much smaller and V is larger by many orders of magnitude). This test is the audit's floating-point calculation, without interval guarantee.

## 3　What this does not show

- That these pairs are solutions of M theory, or that V remains positive with corrections. [1] states that for other fluxes one must examine again whether the valley remains. We have not done so.
- A way toward the value of the observed universe. The size is still different by many orders of magnitude.
- That there is no smaller positive V elsewhere in a column. We examined only the one place where V changes from negative to positive along the valley followed from [1].
- Stability in directions other than the 11 variables, the lifetime of a valley, a number of vacua, or the probability that such a universe actually comes about.

## 4　Procedure, and changes from 7-3

- **The bundles are those of 7-3**, used without changing a character. Only two scripts were newly written, which choose the points and hand them to the bundles. One maker (Claude Code) wrote both, so a misunderstanding on the side of the scripts could enter both bundles. The audit read both scripts.
- The points were chosen by a floating-point calculation with the primary bundle. The checker bundle received only the list of points and followed the valley itself.
- **Settings of the checker bundle** were changed from the script. The reference lengths from which the calculation starts were reset for each column, and where the sign of V was not decided, the precision was raised in an order fixed beforehand. It was raised at only one point, which is the smallest one (undecided at the first stage, positive at the second). At the second stage the number of terms in the sum (1.6 × 10⁶) exceeds the upper limit assumed in the design of the bundle (1.4 × 10⁶). With the formula for the rounding error we checked that the error stays below one tenth of the margin provided.
- The answer-check model was not run again, because the bundles are the same as in 7-3.
- The calculation was made in the environment of Claude Code (4 cores): 5 min 32 s for the primary bundle, 19 min 12 s for the checker bundle.
- Before the design, the audit made a floating-point preview and knew the smallest point. The values of the preview were not written in the public record; only hashes were recorded beforehand, and the preview was not given to the maker of the scripts. It was opened after the results were in: the points are the same in all 200 columns, and the values of V differ by less than 4 × 10⁻⁷.
- For the 400 certificates in the ledger of the primary bundle, the audit recomputed with its own script that the conditions of the decision hold, with 0 errors. The intervals of the derivatives and of the infinite sum themselves are the primary bundle's calculation (the same limitation as in 7-3).
- **An error corrected in review.** The draft counted the 200 columns as independent and said that no deviation from uniformity was seen. That the left and right columns are not independent was known from 7-3, but the audit overlooked it. The rule fixed beforehand for the expectation also counted the columns as independent. The text above is a recount by pairs.
- The maker of the scripts is the conversation that made a review and the recomputation of 7-3, and knew the results of 7-3.

## 5　Reproduction

The design, the request, the seal record, the scripts, the tables of results and the comparison script are in the research repository github.com/cotaxxxx/experimental-mathematics-ai-collaboration, under `docs/series7_stability_width_20261221/`. The ledger is in the package of this report. The two bundles are in the package of 7-3 [2].

## Use of AI

- Design, audit, sealed answers, comparison, test of the expectation, figure, draft and English version: Claude (Anthropic)
- Scripts that hand the points to the two bundles, and the calculation: Claude Code (Anthropic, a separate conversation)
- Primary bundle: Codex (OpenAI); checker bundle: Muse (Meta). Both were made for 7-3
- Review of the English and Japanese versions: Gemini (Google) and Muse (Meta; the same product as the maker of the checker bundle)
- Literature search: Perplexity and Claude (Anthropic)
- Question, policy, rulings and the decision to publish: the author

## References

[1] G. B. De Luca, E. Silverstein, G. Torroba, "A Frontier de Sitter model in M theory", arXiv:2612.30255 (2026)
[2] K. Furuta, "GeoEnclosure Experimental Mathematics 7-3", Zenodo (2026), doi:【7-3 の公開のあとに入れる】
[3] R. Bousso, J. Polchinski, JHEP 06 (2000) 006, hep-th/0004134
[4] C. Asensio, A. Seguí, "A geometric-probabilistic method for counting low-lying states in the Bousso-Polchinski Landscape", arXiv:0812.3247
[5] N. Bao, R. Bousso, S. Jordan, B. Lackey, "Fast optimization algorithms and the cosmological constant", Phys. Rev. D 96, 103512 (2017), arXiv:1706.08503
[6] J. Halverson, J. Khoury, C. Long, "Small Vacuum Energy and Tunneling in a Modified Bousso-Polchinski Model", arXiv:2605.05357 (2026)
[7] B. S. Acharya, F. Denef, R. Valandro, "Statistics of M theory vacua", JHEP 06 (2005) 056, hep-th/0502060
