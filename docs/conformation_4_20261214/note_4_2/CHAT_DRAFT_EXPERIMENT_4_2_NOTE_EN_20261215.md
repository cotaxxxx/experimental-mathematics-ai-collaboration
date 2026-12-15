# GeoEnclosure Experiment 4-2: An Entanglement Map of Two Qubits with Coloured Noise — Two Independent Bundles Agree on All 8,192 Cells, Undecided Ones Included, and Match the Boundary Formulas of Both Models
## Every state on 96 % of the plane sorted into not entangled, entangled, or CHSH-violating by polynomial signs alone, only the cells a boundary crosses left undecided — with the GeoEnclosure software package 0.3.2 on both of its backends

2026-12-15 · DAYBREAK · Version 1.0 (the English text is authoritative) · **DRAFT for review**

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 4-1 (the first note of series 4) doi:10.5281/zenodo.25210756
- Experiment 3-1 doi:10.5281/zenodo.25185387

## Summary

GeoEnclosure is a way of working built from existing theory: **decide what to measure**, **enclose the values** with interval arithmetic, **read the signs**, and **sort** every region into claimed, excluded or undecided, recording each decision in a ledger. This note is the second of the fourth series of GeoEnclosure Experiments (molecular shape and quantum problems). No count or class is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

**Problem.** Two qubits A and B. The maximally entangled state |Φ⁺⟩ = (|00⟩ + |11⟩)/√2 is mixed with noise:

  ρ(p, q) = p |Φ⁺⟩⟨Φ⁺| + (1 − p) [ q N + (1 − q) I/4 ],

where p is the weight of |Φ⁺⟩ and q the share of coloured noise N within the noise (the rest is white noise I/4). For all p, q ∈ [0, 1] this is a state. The **main model** has N = |+⟩⟨+| ⊗ |0⟩⟨0|, a product state pointing along x on A and along z on B, with |+⟩ = (|0⟩ + |1⟩)/√2; its matrix is not of X form, and no closed form for its boundaries was derived before the runs: the map was made without one. Closed forms were derived after the runs, in review (§6). The **answer check** has N = |01⟩⟨01|; it is an X state, and every boundary is known in closed form. At q = 0 both are the Werner family: entangled if and only if p > 1/3, CHSH-violating if and only if p > 1/√2 [1, 2]. No real device or noise level is claimed.

Each state is sorted into three classes: **SEP** (not entangled), **ENT** (entangled but not violating the CHSH Bell inequality) and **BELL** (violating CHSH, hence entangled). The plane (p, q) ∈ [0, 1]² is split into 64 × 64 closed cells. A cell is counted only if one class holds for every (p, q) in it, shown with strict signs; otherwise it is undecided.

**What is measured.** For two qubits, a state is entangled if and only if its partial transpose is not positive [3, 4], and a two-qubit state is separable if and only if det ρ^{T_B} ≥ 0 ([6], Proposition 1, Eq. (2)); so it is entangled if and only if det ρ^{T_B} < 0 (the partial transpose has at most one negative eigenvalue [5]). A state violates CHSH if and only if λ₁ + λ₂ > 1, where λ₁ ≥ λ₂ ≥ λ₃ are the eigenvalues of U = TᵀT and T_{kl} = Tr[ρ σ_k ⊗ σ_l] [2]. Writing s = Tr U − 1, this is λ₃ < s, that is, **W = U − sI is not positive semidefinite**, that is, some principal minor of W is negative; W positive definite (its three leading minors positive) shows no violation. So every decision is the strict sign of a polynomial in p and q: no eigenvalue is computed and no Krawczyk test is needed.

**Two bundles, two methods.** Each bundle is an independent implementation together with its records (code, committed headers, ledgers or cell tables). Both bundles had the same design and no answer.
- The **primary bundle** was built with the GeoEnclosure software package (0.3.2) through its public interface only, and its full run was made on **both backends** (the pure-Python standard-library backend and the Arb backend). It factored det ρ^{T_B} and the seven principal minors of W by hand into short exact expressions (the audit checked each one symbolically against the matrices), encloses them on boxes, and bisects a cell up to depth 14.
- The **check bundle** was written without seeing the package, the primary bundle or its documents. It expands the same polynomials mechanically into exact rational coefficients and encloses them on boxes by both Bernstein coefficients and a monomial bound, intersected; all arithmetic is exact rational.

