# GeoEnclosure Worked Example 5: Two Outside, but One on a Single Line
## Recounting the turning points of light inside and outside the shadow of a Kerr black hole, over the whole spin range 0 ≤ a < 1

2026-12-10 · DAYBREAK · Version 1.0 · English translation; the Japanese text is the original.

Author: Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043.
Related: GeoEnclosure research note, doi:10.5281/zenodo.24421364; Worked Example 1 (Lagrange points), doi:10.5281/zenodo.25006930; Worked Example 2 (Roche limit), doi:10.5281/zenodo.25021789; Worked Example 3 (image count of a gravitational lens), doi:10.5281/zenodo.25046672; Worked Example 4 (Roche lobes), doi:10.5281/zenodo.25047991.

## Abstract

A rotating black hole (Kerr black hole, mass M = 1, spin 0 ≤ a < 1) is viewed edge-on from far away in its equatorial plane. Tracing light backwards from a screen point (α, β), the light either falls into the black hole or turns around somewhere and escapes to infinity. Which one happens is decided by whether the radial function

R(r) = (r² + a² + aα)² − (r² − 2r + a²)(β² + (α + a)²)

has a root (a turning point) outside the horizon r₊ = 1 + √(1 − a²). The set of points whose light falls in is the shadow of the black hole.

**The value at the horizon is a square.** At the horizon r² − 2r + a² = 0, so

R(r₊) = (2r₊ + aα)² ≥ 0.

The usual account "the number of roots outside the horizon is even (two outside the shadow, none inside)" relies on this value being positive: if R is positive at both ends (the horizon and infinity), it crosses zero an even number of times. Footnote 7 of Gralla & Lupsasca (2020) likewise derives the even count from R(r₊) ≥ 0.

**The equality in that "≥" happens on a single line.** R(r₊) = 0 only on the line α = −2r₊/a (a > 0). There one root sits exactly on the horizon, and counting without the horizon leaves one root outside. The line lies outside the shadow and approaches the left edge of the shadow as the spin grows. Example: a = 3/5, (α, β) = (−6, 0), R = r(r − 9/5)(r² + 9r/5 − 162/5), horizon r₊ = 9/5.

The statement of this note is the following table. Roots are counted on the open interval (r₊, ∞), which excludes the horizon. Nothing is claimed for points on the edge of the shadow.

| Screen point | Roots outside the horizon | The light |
|---|---:|---|
| Inside the edge of the shadow | 0 | falls into the horizon |
| Outside the edge (except on the line below) | 2 | turns at the larger outer root and escapes |
| On the line α = −2r₊/a (a > 0; it lies outside the shadow) | 1 | turns and escapes; the other root sits exactly on the horizon |

**The condition for a root touching the horizon is itself known.** Compère, Liu & Long (arXiv:2106.03141v2, §3.6, eq. (3.67)), who classify radial geodesic motion by the arrangement of roots, write for light that at the horizon R = (2r₊ − aλ)² ≥ 0 and that a root touches the horizon if and only if λ = 2r₊/a (λ = L/E = ξ). They also note that this value exceeds the photon-orbit value (λ_ph+ < λ₊). Since the angular velocity of the horizon is Ω_H = a/(2r₊), the condition is the case where the L/E of the light equals 1/Ω_H, that is, E − Ω_H L = 0. That paper, however, states the condition on the constants of motion only; it does not write it as the line α = −2r₊/a on the screen, and it does not state the consequence for counting roots of the shadow, namely that outside the shadow the open interval then holds one root. **The line, as part of the root count of the shadow, cannot be called known.**

We came across this line by chance while making a GeoEnclosure worked example. The aim of this note is to show the GeoEnclosure procedure on an example, not to study the line.

The account that counts roots inside and outside the shadow as "even" (Gralla & Lupsasca 2020, footnote 7) also does not state this case. This note claims no new result. **It raises, as a question, the gap in counting that lies between these two lines of literature.** Counting on the closed interval [r₊, ∞), which includes the horizon, gives two roots on the line as well, in agreement with the even count, and where the light goes does not change. What is asked is how the root exactly at the boundary is most naturally counted when classifying the shadow. The open questions are collected in §8.

When the problem was first written down, the table had two rows (inside 0, outside 2). The third row, the line, was found by the two makers, each within their own derivation on paper, without seeing each other's work. The numerical check before the runs (random points) never hit a line of zero width and did not see it.

