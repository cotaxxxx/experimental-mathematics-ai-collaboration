# GeoEnclosure Experiment 1-2: Do the Equilibria of Seven Satellites Run Out at Five?
## Two interval-arithmetic diagnoses agree on 5 classes, and the naive count did not finish

2026-12-1x · DAYBREAK · Version 1.1 (the Japanese text is authoritative) · draft

Changes from Version 1.0 (2026-12-12) are listed under "Version history" at the end.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note doi:10.5281/zenodo.24421364; Worked Examples 1–5 (doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180); Experiment 1-1 (published as Experiment 1, doi:10.5281/zenodo.25084628); Experiment 1-3 (doi:10.5281/zenodo.25113435), 1-4 (doi:10.5281/zenodo.25114965); the review 1-5.

## Abstract

This note is an experiment with GeoEnclosure (a method that first narrows the search domain by structure and then encloses the whole domain with interval arithmetic). The test bed is the count of central configurations of coorbital satellites, here with 7 satellites (N = 7). The aim is not to prove the number of classes but to measure how far GeoEnclosure can verify.

**The naive count did not finish; the GeoEnclosure version did.** The two versions of the primary bundle share the grid width, the interval arithmetic, the decision rules and the cap on decisions. Only the search variables and the starting domain change, following the reflection symmetry. The naive version measures the 6 dimensions left after fixing rotation; the GeoEnclosure version measures only configurations lying on a mirror axis (3 dimensions).

| | Search dimension (naive → GeoEnclosure) | Decisions | Ratio | CPU time |
|---|---|---:|---:|---|
| N = 4 (Experiment 1-1) | 3 → 1 and 2 | 2,396 → 253 | about 9.5 | 0.59 s → 0.08 s |
| N = 6 (Experiment 1-1) | 5 → 2 and 3 | 139,715 → 1,890 | about 74 | 65.5 s → 0.98 s |
| **N = 7 (this note)** | **6 → 3** | **unfinished at 524,288 → 6,765** | **more than 77** | **unfinished at 389 s → 4.15 s** |

For N = 7 the naive version did not finish even at the cap of 524,288 decisions, while the GeoEnclosure version finished in about 1/77 of that. The ratio 77 is a lower bound on the ratio that would hold if the naive version were continued to the end under the same rules; the ratio at completion was not measured. As N went from 4 to 6 to 7 the difference kept growing, and at N = 7 the naive version no longer fitted within the cap. Two effects enter the ratio together. Re-choosing coordinates to follow the reflection symmetry lowered the search dimension from 6 to 3, and at the same time changed the fraction of the starting box that satisfies the ordering conditions. In both versions the starting box is a rectangular box, and boxes violating the ordering are discarded by decisions. The satisfying fraction is 1/6! = 1/720 for the naive [0, 1]⁶ and 1/3! = 1/6 for chart O's [0, 1/2]³. The two effects were not measured separately.

**The test problem.** N small satellites of equal mass share one circular orbit around a heavy primary. In the limit where the satellite mass goes to 0, the arrangements that rotate rigidly (central configurations) are the collision-free solutions of the following equations in the satellite angles α₁, …, α_N (rad):

Σ_{j≠i} f(α_j − α_i) = 0 (i = 1, …, N), f(θ) = sin θ · (1 − 1/(8|sin(θ/2)|³))

Count solutions related by rotation, reflection or relabelling as one class. How many classes are there?

- **What is known.**
  - N = 4 was proved by Albouy & Fu (2009): 3 classes.
  - N = 5 was classified by Huangfu & Meng (arXiv:2610.31036, October 2026, preprint): 3 classes. The same paper shows that the configurations are reflection-symmetric for N = 5–8, but states in its text (§1.1) that it does not classify N = 6, 7, 8.
  - For N = 6, Experiment 1-1 gave 3 classes as a conditional interval-arithmetic diagnosis.
  - For N = 7, the numerical results of Cors, Llibre & Ollé (2004) list 5 classes (the numerical results of Salo & Yoder 1988 are also reported as giving 5). A numerical search cannot exclude others. Within what we checked, we could not find a complete proof of the classification for N = 7.
- **What was checked.** Not only that the 5 candidate solutions exist. To see whether any other solution remains, the whole angle space was divided into boxes. A box that could neither be matched to the root box of a candidate nor shown to contain no solution was to be kept as "undecided". This time no answer-check problem was included; only N = 7 was counted.

**Were the tool's answers right?** The GeoEnclosure version's answer was checked by a check bundle (a set of code, inputs, run rules and result records) built by a different maker, along a line of reasoning with different assumptions.

| Bundle | Implementation | N = 7 | Decisions | Dependence on external results |
|---|---|---|---:|---|
| Primary | GeoEnclosure version | **5 classes**, 0 undecided in the ledger | 6,765 | reflection symmetry (Huangfu & Meng, Thm. 1.1) and the gap lower bound (same paper, Prop. 4.4) |
| Primary | naive version | **did not finish** (cap reached) | 524,288 (cap) | the gap lower bound (Prop. 4.4) |
| Check | angle implementation (reader side) | **5 classes**, 0 undecided in the ledger | 10,353,213 | none (the gap lower bound was proved on paper by its maker) |
| Check | gap implementation (maker side) | did not finish (stopped because the next layer would exceed the cap) | 18,270,811 | none |

