# GeoEnclosure Experiment 4-1: A Conformation Map of a Chain with Two Torsion Angles — Coupling Creates Bands with Five and Seven Minima, and the Two Bundles Agree on Every Cell That Both Count
## The first full use of the angle operations of the GeoEnclosure software package (beta 0.3.0); minima − saddles + maxima = 0 was checked on every counted cell

2026-12-15 · DAYBREAK · Version 1.0 (the English text is authoritative) · **DRAFT for review**

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. Related:
- GeoEnclosure research note doi:10.5281/zenodo.24421364
- Experiment 3-1 (the first use of the package on a problem with an unknown map) doi:10.5281/zenodo.25185387
- Experiment 2-2 (the first run of the package) doi:10.5281/zenodo.25152915

## Summary

GeoEnclosure is a way of working built from existing theory: **decide what to measure**, **enclose the values** with interval arithmetic, **read the signs**, and **sort** every region into claimed, excluded or undecided, recording each decision in a ledger. This note opens the fourth series of GeoEnclosure Experiments (molecular shape and quantum problems). No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

**Problem.** A chain with two torsion angles φ₁, φ₂ (like n-pentane) is modelled by a shape-only energy on the torus T² = (ℝ/2πℤ)²:

  V(φ) = (u/2)(1 + cos φ) + (v/2)(1 − cos 2φ) + (1/2)(1 + cos 3φ),
  E(φ₁, φ₂) = V(φ₁) + V(φ₂) − κ sin φ₁ sin φ₂,

with the three-term torsion of OPLS type (reference directions: trans at φ = π, gauche at ±π/3; the actual stationary angles and their types depend on the coefficients and the coupling), V₃ = 1, u = V₁/V₃, v = V₂/V₃. The coupling −κ sin φ₁ sin φ₂ raises the energy of opposite-sign gauche pairs (g⁺g⁻, the syn-pentane-like crowding) and lowers that of same-sign pairs. No real molecule or force field is claimed. Counts are of points on the torus T² with the two angles labelled: points related by exchanging or reversing the angles are counted separately (the bundles compute representatives and multiply by the size of their symmetry orbit). The stationary points of E on the torus are counted and classified: **minima** (stable shapes), **saddles** (transition states between shapes) and **maxima**. The plane (u, v) ∈ [−8, 8] × [−4, 4] is split into 64 × 64 closed cells. A cell is counted only if one triple (minima, saddles, maxima) holds for every (u, v) in it and every stationary point is nondegenerate; otherwise it is undecided. The main model has κ = 1/2. The answer check is κ = 0, where the two torsions are independent and the counts follow in closed form from one torsion: minima m², saddles 2m², maxima m², with m ∈ {1, 2, 3}.

**Two bundles, two methods.** Each bundle is an independent implementation together with its records (code, committed headers, ledgers or cell tables). Both bundles had the same design and no answer.
- The **primary bundle** was built with the GeoEnclosure software package (beta 0.3.0, Arb at 128 bits) through its public interface only. It represents each angle by its cosine and the sign of its sine, rewrites the energy in T = c₁ + c₂ and P = c₁c₂, isolates the stationary points at the cell centre exactly in rational arithmetic, checks each one with a two-dimensional Krawczyk test on the original equations, and excludes degenerate stationary points over the whole cell.
- The **check bundle** was written without seeing the package, the primary bundle or its documents (binary64 with outward rounding; sine and cosine of rational multiples of π from 60-digit decimal series). It counts in r = φ/π, so that no box edge has to sit at π, and excludes degenerate stationary points over the whole cell in four dimensions (c₁, c₂, u, v).

**Results** (research PC, one run each):

| | Coupled, κ = 1/2 | Independent, κ = 0 (answer check) |
|---|---:|---:|
| Counted by both | 2,862 | 3,746 |
| **Counted by both with different counts** | **0** | **0** |
| Counted by the primary bundle only | 52 | 4 |
| Counted by the check bundle only | 0 | 0 |
| Undecided in both | 1,182 | 346 |
| Time (primary search / check run, elapsed) | 15.5 s / 421 s | 13.4 s / 113 s |

**Answer check.** The closed-form counts for κ = 0 were sealed by a SHA-256 fixed before any result. The primary bundle counted all 3,750 cells whose count is constant by the closed form, all with the closed-form triple, and left undecided exactly the 346 cells that the closed-form boundary touches. The check bundle agreed on 3,746 cells and left those 346 and 4 more undecided. Neither bundle counted a boundary cell.

