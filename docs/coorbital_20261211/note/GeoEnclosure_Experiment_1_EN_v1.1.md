# GeoEnclosure Experiment 1: The Equilibria of Six Satellites Ran Out at Three (Conditionally)
## Equal-mass coorbital satellites: an answer check at N = 4, then an interval-arithmetic diagnosis at N = 6

2026-12-1x · DAYBREAK · Version 1.1 (the Japanese text is authoritative) · draft

Experiment 1-1 of this series (the coorbital satellite problem with GeoEnclosure). Changes from Version 1.0 (2026-12-11) are listed under "Version history" at the end.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note doi:10.5281/zenodo.24421364; Worked Examples 1–5 (doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180); Experiment 1-2 (doi:10.5281/zenodo.25110440), 1-3 (doi:10.5281/zenodo.25113435), 1-4 (doi:10.5281/zenodo.25114965); the review 1-5.

## Abstract

N small satellites of equal mass share one circular orbit around a heavy primary. In the limit where the satellite mass goes to 0, the arrangements that rotate rigidly (central configurations) are the collision-free solutions of the following equations in the satellite angles α₁, …, α_N:

Σ_{j≠i} f(α_j − α_i) = 0 (i = 1, …, N), f(θ) = sin θ · (1 − 1/(8|sin(θ/2)|³)).

Count solutions related by rotation, reflection or relabelling as one class. How many classes are there?

- **What is known.**
  - N = 4 was proved by Albouy & Fu (2009): exactly 3 classes.
  - N = 5 was classified by Huangfu & Meng (arXiv:2610.31036, October 2026, preprint): 3 classes. The same paper shows that the configurations are reflection-symmetric for N = 5–8, but states that it does not classify N = 6, 7, 8.
  - For N = 6, the numerical results of Cors, Llibre & Ollé (2004) list 3 classes. The numerical results of Salo & Yoder (1988) are reported in that paper and elsewhere as also giving 3. A numerical search cannot exclude others.
  - Within what we checked, we could not find a complete proof of the classification for N = 6.
- **What this note does.** With one model and one way of counting, we first recount the known case N = 4 (the answer check), then enclose the whole angle space for N = 6 with intervals and count. Two bundles were built by different makers.

| Bundle | Version | N = 4 | N = 6 | Dependence on external results |
|---|---|---|---|---|
| Primary | naive | 3 classes | 3 classes | the gap lower bound for N = 6 (Huangfu & Meng, Prop. 4.4) |
| Primary | GeoEnclosure | 3 classes | 3 classes | in addition, reflection symmetry (N = 4: Albouy & Fu; N = 6: Huangfu & Meng, Thm. 1.1) |
| Check | maker side and reader side | 3 classes | 3 classes | none (the gap lower bound is proved on paper by its maker) |

For N = 4, every implementation detected the 3 known classes. For N = 6, every implementation detected the same 3 classes (the regular hexagon, a class whose largest gap is about 92°, and one whose largest gap is about 199°), with 0 undecided boxes in the ledgers.

**This note poses a problem.** Whether the classes for N = 6 run out at these 3 is left open. The computation here is a conditional diagnosis that supports it. We do not claim a new theorem. The evidence grade is DIAGNOSTIC_ONLY (an interval-arithmetic diagnosis, not a proof claim). We leave the proof to others.

**The lower the dimension, the larger the gap.** The two versions of the primary bundle share the grid width, the interval arithmetic, the decision rules and the cap on decisions. Only the search variables and the starting domain change, following the reflection symmetry. The naive version measures the N − 1 dimensions left after fixing rotation; the GeoEnclosure version measures only configurations lying on a mirror axis (lower dimension).

| | Search dimension (naive → GeoEnclosure) | Decisions | Ratio | CPU time |
|---|---|---|---:|---|
| N = 4 | 3 → 1 and 2 | 2,396 → 253 | about 9.5 | 0.59 s → 0.08 s |
| N = 6 | 5 → 2 and 3 | 139,715 → 1,890 | about 74 | 65.5 s → 0.98 s |

