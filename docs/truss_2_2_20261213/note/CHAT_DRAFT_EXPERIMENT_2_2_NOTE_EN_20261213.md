# GeoEnclosure Experiment 2-2: The Shallow Two-Bar Truss — Changing What Is Measured, the Run over All Cells Finished in About Three Minutes
## The two methods agree wherever both give a count. In range ②, the projective method classifies 142 additional cells

2026-12-13 · DAYBREAK · Version 1.0 (the English text is authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 2-1 (the same truss, the same cells) doi:10.5281/zenodo.25141560
- Worked Example 1 (planar equilibria of the restricted three-body problem) doi:10.5281/zenodo.25006930

## Summary

GeoEnclosure is a way of working built from existing theory, in three steps: **decide what to measure**, **enclose the values** with interval arithmetic, and **read the signs**, recording every decision in a ledger. This note is the second report of the second series (structural mechanics). It does not claim to prove any count. The evidence grade is DIAGNOSTIC_ONLY.

**The problem is the same as in 2-1.** Two springs form a shallow arch with supports at A = (−1, 0) and B = (1, 0), height 1/5, spring constant 1 and natural length L = √(26/25). A fixed load P = (Px, Py) acts at the movable apex p = (x, y). Equilibrium means

  2p − L((p − A)/r + (p − B)/s) = P,  r = |p − A|, s = |p − B|.

The force is undefined at the two supports, which lie outside the position domain. Each of two load rectangles is split into 64 × 64 closed cells. A cell is counted only if one number k of equilibria holds for every load in the cell; otherwise it is undecided.
- Range ①: |Px| ≤ 3/10, |Py| ≤ 3/400. Both bar lengths must lie in the closed interval [4L/5, 6L/5].
- Range ②: |Px|, |Py| ≤ 3/2. There is no further restriction on position.

**What changed is what we measured.** 2-1 searched the plane of apex positions with interval boxes. 2-2 describes each position by its distances to the supports and a direction, given by a unit pair (c, d) with opposite pairs identified. This leaves one continuous, compact parameter. For each direction the possible signs of an auxiliary quantity T are tested separately. With T ≠ 0, each admissible root on a given branch corresponds to one equilibrium, and conversely. If the calculation cannot rule out an admissible solution with T = 0, the cell is left undecided. The parameter is covered by at most three chart–branch combinations, each divided into 256 fixed closed sectors. No adaptive search in position space remains. With this fixed-sector formulation, the run over all cells of both ranges finished in about three minutes (176 s) in Python; 392 and 720 cells remained undecided. This is not faster than 2-1: the C++ rematch of 2-1 took 28.2 s for three settings and a reader. The languages and the work differ, and no speed comparison is made.

**Results** (research PC, one run, Python with Arb at 128 bits):

| | ① | ② |
|---|---:|---:|
| Counted cells | 3,704 (1 equilibrium: 1,240; 3: 2,464) | 3,376 (1: 1,420; 2: 1,900; 4: 56) |
| Undecided cells | 392 (`SIGN`) | 720 (`SIGN` 180; `SINGULARITY` 540) |
| Run time before observation replay | 56 s | 120 s |

**Against the published 2-1 results** (the union of its six published primary runs):

| | ① | ② |
|---|---:|---:|
| Cells counted by both | 3,704 | 3,234 |
| **Cells with different counts** | **0** | **0** |
| Counted only by 2-2 | 0 | 142 (2 equilibria: 110; 4: 32) |
| Counted only by 2-1 | 156 | 332 |
| Counted by neither | 236 | 388 |

In range ②, 2-2 alone classified 3,376 cells and the six-run union of 2-1 classified 3,566. Each covered cells the other missed. Together they classified 3,708 of 4,096 cells, reducing the undecided set from 530 to 388. The 24 cells where 2-1 found four equilibria were all counted as four again, and 32 more cells were counted as four.

The new method came from building a reusable GeoEnclosure software package: Experiment 2-1 was one of its acceptance problems (§4). The headers were committed before the classifiers, and the full run was done once.

## 1　Place of this note

2-1 compared three settings of the same plane search and found that revising the shared search and certification rules cut the undecided cells to about one fifth. It also showed, by a hand calculation, that some cells cannot be given a single count at all: in range ②, each of the four closed cells sharing the origin contains loads with three, four and five equilibria.

2-2 keeps the problem, the cells and the claim format, and changes the first GeoEnclosure step: what is measured. We compared two mathematical formulations implemented in separate programs. The developer of 2-2 also developed 2-1 and knew its published results (§9). The classifier read no published counts, maps or candidate positions, and the audit's comparison script was committed before the results arrived.

## 2　What is measured: one projective parameter

**Reflection.** Reflecting the load in either coordinate axis maps solutions one-to-one to solutions of the reflected load (interchanging the supports when needed). So we use a = |Px|/2 and b = |Py|/2. This keeps the count for every single load, including loads on the axes. A cell that crosses an axis still maps to a connected rectangle in (a, b).

**Distances.** Put m = (r + s)/2 ≥ 1, n = (r − s)/2 with |n| ≤ 1, and D = m² − n² = rs > 0. Then x = mn and y² = (m² − 1)(1 − n²).

**Direction.** Choose a unit pair (c, d), up to a common sign, with d² = (m² − 1)/D, c² = (1 − n²)/D and cd = −y/D. This is one point of the real projective line. Then m²c² + n²d² = 1.

**The scalar equation.** Put T = m − Ld². Taking components of the equilibrium equation gives

  a = nT,  b = cd(Lm − D),  c − bd = cmT,  T² = (c − bd)² + a²d²,

and the remaining condition is

  G = (c − bd)(d + bc) − cd(a² + LT) = 0.

**Back again.** Take a root of G with T ≠ 0 on a fixed branch (a fixed sign of T), and set m = T + Ld², n = a/T.
- For d ≠ 0, the identity dG = (c − bd) − cT(T + Ld²) gives c − bd = cmT. Substituting this into the equation for T² and dividing by T² gives m²c² + n²d² = 1. Hence m² − 1 = d²D and 1 − n² = c²D.
- For d = 0, G = b, so b = 0, T² = c² = 1 and m = T = ±1; the condition m > |n| selects m = 1, and c − bd = cmT holds.
- With m > |n|, the position p = (mn, −cdD) has distances r = m + n and s = m − n. Also bd = c(1 − mT) = cd²(Lm − D), which recovers the vertical load. In range ① the length bounds must hold as well.

So, once the sign of T is fixed, an admissible root with T ≠ 0 gives exactly one position. **The branch matters.** One projective point can carry two positions. At zero load, the two positions (L, 0) and (−L, 0) both give m = L, n = ±1, [c : d] = [0 : 1] and T = 0. For b = 0 and 0 < a < L − 1, the point [0 : 1] carries T = ±a, and both branches give admissible, distinct positions. The classifier therefore treats the two signs of T separately, and never divides by a T that might be zero. The necessary conditions for T = 0 are a = 0, c = bd and m = Ld². A sector that cannot exclude this case is left undecided.

**Charts.** A chart is a choice of ratio for describing the same direction: z = d/c when |d| ≤ |c|, and t = c/d when |c| ≤ |d|. Where the charts meet, z = t = ±1. With C = 1 − a² − b²:
- Core chart, z ∈ [−1, 1], h = 1 − bz: T = √((h² + a²z²)/(1 + z²)), F = b(1 − z²) + z(C − LT). Here T ≥ 1 − L/2 > 0 at every solution. The two lengths at a root are (h + a)/T and (h − a)/T. In range ① the length bounds give m ≤ 6L/5 and |n| ≤ L/5, so z² = (m² − 1)/(1 − n²) ≤ ((6L/5)² − 1)/(1 − (L/5)²) < 1. The core chart alone covers range ①.
- Reciprocal chart, t ∈ [−1, 1], for each sign of T (range ② only): T = ±√(((t − b)² + a²)/(1 + t²)), F = t(C − LT) − b(1 − t²). A root with T ≠ 0 is admissible exactly when m = T + L/(1 + t²) > 1.

Each F is G times a positive factor. The negative branch cannot reach the seams z = t = ±1, since there m ≤ L/2 < 1. No cut-off at infinity is needed, because the parameter is compact.

## 3　Certifying a whole cell

Each chart is split into 256 equal closed sectors of its coordinate. All tests except the final crossing count are evaluated over **the whole load cell**.
1. A sector is dropped if F excludes zero, or if every possible zero violates the position conditions strictly (length bounds in range ①, positive lengths in range ②).
2. Otherwise the interval test must give, strictly, at every possible zero in the sector: admissibility, T ≠ 0, and one sign of the derivative. At a zero, F′ can be written without derivatives of T: F′_z = C − LT − 2bz + K(z) and F′_t = C − LT + 2bt − K(t), with K(u) = L²u²/(1 + u²)². Away from u = 0 there is a second form, F′_z = K(z) − b(z + 1/z) and F′_t = b(t + 1/t) − K(t). Either strict sign suffices. These identities hold only at zeros; no monotonicity on the whole sector is needed.
3. All zeros in an active sector are then simple and cross in the same direction. Two consecutive simple zeros would cross in opposite directions, so there is at most one. At the midpoint load, opposite endpoint signs give one root and equal signs give none. If an endpoint sign at that load is inconclusive, the cell is undecided.

A root may move across a sector boundary as the load varies. At a chart seam the coordinate change t = 1/z has nonzero derivative, so the continuation argument applies to the joined parameter. Simple roots continue with the load (implicit function theorem), the parameter is compact, and no root can reach a support, a length bound or T = 0 without a failed strict test somewhere in the cell. So the count read at the midpoint holds for every load in the closed cell.

Undecided codes:
- `SIGN`: a strict derivative sign at possible roots could not be established.
- `SINGULARITY`: the test could not separate a support (positive lengths) or exclude a possible zero of T.
- `BOUNDARY`: a length-limit test or a midpoint endpoint test was inconclusive. No cell in this run received `BOUNDARY`.

## 4　How the run came about

**From a software package.** On 2026-12-13 a reusable GeoEnclosure package was being built so that any AI that can run Python could use the Enclose and Read steps and write the same ledger. Its acceptance test was to rebuild two published problems from the user's side: Worked Example 1 and Experiment 2-1. The developer of the package wrote the projective reduction while building the 2-1 acceptance problem. The Judge then made this Experiment 2-2.

**Order.**
1. The ledger format and the package were fixed and audited first.
2. The headers (claim, exclusions, conventions, inner limits) were committed at 18:44:29 JST (GeoEnclosure 51bfcc7). The classifiers were committed at 18:48:11 JST (27a1f63).
3. Small-range tests followed on the developer's machine.
4. The full run was done once on the research PC (19:41:11–19:44:10 JST), after the audit and the Judge's approval.
5. The audit's comparison script was committed before the results arrived (experimental-mathematics-ai-collaboration 061ea6e).

## 5　Results

**Worked Example 1.** Both backends returned five planar equilibria throughout μ ∈ [1/10000, 1/2], with one leaf covering the interval on each backend. The standard-library backend uses rational arithmetic with outward bounds for irrational square roots. This agrees with the published result.

**Experiment 2-2 on the grid of 2-1.**

| Range | Counted | 1 | 2 | 3 | 4 | Undecided: `SIGN` | `SINGULARITY` |
|---|---:|---:|---:|---:|---:|---:|---:|
| ① | 3,704 | 1,240 | 0 | 2,464 | 0 | 392 | 0 |
| ② | 3,376 | 1,420 | 1,900 | 0 | 56 | 180 | 540 |

No mass interval or load cell was excluded in any of the four ledgers. Each truss range used 8,191 outer calls (4,095 bisections and 4,096 cells). The truss runs took 55.85 s and 120.34 s before replay.

**Replay.** The package's checker verified the partition, call budget and summary of each ledger. On the recorded backend it recomputed all recorded interval observations: 2 × 4,096 × 6 = 49,152 from the two truss ledgers and 2 × 9 = 18 from the two mass ledgers. All 49,170 matched exactly. The six truss observations per cell are a, b, a² + b², L, F_core(−1) and F_core(1). Replay checks these declared observations. It does not repeat the sector classifications or derive the counts again.

![Figure 1](figure_2_2/figure_2_2_en.png)

**Figure 1.** Range ②. The left panel combines the six published runs of 2-1. The middle panel shows 2-2. In both, grey means undecided, not "no solution". In the right panel, light blue marks equal counts, red marks cells classified only by 2-2, green marks cells classified only by 2-1, and grey marks cells neither classified. No common cell had different counts. The 2-2 map is exactly symmetric about both axes, because the classifier works with |Px| and |Py|; 2-1 classified each cell separately, so its map is not exactly symmetric.

## 6　Comparison with Experiment 2-1

The published side is the union of the six published primary runs of 2-1 (three settings, first round and rematch); these six never disagree with each other. The comparison is per cell, by the cell's grid index. Range ①: both 3,704, only 2-2 0, only 2-1 156, neither 236; in ① 2-2 classified a subset of what 2-1 classified. Range ② in full (U means undecided):

| 2-1 union ↓ / 2-2 → | U | 1 | 2 | 4 | Total |
|---|---:|---:|---:|---:|---:|
| U | 388 | 0 | 110 | 32 | 530 |
| 1 | 192 | 1,420 | 0 | 0 | 1,612 |
| 2 | 140 | 0 | 1,790 | 0 | 1,930 |
| 4 | 0 | 0 | 0 | 24 | 24 |
| Total | 720 | 1,420 | 1,900 | 56 | 4,096 |

- No off-diagonal entry exists between counted cells: wherever both methods give a count, it is the same.
- Combining the two removes 142 of the 530 undecided cells of 2-1 (26.8%), or 3.47% of the whole grid. Neither figure measures the standalone coverage of either method.
- Of the 56 cells assigned four equilibria by 2-2, 36 share an edge with Py = 0, 18 on each side. The projective method recovered all 24 four-equilibrium cells of 2-1 and classified 32 more. The comparison does not measure distances between equilibrium positions.
- Of the 332 cells classified only by 2-1, 2-2 gave 320 `SINGULARITY` and 12 `SIGN`.
- As the apex approaches a support S, the limiting loads lie on the circle |P − (2 − L)S| = L; the force at the support itself is undefined. 2-1 §9 related this circle to the pseudo-caustic of a lens made of two galaxies. In Figure 1, the cells classified only by 2-1 lie in bands around these two circles.
- **A post-run geometric check** (by the developer, checked by the audit with exact or 60-digit arithmetic; no new equilibrium calculation): in range ②, 224 closed cells intersect at least one of the two circles. All 224 are among the 388 cells left undecided by both methods (57.7% of them); 114 cells meet each circle and 4 meet both; in 2-2, 220 carry `SINGULARITY` and 4 carry `SIGN`. This alone does not say whether a single count is possible in each of these cells.

## 7　Review and checks

- **Mathematical review** (the check maker, reading only the derivation, not the code): "the derivation is correct." Every identity was checked, including the reflection, the inverse map, both chart formulas, the derivative identities and the counting rule. One step was missing from the text (d = 0), which did not change the computation.
- **Self-review by the developer** (no independent-review status): the statement "one projective point gives one position" was false without the branch and T ≠ 0 conditions (§2, the zero-load example). The classifier already treated the branches separately and left possible T = 0 undecided, so no count changes. The text has been corrected. Neither the mathematical review nor the audit had caught this.
- **Code against text** (the audit): the classifier matches the derivation in the sector partition, the length and support tests, both derivative forms, the counting at the midpoint, the six recorded observations and the budget.
- **Floating-point spot checks** (the audit; diagnostic, not proof): the largest observed absolute residual was 2.2 × 10⁻¹¹ for the identities at 20,000 sampled positions and 5.2 × 10⁻¹² for the chart formulas at 50,000 equilibrium samples. The smallest observed core value of T in 200,000 samples was 0.518 (> 1 − L/2 ≈ 0.490).
- **Independent ledger checker**: written by the check maker from the ledger format document alone, without the package code (version fix2, SHA-256 of the archive e6d0edbc8e22e8e32c110acecb00893f6c62dc38b951c5ebbafc5ac8d4a84a73). On the research PC it passed its 52 self-tests and read all four production ledgers: format, tiling, budget, totals and the byte-for-byte summary all passed, and all 49,170 recorded observations of the 8,194 leaves matched on replay (20:11 JST). Like the package's own checker, it verifies the records, not the counts.
- **Per-cell comparison** with 2-1 (§6): no cell counted by both has different counts.

## 8　What this shows and does not show

It shows that two different formulations, implemented in separate programs and languages, give the same count on every cell both could classify: 3,704 cells in ① and 3,234 in ②. It also shows that changing what is measured moves the failures rather than only shrinking them: 2-2 classifies 32 more cells with four equilibria, and fails more often in bands around the two limiting-load circles.

It does not prove any count; the grade stays DIAGNOSTIC_ONLY. It does not compare speed: 2-2 ran in Python with Arb, while the C++ rematch of 2-1 with three settings and a reader took 28.2 s in all; the work and the language differ. It does not settle the cells that neither method classifies, including the four cells sharing the origin, which cannot have a single count.

## 9　Record of deviations, failures and stopping points

1. **The run was born as a software acceptance test**, not designed as an experiment. It became 2-2 after the headers were committed and before the full run. There is no naive version in this note.
2. **The developer knew the answers of 2-1.** The developer of the package also developed the 2-1 primary bundle. The classifier takes no published input, and the comparison was done by the audit with a script committed before the results.
3. **Time estimates.** Before the scalar method existed, the full run was estimated at 2 h 21 min to 7 h 50 min, using assumed slowdowns relative to the earlier C++ workload. After testing 24 cells per range on a different machine, the estimate was revised to about six minutes including replay. On the research PC the two truss runs took 55.85 s and 120.34 s before replay, and replay took another 2.39 s in total.
4. **Three setup issues before the production run.** The system Python lacked `ensurepip`, so the initial attempt to create a pip-enabled environment failed. An existing environment built with `uv` had no `pip`. A previous build left an untracked directory in the work tree. Each time the run stopped before computing; the Judge approved a separate environment in the working folder and moving the build output outside the work tree. None of these stops required repeating the production calculation.
5. **Two corrections to the derivation text after the run.** The d = 0 step was missing (found by the mathematical review). The claim that one projective point gives one position was false without the branch and T ≠ 0 conditions (found by the developer's self-review, after the mathematical review had passed). Neither changed the computation.
6. **The independent ledger checker** was first re-delivered without one tightening the Judge had ruled on (rejecting an Arb ledger whose binding version is not "0.9.0"); the archive was byte-identical to the previous version. The corrected version (fix2) arrived later and was used. The earlier version (fix1) was also run on the four ledgers and gave the same result.

## 10　Reproduction

- Package, acceptance problems and committed headers: GeoEnclosure branch `astra/ge-package-v0-1-20261213` at e59e5f13070daeb7f2455f343a3d1f5e93272d37 (`package/`, `package/acceptance/`).
- Full-run ledgers and summaries: GeoEnclosure branch `dig/ge-package-v0-1-acceptance-20261213` at a1b969a03ced50856a919c8c3d4f207f9f4fecf7 (`package/evidence/acceptance_full/`). The run table `measurements.csv` gives all four SHA-256 digests:
  - `r1-full/ledger.jsonl` 278b84792512dd5d325b1fdfea00dfaf375d5776fbb64d71802f52cd2582172c
  - `r2-full/ledger.jsonl` 8582e5397743a95e0453f3f78e8ba55d0d2176dbc3e87339108da6633d4d77c8
  - `arb-full/ledger.jsonl` 5be02c4ae58df8fad77e7e97071a884b2f19ceb704b1823df37aec98cb9da682
  - `stdlib-full/ledger.jsonl` 3d034400e55ce68bb1add55af10266ec2b7f2b1446837b62f26250659f65241e
- The committed cases `r1-full` and `r2-full` keep the problem name "Experiment 2-1" in their headers, because they were registered before the decision to publish them as 2-2. Their results are the two truss ledgers of this note.
- Environment: Python 3.14.4, python-flint 0.9.0, FLINT 3.6.0, 128-bit Arb.
- Production procedure and comparison script: experimental-mathematics-ai-collaboration, `docs/ge_tool_20261213/REQUEST_DIG_GE_PACKAGE_ACCEPTANCE_FULL_20261213.md` (71ea3f8) and `docs/truss_2_2_20261213/chat_checks/compare_2_1.py` (061ea6e).

## Use of AI

- Package, derivation, classifiers and a self-review: ChatGPT (OpenAI), under the author's direction.
- Check maker (mathematical review, independent ledger checker, review of the draft): Muse (Meta), without seeing the package code.
- Research-PC runs and a pre-publication review: a separate ChatGPT conversation.
- Audit, comparison and this draft: Claude (Anthropic).
- Pre-publication reviews: ChatGPT and Gemini (Google).
- Decisions and responsibility rest with the author.

## References

- R. von Mises, Über die Stabilitätsprobleme der Elastizitätstheorie, ZAMM 3 (1923) 406–422.
- T. M. Pigoski, J. Duffy, An inverse force analysis of a planar two-spring system, ASME Journal of Mechanical Design 117(4) (1995) 548–553, doi:10.1115/1.2826717.
- K. Furuta, GeoEnclosure Experiment 2-1, Zenodo (2026), doi:10.5281/zenodo.25141560.
- K. Furuta, GeoEnclosure Worked Example 1, Zenodo (2026), doi:10.5281/zenodo.25006930.
- K. Furuta, GeoEnclosure research note, Zenodo (2026), doi:10.5281/zenodo.24421364.