**Results** (research PC, one run each):

| | Main, N = \|+0⟩⟨+0\| | Answer check, N = \|01⟩⟨01\| |
|---|---:|---:|
| Counted by both | 3,938 | 3,943 |
| **Counted by both with different classes** | **0** | **0** |
| Counted by one bundle only | 0 | 0 |
| Undecided in both | 158 | 153 |
| SEP / ENT / BELL | 925 / 1,630 / 1,383 | 1,278 / 1,513 / 1,152 |
| Time (primary `cover.run`, standard-library / Arb; check run) | 3.6 s / 3.1 s; 28.2 s | 2.9 s / 2.5 s; 32.7 s |

**The two bundles gave the same status and the same class on every one of the 8,192 cells** (7,881 counted, 311 undecided). The primary bundle's two backends gave byte-identical cell tables.

**The whole plane, not samples.** Each counted cell is a statement about every state in it, infinitely many, not about sample points. The class of every state is shown on 96.1 % of the plane for the main model (3,938 cells) and 96.3 % for the check model (3,943 cells). The remaining cells are not a gap left by chance: they are the cells a boundary crosses. In the main model the audit found, inside each of the 158 undecided cells, two points with different classes, in exact rational arithmetic (§6); in the check model they coincide exactly with the cells the sealed closed form says a boundary touches. A closed form, once found, covers a plane at once, but whether one exists is not known in advance; a floating-point plot covers any family but only at its sample points. The main model's map was made without knowing its boundaries. After the runs, in review, a reviewer on the primary builder's side derived closed forms of both (§6); checked against them, every counted cell has the right class and the 158 undecided cells are exactly the cells a boundary crosses (85 for entanglement, 73 for CHSH). Unlike the check model's answer, this check was not sealed: the formulas were found after the results.

**Answer check.** The closed-form answer for the check model was computed by the audit cell by cell with exact rational bounds and sealed by a SHA-256 fixed before any result. Both bundles reproduced it on all 4,096 cells: every cell where the class is constant was counted with the right class, and exactly the 153 cells that a boundary touches were left undecided.

**What appears (a by-product of the exploration).** In the check model the CHSH boundary is the line p = 1/√2 for every q, and coloured noise only bends the entanglement boundary (Figure 1a). In the main model, noise pointing along x on A and z on B moves **both** boundaries towards smaller p (Figure 1b): at q = 1 every p > 0 is entangled (det ρ^{T_B} = −p³/16), and on that edge the CHSH threshold falls from 1/√2 ≈ 0.707 to 0.567 (the root of 5p³ − 2p² − 4p + 2 = 0 in (1/2, 1/√2)). Over the plane, the main model has 353 fewer SEP cells and 231 more BELL cells than the check model. The product state |+0⟩ has the classical correlation ⟨σ_x ⊗ σ_z⟩ = 1, which enters T in a direction where |Φ⁺⟩ has none; the largest eigenvalue of U grows, and so does λ₁ + λ₂. These are observations of the map; the edge values come from the boundary formulas found after the runs (§6), not from cell claims. The effect itself is known in kind: coloured noise can make CHSH violation more robust than white noise [9], and for Bell mixtures with product noise whose factor is pure, every positive weight is entangled [10] (our edge q = 1). Because CHSH depends only on T, the main model's CHSH boundary at each q is that of a Bell mixture with the product noise of the same correlation tensor (Bloch vectors of length √q along x on A and along z on B), a case of [10] (Proposition 4).

**What this shows about the method.** The decisive step was again what to measure: one determinant for entanglement and the principal minors of one shifted matrix for CHSH turned both questions into signs of polynomials, so the map needs no eigenvalue, no root and no Krawczyk test. The map did not need the boundaries to be known: they were found afterwards, and agreed with it on every cell. This is the simplest use of the package, and its two backends agreed byte for byte at full size.

![Figure 1](figure_4_2/figure_4_2_en.png)

