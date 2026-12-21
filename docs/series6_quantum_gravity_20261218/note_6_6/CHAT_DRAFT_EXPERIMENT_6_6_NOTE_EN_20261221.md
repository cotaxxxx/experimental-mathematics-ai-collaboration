# GeoEnclosure Experimental Mathematics 6-6: In the Quantum-Corrected Model, Damping at the Outer Unstable Light Ring Is Slower than Schwarzschild over the Whole Parameter Domain — Signs of Oscillation, Damping and Their Ratio Examined on 4,096 Cells per Model, Then Proved after Unsealing
## Oscillation is faster, damping is slower, and their ratio is larger (for w > 0, γ ≥ 0, wherever the outer unstable light ring in the static exterior is a simple root). Each pair of separately built implementations agreed on every cell both counted. All three matched the sealed RN answer wherever they returned a tuple (the third was checked after unsealing). The rule seen in the experiment was then proved without a perturbative expansion

2026-12-21 · DAYBREAK · English version (authoritative)

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure 1.0 doi:10.5281/zenodo.25378300
- Experimental Mathematics 6-1 doi:10.5281/zenodo.25415507
- Experimental Mathematics 6-5 doi:10.5281/zenodo.25446954

## Summary

GeoEnclosure is a way of working assembled from existing theory. The steps are:
1. **Decide what to measure.**
2. **Enclose the values with interval arithmetic.**
3. **Read the signs.**
4. **Divide** the whole domain into claimed, excluded and undecided parts.
5. Record each decision in a ledger.

This note is the sixth in series 6 (candidate theories of quantum gravity). Up to 6-5 we counted geometric properties: the **numbers** of horizons, light rings and circular orbits, and the shape of the shadow. In 6-6 we move on to quantities tied to time. The evidence grade of the computational records is DIAGNOSTIC_ONLY. We keep them apart from the proposition obtained by analysis after unsealing (§10).

**Question.** After a black hole is perturbed, its ringing can be described by quasinormal modes, each with a characteristic frequency and damping rate. On the branch where the light-ring correspondence holds, with time dependence e^{−iωt}, large angular multipole number ℓ and fixed overtone number n [1],

  ω_{ℓn} ≃ (ℓ + 1/2) Ω_c − i (n + 1/2) λ.

(The leading formula in [1] uses ℓ in the real part; [5] and this note use ℓ + 1/2.) Here Ω_c is the angular velocity of the light ring, and λ is the instability of orbits leaving the light ring (the Lyapunov exponent). In the quantum-corrected model of 6-1 [4], as the strength w of the correction and the shape parameter γ vary, do Ω_c, λ and their ratio Q = Ω_c/(2λ) become larger or smaller than for Schwarzschild?

**Model.** The static, spherically symmetric spacetime of 6-1, ds² = −f dt² + f⁻¹ dr² + r² dΩ². M = 1, x = r/M.

  f(x) = 1 − 2x²/N(x),　N(x) = x³ + w(x + γ)

The plane (w, γ) ∈ [0, 8/5] × [0, 8] is divided into 64 × 64 closed cells. The edge w = 0 is Schwarzschild.

**What is counted.** In each cell we count the tuple (h, L, t, s_Ω, s_λ, s_Q).
- h: the number of horizons
- L: whether there is an unstable light ring outside the horizon (for x > 0 if there is no horizon)
- t: the number of stable light rings
- s_Ω, s_λ, s_Q: whether Ω_c, λ, Q are larger (+) or smaller (−) than the Schwarzschild values (Ω_S = λ_S = 1/(3√3), Q_S = 1/2). If there is no light ring, none.

A cell is **counted** only when it is shown that one tuple holds for every (w, γ) in the closed cell, that every root being counted is simple, and that no sign is 0.

**What was known before computing.** Writing f = 1 − 2m(x)/x, on the light ring Q² = 1/(2D) and 2 − D = 4m′ − 2xm″ (D(x) = 2f − x²f″). In the model of 6-1, 2 − D = 4x³K/N³ with K = 5wx³ + 9γwx² + w²x + 2γw²; every term of K is non-negative and 5wx³ > 0. Hence **for w > 0, Q > 1/2 at a non-degenerate unstable light ring in the static region** (equality at w = 0). For the check model, Reissner–Nordström (RN), also 2 − D = 4w/x² > 0. In the prior expectation, the signs not known before computing were the directions of oscillation and damping. The presence and number of horizons and light rings, and uniformity over each closed cell, are separate questions to be counted.