**What appears.** Without coupling the number of minima is 1, 4 or 9 (a product of two one-torsion counts). With coupling, cells appear whose counts no product can give: two narrow bands appear in which the number of minima is **5** (triple 5/14/9) and **7** (triple 7/11/4), each with a mirror band in which minima and maxima are exchanged (9/14/5 and 4/11/7). In these bands the numbers of minima and maxima differ, which the product rule never allows; the mirror symmetry v → −v of §6 exchanges the two, so each band comes with its partner. Whenever the number of minima is odd, the trans–trans point (π, π) is a minimum and (0, 0) is not (a short argument, §6). The bands are observations of the map, not claims; the 7-minimum line was counted by both bundles in 5 of its 31 cells and by the primary bundle alone in the other 26; odd counts produced by coupling are known for real molecules (n-pentane has eleven minima, §7).

**What this shows about the method.** As in 3-1, the decisive step was what to measure: the primary bundle measured cosines and sine signs instead of angles, so the irrational period 2π never had to be enclosed by a box. The angle operations of the package (sin, cos, atan) were used in full runs for the first time, through the public interface only, with no defect found; this experiment was also the first test of the 0.3.0 beta.

![Figure 1](figure_4_1/figure_4_1_en.png)

**Figure 1.** Conformation maps of the two-torsion model. Each small square is one of the 64 × 64 closed cells of the coefficient plane; triples are (minima/saddles/maxima). In (a) and (b) the colour shows the number of minima, with the legend in (b) common to both. (a) No coupling (κ = 0), primary bundle: 1, 4 or 9 minima. (b) Coupling (κ = 1/2), primary bundle. The lower orange band has 5 minima (5/14/9, 73 cells); the upper red row of cells has 7 minima (7/11/4, 31 cells). Each has a mirror image across v = 0 with minima and maxima exchanged: the mirror of the orange band is drawn in dark blue as 9 minima (9/14/5, 73 cells), and the mirror of the red row in light blue as 4 minima (4/11/7, 31 cells). (c) Coupling, the two bundles compared. Light grey: counted by both with the same triple; green: counted by the primary bundle only; dark grey: undecided in both. The 52 green cells are 26 in the upper red row and 26 in the lower light-blue row of (b), out of 62 cells in the two rows together; in the remaining 5 cells of each row both bundles gave the same triple. No cell was counted by both with different triples. Dark grey means undecided by the primary bundle in (a) and (b), and undecided in both bundles in (c).

## 1　Place of this note

Series 1 (co-orbital satellites), series 2 (a shallow two-bar truss) and series 3 (a cooled stirred tank) counted solutions of algebraic or transcendental systems. Series 4 turns to the shape of molecules and to quantum problems, and doubles as the test period of the GeoEnclosure software package before its release: each note uses a different part of the package at full size. 4-1 uses the angle operations and the two-dimensional Krawczyk test on a torus. Its two pitfalls were written into the design so that both bundles had to register their handling before computing: with dyadic box ends, the end 2π of the fundamental domain cannot be represented exactly; and by symmetry, stationary points sit on dyadic points such as φ = 0, where a box edge may fall.

## 2　What is measured

With cᵢ = cos φᵢ, sᵢ = sin φᵢ and g(c) = −6c² + 2vc + (3 − u)/2,

  V′(φ) = sin φ · g(cos φ),
  ∂₁E = s₁ g(c₁) − κ c₁ s₂,  ∂₂E = s₂ g(c₂) − κ s₁ c₂,
  ∂₁₁E = c₁ g(c₁) + s₁²(12c₁ − 2v) + κ s₁ s₂, and symmetrically, ∂₁₂E = −κ c₁ c₂.

E is unchanged by exchanging the two angles and by reversing both, and (0, 0), (0, π), (π, 0), (π, π) are stationary for all (u, v, κ); their Hessians are known in closed form. For one torsion, the stationary points are φ = 0, π and φ = ±arccos c for each root c of g in (−1, 1); minima and maxima alternate on the circle, so, for parameters without degenerate stationary points, the number of minima is 1 + (number of roots of g in (−1, 1)). (At a degenerate parameter such as u = 3, v = 0, where g(c) = −6c², the root c = 0 gives inflection points, not extrema.) For κ = 0 this gives the sealed answer.

**Why a single count holds for the whole cell.** If no stationary point is degenerate for any parameter in the closed cell, each stationary point moves continuously with (u, v) by the implicit function theorem, no point can appear or vanish on the compact torus, and a Hessian eigenvalue cannot change sign. The cell is connected, so the triple is constant on it. Both bundles certify exactly this before they count at the cell centre.

## 3　The two bundles