**Figure 1.** Entanglement maps of two qubits with coloured noise, from the primary bundle; the check bundle's tables are identical on every cell. Each small square is one of the 64 × 64 closed cells of the plane (p, q). Light blue: not entangled (SEP); orange: entangled without CHSH violation (ENT); red: CHSH-violating (BELL); dark grey: undecided. (a) Answer check, noise |01⟩. The white dashed lines are the closed-form boundaries, 4p² = (1 − p)²(1 + 3q)(1 − q) for entanglement and p = 1/√2 for CHSH; every undecided cell is one that a boundary touches. (b) Main model, noise |+0⟩. Both boundaries move to smaller p as the coloured noise grows. The white dotted lines are the boundary formulas derived after the runs (§6), 4x(x + q) = (1 − q)(1 + 3q) with x = p/(1 − p) for entanglement and 1 − 2p² = q(1 − p)√(1 − p²) for CHSH; every undecided cell is one that a boundary crosses. On the bottom edge q = 0 both models are the Werner family, with boundaries at p = 1/3 and 1/√2 (ticks).

## 1　Place of this note

Series 4 turns to the shape of molecules and to quantum problems, and doubles as the test period of the GeoEnclosure software package before its release. 4-1 used the angle operations and the two-dimensional Krawczyk test. 4-2 uses the package in its simplest way: polynomial signs on boxes, with no root counting. Like every note of the series, it is an example of a method for exploring a whole parameter space, not a study aimed at a physical result; what the map shows along the way is a by-product, which may turn out to be known or new. By-products arise readily for two reasons: the whole plane is surveyed, so corners that a focused study would not visit are covered too, and the questions are posed from outside the specialty, so choices a specialist would not make are tried as well. On the day of this run, an external software review of the 0.3.0 beta found five defects (the most serious: a fraction built from fixed-width integers could overflow inside the package, so an enclosure could miss the true value); they were fixed in 0.3.1 and two further cases in 0.3.2, and this note is the first full run with 0.3.2. Neither bundle in this note passes such integers, and the published runs before it did not either (§8).

## 2　What is measured

**Entanglement.** By the Peres–Horodecki criterion, a two-qubit state is entangled if and only if ρ^{T_B} has a negative eigenvalue [3, 4]; for two qubits it has at most one [5], and a two-qubit state is separable if and only if det ρ^{T_B} ≥ 0 ([6], Proposition 1, Eq. (2)), so entanglement is equivalent to det ρ^{T_B} < 0. SEP on a cell is shown by det ρ^{T_B} > 0 on the whole cell. With r = 1 − p, h = 1 − q, d = rh, t = rq,

  det ρ^{T_B} = (d + 2p)² (G − L) / 256,  G = r² h (1 + 3q),

with L = 4p(1 − d) in the main model and L = 4p² in the check model.

**CHSH.** The maximal CHSH value of a two-qubit state is 2√(λ₁ + λ₂) [2]. With s = Tr U − 1, λ₁ + λ₂ = Tr U − λ₃ > 1 is λ₃ < s, i.e. W = U − sI is not positive semidefinite, i.e. some of its seven principal minors is negative. For both models W has the form

  W = [[u, 0, v], [0, u, 0], [v, 0, w]],  w = 1 − 2p²,