The two implementations that finished, along two lines of reasoning with different assumptions, both detected the same 5 classes (the regular heptagon, and 4 classes whose largest gaps are about 69.3°, 179.4°, 60.55° and 60.39°). There were 0 undecided boxes in the ledgers.

**This note poses a problem.** Whether the classes for N = 7 run out at these 5 is left open. The computation here is a conditional diagnosis that supports it. We do not claim a new theorem. The evidence grade is DIAGNOSTIC_ONLY (an interval-arithmetic diagnosis, not a proof claim). "Cover", "root certificate" and "0 undecided" in this note all refer to decisions recorded in the ledger by each implementation's interval evaluation. We leave the proof to others.

**By-products.**
1. At the entrance stage of the primary bundle, around the regular heptagon solution, the condition number of the naive version's coordinate choice (chart) (about 2,360) was about 3 times that of the mirror chart (about 785). The contraction bound on a box of the same radius was also larger for the naive chart. Where the naive version stumbles showed up before the global search (§6, §10). When the audit looked into it later, the regular heptagon turned out to sit right next to the threshold where the sign of an eigenvalue of the regular N-gon changes (the linear-stability threshold N ≥ 7) (§8, question 4).
2. Inside the check bundle, two implementations with the same model, the same lower bound and the same cap split into "finished" and "did not finish", differing in variables, bisection rule and details of interval evaluation (§5).
3. The check bundle's own lower bound 2π/(3N) (§2.1) is 120°/7 ≈ 17.14° for N = 7. This is about 48 times the value 1/160 rad (about 0.358°) of Huangfu & Meng's Prop. 4.4 for N = 7. The smallest gap among the 5 classes is about 26.28°.

**Failures are included.** The entrance of the primary bundle stopped once. The gap implementation of the check bundle hit its cap. The check bundle's class identification failed once because of a mismatch in the form of an input. The audit's re-reading could not confirm 224 leaves at its first depth. An external review pointed out that the audit had not checked the parts cut away when the check bundle shrank its boxes; the audit added a check and confirmed them (§7, §10).

## 1 The problem and where this note stands

**Model.** The same as in Experiment 1-1. The primary has mass 1, each satellite mass ε, and we take ε → 0. The satellites lie on a circle of radius 1 and the whole rotates at a constant angular speed. The condition for a central configuration is the angle equation of the abstract (Cors, Llibre & Ollé 2004). f is odd and 2π-periodic. The equations for i = 1, …, N sum identically to 0, so it suffices to solve the N − 1 equations left after omitting any one. In implementations that measure angles in turns (1 turn = 1), differences are multiplied by 2π before being passed to f.

**Classes.** Solutions related by rotation, reflection or relabelling form one class. Only collision-free solutions are counted. Continuation to finite masses and stability are not treated.