Both versions finished, so the ratios are actual values, not lower bounds. Two effects enter the ratios together, however. Re-choosing coordinates to follow the reflection symmetry lowered the search dimension, and at the same time changed the fraction of the starting box that satisfies the ordering conditions. In both versions the starting box is a rectangular box, and boxes violating the ordering are discarded by decisions. The satisfying fraction is 1/3! = 1/6 (N = 4) and 1/5! = 1/120 (N = 6) for the naive version, and 1 and 1/2 (N = 4), 1/2 and 1/6 (N = 6) for charts V and E of the GeoEnclosure version. The two effects were not measured separately.

**A by-product.** To avoid relying on Prop. 4.4, the maker of the check bundle proved on paper, without assuming reflection symmetry or any classification, that every gap is at least 2π/(3N) (20° for N = 6). For N = 6 this is far above the bound 1/40 rad (about 1.4°) of Huangfu & Meng's Prop. 4.4. What was unexpected is that, within the literature we checked, we could not find this general bound stated. We do not claim priority (§8). One step of the derivation was corrected after the audit, and the proof was shortened following the review (§2.3).

**Failures are included.** In its first production run, the maker side of the check bundle wrongly discarded the box containing the regular hexagon and counted 2 classes for N = 6. It disagreed with the reader side's 3 classes, which exposed a program error (§10).

## 1 The problem and where this note stands

**Model.** The primary has mass 1, each satellite mass ε, and we take ε → 0. The satellites lie on a circle of radius 1 and the whole rotates at a constant angular speed. The condition for a central configuration is the angle equation of the abstract (Cors, Llibre & Ollé 2004). f is odd and 2π-periodic. The N equations sum identically to 0, so it suffices to solve any N − 1 of them.

**Classes.** Solutions related by rotation, reflection or relabelling form one class. Only collision-free solutions (no two satellites coincide) are counted. Continuation to finite masses and stability are not treated.

**Where this note stands.** This is the first of the GeoEnclosure Experiments, the series that follows Worked Examples 1–5. The Experiments take problems for which, within what we checked, we could not confirm a complete answer (a proof); they are experimental mathematics in the plain sense. Worked Examples 1–5 used problems with known answers and showed the difference between two ways of measuring. The Experiments bring the same tool to places where the answer is not known, and open what comes out as questions. Failures are included.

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
- **The reader side of the check bundle:** it covers the whole domain again with different variables (angles) and a different bisection. It is a separate cover.
- **The audit:** the ledgers and candidate roots are inspected with code written by the auditor.

## 2 The paper part

### 2.1 Lower bounds that remove near-collisions

To cover the angle space with boxes, the places where a gap approaches 0 (near-collisions) must be removed first. f behaves like −1/θ² near 0, so box evaluation blows up there.

| Bundle | N | Bound used | Source |
|---|---|---|---|
| Primary | 4 | gap > 1/256 turn | the maker's own proof: the satellite at the smallest gap needs a strong pull from behind, followed step by step |
| Primary | 6 | gap > 1/256 turn | Huangfu & Meng, Prop. 4.4 (gap > 1/40 rad, larger than 1/256 turn ≈ 0.0245 rad) |
| Check | 4, 6 | gap ≥ 2π/(3N) | the maker's own proof (§2.3) |

### 2.2 Reflection symmetry (GeoEnclosure version only)

Every central configuration has been shown to have a mirror axis.
- N = 4: the main contribution of Albouy & Fu is the proof of this symmetry. Together with the fact that there are 3 symmetric configurations (Cors, Llibre & Ollé), it gives 3 classes.
- N = 6: Huangfu & Meng, Thm. 1.1.

The axis either passes through two opposite satellites (type V) or through the midpoints of two opposite gaps (type E). Mirror-paired satellites feel opposite forces, and a satellite on the axis feels zero force. So restricting to configurations on an axis reduces not only the variables but also the equations to solve.

- N = 4: V has 1 variable (0, a, 1/2, 1 − a); E has 2 (−b, −a, a, b). Angles are measured in turns (1 turn = 1).
- N = 6: V has 2 variables (0, a, b, 1/2, 1 − b, 1 − a); E has 3 (−c, −b, −a, a, b, c).

The naive version does not use this theorem and measures the N − 1 dimensions left after fixing one satellite at 0.