**Answer check.** RN (f = 1 − 2/x + w/x², w the squared charge) is examined on the same 4,096 cells. The audit built the answer for each cell by exact rational computation and sealed it with SHA-256 before any bundle's result.

**Three bundles.** A bundle is a separately built implementation with its records.
- **Primary bundle:** written by Codex (ChatGPT 6.2) with the public API of the component GeoEnclosure 0.6.0. It was the first production use of the new ledger format 0.5, whose *covers* are records from which the number of counted roots can be checked from the ledger alone.
- **Checker bundle:** written by Muse with its own interval arithmetic, without seeing the component.
- **Third bundle:** arrived after the two results were opened. Gemini wrote it without seeing the results, with the same component as the primary bundle (§4).

**Results** (research PC, one run each):

| | counted by primary | counted by checker | counted by both | disagreements |
|---|---:|---:|---:|---:|
| Main model | 3,345 | 3,649 | 3,345 | **0** |
| RN (check model) | 3,264 | 3,456 | 3,264 | **0** |

- Answer check: against the 3,712 cells decided by the sealed answer, both the primary bundle (3,264) and the checker bundle (3,456) made **0 errors**.
- Third bundle: counted 3,620 cells for the main model and 3,392 for RN. 0 disagreements with the two bundles, 0 errors against the sealed RN answer.
- In every cell judged to have a light ring, in all three bundles and both models, **s_Q = +**.

**What we saw.**
- In the main model, 3,669 of the 4,096 cells were counted by at least one of the three bundles. Of these, 672 cells have an outer unstable light ring (498 with a horizon, 174 without a horizon and with a stable light ring as well), and **in all of them (s_Ω, s_λ) = (+, −)**: oscillation is faster than for Schwarzschild and damping is slower. The remaining 2,997 cells have no light ring.
- For RN, while the charge is small (0 < w < w*, w* ≈ 0.8144, charge-to-mass ratio q < q* ≈ 0.9025), damping is **faster** than for Schwarzschild; for w* < w < 9/8 it is slower.
- The same direction (higher frequency, lower damping) has already been reported for the Bonanno–Reuter black hole [5]: both numerical examples for the fundamental mode at low multipoles and a 1/M² expansion in the eikonal regime on the slice γ = 9/2. Expanding our formulas for small w reproduces those first-order coefficients (§10).
- What is new in this note is a proof, without a perturbative expansion, that the Lyapunov exponent of the outer unstable light ring lies strictly below the Schwarzschild value over the whole two-parameter domain (§10). Our search found no earlier report of the same conclusion. However, the author is not a specialist in this field and the literature search was not exhaustive. We therefore make no claim of priority.

**What we found after unsealing.** During review, this rule of the main model was proved (§10). For w > 0, γ ≥ 0, if the outer unstable light ring is a simple root, then always Ω_c > Ω_S, λ < λ_S and Q > 1/2. Together with a two-corner test for root counts, the proposition fixes the correct answer for each cell of the main model (3,828 cells decided). In the 3,669 cells counted by at least one of the three bundles, every tuple reported by any bundle agrees with that answer. These are results about the light-ring formulas; we do not estimate the approximation error with respect to actual quasinormal modes.

**Figure 1.** Union of the two bundles compared under the sealing rules (0 disagreements in cells both counted). Left: main model. Right: RN. The third bundle is not in the figure (§5).

![Figure 1](figure_6_6/figure_6_6_en.png)

## 1　Where this note stands

**Light rings and quasinormal modes.** Cardoso et al. showed that, for static, spherically symmetric, asymptotically flat black holes, quasinormal modes in the eikonal limit are fixed by the angular velocity and Lyapunov exponent of the light ring [1]. Cases where this correspondence fails are also known. Konoplya and Stuchlík set out its limits [2], and Konoplya discussed cases where it does not represent the whole spectrum [9]. When a horizonless object has a stable light ring, very long-lived modes localized there appear [3]. Q ≥ 1/2 is the same as λ ≤ Ω_c, and general upper bounds on the Lyapunov exponent of static, spherically symmetric black holes have been studied [11]. Our proposition is a direct proof in one family of models, and it also covers the horizonless branch.

This note encloses the correspondence formulas themselves and claims nothing about the difference from actual quasinormal modes. For horizonless cells we assume neither the same wave boundary conditions nor the existence of the same modes, and read the results only as diagnostic quantities of the light ring. Cells with a stable light ring are marked by t ≥ 1.