**Where this note stands.** This is the second note of the first series of GeoEnclosure "Experiments" (coorbital satellites, with N = 6, 7, 8, 9 published as 1-1 to 1-4). The Experiments take problems for which, within what we checked, we could not confirm a complete answer (a proof), and open what comes out as questions. Failures are included. **The aim is not to prove the number of classes for each N. It is to measure how far GeoEnclosure can verify.** Along the coorbital series (N = 4, 6, 7, …) we watch how the difference from the naive count grows with N and where the naive count stops finishing. Experiment 1-1 included the known case N = 4 as an answer check. This note includes no answer-check problem (the author's decision). Trials on inputs with known answers were done inside each bundle (§6).

**Terms.** The text uses the following terms.
- **Bundle:** a set of code, inputs, run rules and result records.
- **Chart:** a choice of coordinates that represents configurations by variables.
- **Candidates:** the 5 numerically known solutions, used as starting points for building root boxes. The primary bundle used the values of the N = 7 table of Cors, Llibre & Ollé (Table 6). The maker of the check bundle built its candidates from its own numerical search (1,359 initial values). That maker, however, declared that when reading the draft of Experiment 1-1 it had seen a sentence mentioning the number reported numerically for N = 7.

**Roles.** The text uses role names.

| Role | Taken by |
|---|---|
| Maker of the primary bundle (derivation, two versions, reproduction code) | ChatGPT (OpenAI) |
| Maker of the check bundle (built without seeing the primary bundle) | Muse (Meta) |
| Runs on the research PC and registration | ChatGPT (OpenAI, a conversation separate from the primary maker) |
| Audit (re-reading the ledgers, drafting this note) | Claude (Anthropic) |
| Choice of problem and scope, adoption decisions | the author |

**Three kinds of "re-reading".** The text uses three re-readings that mean different things.
- **Re-reading in the primary bundle:** another program by the same maker checks the same ledger with its own arithmetic.
- **The reader side of the check bundle (angle implementation):** without reading the maker side's ledger, it covers the whole domain again with different variables (angles) and a different bisection. It is a separate cover.
- **The audit:** the ledgers and candidate roots are inspected with code written by the auditor.

## 2 The paper part

### 2.1 Lower bounds that remove near-collisions

| Bundle | Bound used | Source |
|---|---|---|
| Primary | gap ≥ 1/1024 turn | Huangfu & Meng, Prop. 4.4 (for N = 7, gap > 1/160 rad). Since 1/160 rad = 1/(320π) turn > 1/1024 turn (because π < 3.2), it was weakened slightly to fit the binary grid |
| Check | gap ≥ 2π/(3N) (120°/7 ≈ 17.14° for N = 7) | the maker's own proof (Experiment 1-1, §2.3); it does not use the parity of N |

**Lemma.** Let N ≥ 3. In a collision-free central configuration, every gap g satisfies g ≥ 2π/(3N).

**Proof.** Let θ > 0 be the smallest gap and place its two satellites at angles 0 and θ. Let the remaining satellites be at β₁ < … < β_{N−2}. Since every gap is at least θ, 2θ ≤ β_j ≤ 2π − θ, and the intervals I_j = [β_j − θ, β_j] have disjoint interiors. Put U = ∪ I_j; then U ⊂ [θ, 2π − θ] and |U| = (N − 2)θ.

The equilibrium equations of the satellites at 0 and θ are f(θ) + Σ_j f(β_j) = 0 and −f(θ) + Σ_j f(β_j − θ) = 0. Taking the difference,

∫_U f′ = Σ_j [f(β_j) − f(β_j − θ)] = −2f(θ).

For 0 < s < 2π, f′(s) = cos s + (2 − sin²(s/2))/(8 sin³(s/2)); for 0 < s < π, f″(s) = −sin s − cos(s/2)(6 − sin²(s/2))/(16 sin⁴(s/2)) < 0; and f′(2π − s) = f′(s). So f′ decreases from both ends toward the middle.

Put t = Nθ/2 (t ≤ π since Nθ ≤ 2π). The two intervals of B = [θ, t] ∪ [2π − t, 2π − θ] have disjoint interiors and |B| = |U|. On B, f′ is not smaller than f′ on the part of [θ, 2π − θ] outside B, so

−2f(θ) = ∫_U f′ ≤ ∫_B f′ = 2[f(t) − f(θ)]

(the last equality uses f(2π − x) = −f(x)). Hence f(t) ≥ 0. For 0 < t ≤ π, f(t) < 0 only when t < π/3, so t ≥ π/3, that is, θ ≥ 2π/(3N). ∎

(For N = 2 the equation is f(θ) = 0, whose collision-free solutions are θ = π/3, π, 5π/3; up to identification 2 classes, and the smallest gap π/3 equals 2π/(3·2) exactly. The lemma is used only for N ≥ 3.)

The history of the derivation (the error in the first version, and how it reached this short form through a case analysis) is written in Experiment 1-1, §2.3. For N = 7, |U| = 5θ and each side of B has length 5θ/2. B is a set used to build an upper bound for the integral, so its lengths need not be integer multiples of θ. The smallest gap among the 5 classes is about 26.28°, consistent with the bound.

### 2.2 Reflection symmetry and a single chart for odd N (GeoEnclosure version only)

By Huangfu & Meng, Thm. 1.1, every central configuration for N = 7 has a mirror axis.

When N is odd, the axis always passes through one satellite and the middle of the opposite gap. The primary maker's derivation is as follows.
- The reflection is an involution on the set of satellites; apart from fixed satellites, satellites come in pairs. Since N is odd, the number of fixed satellites is odd as well.
- The axis meets the circle at only 2 points and there are no collisions, so exactly 1 satellite is fixed. There is no satellite at the other intersection point, and its two neighbours are exchanged by the reflection.
- Rotating the fixed satellite to 0, the configuration can be written (0, a, b, c, 1 − c, 1 − b, 1 − a) (in turns, 0 < a < b < c < 1/2).

For N = 6 there are two types of axis (V through satellites and E through gaps), and 2 charts were needed. For N = 7 one chart O suffices, and every class can be represented at least once. The tangential forces on the satellite on the axis cancel pair by pair, and the tangential forces on two mirror-paired satellites have opposite signs. Hence, if the equilibrium equations hold for the 3 satellites on one side, the remaining equations hold too.

The naive version does not use this theorem and measures the 6 dimensions left after fixing one satellite at 0.

### 2.3 Existence and uniqueness of roots, and telling classes apart

Both bundles used the interval Krawczyk method on a small box around each solution and confirmed, by each implementation's interval evaluation, that the box passes the existence-and-uniqueness test (a root certificate). How classes were told apart differs between the bundles.
- The primary bundle separated classes by showing that the intervals of the largest gap are disjoint. The largest gap does not change under rotation, reflection or relabelling. Even the closest two (about 60.55° and about 60.39°) had disjoint intervals (§4).
- The check bundle matched clusters of certified boxes against the whole gap sequence of each candidate, including cyclic shifts and reversal (tolerance 10⁻⁶ rad). A cluster that matched no candidate was to be reported as a possible new class (§5). Matching within a tolerance is a numerical identification, not a proof that the roots are the same.

## 3 The two versions of the primary bundle

| | Naive version | GeoEnclosure version |
|---|---|---|
| What is measured | 6 angles after fixing one satellite at 0 (the original equations) | configurations on the mirror axis (a, b, c of chart O) |
| Starting box | [0, 1]⁶ (turns) | [0, 1/2]³ |
| Shared | integer grid of 2⁻⁴⁸ turn, outward interval arithmetic (below), bisection of the longest edge (the earlier coordinate on ties, lower half first, depth first), Krawczyk exclusion and contraction for widths of at most 1/32 turn (at most 2 times), collision bound 1/1024 turn, the same 5 candidates and the same 6-dimensional root boxes and class identification | same |
| Cap | 524,288 decisions, depth 126 | same |

**Interval arithmetic.** The primary bundle works on an integer grid of 2⁻⁴⁸ turn and rounds the ends of the four arithmetic operations outward by rounding down and up. π and the trigonometric functions take the ends of mpmath interval arithmetic and convert them outward to integer ends (45 digits for production, 65 for re-reading). The rounding is built to enclose the true values. There are three reasons why the computation as a whole is still not claimed as a proof: the external theorem is a preprint, the correctness of the implementation itself has not been independently verified, and the check bundle's interval arithmetic is not strictly outward-rounded (§5).

**How decisions are counted.** The number of decisions is the number of nodes of the bisection tree plus the number of root-certificate trials. A root certificate tries the radii 2⁻¹⁶, 2⁻¹⁸, 2⁻²⁰, 2⁻²⁴ turn in this order and takes the first success. For the 5 classes there were 8 trials in total (1 each for T1 and T2, 2 each for R, T3 and T4).

**Leaf labels.** OUT (on the whole box, some gap is smaller than 1/1024 turn), NO (interval evaluation showed no solution), a class label (an image of the box is contained in the root-certificate box of a class), undecided. An image is the box mapped into the naive coordinates (the 6 angles with one satellite fixed at 0) by one of the 14 maps given by the 7 choices of the satellite at the origin and the 2 orientations. If one image fits, any zero left in the box belongs to that class. The reader re-reads the same tree with its own arithmetic. It does not narrow boxes with the maker's intervals and may bisect each leaf itself up to 12 more levels.

## 4 Results of the primary bundle

On the research PC, each stage was run once in the order fixed in advance.

| Stage | Result | Decisions | CPU |
|---|---|---:|---:|
| Naive version | **cap reached** (25 undecided boxes) | 524,288 | 388.9 s |
| Naive re-reading | confirmed up to where it stopped (no count given) | 524,288 | 154.8 s |
| GeoEnclosure version | covered, 5 classes | 6,765 | 4.15 s |
| GeoEnclosure re-reading | confirmed, 5 classes | 6,765 | 2.66 s |

The re-reading's decision count is the re-reading's own count. No extra bisection was needed, so it equals the original count.

The GeoEnclosure tree had 3,379 leaves (NO 3,359, OUT 14, class labels 6), 6,757 nodes (= 2 × 3,379 − 1) and maximum depth 42. Decisions 6,765 = nodes 6,757 + certificate trials 8.

There are 6 class-labelled leaves for 5 classes: one each for R, T1, T2 and T3, and two for T4. The T4 root lies in only one leaf; the other was labelled T4 because the image of its shrunk box fitted in T4's root-certificate box (audit output `astra_n7_result_recheck_output.txt`). Classes are counted by distinct root certificates, not by leaves (the primary bundle's derivation).