### 2.3 The check bundle's bound: every gap is at least 2π/(3N)

The maker of the check bundle proved the following lemma on paper, using neither reflection symmetry nor any classification.

**Lemma.** Let N ≥ 3. In a collision-free central configuration, every gap g satisfies g ≥ 2π/(3N).

**Proof.** Let θ be the smallest gap and place the two satellites across it at 0 and θ. The other satellites lie in (θ, 2π); the first is at least 2θ, the last at most 2π − θ. Let β_j be the angles of the other satellites measured from the second one. Then β_j ∈ [θ, 2π − 2θ], and neighbouring β_j differ by at least θ. Subtracting the second satellite's equation from the first, the term between them becomes f(θ) − f(−θ) = 2f(θ), and

2f(θ) + Σ_j [f(β_j + θ) − f(β_j)] = 2f(θ) + ∫_U f′ = 0, U = ∪_j [β_j, β_j + θ].

The intervals of U do not overlap in their interiors, |U| = (N − 2)θ, and U ⊂ [θ, 2π − θ].

f′ decreases on (0, π) and satisfies f′(2π − x) = f′(x). With s = sin(x/2), f′(x) = 1 − 2s² + (2 − s²)/(8s³), whose derivative in s is (−32s⁵ + s² − 6)/(8s⁴) < 0.

Let t = Nθ/2 (t ≤ π because Nθ ≤ 2π). On the set of the same length at both ends, B = [θ, t] ∪ [2π − t, 2π − θ], f′ is no smaller than outside it. The parts of U and B outside each other have equal length, so

∫_U f′ ≤ ∫_B f′ = 2[f(t) − f(θ)].

Combined with the equation above, 0 ≤ 2f(t), that is, f(t) ≥ 0. For 0 < t ≤ π, f(t) < 0 exactly when t < π/3, so t ≥ π/3, that is, θ ≥ 2π/(3N). ∎

(For N = 2 the equation is f(θ) = 0, whose collision-free solutions are θ = π/3, π, 5π/3; up to identification 2 classes, and the smallest gap π/3 equals 2π/(3·2) exactly. The lemma is used only for N ≥ 3.)

**History of the derivation.**
- The first version by the maker bounded ∫_U f′ from above by an integral of (f′)₊ and wrote that integral as f(θ + a) − f(θ). This holds only while θ + a does not pass the zero of f′, θ_a ≈ 1.891 rad (108.35°).
- After the audit pointed this out, the maker corrected it to a case split using f(min(·, θ_a)) (DERIVATION.md in the reproduction package).
- The external review showed that comparing f′ itself, not (f′)₊, with the end set needs neither the case split nor θ_a. The text uses that short form.
- The conclusion and the computation are the same in every version. The first version also had the value of θ_a wrong, as 1.855 (§10). The versions before correction are kept in the reproduction package.

The bound is 30° for N = 4 and 20° for N = 6. It lies below the smallest gap of the 3 classes for N = 4 (about 37.36°) and the smallest gap among the 3 classes found here for N = 6 (about 28.54°), so there is no contradiction.

### 2.4 Existence and uniqueness of roots

Both bundles used the interval Krawczyk method on small boxes around the solutions and confirmed, with each implementation's interval evaluation, that the boxes pass the existence-and-uniqueness condition (root certificates). The three classes were told apart by the intervals of the largest gap being pairwise disjoint. The largest gap is invariant under rotation, reflection and relabelling.

## 3 The two versions of the primary bundle

| | Naive | GeoEnclosure |
|---|---|---|
| What is measured | the N − 1 angles left after fixing one satellite at 0 (the equations as written) | configurations on a mirror axis (types V and E) |
| Starting box | [0, 1]^(N−1) (turns) | [0, 1/2]^d (V, E) |
| Shared | integer grid of 2⁻⁴⁸ turn, outward interval arithmetic, bisection of the longest edge (earlier coordinate on ties, lower half first, depth first), Krawczyk exclusion and contraction for widths ≤ 1/32 turn (at most twice), collision bound 1/256 turn, root boxes and class identification | same |
| Caps | 524,288 decisions, depth 105 | same |