**The quantum-corrected model.** The model of 6-1 extends the form of the mass function m(x) = x³/N(x) of the asymptotic-safety correction of Bonanno and Reuter [4] by two parameters, w and γ. Quasinormal modes of the Bonanno–Reuter black hole have been studied by time-domain integration, WKB, spectral methods and others [5–8]. In particular, §5 of [5] gives, from first-order WKB, the ℓ → ∞ frequency as an expansion in inverse powers of the mass M. The real part is larger than for Schwarzschild and the magnitude of the imaginary part (damping) smaller, in agreement with our signs. Our result shows that this direction holds not only in the limit of a small correction but over the whole range w > 0, γ ≥ 0. For gravitational perturbations, a report that the quantum correction raises the quality factor also exists [10].

**Relation to earlier work.** After unsealing we surveyed earlier work again (survey: ChatGPT; the audit checked the bibliography and the formulas).

| Topic | Earlier work | Position of this note |
|---|---|---|
| Metric, two parameters, disappearance of the horizon | Bonanno–Reuter [4] §IV.B (H and its discriminant), Lu–Xie [13], Experimental Mathematics 6-1 | Known. The two-parameter form is not new |
| Faster oscillation, slower damping | Figs. 1–3 and Eqs. (5.1)–(5.3) of [5] | Reported on a fixed slice. First-order coefficients agree with ours |
| Ω_c > Ω_S | General upper bound on shadow size [14] (b_c ≤ 3√3 under energy conditions) | Our proof uses no energy condition and also covers the horizonless branch |
| Q > 1/2 | Relation to strong lensing [12], general upper bound [11], expression by local matter quantities [15] | Our 2 − D = 4m′ − 2xm″ is the same combination as ρ + p_t in [15] |
| λ < λ_S | First-order expansion and numerical examples on a fixed slice [5] | Our search found no earlier work establishing this inequality throughout the stated domain without a perturbative expansion |
| Pairs of light rings without a horizon | Light-ring pairs in ultracompact objects [16]; regular black holes with two, then zero, photon spheres [17] | Context for our (0, 1, 1) band |
| RN damping | Fastest damping at q ≈ 0.726 [18] | Our w* is a different point: where damping equals Schwarzschild again |

**Reading in lensing terms.** In the strong-deflection limit, with critical impact parameter b_c and coefficient ā of the logarithmic divergence, Ω_c = 1/b_c, λ = 1/(b_c ā) and 2Q = ā [12]. The three inequalities therefore read:
- Ω_c > Ω_S ⇔ b_c < 3√3
- Q > 1/2 ⇔ ā > 1
- λ < λ_S ⇔ b_c ā > 3√3

Which way the product of the shrinking b_c and the growing ā moves is the damping question. Knowing the first two does not decide the third.

**Aims of this note:**
- Examine, in all cells, which way oscillation, damping and their ratio move away from Schwarzschild. In each counted cell, record the signs for the entire cell.
- Contrast with RN on the same plane.
- Prove after unsealing the rule seen in the experiment, and compare with the correct answer for each cell (§10).

## 2　What is measured

**Formulas.** The audit derived them from f in the design, and each maker re-derived them (no disagreement). H = N − 2x² (f = H/N). We write 𝒟 for the search region (outside the outer horizon, or x > 0 if there is no horizon) to distinguish it from the function D(x) = 2f − x²f″.

- Light ring: 2f − xf′ = 2P/N², P = x⁶ − 3x⁵ + 2wx⁴ + (2γ − 1)wx³ + w²x² + 2γw²x + γ²w². With V = f/x², V′ = −2P/(x³N²). A root where P crosses from negative to positive is a local maximum of V (unstable light ring); from positive to negative, a local minimum of V (stable light ring).
- Oscillation: Ω_c² = f/x². Ω_c² − 1/27 = G_Ω/(27x²N), G_Ω = −x⁵ + (27 − w)x³ − (54 + γw)x² + 27wx + 27γw.
- Damping: λ² = f(2f − x²f″)/(2x²) [1]. λ² − 1/27 = G_λ/(27x²N⁴), G_λ = 27H(N³ − 2x³K) − x²N⁴.
- Ratio: Q² = 1/(2D), 2 − D = 4x³K/N³.

x_c is the largest root of P in 𝒟, used when it is simple. Since V decreases at large x, this root is an unstable light ring. The light-ring ratio Q = Ω_c/(2λ) and the usual quality factor of a mode, Q_{ℓn} = Re ω/(2|Im ω|) ≃ [(ℓ + 1/2)/(n + 1/2)] Q, move in the same direction within the approximation when compared at the same ℓ, n.

**Caveat.** We count signs of the formulas of the eikonal approximation. We do not ask about actual quasinormal modes, the range where the approximation holds, or whether the model solves field equations.

