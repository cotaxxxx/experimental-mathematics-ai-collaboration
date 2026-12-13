# GeoEnclosure Experiment 3-1: Steady States of a Cooled Stirred-Tank Reactor — Two Independent Bundles Draw the Same Map, Including a Band with Five States
## The first use of the GeoEnclosure software package on a problem whose answer its user did not know; the two bundles agree on every cell that both count

2026-12-14 · DAYBREAK · Version 1.0 (the English text is authoritative) · **DRAFT for review**

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 2-2 (the first run of the package) doi:10.5281/zenodo.25152915
- Experiment 2-1 doi:10.5281/zenodo.25141560

## Summary

GeoEnclosure is a way of working built from existing theory: **decide what to measure**, **enclose the values** with interval arithmetic, **read the signs**, and **sort** every region into claimed, excluded or undecided, recording each decision in a ledger. This note opens the third series of GeoEnclosure Experiments (chemical engineering). It does not claim to prove any count. The evidence grade is DIAGNOSTIC_ONLY.

**The problem.** A continuously stirred tank is cooled while exothermic first-order reactions run in it. In dimensionless form with the large-activation-energy approximation, the steady states of the consecutive reactions A → B → C satisfy

  0 = −x₁ + Da(1 − x₁)e^θ,
  0 = −x₂ + Da(1 − x₁)e^θ − Da S x₂ e^(κθ),
  0 = −(1 + β)θ + B Da(1 − x₁)e^θ + B α Da S x₂ e^(κθ),

with B = 15, S = 1/20, κ = 1/2, α = 2. A steady state is any real solution (x₁, x₂, θ) ∈ ℝ³; nothing is clipped. The answer check is the single reaction A → B (drop x₂, keep B = 15), whose count and boundary are known in closed form: 1 or 3 steady states off the boundary curve, and 2 distinct ones on it (one of them double). The plane t = ln Da ∈ [−12, −2], β ∈ [0, 5/2] is split into 64 × 64 closed cells. A cell is counted only if one number k of steady states holds for every (t, β) in the cell; otherwise it is undecided.