**How decisions are counted.** The number of decisions is the number of nodes of the bisection tree plus the number of root-certificate trials. There are 5 trials for N = 4 and 10 for N = 6. The naive version starts from 1 box, the GeoEnclosure version from 2 (V and E). With L leaves and r starting boxes, the number of nodes is 2L − r.

| | Leaves L (NO, OUT, class labels) | Nodes 2L − r | Trials | Decisions |
|---|---:|---:|---:|---:|
| N = 4 naive | 1,196 (1,142, 26, 28) | 2,391 | 5 | 2,396 |
| N = 4 GeoEnclosure | 125 (112, 3, 10) | 248 | 5 | 253 |
| N = 6 naive | 69,853 (69,387, 440, 26) | 139,705 | 10 | 139,715 |
| N = 6 GeoEnclosure | 941 (916, 17, 8) | 1,880 | 10 | 1,890 |

The number of class-labelled leaves does not equal the number of classes: every leaf whose image fits in a certificate box gets that class's label. Classes are counted by distinct root certificates, not by leaves (the primary bundle's derivation). The labels split as R 2, B 16, C 8 for the N = 6 naive version and R 3, B 2, C 3 for the GeoEnclosure version.

**Leaf labels.** Each leaf gets one of four labels.
- OUT: some gap is below 1/256 turn on the whole box.
- NO: interval evaluation of the forces or Krawczyk shows there is no solution.
- A class label such as R, B, C: an image of the box is contained in the root-certificate box of that class. An image is the box mapped into the naive coordinates (the N − 1 angles with one satellite fixed at 0) by one of the 2N maps given by the N choices of the satellite at the origin and the 2 orientations. If one image fits, any zero left in the box belongs to that class.
- undecided.

The reader re-reads the same tree with its own arithmetic. It does not narrow with the maker's intervals and may bisect each leaf by up to 12 more levels.

## 4 Results of the primary bundle

Each stage was run once on the research PC, in the fixed order.

**N = 4 (answer check).**

| Stage | Result | Decisions | CPU |
|---|---|---:|---:|
| naive | covered | 2,396 | 0.592 s |
| naive re-read | verified | 2,396 | 0.320 s |
| GeoEnclosure | covered | 253 | 0.080 s |
| GeoEnclosure re-read | verified | 253 | 0.058 s |

Largest-gap intervals of the 3 classes: square [89.648°, 90.703°]; (60°, 120°, 120°, 60°) [117.188°, 122.813°]; the remaining class [239.297°, 240.000°]. They agree with the 3 classes of Albouy & Fu.

**N = 6.**

| Stage | Result | Decisions | CPU |
|---|---|---:|---:|
| naive | covered | 139,715 | 65.50 s |
| naive re-read | verified | 139,715 | 31.26 s |
| GeoEnclosure | covered | 1,890 | 0.983 s |
| GeoEnclosure re-read | verified | 1,890 | 0.640 s |

| Class | Gaps (degrees, numerical) | Largest-gap interval |
|---|---|---|
| R (regular hexagon) | 60 × 6 | [59.9945°, 60.0110°] |
| B | 47.52, 40.52, 40.52, 47.52, 91.96, 91.96 | [91.8682°, 92.1319°] |
| C | 30.01, 28.54, 30.01, 36.31, 198.82, 36.31 | [198.6429°, 198.9945°] |

B lies on an axis through satellites (type V), C on an axis through gaps (type E). R lies on both.

## 5 The check bundle

The maker of the check bundle built it to a different design without seeing the primary bundle or its results.

