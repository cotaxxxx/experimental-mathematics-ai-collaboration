# GeoEnclosure Experimental Mathematics 6-1: Horizons, light rings and circular orbits of a quantum-corrected black hole over the parameter plane (w, γ) ∈ [0, 8/5] × [0, 8] — two independent bundles agree on every cell both counted, and neither overclaims against the sealed answer for γ = 0
## Four tuples of counts (one of them counted by the check bundle only) appear in the counted cells of the main model and form four bands ordered along w. The primary bundle was built with GeoEnclosure software 1.0 through its public API alone, by an AI that took no part in building the software

2026-12-19 · DAYBREAK · draft (chat, English; intended as the canonical version)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0, doi:10.5281/zenodo.25378300
- Experimental Mathematics 5-2, doi:10.5281/zenodo.25306626

## Summary

GeoEnclosure is a way of working assembled from existing theory:
1. **Decide what to measure.**
2. **Enclose values with interval arithmetic.**
3. **Read signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the first of the sixth series of GeoEnclosure experimental mathematics (candidate theories of quantum gravity). We do not measure a theory of quantum gravity itself. We measure a concrete spacetime that one candidate (asymptotic safety) produces. No count is claimed as proved. The evidence grade is DIAGNOSTIC_ONLY.

**Problem.** Consider a static, spherically symmetric spacetime ds² = −f dt² + f⁻¹ dr² + r² dΩ². Bonanno and Reuter [1] improved the Schwarzschild solution with a running Newton constant. In units of the mass (x = r/M, w = ω̃G₀/M²) their lapse reads

  f(x) = 1 − 2x² / (x³ + w(x + γ)).

The original paper derives γ = 9/2 but treats γ as a free parameter and gives the simpler case γ = 0 a section of its own (there the horizon disappears at w = 1). The mass sets w. Here γ varies too, and the plane (w, γ) ∈ [0, 8/5] × [0, 8] is divided into 64 × 64 closed cells. Cell (i, j) (i, j = 0…63) is w ∈ [i/40, (i + 1)/40], γ ∈ [j/8, (j + 1)/8].

The outer region D is x > x₊ (outside the outer horizon) when a horizon exists, and all of x > 0 otherwise. We count h over all of x > 0 and the other five in D:
- **h**: number of horizons
- **p_u, p_s**: numbers of unstable and stable light rings
- **a**: number of static points
- **m₊, m₋**: numbers of points, inside the region C where circular orbits exist, at which stable circular orbits begin outward (ISCO type) and end outward (OSCO type)

A cell is **counted** only if, for every (w, γ) in it, the six numbers are each a single value and every root is shown to be simple (§2). Otherwise it is undecided. The **main model** is the f above. The **check model** is γ = 0, f₀ = 1 − 2x/(x² + w), whose answer depends on w alone and has closed form (§2).

**Two bundles.** A bundle is an independently built implementation with its record (code, registration fixed before computing, ledgers or cell tables). Both bundles received the same design. The audit computed the cell-by-cell answer of the check model, sealed it, and gave it to neither.
- **The primary bundle** used GeoEnclosure software 1.0 (package 0.3.2) through its public API only. Its maker is an AI that took no part in building the software (§8, item 1). It bisects x-intervals and isolates, over the whole cell, the roots of four polynomials in windows. The window test is: for a polynomial p, if the sign of p′ is strict and the signs of p at the two ends are strictly opposite, there is exactly one root. Backend stdlib (exact rationals).
- **The check bundle** was written without seeing the software, the primary bundle or its documents. It uses its own binary64 intervals, rounded outward after every operation. It isolates roots at the centre of a cell and, over the whole cell, shows on boxes in (x, w, γ) that certain pairs of polynomials never vanish together.

**Results** (research PC, one run each):

| | main model | check model γ = 0 |
|---|---:|---:|
| counted by both | 3,083 | 2,880 |
| **conflicts (six numbers)** | **0** | **0** |
| primary: counted / undecided | 3,084 / 1,012 | 2,944 / 1,152 |
| check: counted / undecided | 3,678 / 418 | 3,712 / 384 |
| violations of the light-ring identity (§2) | 0 in both | 0 in both |
| sealed answer (3,776 counted) | — | overclaims 0 in both; agreement: primary 2,944, check 3,712 |

An overclaim is a cell a bundle counted where the sealed answer is undecided or gives a different tuple.