**Primary bundle.** For the search over the whole torus, each angle is the pair (cosine, sign of sine), so no partition by angular boxes that must match the period is needed; for the local check of each representative, the angle is recovered as an interval by atan and the original gradient is tested by two-dimensional Krawczyk. The symmetries split the stationary points into disjoint classes with fixed multiplicities: both sines zero (four points, Hessians in closed form over the whole cell); exactly one sine zero (only for κ = 0); equal cosines (a quadratic in c); unequal cosines. In the last class, T = c₁ + c₂, P = c₁c₂, L = 1 + P and R = s₁s₂ satisfy R² = L² − T², and up to a constant E = 2T³ − 6PT − v(T² − 2P) − DT − κR with D = (3 − u)/2; the map (φ₁, φ₂) → (T, P) is locally invertible because s₁s₂(c₁ − c₂) ≠ 0, so degeneracy is preserved. The limits of this class (c₁ = c₂ or a sine equal to zero) are not reached through it: they are separate classes whose own degeneracy is excluded by their own closed-form or enclosed tests. At the cell centre, the stationary equations reduce to one polynomial on a rational parametrisation of the circle, whose roots are isolated exactly by Bernstein coefficients and Descartes' rule in integer arithmetic. Each representative is then confirmed by a two-dimensional Krawczyk UNIQUE_ROOT test on the original gradient, with the angle recovered by atan. Degeneracy over the whole cell is excluded by enclosing the degeneracy curves of each class. The method, classifier and the six ledger headers were committed before any cell was computed.

**Check bundle.** Angles are measured as r = φ/π ∈ [0, 2), so box edges are rational in r and π never sits on an edge; sin(πr) and cos(πr) at dyadic r are computed with 60-digit decimal series and enclosed outward. The torus is split by the signs of the sines into four quadrants. Interior stationary points are counted by Krawczyk boxes; points on the quadrant boundaries (sin φᵢ = 0) are counted from closed formulas inside small regions certified to contain exactly one root. Degeneracy over the whole cell is excluded on four-dimensional boxes (c₁, c₂, u, v), with sᵢ = ±√(1 − cᵢ²), by showing that ∂₁E, ∂₂E or det H misses zero on each box.

Both bundles stop with an error, rather than recording undecided, if a counted cell gives minima − saddles + maxima ≠ 0 (the Euler characteristic of the torus). Neither stopped.

## 4　How the run came about

The audit fixed κ = 1/2 and the plane before any computation of the coupled model, choosing the range only so that the closed-form one-torsion counts 1, 2 and 3 all occur; the coupled model was not explored in advance. The closed-form answer for κ = 0 was sealed by its SHA-256. The check bundle was run in full first and its results were held sealed (only hashes recorded) until the primary bundle had finished its full run; the check bundle's archive was kept out of the public repository until then. The audit's comparison script was committed before any full result. Each full run was approved by the Judge and run once on the research PC.

## 5　Results

The table in the Summary gives the comparison. In detail, for κ = 1/2 the cells counted by both had the triples 1/2/1 (688), 4/8/4 (1,458), 9/18/9 (560), 5/14/9 (73), 9/14/5 (73), 4/11/7 (5) and 7/11/4 (5). The 52 cells counted by the primary bundle only are 4/11/7 (26) and 7/11/4 (26). In all 52 the check bundle's reason is SIGN: its four-dimensional degeneracy exclusion reached the smallest box widths (2⁻¹² in c, 2⁻¹⁰ in u and v) without excluding degeneracy. These cells lie in the thin strip between two undecided bands, so a degeneracy curve passes close by on both sides; this is a reading of the map, not a measured cause. The primary bundle's undecided cells all have the reason BOUNDARY (a degeneracy curve could not be excluded); the check bundle's are SIGN (1,225) and BUDGET (9) for κ = 1/2, and SIGN (348) and DEGENERATE (2) for κ = 0. For κ = 0 both bundles found only 1/2/1, 4/8/4 and 9/18/9, as the closed form requires.

## 6　Review and checks