- **Variables.** The gaps g₁, …, g_{N−1}, not the angle grid of the primary bundle.
- **Assumptions.** It relies neither on the reflection-symmetry theorem nor on Prop. 4.4. Near-collisions are removed with the lemma of §2.3, and the whole N − 1 dimensional space left after fixing rotation is covered.
- **Two strands.** A maker side (gaps as variables, covered with interval Krawczyk) and a reader side (angles as variables, a different bisection rule).
- **Starting domain.** The maker side uses the box [2π/(3N), 2π − (N − 1)·2π/(3N)]^(N−1) (rad) of the gaps g₁, …, g_{N−1}. The reader side uses α_k ∈ [(k − 1)·2π/(3N), 2π − (N − k + 1)·2π/(3N)] (k = 2, …, N, α₁ = 0).
- **Bisection rule.** The maker side bisects the longest edge. The reader side bisects the coordinate k that maximises the column sum Σ_i w(J_ik) of the widths of the interval Jacobian times the width of that coordinate (the Jacobian contribution). Both process boxes one layer at a time (breadth first).
- **Interval arithmetic.** float64 intervals whose ends are widened outward by one floating-point step and then by a fixed width. This is not rigorous outward rounding. The added width is 10⁻¹³ per operation and 10⁻¹² for values of f and f′ on the maker side, and 10⁻¹¹ for both on the reader side.
- **Caps.** 2,000,000 decisions, depth 256.

| | Maker side (corrected) | Reader side | Comparison |
|---|---|---|---|
| N = 4 | 3 classes, 2,049 decisions, 0 undecided | 3 classes, 1,059 decisions, 0 undecided | agree |
| N = 6 | 3 classes, 258,505 decisions, 0 undecided | 3 classes, 85,137 decisions, 0 undecided | agree |

**The check bundle reached 3 classes for N = 6 without relying on either of the two external results that the primary bundle assumes.** Two lines of argument with different assumptions gave the same number.

## 6 Entrance checks and trial runs on artificial inputs

- Before production, artificial inputs and a one-time entrance check were run. The full-domain computation was not run before production. The primary bundle ran these on its maker's machine. The check bundle, as its plan (RUN_PC.md) specified, ran the artificial trials, the entrance and production on the research PC (the entrance failed once, was corrected, and was re-run exactly once; §10). Its maker states that it also ran the artificial trials on its own side, but no record of that is in the reproduction package.
- **Artificial inputs (primary).** A 6-satellite family with the force replaced by "next gap − previous gap" (the only solutions: all gaps equal, 1 class). The naive version covered it in 3,098 decisions, the GeoEnclosure version in 197. For the N = 4 bundle the family had only the square as solution: 228 and 59 decisions. Records deliberately altered in count or class, or missing a leaf, were all rejected by the checks.
- **Entrance (primary).** The root certificates of the 3 candidates and the agreement of the force intervals at fixed points in V and E were checked. Passed in 1.427 s (N = 6) and 1.705 s (N = 4).
- **Artificial inputs (check).** The same f with N = 3 (3 classes): 211 decisions, 0 undecided. Deliberately broken records (count, swapped classes, missing leaf, wrongful exclusion of a leaf containing a root) were all rejected by the checks.

## 7 Audit and independent checks

| Check | What | Result |
|---|---|---|
| Audit re-reading of the primary ledgers | Without the maker's code, the tree was rebuilt with the preregistered bisection rule. In the primary bundle each child is exactly half of its parent and the leaves tile the starting box. OUT leaves were checked exactly with integers; NO leaves with the auditor's own interval evaluation (natural form, Krawczyk, own bisection). Each representative of the roots found by the auditor was placed in the tree under every relabelling and reflection | N = 6: NO leaves 69,387 / 69,387 (naive), 916 / 916 (GeoEnclosure) confirmed. N = 4: 1,142 / 1,142 and 112 / 112. Every representative of the auditor's roots landed in a leaf labelled with the same class; 0 landed in NO or OUT |
| Audit re-reading of the check ledgers | The tree was rebuilt and each child confirmed to lie inside the half of its parent split at a midpoint. In the check bundle, constraint tightening and Krawczyk contraction can make a child smaller than its half; the removed part is in no leaf. NO leaves of the maker side were confirmed with the auditor's own evaluation. In all four ledgers, each root representative was placed in the tree | N = 6: 129,240 / 129,240; N = 4: 981 / 981 (one leaf lies 1.2×10⁻⁹ from a root and was confirmed with 40-digit interval arithmetic). Every root representative landed in a certified leaf; 0 fell in a removed part |
| Derivations | The primary maker's collision bound for N = 4 and the check maker's 2π/(3N) lemma were followed on paper and checked numerically by the auditor | The primary one is correct. The check one is correct after the correction of one step (§2.3) |
| Audit recount | Classes for N = 4 and N = 6 counted by trying many floating-point starting values | 3 classes for N = 4 and 3 for N = 6 (not a proof) |
| Parts cut away in the check bundle (added after Version 1.0 was published) | The check bundle records a child box after shrinking it, so the part of the parent's half box outside the recorded child is in no leaf. The audit split this part into slabs and excluded them with its own interval evaluation. Slabs that could not be excluded because a root lies on a cut or a corner were closed by showing that the box formed with the remaining box has exactly one zero, which is the remaining zero | N = 6 maker side: 48,831 slabs; reader side: 25,086. N = 4 maker side: 774; reader side: 632. 0 slabs not confirmed. Certified leaves re-certified 13 / 13, 16 / 16, 44 / 44, 44 / 44. The root boxes equal the declared starting domains. A deliberately altered copy was reported as not confirmed |