The table can be proved on paper. The two makers proved it along different routes, from a = 0 to a → 1, over the whole screen. An external reviewer (Muse) judged both proofs correct as they stand. Computation is not needed for the proof.

On top of that, two versions with the same interval arithmetic, the same bisection rule and the same test budget recounted the box a ∈ [0, 1023/1024], α ∈ [−8, 8], β ∈ [0, 8], leaving out a thin band around the edge. Each was run once on a research PC:

| Version | Result | Tests | Volume read |
|---|---|---:|---:|
| GeoEnclosure version | covered | 3,089,598 | 99.58% (the rest is the edge band) |
| Naive version | **test budget reached** | 67,108,873 | 54.9% |

The number of tests differs by a factor of at least 21.7 (the naive version did not finish, so this is a lower bound). Even at the end of its budget, the naive version left 45% of the box volume unread. One of the reasons it failed to read boxes was "R at the horizon cannot be shown positive" (276,153 times along the way); boxes touching the line can never be read for this reason. The values and the shape of the edge are classical, and this note claims no new theorem. The grade of evidence is DIAGNOSTIC_ONLY.

## 1 The problem and the role of this example

**Model.** Kerr black hole, mass M = 1, spin 0 ≤ a < 1 (a = 1 is not treated). An observer at infinity in the equatorial plane (inclination 90°). Light is traced backwards from a screen point (α, β). The constants of motion are ξ = −α, η = β², and the radial function is

```latex
R(r)=\left(r^2+a^2-a\xi\right)^2-\Delta(r)\left(\eta+(\xi-a)^2\right),\qquad \Delta(r)=r^2-2r+a^2 .
```

The horizon is r₊ = 1 + √(1 − a²). The roots of R are the candidates for points where the light reverses its radial direction (turning points).

**Edge of the shadow.** With the radius of spherical photon orbits r ∈ [r_pro, r_retro],

```latex
\xi(r)=\frac{r^2(3-r)-a^2(r+1)}{a(r-1)},\qquad
\eta(r)=\frac{r^3\left(4a^2-r(r-3)^2\right)}{a^2(r-1)^2},\qquad \alpha=-\xi,\ \beta=\pm\sqrt{\eta}.
```

r_pro = 2(1 + cos((2/3) arccos(−a))), r_retro = 2(1 + cos((2/3) arccos(a))). For a = 0 the edge is a circle of radius √27 ≈ 5.196. As the spin grows, the shadow shifts to the right and its left edge flattens (for a = 0.999 the left end is α ≈ −2.08 and the right end ≈ 7.00).

**Statement.** The three-row table of the abstract.

**Difficult places.**

- On the edge R has a double root; near the edge two roots come close.
- a → 0: the edge formulas contain 1/a and 1/a² (the limit is the circle).
- a → 1: the prograde photon orbit approaches the horizon (for a = 0.999, r_pro ≈ 1.052, r₊ ≈ 1.045).
- The line α = −2r₊/a: one root sits on the horizon. As a → 1 the line tends to α → −2 and approaches the left end of the edge.
- β = 0 (light within the equatorial plane), and the left and right ends of the edge.

**Roles.** Under the author's direction, the work was shared among four AIs.

| Role | Done by | Called in this note |
|---|---|---|
| Making the primary bundle (derivation, code for the two versions) | Claude Code (Anthropic) | the maker of the primary bundle |
| Making the check bundle (a different derivation, different code) without seeing the primary bundle | ChatGPT (OpenAI) | the maker of the check bundle |
| Checking the plans and the results, and drafting this note | Claude (Anthropic) | the audit |
| Following the derivations by hand | Muse (Meta) | the review |

The runs were made once each on a research PC, and the author decided on adoption.

**Position.** GeoEnclosure is a method made of three operations: decide what to measure (Measure), enclose the value (Enclose), read the sign (Read). The condition of a worked example is that a naive version and a GeoEnclosure version are both run under the same conditions and placed side by side. As in Worked Examples 3 and 4, the statement itself closes on paper for this subject. What the computation adds is a check that the proof on paper and the box computation agree, and the difference between the two ways of measuring.

## 2 The proof on paper (two routes)

The two makers wrote their derivations without seeing each other's work.

**The line where the value at the horizon is zero (the point of this note).** Since Δ(r₊) = 0,