**Check model.** The audit computed the cell-by-cell answer from the closed form with exact arithmetic and sealed the table with a SHA-256 fixed before any result arrived: 3,776 counted, 320 undecided. In both bundles every counted cell equals the sealed answer; no cell is counted wrongly. What differs is coverage: where the answer counts, the check bundle left 64 cells undecided and the primary bundle 832. The sealed answer was opened only after both production runs had finished, and it was not compared with any trial (we did not repeat the deviation of 5-2, §8 item 4).

**What we saw (by-products of exploration).** Only four tuples of the six numbers appear in the counted cells of the main model. They form four bands in order along w, separated by thin undecided strips (Fig. 1b):
1. black hole (2,1,0,0,1,0)
2. no horizon, two light rings (outer unstable, inner stable) (0,1,1,1,1,0) (counted by the check bundle only)
3. no light ring either; a band of unstable circular orbits remains (0,0,0,1,1,1)
4. all circular orbits stable (0,0,0,1,0,0)

The larger γ, the further the band boundaries move toward smaller w. In the check model γ = 0 the same four bands are separated at w = 1, (9 + 6√3)/16 and (3 + 2√2)/4 (§2). In the row just above γ = 9/2, cells with w ≤ 7/40 are black holes and the next two cells are undecided. The reference value w ≈ 0.204 where the horizon disappears (corresponding to the original paper's Ω_cr(9/2) ≈ 0.20) lies inside those undecided cells (§5). Bands 2 and 3 are thin. The ordering of the bands is already known for similar regular black holes (§1).

**What we learn about the method.** The check bundle counted 89.8 % of the main plane and the primary bundle 75.3 %. The primary bundle counted no cell of band 2 and left all of it undecided. In its first version the primary maker relied on the package's Krawczyk test. Where a root moves with the parameters and crosses a bisection point, that test did not pass. In version 2 the maker itself switched to windows built from signs and monotonicity (§3, §8). The design also asked that the ledger probes include the quantities used in decisions, but the primary ledgers hold only the cell's w and γ. The package accepts a ledger whose probes are only axes; the intent to record decision quantities did not reach a maker using the package for the first time (§8, item 5).

![Figure 1](figure_6_1/figure_6_1_en.png)

**Figure 1.** The six numbers (h, p_u, p_s, a, m₊, m₋) of the quantum-corrected black hole f = 1 − 2x²/(x³ + w(x + γ)) over the plane (w, γ). Each small square is one of the 64 × 64 closed cells; grey is undecided.
- (a) check model γ = 0, check bundle. Dashed lines at w = 1, (9 + 6√3)/16, (3 + 2√2)/4. The answer does not depend on γ.
- (b) main model, check bundle. Dashed line at the Bonanno–Reuter value γ = 9/2.
- (c) main model, primary bundle.

No cell is counted by both with different tuples.

## 1 Where this note stands

Asymptotic safety is a candidate for quantum gravity in which the gravitational couplings approach a fixed point at high energy. The black-hole spacetimes that come from it are built by a heuristic procedure, renormalization-group improvement [2, 3]. The Bonanno–Reuter spacetime [1] is the first example; below a critical mass it has no horizon.

Two general results concern light rings:
- In horizonless ultracompact objects, light rings come in pairs, and one of them is stable [4].
- A black-hole spacetime has at least one light ring outside the horizon [5].

Both follow from topological charges (indices). The identity of §2 is their spherically symmetric case, and here it serves as a check.

In regular black holes, two photon spheres (the inner one stable) remain after the horizon disappears, and further along the parameter the photon spheres disappear as well. This sequence has been studied for Simpson–Visser-type and Hayward-type spacetimes [6]. For another regular black hole from asymptotic safety (the exterior of a collapsing dust ball), the same sequence, including the appearance of a pair of marginally stable circular orbits, has been shown along one parameter [7]. ISCOs and OSCOs of regular black holes with Minkowski cores have also been studied [8].

We did not find a map of the Bonanno–Reuter spacetime that counts horizons, light rings and circular-orbit boundaries cell by cell with interval arithmetic over a two-parameter plane and confirms it with two independent bundles (the search was not exhaustive). The point of this note is not the physics of the band ordering. It is an experiment in a method for making such maps.

## 2 What we measure

The denominator Q = x³ + w(x + γ) is positive for x > 0, so the quantities to count are signs and roots of four polynomials (f = H/Q, f′ = 2xA/Q², 2f − xf′ = 2P/Q², 3ff′ − 2xf′² + xff″ = 2xM/Q³):

| polynomial | expression | used for |
|---|---|---|
| H | x³ − 2x² + wx + γw | horizons |
| A | x³ − wx − 2γw | static points (f′ = 0) |
| P | x⁶ − 3x⁵ + 2wx⁴ + (2γ − 1)wx³ + w²x² + 2γw²x + γ²w² | light rings (extrema of V = f/x²) |
| M | x⁶ − 6x⁵ + 6wx⁴ + (11γ + 2)wx³ − 3w²x² − 9γw²x − 8γ²w² | stability of circular orbits (stable where M > 0) |

The counts are read as follows.
- **Light rings:** V′ = −2P/(x³Q²), so a root with P′ > 0 is a maximum of V (unstable, p_u) and one with P′ < 0 a minimum (stable, p_s).
- **Circular orbits:** they exist in C = {f > 0, f′ > 0, 2f − xf′ > 0} = {H > 0, A > 0, P > 0}. Among the roots of M inside C, those with M′ > 0 are m₊ (stability begins outward) and those with M′ < 0 are m₋.
- **Static points:** a is the number of roots of A in D.

Both bundles derived the four expressions from f themselves and agreed with the design.

**Light-ring identity.** Outside a horizon the light-ring indices sum to −1 [5]; for a horizonless object they sum to 0 [4]. In spherical symmetry with all roots simple:

  h = 2 ⇒ p_u − p_s = 1,  h = 0 ⇒ p_u − p_s = 0.

Both bundles stop if this fails in a counted cell. It failed nowhere.

**Check model.** For γ = 0, after removing factors of x, the polynomials are

  H₀ = x² − 2x + w, A₀ = x² − w, P₀ = x⁴ − 3x³ + 2wx² − wx + w², M₀ = x⁴ − 6x³ + 6wx² + 2wx − 3w².

The roots of the discriminants and resultants, the values of w at which a count can change, are four in (0, 8/5]:
- w = 1 (double root of H₀; the horizon disappears)
- w = (9 + 6√3)/16 ≈ 1.2120 (factor 256w² − 288w − 27 of the discriminant of P₀; the pair of light rings disappears)
- w = (3 + 2√2)/4 ≈ 1.4571 (factor 16w² − 24w + 1 of the discriminant of M₀; the ISCO-type and OSCO-type points merge and disappear)
- w = (3 − 2√2)/4 ≈ 0.0429 (the other root of the same factor)

At the last value the double root of M₀ is at x = 3/2 − √2 ≈ 0.086. The horizons are then at x₋ ≈ 0.022 and x₊ ≈ 1.978, so the double root lies between them (inside the outer horizon) and not in D.

The audit computed the six numbers exactly at a representative point of each interval and made the cell-by-cell answer, marking as undecided the cells that contain or touch one of the three values at which a count changes in D (w = 1, (9 + 6√3)/16, (3 + 2√2)/4), and the cells touching w = 0. The bands are: black hole for w < 1, two light rings for 1 < w < (9 + 6√3)/16, then a band of unstable circular orbits up to (3 + 2√2)/4, and all stable beyond.

## 3 The two bundles

**Primary bundle (GeoEnclosure software 1.0, public API only).**
- **Cell as a whole:** the cell's (w, γ) enter the polynomials as intervals, and x-intervals [a, b] are bisected. For a polynomial p, if the sign of p([a, b]) is strict there is no root. If the sign of p′([a, b]) is strict, the signs of p at the two end points decide: opposite, one root; equal, no root; an end containing 0, pending.
- **Pending intervals:** adjacent pending intervals are joined into windows. If all joined intervals have the same strict sign of p′, the window inherits it and is decided by the signs at its two ends in the same way. Root windows are tightened by up to 12 bisections using point signs.
- **Ends:** near x → 0, H, A, P and M are split as "power of x × bracket + γw × bracket" and their signs shown on (0, ε] (ε from min(1/16, w/4), halved down to 2⁻²⁰). At the top, H has no root for x ≥ 2 and A, P, M none for x ≥ 7. When a horizon exists, the signs of P, A, M are shown strict on the window of x₊, and the search in D starts at the upper end of that window.
- **Subdivision:** an undecided cell is split up to 2 levels in each direction in the main model and up to 4 levels in w only in the check model. The parent is counted only if all subcells give the same tuple. Cells touching w = 0 are undecided.
- **Limits and records:** on the x side, depth 12 and 400 evaluations. cover.run writes the ledger and check.verify checks its structure and accounting. The registration was fixed before production (REGISTRATION.md, SHA-256 44bce543…e860).

**Check bundle.**
- **Count at the centre:** at the centre of a cell (or subcell), roots are isolated by interval bisection and the six numbers read off.
- **Exclude change over the whole cell:** over the whole cell, subdivision of boxes in (x, w, γ) shows that none of the pairs (H, H′), (P, P′), (A, A′), (M, M′), (P, H), (A, H), (M, H), (M, A), (M, P) vanishes together. The first four pairs exclude double roots, so the number and type of roots of each polynomial stay fixed within the cell. The other five ensure that no root crosses the boundaries of D or C (H = 0, A = 0, P = 0).
- **Ends:** for x ≤ δ = w/(10(γ + 1)), analytic bounds show the signs. At the top: H for x ≥ 2, P and A for x ≥ 4, M for x ≥ 10.
- **Interval arithmetic:** its own binary64 intervals, rounded outward with nextafter after every operation.
- **Subdivision:** subcells up to 4 × 4 (in w only for the check model). Cells touching w = 0 are undecided.

## 4 The road to production

The design was approved on 2026-12-18 and given to both makers.
- After approval and before any result, the audit sealed the answer of the check model and committed the SHA-256 of its comparison script.
- The check bundle (version 1) was audited by reading only and accepted.
- The first maker of the primary bundle stopped at the derivation of the polynomials because of usage limits, and the maker was changed (§8, item 1).
- The new maker's version 1 had a correct method but counted only 9 of 24 trial cells of the main model. Version 2 changed how root windows are built and counted 17.
- The audit read the final code, reassembled from the transcript; its hash matched the code in the delivered bundle.

Production ran on 2026-12-19 on the research PC, isolated with bwrap (primary 06:16:05–06:25:14, check 06:21:46–06:30:56 JST).
- **Primary:** 548.7 s, 60 self-tests, ledger re-verification True for both models.
- **Check:** main 539.3 s, check model 10.5 s, 19 tests.

All exit codes 0. The tables were opened after their hashes had been recorded and were compared with the sealed answer.

## 5 Results

**Main model:**

| tuple (h, p_u, p_s, a, m₊, m₋) | primary | check |
|---|---:|---:|
| (2,1,0,0,1,0) black hole | 584 | 624 |
| (0,1,1,1,1,0) two light rings | 0 | 168 |
| (0,0,0,1,1,1) band of unstable circular orbits | 112 | 330 |
| (0,0,0,1,0,0) all stable | 2,388 | 2,556 |
| undecided | 1,012 | 418 |

All 3,083 cells counted by both have the same six numbers.
- Counted by the primary bundle only: 1 cell ((1, 0), w ∈ [1/40, 1/20], γ ∈ [0, 1/8]).
- Counted by the check bundle only: 595 cells; undecided in both: 417.

The check bundle probably left cell (1, 0) undecided for the same reason as the column i = 1 of the check model: the double root of M (at w = (3 − 2√2)/4 for γ = 0) lies inside the outer horizon, but the check bundle excludes simultaneous zeros of pairs outside D as well.

Reasons for undecided cells:
- **check:** 64 cells at w = 0 and 354 SIGN.
- **primary:** 64 cells at w = 0, and places where a root of M cannot be separated from the boundary of C or where P or M cannot be separated near x₊ (recorded in the table and the ledger).

**The row γ = 9/2.** γ = 9/2 is a cell boundary and belongs to both j = 35 and j = 36 as closed cells. We show j = 36, just above it (in j = 35, i = 12 and 18 are also undecided). The check bundle counted:

| cell i | range of w | type |
|---|---|---|
| 1–6 | w ≤ 7/40 | black hole |
| 9, 10 | w ∈ [9/40, 11/40] | two light rings |
| 12–16 | w ∈ [3/10, 17/40] | band of unstable circular orbits |
| ≥ 18 | w ≥ 9/20 | all stable |

Cells 7, 8, 11 and 17 are undecided. As a reference, the audit computed the roots of the discriminants at γ = 9/2 in floating point: the horizon disappears at w ≈ 0.20409, the pair of light rings at w ≈ 0.29503, and the ISCO-type and OSCO-type points merge at w ≈ 0.44608. They lie inside the undecided cells 8, 11 and 17. The first agrees with Ω_cr(9/2) ≈ 0.20 of the original paper (its Ω = ω̃G₀/M² is our w). These values are references, not claims.

**Check model γ = 0:**

| tuple | sealed answer | primary | check |
|---|---:|---:|---:|
| (2,1,0,0,1,0) | 2,432 | 2,240 | 2,368 |
| (0,1,1,1,1,0) | 448 | 64 | 448 |
| (0,0,0,1,1,1) | 576 | 320 | 576 |
| (0,0,0,1,0,0) | 320 | 320 | 320 |
| undecided | 320 | 1,152 | 384 |

The sealed answer leaves five columns undecided: i = 0 (w = 0), i = 39 and 40 (touching w = 1), 48 and 58. The check bundle left these plus column i = 1, six columns. The primary bundle left 18 columns undecided: i = 0, 29, 37–43, 45–50, 52, 53, 58. Column i = 29 (w ∈ [29/40, 3/4]) is far from any boundary; there the primary bundle could not separate a root of P from x₊ (reason in the ledger).

## 6 What we checked

- **Agreement.** No conflict in the six numbers on cells counted by both (main 3,083, check model 2,880).
- **Identity.** In every counted cell of the four tables, h = 2 ⇒ p_u − p_s = 1 and h = 0 ⇒ 0.
- **Sealed answer.** Overclaims 0 in both bundles. Before opening, we confirmed the hashes of the seal (answer c4b394bc…c4d1, script 1a8f6f6a…f44fb, zip 47b5ed32…ff8b). The comparison script (2f3a1aaf…89ae) was used as committed before any result arrived.
- **Hashes.** The SHA-256 of the six tables and ledgers received match the research PC's report.
- **Ledger.** The primary bundle's ledgers passed check.verify on the research PC (structure, accounting, replay of selected leaves).

## 7 What this shows and what it does not

**It shows:**
- that two bundles with different methods agree on every cell both counted;
- that neither bundle overclaims against the sealed answer of the check model;
- that the light-ring identity holds wherever either bundle counted;
- that the counted cells of the main model show four tuples, where they lie in the plane, and how undecided cells lie between them.

**It does not show:**
- **Locations and formulas of boundaries:** we do not locate the band boundaries and give no formula for them.
- **Completeness of tuples:** the four tuples need not be all. Undecided cells may hold others, for example where two events on band boundaries come close.
- **Meaning of undecided:** an undecided cell need not contain a boundary; the registered limits may simply not have sufficed.
- **Number of confirmations:** in the main model, 3,083 cells have a second confirmation. The 595 cells counted by the check bundle only have none; all 168 cells with two light rings are among them.
- **Reproducing decisions:** agreement of results and the ability to check the decision process later are different things. The primary ledgers let one check the tiling and the accounting but do not contain the quantities used in decisions (§8, item 5). Checking each decision requires re-running the frozen code. The check bundle has no ledger.
- **Coverage gap:** the difference in coverage cannot be attributed to method alone; interval arithmetic, subdivision limits and implementation also differ.

On physics we claim nothing about the correctness of quantum gravity, of renormalization-group improvement or the choice of scale identification, the stability of horizonless objects (stable light rings are argued to lead to nonlinear instabilities [4]), observations, rotation, or evolution in time. A counted cell is a statement, by interval arithmetic, about every (w, γ) in the cell; it is not a proof. The evidence grade remains DIAGNOSTIC_ONLY.

## 8 Record of deviations, failures and stops

1. **Change of maker.** The design gave the primary bundle to the AI that built the software. That maker stopped at the derivation of the polynomials because of usage limits (the derivation agreed with the design). The Judge replaced it with another AI that took no part in building the software (see Use of AI). The new maker received only the package zip with its bundled documents, the design and the request.
2. **Primary version 1.** The method was correct, but x-intervals were always bisected at the midpoint and root windows were accepted only by the Krawczyk test. Where the range of a moving root straddled a bisection point no window formed, and 15 of 24 trial cells of the main model were undecided. The audit asked for version 2.
3. **How the primary registration was fixed.** In version 2, the small trials repeatedly stopped because of time limits in the maker's workspace, so the following were decided while looking at the small trial:
   - lower limits (x depth 18 → 16 → 12, evaluations 2,000 → 400, cell subdivision 3 → 2 levels per direction in the main model and 5 → 4 in the check model);
   - inheritance of signs in windows, and tightening of windows.
   Parameters were thus tuned on the 24-cell pilot before REGISTRATION.md was frozen for the 4,096-cell production run (registration 44bce543…e860), without consulting the sealed answer. The trial results were not compared with the sealed answer. The design's "fix before computing" was applied as fixing before production.
4. **Registration text versus code.** The primary registration says the sign of the derivative is evaluated over the whole window; the code inherits the signs of the joined intervals. The claim is the same and the method stronger.
5. **Ledger probes.** The design asked that the ledger probes include the quantities used in decisions. The primary probes are only the cell's w and γ, so replaying the ledger replays the cell boxes and nothing more.
6. **Backend.** The design asked for trials on both stdlib and arb. The primary workspace had no python-flint, so trials ran on stdlib only, as did production.
7. **Hand-over.** The primary maker could not export files and delivered the zip as a base64 string; the SHA-256 of the zip decoded by the audit matched the maker's report. The research PC could not attach output zips to the conversation, so the Judge passed the files individually; each SHA-256 matched the research PC's report.
8. **Schedule.** The design scheduled production after work resumed on 22 December; with the Judge's approval it ran on 12/19. The research PC, by its own practice of running one bundle at a time, first held back the check bundle; by the Judge's decision the two production runs overlapped. The design set no rule on running in parallel or in sequence, and each result came from its own isolated workspace (times in §4).

## 9 Reproduction

The package will contain:
- this note, Figure 1 and its script;
- primary versions 1 and 2 (registration, code, small trials, SOFTWARE_FINDINGS) and the software used, package 0.3.2 (GeoEnclosure software 1.0);
- the primary production tables, ledgers and CLAIMS;
- the check bundle (version 1) and its production tables;
- the sealed answer, the script that made it, the comparison script and its output;
- records of design, rulings, requests, audits and the research PC.

## Use of AI

- **GeoEnclosure software:** built by ChatGPT (OpenAI) on the author's instructions.
- **Primary bundle:** built by Gemini (Google), which received only the package zip with its documents, the design and the request. The first request went to the ChatGPT conversation that built the software, which stopped at the derivation because of usage limits.
- **Check bundle:** built by Muse (Meta) without seeing the software or the primary bundle.
- **Runs on the research PC:** another ChatGPT conversation.
- **Design, audit, sealed answer, comparison and drafting:** Claude (Anthropic).
- **Reviews of the note:** review 1 by ChatGPT (OpenAI); review 2 by Muse (Meta); review 3 by Gemini (Google; from the same AI model family as the maker of the primary bundle); the check that the English and Japanese versions agree by ChatGPT (OpenAI, 6.2).

Judgement and responsibility rest with the author.

## References

The identifiers and bibliographic details were checked by the audit through searches.

1. A. Bonanno, M. Reuter, Renormalization group improved black hole spacetimes, Phys. Rev. D 62, 043008 (2000), arXiv:hep-th/0002196 (γ = 0 in §IV.F; Ω_cr(9/2) in Eq. (4.14)).
2. A. Eichhorn, A. Held, Black holes in asymptotically safe gravity and beyond, in: Regular Black Holes: Towards a New Paradigm of Gravitational Collapse (Springer, 2023), doi:10.1007/978-981-99-1596-5_5, arXiv:2212.09495.
3. A. Platania, Black holes in asymptotically safe gravity, in: Handbook of Quantum Gravity (Springer), arXiv:2302.04272.
4. P. V. P. Cunha, E. Berti, C. A. R. Herdeiro, Light-ring stability for ultracompact objects, Phys. Rev. Lett. 119, 251102 (2017), arXiv:1708.04211.
5. P. V. P. Cunha, C. A. R. Herdeiro, Stationary black holes and light rings, Phys. Rev. Lett. 124, 181101 (2020), arXiv:2003.06445.
6. A. Eichhorn, A. Held, P.-V. Johannsen, Universal signatures of singularity-resolving physics in photon rings of black holes and horizonless objects, JCAP 2023(01), 043, arXiv:2204.02429.
7. A. Urmanov, H. Chakrabarty, D. Malafarina, Observational properties of regular black holes in asymptotic safety, Eur. Phys. J. C 85 (2025), doi:10.1140/epjc/s10052-025-14377-6, arXiv:2504.12072.
8. T. Berry, A. Simpson, M. Visser, Photon spheres, ISCOs, and OSCOs: Astrophysical observables for regular black holes with asymptotically Minkowski cores, Universe 7, 2 (2021), doi:10.3390/universe7010002, arXiv:2008.13308.