The audit's checks also use floating point with margins and are not proofs. The NO leaves of the check bundle's reader side were not separately checked by the audit (§10). The parts removed by contraction were not checked at the time of Version 1.0; they were audited after publication (§10).

## 8 Problems posed (open questions)

This note does not answer the following. They came up while working on this problem and are left open for readers, human or AI.

1. **Do the classes for N = 6 run out at 3?** The computation here gave 3 classes along two lines of argument. One assumes two external results (reflection symmetry and a gap lower bound); the other relies on neither. Both are interval-arithmetic diagnoses, not proofs with rigorous outward rounding. We leave the proof to others. One route would be to re-read the same covers with rigorous rounding and to confirm that the parts removed by constraint tightening and contraction also contain no solutions (as an interval diagnosis with floating-point margins, the removed parts were checked by the audit after publication; §7).
2. **Is the gap lower bound 2π/(3N) known?** The lemma (§2.3) is a short paper proof that uses neither reflection symmetry nor any classification. Within the literature we checked (Huangfu & Meng, Albouy & Fu, Cors, Llibre & Ollé, Deng, Hampton & Wang and others), we did not find this general form.
   - We could not check the text of Casasayas, Llibre & Nunes (1994) or Hall's unpublished work. We do not claim priority.
   - For N = 5, a literature check reported that putting the certified intervals of Huangfu & Meng's classification into their equation (10.5) gives a smallest gap > 0.53 rad (about 30.4°) for all solutions (not checked by the audit). If so, this is stronger than 2π/(3N) = 24°.
   - Can 2π/(3N) be improved? For reference, the smallest gap of the 3 classes for N = 4 is about 37.36°, and the smallest among the 3 classes found here for N = 6 is about 28.54° (numerical).
3. **What about N = 7, 8?** The numerical results of Cors, Llibre & Ollé give 5 classes for N = 7 and 3 for N = 8. The same two lines of argument rise to dimensions 6 and 7. How far do the naive version's decisions grow, and how far does the gap to the symmetry-reduced version widen?
4. **A question about how to check.** The maker-side error of the check bundle (§10) surfaced because the maker side and the reader side used different variables and different bisections. With only one of them, the wrong answer of 2 classes would have come out with "0 undecided". For a problem whose answer is unknown, how many independent implementations are enough?

## 9 What this note shows and does not show

**It shows:**

1. With one model and one way of counting, each of the two bundles reproduced the known answer (3 classes) for N = 4. For N = 6, two lines of argument with different assumptions both gave 3 classes with 0 undecided.
2. With the grid width, interval arithmetic, decision rules and caps held equal, and the search variables and starting domain changed to follow the reflection symmetry, the number of decisions differed by about 9.5 times for N = 4 and about 74 times for N = 6. This difference mixes the lowering of the dimension with the change in the fraction satisfying the ordering, and the two were not measured separately (Abstract).
3. Comparing two independently built implementations exposed an error in one of them (discarding a box that contains a solution).

**It does not show:**

1. **It is not a proof that N = 6 has 3 classes.** The evidence grade is DIAGNOSTIC_ONLY.
2. **The ratios are relative to this naive version.** The naive version differs only in not using reflection symmetry; grid, decision rules and caps are the same in both.
3. **The GeoEnclosure version of the primary bundle relies on external preprint results (Huangfu & Meng, Thm. 1.1 and Prop. 4.4).** The check bundle does not rely on them, but relies on its own lemma (§2.3).
4. Finite satellite masses, stability, and N = 5, 7, 8 are not treated.