```latex
R(r_+)=\left(r_+^2+a^2+a\alpha\right)^2=\left(2r_++a\alpha\right)^2\ \ge 0 .
```

R(r₊) vanishes only on the line α = −2r₊/a (a > 0). On it R′(r₊) = −2(r₊ − 1)(β² + (α + a)²) < 0, so r₊ is a simple root and R is negative just outside the horizon. Example: a = 3/5, r₊ = 9/5, (α, β) = (−6, 0) gives R = r(r − 9/5)(r² + 9r/5 − 162/5). The only root outside the horizon is (−9 + √3321)/10 ≈ 4.863. Moving off the line by any amount makes R(r₊) > 0 again, and the root comes back to just outside the horizon. On both sides of the line there are two roots.

**Maker of the primary bundle: the valley of F.** With w = α + a, K = β² + w², g(r) = r² + aw, for r > r₊

```latex
R(r)=\Delta(r)\,\bigl(F(r)-K\bigr),\qquad F(r)=\frac{g(r)^2}{\Delta(r)},\qquad F'(r)=\frac{2\,g(r)\,P(r)}{\Delta(r)^2},
```

with P(r) = r³ − 3r² + 2a²r − aw(r − 1). P has exactly one root ρ_c in (1, ∞), and P(r₊) = −(r₊ − 1)s (s = 2r₊ + aα).

- s > 0: F is a valley with its bottom at ρ_c and +∞ at both ends. If K is below the bottom there are 0 roots, if above there are 2, and if equal a double root (the edge). Writing the bottom value F(ρ_c) = 4ρ²Δ(ρ)/(ρ − 1)² back in terms of α and β gives Bardeen's edge formulas.
- s < 0: F first goes down to 0 and then up to +∞. Always 2 roots (outside the edge).
- s = 0 (the line): F rises monotonically from 0. One root in the open interval and one at r₊.

Only a < 1 is used, and the form does not change for a → 0 or a → 1. No 1/a appears.

**Maker of the check bundle: two independent proofs.**