**How the sealed answer was built.** The outer light ring x_c of RN is the larger root of x² − 3x + 2w = 0, and w = x(3 − x)/2. For 0 < w < 9/8, 3/2 < x_c < 3, and

  Ω_c² − 1/27 = (3 − x)(2x² + 6x − 9)/(54x³),　λ² − 1/27 = (3 − x)(2x³ + 6x² − 36x + 27)/(54x⁴).

In this range the sign of λ − λ_S can be read from the cubic C(x) = 2x³ + 6x² − 36x + 27 alone. C has a single root in this range, giving w* = 0.8144166…. Q − 1/2 has the sign of 4w/x².

The audit built the answer for each cell by exact rational computation. It left the following 6 columns, 384 cells, undecided:
- column 0, containing w = 0 (all three comparisons are equalities)
- column 32, containing w* (32/40 < w* < 33/40)
- columns 39, 40, whose closed cells on both sides contain the grid line w = 1 (double horizon)
- columns 44, 45, whose closed cells on both sides contain the grid line w = 9/8 (double light ring)

RN does not depend on γ, so the same 64 columns repeat vertically.

## 3　Three bundles

The component is the final GeoEnclosure 0.6.0 (code commit 415b7d0, final commit with documentation fixes 5e4b5b3, zip SHA-256 `b6ec8fe10672c962af8aa1131cbd7de2f325cc18704153582f3c3e8829827c0a`, 93 self-tests). Builds made during review of 0.6.0 also exist and have different self-test counts. Only this final build was used in production.

**Primary bundle (Codex, component 0.6.0, public API only, standard backend).**
- Declares the horizon polynomial H and the light-ring polynomial P as scans, and leaves a cover for each leaf (a record covering the range without gaps by pieces of fixed sign, pieces with exactly one root, and so on).
- In cells with a horizon, it requires P < 0 on the whole window of the outer horizon and starts the scan of P at the upper end of that window. At the outer horizon f′ > 0, so P < 0 always holds there, and the ledger alone shows that no light ring hides between the horizon and the upper end of the window. The horizon window referred to by the start of the scan is named by plain requirements of the rule (the signs of H at both ends, and P < 0 on the whole window). So the hole raised in the review of 0.6.0, a scan starting from a witness window (N1), does not arise in this bundle.
- t is ⌊n/2⌋ from the alternation of signs at the roots (n is the number of roots of P in 𝒟).
- Root scans use the original cell; only the evaluation of signs splits the parameter cell into 2 × 2.

**Checker bundle (Muse, own interval arithmetic, standard library only).** It finds candidates in floating point and counts roots by windows (opposite signs at the two ends and a constant sign of the derivative over the window) and by exclusion outside the windows. Cells are bisected alternately in w and γ to at most 6 levels, and counted only when every small box gives the same tuple.

**Third bundle (Gemini, component 0.6.0, public API only, standard backend, after unsealing).** It treats horizons and light rings in the same way as the primary bundle (requires P < 0 on the outer-horizon window and starts the scan of P at its upper end). Undecided cells are split up to 2 levels (4 sub-cells) and counted only when every sub-cell gives the same tuple. The column w = 0 is left undecided without splitting.

## 4　Course up to production

**Preparation:** the design was approved on 2026-12-21. The sealed answer was sealed before any result.

**Change of maker:** the primary bundle was first requested from Gemini. When handed over from a phone, the bundle text was cut off midway and Python could not be run, so Gemini stopped and reported before computing. The Judge changed the maker of the primary bundle to Codex. Nothing from Gemini's partial work was given to Codex.

**On independence (disclosure):** this Codex conversation had earlier served as the operator of the research PC and ran the checker bundle's production. Codex records that it handled only verification, test exit status, timing, hashes and row counts, and saw neither the checker bundle's code, its counting method nor its results. The Judge accepted this with disclosure. The checker bundle did not see the primary bundle.

**Production:** run on the research PC isolated by bwrap (no network).
- Checker bundle: 20 workers (main 10 s, RN 3 s).
- Primary bundle: 10 workers (main 64 s, RN 39 s), then a replay of all leaves (main 42 s, RN 28 s).
- Both reproduced their trial outputs byte for byte before production.

**Third bundle:** after the maker of the primary bundle was changed, the Judge sent Gemini the same request again, and this time the bundle could be restored. This bundle arrived after the two bundles' results were opened (12-21 18:59). Gemini was shown neither the two bundles' results nor the sealed answer. After the audit read and accepted it, it was run on the research PC under the same isolation (one process, RN 58 s, main 176 s). This bundle is not part of the comparison under the sealing rules; it is treated as an additional check after unsealing.