## 10 Record of deviations, failures and limits

- **Launch stop in the primary bundle.** The name of the research PC's launch script collided with a Python standard module name, and it stopped before the bundle ran. It was renamed and re-run. The stop record is kept. For the N = 4 run, the name was checked beforehand.
- **Python version.** The preregistration machine had 3.12.16, the research PC 3.13.14 (the instructions require 3.10 or later). The artificial records matched byte for byte.
- **Change of the check bundle's maker.** Because the originally planned maker hit a usage limit, an AI from another company took over. This maker does not work with GitHub directly, so the research PC operator registered its files stage by stage. The artificial trials and the entrance were run once each on the research PC, as its plan specified.
- **First entrance failure of the check bundle.** The entrance conditions included an interval [1.854, 1.856] for the zero θ_a of f′. The correct value is 1.891, so the entrance failed (all checks on the 6 candidate points passed). The maker corrected the interval to [1.88, 1.90], and with the author's approval only the entrance was re-run once; it passed. The maker side and reader side themselves find θ_a by interval bisection and used the correct value.
- **Maker-side error in the check bundle (the discarded hexagon).** In the first production run, the maker side counted 2 classes for N = 6 and labelled the box containing the regular hexagon (depth 7) "no solution".
  - Cause: in moving the Krawczyk centre into the admissible region, whenever any box in a batch needed the move, the centres of the other boxes became a corner of the box. The corner is a non-physical point where satellites overlap, and the evaluation from there broke down.
  - How it was found: the auditor evaluated the same box with its own formulas, confirmed there was no ground for discarding it, and located the cause by retyping the formulas.
  - The maker applied the move only to boxes that need it and sent boxes whose centre is not admissible to bisection. A regression test was added.
  - Only the maker side was re-run with the corrected version; it gave 3 classes (decisions rose from 75,883 to 258,505). The reader side was not re-run.
  - The wrong results and the code before correction are kept in the reproduction package.
- **Correction of the check bundle's derivation.** §2.3. The wrong value of θ_a was also corrected.
- **What the audit did not check.**
  - The parts removed by Krawczyk contraction and constraint tightening were not checked at the time of Version 1.0 (the audit checked only that the known roots do not fall in them). Following the external review at the time of Experiment 1-2, the audit checked them directly after publication; in all four ledgers 0 slabs were left unconfirmed (§7; record `docs/coorbital_20261211/note/RECORD_EXPERIMENT_1_POST_PUBLICATION_CUTAWAY_CHECK_20261212.md`, commit `80451b1`).
  - The NO leaves of the check bundle's reader side were not checked.
  - The research PC runs were not reproduced on the auditor's machine.
- **Depth cap of the check bundle.** Before Version 1.1 the audit confirmed that the preregistered caps (PLAN, PLAN_INPUTS: 2,000,000 decisions, depth 256) equal the code's defaults (the bundles of Experiments 1-3 and 1-4 had a mismatch).
- **Evidence grade.** All DIAGNOSTIC_ONLY.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`.

| Item | Branch / commit |
|---|---|
| Primary bundle, N = 6 | `astra/coorbital-n6-20261211` @ `8ceff02` |
| Primary results, N = 6 | `dig/coorbital-n6-primary-result-20261211` @ `5450112` |
| Primary bundle, N = 4 | `astra/coorbital-n4-20261211` @ `08058d9` |
| Primary results, N = 4 | `dig/coorbital-n4-primary-result-20261211` @ `878c565` |
| Check bundle (version before correction, first entrance, v3 and its results, v5 and its results) | `muse/coorbital-check-20261211` @ `90138ad` |
| Rulings, audit records, literature checks, the auditor's check code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/coorbital_20261211/` |
| Post-publication audit of the cut-away parts | same repository, `docs/coorbital_20261211/note/RECORD_EXPERIMENT_1_POST_PUBLICATION_CUTAWAY_CHECK_20261212.md` (commit `80451b1`). The script `muse_cutaway_recheck.py` is in `docs/coorbital_n8_n9_20261212/chat_checks/` (SHA-256 `308b1900a493307667b0a5fe20798e151550acc740b4424640556be2a64e3b3f`) and is also in the reproduction packages of Experiments 1-3 and 1-4 |

