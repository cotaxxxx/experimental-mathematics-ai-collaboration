# GeoEnclosure Experiment 2-2: Counting the Equilibria of the Two-Bar Truss Through One Projective Parameter
## A different choice of what to measure agrees with Experiment 2-1 on every cell both counted, and decides 142 cells that 2-1 left undecided

2026-12-13 · DAYBREAK · Version 1.0 (the English text is authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 2-1 (the same truss, the same cells) doi:10.5281/zenodo.25141560
- Worked Example 1 (planar equilibria of the restricted three-body problem) doi:10.5281/zenodo.25006930

## Summary

GeoEnclosure is a way of working built from existing theory, in three steps: **decide what to measure**, **enclose the values** with interval arithmetic, and **read the signs**, recording every decision in a ledger. This note is the second report of the second series (structural mechanics). It does not claim to prove any count. The evidence grade is DIAGNOSTIC_ONLY.

**The problem is the same as in 2-1.** Two springs form a shallow arch with supports at A = (−1, 0) and B = (1, 0), height 1/5, spring constant 1 and natural length L = √(26/25). A dead load P acts at the apex p, which moves in the plane. Equilibrium means

  2p − L((p − A)/r + (p − B)/s) = P,  r = |p − A|, s = |p − B|.

For each of two load rectangles split into 64 × 64 closed cells, a cell is counted only if one number k of equilibria holds for every load in the cell; otherwise it is undecided.
- Range ①: |Px| ≤ 3/10, |Py| ≤ 3/400, both bar lengths within 4L/5 to 6L/5.
- Range ②: |Px|, |Py| ≤ 3/2, all positions except the supports.

**What changed is what we measured.** 2-1 searched the plane of apex positions with interval boxes. 2-2 replaces the two unknowns by one point of the real projective line. With m = (r + s)/2, n = (r − s)/2 and a direction pair (c, d), the equilibrium equation reduces to one scalar equation G = 0 on a compact parameter. Each root of G corresponds to exactly one equilibrium and back. The parameter is covered by at most three closed charts of 256 fixed sectors each. No adaptive search in position space remains.

**Results** (research PC, one run, Python with Arb at 128 bits):

| | ① | ② |
|---|---:|---:|
| Counted cells | 3,704 (1 equilibrium: 1,240; 3: 2,464) | 3,376 (1: 1,420; 2: 1,900; 4: 56) |
| Undecided cells | 392 (sign not separated) | 720 (sign 180; near a support 540) |
| Classifier time | 56 s | 120 s |

**Against the published 2-1 results** (union of its six published primary runs):

| | ① | ② |
|---|---:|---:|
| Cells counted by both | 3,704 | 3,234 |
| **Disagreements** | **0** | **0** |
| Counted only by 2-2 | 0 | 142 (2 equilibria: 110; 4: 32) |
| Counted only by 2-1 | 156 | 332 |
| Counted by neither | 236 | 388 |

- In ②, the 24 cells where 2-1 found four equilibria were all counted as four again, and 32 more cells were counted as four.
- Near the supports the new measure is weaker: 320 of the 332 cells that only 2-1 decided are "near a support" in 2-2.
- Taken together the two reports decide 3,708 cells of ② and leave 388 undecided (2-1 alone: 530).

The new measure came from building a reusable GeoEnclosure software package: Experiment 2-1 was one of its acceptance problems (§4). The headers were registered before the classifier was written, and the full run was done once.

## 1　Place of this note

2-1 compared three settings of the same plane search and found that revising the shared search and certification rules cut the undecided cells to about one fifth. It also showed, by a hand calculation, that some undecided cells cannot be given a single count at all (the four cells around zero load contain loads with 3, 4 and 5 equilibria).

2-2 keeps the problem, the cells and the claim format, and changes the first GeoEnclosure step: what is measured. The question is whether a different derivation, run by a different program, reproduces the same counts where both decide, and where each one fails. The maker is not independent of 2-1 (§9). Independence here is limited to two things: the classifier reads no published result, and the comparison script was committed before the results.

## 2　What is measured: one projective parameter

**Reflection.** Reflecting the load in either coordinate axis maps solutions one-to-one to solutions of the reflected load (interchanging the supports when needed). So we use a = |Px|/2 and b = |Py|/2. This keeps the count for every single load, including loads on the axes. A cell that crosses an axis still maps to a connected rectangle in (a, b).

**Elliptic quantities.** Put m = (r + s)/2 ≥ 1, n = (r − s)/2 with |n| ≤ 1, and D = m² − n² = rs > 0. Then x = mn and y² = (m² − 1)(1 − n²).

**Direction.** Choose a unit pair (c, d), up to a common sign, with d² = (m² − 1)/D, c² = (1 − n²)/D and cd = −y/D. This is one point of the real projective line; it also covers horizontal positions between and outside the supports. Then m²c² + n²d² = 1.

**The scalar equation.** Put T = m − Ld². Taking components of the equilibrium equation gives

  a = nT,  b = cd(Lm − D),  c − bd = cmT,  T² = (c − bd)² + a²d²,

and the remaining condition is

  G = (c − bd)(d + bc) − cd(a² + LT) = 0.

**Back again.** For a root of G with T ≠ 0, set m = T + Ld² and n = a/T and require m > |n|. Then p = (mn, −cdD) has distances m ± n to the supports and reproduces the load. One projective point gives one position, so nothing is counted twice. The case d = 0 needs one extra line: there G = b, so b = 0, T² = c² = 1 and m = T = ±1; the condition m > |n| selects m = 1, and c − bd = cmT holds. A possible T = 0 is never divided out silently: its necessary conditions are a = 0, c = bd, m = Ld², and a sector that cannot exclude it is left undecided.

**Charts.** With C = 1 − a² − b²:
- Core chart z = d/c ∈ [−1, 1], h = 1 − bz: T = √((h² + a²z²)/(1 + z²)), F = b(1 − z²) + z(C − LT). Here T ≥ 1 − L/2 > 0 at every solution, and in range ① the whole physical domain lies in this chart.
- Reciprocal chart t = c/d ∈ [−1, 1], for each sign of T (range ② only): T = ±√(((t − b)² + a²)/(1 + t²)), F = t(C − LT) − b(1 − t²). A root is a genuine position exactly when m = T + L/(1 + t²) > 1.

Each F is G times a positive factor. The negative branch cannot reach the chart seams z = t = ±1, since there m ≤ L/2 < 1. No cut-off at infinity is needed, because the parameter is compact.

## 3　Certifying a whole cell

Each chart is split into 256 fixed closed sectors. All tests except the final crossing count are evaluated over **the whole load cell**.
1. A sector is dropped if F excludes zero, or if every possible zero violates the position conditions strictly (lengths in range ①, positive lengths in range ②).
2. Otherwise the sector must show, strictly, that every possible zero is admissible, has T ≠ 0, and has one sign of the derivative. At a zero, F′ can be written without derivatives of T: F′_z = C − LT − 2bz + K(z) and F′_t = C − LT + 2bt − K(t), with K(u) = L²u²/(1 + u²)². Away from u = 0 there is a second form, F′_z = K(z) − b(z + 1/z), F′_t = b(t + 1/t) − K(t). Either strict sign suffices.
3. At the midpoint load, the endpoint signs of every active sector are read strictly. Opposite signs count exactly one root; equal signs count none. A root that might sit on a shared endpoint or a seam makes the cell undecided ("boundary").

Simple roots continue with the load (implicit function theorem), the parameter is compact, and no root can approach a support, a length bound or a singular point without a failed strict test somewhere in the cell. So the count read at the midpoint holds for every load in the closed cell.

Undecided reasons: "sign" (a strict sign could not be separated), "near a support" (positive lengths or T ≠ 0 could not be separated), "boundary".

## 4　How the run came about

**From a software package.** On 2026-12-13 a reusable GeoEnclosure package was being built so that any AI that can run Python could use the Enclose and Read steps and write the same ledger. Its acceptance test was to rebuild two published problems from the user's side: Worked Example 1 and Experiment 2-1. The maker of the package wrote the projective reduction while building the 2-1 acceptance problem. The Judge then made this Experiment 2-2.

**Order.**
1. The ledger format and the package were fixed and audited first.
2. All headers (claim, exclusions, conventions, inner limits) were registered at 18:44:29 JST, before the classifiers were written (18:48:11).
3. Small-range smoke tests followed.
4. The full run was done once on the research PC (19:41–19:44 JST), after the audit and the Judge's approval.
5. The audit's comparison script was committed before the results arrived.

**What the classifier did not see.** It reads no published counts, maps or positions, and holds no target number. The maker of the package also made the primary bundle of 2-1 and knew its published results (§9).

## 5　Results

**Worked Example 1.** For every mass ratio μ in [1/10000, 1/2] there are exactly five planar equilibria. One leaf covers the whole interval, on both arithmetic backends (Arb and exact rationals). This agrees with the published result.

**Experiment 2-1 cells.**

| Range | Counted | 1 | 2 | 3 | 4 | Undecided: sign | near a support |
|---|---:|---:|---:|---:|---:|---:|---:|
| ① | 3,704 | 1,240 | 0 | 2,464 | 0 | 392 | 0 |
| ② | 3,376 | 1,420 | 1,900 | 0 | 56 | 180 | 540 |

Each range used 8,191 outer calls (4,095 bisections and 4,096 cells). Every leaf was re-evaluated from the ledger alone with the same backend (49,170 recorded enclosures in all), with no mismatch.

![Figure 1](figure_2_2_en.png)

**Figure 1.** Range ②. Left: cells counted by Experiment 2-1 (union of its six published primary runs). Middle: cells counted by 2-2. Right: comparison; no cell counted by both has different counts. Grey is undecided, not "no solution".

## 6　Comparison with Experiment 2-1

The published side is the union of the six published primary runs of 2-1 (three settings, first round and rematch); these six never disagree with each other. The comparison is per cell, by the cell's grid index.

| | ① | ② |
|---|---:|---:|
| 2-2 counted | 3,704 | 3,376 |
| 2-1 counted (union) | 3,860 | 3,566 |
| Both counted | 3,704 | 3,234 |
| **Disagreements** | **0** | **0** |
| Only 2-2 | 0 | 142 |
| Only 2-1 | 156 | 332 |
| Neither | 236 | 388 |

- In ② the 142 newly decided cells have 2 equilibria (110) or 4 (32).
- All 24 cells where 2-1 found 4 equilibria are 4 in 2-2 as well. Of the 56 cells with 4 equilibria in 2-2, 36 touch the row of zero vertical load.
- Of the 332 cells decided only by 2-1, 2-2 left 320 undecided as "near a support" and 12 as "sign".
- In ①, 2-2 decided a subset of what 2-1 decided.
- In Figure 1 the cells decided only by 2-1 lie in bands around the two circles |P − (2 − L)C| = L (C a support). On these circles an equilibrium can touch a support; 2-1 §9 identified them with the pseudo-caustics of a two-galaxy lens. The projective parameter has its "near a support" failures there.

The two measures fail in different places. The plane search of 2-1 is better near the supports. The projective parameter of 2-2 is better where several equilibria crowd together, which is where the four-equilibria cells are.

## 7　Review and checks

- **Mathematical review** (the check maker, reading only the derivation, not the code): "the derivation is correct." Every identity was checked, including the reflection, the inverse map, both chart formulas, the derivative identities and the counting rule. One step was missing from the text (the case d = 0, §2), which does not change the computation. It has been added.
- **Code against text** (the audit): the classifier matches the derivation in the sector partition, the length and support tests, both derivative forms, the counting at the midpoint, the six recorded quantities and the budget.
- **Numerical spot checks** (the audit, floating point, not proof): the identities held at 20,000 random positions (largest residual 2 × 10⁻¹¹). Both chart formulas vanished at 50,000 true equilibria (5 × 10⁻¹²), and T stayed above 1 − L/2 on the core at 200,000 positions.
- **Ledger checks**: the package's own checker re-read all four ledgers and re-evaluated every leaf. A second checker was written by the check maker from the ledger format document alone, without the package code; it passed its own self-tests. [Its run on these four ledgers: pending; to be filled before publication.]
- **Per-cell comparison** with 2-1 (§6): 0 disagreements.

## 8　What this shows and does not show

It shows that two different derivations, run by different programs in different languages, give the same count on every cell both could decide: 3,704 cells in ① and 3,234 in ②. It also shows that changing what is measured moves the failures rather than only shrinking them. The four-equilibria cells became easier; the cells near the supports became harder.

It does not prove any count; the grade stays DIAGNOSTIC_ONLY. It does not compare speed: 2-2 ran in Python with Arb (56 s and 120 s), 2-1 in C++ with three settings and a reader (28.2 s in all), so the work and the language differ. It does not settle the cells that neither report decides, including the four cells around zero load, which cannot have a single count.

## 9　Record of deviations, failures and stopping points

1. **The run was born as a software acceptance test**, not designed as an experiment. It became 2-2 after the headers were registered and before the full run. There is no naive version in this note.
2. **The maker knew the answers of 2-1.** The maker of the package also made the 2-1 primary bundle. The classifier takes no published input, and the comparison was done by the audit with a script committed before the results.
3. **A wrong time estimate.** Before the new measure existed, the full run was estimated at 2 h 21 min to 7 h 50 min by applying assumed slow-down factors to the 2-1 C++ time. The new classifier needs no position search; the run took about 3 minutes.
4. **Three stops on the research PC before the full run:**
   - The system Python had no `ensurepip`, so no virtual environment could be made.
   - The existing isolated environment had been built with `uv` and had no `pip`.
   - The work tree held an untracked folder from an earlier check.
   Each time the run stopped before computing, and the Judge chose the fix (a new environment inside the work folder; moving the folder outside version control).
5. **One missing step in the derivation text** (d = 0), found in review and added after the run. The computation was unchanged.

## 10　Reproduction

- Package, acceptance problems and registration: GeoEnclosure branch `astra/ge-package-v0-1-20261213` at e59e5f1 (`package/`, `package/acceptance/`).
- Full-run ledgers and summaries: branch `dig/ge-package-v0-1-acceptance-20261213` at a1b969a (`package/evidence/acceptance_full/`).
  - SHA-256 of `r1-full/ledger.jsonl`: `278b8479…172c`
  - SHA-256 of `r2-full/ledger.jsonl`: `8582e539…77c8`
- Environment: Python 3.14.4, python-flint 0.9.0, FLINT 3.6.0, 128-bit Arb.
- Audit records and the comparison script: experimental-mathematics-ai-collaboration, `docs/ge_tool_20261213/` and `docs/truss_2_2_20261213/`.

## Use of AI

- Package, derivation and classifiers: ChatGPT (OpenAI), under the author's direction.
- Mathematical review and an independent ledger checker: Muse (Meta), without seeing the package code.
- Research-PC runs: a separate ChatGPT conversation.
- Audit, comparison and this draft: Claude (Anthropic).
- Decisions and responsibility rest with the author.

## References

- R. von Mises, Über die Stabilitätsprobleme der Elastizitätstheorie, ZAMM 3 (1923) 406–422.
- T. M. Pigoski, J. Duffy, An inverse force analysis of a planar two-spring system, ASME Journal of Mechanical Design 117(4) (1995) 548–553, doi:10.1115/1.2826717.
- K. Furuta, GeoEnclosure Experiment 2-1, Zenodo (2026), doi:10.5281/zenodo.25141560.
- K. Furuta, GeoEnclosure Worked Example 1, Zenodo (2026), doi:10.5281/zenodo.25006930.
- K. Furuta, GeoEnclosure research note, Zenodo (2026), doi:10.5281/zenodo.24421364.