## 5　Results

**Main model:** in each of the 3,345 cells counted by both, the two bundles gave the same tuple. Every cell counted by the primary bundle was also counted by the checker bundle. 304 cells were counted by the checker bundle alone, and 447 were undecided by both.

| Tuple (h, L, t, s_Ω, s_λ, s_Q) | cells (union of two bundles) | reading |
|---|---:|---|
| (2, 1, 0, +, −, +) | 481 | horizon; faster oscillation, slower damping |
| (0, 1, 1, +, −, +) | 171 | no horizon, stable light ring (mark where the approximation may fail) |
| (0, 0, 0, none, none, none) | 2,997 | no light ring |

**Answer check (RN):** agreement in the 3,264 cells counted by both. 192 cells were counted by the checker bundle alone, and 640 were undecided by both.

| Tuple | cells (union of two bundles) | sealed answer |
|---|---:|---:|
| (2, 1, 0, +, +, +) | 1,792 | 1,984 |
| (2, 1, 0, +, −, +) | 320 | 384 |
| (0, 1, 1, +, −, +) | 192 | 192 |
| (0, 0, 0, none, none, none) | 1,152 | 1,152 |

Of the 3,712 cells decided by the sealed answer, the primary bundle counted 3,264, the checker bundle 3,456 and the third bundle 3,392, each with the same tuple as the sealed answer. No bundle counted a cell that the sealed answer left undecided.

**Third bundle (after unsealing):**
- Counted 3,620 cells of the main model, with 0 disagreements with the primary and checker bundles. The 3,345 cells counted by the primary bundle were counted by all three bundles.
- The 20 cells counted by the third bundle alone are 17 cells of (2, 1, 0, +, −, +) in the small-w columns (i = 3–7) and 3 cells of (0, 1, 1, +, −, +). Here too s_λ = −.
- The union of the three bundles is 3,669 cells ((2, 1, 0, +, −, +) 498, (0, 1, 1, +, −, +) 174, no light ring 2,997). 427 cells were counted by no bundle.
- For RN, the union of the three bundles equals that of the two bundles, 3,456.

**Ledger replay:** leaves are sub-cells inside cells, so the number of leaves differs from the number of cells.
- Primary bundle: in all counted leaves, main 3,345 and RN 3,264, witnesses and covers were replayed from the ledger and checked (ruled_with_witness = covered, unruled 0).
- Third bundle: all leaves were replayed. In all claimed leaves (main 4,764 of 6,033 leaves, RN 4,096 of 6,208), witnesses and covers were reproduced (unruled 0). The remaining leaves are undecided leaves.

**Reasons for undecided cells:**
- Primary bundle: of the 751 undecided cells in the main model, 460 had unresolved signs, 116 an inconclusive light-ring scan, 100 an inconclusive horizon scan, 64 touched w = 0, and 11 lacked a proof of P < 0 throughout the outer-horizon window. For RN, 832 cells were undecided.
- Checker bundle: of the 447 undecided cells in the main model, 242 failed on roots and 205 on signs. For RN, 640 cells were undecided.

Undecided cells of the main model gather in the small-w columns (where the signs approach 0) and along the borders where the tuple changes (Figure 1).

## 6　What was checked

- The primary bundle's results matched, before opening, all hashes recorded in the seal (CSVs, ledgers, replay logs).
- For the checker bundle's CSVs, no per-file hash had been recorded in the seal beforehand. We therefore checked that they match the counts in the checker bundle's own production log (main 3,649, RN 3,456). This is an agreement of counts; it does not prove that the CSVs at opening are the same files as the production output.
- The third bundle's CSVs, ledgers and logs matched the hashes reported by the research PC. The audit rebuilt per-cell results from the ledger leaves itself and confirmed agreement with the third bundle's CSVs in all 4,096 cells.
- All three bundles reproduced their trial outputs byte for byte on the research PC before production. For the two bundles using the component (primary and third), the 93 self-tests of the component were also run before production, with 0 failures.
- Floating-point preview by the audit (after unsealing, for reference): in the main model, over sample points w = 10⁻⁴ to 0.9 and γ = 0 to 8, s_λ = − at every point with an unstable light ring. Points without a light ring (for example w = 0.9, γ = 8) are not included.

## 7　What this shows and what it does not