Both bundles run with Python 3.10 or later, mpmath and NumPy.

## Use of AI

The primary bundle (derivation and reproduction code) was built by ChatGPT (OpenAI) under the author's direction. The check bundle was built by Muse (Meta) without seeing the primary bundle. Runs on the research PC and registration were handled by a separate ChatGPT conversation. The audit and the draft of this note were done by Claude (Anthropic). The external review of this note was done by a new ChatGPT conversation; because it is an AI from the same company as the primary maker, it was given only the draft, with no earlier conversations or records. The choice of problem and scope, the adoption decisions, and responsibility for the content are the author's. The revisions of Version 1.1 were made by Claude (Anthropic), based on Gemini's (Google) review of Experiment 1-2, which has the same design (omissions it pointed out), and on the post-publication audit. The pre-publication reviews of Version 1.1 were done by ChatGPT and Gemini (planned).

## Version history

- **Version 1.0 (2026-12-11).** First publication. doi:10.5281/zenodo.25084628.
- **Version 1.1 (2026-12-1x).** The production searches, bundles, results and reproduction package are unchanged. The text changed, and the results of an audit newly run after publication (checking the cut-away parts) were added:
  1. Reading the ratio: "the difference comes from lowering the dimension" was corrected to say that the lowering of the dimension and the change in the fraction satisfying the ordering are mixed and not separated (Abstract, §9).
  2. N ≥ 3 was added to the lemma, with a note on N = 2 (§2.3).
  3. What the "image" of a class label is was stated, and the direction was corrected ("the box is contained in an image of the certificate box" → "an image of the box is contained in the certificate box"). The leaf breakdown and why the number of labelled leaves differs from the number of classes were added (§3).
  4. The check bundle's starting domains, bisection rules (the definition of the Jacobian contribution) and the added interval widths were stated (§5).
  5. The results of the post-publication audit of the cut-away parts were added (§7, §10, §11).
  6. That the check bundle's depth cap matches the preregistration was stated (§10).
  7. Experiments 1-2 to 1-4 and the review 1-5 were added to Related and References.

## References

- H. Salo, C. F. Yoder, The dynamics of coorbital satellite systems, *Astronomy and Astrophysics* 205 (1988) 309–327 (original not read; the counts are as reported by Cors, Llibre & Ollé and in Llibre's lecture slides).
- J. M. Cors, J. Llibre, M. Ollé, Central configurations of the planar coorbital satellite problem, *Celestial Mechanics and Dynamical Astronomy* 89 (2004) 319–342 (author's copy read by both bundle makers; §3, Tables 3–7).
- A. Albouy, Y. Fu, Relative equilibria of four identical satellites, *Proceedings of the Royal Society A* 465 (2009) 2633–2645, doi:10.1098/rspa.2009.0115, arXiv:0902.3215 (main theorem checked by the auditor on ar5iv).
- X. Huangfu, Z. Meng, Reflection symmetry in the equal-mass 1+N coorbital problem for 5 ≤ N ≤ 8, arXiv:2610.31036v1 (2026) (Thm. 1.1, Prop. 4.4 and §1.1 checked by the makers and the auditor).
- Y. Deng, M. Hampton, Z. Wang, Symmetry and asymmetry in the 1+N coorbital problem, arXiv:2203.00163 (checked by the auditor on ar5iv).
- J. Casasayas, J. Llibre, A. Nunes, Central configurations of the planar 1+N body problem, *Celestial Mechanics and Dynamical Astronomy* 60 (1994) 273–288, doi:10.1007/BF00693325 (bibliographic data checked by the auditor on the publisher's page; text not read).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Examples 1–5*, Zenodo, 2026. doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180.
- K. Furuta, *GeoEnclosure Experiment 1-2*, *1-3*, *1-4*, Zenodo, 2026. doi:10.5281/zenodo.25110440, 25113435, 25114965.