When the naive version reached the cap, its tree had 262,128 leaves (NO 261,669, OUT 451, class labels 8: T1 4, T2 4) and 262,152 split nodes. Decisions 524,288 = visited nodes 524,280 + certificate trials 8. The 25 undecided boxes are sibling boxes not yet visited and are not counted as decisions.

| Class | Gaps (degrees, numerical, rounded to 2 decimals) | Interval of the largest gap | Root-box radius |
|---|---|---|---|
| R (regular heptagon) | 51.43 × 7 | [51.4272°, 51.4313°] | 2⁻¹⁸ turn |
| T1 | 49.28, 41.59, 39.58, 41.59, 49.28, 69.33, 69.33 | [69.3268°, 69.3433°] | 2⁻¹⁶ turn |
| T2 | 28.54, 26.28, 26.28, 28.54, 35.46, 179.45, 35.46 | [179.4362°, 179.4582°] | 2⁻¹⁶ turn |
| T3 | 48.78, 45.40, 45.40, 48.78, 55.55, 60.55, 55.55 | [60.5454°, 60.5509°] | 2⁻¹⁸ turn |
| T4 | 51.64, 45.90, 44.14, 45.90, 51.64, 60.39, 60.39 | [60.3904°, 60.3946°] | 2⁻¹⁸ turn |

The 5 intervals are pairwise disjoint. The intervals of T3 and T4 are about 0.15° apart.

**What the naive version left.** The naive version proceeds depth first, so when it reached the cap, 25 large sibling boxes not yet opened remained. Their volume is about 94.6% of the starting box [0, 1]⁶. The region satisfying the order 0 < α₁ < … < α₆ < 1, however, is only 1/720 of the starting box. This fraction is not to be read as a fraction of the physical region (a rule fixed in the preregistration). The only classes whose root-certificate boxes the naive version reached were T1 and T2.

## 5 The check bundle

The maker of the check bundle built it without seeing the primary bundle or its results. The code of Experiment 1-1's check bundle (the corrected version) was used for N = 7 as it was.