- **Answer check (sealed).** As in the Summary: the primary bundle reproduced the closed form on every cell where it is constant and was undecided exactly on the cells the closed-form boundary touches.
- **Consistency with the Euler necessary condition.** minima − saddles + maxima = 0 on every counted cell of all four tables. This is a necessary condition (losing a minimum and a saddle together would keep it), and both bundles stop if it fails, so it is a built-in consistency check rather than independent evidence.
- **Mirror diagnostic (added by the audit after the results).** The audit derived E_{u,−v,κ}(φ₁, φ₂) = −E_{u,v,κ}(φ₁ + π, π − φ₂) + 2(u + 1), so v → −v exchanges minima and maxima and keeps saddles; in cells, j ↔ 63 − j. In all four tables, mirror pairs agree in status and every counted pair has minima and maxima exchanged. Neither builder was told this symmetry.
- **Odd counts.** By the two symmetries, stationary points other than (0, 0) and (π, π) come in groups of two or four, with one type within each group, so an odd number of minima requires exactly one of these two points to be a minimum. Their Hessians have equal diagonal entries 2v ∓ (u + 9)/2 and off-diagonal −κ, so H_ππ = H₀₀ + (u + 9)I. Since u > −9 on the plane, if (0, 0) is a minimum so is (π, π), and the total would be even. Hence, at nondegenerate parameters, an odd number of minima means that (π, π) is a minimum and (0, 0) is not. This explains which fixed point is a minimum; it does not prove the counts 5 or 7.
- **Ledgers.** Each full run of the primary bundle replayed its ledger and checked the cell table against it before finishing. Small runs of the primary bundle on 24 preselected cells gave byte-identical tables on the Arb and the pure-Python backends.

## 7　What this shows and does not show

It shows that two independently built bundles, with different coordinates and different arguments, gave the same triple on every cell that both counted, and that the primary bundle reproduced a sealed closed form exactly where it is constant. It shows that coupling of the two torsions creates narrow bands with 5 and 7 minima and with unequal numbers of minima and maxima.

It does not show that these counts hold for a real molecule, and odd counts produced by coupling are not new in kind: on the n-pentane surface of [2], g⁺g⁻ is not a minimum but the transition state separating the two minima g⁺x⁻ and x⁺g⁻; counting symmetric arrangements separately, the minima are TT (1), TG (4), GG (2) and GX (4), eleven in all, and torsional coupling is known to change conformer counts from the product rule [3]. Morse-theoretic counting on torsion tori has been discussed numerically [4]. In the literature we searched, we did not find a map of the numbers of minima, saddles and maxima over the torsion parameters certified cell by cell with interval arithmetic by two independent implementations; we did not check that none exists.

## 8　Record of deviations, failures and stopping points

- **Pilot cells.** The two bundles chose their 24 pilot cells independently. The audit compared the κ = 0 pilots of both bundles with the sealed answer (all counted pilot cells agreed); the builders did not see the answer.
- **Check bundle observations.** The audit noted a silent fallback in the check bundle's interval intersection routine: if two enclosures do not meet, it returns the first. The routine is called only to intersect two valid enclosures of the same quantity (g and h, each computed in two algebraically equal forms); each input contains the true value, so the fallback can lose tightness but not soundness, and it cannot be reached unless an enclosure is wrong. A redundant boundary test was also noted. Neither stopped the run; both will be passed on for the next version.
- **Software findings.** No package defect and no difference between documentation and behaviour were found; four documentation suggestions (a torus example, roots on bisection faces, the type breakdown not encoded in `roots=k`, the defining-module name of `enclose.precision`) are recorded for the next version.

## 9　Reproduction

Primary bundle: `cotaxxxx/GeoEnclosure`, branch `astra/conformation-4-1-20261215` at 2aa84cb (registration 2f3badd; package beta b744520). Check bundle, cell tables, comparison script, audit map and records: `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/conformation_4_20261214/`. The fixed entry point is the reproduction package published with this note, whose `SHA256SUMS.txt` lists every file: the check bundle archive and its SHA-256, the four cell tables, the comparison script and how to run it, the unsealed answer with its pre-registered hash, the primary bundle's full-run ledgers, and the audit's assessment of the check bundle's intersection fallback (§8).

## Use of AI

GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic). Decisions and responsibility rest with the author.

## References

[1] K. Furuta, GeoEnclosure research note, Zenodo, doi:10.5281/zenodo.24421364.
[2] D. Gruzman, A. Karton, J. M. L. Martin, Performance of ab initio and density functional methods for conformational equilibria of CnH2n+2 alkane isomers (n = 2–8), arXiv:0907.3110 (2009).
[3] J. Zheng, T. Yu, E. Papajak, I. M. Alecu, S. L. Mielke, D. G. Truhlar, Practical methods for including torsional anharmonicity in thermochemical calculations on complex molecules: the internal-coordinate multi-structural approximation, Phys. Chem. Chem. Phys. 13 (2011) 10885–10907, doi:10.1039/C0CP02644A.
[4] I. Membrillo-Solis, M. Pirashvili, L. Steinberg, J. Brodzki, J. G. Frey, Topology and geometry of molecular conformational spaces and energy landscapes, arXiv:1907.07770 (2019).