with u = w − t², v = pt in the main model and u = 1 − p² − (p − t)², v = 0 in the check model; its principal minors are u, u, w, u², uw − v², uw and u(uw − v²). A cell is ENT if det ρ^{T_B} < 0 and u, u², u(uw − v²) > 0 on the whole cell, BELL if det ρ^{T_B} < 0 and one principal minor is negative on the whole cell. (These closed forms are the primary bundle's hand factorisation; the check bundle computed the same quantities from the matrices.)

**A built-in check.** A separable state cannot violate CHSH. Both bundles stop with an error, rather than recording undecided, if a box shows det ρ^{T_B} > 0 together with a negative principal minor. Neither stopped.

## 3　The two bundles

**Primary bundle.** For each cell, the eight quantities (det ρ^{T_B} and the seven principal minors) are enclosed with the package's interval operations in the registered order, and their signs are read. If no class is shown, the longer side (p on ties) is halved, depth first, up to depth 14 and at most 511 box tests per cell; if two children give different classes, the cell is undecided. The ledger records the eight enclosures on the whole cell for replay; the inner search is recorded separately. The method and the ledger headers (4 full-run headers and 96 pilot headers, in 8 files) were committed first (7b67b98), then the classifier (f0645b6) and the pilot records (9b0b3ef), all before the full run.

**Check bundle.** The determinant is expanded by permutations and the minors by direct products into exact rational polynomials. On each box, both a Bernstein enclosure and a monomial enclosure (each monomial is increasing in p, q ≥ 0) are computed and intersected; an empty intersection stops the run. Cells are bisected in both axes up to depth 12, with at most 20,000 boxes per cell.

## 4　How the run came about

The audit fixed the models and the plane before any computation, after a floating-point preview showed three regions in both models. The closed-form answer for the check model was sealed by its SHA-256 (and the script that made it by its own). The check bundle's archive was fixed by its SHA-256 before the primary bundle's full run, and the full run of the check bundle used that same archive. The primary bundle was run in full first and the check bundle after it; the check bundle's archive and the sealed answer were kept out of the public repository until both had finished. The audit's comparison script was committed before any full result. Each full run was approved by the Judge and run once on the research PC.

## 5　Results

The table in the Summary gives the comparison; the classes on the cells counted by both are listed there. The primary bundle's undecided cells all have the reason DEPTH (no class shown at depth 14); the check bundle's are SIGN (no class shown at its smallest box). On the bottom row q = 0 the cells containing p = 1/3 (i = 21) and p = 1/√2 (i = 45) are undecided in both models and both bundles, as the Werner boundaries require, and so is the corner cell containing (p, q) = (0, 1), where the state is the product |+0⟩ or |01⟩ itself, det ρ^{T_B} = 0 and λ₁ + λ₂ = 1. The primary bundle's `cover.run` (search, ledger writing and structure check) took 2.5–3.6 s per model and backend (19.5 s for the whole process of all four, including replay); the check bundle took 28–33 s per model.

## 6　Review and checks

- **Answer check (sealed).** As in the Summary: both bundles reproduced the sealed closed form on every cell of the check model.
- **Two backends.** The primary bundle's standard-library and Arb runs gave byte-identical cell tables and search traces for both models.
- **Formulas.** The audit rebuilt det ρ^{T_B}, T, W and all seven principal minors from the density matrices symbolically and found them equal to the primary bundle's factorised expressions for both models.
- **Undecided cells of the main model.** For each of the 158 undecided cells, the audit evaluated the factorised expressions at the 17 × 17 rational points of a grid on the closed cell in exact rational arithmetic and found at least two classes in every one, so a boundary passes through each. The same evaluation at the centre of every counted cell agreed with the bundles' class.
- **Built-in check.** No box showed det ρ^{T_B} > 0 with a negative principal minor.
- **Ledgers.** Each full run of the primary bundle replayed all eight observations on every leaf (131,072 observations, all INTERVAL_MATCH) and checked the cell table against the ledger before finishing. This replays the recorded observations; it does not rerun the classifier or the inner search.
- **Boundary formulas of the main model (after the runs).** In review after the runs, a reviewer on the primary builder's side derived closed forms of both boundaries of the main model; the audit checked them symbolically. With x = p/(1 − p), G − L = (1 − p)²[(1 − q)(1 + 3q) − 4x(x + q)], so the state is entangled if and only if p > p_E(q) = (√(1 + 2q − 2q²) − q)/(2 + √(1 + 2q − 2q²) − q), which falls from 1/3 at q = 0 to 0 at q = 1. For CHSH, uw − v² = (1 − 2p²)² − (1 − p²)(1 − p)²q²; W fails to be positive semidefinite exactly when u < 0 or uw − v² < 0. If w < 0, then u < 0; if w ≥ 0, uw − v² < 0 is w < t√(1 − p²), and u < 0 (that is, w < t²) implies it because t ≤ √(1 − p²). So the state violates CHSH if and only if 1 − 2p² < q(1 − p)√(1 − p²). At q = 1 the threshold is the root 0.567307… of 5p³ − 2p² − 4p + 2 = 0 in (1/2, 1/√2). Checked against these formulas, every counted cell of the main model has the right class, and the 158 undecided cells are exactly those a boundary crosses: 85 by the entanglement boundary, 73 by the CHSH boundary, none by both (the reviewer by integer arithmetic on the 65 grid lines, the audit by the exact rational points above). This check is not sealed: the formulas were found after the results were known.

## 7　What this shows and does not show

It shows that two independently built bundles, with different expansions of the same quantities and different subdivision rules, gave the same class on every cell of both models; that the primary bundle's two backends agreed byte for byte; and that both bundles reproduced a sealed closed form on every cell of the check model; and that the main model's map matches its boundary formulas, found after the runs, on every cell, undecided cells included. It shows that, in this family, coloured noise of product form pointing along x on A and z on B enlarges both the entangled and the CHSH-violating regions compared with noise of the same weight pointing along z on both — an instance of an effect known in kind [9, 10].

It does not show a new physical effect. Mixtures of an entangled state with product-state ("coloured") noise have been studied for their local-hidden-variable models [7]; closed forms of entanglement and CHSH violation for X states are known [8]; coloured noise has been shown to make CHSH violation far more robust than white noise, including a two-parameter mixture of coloured and white noise [9]; and the entanglement and CHSH thresholds of Bell mixtures with X-form noise and with general product noise have been derived [10]. The main model here mixes a product state with white noise, so its noise is neither of X form nor a product, and in the literature we searched we did not find this two-parameter family treated as such; Its boundaries have short closed forms (§6), found only after the runs, and its CHSH boundary also follows from the product-noise case of [10] because CHSH depends only on T. What is new is only the way the map was made and checked: without knowing the boundaries, cell by cell with interval arithmetic, by two independent implementations that agree on every cell, reproduce a sealed closed form on every cell of the check model, and match the main model's boundary formulas found afterwards. We did not check that no such map exists. Nothing is claimed about real devices.

## 8　Record of deviations, failures and stopping points

- **Design erratum.** The design said that ρ(p, q) is positive definite for all p, q; the correct word is positive semidefinite (at p = 1 it is a rank-one projector). The primary builder pointed this out; it does not affect any decision.
- **Package version.** The external software review of 0.3.0 (§1) led to 0.3.1 and 0.3.2 on the same day; of the defects found, the only one that can make an enclosure miss the true value is the overflow, which requires fractions with fixed-width integer parts; neither bundle here nor any earlier published run uses them (the audit checked the earlier runs' code). The others concern input checks, file output, error types, restoring saved objects and documentation, and touch no cell decision.
- **Check bundle.** The interval intersection now stops on an empty result, as requested after 4-1.
- **Software findings.** No package defect and no difference between documentation and behaviour were found in this run.

## 9　Reproduction

Primary bundle: `cotaxxxx/GeoEnclosure`, branch `astra/entanglement-4-2-20261215` at 9b0b3ef (registration 7b67b98, classifier f0645b6; package 0.3.2 at 10bfc1e). Check bundle, cell tables, sealed answer and its script, comparison script and records: `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/conformation_4_20261214/`. The fixed entry point is the reproduction package published with this note, whose `SHA256SUMS.txt` lists every file.

## Use of AI

GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; external software review of the package by Codex (OpenAI); check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic); reviews of the note by Muse (Meta), Claude Code (Anthropic) and Codex (OpenAI), the last also deriving, after the runs, the boundary formulas of the main model reported in §6. Decisions and responsibility rest with the author.

## References

[1] R. F. Werner, Quantum states with Einstein-Podolsky-Rosen correlations admitting a hidden-variable model, Phys. Rev. A 40, 4277 (1989), doi:10.1103/PhysRevA.40.4277.
[2] R. Horodecki, P. Horodecki, M. Horodecki, Violating Bell inequality by mixed spin-1/2 states: necessary and sufficient condition, Phys. Lett. A (1995), doi:10.1016/0375-9601(95)00214-N.
[3] A. Peres, Separability criterion for density matrices, arXiv:quant-ph/9604005 (1996).
[4] M. Horodecki, P. Horodecki, R. Horodecki, Separability of mixed states: necessary and sufficient conditions, arXiv:quant-ph/9605038 (1996).
[5] A. Sanpera, R. Tarrach, G. Vidal, Local description of quantum inseparability, Phys. Rev. A 58, 826 (1998), doi:10.1103/PhysRevA.58.826, arXiv:quant-ph/9801024.
[6] R. Augusiak, M. Demianowicz, P. Horodecki, Universal observable detecting all two-qubit entanglement and determinant based separability tests, arXiv:quant-ph/0604109.
[7] M. C. Tran, W. Laskowski, T. Paterek, Werner gap in presence of simple coloured noise, arXiv:1403.1367 (2014), doi:10.1088/1751-8113/47/42/424025.
[8] M.-L. Hu, Relations between entanglement, Bell-inequality violation and teleportation fidelity for the two-qubit X states, arXiv:1202.0157.
[9] I. S. Dotsenko, V. G. Voronov, Robustness of noise-present Bell's inequality violation by entangled state, arXiv:0807.0126.
[10] X. D. Trinh, Operational thresholds of Bell mixtures with complex X noise, arXiv:2608.17609 (2026).