**Shows:**
- In cells counted by both bundles, the tuples of two separately built implementations agreed. For RN they did not disagree with the sealed answer. The third implementation, developed without access to the results and received after unsealing, disagreed with neither.
- In the model of 6-1 (w > 0) and in RN (w > 0), Q > 1/2 at a non-degenerate unstable light ring in the static region (one-line formula).
- In the 672 counted cells of the main model with an outer unstable light ring, oscillation is always faster and damping always slower. For RN the damping rate crosses the Schwarzschild value at w ≈ 0.814. After unsealing, this rule of the main model was proved over the whole range w > 0 (§10).

**Does not show:**
- The values of actual quasinormal modes, or the error of the eikonal approximation. In cells with a stable light ring (171 in Figure 1, 174 in the union of three bundles) the approximation itself may fail [3].
- Monotonicity in the parameters of the presence and number of light rings, or the existence of a light ring itself. The proposition of §10 alone does not establish existence (it states the inequalities only when a light ring exists). The two-corner test of §10 addresses existence and root counts separately.
- That the model of 6-1 solves any field equations.
- Priority. Because the author is not a specialist in this field and the literature search was not exhaustive, we make no claim of priority, including for the proposition of §10. Where earlier reports exist, they take precedence.

**What we do not claim about physics:** we do not claim that the quantum correction of this model changes how real black holes ring. What we measured are the signs of given formulas.

## 8　Record of deviations, failures and stops

- The maker of the primary bundle was changed from Gemini to Codex (§4). Gemini's stop report is kept in the records.
- Codex had earlier served as operator of the research PC (§4).
- Gemini's second attempt arrived after unsealing and was treated separately as the third bundle (§4, §5). By default the third bundle replays only about 1% of leaves in production, so a replay of all leaves was run separately.
- The audit forgot to record per-file hashes of the checker bundle's result CSVs in the seal (only the hash of the whole zip). The count check in §6 provided a partial cross-check; it could not establish file identity. From now on each CSV will be recorded.
- At the draft stage the audit wrote that w = 1 and 9/8 for RN were "kept away from cell boundaries". In fact these two are grid lines themselves, and the closed cells on both sides were left undecided (corrected in §2). This was found in review.

## 9　Reproduction

The research repository `docs/series6_quantum_gravity_20261218/` holds:
- Design: `DESIGN_EXPERIMENT_6_6_20261221.md`
- Seal: `CHAT_SEAL_EXPERIMENT_6_6_20261221.md`
- Audit records: `CHAT_AUDIT_*_6_6_*`
- Record of the third bundle: `RECORD_EXPERIMENT_6_6_GEMINI_THIRD_20261221.md`
- Record of the review and the analysis after unsealing: `CHAT_AUDIT_REVIEW_6_6_JA_20261221.md`
- Results: `result_6_6/` (cell tables of the three bundles, the sealed answer and its script, comparison scripts and outputs)

The comparison script is kept in its original form, which contains absolute paths of the work machine, together with its hash. The public package will also include a version that uses relative paths. The reproduction package will contain all three bundles and their production outputs.

## 10　What we found after unsealing

This section is analysis done after the production runs of the three bundles and the sealed answer were all fixed. Read it apart from both the prior design and the sealed RN answer.

**Proposition** (shown by the reviewer ChatGPT in a review after unsealing; checked line by line by the audit). Let w > 0, γ ≥ 0, N = x³ + w(x + γ), f = 1 − 2x²/N, V = f/x². Suppose that in 𝒟 (outside the outer horizon, or x > 0 if there is no horizon; in either case the static region where f > 0 on 𝒟) the largest zero x_c of V′ exists and is simple. Then

  Ω_c > 1/(3√3),　0 < λ < 1/(3√3),　Q > 1/2.

**Proof.**
1. V′ is negative at large x, so at the simple zero x_c, V″(x_c) < 0. Since V″(x_c) = −D(x_c)/x_c⁴, D(x_c) > 0.
2. From here x = x_c, and set a = w/x², b = wγ/x³, S = 1 + a + b, T = 3 + a. The light-ring equation P = N² − x³N′ = 0 is the same as xS² = T.
3. **Oscillation.** From 3S² − T = 5a + 6b + 3(a + b)² > 0, x_c < 3. Outside the largest root V′ < 0, and N(3) > 27, so Ω_c² = V(x_c) > V(3) = 1/9 − 2/N(3) > 1/27. Neither the presence of a horizon nor the position of an inner stable light ring is assumed.
4. **Damping.** Set A = 1 − a − 2b, B = 1 − 2a − 5b − a²/3 − ab. Substituting N = x³S and xS² = T gives f = A/T and D = 6B/(ST). Since x_c lies in the static region, f(x_c) > 0, so A > 0. By step 1, D > 0, so B > 0. Then

  27λ² = 27 fD/(2x²) = (3/T)⁴ · A B S³.

   The sum of the five positive numbers A, B, S, S, S is A + B + 3S = 5 − 4b − a²/3 − ab < 5. By the inequality of arithmetic and geometric means, A B S³ ≤ [(A + B + 3S)/5]⁵ < 1. Moreover T > 3, so 0 < 27λ² < 1.