- **Assumptions.** It relies neither on the reflection-symmetry theorem nor on Prop. 4.4. Near-collisions are removed with the own lower bound of §2.1, and the whole 6-dimensional space with only rotation fixed is covered.
- **Two implementations.** The maker side (gap implementation) uses the gaps g₁, …, g₆ as variables and bisects the longest edge. The reader side (angle implementation) uses the angles α₂, …, α₇ as variables and bisects by contributions to the Jacobian: the column sum Σ_i w(J_ik) of the widths of the interval Jacobian times the width of coordinate k, bisecting the coordinate that maximises it. Both process boxes one layer at a time (breadth first). The reader side does not use the maker side's records.
- **Starting domain.** The maker side uses the gap box [2π/21, 2π − 6·2π/21]⁶ (rad; 2π/21 = 2π/(3N)). The reader side uses α_k ∈ [(k − 1)·2π/21, 2π − (8 − k)·2π/21] (k = 2, …, 7, α₁ = 0).
- **Interval arithmetic.** The ends of float64 intervals are widened outward by one floating-point step, plus a fixed width. It is not strict outward rounding. The added width differs between the implementations (gap implementation: 10⁻¹³ per operation and 10⁻¹² for values of f and f′; angle implementation: 10⁻¹¹ for both).
- **Cap.** 20,000,000 decisions, depth 256. Raised in the preregistration from 2,000,000 for N = 6. The decision cap was passed in the run command (`--cap 20000000`); the depth cap is the code's default and matches the preregistration.

| | Result | Decisions | Maximum depth | Elapsed time |
|---|---|---:|---:|---:|
| Angle implementation (reader side) | **covered, 5 classes, 0 undecided in the ledger** (29 certified leaves) | 10,353,213 | 81 | 590 s |
| Gap implementation (maker side) | **stopped because the next layer would exceed the cap** (7 certified leaves, 2,423,038 undecided boxes) | 18,270,811 | 61 | 889 s |

- The decision count counts only processed nodes. In the gap implementation, processing all 2,423,038 unprocessed boxes would bring the total to 20,693,849 decisions, beyond the cap of 20,000,000, so it stopped just before.
- The volume of the gap implementation's undecided boxes was 1.04×10⁻¹² of the starting box (the gap box). Still, the roots of 4 classes (R, T1, T3, T4) remained there uncertified. Even as the volume became small, the certification of roots had not finished. Only T2 was certified.
- Class identification identified 5 classes in the angle implementation, with 0 unidentified clusters. In the gap implementation it identified only T2.
- Elapsed times are wall-clock times recorded by the maker's program (research PC). They are measured differently from the CPU times of §4.

**The check bundle reached 5 classes for N = 7 without relying on either of the two external results assumed by the primary bundle** (angle implementation). The GeoEnclosure version of the primary bundle and this line, with different assumptions, gave the same number.

**A split inside the same bundle.** The two implementations share the model, lower bound and cap, and differ in variables (gaps or angles), bisection rule (longest edge or Jacobian contribution) and details of interval evaluation (widening widths, the limit on Krawczyk iterations, how the centre is checked to be admissible). The limit on Krawczyk iterations is 10 in the gap implementation and 6 in the angle implementation. The gap implementation checks at every iteration that the centre is admissible; the angle implementation does not check this at every iteration (it checks the gaps of the image K). Which difference separated the results was not isolated. In Experiment 1-1 (N = 6) both finished; for N = 7 only the angle implementation finished.

## 6 Entrance checks and trials on known solutions and artificial models

- Before production, trials on known solutions and artificial models and the entrance checks were done. The global computation for N = 7 was not run until production. The primary bundle was developed on its maker's work machine and the check bundle on the research PC. The primary bundle stopped at its first entrance, so its conditions were revised and checked once more (§10). Each bundle's production was run once.
- **Known solutions and artificial models (primary bundle).**
  - N = 3 with a known answer (3 classes): covered by the naive version in 362 decisions and the GeoEnclosure version in 38, and confirmed by re-reading.
  - 7 satellites with the force replaced by "next gap − previous gap" (1 class of solutions): the GeoEnclosure version covered it in 198 decisions. The naive version was expected to finish in 8,192 decisions but hit the cap. This miss of the expectation is kept as recorded (§10).
  - Records with numbers or classes deliberately altered, records with leaves removed, and false exclusions were all rejected by the checks.
- **Entrance (primary bundle).** With two precisions and two ways of assembly, the following were checked:
  - root certificates of the 5 candidates and separation of their largest gaps
  - the enclosure of θ_a (the zero of f′)
  - Krawczyk contraction on a fixed-radius box around the regular heptagon
  - agreement of the force intervals at the fixed point of chart O
- **Known solutions (check bundle).** N = 3 with the same f (3 classes, 211 decisions) and N = 4 (3 classes; maker side 2,049 decisions, reader side 1,059). Every deliberately broken record was rejected, and the regression trial for the error of Experiment 1-1 (§10) passed.
- **Entrance (check bundle).** For each of the 5 candidates, the largest absolute residual max_i |F_i| < 10⁻¹⁰ and the absolute value of the 6 × 6 Jacobian determinant with rotation fixed > 10⁻³ (angles in rad); the interval [1.88, 1.90] for θ_a. It passed. This is a numerical check at the candidate points, separate from a guarantee of regularity on whole root boxes.

## 7 Audit and independent checks

