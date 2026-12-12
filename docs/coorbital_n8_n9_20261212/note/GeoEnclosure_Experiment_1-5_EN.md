# GeoEnclosure Experiment 1-5: A Review of the Coorbital Satellite Problem with GeoEnclosure
## Two versions differing only in the setup, a check bundle by a different maker, and an audit, for N = 4, 6, 7, 8, 9

2026-12-12 · DAYBREAK · Version 1.0 (the Japanese text is authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note doi:10.5281/zenodo.24421364; Worked Examples 1–5 (doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180); Experiment 1-1 (published as Experiment 1, doi:10.5281/zenodo.25084628); 1-2 (doi:10.5281/zenodo.25110440); 1-3 (doi:10.5281/zenodo.25113435); 1-4 (doi:10.5281/zenodo.25114965).

## Abstract

**Where GeoEnclosure stands.** AI now gives answers to unknown problems that people cannot fully check. GeoEnclosure is not a new theory but a tool that combines existing theory: **decide what to measure (in geometry, angles); enclose the values (divide the whole domain into boxes and enclose it with interval arithmetic); read the signs (decide which boxes hold no solution and which hold one, and record every decision in a ledger).** Every part is existing, and every decision stays in the ledger, so an answer produced by AI takes a form that people or other programs can follow and check step by step. (No person looked at millions of decisions one by one; what this series actually did was to leave checkable records and audit them with other programs.) The core is the first step, the setup: tailoring existing theory to the problem.

**This note reviews the first series.** Using the count of central configurations of equal-mass 1+N coorbital satellites as the test bed, four short reports (1-1 to 1-4) for N = 4, 6, 7, 8, 9 repeated the same pattern:

1. With the same grid, interval arithmetic, decision rules and rules for the caps (the same number of decisions; depth cap 21 × dimension), run two versions (naive and GeoEnclosure) that differ **only in the setup (the search variables and range)**.
2. A different maker builds a check bundle that does not assume reflection symmetry, without seeing the primary bundle.
3. The audit re-reads the ledgers it covers with its own code, and records the parts it did not check.
4. Record where things stopped and what failed, as they are.

**What was found.**

1. **The setup changed the computational cost greatly.** With setups that lower the dimension (including the change in the fraction satisfying the ordering conditions), the difference in decisions grew to about 9.5 times for N = 4 and about 74 times for N = 6, and from N = 7 on the naive version no longer finished within the cap of 524,288. The GeoEnclosure version closed within 13,000 decisions up to N = 9.
2. **The place where the tool's reach and mathematical support part ways became visible.** The reflection-symmetry theorem supporting the setup goes up to N = 8. For N = 9 the diagnosis is restricted to reflection-symmetric solutions, and all solutions were checked separately by an unrestricted check.
3. **The checking mechanism worked.** Each stage of checking found a different kind of error: the two-track design with different variables found a maker's error (1-1); a pre-publication review by an independent AI conversation found a gap in the audit (1-2); the audit found a mismatch between preregistration and code (1-3); comparing result files with OS records found an abnormal end recorded as exit code 0 (1-4). Each became a standard afterwards.
4. **Where things stop was recorded too.** The naive version's cap; one check implementation's cap and memory wall.

No count of classes is claimed. The evidence grade is DIAGNOSTIC_ONLY (an interval-arithmetic diagnosis, not a proof claim). No comparison was made with existing interval global solvers.

## 1 Where GeoEnclosure stands, and the question of this series

- **A tool, not a theory.** Interval arithmetic, the Krawczyk method, symmetry theorems and external lower bounds are all existing. GeoEnclosure is a tool that combines existing mathematical techniques, and when needed it also derives a lemma suited to the problem (in this series, the maker of the check bundle derived the parity-free gap lower bound 2π/(3N); §2). What GeoEnclosure does is tailor these to the problem and record every decision over the whole domain in a ledger.
- **What GeoEnclosure emphasises is showing, first, a design that includes the process (design supervision).** Enclosing all solutions by interval arithmetic, bisection and the Krawczyk method uses the same parts as existing solvers such as kv and IBEX; GeoEnclosure is not a new algorithm. Existing solvers also let one specify the function, the search range and the computational conditions. What GeoEnclosure emphasises is **making the checking process part of the design**, and showing and fixing the whole before computing (we have not checked that research using existing solvers lacks such a process). The design contains both what to measure and how (the choice of function and domain based on the mathematical structure and its reasons; decision rules and caps) and how to check it (compare with a naive version, have a different maker check, audit the ledgers, keep failures and deviations, and have a person decide adoption). In architecture this is **design supervision** (sekkei kanri): the design is drawn first, and someone other than the builder checks that construction (the computation) followed it. In series 1 the makers' own re-readings correspond to the builder's self-inspection, and the different maker's check and the audit's re-reading of the ledgers correspond to supervision. kv or IBEX can be used for the "enclose" stage (construction) of this design. In series 1 the bundles (plan, derivation, inputs, code) were registered and fixed before production; changes to the design after seeing results were recorded as deviations.
- **Three verbs.** Decide what to measure (in geometry, angles; in this series, configurations on a mirror axis). Enclose the values. Read the signs. In mathematical terms, "read the signs" means deciding for each box one of: no solution (exclusion); exactly one solution (existence and uniqueness); any zero in the box belongs to an already certified class (attribution to a certified root; a class-labelled leaf need not contain a zero); undecided.
- **The core of the design is the function and its domain.** In mathematical terms, "decide what to measure" means choosing the function to read and its domain. The same satellite equilibria were read by the naive version as a function of 7 angles on [0, 1]⁷, and by the GeoEnclosure version as a function of configurations on a mirror axis on [0, 1/2]³ and [0, 1/2]⁴ (N = 8). The solutions are the same, yet the choice of function and domain split the cost into "unfinished at 524,288 decisions" and "finished at 12,750". Besides the function and domain, the design contains constraints (ordering, the collision bound), the equivalence (rotation, reflection, relabelling), the reading rules (bisection rule, decision and depth caps), and the checking process. These are shown and fixed before computing.
- **The core is the setup.** The setup is deciding what to measure, in which coordinates and over which range; it is a customization of existing theory. The setup is also what this series wrote most carefully (§2).
- **The question of the series.** If only the setup is changed, how do the cost of verification and the reach change? Where does it stop? How are the stopping points recorded?
- **The test bed.** N satellites of equal mass share one circular orbit around a primary; in the limit of vanishing satellite mass, count the arrangements that rotate rigidly.

Σ_{j≠i} f(α_j − α_i) = 0 (i = 1, …, N), f(θ) = sin θ · (1 − 1/(8|sin(θ/2)|³))

Solutions related by rotation, reflection or relabelling form one class. The aim of the series is not to prove a complete classification of the central configurations. The lemma needed for the setup (the gap lower bound) was derived, but no effort went into proving class counts.

## 2 The setup: how existing theory was tailored

**Tailoring table.** On the left the original theory, in the middle how it was tailored. Each row states both, so a person can check them one by one.

| Original theory | How it was tailored | N used | Effect |
|---|---|---|---|
| Reflection-symmetry theorem (Albouy & Fu 2009 for N = 4; Huangfu & Meng Thm. 1.1 for N = 5–8) | Measure only configurations on a mirror axis. For odd N exactly 1 satellite lies on the axis, giving one chart O; for even N, 2 or 0, giving two charts V and E | 4–8 | Dimension drops from N − 1 to about half |
| The same theorem (not found for N = 9) | **Restrict** the search to reflection-symmetric solutions Z_sym; all solutions Z are checked separately by an unrestricted check | 9 | Closes fast, but the claim is a diagnosis about Z_sym |
| Gap lower bound (Huangfu & Meng Prop. 4.4, N = 5–8) | Weakened to fit the binary grid (N = 6: 1/256 turn; N = 7: 1/160 rad to 1/1024 turn; N = 8: 1/4096 turn) | 6, 7, 8 | Boxes near collision can be discarded by integer comparison alone |
| Own derivation of a collision bound (maker of the primary bundle) | Tracing the pull needed by the satellites at the smallest gap, gap > 1/256 turn was shown | 4 (primary bundle) | No reliance on external results |
| Differences of the equilibrium equations | A parity-free lower bound g ≥ 2π/(3N) (N ≥ 3), proved in-house | all check bundles; both bundles for N = 9 | No reliance on external bounds; about 48 times Prop. 4.4's value for N = 7 |
| Grid of the interval arithmetic | For N = 9 the denominator is 27 × 2⁴⁸, to represent the bound 1/27 turn exactly | 9 | |
| Interval arithmetic and the Krawczyk method | Primary bundle: interval arithmetic designed to round outward on an integer grid. Check bundle: float64 ends widened by a fixed width (not strict outward rounding). Audit: floating point with margins, partly mpmath intervals. All are used to decide exclusion, existence and uniqueness | all (the method differs by bundle) | The differences, and that none is claimed as a proof, are among the reasons for the DIAGNOSTIC_ONLY grade |
| Candidates | From 1-3 on, neither candidate roots nor the expected number of classes are input to the production search (using the known regular polygon at the entrance check is separate). The primary bundle finds roots by Newton's method from small undecided boxes during the search and certifies them with Krawczyk. The check bundle polishes the centres of certified boxes with Newton's method to identify classes (for N = 9 identification was not run, since the gap implementation's result does not exist; the audit checked instead) | 8, 9 | Cannot be read as fitting a known answer |

**Setup procedure (when applying it to one's own problem).**

1. Look for symmetry of the solution set (here, reflection). **That the equations are symmetric is different from all solutions being symmetric.** Even if the equations are invariant under reflection, an asymmetric solution and its mirror image can exist separately.
2. Check whether a theorem guarantees that all solutions are symmetric. If so, state up to which N it holds.
3. Build charts to match the symmetry (here, one or two depending on the parity of N).
4. Use external lower bounds weakened to fit the grid; where they cannot be relied on, prove one in-house.
5. Where the theorem runs out, split into "a diagnosis on the restricted range" and "an unrestricted check", and tabulate what each diagnoses (Z_sym and Z in 1-4).

**Checklist for the design (when applying it to other problems).**

| Stage | What to check | Answer in this series |
|---|---|---|
| Object | What is sought as zeros | Collision-free solutions of the equilibrium equations F = 0 |
| Mathematical range | All solutions, or a particular subset | For N ≤ 8, all solutions = symmetric solutions by the theorem. For N = 9, Z_sym (GeoEnclosure version) and Z (check) |
| Choice of coordinates | Does it miss original solutions? | Charts V, E, O represent every class at least once under the theorem |
| Reduction of equations | Do the original equations follow from the reduced ones? | Forces on mirror-paired satellites are opposite, so satisfying one side satisfies the rest |
| Interval evaluation | Are the needed values and derivatives enclosed? | Forces, and the Jacobian for Krawczyk |
| Zero preservation | Does shrinking discard needed zeros? | The cut-away parts of the check bundles were audited (§6) |
| Class identification | Can duplicates and distinct solutions be told apart? | Primary: separation of the intervals of the largest gap and the 2N maps; check: matching within a tolerance |
| Keeping evidence | Can undecided boxes, failures and deviations be traced? | Ledgers, records of deviations, records of rulings (§7) |

**Evidence that the setup mattered.** In 1-2, with the grid, interval arithmetic, decision rules and rules for the caps held equal, only the search variables and the starting range were changed. The naive version did not finish at 524,288 decisions; the GeoEnclosure version finished at 6,765. Around the regular heptagon, the condition number was about 2,360 in the naive chart and about 785 in the mirror chart. Inside the check bundle as well, two implementations with the same model, lower bound and caps split into "finished" and "did not finish" (1-2). They differ in variables (gaps or angles), bisection rule and details of interval evaluation (added widths, the cap on Krawczyk iterations, how centre admissibility is checked); which difference mattered was not isolated.

## 3 Summary of results

| N (note) | Literature | Naive | GeoEnclosure | Ratio | Check, gap impl. | Check, angle impl. | Classes |
|---|---|---:|---:|---|---|---|---|
| 4 (1-1, answer check) | proved (Albouy & Fu, 3 classes) | 2,396 | 253 | about 9.5 (actual) | 2,049 | 1,059 | 3 |
| 6 (1-1) | numerical reports | 139,715 | 1,890 | about 74 (actual) | 258,505 | 85,137 | 3 |
| 7 (1-2) | numerical reports | unfinished at 524,288 | 6,765 | above 77 (lower bound) | stopped at 18,270,811 (cap) | 10,353,213 | 5 |
| 8 (1-3, candidate-free) | numerical reports | unfinished at 524,288 (regular octagon not certified) | 12,750 | above 41 (lower bound) | 11,141,435 | 2,756,061 | 3 |
| 9 (1-4, candidate-free) | the case N = 9 of Problem 14 | unfinished at 524,288 (no class certified) | 6,207 (Z_sym) | about 84 (ratio over different ranges) | interrupted by running out of memory | 6,978,421 | 1 |

- The numbers are copied from the short reports. Nothing was newly computed for this note.
- The primary cap is 524,288 decisions for both versions. The check-bundle cap is 2,000,000 for N = 4, 6; 20,000,000 for N = 7; 100,000,000 for N = 8, 9.
- CPU time (naive → GeoEnclosure): N = 4, 0.59 → 0.08 s; N = 6, 65.5 → 0.98 s; N = 7, unfinished at 389 s → 4.15 s; N = 8, unfinished at 3,351.9 s → 39.3 s; N = 9, unfinished at 6,449.8 s → 27.4 s.
- The class counts are those on which all finished searches for that N agreed. For N = 9 the single class is from the GeoEnclosure version for Z_sym, and from the check's angle implementation for Z.

**How to read the table.**

1. **The nature of the ratio differs with N.** For N = 4, 6 both versions finished, so it is the actual value. For N = 7, 8 the naive version did not finish, so it is a lower bound. For N = 9 the two versions searched different ranges, so it is not a speed ratio for the same problem.
2. **Do not line up N ≤ 7 and N ≥ 8 directly.** From 1-3 on no candidates were given, and the way roots are found changed.
3. **Two effects are mixed in the ratio:** lowering the dimension, and the change in the fraction of the starting box that satisfies the ordering conditions (e.g. N = 8: naive 1/5040, chart V 1/6, chart E 1/24). This series did not measure them separately.
4. **The GeoEnclosure version needed fewer decisions for N = 9 than for N = 8.** Between N = 8 and 9 the number of charts (2 and 1), the search range (all solutions under the theorem vs Z_sym), the gap bound (1/4096 turn vs 1/27 turn), the number of roots and so on differ; their contributions were not separated.
5. **Distinguish comparisons of the two versions at the same N from comparisons across N.** Within one N the grid, rules and rules for the caps (the same decision cap; depth cap 21 × dimension, so the absolute depth differs with the chart's dimension) were held equal, but across N the use of candidates, the gap bound, the charts, the theorem's guarantee, the check caps (2,000,000, 20,000,000, 100,000,000) and the run environment and resource limits also change.

## 4 One figure

![Decisions against N](figure_1_5_en.png)

(If the figure does not display on Zenodo, open `figure_1_5_en.png` uploaded to the same record.)

Figure files: `figure_1_5_ja.svg`, `.png` (Japanese) and `figure_1_5_en.svg`, `.png` (English). They are made by `make_figure_1_5.py` (using only the numbers in the table of §3; runs with Python and matplotlib). All are in `docs/coorbital_n8_n9_20261212/note/figure_1_5/` of the repository `cotaxxxx/experimental-mathematics-ai-collaboration`, and in the reproduction package of this note.

**How to read the figure.** Horizontal axis: number of satellites N; vertical axis: decisions (log scale).

- Blue (circles): primary naive version; orange (squares): GeoEnclosure version; green (triangles): check bundle's gap implementation; yellow (diamonds): angle implementation. Hollow markers: unfinished (cap or stop).
- The horizontal dotted line is the primary cap 524,288. From N = 7 on the naive version sticks to this line without finishing.
- The grey background is the range supported by the reflection-symmetry theorem (N ≤ 8). Right of the vertical dashed line (N = 9) the GeoEnclosure version measures only Z_sym.
- Right of the thin vertical line (N ≥ 8): candidate-free.
- The green × at N = 9 is the memory wall; there is no decision count (the height of × is not a value).
- N = 5 was not treated (classified by Huangfu & Meng). Lines between points do not represent values at intermediate N. Segments that span an untreated N (4–6) or where the main search method or range changes (7–8, candidate-free; 8–9, the GeoEnclosure range changes to Z_sym) are dashed. Even on the solid segment 6–7 the gap bound and the check caps change, so not all conditions are the same.
- Decisions are counted differently by bundle: the primary bundle counts "visited nodes + root-certificate trials", the check bundle counts "processed boxes". The four lines are on one figure, but this is not a strict comparison of computation in the same unit.

At a glance: the GeoEnclosure version (orange) stays around 10⁴ up to N = 9, while the naive version (blue) hit the cap at N = 7. The check without the reflection-symmetry assumption (green, yellow) used 10⁶–10⁷ decisions for N = 7–9, and one implementation stopped at N = 7 and N = 9.

## 5 Reach and stopping points

- **Naive version.** From N = 7 on it does not finish within the cap of 524,288 decisions. Classes certified up to the cap: 2 for N = 7 (T1, T2); 2 for N = 8 (the regular octagon was not certified); 0 for N = 9 (the regular nonagon was not certified either).
- **Check bundle.** The angle implementation covered the whole domain for every N treated (4, 6, 7, 8, 9). The gap implementation hit its cap at N = 7, finished at N = 8, and hit the memory wall at N = 9 (resident memory at the stop about 26 GiB; the machine has 29 GiB). Its design processes boxes one layer at a time (breadth first) and uses memory in proportion to the layer size.
- **Mathematical support.** The reflection-symmetry theorem goes up to N = 8 (within what we checked). N = 9 is where the tool reaching fast and mathematics connecting that to the answer for all solutions part ways.
- What stopped is a record of this implementation, this machine and this cap, not a limit of the problem itself.

## 6 The checking mechanism

The process of series 1 is itself an instance of where GeoEnclosure stands (putting AI answers in a form people can check).

| Role | Taken by | What it did |
|---|---|---|
| Maker of the primary bundles | ChatGPT (OpenAI) | derivations, the two versions, reproduction code |
| Maker of the check bundles | Muse (Meta) | two implementations without the reflection assumption, without seeing the primary bundles |
| Runs and registration on the research PC | a separate ChatGPT conversation | one run at a time; registered files and hashes |
| Audit | Claude (Anthropic) | re-reading the ledgers with its own code; drafting the notes |
| Reviews | new ChatGPT conversations, Gemini (Google) | pre-publication reviews |
| Rulings | the author | problems and scope, adoption, handling of deviations |

- **The two-track design found an error (1-1).** The check bundle's maker side (gap implementation) wrongly discarded the box containing the regular hexagon in its first production run and counted 2 classes for N = 6. It disagreed with the reader side (angle implementation, built with different variables and a different bisection), which gave 3 classes, and the error was found. With only one side, the wrong answer would have come out with "0 undecided".
- **A pre-publication review found a gap in the audit (1-2).** The reviews are pre-publication reviews by independent AI conversations (a new ChatGPT conversation; Gemini from 1-3 on), not academic peer review by human experts. The review pointed out that the audit had not checked the parts the check bundle cut away by contraction (parts in no leaf). The audit added a check that splits those parts into slabs, and it became standard.

| N | Cut-away slabs (check bundle) | Slabs not confirmed |
|---:|---:|---:|
| 4 | 1,406 (maker side 774, reader side 632) | 0 |
| 6 | 73,917 (maker side 48,831, reader side 25,086) | 0 |
| 7 | 2,642,510 (gap impl. 1,020,192, angle impl. 1,622,317, difference between root box and starting range 1) | 0 |
| 8 | 2,423,028 (gap impl. 1,779,191, angle impl. 643,837) | 0 |
| 9 | 980,758 (only the finished angle implementation) | 0 |
| Total | 6,121,619 | 0 |

N = 4, 6 were audited after 1-1 was published. The numbers add up existing audit outputs; no new search was run. This audit too is a diagnosis with floating-point margins and comparison tolerances, not a proof with strict outward rounding.
- **Management records were checked against results (1-4).** When the check's gap implementation stopped by running out of memory, the research PC's management record kept exit code 0. Comparing the absence of a result file, the OS record of the stop and the state of the ledger, it was judged an abnormal end. A system that looks only at exit codes can mistake an abnormal end for a normal one. This comparison will be part of GeoEnclosure's standard procedure.
- **The audit's re-reading.** Without the makers' code, the audit rebuilt the trees with the preregistered bisection rule, re-excluded excluded leaves with its own interval evaluation, and re-certified certified boxes. Deliberately corrupted ledgers were rejected. It also recorded what it did not check: the NO leaves of the primary naive version for N = 7, 8, 9; the NO leaves of the reader side of the 1-1 check; and the partial ledger of the gap implementation that stopped for N = 9 by running out of memory. The original large ledgers are kept on the research PC and registered by SHA-256, size and line count.
- **Separating roles.** The value of checking comes from the maker and the checker being different. The primary bundle, the check bundle and the audit were given to different AIs, and the final rulings were made by a person. The rule of not showing drafts to the check-bundle maker until all its checks in the series are finished was not there from the start; it was added during the series after the maker saw the N = 8 count in 1-3. Separating roles does not by itself make errors statistically or mathematically independent (they share literature, lemmas and numerical techniques). What this record shows is that separating roles and implementations led to finding errors that a single implementation had missed. However far AI advances, if one AI does both the design and the checking, it grades its own answers.
- **Limits of independence.** The check's two implementations share their maker. For N = 9 the two bundles share the gap-bound lemma. The audit's checks are floating-point computations with margins, not proofs.

## 7 Failures and deviations, and lessons for the procedure

| Note | What happened | Later rules and lessons |
|---|---|---|
| 1-1 | The check's maker side discarded the regular hexagon. The check's entrance used a wrong interval for the zero of f′ | Build the two tracks with different variables and different bisections |
| 1-2 | The primary entrance stopped once. The check's gap implementation hit its cap. Class identification failed once on an input-format mismatch. 224 leaves unconfirmed at the audit's first depth (all excluded at greater depth). Cut-away parts unaudited (pointed out by review) | Audit of cut-away parts became standard. Implementations stopped at a cap are recorded, not re-run |
| 1-3 | First failure of the primary artificial trial (a wrong test expectation). Installation on the research PC before approval. Depth-cap mismatch in the check (preregistered 320, code 256). The check maker saw the N = 8 count after production. One leaf unconfirmed with the audit's first setting (closed by an additional check) | Show drafts to a maker only after all its checks in the series are finished. Ask for a declaration of "what has been seen" before each bundle. Do not write counts into drafts until the checks are done |
| 1-4 | The check's gap implementation ran out of memory (the management record kept exit code 0). Class identification not run. Depth-cap mismatch in the check (preregistered 320, code 256; the same bundle design as 1-3). The angle implementation was run once under a 24 GiB memory limit with no swap | Record stopping points without re-running. Impose memory limits in the run environment. Judge abnormal ends not by exit code but by comparing result files, OS records and ledger state |

In sum: (1) the two-track design and the audit found both the makers' errors and gaps in the audit itself; (2) independence is protected by managing makers, conversations and the order of showing, not by computation alone; (3) recording stopping points turns the edge of the reach directly into a result.

## 8 By-products and open questions

**By-products.**
- A parity-free gap lower bound 2π/(3N) (N ≥ 3). Within the literature we checked, this general form was not found, but no priority is claimed.
- For N = 7 the naive version's entrance condition number was large (about 2,360). When the audit computed in floating point the eigenvalues of the Jacobian of the angle equations at the regular N-gon, a pair of eigenvalues crossed 0 between N = 6 and 7 and stayed close to 0 at N = 7 (a numerical observation, not a proof). Separately, the regular N-gon in the dominant-primary limit is reported to be linearly stable for N ≥ 7 (Moeckel 1994, as cited by Xu 2013). The regular heptagon appears to sit right at the edge of this stability threshold. Details in 1-2, §8 question 4.
- Among the N treated (4, 6, 7, 8, 9), only N = 7 has as many as 5 classes.
- The 3 classes for N = 6 and N = 8 look alike (the regular polygon, a class with largest gap about 92°, and a class with a larger gap).

**Open questions.**
1. Do the classes for N = 6, 7, 8, 9 run out at the numbers found here? (N = 4 is proved by Albouy & Fu. We leave the proofs to others.)
2. Are the central configurations for N = 9 only the regular nonagon (the case N = 9 of the first part of Problem 14 of Albouy, Cabral & Santos)?
3. Can the division of labour used here, closing fast on a restricted range and checking the whole with a slower unrestricted search, be used for other problems?
4. At which N, and with which designs, does the memory wall of breadth-first implementations come?
5. If the two effects mixed in the ratio (lowering the dimension and the ordering fraction) were separated, how much would each contribute?

## 9 What this review shows and what it does not

**What it shows.**
1. With the grid, rules and rules for the caps held equal and only the setup changed, the cost of verification and the reach change greatly.
2. All of this was left, as ledgers, a different maker's checks, audits and records of stopping points, in a form a third party can follow (the original large ledgers are kept on the research PC and registered by SHA-256, size and line count).
3. At the place where the tool's reach and mathematical support part ways (N = 9), what was diagnosed could be stated separately.
4. A research process that can find errors in computed answers was actually built and run, and the gaps it found were used to improve the process itself (a maker's error in 1-1, a gap in the audit in 1-2, and that experience built into the audit procedure in 1-3 and 1-4).

**What it does not show.**
1. It is not a proof of the class count for any N. The evidence grade is DIAGNOSTIC_ONLY throughout.
2. That it is faster than existing interval global solvers (kv, IBEX and others). No comparison was made; the only comparison is with an in-house naive version built under the same rules.
3. A separation of the factors in the ratio.
4. The external theorems (Huangfu & Meng) are preprints.

## 10 Numbers and DOIs

| Number | N | DOI of Version 1.0 | DOI of all versions | Note |
|---|---|---|---|---|
| Experiment 1-1 | 6 (with an answer check at N = 4) | 10.5281/zenodo.25084628 | 10.5281/zenodo.25084627 | published as "Experiment 1"; corrections in §11 |
| Experiment 1-2 | 7 | 10.5281/zenodo.25110440 | 10.5281/zenodo.25110439 | corrections in §11 |
| Experiment 1-3 | 8 | 10.5281/zenodo.25113435 | 10.5281/zenodo.25113434 | candidate-free from here |
| Experiment 1-4 | 9 | 10.5281/zenodo.25114965 | 10.5281/zenodo.25114964 | where the reflection-symmetry theorem runs out |
| Experiment 1-5 | review | this note | | |

A version DOI points to that version only; the DOI of all versions always leads to the latest version on Zenodo. 1-1 and 1-2 remain at Version 1.0, and the corrections found after publication are collected in §11 of this note. Please read §11 together with 1-1 and 1-2.

## 11 Corrections to 1-1 and 1-2 (Version 1.0)

1-1 and 1-2 are not given new versions and remain at Version 1.0. Omissions and misstatements found after publication are collected here as corrections. None of them changes the production searches, bundles or results.

| # | Where | Version 1.0 says | Correct statement | Prompted by |
|---|---|---|---|---|
| 1 | Reading the ratio in 1-1 and 1-2 (Abstract, §9) | "The difference comes from lowering the search dimension with reflection symmetry" | Two effects are mixed in the ratio. Re-choosing coordinates lowered the dimension and at the same time changed the fraction of the starting box satisfying the ordering conditions (in both versions the starting box is a rectangular box, and boxes violating the conditions are discarded by decisions). The fraction is 1/6 (N = 4), 1/120 (N = 6), 1/720 (N = 7) for the naive version, and for the GeoEnclosure charts 1 (V) and 1/2 (E) for N = 4, 1/2 (V) and 1/6 (E) for N = 6, 1/6 (O) for N = 7. The two effects were not measured separately | Gemini's review (1-2), ChatGPT's review (1-3, 1-4) |
| 2 | The lemma in 1-1 (§2.3) and 1-2 (§2.1) | The range of N is not stated | "Let N ≥ 3." For N = 2 the collision-free solutions are θ = π/3, π, 5π/3, 2 classes, and the smallest gap π/3 equals 2π/(3·2) exactly. The lemma is used only for N ≥ 3 | Gemini's review |
| 3 | Class labels in 1-1 and 1-2 (§3) | "The box is contained in the image of the root-certificate box of a class" | **The direction was reversed.** Correctly: "an image of the box is contained in the root-certificate box of a class". An image is the box mapped into the naive coordinates (the N − 1 angles with one satellite fixed at 0) by one of the 2N maps given by the N choices of the satellite at the origin and the 2 orientations. If one image fits, any zero left in the box belongs to that class (a class-labelled leaf need not contain a zero) | Gemini's review (definition of "image"); the reversed direction was found by the audit against the code |
| 4 | Leaf breakdown in 1-1 §3 | Only the number of leaves | Leaves (NO, OUT, class labels): N = 4 naive 1,196 (1,142, 26, 28), GeoEnclosure 125 (112, 3, 10); N = 6 naive 69,853 (69,387, 440, 26), GeoEnclosure 941 (916, 17, 8). The number of labelled leaves does not equal the number of classes; classes are counted by distinct root certificates | Gemini's review (the same omission in 1-2) |
| 5 | Leaf and decision breakdown in 1-2 §4 | No reason for 6 labels, no breakdown for the naive version | GeoEnclosure: decisions 6,765 = nodes 6,757 + certificate trials 8. 6 labelled leaves for 5 classes, two of them T4: the T4 root lies in only one leaf; the other was labelled because the image of its shrunk box fitted in T4's certificate box. Naive: leaves 262,128 (NO 261,669, OUT 451, class labels 8: T1 4, T2 4), 262,152 split nodes, decisions 524,288 = visited nodes 524,280 + trials 8. The 25 undecided boxes are unvisited sibling boxes | Gemini's review |
| 6 | The check bundle in 1-1 and 1-2 (§5) | No starting domain or definition of the bisection rule | Starting domain: gap implementation [2π/(3N), 2π − (N − 1)·2π/(3N)]^(N−1) (rad); angle implementation α_k ∈ [(k − 1)·2π/(3N), 2π − (N − k + 1)·2π/(3N)] (k = 2, …, N, α₁ = 0). Bisection: the gap implementation bisects the longest edge; the angle implementation bisects the coordinate maximising the column sum Σ_i w(J_ik) of the widths of the interval Jacobian times the width of that coordinate (the Jacobian contribution). Both are breadth first. Added widths: gap implementation 10⁻¹³ per operation and 10⁻¹² for f and f′; angle implementation 10⁻¹¹ for both | Gemini's review |
| 7 | Caps of the check bundle in 1-1 and 1-2 | Agreement of preregistration and code not stated | Checked by the audit: in 1-1 the preregistered 2,000,000 decisions and depth 256 equal the code's defaults; in 1-2 the depth 256 agrees and the decision cap 20,000,000 was passed in the run command. There is no mismatch like that in 1-3 and 1-4 | The mismatch found in 1-3 and 1-4 |
| 8 | Cut-away parts in 1-1 §7 and §10 | "The parts removed by contraction were not checked" | Audited after publication (4 audits: two implementations each for N = 4 and 6, 75,323 slabs in total, 0 not confirmed; certified leaves re-certified 13 / 13, 16 / 16, 44 / 44, 44 / 44). Record: `docs/coorbital_20261211/note/RECORD_EXPERIMENT_1_POST_PUBLICATION_CUTAWAY_CHECK_20261212.md` in the repository `cotaxxxx/experimental-mathematics-ai-collaboration` (commit `80451b1`) | Pre-publication review at the time of 1-2 |

That omissions and misstatements were found in published short reports is itself part of the record of series 1.

## 12 The next series

We move on to the remaining two applied problems: a 2-degree-of-freedom truss (structural mechanics) and a CSTR (a chemical-engineering reactor). The same procedure (decide the setup → enclose → record in a ledger → compare with a naive version → check with a different maker and an audit → record where things stop) will be tried in fields outside satellites.

## Closing words

Through dialogue with AI, I found a way to use interval global solving. The method is simple: measure, enclose, and read the signs. What to measure and how, that is, the design, is what matters. A different design gives a different result. How to design it: I experimented with the coorbital satellite problem. I would be glad if this experiment conveys even a little of the effectiveness of GeoEnclosure. Celestial mechanics is outside my field, so I would be glad if others could take up the questions I happened to find here.

## Use of AI

The primary bundles of each short report were made by ChatGPT (OpenAI) under the author's direction. The check bundles were made by Muse (Meta) without seeing the primary bundles. Runs and registration on the research PC were handled by a separate ChatGPT conversation. The audit and the drafts were handled by Claude (Anthropic). The pre-publication reviews were done by ChatGPT and Gemini (Google) as independent AI conversations. The choice of problems and scope, the adoption decisions and responsibility for the content rest with the author.

## References

- A. Albouy, Y. Fu, Relative equilibria of four identical satellites, *Proceedings of the Royal Society A* 465 (2009) 2633–2645, doi:10.1098/rspa.2009.0115.
- A. Albouy, H. E. Cabral, A. A. Santos, Some problems on the classical n-body problem, *Celestial Mechanics and Dynamical Astronomy* 113 (2012) 369–375, doi:10.1007/s10569-012-9431-1, arXiv:1305.3191 (Problem 14).
- J. Casasayas, J. Llibre, A. Nunes, Central configurations of the planar 1+n body problem, *Celestial Mechanics and Dynamical Astronomy* 60 (1994) 273–288, doi:10.1007/BF00693325.
- J. M. Cors, J. Llibre, M. Ollé, Central configurations of the planar coorbital satellite problem, *Celestial Mechanics and Dynamical Astronomy* 89 (2004) 319–342.
- H. Salo, C. F. Yoder, The dynamics of coorbital satellite systems, *Astronomy and Astrophysics* 205 (1988) 309–327 (original not read).
- R. Moeckel, Linear stability of relative equilibria with a dominant mass, *Journal of Dynamics and Differential Equations* 6 (1994) 37–51 (original not read; the conclusion as cited by Xu 2013).
- X. Xu, Linear stability of the n-gon relative equilibria of the (1+n)-body problem, *Qualitative Theory of Dynamical Systems* 12 (2013) 255–271, doi:10.1007/s12346-012-0089-6.
- X. Huangfu, Z. Meng, Reflection symmetry in the equal-mass 1+N coorbital problem for 5 ≤ N ≤ 8, arXiv:2610.31036v1 (2026).
- M. Kashiwagi, *kv — a C++ library for verified numerical computation*, https://verifiedby.me/kv/ (includes allsol, all solutions of nonlinear equations).
- G. Chabert et al., *IBEX — a C++ library for constraint processing over real numbers*, https://github.com/ibex-team/ibex-lib; documentation https://ibex-lib.readthedocs.io.
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Examples 1–5*, Zenodo, 2026. doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180.
- K. Furuta, *GeoEnclosure Experiment 1* (1-1 of this series), *1-2*, *1-3*, *1-4*, Zenodo, 2026. doi:10.5281/zenodo.25084628, 25110440, 25113435, 25114965.