5. **Ratio.** From Ω_c > Ω_S = λ_S > λ > 0, Q > 1/2.

The proof depends neither on the grid width nor on upper limits of w, γ. The audit checked the identities of steps 2–4 exactly at 300 randomly chosen rational points (w, γ, x). A floating-point check on the light ring (963 points) also found no counterexample. The formulas of the proposition were further checked by Claude Code and Gemini with SymPy and by Muse with exact rational computation; all agreed. The short proof of §2 (2 − D > 0) is kept because it also applies to RN.

**Correct answer for each cell (main model).** The reviewer further showed the following.
- The horizon equation H = 0 is the same as J(x) = x + w/x + wγ/x² = 2. The light-ring equation P = 0 is the same as F(x) = N²/(x³(3x² + w)) = 1.
- Both J and F have exactly one local minimum on x > 0: J″ > 0, and x F′/F = 3B/(ST) with B strictly increasing in x.
- Both J and F increase in each of w and γ: ∂_w F = N(wγ + 6γx² + wx + 5x³)/(x³(w + 3x²)²) > 0, ∂_γ F = 2wN/(x³(w + 3x²)) > 0.
- Hence, if at the lower-left and upper-right corners of a closed cell each equation has the same number of positive roots and no double root, the same holds over the whole cell.
- The pairs of root counts of the two equations reduce to three types: horizon 2 and light-ring equation 2 ((2, 1, 0, +, −, +)), 0 and 2 ((0, 1, 1, +, −, +)), 0 and 0 (no light ring). The signs are fixed by the proposition.