| Check | Content | Result |
|---|---|---|
| Re-reading the primary ledgers | Without the maker's code, the tree was rebuilt with the preregistered bisection rule. OUT leaves were checked exactly with integers, and NO leaves with the audit's own interval evaluation (natural form, Krawczyk, own bisection). The roots found by the audit were placed in the tree in every chart representation | GeoEnclosure version: NO leaves 3,359 / 3,359 confirmed; every representation of every root landed in a leaf with the label of its class. Naive version: the 25 remaining boxes equal the undecided list; OUT 451 / 451. The naive version's NO leaves were not checked, since that version gives no count |
| Re-reading the check ledgers | The ledgers kept on the research PC (gap implementation 6.7 GB, angle implementation 3.3 GB) were read on the research PC with the audit's scripts. The consistency of the recorded bisection trees, re-exclusion of the excluded leaves and the positions of the roots were checked | Gap implementation: excluded leaves 7,923,880 / 7,923,880. Angle implementation: excluded leaves 5,176,578 / 5,176,578 (224 of them confirmed with deeper bisection, §10). The 29 certified leaves of the angle implementation correspond one to one to the 29 root points of the 5 classes (1 for the regular heptagon, 7 for each of the other 4) |
| Contraction at the regular heptagon | For the naive chart and chart O, the audit computed by itself the bound on ‖I − CJ(X)‖∞ and the condition number (2-norm) of the Jacobian at the midpoint | agrees with the primary bundle's values (2.333 and 0.687 at radius 2⁻¹⁶, 0.583 and 0.172 at 2⁻¹⁸) |
| Parts cut away in the check bundle | The check bundle records a child box after shrinking it by Krawczyk contraction and by cutting along the constraints. The part of the parent's half box outside the recorded child therefore lies in no leaf. The audit split this part, child by child, into at most 12 slabs and excluded them with its own interval evaluation. Slabs that could not be excluded because a root lies on a split face or corner were closed by showing that the box formed with the kept child (or a leaf re-certified by the audit) has exactly one zero, and that this zero is the very zero inside the kept child (or of the re-certified leaf). No slab holds a new zero. The difference between the root box and the declared starting domain, and the audit's re-certification of the certified leaves, were checked as well (research PC) | Angle implementation: 1 slab between the root box and the starting domain confirmed; 1,061,762 children recorded smaller than their halves; all 1,622,317 slabs confirmed (direct exclusion 1,373,026, own bisection 249,125, uniqueness in the combined box 166). Certified leaves re-certified 29 / 29. Gap implementation: root box equal to the starting domain; 725,269 children; all 1,020,192 slabs confirmed. Certified leaves 7 / 7. Slabs not confirmed: 0 in both |
| The audit's own count | Counting the classes for N = 7 by trying many floating-point initial values | 5 classes (not a proof) |

The audit's checks also use floating point with margins and are not proofs. The check of the cut-away parts was added in response to an external review (§10).

## 8 Problems posed (open questions)

1. **Do the classes for N = 7 run out at 5?** The computation here gave 5 classes along two lines. One assumes two external results, reflection symmetry and the gap lower bound; the other relies on neither. Both are interval-arithmetic diagnoses, not proofs. We leave the proof to others.
2. **Where does the naive count stop finishing?** With the same grid and the same rules, the naive version took 2,396 decisions for N = 4 and 139,715 for N = 6. For N = 7 it did not finish even at 524,288. The version with dimension lowered by reflection took 253, 1,890 and 6,765. How does the difference behave at N = 8?
3. **How much does the bisection rule matter?** The two implementations of the check bundle differ in variables, bisection rule and details of interval evaluation, and for N = 7 they split into "finished" and "did not finish". Which difference mattered was not isolated. In the gap implementation, the certification of the roots of 4 classes did not finish even as the undecided boxes grew to 2.42 million. Which rule would avoid this?
4. **Where does the ill-conditioning of the naive chart come from?** Around the regular heptagon solution, the condition number of the chart fixing one satellite was about 2,360, and about 785 for the mirror chart. The audit computed the eigenvalues of the Jacobian (derivative of the equations with respect to the angles) at the regular N-gon for N = 3–12 (floating point, not a proof).
   - Between N = 6 and 7, a pair of positive eigenvalues crosses 0 and becomes negative. For the computed N = 7–12, all nonzero eigenvalues are negative. What can be said for all N ≥ 7 is the linear-stability result in the literature below, not this computation.
   - Just after the crossing, at N = 7, the pair stays close to 0 at −0.014. As a result, the condition number of the chart fixing one satellite jumps from 72 at N = 6 to about 2,360 at N = 7, and falls to 147, 104 and 94 at N = 8, 9 and 10.
   - The regular N-gon in the limit of a heavy primary is concluded to be linearly stable exactly when N ≥ 7 (Moeckel 1994, as cited by Xu 2013). The place where the naive version stumbled at the entrance appears to be right next to this stability threshold.
   - Whether the common sign of the eigenvalues corresponds to linear stability, and where the crossing pair passes 0 under a continuous deformation of N, are left open. We keep it as a question, as an example where the way the tool stumbled revealed structure in the model.
