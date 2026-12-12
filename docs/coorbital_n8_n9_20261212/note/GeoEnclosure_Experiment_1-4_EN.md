# GeoEnclosure Experiment 1-4: How Far Does the Tool Reach for Nine Satellites When the Support of Reflection Symmetry Runs Out?
## The GeoEnclosure version restricted to reflection-symmetric solutions and the unrestricted check both reach the single class of the regular nonagon, while the naive count and memory hit walls

2026-12-12 · DAYBREAK · Version 1.0 (the Japanese text is authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note doi:10.5281/zenodo.24421364; Worked Examples 1–5 (doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180); Experiment 1-1 (published as Experiment 1, doi:10.5281/zenodo.25084628); Experiment 1-2 (doi:10.5281/zenodo.25110440); Experiment 1-3 (doi:10.5281/zenodo.25113435).

## Abstract

This note is an experiment with GeoEnclosure. GeoEnclosure is a tool built by combining existing theory: **decide what to measure (here, only configurations lying on a mirror axis); enclose the values (divide the whole domain into boxes and enclose it with interval arithmetic); read the signs (decide which boxes hold no solution and which hold one, and record every decision in a ledger).** Its core is the first step, the setup: tailoring existing theory to the problem. The aim is not to prove the number of classes but to measure how far GeoEnclosure can verify. The evidence grade is DIAGNOSTIC_ONLY (an interval-arithmetic diagnosis, not a proof claim). As in 1-3, no bundle is given candidates (neither candidate roots nor the expected number of classes are input to the global production search; using the known regular nonagon at the entrance check is a separate matter).

**N = 9 is where the theorem supporting the setup runs out.** In 1-1 to 1-3, the GeoEnclosure version narrowed the search range using the reflection-symmetry theorem of Huangfu & Meng (arXiv:2610.31036, preprint; N = 5–8). Within what we checked, we found neither a proof of reflection symmetry that includes N = 9 nor a proof of the complete classification. Problem 14 in the problem list of Albouy, Cabral & Santos (arXiv:1305.3191) asks for this model: "If N ≥ 9, should the infinitesimal bodies form a regular polygon?" and "If N ≤ 8, are the limiting central configurations necessarily symmetric?" The second part was answered by Huangfu & Meng for N = 5–8. The first part was solved for sufficiently large N (N > e⁷³) by Casasayas, Llibre & Nunes, and Cors, Llibre & Ollé (2004) report numerical evidence that for N ≥ 9 only the regular polygon occurs. We found no proof for the case N = 9.

So the GeoEnclosure version of this note **restricts** the search range **to reflection-symmetric solutions**. Writing Z for the set of all solutions and Z_sym for the reflection-symmetric ones (Z_sym ⊂ Z), the two completed searches diagnose different propositions.

| Search | Proposition diagnosed |
|---|---|
| Primary bundle, GeoEnclosure version | the classes of reflection-symmetric solutions (Z_sym) are the single class of the regular nonagon |
| Check bundle, angle implementation | the classes of all solutions (Z) are the single class of the regular nonagon |

The former diagnosis itself does not need the assumption "every solution is reflection-symmetric". The assumption is needed only when one tries to say something about all solutions from the former alone.

**The test problem.** Central configurations of equal-mass 1+N coorbital satellites (the same model as 1-1 to 1-3), counted for N = 9. Solutions related by rotation, reflection or relabelling form one class.

**Results.**

| Search | Assumptions | N = 9 | Decisions | CPU / elapsed |
|---|---|---|---:|---|
| Primary bundle, GeoEnclosure version | **restricted to reflection-symmetric solutions**; own gap lower bound | reflection-symmetric solutions: **the single class of the regular nonagon**, 0 undecided | 6,207 | 27.4 s (CPU) |
| Primary bundle, naive version | own gap lower bound | **stopped at the cap**; no class certified | 524,288 (cap) | 6,449.8 s (CPU) |
| Check bundle, angle implementation | no reflection-symmetry assumption; own gap lower bound | **the single class of the regular nonagon**, 0 undecided | 6,978,421 | 436.8 s (elapsed) |
| Check bundle, gap implementation | no reflection-symmetry assumption; same | **interrupted at the memory wall** (12 min 18 s; resident memory at the stop about 26 GiB) | — | — |

- The GeoEnclosure version closed the range of reflection-symmetric solutions in 6,207 decisions and certified only the regular nonagon.
- The angle implementation of the check bundle, which does not assume reflection symmetry, also covered the whole domain and reached only the regular nonagon.
- Up to the cap of 524,288 decisions, the naive version could not certify any class, the regular nonagon included.
- The gap implementation of the check bundle, with this implementation on this machine (29 GiB of memory), used up the memory and stopped.

**The claim of this note is a problem posed.** "Are the central configurations for N = 9 only the regular nonagon?" (the case N = 9 of the first part of Problem 14) is left open. The computation of this note is a diagnosis that the answer of the tool restricted to reflection-symmetric solutions and the answer of the unrestricted check agree. The regular-nonagon configuration itself is known (the numerical report of Cors, Llibre & Ollé); what is new in this note is that the conjecture was examined by another method: an interval search with no candidates as input, together with audits that re-read the ledgers and check the parts cut away.

**How to read the ratio.** The number of decisions the naive version, searching the whole domain, used up to its cap was about 84.47 times that of the GeoEnclosure version, which closed the range of reflection-symmetric solutions (524,288 / 6,207). For N = 9 the two versions searched different ranges, and reflection symmetry has not been proved, so this is not a lower bound on a speed ratio for the same all-solutions problem. It sets side by side the numbers of decisions actually used on different ranges.

**Failures and stopping points are included.** The gap implementation of the check bundle ran out of memory. The class-identification step was not run, because the result of the gap implementation does not exist (§10).

## 1 The problem and where this note stands

**Model and classes.** As in 1-1 to 1-3.

**Where this note stands.** This is the fourth note of the first series (coorbital satellites) and the last one with computation. What the series looks at is where the range the tool reaches and the range mathematics supports come apart. For N = 9 the following three line up in the same place.
1. **Mathematical support:** the reflection-symmetry theorem goes up to N ≤ 8 (within what we checked).
2. **The naive count:** no class is certified up to the cap.
3. **The assumption-free check:** one of its two implementations hits the memory wall of this machine.

**Roles.** As in 1-3 (maker of the primary bundle: ChatGPT (OpenAI, version 6.3); maker of the check bundle: Muse (Meta); runs on the research PC and registration: a separate ChatGPT conversation; audit and drafting: Claude (Anthropic); decisions: the author).

## 2 The paper part: existing theory and how it was tailored

**That the regular nonagon is a solution (on paper).** With angles 2π(j − 1)/9, each satellite sees the other 8 in 4 pairs with angle differences ±θ. Since f is odd, f(θ) + f(−θ) = 0 for each pair, and every equation holds exactly. What must be checked by computation is whether any solution other than the regular nonagon exists.

| Original theory | How it was tailored | Used by |
|---|---|---|
| Differences of the equilibrium equations | A parity-free lower bound g ≥ 2π/(3N) (N ≥ 3; for N = 9, 40/3° ≈ 13.33°, 1/27 turn), proved in-house (the same proof as 1-2, §2.1) | both versions of the primary bundle, check bundle |
| Integer grid of interval arithmetic | To handle the bound of 1/27 turn exactly, the grid denominator was set to 27 × 2⁴⁸ | primary bundle |
| Reflection symmetry (no theorem for N = 9 found) | The search range was **restricted** to reflection-symmetric solutions. N is odd, so exactly 1 satellite lies on the axis (the same argument as 1-2, §2.2). Chart O = (0, a, b, c, d, 1 − d, 1 − c, 1 − b, 1 − a), 0 < a < b < c < d < 1/2, 4 variables | GeoEnclosure version of the primary bundle |
| Interval arithmetic and the Krawczyk method | As in 1-3 | primary bundle |

- For N = 9 the gap lower bound of the literature (Prop. 4.4) cannot be used, so the primary bundle relies on the same in-house lemma as the check bundle. In this respect the two bundles are not independent.
- Candidate-free discovery, telling classes apart, and labelling leaves with classes are as in 1-3, §2.3.

## 3 The two versions of the primary bundle

| | Naive version | GeoEnclosure version |
|---|---|---|
| What is measured | 8 angles with one satellite fixed at 0 | configurations on a mirror axis (4 variables of chart O) |
| Starting box | [0, 1]⁸ (turns; the part satisfying the ordering conditions is 1/8! = 1/40320) | [0, 1/2]⁴ (likewise 1/4! = 1/24) |
| Shared | integer grid of 1/(27 × 2⁴⁸) turn; gap lower bound 1/27 turn; otherwise as in 1-3, §3 | same |
| Cap | 524,288 decisions, depth 21 × dimension | same |

## 4 Results of the primary bundle

| Stage | Result | Decisions | CPU |
|---|---|---:|---:|
| Naive version | **cap reached** (23 undecided boxes) | 524,288 | 6,449.82 s |
| Naive re-reading | confirmed up to where it stopped (no count given) | 524,288 | 309.44 s |
| GeoEnclosure version | range of reflection-symmetric solutions covered, 1 class | 6,207 | 27.41 s |
| GeoEnclosure re-reading | confirmed, 1 class | 6,207 | 4.00 s |

- **Inside the GeoEnclosure version.** Decisions 6,207 = nodes 6,159 + certificate trials 48. Leaves 3,080 (NO 2,903, OUT 176, class label 1), maximum depth 41. Newton's method was called 1,766 times; a new class registered once; re-certifications of the same class 20 times. In chart O the regular nonagon is the same single point whichever satellite is placed on the axis. Moreover its coordinates (multiples of 1/9 turn) do not lie on bisection lines, so there is 1 class-labelled leaf. The interval of the largest gap is [39.9945°, 40.0110°] (certificate radius 2⁻¹⁸ turn in O, 2⁻¹⁶ turn in A).
- **Inside the naive version.** Leaves 262,115 (NO 252,182, OUT 9,933, class labels 0), maximum depth 72. Newton's method was called 181,583 times (1,766 in the GeoEnclosure version), and none led to a certification. Decisions 524,288 = visited nodes 524,252 + certificate trials 36. None of the trials led to a certification. When the cap was reached, 23 sibling boxes not yet visited remained as undecided (not visited, so not counted as decisions). Their volume is about 98.8% of the starting box (since the part satisfying the ordering is 1/40320, this is not read as a fraction of the physical region).

## 5 The check bundle

- **Assumptions.** Neither a reflection-symmetry assumption nor a theorem is used. Near-collisions are removed with the in-house bound (13.33°), and the whole 8-dimensional space with only rotation fixed is covered.
- **Starting domain, bisection rule, interval arithmetic.** As in 1-3, §5 (read for N = 9; the angle implementation uses α_k ∈ [(k − 1)·2π/27, 2π − (10 − k)·2π/27], k = 2, …, 9). The cap is 100,000,000 decisions. The depth cap is 320 in the preregistration but 256 in the code (§10; the maximum depth of the angle implementation was 68). The coordinates of the regular nonagon do not lie on bisection lines, so there was 1 certified box.
- **Runs.** Under the rule of one run at a time: the gap implementation (solver), the angle implementation (reader), then class identification.

| | Result | Decisions | Elapsed | Memory |
|---|---|---:|---:|---|
| Gap implementation | **interrupted by running out of memory.** Started 11:19:02, stopped by the OS at 11:31:20 (resident memory at the stop, anon-rss, about 26.35 GiB; distinct from total virtual memory or a measured maximum; the machine has 29 GiB) | number of decisions unknown (14,939,423 lines could be read from the partial ledger; this is not the number of completed decisions) | 12 min 18 s | no limit |
| Angle implementation | **covered, 0 undecided, 1 certified box** (at the regular nonagon) | 6,978,421 | 436.8 s | under a 24 GiB limit with swap 0 (MemorySwapMax=0), maximum about 9.5 GiB |

- The gap implementation processes boxes one layer at a time (breadth first), so as layers grow it holds all of them in memory. According to its maker, besides the array of boxes, the interval matrices of the Krawczyk method (several 8 × 8 matrices per box) grow in proportion to the layer size, and for N = 9 layers reach millions of boxes. The angle implementation is also breadth first, but its layers are smaller, and it covered the whole domain with a maximum of about 9.5 GiB. Running out of memory is due to this design and the size of this machine; it does not mean that N = 9 cannot be checked without the assumption.
- By the author's ruling, the gap implementation was neither re-run nor changed, and was recorded as a stopping point. The angle implementation was run once, as a not-yet-run stage within the approved procedure (the 24 GiB memory limit was a decision about the run environment, so as not to affect other processes; the code was not changed).
- Class identification (identify) needs the result of the gap implementation as input, so it was not run. That the 1 certified box is the regular nonagon was confirmed by the audit (§7).

**The angle implementation, which does not assume reflection symmetry, covered the whole domain and reached only the regular nonagon.** This agrees with the answer of the GeoEnclosure version restricted to reflection-symmetric solutions.

## 6 Entrance checks and trials on known solutions and artificial models

- **Primary bundle.** Artificial linear force with 9 satellites (1 class): naive 2 decisions, GeoEnclosure 3. N = 3: 395 and 49 decisions. N = 4: 2,769 and 384 decisions. 54 trials of altered records and small budgets. Passed at the first run. Entrance 8 / 8 passed (boxes of radius 2⁻²³ turn containing the regular nonagon, the enclosure of θ_a, and so on).
- **Check bundle.** All artificial trials passed. Entrance: at the regular nonagon max|F| = 3.6 × 10⁻¹⁵, |det DF| = 2.6 × 10⁶; the interval [1.88, 1.90] for θ_a. Passed.

## 7 Audit and independent checks

| Check | Content | Result |
|---|---|---|
| Re-reading the primary ledgers | Same method as 1-3 | GeoEnclosure version: NO 2,903 / 2,903, OUT 176 / 176, class labels 1 / 1; the audit's root (the regular nonagon; mapping the 9 choices of the satellite placed at the origin into chart O all give the same single point) landed in the leaf with the right class label. Naive version: the 23 remaining boxes and their volume agree with the record; OUT 9,933 / 9,933. 0 problems |
| Re-reading the check ledger (angle implementation) | On the research PC (ledger 338 MB, compressed) | Excluded leaves 3,489,210 / 3,489,210. The 1 certified box contains the audit's root (the regular nonagon), and no certified box contains none of the roots. 0 problems |
| Parts cut away in the check bundle (angle implementation) | Same method as 1-2 and 1-3 | 980,758 slabs, 0 not confirmed. Re-certification of the certified box 1 / 1 |
| The audit's own count | Searching from 20,000 floating-point initial values | 1 class, the regular nonagon (not a proof) |

The partial ledger of the gap implementation was not read, because the end of its gzip stream is not closed. That the check bundle and the audits compute in floating point with a fixed margin, and that identification within a tolerance is not a proof that zeros are the same, is as in 1-3, §7.

## 8 Problems posed (open questions)

1. **Are the central configurations for N = 9 only the regular nonagon (the case N = 9 of the first part of Problem 14)?** The GeoEnclosure version restricted to reflection-symmetric solutions and the unrestricted angle implementation of the check both reached the single class of the regular nonagon. Both are interval-arithmetic diagnoses, not proofs.
2. **Are all configurations for N = 9 reflection-symmetric?** Problem 14 asks whether the configuration is a regular polygon for N ≥ 9, and asks about symmetry for N ≤ 8. The GeoEnclosure version of this note restricted the search range to symmetric solutions for N = 9. The angle implementation of the check does not assume reflection, so its answer, if correct, also includes that there is no asymmetric solution. We leave the proof to others.
3. **How should the gap between the speed of the tool and the support of mathematics be handled?** The GeoEnclosure version closed in 6,207 decisions, but within what we checked there is no theorem for N = 9 that connects its setup to the answer for all solutions. Can the division of labour used here, closing fast on a restricted range and checking the whole with a slower unrestricted search, be used for other problems?
4. **Where does the memory wall of breadth-first implementations come?** The gap implementation of the same bundle hit the decision cap for N = 7, finished for N = 8, and hit the memory wall for N = 9.

## 9 What this problem shows and what it does not

**What it shows.**
1. At N = 9, where the theorem supporting the setup runs out, the GeoEnclosure version restricted to reflection-symmetric solutions closed that range in 6,207 decisions. The naive version, searching the whole domain, could not certify any class in 524,288 decisions.
2. The angle implementation of the check, which does not assume reflection symmetry, covered the whole domain and reached the same answer. However, the primary bundle and the check bundle share the lemma for the gap lower bound.
3. Where the tools stop (the cap of the naive version, the memory of the check's gap implementation) was recorded as it is.

**What it does not show.**
1. **It is not a proof that the central configurations for N = 9 are only the regular nonagon.** The evidence grade is DIAGNOSTIC_ONLY.
2. **The answer of the GeoEnclosure version is a diagnosis about reflection-symmetric solutions.** To say something about all solutions requires either a proof of reflection symmetry or an unrestricted search.
3. **The ratio 84 is the ratio of numbers of decisions actually used on different ranges.** It is not a lower bound on a speed ratio for the same problem. No comparison was made with existing tools.
4. Running out of memory is a record of this implementation on this machine, not a limit of the problem itself.

## 10 Record of deviations, failures and stopping points

- **The check bundle's gap implementation ran out of memory.** §5. It was not re-run. The partial ledger is kept unchanged on the research PC, with SHA-256, size, line count, the first and last three lines, and the OS record of the stop registered. The research PC's management record shows exit code 0, but there is no result file, so it is not treated as a normal end. It is also distinguished from reaching the cap (BUDGET).
- **The angle implementation was run once.** By the author's ruling (record as a stopping point, and run the reader once). A memory limit of 24 GiB was imposed by the run environment.
- **Class identification was not run.** It needs the result of the gap implementation as input. The audit's checks were used instead.
- **Relation to the maker of the check bundle seeing the N = 8 count (1-3, §10).** The N = 9 check bundle (literature, plan, code) was registered and fixed at 08:22. This was before 09:56, when the audit wrote the N = 8 count into the draft of 1-2. Both the gap implementation and the angle implementation ran with this fixed code. The N = 9 count was not written into any draft until all of the maker's checks were finished, and drafts were shown to the maker only after all its checks were finished.
- **Installation on the research PC before approval.** As in 1-3, §10 (the Python 3.12 environment of the primary bundle, approved afterwards).
- **Mismatch of the check bundle's depth cap.** As in 1-3, §10 (320 preregistered, 256 in the code). The maximum depth of the angle implementation was 68, reaching neither.
- **Where the ledgers are kept.** On the research PC, with SHA-256, size, line count and first and last three lines registered.
- **What the audit did not check.** The NO leaves of the primary bundle's naive version. The partial ledger of the gap implementation. Reproducing the research-PC runs on the audit's machine.
- **Evidence grade.** All DIAGNOSTIC_ONLY.

## 11 Reproduction

Repository: `cotaxxxx/GeoEnclosure`.

| Item | Branch / commit |
|---|---|
| Primary bundle | `astra/coorbital-n9-20261212` @ `462271a` |
| Primary bundle results | `dig/coorbital-n9-primary-result-20261212` @ `8e0741a` |
| Check bundle (entrance, record of the gap implementation's interruption, angle implementation, audit outputs) | `muse/coorbital-n9-check-20261212` @ `7695e42` |
| Rulings, audit records, the audit's checking code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/coorbital_n8_n9_20261212/` |

The audit's checking code is in `docs/coorbital_n8_n9_20261212/chat_checks/` of `experimental-mathematics-ai-collaboration` @ `5cbc52f`. The SHA-256 of the versions run on the research PC is registered in the check bundle's `runs/n9_chat_scripts.sha256` (the same values as in 1-3).

Production environments: primary bundle Python 3.12.16, mpmath 1.3.0, NumPy 2.3.5. Check bundle and the research-PC audits Python 3.13.14, mpmath 1.3.0, NumPy 2.3.5.

## Use of AI

The primary bundle (derivation and reproduction code) was made by ChatGPT (OpenAI, version 6.3) under the author's direction. The check bundle was made by Muse (Meta) without seeing the primary bundle. Runs on the research PC and registration were handled by a separate ChatGPT conversation. The audit and the draft of this note were handled by Claude (Anthropic). The pre-publication reviews were done by ChatGPT and Gemini (Google), and Gemini re-reviewed the revised version. The choice of problem and scope, the adoption decisions and responsibility for the content rest with the author.

## References

- A. Albouy, H. E. Cabral, A. A. Santos, Some problems on the classical n-body problem, *Celestial Mechanics and Dynamical Astronomy* 113 (2012) 369–375, doi:10.1007/s10569-012-9431-1, arXiv:1305.3191 (Problem 14).
- J. Casasayas, J. Llibre, A. Nunes, Central configurations of the planar 1+n body problem, *Celestial Mechanics and Dynamical Astronomy* 60 (1994) 273–288, doi:10.1007/BF00693325 (only the regular polygon for N > e⁷³).
- J. M. Cors, J. Llibre, M. Ollé, Central configurations of the planar coorbital satellite problem, *Celestial Mechanics and Dynamical Astronomy* 89 (2004) 319–342 (numerical evidence that only the regular polygon occurs for N ≥ 9; Conjecture 6).
- H. Salo, C. F. Yoder, The dynamics of coorbital satellite systems, *Astronomy and Astrophysics* 205 (1988) 309–327 (original not read).
- X. Huangfu, Z. Meng, Reflection symmetry in the equal-mass 1+N coorbital problem for 5 ≤ N ≤ 8, arXiv:2610.31036v1 (2026).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1–5*, Zenodo, 2026. doi:10.5281/zenodo.25006930, 25021789, 25046672, 25047991, 25049180.
- K. Furuta, *GeoEnclosure Experiment 1* (1-1 of this series), Zenodo, 2026. doi:10.5281/zenodo.25084628.
- K. Furuta, *GeoEnclosure Experiment 1-2*, Zenodo, 2026. doi:10.5281/zenodo.25110440.
- K. Furuta, *GeoEnclosure Experiment 1-3*, Zenodo, 2026. doi:10.5281/zenodo.25113435.