The numbers of positive roots of the polynomials at the grid points were counted in three ways: the reviewer's rational Sturm sequences, the audit's own Sturm sequences (the reviewer's script was not run), and the real-root computation in SymPy by the second reviewer, Claude Code. All three gave the same numbers, and the same single corner with a double root (w = 1, γ = 0). The second reviewer also checked each formula of the proposition and of the two-corner argument with SymPy.

| Main model | union of two bundles | union of three bundles | correct answer |
|---|---:|---:|---:|
| (2, 1, 0, +, −, +) | 481 | 498 | 644 |
| (0, 1, 1, +, −, +) | 171 | 174 | 187 |
| no light ring | 2,997 | 2,997 | 2,997 |
| counted / decided in total | 3,649 | 3,669 | **3,828** |
| undecided | 447 | 427 | **268** |

In the 3,669 cells counted by at least one of the three bundles, every tuple reported by any bundle agrees with the correct answer (0 errors).
- The 268 cells undecided in the correct answer are the 64 cells containing w = 0 and 204 cells that contain a double root or whose lower-left and upper-right corners give different tuples. The latter are not uniform over the cell and cannot be counted under the rules.
- The 159 cells by which the union of three bundles falls short of the correct answer are undecided because the implementations' enclosures were not tight enough. 144 of them lie in the small-w columns (i = 1–8).

**Expansion for small w (comparison with earlier work).** With γ fixed and w → 0⁺,

  x_c = 3 − (5 + 2γ)w/9 + O(w²),　Ω_c/Ω_S = 1 + (3 + γ)w/27 + O(w²),　λ/λ_S = 1 − 2(1 + γ)w/27 + O(w²),　Q/Q_S = 1 + (5 + 3γ)w/27 + O(w²).

dx_c/dw follows by hand from implicit differentiation of P (∂P/∂x = 243 and ∂P/∂w = 135 + 54γ, both at x = 3, w = 0). The audit also checked the four coefficients by numerical differences at γ = 0, 3, 9/2, 8. The Bonanno–Reuter metric of [5] corresponds to γ = 9/2, w = 118/(15πM²) here. The coefficients of 1/(πM²) are then −1652/135 for x_c, 59/27 for Ω_c/Ω_S and −1298/405 for λ/λ_S, in agreement with Eqs. (5.1)–(5.3) of [5]. The first-order terms tell only the direction when the correction is switched on. That the direction does not reverse at finite correction is what the proposition shows.

**How to read this.** The experiment found the rule, and the analysis after unsealing proved it. Together, the proposition and the two-corner test fixed the correct answer for the main model, so the cells counted by at least one of the three bundles could be checked afterwards. This check is not, however, an answer check under the sealing rules. Also, the reviewer is of the same OpenAI family as the primary bundle, so this check is not treated as a fourth blind bundle.

## Use of AI

- Audit, design, sealed answer, comparison and drafting of this note: Claude (Anthropic)
- Primary bundle: Codex (OpenAI, ChatGPT 6.2)
- Checker bundle: Muse (Meta)
- Operation of the research PC: ChatGPT (OpenAI)
- The stopped attempt at the primary bundle, and the third bundle: Gemini (Google)
- Review of the Japanese draft, derivation of the proposition and the per-cell answer of §10, and survey of earlier work after unsealing: ChatGPT (OpenAI)
- Second review of the Japanese draft and check of §10: Claude Code (Anthropic)
- Check of the formulas of §10: Muse (Meta), Gemini (Google)
- Judgements and rulings: the author

## References

[1] V. Cardoso, A. S. Miranda, E. Berti, H. Witek, V. T. Zanchin, Geodesic stability, Lyapunov exponents, and quasinormal modes, Phys. Rev. D 79, 064016 (2009).
[2] R. A. Konoplya, Z. Stuchlík, Are eikonal quasinormal modes linked to the unstable circular null geodesics?, Phys. Lett. B 771, 597–602 (2017).
[3] V. Cardoso, L. C. B. Crispino, C. F. B. Macedo, H. Okawa, P. Pani, Light rings as observational evidence for event horizons: long-lived modes, ergoregions and nonlinear instabilities of ultracompact objects, Phys. Rev. D 90, 044069 (2014).
[4] A. Bonanno, M. Reuter, Renormalization group improved black hole spacetimes, Phys. Rev. D 62, 043008 (2000).
[5] R. A. Konoplya, A. F. Zinhailo, J. Kunz, Z. Stuchlík, A. Zhidenko, Quasinormal ringing of regular black holes in asymptotically safe gravity: the importance of overtones, JCAP 10 (2022) 091, arXiv:2206.14714.
[6] Á. Rincón, G. Panotopoulos, Quasinormal modes of an improved Schwarzschild black hole, Phys. Dark Univ. 30, 100639 (2020), arXiv:2006.11889.
[7] S. V. Bolokhov, M. Skvortsova, Gravitational quasinormal modes and grey-body factors of Bonanno–Reuter regular black holes, Int. J. Gravit. Theor. Phys. 1(1) (2025), doi:10.53941/ijgtp.2025.100003, arXiv:2507.07196.
[8] D. Batic, D. Dutykh, F. Scardigli, Quasinormal modes of Bonanno–Reuter black holes via the spectral method, Phys. Rev. D 114, 024023 (2026), arXiv:2607.10199.
[9] R. A. Konoplya, Further clarification on quasinormal modes/circular null geodesics correspondence, Phys. Lett. B 838, 137674 (2023).
[10] B. C. Lütfüoğlu, Quasinormal modes and gray-body factors for gravitational perturbations in asymptotically safe gravity, arXiv:2505.06966.
[11] E. Gallo, T. Mädler, Bounds for Lyapunov exponent of circular light orbits in black holes, Eur. Phys. J. C (2025), doi:10.1140/epjc/s10052-025-14046-8, arXiv:2412.10328.
[12] I. Zh. Stefanov, S. S. Yazadjiev, G. G. Gyulchev, Connection between black-hole quasinormal modes and lensing in the strong deflection limit, Phys. Rev. Lett. 104, 251103 (2010), arXiv:1003.1609.
[13] X. Lu, Y. Xie, Weak and strong deflection gravitational lensing by a renormalization group improved Schwarzschild black hole, Eur. Phys. J. C 79, 1016 (2019).
[14] R.-Q. Yang, H. Lü, Universal bounds on the size of a black hole, Eur. Phys. J. C 80, 949 (2020), arXiv:2001.00027.
[15] T. Igata, Deflection angle in the strong deflection limit: a perspective from local geometrical invariants and matter distributions, arXiv:2503.02320.
[16] P. V. P. Cunha, E. Berti, C. A. R. Herdeiro, Light-ring stability for ultracompact objects, Phys. Rev. Lett. 119, 251102 (2017), arXiv:1708.04211.
[17] A. Eichhorn, A. Held, P.-V. Johannsen, Universal signatures of singularity-resolving physics in photon rings of black holes and horizonless objects, JCAP 01 (2023) 043, arXiv:2204.02429.
[18] S. Hod, The Reissner–Nordström black hole with the fastest relaxation rate, Eur. Phys. J. C 78, 935 (2018), arXiv:1812.01014.