5. **Is the gap lower bound 2π/(3N) known, and can it be strengthened?** This continues the question of Experiment 1-1, §8. The smallest gap among the 5 classes for N = 7 is about 26.28°; the bound is 17.14°.
6. **Why does N = 7 alone have more classes?** In the numerical reports (and the audit's own numerical search), the number of classes is 3 for N = 6, 5 for N = 7 and 3 for N = 8.
   - N = 7 sits right next to the stability threshold of question 4 (where a pair of eigenvalues of the regular N-gon crosses 0).
   - Are T3 (about 60.55°) and T4 (about 60.39°), whose largest gaps are almost equal, remnants of shapes that branched off the regular N-gon at the threshold?
   - Since N takes discrete values, this can only be checked by following a continuous deformation (for example, varying the exponent of the force). We leave it open as a conjecture of the audit, in the form of a question.

## 9 What this problem shows and what it does not

**What it shows.**

1. Holding the grid width, interval arithmetic, decision rules and cap equal, and changing only the search variables and starting domain to follow the reflection symmetry, the naive version did not finish at the cap of 524,288 decisions while the GeoEnclosure version finished in 6,765. Across N = 4, 6, 7 the difference kept growing. This difference mixes the lowering of the dimension with the change in the fraction satisfying the ordering, and the two were not measured separately (Abstract).
2. The GeoEnclosure version's answer (5 classes, 0 undecided in the ledger) agreed with the answer of the check bundle's angle implementation, which relies on no external theorem.
3. Inside the check bundle as well, implementations that finish and implementations that do not were separated by differences in variables, bisection rule and details of interval evaluation.

**What it does not show.**

1. **It is not a proof that N = 7 has 5 classes.** The evidence grade is DIAGNOSTIC_ONLY.
2. **The ratio 77 is a lower bound on the difference from "this naive version".** The naive version did not finish, so the ratio at completion is not known. The only thing compared was a naive version built with the same grid, the same interval arithmetic and the same decision rules; no comparison was made with existing interval tools for finding all solutions.
3. **The GeoEnclosure version of the primary bundle relies on external theorems that are preprints (Huangfu & Meng, Thm. 1.1 and Prop. 4.4).** The check bundle does not rely on them, but relies on its own lemma (§2.1).
4. Finite satellite masses, stability and N = 8 are not treated.

## 10 Record of deviations, failures and limits

- **The first stop at the primary bundle's entrance.**
  - The entrance conditions included "Krawczyk contraction holds on a box of radius 2⁻¹⁶ turn around the regular heptagon". On the GeoEnclosure chart the evaluated bound was 0.687 and it passed. On the naive chart the evaluated bound was 2.333; it could not be shown to be below 1, and it failed.
  - The audit computed this independently and got the same values. It is not a code error. The naive chart has a large condition number, and the contraction bound at the same radius was also large.
  - By the author's decision, only the fixed radius imposed at the entrance for the regular heptagon was changed, for both versions, to 2⁻¹⁸ turn. With a quarter of the radius, both bounds fell below 1 (0.583 and 0.172). The entrance was then measured once more.
  - The order of radii tried for the production root certificates (from 2⁻¹⁶), the candidates, the decision rules, the cap and the stopping rules were not changed. The change was made before the global search, and the same value was applied to both versions.
  - The original records and bundle of the stopped version are kept in the reproduction package.
- **A missed expectation in the primary bundle's artificial model.** For the linear 7-satellite model the naive version was expected to finish in 8,192 decisions, but it hit the cap. This is neither a wrong number nor a false exclusion. It is kept as a FAIL record and was not re-run.
- **The gap implementation of the check bundle hit its cap.** §5. Production runs once by rule, so it was not re-run.
- **The check bundle's class identification failed.**
  - In the input file (PLAN_INPUTS.json) the identification setting was a descriptive string; the program tried to read it as a dictionary and stopped.
  - The artificial trials and the entrance called the identification function directly and did not go through this path.
  - The maker added a version with only that setting changed into a dictionary (PLAN_INPUTS_v2.json), and identification alone was run once. The numerical tolerance was not in the preregistered string. The function's default, 10⁻⁶ rad (the same value as Experiment 1-1), with which the artificial trials and the entrance had also passed, was used.
  - The computations of the two implementations were not re-run.
- **The audit's re-reading could not confirm everything at once.**
  - With the first setting of the audit's script (own bisection up to 12 levels), 224 of the angle implementation's excluded leaves could not be confirmed.
  - When the audit, with the same decision conditions, deepened the bisection limit to 16 and then 20 levels, all 224 were judged excluded. The decision criteria were not relaxed.
  - Newton's method started from 21 points in each box found no root inside the box either. This, however, is a supplementary numerical observation, not a proof that there is no root.
  - Most of them lay near the root of T4, where the force is small.
- **An external review pointed out a hole in the audit's re-reading.**
  - The check bundle records a child box after shrinking it. The audit's re-reading checked only the recorded leaves. That no zero lies in the parts cut away by the shrinking cannot be seen from the shape of the recorded tree.
  - The primary bundle splits boxes into halves before shrinking them, so it does not have this hole.
  - The audit wrote a script that checks the cut-away parts directly. It was tried on the ledgers of the published Experiment 1-1, and it was confirmed to reject a deliberately altered copy. It was then run on both implementations for N = 7 (§7). The parts not confirmed were 0.
  - Pass or fail was decided by two conditions fixed before the run (0 problems, and successful re-certification of every certified leaf).
- **Where the ledgers are kept.** The check bundle's ledgers total about 10 GB and cannot go into the repository. They are therefore kept on the research PC, with SHA-256, size and line counts registered. The audit's re-reading was run on the research PC.
- **What the audit did not check.**
  - The NO leaves of the primary bundle's naive version were not checked.
  - The runs on the research PC were not reproduced on the audit's machine.
- **Caps of the check bundle.** Before Version 1.1 the audit confirmed that the preregistered depth cap (256) equals the code's default and that the decision cap of 20,000,000 was passed in the run command (the bundles of Experiments 1-3 and 1-4 had a depth-cap mismatch).
- **Evidence grade.** All DIAGNOSTIC_ONLY.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`.

| Item | Branch / commit |
|---|---|
| Primary bundle (stopped v1 and v2) | `astra/coorbital-n7-20261211` @ `83221d4` |
| Primary bundle results | `dig/coorbital-n7-primary-result-20261211` @ `0deb914` |
| Check bundle (entrance, production, identification fix, outputs of the audit's re-reading and cut-away check) | `muse/coorbital-n7-check-20261211` @ `6c03c0c` |
| Rulings, audit records, the audit's checking code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/coorbital_n7_20261211/`; the cut-away checker `muse_cutaway_recheck.py` is in `docs/coorbital_n8_n9_20261212/chat_checks/` (SHA-256 `308b1900a493307667b0a5fe20798e151550acc740b4424640556be2a64e3b3f`; that the research PC ran this same version is registered in the check bundle's `runs/n7_chat_cutaway_script.sha256`) |

Both the primary and the check bundles run on Python 3.10 or later with mpmath and NumPy. The procedure for regenerating and matching the check bundle's ledgers is in the README of the reproduction package.

## Use of AI

The primary bundle (derivation and reproduction code) was made by ChatGPT (OpenAI) under the author's direction. The check bundle was made by Muse (Meta) without seeing the primary bundle. Runs on the research PC and registration were handled by a separate ChatGPT conversation. The audit and the draft of this note were handled by Claude (Anthropic). The external review of this note was done by a new ChatGPT conversation. Since it is an AI of the same company as the primary maker, it was given only the draft, without earlier conversations or records. The pre-publication review was also done by ChatGPT (OpenAI), which checked the draft against the audit's original outputs and the check bundle's code. The choice of problem and scope, the adoption decisions and responsibility for the content rest with the author. The revisions of Version 1.1 were made by Claude (Anthropic), based on Gemini's (Google) review of Version 1.0 and on ChatGPT's review of Experiments 1-3 and 1-4 (the wording of the ordering effect). The pre-publication reviews of Version 1.1 were done by ChatGPT and Gemini (planned).

## Version history

- **Version 1.0 (2026-12-12).** First publication. doi:10.5281/zenodo.25110440.
- **Version 1.1 (2026-12-1x).** The production searches, bundles, results and reproduction package are unchanged. Only the text changed:
  1. Reading the ratio: it was stated that the ratio 77 mixes the lowering of the dimension with the change in the fraction satisfying the ordering, not separated (Abstract, §9).
  2. N ≥ 3 was added to the lemma, with a note on N = 2 (§2.1).
  3. What the "image" of a class label is was stated, and the direction was corrected ("contained in the image of the certificate box" → "an image of the box is contained in the certificate box") (§3).
  4. Why 5 classes have 6 labelled leaves, the breakdown of the GeoEnclosure version's decisions, and the naive version's leaf and decision breakdown were added (§4).
  5. The check bundle's starting domains and the definition of the Jacobian contribution were stated (§5).
  6. That the check bundle's caps match the preregistration was stated (§5, §10).
  7. Experiments 1-3, 1-4 and the review 1-5 were added to Related and References.

## References

- H. Salo, C. F. Yoder, The dynamics of coorbital satellite systems, *Astronomy and Astrophysics* 205 (1988) 309–327 (original not read; the number is taken from Cors, Llibre & Ollé and from Llibre's lecture slides below).
- J. M. Cors, J. Llibre, M. Ollé, Central configurations of the planar coorbital satellite problem, *Celestial Mechanics and Dynamical Astronomy* 89 (2004) 319–342 (Table 6 for N = 7 confirmed by the primary maker as the source of the candidates).
- J. Llibre, On the central configurations of the N-body problem, lecture slides, Fields Institute, https://www.fields.utoronto.ca/programs/scientific/12-13/Marsden/presentations/Llibre.pdf (confirmed by the audit as a secondary source citing the number for N = 7).
- R. Moeckel, Linear stability of relative equilibria with a dominant mass, *Journal of Dynamics and Differential Equations* 6 (1994) 37–51 (original not read; the conclusion is as cited by Xu 2013).
- X. Xu, Linear stability of the n-gon relative equilibria of the (1+n)-body problem, *Qualitative Theory of Dynamical Systems* 12 (2013) 255–271, doi:10.1007/s12346-012-0089-6, arXiv:1505.05246 (its §2.2 and its citation of Moeckel in the conclusion confirmed by the audit).
- A. Albouy, Y. Fu, Relative equilibria of four identical satellites, *Proceedings of the Royal Society A* 465 (2009) 2633–2645, doi:10.1098/rspa.2009.0115.
- X. Huangfu, Z. Meng, Reflection symmetry in the equal-mass 1+N coorbital problem for 5 ≤ N ≤ 8, arXiv:2610.31036v1 (2026) (Thm. 1.1, Prop. 4.4, §1.1).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1–5*, Zenodo, 2026. doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180.
- K. Furuta, *GeoEnclosure Experiment 1* (1-1 of this series), Zenodo, 2026. doi:10.5281/zenodo.25084628.
- K. Furuta, *GeoEnclosure Experiment 1-3*, *1-4*, Zenodo, 2026. doi:10.5281/zenodo.25113435, 25114965.
