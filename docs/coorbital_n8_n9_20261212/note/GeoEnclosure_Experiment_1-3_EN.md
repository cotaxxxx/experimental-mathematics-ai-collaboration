# GeoEnclosure Experiment 1-3: How Many Equilibria of Eight Satellites Are Found Without Being Given Candidates?
## Three interval-arithmetic searches reach 3 classes without candidates, and the naive count could not certify the regular octagon

2026-12-12 · DAYBREAK · Version 1.0 (the Japanese text is authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note doi:10.5281/zenodo.24421364; Worked Examples 1–5 (doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180); Experiment 1-1 (published as Experiment 1, doi:10.5281/zenodo.25084628); Experiment 1-2 (doi:10.5281/zenodo.25110440).

## Abstract

This note is an experiment with GeoEnclosure. GeoEnclosure is a tool built by combining existing theory: **decide what to measure (here, only configurations lying on a mirror axis); enclose the values (divide the whole domain into boxes and enclose it with interval arithmetic); read the signs (decide which boxes hold no solution and which hold one, and record every decision in a ledger).** Its core is the first step, the setup: tailoring existing theory (here a reflection-symmetry theorem and a gap lower bound) to the problem. The aim is not to prove the number of classes but to measure how far GeoEnclosure can verify. The evidence grade is DIAGNOSTIC_ONLY (an interval-arithmetic diagnosis, not a proof claim).

**From this note on, no candidates are given.** Up to 1-2, root boxes were built from numerically known solutions (candidates). From this note on, no bundle is given candidates or the number of classes; each search starts from an empty set of representatives. Solutions are found inside the bundle, by running Newton's method from small boxes that cannot yet be decided to hold no solution. This is so that the work cannot be read as merely fitting a problem whose answer is known. Here "candidate-free" means that neither candidate roots nor the expected number of classes are input to the global production search. Using the known regular octagon at the entrance check is a separate matter.

**The test problem.** Central configurations of equal-mass 1+N coorbital satellites (the same model as 1-1 and 1-2), counted for N = 8:

Σ_{j≠i} f(α_j − α_i) = 0 (i = 1, …, N), f(θ) = sin θ · (1 − 1/(8|sin(θ/2)|³))

Solutions related by rotation, reflection or relabelling form one class. For N = 8 there are numerical reports (Salo & Yoder 1988, mentioned by Cors, Llibre & Ollé 2004), but within what we checked no complete proof of the classification was found. Huangfu & Meng (arXiv:2610.31036, preprint) prove reflection symmetry for N = 5–8 and state that they do not classify N = 6, 7, 8.

**Results.**

| Search | Assumptions | N = 8 | Decisions | CPU / elapsed |
|---|---|---|---:|---|
| Primary bundle, GeoEnclosure version | reflection symmetry (Thm. 1.1), gap lower bound (Prop. 4.4) | **3 classes**, 0 undecided | 12,750 | 39.3 s (CPU) |
| Primary bundle, naive version | gap lower bound (Prop. 4.4) | **stopped at the cap**; 2 classes certified, regular octagon not certified | 524,288 (cap) | 3,351.9 s (CPU) |
| Check bundle, gap implementation | no reflection-symmetry assumption; own bound 2π/(3N) | **3 classes**, 0 undecided | 11,141,435 | 902.3 s (elapsed) |
| Check bundle, angle implementation | no reflection-symmetry assumption; same | **3 classes**, 0 undecided | 2,756,061 | 176.7 s (elapsed) |

The three searches reached the same 3 classes without candidates (the regular octagon, and 2 classes whose largest gaps are about 92.30° and about 157.01°), each with 0 undecided boxes in the ledger. Up to the cap of 524,288 decisions, the naive version certified the 2 classes that are not regular polygons but could not certify the regular octagon.

**How to read the ratio.** The ratio of decisions exceeds 524,288 / 12,750 ≈ 41.1 (a lower bound, since the naive version did not finish). The effects of the setup enter this ratio together. Re-choosing coordinates so that the configuration lies on a mirror axis lowered the dimension (7 → 3 and 4), and at the same time changed the fraction of the starting box that satisfies the ordering conditions (in both versions the starting box is a rectangular box, and boxes violating the ordering or gap conditions are discarded by decisions; the satisfying fraction is 1/7! = 1/5040 for the naive [0, 1]⁷, 1/3! = 1/6 for chart V and 1/4! = 1/24 for chart E). This note does not separate these as independent causes. The only comparison is with a naive version built under the same rules; no comparison was made with existing interval tools for finding all solutions.

**Failures and unconfirmed items are included.** The primary bundle's artificial trial failed at its first run (a wrong expectation in the test). The run environment on the research PC was prepared with an installation before approval. The maker of the check bundle saw the number of classes for N = 8 in the draft of 1-2 after the production results had been registered (the bundle was candidate-free and fixed earlier, so the computation was not affected). The audit's re-reading could not confirm one excluded leaf with its first setting (§10).

## 1 The problem and where this note stands

**Model and classes.** As in 1-1 and 1-2. The primary has mass 1 and each satellite mass ε → 0. The equations for i = 1, …, N sum identically to 0, so we solve the N − 1 left after omitting one. Only collision-free solutions are counted; continuation to finite masses and stability are not treated.

**That the regular octagon is a solution (on paper).** With angles 2π(j − 1)/8, each satellite sees the others in pairs with angle differences ±θ, plus one opposite satellite (difference π). Since f is odd, f(θ) + f(−θ) = 0 for each pair, and f(π) = 0 for the opposite one. So every equation holds exactly. What must be checked by computation is which other solutions exist (or that none do).

**Where this note stands.** This is the third note of the first series of GeoEnclosure Experiments (coorbital satellites: 1-1 to 1-4 and the review 1-5). The aim of the series is to see how the difference from a naive count grows with N, and where the tool stops. From this note on, no candidates are given (the author's decision). N = 8 is also the last N supported by the reflection-symmetry theorem (Huangfu & Meng).

**Terms.**
- **Bundle:** a set of code, inputs, run rules and result records.
- **Chart:** a choice of coordinates that represents configurations by variables.
- **Ledger:** a record of every per-box decision (split, no solution, out of range, class label).

**Roles.**

| Role | Taken by |
|---|---|
| Maker of the primary bundle (derivation, two versions, reproduction code) | ChatGPT (OpenAI, version 6.3) |
| Maker of the check bundle (built without seeing the primary bundle) | Muse (Meta) |
| Runs on the research PC and registration | ChatGPT (OpenAI, a conversation separate from the primary maker) |
| Audit (re-reading the ledgers, drafting this note) | Claude (Anthropic) |
| Choice of problem and scope, adoption decisions | the author |

## 2 The paper part: existing theory and how it was tailored

The core of GeoEnclosure is the setup. The setup of this note tailors the following existing theory to this problem.

| Original theory | How it was tailored | Used by |
|---|---|---|
| Reflection symmetry (Huangfu & Meng Thm. 1.1, N = 5–8) | N is even, so the satellites on the two intersection points of the axis and the circle number 2 or 0. With 2, chart V; with 0, chart E: two charts (§2.2) | GeoEnclosure version of the primary bundle |
| Gap lower bound (same paper, Prop. 4.4: every gap > 1/640 rad) | Since π < 16/5, 1/640 rad = 1/(1280π) turn > 1/4096 turn. Weakened to 1/4096 turn to fit the binary grid | both versions of the primary bundle |
| Differences of the equilibrium equations | A parity-free lower bound g ≥ 2π/(3N) (15° for N = 8), proved by the maker (§2.1) | check bundle |
| Interval arithmetic and the Krawczyk method | Outward-rounded enclosure on an integer grid of 2⁻⁴⁸ turn, checking existence and uniqueness | primary bundle |

### 2.1 The lower bound that removes near-collisions (check bundle)

**Lemma.** Let N ≥ 3. In a collision-free central configuration every gap g satisfies g ≥ 2π/(3N). (For N = 2 the equation is f(θ) = 0, whose collision-free solutions are θ = π/3, π, 5π/3; up to identification 2 classes, and the smallest gap π/3 equals 2π/(3·2) exactly. The lemma is used only for N ≥ 3.)

The proof is as in 1-2, §2.1 (take the difference of the two equilibrium equations at the ends of the smallest gap θ, and use that f′ decreases from both ends toward the middle to get f(Nθ/2) ≥ 0). For N = 8 the bound is 2π/24 = 15°. The smallest gap among the 3 classes is about 24.46°, consistent with the bound.

### 2.2 Two charts for even N (GeoEnclosure version only)

The reflection is an involution on the set of satellites; apart from fixed satellites they come in pairs. N = 8 is even, so the satellites on the axis number 2 or 0.
- **With 2 (chart V):** placing them at 0 and 1/2 turn, the configuration is (0, a, b, c, 1/2, 1 − c, 1 − b, 1 − a), 0 < a < b < c < 1/2. Three variables.
- **With 0 (chart E):** each end of the axis passes through the midpoint of a gap. Placing the axis at 0 and 1/2, the configuration is (a, b, c, d, 1 − d, 1 − c, 1 − b, 1 − a), 0 < a < b < c < d < 1/2. Four variables.

If the equilibrium equations hold for the satellites on one side, the rest hold too. The chart variables carry ordering conditions (a < b < c and so on), but the starting box is a rectangular box and boxes violating them are discarded by decisions. The naive version does not use this theorem and measures the 7 dimensions [0, 1]⁷ with one satellite fixed at 0.

### 2.3 Candidate-free discovery and telling classes apart

- **Discovery (primary bundle):** from the centre of a box whose largest width is at most 1/64 turn and that cannot be decided to hold no solution, run Newton's method in that chart for at most 16 steps. If the final point is within 256 ticks of the contracted box, move to the 7-dimensional chart A (one satellite fixed at 0, the other 7 angles as variables; the same as the naive chart) and try Krawczyk certificates from radius 2⁻¹⁶ turn upward. In the GeoEnclosure version, a certificate of radius 2⁻¹⁸ turn is also made on the V or E side, and the two are linked by requiring that the image of the chart's K in A lies inside A's box X. Newton values are not used as proof, and failed certificates are not used for exclusion.
- **Telling classes apart (primary bundle):** erasing labels and ordering around the circle, the N choices of the satellite at the origin and the 2 orientations exhaust the representations of a configuration. A new certificate's K is mapped by these 2N maps; if an image lies inside an existing box X the class is the same, if all images are separated from the existing K in some coordinate the class is new, and otherwise the decision is held.
- **Class labels on leaves:** a search leaf (the box after contraction) is labelled with a class when one of its 2N images in A lies entirely inside that class's certificate box X. If the leaf holds a solution, it is a solution of that class.
- **Check bundle:** the centres of certified boxes are polished by Newton's method inside the bundle, and the polished gap sequences are grouped, including cyclic shifts and reversal, with tolerance 10⁻⁷ rad. Groups are the classes. If the smallest distance between groups is within 100 times the tolerance, the count is to be reported as "ambiguous".

## 3 The two versions of the primary bundle

| | Naive version | GeoEnclosure version |
|---|---|---|
| What is measured | 7 angles with one satellite fixed at 0 (the original equations) | configurations on a mirror axis (3 variables of chart V, 4 of chart E) |
| Starting box | [0, 1]⁷ (turns) | [0, 1/2]³, then [0, 1/2]⁴ |
| Shared | integer grid of 2⁻⁴⁸ turn; outward interval arithmetic (the four operations rounded down and up on integers, transcendental functions from mpmath intervals converted outward to integers; 45 digits for production, 65 for re-reading); bisection of the longest edge (the earlier coordinate on ties, lower half first, depth first); Krawczyk exclusion and contraction for widths of at most 1/32 turn (at most 2 times); collision bound 1/4096 turn; the discovery and class rules above | same |
| Cap | 524,288 decisions, depth 21 × dimension | same |

**How decisions are counted.** The number of nodes of the bisection tree plus the number of root-certificate trials. Newton updates are not counted as decisions and are recorded separately. Splitting is done on the box before contraction, into exact halves.

**Leaf labels.** OUT (on the whole box some gap is smaller than 1/4096 turn, or a required range of angle differences is empty), NO (interval evaluation showed no solution), a class label (§2.3), undecided.

## 4 Results of the primary bundle

Each stage was run once on the research PC, in the order fixed in advance.

| Stage | Result | Decisions | CPU |
|---|---|---:|---:|
| Naive version | **cap reached** (27 undecided boxes) | 524,288 | 3,351.88 s |
| Naive re-reading | confirmed up to where it stopped (no count given) | 524,288 | 469.08 s |
| GeoEnclosure version | covered, 3 classes | 12,750 | 39.26 s |
| GeoEnclosure re-reading | confirmed, 3 classes | 12,750 | 9.52 s |

**Inside the GeoEnclosure version.** Decisions 12,750 = nodes 11,658 + certificate trials 1,092. With two charts, nodes = 2 × leaves − 2. Leaves 5,830 (NO 5,738, OUT 64, class labels 28), maximum depth 42. Newton's method was called 3,912 times; new classes registered 3 times; re-certifications of known classes 543 times.

**28 leaves corresponded to the 3 classes.** The regular octagon can be represented in both chart V and chart E. Its coordinates are (1/8, 2/8, 3/8) in chart V and (1/16, 3/16, 5/16, 7/16) in chart E, both exactly on bisection lines. So several leaves sharing those lines were labelled (24 leaves). The 2 classes that are not regular polygons are represented only in chart E, and appear in 2 ways each according to the orientation of the axis (2 leaves each).

| Class | Gaps (degrees, numerical) | Interval of the largest gap | Certificate chart and radius |
|---|---|---|---|
| Regular octagon | 45 × 8 | [44.9945°, 45.0110°] | V, 2⁻¹⁸ turn (A: 2⁻¹⁶ turn) |
| Largest gap about 157° | 24.46, 25.25, 28.11, 35.90, 157.01, 35.90, 28.11, 25.25 | [157.0003°, 157.0222°] | E, 2⁻¹⁸ turn |
| Largest gap about 92° | 30.97, 32.19, 36.68, 49.49, 92.30, 49.49, 36.68, 32.19 | [92.2910°, 92.3130°] | E, 2⁻¹⁸ turn |

**Inside the naive version.** Leaves 262,000 (NO 260,455, OUT 1,537, class labels 8), maximum depth 93. Newton's method was called 188,872 times (3,912 in the GeoEnclosure version). The classes certified were the two of about 157° and about 92°; the regular octagon was not certified. Decisions 524,288 = visited nodes 524,026 + certificate trials 262. When the cap was reached, 27 large sibling boxes not yet visited remained as undecided (not visited, so not counted as decisions). Their volume is about 94.4% of the starting box (recorded as a rational number), but since the part satisfying the ordering is 1/5040 of the starting box, this fraction is not read as a fraction of the physical region.

## 5 The check bundle

The maker of the check bundle built it without seeing the primary bundle or its results. The N = 7 bundle (1-2) was carried over to N = 8 and made candidate-free.

- **Assumptions.** It relies neither on the reflection-symmetry theorem nor on Prop. 4.4. Near-collisions are removed with the own bound of §2.1, and the whole 7-dimensional space with only rotation fixed is covered.
- **Starting domain.** The gap implementation uses the box [2π/(3N), 2π − (N − 1)·2π/(3N)]⁷ (rad) of gaps g₁, …, g₇. The angle implementation uses α_k ∈ [(k − 1)·2π/(3N), 2π − (N − k + 1)·2π/(3N)] (k = 2, …, 8, α₁ = 0). The audit confirmed that these agree with the first line (the root box) of the ledgers on the research PC.
- **Bisection rule.** The gap implementation bisects the longest edge. The angle implementation bisects the coordinate k that maximises the column sum Σ_i w(J_ik) of the widths of the interval Jacobian, times the width of that coordinate. Both process boxes one layer at a time (breadth first).
- **Interval arithmetic.** The ends of float64 intervals are widened outward by one floating-point step, plus a fixed width (gap implementation: 10⁻¹³ per operation and 10⁻¹² for values of f and f′; angle implementation: 10⁻¹¹ for both). It is not strict outward rounding.
- **Cap.** 100,000,000 decisions. The depth cap was 320 in the preregistration but 256 in the code (§10). The actual maximum depths were 73 and 66.

| | Result | Decisions | Maximum depth | Elapsed |
|---|---|---:|---:|---:|
| Gap implementation | **covered, 3 classes, 0 undecided** (144 certified boxes) | 11,141,435 | 73 | 902.3 s |
| Angle implementation | **covered, 3 classes, 0 undecided** (144 certified boxes) | 2,756,061 | 66 | 176.7 s |

- Class identification: 3 classes in both implementations. Certified boxes: 128 for the regular octagon and 8 for each of the other 2 classes. The 144 certified boxes are not 144 distinct zeros. In a chart with only rotation fixed, a class that is not a regular polygon appears as 8 points according to which satellite is at the origin (1 box each, 8 in total). The regular octagon is the same single point whichever satellite is at the origin, and its 7 coordinates all lie exactly on bisection lines (at multiples of 1/8 of the starting range). So the boxes sharing that corner were presumably each certified, and in fact 2⁷ = 128 corresponded. The smallest distance between groups is about 0.826 rad, far larger than the tolerance 10⁻⁷ rad. The largest residual of the polished points is of order 10⁻¹⁴.
- For N = 7 (1-2) the gap implementation hit its cap; for N = 8 both finished.

**The check bundle reached 3 classes without candidates, relying on neither of the two external results that the primary bundle relied on.**

## 6 Entrance checks and trials on known solutions and artificial models

- **Primary bundle.** Artificial linear force with 8 satellites (1 class of solutions): naive 2 decisions, GeoEnclosure 4. N = 3 with a known answer (3 classes): 395 and 49 decisions. N = 4 (3 classes): 2,769 and 384 decisions. All searched without candidates. In 54 trials of altered records and small-budget re-readings, false counts and missing records were rejected. The failure of the first integrated trial is in §10.
- **Entrance of the primary bundle.** With two precisions, on boxes of radius 2⁻²³ turn containing the exact coordinates of the regular octagon in every chart (including A): K strictly inside X with contraction bound below 1, the enclosure of θ_a (the zero of f′), and agreement of the force intervals at the fixed point. 12 / 12 passed.
- **Check bundle.** All artificial trials passed (full pipeline for N = 3 and 4, a missing class, duplicates, a missing record, outside-box, a singular centre, and the regression of the error of 1-1). Entrance: at the regular octagon max|F| = 7.8 × 10⁻¹⁶, |det DF| = 7.5 × 10³; the interval [1.88, 1.90] for θ_a. Passed.

## 7 Audit and independent checks

| Check | Content | Result |
|---|---|---|
| Re-reading the primary ledgers | Without the maker's code, the tree was rebuilt with the preregistered bisection rule. OUT was checked with integers and NO with the audit's own interval evaluation. For class-labelled leaves, the audit's Krawczyk showed that the solutions inside are of that class only. Roots found separately by the audit (not given as candidates) were placed in the tree in every chart representation | GeoEnclosure version: NO 5,738 / 5,738, class labels 28 / 28; every representation of every root landed in a leaf with the right class label. Naive version: the 27 remaining boxes and their volume agree with the record; OUT 1,537 / 1,537. 0 problems. A copy with a deliberately altered leaf was rejected |
| Re-reading the check ledgers | Read on the research PC with the audit's scripts (gap implementation 296 MB, angle implementation 98 MB, compressed) | Gap implementation: excluded leaves 5,570,574 / 5,570,574. Angle implementation: 1,377,886 of 1,377,887 confirmed; one closed by the additional check below. Every audit root lies in a certified box, and no certified box contains none of the roots |
| Parts cut away in the check bundle | For children recorded after shrinking, the part of the parent's half outside the child was split into slabs and checked (the same method as 1-2, §7) | Gap implementation: 1,779,191 slabs; angle implementation: 643,837 slabs; 0 slabs not confirmed in both. Re-certification of certified boxes 144 / 144 and 144 / 144 |
| Additional check of one excluded leaf | One leaf of the angle implementation (width of order 10⁻⁹ rad) that the first audit could not re-exclude was a box extremely close to the regular-octagon solution. The regular octagon lies outside that box (by about 2.5 × 10⁻⁹ rad in one coordinate) and inside the certified sibling box | The audit re-certified the sibling independently. Bisecting the leaf where needed, it combined exclusion with uniqueness of the zero in the box formed with the sibling (that zero being the sibling's zero), and confirmed that no unknown zero remains |
| The audit's own count | Searching from 20,000 floating-point initial values | 3 classes (not a proof) |

Both implementations of the check bundle and the audits run on the research PC confirmed that the initial box equals the declared domain. The audit's checks also use floating point with a fixed margin (partly mpmath intervals), with small tolerances in endpoint comparisons and in cutting slabs. They therefore strengthen the diagnosis that no zero was lost by cutting, but are not a proof that encloses all real arithmetic exactly. The check bundle's class identification (grouping within a tolerance) is likewise a numerical identification, not a proof that zeros are the same.

## 8 Problems posed (open questions)

1. **Do the classes for N = 8 run out at 3?** Three searches reached 3 classes without candidates. One assumes two external results; two rely on neither. All are interval-arithmetic diagnoses, not proofs.
2. **How does the cost change without candidates?** Up to 1-2, root boxes were built from candidates. In this note's GeoEnclosure version, 1,092 of the 12,750 decisions were certificate trials, and Newton's method was called 3,912 times. Where does the number of decisions grow with or without candidates?
3. **Why did both implementations of the check bundle finish for N = 8?** For N = 7 the gap implementation hit its cap. N = 7 sits right next to the threshold where a pair of eigenvalues of the regular N-gon crosses 0 (1-2, §8 question 4). Is it related that this closeness disappears at N = 8?
4. **What if the effects in the ratio were separated?** Running, under the same rules, a naive version that only imposes the ordering (without reflection) would separate the effect of lowering the dimension from that of the ordering.
5. **Are the regular octagon and the 3 classes for N = 6 in 1-1 similar in shape?** The 3 classes for N = 6 (regular hexagon, largest gaps about 91.96° and about 198.82°) and for N = 8 (regular octagon, about 92.30° and about 157.01°) both contain a regular polygon and a class whose largest gap is about 92°. Coincidence, or a connection?

## 9 What this problem shows and what it does not

**What it shows.**
1. Even without candidates, the GeoEnclosure version closed the whole domain in 12,750 decisions and certified 3 classes. The naive version under the same rules did not finish at 524,288 decisions and could not certify the regular octagon.
2. Two implementations that do not rely on the reflection-symmetry theorem reached the same 3 classes. However, the two share their maker, model and gap lower bound, and the three searches are not mutually independent proofs.

**What it does not show.**
1. **It is not a proof that N = 8 has 3 classes.** The evidence grade is DIAGNOSTIC_ONLY.
2. **The ratio 41 is a lower bound on the difference from "this naive version", and the effects of the setup enter it together.** The effect of lowering the dimension and the effect of the changed fraction satisfying the ordering are not separated. No comparison was made with existing interval tools for finding all solutions.
3. **The GeoEnclosure version relies on external theorems that are preprints (Huangfu & Meng, Thm. 1.1, Prop. 4.4).**
4. The way roots are found differs from 1-2 and earlier (with candidates → without), so the decision counts of the series cannot be compared directly side by side.

## 10 Record of deviations, failures and unconfirmed items

- **First failure of the primary bundle's artificial trial.** In the linear model, a box of chart E was immediately contained in the class registered in chart V. The test wrongly expected a duplicate certificate to be produced every time. Only the test's check was corrected (requiring that the attributions in both V and E are the same class and that a new registration happens only once); the computational code and conditions were not changed. The first version and its original records are kept in the reproduction package. The entrance was measured once, after this.
- **Installation on the research PC before approval.** The operator of the research PC prepared a Python 3.12 environment to run the primary bundle before the author's approval. The author approved it afterwards, and it is recorded as a deviation. The bundle's code and conditions did not change.
- **The maker of the check bundle saw the N = 8 count after production.**
  - The audit wrote the number of classes for N = 8 into §8 question 6 of the draft of 1-2, and the maker of the check bundle read that draft in order to comment on it. The maker corrected its declaration on its own initiative.
  - Times: bundle registered and fixed 08:22; count written into the draft 09:56; production started 11:00; results registered 11:18; the draft read around 11:21. The bundle is candidate-free, with no place where the count is an input. The maker does not touch the research PC.
  - The original declaration ("has not seen the N = 8 count") was not rewritten; a disclosure was added (`AMENDMENT_DISCLOSURE.md`, check branch @ `89ed89c`).
  - Following this, it was decided not to show drafts to the maker of the check bundle until all its checks in the series are finished.
- **One leaf unconfirmed in the audit's re-reading.** §7. The one leaf that could not be confirmed with the first setting (own bisection up to 20 levels) was closed after confirming that the regular-octagon solution lies just outside that box and inside the certified sibling box, by combining exclusion with uniqueness together with the sibling. The decision criteria were not relaxed.
- **Mismatch of the check bundle's depth cap.** The preregistered depth cap was 320, but the code's default was 256, and production ran with it. The actual maximum depths were 73 (gap implementation) and 66 (angle implementation), reaching neither cap. The results are unaffected, so nothing was re-run.
- **Where the ledgers are kept.** The check bundle's ledgers (about 394 MB in total, compressed) are kept on the research PC, with SHA-256, size, line count and first and last three lines registered.
- **What the audit did not check.** The NO leaves of the primary bundle's naive version. Reproducing the research-PC runs on the audit's machine.
- **Evidence grade.** All DIAGNOSTIC_ONLY.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`.

| Item | Branch / commit |
|---|---|
| Primary bundle | `astra/coorbital-n8-20261212` @ `ed08ebf` |
| Primary bundle results | `dig/coorbital-n8-primary-result-20261212` @ `1291afe` |
| Check bundle (entrance, production, identification, audit outputs, the three lines of leaf 2750964, the disclosure) | `muse/coorbital-n8-check-20261212` @ `89ed89c` (includes the disclosure) |
| Rulings, audit records, the audit's checking code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/coorbital_n8_n9_20261212/` |

The audit's checking code is in `docs/coorbital_n8_n9_20261212/chat_checks/` of `experimental-mathematics-ai-collaboration` @ `5cbc52f`. The SHA-256 of the versions run on the research PC (`muse_ledger_recheck_stream.py` `7ba4aff5…`, `muse_cutaway_recheck.py` `308b1900…`, the audit's roots `656ab580…`) is registered in the check bundle's `runs/n8_chat_scripts.sha256`.

Production environments: primary bundle Python 3.12.16, mpmath 1.3.0, NumPy 2.3.5. Check bundle and the research-PC audits Python 3.13.14, mpmath 1.3.0, NumPy 2.3.5.

## Use of AI

The primary bundle (derivation and reproduction code) was made by ChatGPT (OpenAI, version 6.3) under the author's direction. The check bundle was made by Muse (Meta) without seeing the primary bundle. Runs on the research PC and registration were handled by a separate ChatGPT conversation. The audit and the draft of this note were handled by Claude (Anthropic). The pre-publication reviews were done by ChatGPT and Gemini (Google). The choice of problem and scope, the adoption decisions and responsibility for the content rest with the author.

## References

- H. Salo, C. F. Yoder, The dynamics of coorbital satellite systems, *Astronomy and Astrophysics* 205 (1988) 309–327 (original not read).
- J. M. Cors, J. Llibre, M. Ollé, Central configurations of the planar coorbital satellite problem, *Celestial Mechanics and Dynamical Astronomy* 89 (2004) 319–342.
- X. Huangfu, Z. Meng, Reflection symmetry in the equal-mass 1+N coorbital problem for 5 ≤ N ≤ 8, arXiv:2610.31036v1 (2026) (Thm. 1.1, Prop. 4.4, §1.1).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1–5*, Zenodo, 2026. doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180.
- K. Furuta, *GeoEnclosure Experiment 1* (1-1 of this series), Zenodo, 2026. doi:10.5281/zenodo.25084628.
- K. Furuta, *GeoEnclosure Experiment 1-2*, Zenodo, 2026. doi:10.5281/zenodo.25110440.