**Two bundles, two methods.** Both bundles reduce the three equations exactly to one equation in the temperature θ and show that every solution lies in a bounded interval (0 < θ < 45). They then count differently.
- The **primary bundle** was built with the GeoEnclosure software package (version 0.2.0, Arb at 128 bits). It certifies the crossing direction of the scalar function only where a zero could lie, and counts one zero per run of strips with the same direction.
- The **check bundle** was written independently, without seeing the package, the primary bundle or its documents (binary64 with outward rounding, exponentials from Python's correctly rounded `Decimal.exp`). It counts zeros on strips where the scalar function is certified strictly monotone over the whole cell.

**Results** (research PC, one run each):

| | Consecutive reactions | Single reaction (answer check) |
|---|---|---|
| Cells counted by both | 3,708 (1 state: 2,821; 3: 572; 5: 315) | 3,897 (1: 3,185; 3: 712) |
| **Cells with different counts** | **0** | **0** |
| Counted only by the primary bundle | 13 (3: 7; 5: 6) | 6 (1: 1; 3: 5) |
| Counted only by the check bundle | 0 | 0 |
| Undecided in both | 375 | 193 |
| Time (primary / check) | 13.0 s / 0.97 s | 5.3 s / 0.30 s |

**Answer check.** The single-reaction boundary consists of two fold curves that meet at a cusp at (t, β) = (−2, 2.75), just outside the plane (β ≤ 5/2). By a floating-point audit diagnostic made after both runs, the boundary meets 193 cells. The primary bundle left all 193 undecided and gave the closed-form count on the other 3,903 cells; the check bundle left those 193 and 6 more undecided and gave the closed-form count on the other 3,897. In this diagnostic neither bundle counted a cell that the boundary appears to cross. The closed-form boundary had been sealed by a SHA-256 fixed before any result. The diagnostic is not a proof (§6).

**What appears.** For the consecutive reactions, a band of cells with **five** steady states runs diagonally through the region with three, with three-state regions on both sides (Figure 1b). The undecided cells lie in bands along four curves, which look like the boundaries of two overlapping cusps (Figure 1c). These are observations of the map, not claims.

**What this shows about the method.** The package, used for the first time on a problem whose map was not known to its user, produced the same count as an independent implementation on every cell both counted, and in the answer check its undecided cells were exactly the cells that the closed-form boundary appears to meet (a floating-point diagnostic). As in Experiment 2-2, the decisive step was choosing what to measure: one temperature instead of three unknowns.

![Figure 1](figure_3_1/figure_3_1_en.png)

**Figure 1.** (a) Single reaction, primary bundle. (b) Consecutive reactions, primary bundle: light grey 1 state, blue 3, red 5, grey undecided. (c) Consecutive reactions, both bundles: cells counted only by the primary bundle (green), cells undecided in both (grey); all other cells (light grey) were counted by both with the same number. No cell is counted by both with different numbers.

## 1　Place of this note

Series 1 (co-orbital satellites) and series 2 (the shallow two-bar truss) tested GeoEnclosure on celestial mechanics and structural mechanics. Series 3 moves to chemical engineering. This first report has two aims: to see whether the same way of working carries over to a third field, and to use the GeoEnclosure software package on a problem whose answer its user did not know.

## 2　What is measured: one temperature

Write u = e^(t+θ), v = e^(t+θ/2)/20 and

  X = u/(1 + u) = 1/(1 + e^(−t−θ)),  Y = v/(1 + v) = 1/(1 + 20 e^(−t−θ/2)).

The first equation gives x₁ = X, the second x₂ = X(1 − Y). The third becomes

  **F(θ) = 15 X (1 + 2Y) − (1 + β) θ = 0.**

Conversely each real zero of F gives unique concentrations that satisfy all three equations, so steady states and zeros of F correspond one to one. Since 0 < X, Y < 1, the heat term lies strictly between 0 and 45 (15 for the single reaction), so every zero satisfies 0 < θ < 45, with F(0) > 0 and F(45) < 0 for every cell. The three-dimensional problem on ℝ³ becomes counting the zeros of one function on a bounded interval. Both bundles found this reduction independently.

## 3　Certifying a whole cell

**Primary bundle.** At a zero, F′ = (1 + β)(θH − 1) with H = 1 − X + Y(1 − Y)/(1 + 2Y). On each temperature strip the bundle first shrinks the enclosures of X and Y using the identity that holds at zeros, then encloses θH − 1. A strict sign fixes the crossing direction of every zero that could lie in the strip, for every parameter in the cell. Adjacent strips with the same direction form a run; a run contains at most one zero, decided by the signs of F at its ends. A run end is either θ = 0 or θ = 45, where the sign is fixed (§2), or a seam with a strip that has no zero or the opposite direction; at such a seam F has no zero for any parameter in the cell, so its sign is constant over the connected cell and is read at one corner. A strip can also be cleared by a corner-and-curvature bound (F is monotone in t and in β). Undecided reasons: `DEPTH` (strip depth 26), `INNER_LIMIT` (512 strip visits) and `SIGN`.

**Check bundle.** The bundle encloses F and ∂F/∂θ over the whole cell and a strip. Strips where F has a strict sign are cleared; strips where ∂F/∂θ has a strict sign contain at most one zero, decided by the certified endpoint signs at the cell's centre parameter; any other strip is split. Undecided reason: `SIGN`.

**Why one count holds for the whole cell.** Both certificates show, for every parameter in the closed cell, that every zero of F in [0, 45] is simple: a zero can lie only in a strip where the derivative has a strict sign. With F(0) > 0 and F(45) < 0, the implicit function theorem lets each zero move continuously with the parameter, and no zero can appear, vanish, merge with another or leave through the ends of the interval. The cell is connected, so the count is the same at every parameter in it. The primary bundle reads this count from its runs; the check bundle reads it at the cell's centre.

Neither bundle was given the maximum number of steady states, a boundary curve or any candidate list.

## 4　How the run came about

- The Judge chose the topic and the two-bundle form, and asked that the package gain exponentials and logarithms before the run (they were added as version 0.2.0 and independently checked).
- The design document fixed the model, the plane and the output format; the closed-form answer and the audit's floating-point preview were sealed by SHA-256 before either bundle was written.
- The primary bundle fixed its design and all 44 ledger headers (22:06:43 JST, 13 December) before any evaluation, and before the check bundle's full run (22:48:33 JST). The check bundle's results were withheld from the repository until the primary bundle's full run (05:46 JST, 14 December) had finished.
- The comparison script was committed before any full-range result.

## 5　Results

See the table in the Summary and Figure 1. In the consecutive model the primary bundle counted 2,821 cells with one steady state, 579 with three and 321 with five, and left 375 undecided (`DEPTH`). The check bundle counted 2,821, 572 and 315 and left 388 undecided (`SIGN`). Every cell left undecided by the primary bundle was also left undecided by the check bundle. The 8,192 ledger leaves of the primary bundle were replayed on the research PC; all probe observations matched.

## 6　Review and checks

- The audit read both derivations and both counting arguments, and reproduced the reduction.
- The check bundle's first version enclosed X(1 − X) and Y(1 − Y) (in its own notation x(1 − x) and q(1 − q)) by subtraction, which loses all accuracy where X or Y is close to 1, and used `math.exp`, whose error is not bounded by its documentation. Both were corrected before the full run (§8).
- The answer check against the sealed closed-form boundary used floating-point sampling (two million points on the curve, 200,000 temperature samples per cell centre). It is an audit diagnostic, not a proof.

## 7　What this shows and does not show

It shows that two different counting arguments, one built on the GeoEnclosure package and one written without it, give the same number on every cell where both give a number; that their undecided cells are concentrated in bands along where the count appears to change; and that, by the floating-point diagnostic of the answer check, neither bundle counted a cell that the true boundary appears to cross.

It does not prove any count. It does not prove that the maximum number of steady states in this plane is five, nor that the five-state band is connected. It does not show that the separated three-state cells near t ≈ −2.5, β ≈ 1.7–2.2 belong to a separate region: undecided cells surround them. The maximum of five steady states for two exothermic first-order reactions is stated in a 1977 dissertation [3]; it was not given to either bundle. The times are not a speed comparison: the bundles differ in method, arithmetic and language.

## 8　Record of deviations, failures and stopping points

- **Disclosure to the primary bundle's builder (an error of the audit).** The sealed preview was meant to be recorded only by its hash, but one sentence in the ruling record stated that cells with five steady states exist in the plane. The primary bundle's builder read it while checking an earlier ruling and reported this before starting the design. The maximum, the counts per cell and the location of the five-state cells were not disclosed. The Judge kept the builder; the check bundle's builder never saw the ruling record.
- **Choice of the fixed values.** The audit chose B, S, κ and α with a coarse floating-point scan so that a five-state region would fall inside the plane. Neither bundle saw the scan.
- **Check bundle, first version.** Corrected for cancellation and for the exponential's error bound (fix1) before the full run; the counting design was unchanged.
- **Small runs.** Before the full runs, each bundle was tried on 24 preselected cells per model. The one undecided cell in the primary bundle's small run, (44, 24), was also undecided in the check bundle's full run.

## 9　Reproduction

- Primary bundle: GeoEnclosure branch `astra/cstr-3-1-20261213` at 3b3fece (design and headers bbe40d3; package 0.2.0 at b245c56). Run approval 5c58104.
- Check bundle: `docs/cstr_3_1_20261213/muse_zips/cstr-3-1-check-fix1-20261213.zip` (SHA-256 4ca6f639…8d59) in experimental-mathematics-ai-collaboration.
- Results, comparison script, sealed answer and audit records: `docs/cstr_3_1_20261213/` in experimental-mathematics-ai-collaboration.

## Use of AI

GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic). Decisions and responsibility rest with the author.

## References

[1] K. Furuta, GeoEnclosure research note, Zenodo, doi:10.5281/zenodo.24421364.
[2] A. Uppal, W. H. Ray, A. B. Poore, On the dynamic behavior of continuous stirred tank reactors, Chemical Engineering Science 29 (1974) 967–985, doi:10.1016/0009-2509(74)80089-8.
[3] C. A. Pikios, Steady state multiplicity for two consecutive or isolated parallel first order reactions, PhD dissertation, Chemical Engineering Department, University of Houston, 1977, hdl:10657/12589. Its abstract states: "When both reactions are exothermic, a maximum of five steady state solutions could occur."