- **A ray from the centre of the screen (the solver's proof).** On a ray from the screen centre (−a, 0) in a fixed direction, the roots are replaced by the intersections of the two curves h = (√Δ − ae)/r², j = (−√Δ − ae)/r² with the horizontal level L = 1/√K (e is the cosine of the direction). h has a single positive maximum h*; for L > h* there is no intersection (inside), and for L < h* there are two. Only when L equals the limiting value at the horizon, L₀ = −ae/r₊², does the second intersection move to the horizon end. That is the line. Since h* > L₀, the line lies outside the edge.
- **Fixing the abscissa (the reader's proof).** Fix α and look at F̃ = (r² + ap)/√Δ (p = α + a). The equation is F̃ = ±√K. The numerator T of F̃′ has the form in which T/x (x = r − 1) strictly increases, and the cases split by its sign at the horizon. When F̃ is positive and valley-shaped, the height of its bottom gives the β² of the edge at that abscissa.

Each of the two proofs covers the whole screen on its own.

**Review.** Muse followed both derivations by hand and judged both correct as they stand. For the primary maker's derivation it recomputed Lemmas 1 and 2, Cases 1–3, the agreement with the edge formulas, and the trigonometric substitution in the end condition ρ(ρ − 3)² = 4a². For the check maker's derivation it confirmed that the solver's and the reader's proofs "each cover the whole range on their own" and recomputed the correspondence L = L₀ ⇔ α = −2r₊/a. It found no gap at the end cases (a → 0, a → 1, β = 0, the centre, far from the centre of the screen, the left and right ends of the edge), and confirmed that the number of roots changes only on the edge and on the line.

## 3 What the two versions share

**Range.** The root box is a ∈ [0, 1023/1024], α ∈ [−8, 8], β ∈ [0, 8]. The symmetry β → −β follows because R depends only on β². The edge band |β² − m(a, α)| ≤ 1/2 is not claimed (m is the edge value; the edge is β² = m). Near β ≈ 5 the band is about ±0.05 in β.

**Boxes and interval arithmetic.** Each dimension is divided into 2^k equal parts of the root box. The dimension with the smallest level is split at its midpoint; ties go a, α, β in that order. Interval arithmetic is binary64, moving one step outward after each operation. Both versions use the same computational kernel.

**Budget.** 2²⁶ = 67,108,864 tests per version; 1,024 per box; level at most 26 per dimension. No time limit. Fixed before the code, and the same for both versions.

**Kinds of leaf.** IN (no roots outside the horizon), OUT (two), BAND (inside the band, no claim). The result is "covered" when the leaves tile the root box without gaps or overlaps, no leaf is undecided, and no leaf is read with the opposite sign.

**Counting on the closed interval.** This computation counts roots on the closed interval [r₊, ∞). Points on the line are read as OUT (two roots), which does not contradict the third row of the table (one root on the open interval).

## 4 What the two versions measure

**Naive version.**

- **Measure.** The formulas as written: R(r), the edge formulas ξ(r), η(r), r₊ = 1 + √(1 − a²).
- **Enclose.** The natural interval extension over (a, α, β) boxes.
- **Read.** Side of the edge: bracket the r with ξ(r) = −α in an interval and compare η there with β². Count: step through r, read the signs of R and R′, and count the sign changes. The box is read if both are decided and give "0 inside" or "2 outside".
- **Paper facts given.** Only that ξ(r) decreases on (1, ∞) (to fix the direction of bracketing).
- **Boxes that cannot be read in principle.** Boxes touching a = 0 (1/a); boxes touching the line (R(r₊) > 0 cannot be shown); boxes on the edge.

**GeoEnclosure version.**

- **Measure.** Using that R is linear in η = β² (R = Δ·(F − K)), it measures the edge value m(a, α) for each (a, α) column. It does not bisect in β. The edge value is measured in a form without 1/a (P(ρ) = 0 and K_c = 4ρ²Δ/(ρ − 1)²).
- **Enclose.** Lower bound L of the edge value: bracket ρ_c between two points and enclose f = g²/Δ − w² on that interval in mean-value form. Upper bound U: the value of f at one point r\* (the edge is the bottom of F, so the value at any point is at least the bottom).
- **Read.** If U − L ≤ 5/16, the column is closed: β² ≤ L − 1/16 is IN, U + 1/16 ≤ β² is OUT, and between them is BAND. If U + 1/16 < 0, the whole column is OUT.
- **Structure used.** Linearity in η, the edge being the bottom of F, the form without 1/a, the mean-value form, and the counting lemma (the valley of F in §2).

**Stated plainly.** The GeoEnclosure version does not count roots itself. It encloses the edge value from above and below and reads the count from the lemma on paper. The naive version counts roots by stepping in r. Also, the GeoEnclosure version does not bisect in β, while the naive version does. No naive version without bisection in β was made, so the difference cannot be split into the part due to "not bisecting in β" and the part due to "the form of the formulas". The maker wrote at the start of the preregistration: "The statement closes on paper. The difference is whether the structure on paper is used."

## 5 Results

Run once on a research PC (AMD Ryzen 9 9900X).

| Version | State | Tests | Leaves (IN / OUT / BAND / undecided) | Volume read | CPU time |
|---|---|---:|---|---:|---:|
| GeoEnclosure | covered | 3,089,598 | 195,742 / 203,791 / 200,946 / 0 | 99.58% | 12.3 s |
| Naive | budget reached | 67,108,873 | 47,571 / 151,959 / 0 / 1,467,933 | 54.9% | 33.3 s |

**The naive version left 45% of the box volume unread.** It tried to read 1,866,992 boxes and read 199,530 of them (IN or OUT leaves). The other 1,667,462 it failed to read and split into two. The reasons for failing:

| Reason for failing and splitting | Boxes |
|---|---:|
| side of the edge not decided | 921,877 |
| sign pattern not readable | 431,176 |
| value at the horizon not shown positive | 276,153 |
| touches a = 0 | 38,228 |
| step limit | 28 |
| total | 1,667,462 |

When the budget ran out, 1,467,933 of the boxes produced by splitting had not yet been read at all. These are the undecided leaves. The numbers in the table above are therefore not the numbers of undecided leaves but of boxes that failed along the way and were split. The counts fit as a bisection tree: each of the 1,667,462 failed boxes splits into two, so there are 1,667,462 + 1 = 1,667,463 leaves (199,530 read leaves + 1,467,933 undecided leaves). The GeoEnclosure version is the same: splitting 203,790 columns that did not close gave 203,791 columns (leaves).

The naive version went 9 tests over the budget. This comes from the rule of not stopping in the middle of a box, and is within the range written in advance ("less than one box, 1,024 tests").

**The GeoEnclosure version closed up to nearly the extreme spin.** 203,791 columns; the deepest at level 16. Columns that did not close at once (U − L too wide: 203,323; ρ_c could not be bracketed: 467) closed after further bisection. The corner a = 1023/1024 did not close in the entrance check (§6) and closed by bisection in the production run. The count fell inside the advance estimate of 3×10⁵ to 6×10⁶ tests.

**The ratio of tests is "at least".** 67,108,864 ÷ 3,089,598 ≈ 21.7. The naive version did not finish, so the ratio is a lower bound. The ratio of CPU time is only about 2.7: one test of the GeoEnclosure version is heavy, and one test of the naive version is light.

**Comparing the two versions.** Each of the 199,530 read leaves of the naive version was checked against the GeoEnclosure column containing its centre. No pair was incompatible.

## 6 Entrance checks and trial runs on artificial inputs

**Artificial inputs (primary bundle).** On problems with a constant q added to Δ (A: q = 5/8, B: q = −7/8; no change of variables mapping them to the real problem is known), both versions were tried with budgets 2¹⁴, 2¹⁸ and 2²². On A, the GeoEnclosure version covered at 2²² (1,572,471 tests). All other runs reached the budget. On B, the GeoEnclosure version did not cover at 2²². All 12 re-readings agreed.

**Entrance check (primary bundle).** For 13 points of the real problem, the level-12 cell containing each point was read once. All stop criteria (the kernel returns values, the re-reading reads everything, the versions do not contradict each other, at most 50 µs per test) were met. One of the record-only criteria failed: the column at a = 1023/1024, α = −2 (near the prograde end) did not close at level 12 (U − L ≈ 1.03 against 5/16). The naive version read 7 of the 13 points. It could not read 2 points touching a = 0 (a = 0 and a = 2⁻²⁰; the cell is wider than a), 1 point near the line, and 3 points where the side of the edge was not decided (the two points of largest a and a = 1/1024). (The maker's report said "8 points read"; the record shows 7.)

**Entrance check (check bundle).** Eight points were measured once, and all passed. The points were both sides of the edge at a = 0 (squared radius 26.99996 and 27.00024), on and on both sides of the line at a = 3/5 (α = −6 and −6 ± 1/1024), and inside and outside at a = 1984/1985. On the line both parts read "one root outside"; on both sides they read "two". As in the plan, the time conditions were upper limits only.

**Amendments after preregistration.** None, in either bundle.

## 7 Audits and independent checks

| Check | Content | Result |
|---|---|---|
| Re-reading by the maker (primary bundle) | Without the kernel, re-reads the certificate of every leaf with intervals of integer fixed point (2⁻¹²⁰); also checks the tiling of the columns and the continuity in β | Agrees for both the GeoEnclosure and naive versions. Unread leaves: 0; opposite evidence: 0 |
| Re-reading of the ledgers by the audit | Without the makers' code: tiling of the 203,791 columns of the GeoEnclosure version (sum of areas in rationals); 2,000 columns (500 of them with a > 0.99), 3 points each, against the edge value; 2,000 leaves of the naive version (high-precision floating point, not a proof) | No discrepancy |
| Check bundle | below | covered / verified |
| Comparing the two bundles (audit) | Of the 48 fixed points of the check bundle, the 36 inside the range of the primary bundle were read in the primary ledger | No discrepancy. The 3 points on the line are OUT in the primary bundle (two roots on the closed interval) |
| Recounts by the audit | At the entrance points of both bundles and the 48 fixed points of the check bundle: exact root counts (SymPy) and inside/outside from the edge. The table for the fixed points was made before the runs | All agree |
| Identities | 21 items of the primary derivation and 13 of the check derivation, by symbolic computation | All hold |
| Review (Muse) | Both derivations recomputed by hand | Both "correct as they stand" |

**Check bundle.** Its maker, ChatGPT, built it without seeing the primary bundle. It checks the identities of the derivation by exact polynomial arithmetic, checks on boxes the one sign left in the monotonicity argument (the normalised weight W = v³ + (1 − v)³ ≥ 1/4), and finds the root counts and inside/outside at 48 fixed points (4 spins × 4 α × 3 β) by two separate methods. The solver counts exact positive roots of a quartic with rational Sturm sequences; the reader reads the sign of R at the bottom of the valley with the signed remainder sequence of a different cubic.

| | Result | Tests (limit) |
|---|---|---:|
| solver | covered | 50 (128) |
| reader | verified; one level of bisection | 52 (256) |

The counts matched the advance estimate on paper (50, 52). The 48 fixed points split into 26 inside, 19 outside and 3 on the line. **These counts do not mean the same as the test counts of the primary bundle.** The check confirms the derivation on paper and decides points; it is not a cover by intervals.

## 8 Questions raised (open)

This note does not answer the following questions. They came up by chance while making the example, and are left open to readers, human or AI. It would be good if someone checked and answered them.

1. **How to count roots at the horizon.** Counted as "turning points" of light, a root on the horizon is not a turning point (the light never gets there). On the line the open interval gives 1 and the closed interval gives 2. When classifying the light outside the shadow, which count is more natural?
2. **Connecting two lines of literature.** The radial classification (Compère, Liu & Long) states the horizon-touching root λ₊ = 2r₊/a. The account of the shadow count (Gralla & Lupsasca, footnote 7) derives the even count from R(r₊) ≥ 0 and does not state the equality case. When papers on shadows and photon rings write "two outside", should they state which interval is counted? How the classical sources (Bardeen 1973, Chandrasekhar 1983) treat this was not checked by the makers or by the audit.
3. **At the inner horizon.** In the same form, R(r₋) = (2r₋ + aα)² ≥ 0 (r₋ = 1 − √(1 − a²)). How the line of its equality, α = −2r₋/a, bears on the counting of roots was not examined.
4. **Viewed from other than edge-on.** This note treats only an observer in the equatorial plane. The condition for the value at the horizon to vanish has a form that does not depend on the observer's inclination in the space of constants of motion. Where it appears on the screen, and whether it lies outside the shadow, was not examined.
5. **A question about checking.** The exception of zero area (a single line) was invisible to checks that scatter random points. It was found by first asking, on the formula, "where does the equality in ≥ happen?". Should listing the places of equality on the formula, before checking by computation, become a fixed step?

## 9 What this example shows and does not show

**Shows.**

1. The equality in the value at the horizon R(r₊) = (2r₊ + aα)² ≥ 0 happens on a single line α = −2r₊/a. There "the number of roots outside the horizon is even" fails on the open interval: there is one. The first statement "0 inside the shadow, 2 outside" failed on this line. The two makers each found this in their derivations on paper without seeing each other. The audit's numerical check before the runs (random points) did not see it. Exceptions of zero area are invisible to checks that scatter points, and are found on the formula.
2. With the same interval arithmetic, bisection rule and test budget, the difference in what is measured split the same recount into "covered in about 3.09 million tests" and "budget reached, 45% of the volume undecided".
3. What made the difference was using that R is linear in η and that the edge is the bottom of the valley of F, so that the decision in the β direction collapses to a single number (the edge value). Where the naive version could not read was near the edge, on the face a = 0, and near the line.
4. The proofs on paper and the box computations did not disagree anywhere across the two versions, the two derivations and the two re-readings.

**Does not show.**

1. **The table holds without computation.** The computation is not a proof of the theorem. The GeoEnclosure version reads the count from the lemma on paper.
2. **The ratio of tests (at least 21.7) is not a ratio of speed.** The ratio of CPU time is about 2.7. The naive version did not finish.
3. **The difference in tests is a difference from "this naive version".** No naive version without bisection in β was made.
4. **The edge itself (double roots), the inside of the edge band, a = 1, and in the computation a > 1023/1024 and |α| > 8, |β| > 8 on the screen are not treated.** The paper proofs treat all a < 1 and the whole screen.
5. Observers outside the equatorial plane, the brightness of sources, accretion discs and image brightness are not treated.
6. **The number of roots is a different quantity from how many times the light actually turns.** Light coming from infinity turns only once, at the larger outer root.
7. The values and the shape of the edge are classical. This is a single example.

## 10 Record of deviations and limitations

- **Error in the first statement of the problem (the audit's lapse).** The table used to start the example (inside 0, outside 2) was written by the audit. The audit checked it numerically before the runs with random points, which never hit a line of zero width. It should first have checked on the formula the condition for a root to vanish at the end of the open interval (the horizon). The makers of the two bundles found it, and the author corrected the table to three rows. The correction came after both bundles were preregistered, but the computation was not changed.
- **On independence.** The branch of the check bundle was public 13 minutes before the preregistration of the primary bundle (17:30). The maker of the primary bundle recorded that it "fetched only its own branch". The routes of derivation differ (§2). That the makers did not see each other's work rests on their own statements. The audit did not publish its record about the line until the second bundle had finished its preregistration.
- **A mislabelled entrance point (primary bundle).** The cell of point E4, described in the fixed inputs as "a column chosen to contain the line", actually lay just to the right of the line (within the cell s = 2r₊ + aα ranges from −0.0044 to −0.00037). The naive version could not read this point because R(r₊) = s² is small near the line. It is a record-only criterion, so pass/fail does not change.
- **The naive version over budget.** By 9 tests, within the range written in advance (§5).
- **Operation of the research PC.** The two bundles were run one at a time (the check bundle started after the primary bundle had registered its results). The overlap that occurred in Worked Example 4 did not occur. The check bundle used SymPy 1.14.0 already present on the research PC.
- **What the audit did not check.** The audit did not reproduce the research-PC runs on its own machine (it re-read the registered ledgers and receipts), and did not reproduce the trial runs on artificial inputs. The audit did not read the classical sources either (§11).
- **Grade of evidence.** All DIAGNOSTIC_ONLY.

## 11 Comparison with the classical literature (a check)

The comparison is not part of the pass criteria, and no literature value was used in any decision.

| Content | Source (where confirmed, and how read) |
|---|---|
| Edge formulas ξ(r), η(r) and screen coordinates | Perlick & Tsupko, arXiv:2105.07101, p. 19, eqs. (55)–(58) (confirmed on page images by the maker of the primary bundle). These correspond to Bardeen (1973) eqs. (42a), (42b), (48), (49). The paper notes that "Bardeen's eq. (42b) is misprinted" |
| Edge formulas from the double-root condition; the radial function | Gralla & Lupsasca, *Null geodesics of the Kerr exterior*, Phys. Rev. D 101, 044032 (2020), arXiv:1910.12881, eqs. (7), (103)–(109) (confirmed on page images by a maker) |
| Equatorial photon-orbit radii r_pro, r_retro | Teo, arXiv:2007.04022, eq. (3.8) (as a citation of Bardeen–Press–Teukolsky 1972) |
| For a = 0, a circle of radius √27 = 3√3 | Gralla, Holz & Wald, arXiv:1906.00873, p. 1 |
| Classification of roots (2 / 0 outside the horizon) | Gralla & Lupsasca (2020), Sec. IV B, regions I–IV, Fig. 3. An account by continuity and parity, not in theorem-and-proof form |
| Screen coordinates and interpretation of the critical curve | Himwich, Johnson, Lupsasca & Strominger, Phys. Rev. D 101, 084020 (2020), §II (compared by the maker of the check bundle) |

**Prior work on the root touching the horizon (the line).**

- Compère, Liu & Long, *Classification of radial Kerr geodesic motion*, arXiv:2106.03141v2, §3.6 (p. 31), eq. (3.67): for light, "At the horizon, R = (2r₊ − aλ)² ≥ 0, and there is a root touching the horizon if and only if λ = λ₊ ≡ 2r₊/a", and "One has λ_ph+ < λ₊ for 0 < a < 1". For timelike geodesics the same condition ℓ = E/Ω₊ is eq. (3.9) in §3.2, and the bound is discussed in connection with the laws of black-hole thermodynamics (eq. (2.18)). The abstract also says that root structures arising when one root becomes coincident with the horizon were enumerated (confirmed in the arXiv text by the audit and by the author). The context of that paper is the classification of roots of radial geodesic motion; light is treated in §3.6 as a limit of the timelike case. The condition is written in terms of λ, and is written neither as a line on the screen nor as a consequence for the table of root counts of the shadow.
- Porfyriadis, Shi & Strominger, *Photon emission near extreme Kerr black holes*, arXiv:1607.06028: for the extreme spin, light whose L/E equals 2M is called the "superradiant bound". In the near-horizon region R equals 4λ² at r = 0 and vanishes for λ = 0 (eq. (3.3); confirmed by the audit). The relation to the line for a < 1 is not written in that paper.
- Footnote 7 of Gralla & Lupsasca (2020) derives from R ≥ 0 at the horizons that each of the three ranges (r < r₋, r₋ < r < r₊, r > r₊) contains an even number of roots. It does not state the case R(r₊) = 0. Sec. IV B says that "real roots may move through the inner and outer event horizons only via a double root at the horizon" (confirmed by the audit). The root r₊ on the line is simple, and the root only touches the horizon and goes back, so this does not contradict that sentence.

The paper of Compère et al. does not appear in the derivations or literature records of either bundle. The reviewer also said it knew no paper treating the line. The two makers each found the line in their own derivations; the paper was found afterwards by the audit. Neither the makers nor the audit read the original Bardeen (1973) or Chandrasekhar (1983).

## 12 Reproduction

Repository: `cotaxxxx/GeoEnclosure`, `examples/bh-shadow/`.

| Item | Branch / commit |
|---|---|
| Primary bundle (derivation, reproduction code, two versions) | `claude-code/bh-shadow-20261210` @ `78bb497` |
| Results of the primary bundle | `dig/bh-shadow-primary-result-20261210` @ `cca10bd` |
| Check bundle | `astra/bh-shadow-check-20261210` @ `a3846b5` |
| Results of the check bundle | `dig/bh-shadow-check-result-20261210` @ `581c601` |
| Rulings, audit records, reviews, the audit's check code | `cotaxxxx/experimental-mathematics-ai-collaboration`, `docs/bh_shadow_20261210/` |

For the primary bundle, run `./build.sh`, then `run_case.py` and `verify_certificate.py` in that order. A C compiler and Python 3 are needed. The check bundle runs with Python 3 and SymPy 1.14.0.

## Use of AI

The primary bundle (derivation and reproduction code) was made by Claude Code (Anthropic) under the author's direction. The check bundle was made by ChatGPT (OpenAI) without seeing the primary bundle. The derivations were reviewed by Muse (Meta). The runs were made on a research PC, and the audits and the draft of this note were done by Claude (Anthropic). The choice of subject and range, the decisions on adoption, and responsibility for the content rest with the author.

## References

- J. M. Bardeen, Timelike and null geodesics in the Kerr metric, in *Black Holes* (Les Houches 1972), eds. C. DeWitt and B. S. DeWitt, Gordon and Breach, 1973 (not read; equation numbers from Perlick & Tsupko).
- V. Perlick, O. Yu. Tsupko, Calculating black hole shadows: review of analytical studies, arXiv:2105.07101 (p. 19 confirmed by the maker of the primary bundle).
- S. E. Gralla, A. Lupsasca, Null geodesics of the Kerr exterior, Phys. Rev. D 101, 044032 (2020), arXiv:1910.12881 (Sec. IV B and footnote 7 confirmed by a maker and by the audit).
- S. E. Gralla, D. E. Holz, R. M. Wald, Black hole shadows, photon rings, and lensing rings, arXiv:1906.00873 (p. 1 and Appendix A.2 confirmed by the maker of the primary bundle).
- E. Teo, Spherical orbits around a Kerr black hole, arXiv:2007.04022 (eq. (3.8) confirmed by the maker of the primary bundle).
- E. Himwich, M. D. Johnson, A. Lupsasca, A. Strominger, Universal polarimetric signatures of the black hole photon ring, Phys. Rev. D 101, 084020 (2020), arXiv:2001.08750 (§II compared by the maker of the check bundle).
- G. Compère, Y. Liu, J. Long, Classification of radial Kerr geodesic motion, arXiv:2106.03141v2 (§2.2, §3.2 and §3.6 confirmed by the audit; §3.6, p. 31 also read by the author).
- A. P. Porfyriadis, Y. Shi, A. Strominger, Photon emission near extreme Kerr black holes, arXiv:1607.06028 (§1–§3 confirmed by the audit).
- K. Furuta, *GeoEnclosure* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.24421364.
- K. Furuta, *GeoEnclosure Worked Example 1* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25006930.
- K. Furuta, *GeoEnclosure Worked Example 2* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25021789.
- K. Furuta, *GeoEnclosure Worked Example 3* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25046672.
- K. Furuta, *GeoEnclosure Worked Example 4* (Version 1.0), Zenodo, 2026. doi:10.5281/zenodo.25047991.
