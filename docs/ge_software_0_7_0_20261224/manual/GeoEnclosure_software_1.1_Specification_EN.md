# GeoEnclosure software 1.1 Specification

2026-12-25 · Katsushi Furuta (DAYBREAK) · English version

## 0. What this document is

It sets out **what GeoEnclosure software 1.1 promises and what it does not**. If you are new to the software, read the Guide first.

**Two documents inside the zip are authoritative.** Where anything here differs from them, they are right.

| Document | What it fixes |
|---|---|
| `API.md` | Types of functions, arguments, exceptions, the contracts of the arithmetic |
| `LEDGER_FORMAT.md` | The exact form of a ledger and how it is checked, in enough detail to rebuild the checker in another programming language |

## 1. Purpose and scope

- **Purpose**: over boxes with rational ends, enclose in intervals the quantities the user has chosen, read their signs, sort the results into claimed, excluded and undecided, and leave them in a ledger. The ledger can be checked without the maker's program.
- **What the user decides**: the question, the quantity to measure, the coordinates, the range, the exclusions, how boundaries are counted, and how each box is decided (`classify`). The package decides none of these.
- **Out of scope**: writing proofs, formulating problems automatically, transforming expressions automatically, managing parallel runs, drawing figures.
- The grade of every result is `DIAGNOSTIC_ONLY`. Passing the check does not raise it.

## 2. Terms

| Term | Meaning |
|---|---|
| Box | A product of closed intervals with rational ends; on every axis, lower end < upper end |
| Interval | A finite closed interval, possibly a single point, kept so that it is certain to contain the value |
| Backend | How the arithmetic is done: `arb` or `stdlib` |
| Decision | The answer of `classify` for one box |
| Leaf | A box that is not divided further, with the record of its decision |
| Header | The declarations fixed before the calculation; the first line of the ledger |
| Observation (probe) | The value of a registered expression, kept in the ledger for each leaf |
| Witness | A rational interval found for a leaf, such as a root window |
| Rule | A condition that every leaf with a given decision must meet: signs of observations and, in format 0.5, the number of roots in a cover (`counts`) |
| Scan and cover | A scan is a function of one variable and its range, declared in the header. A cover is the record, for one leaf, of pieces that join up from one end of that range to the other |

## 3. Requirements and parts

- Python 3.10 or later. No other package is required. `python-flint` 0.9.0 is needed only for the `arb` backend.
- The package opens no network connection, starts no other program and evaluates no string as code. It writes only in the new output folder of `cover.run` and in the temporary folder of the self-test (see the Warnings in `README.md` inside the zip).

| Part | Role | Main entry points |
|---|---|---|
| `box` | Boxes, bisection, checking a tiling | `Box`, `check_tiling` |
| `enclose` | Interval arithmetic, outward rounding and printing | `interval`, `point`, `sq`, `sqrtp`, `exp`, `sin`, `horner`, `decimals`, `coarsen` |
| `read` | Signs | `sign` |
| `krawczyk` | Existence, uniqueness and absence of roots in n variables | `test` |
| `roots1d` | Root windows in one variable | `isolate`, `shrink`, `clear_end`, `to_cover` |
| `poly` | Polynomials with interval coefficients; signs near 0 and far away | `enclose`, `near_zero`, `tail` |
| `matrix` | Positive definiteness of symmetric interval matrices | `definite`, `suggest` |
| `expr` | Writing observation expressions in ordinary notation | `axis`, `trees` |
| `ledger` | The form of the header and records | `Header`, `Problem`, `evaluate` |
| `cover` | Going through the boxes and writing the ledger | `run` and the five decisions |
| `check` | Checking a ledger | `verify`, `python -m geoenclosure.check` |
| `selftest` | Self-test | `python -m geoenclosure.selftest` |

## 4. Numbers and rounding

1. Accepted inputs are integers, reduced rational strings (`"3/8"`; an integer has no denominator, as in `"3"`) and rationals of the active backend. **Decimals (`float`, and the string `"0.5"`), exponent notation, booleans and unreduced strings such as `"2/4"` are refused.** Nothing is silently replaced by a nearby number.
2. **Outward rounding.** Every operation rounds the lower end down and the upper end up. From correct input intervals comes an interval that is certain to contain the true value.
3. `stdlib`: the four operations, squares and integer powers (`powi`, exponents 0 to 1024) are computed exactly over the rationals. Irrational values of `sqrtp`, `exp`, `logp`, `sin`, `cos` and `atan` are rounded outward on a grid of 2⁻ᵖ (p = `precision_bits`, an integer of at least 2, default 128). The grid is absolute, so a very small value of `exp` has lower end 0, and taking `logp` of it then falls outside the domain.
4. `arb`: computed with p bits, each end rounded outward.
5. The two backends may give different ends. **Do not mix them.** A replay uses only the recorded backend and precision. With `arb`, the versions of `python-flint` and FLINT must also equal the recorded ones.
6. Domains: `sqrtp` takes values ≥ 0, `logp` positive values, `exp`, `sin` and `cos` values in [−1024, 1024], and `atan` any finite interval. Angles are in radians. Outside the domain the result is an exception (in a ledger observation, a state string). Nothing is silently cut off.
7. Division by an interval that contains 0 is an exception (in an observation, `DIV_ZERO`).

**Functions for rounding and printing**

| Function | Contract |
|---|---|
| `dyadic(q, bits, direction)` | Rounds to the **absolute** grid 2⁻ᵇⁱᵗˢ |
| `significant(q, bits, direction)` (`bits` ≥ 1) | Rounds to `bits` **significant** binary digits. The error is at most \|q\|·2^(1−bits). The sign is kept, and a nonzero number never becomes 0 |
| `coarsen(x, bits)` (same) | An interval containing x, with both ends rounded outward to `bits` significant digits. On `arb` it may widen further when `bits` exceeds the working precision |
| `decimal(q, places, direction)` (`places` from 0 to 4096) | A string with exactly that many digits after the point: `"down"` gives a value ≤ q, `"up"` a value ≥ q |
| `decimals(x, places)` | Lower end `"down"`, upper end `"up"`. The printed interval contains x |

All of them accept integers and rational strings. When you pass a rational object, `fraction`, `exact`, `significant` and `decimal` accept both `Fraction` and `fmpq` on either backend. `dyadic` and the entry points of the arithmetic, such as `interval`, accept only the type of the active backend (convert with `exact` first).

A direction that is not a string raises `TypeError`, and a string other than `"down"` or `"up"` raises `ValueError`. For compatibility with earlier versions, `dyadic` raises `ValueError` in both cases.

`"down"` means towards −∞ and `"up"` towards +∞, not towards 0.

## 5. What the deciding tools say

**Each speaks only when it has shown something.** Failing to show it is not evidence of the opposite.

| Tool | Meaning when shown | When not shown |
|---|---|---|
| `read.sign` | On the whole box the quantity is positive (`POS`) or negative (`NEG`), or is exactly 0 | `CONTAINS_ZERO` |
| `krawczyk.test` | The box holds exactly one root (`UNIQUE_ROOT`) or none (`NO_ROOT`) | `UNKNOWN` |
| `roots1d.isolate` | `complete`: for every parameter value, each window holds exactly one simple root in its interior, no end of a window is a root, and the rest of the examined range [lo, hi] holds no root. Outside [lo, hi] nothing is examined | Returns no windows, only a reason |
| `poly.near_zero`, `tail` | The sign of the polynomial on (0, ε] or [X, ∞) | `None` |
| `matrix.definite` | **Every real symmetric matrix** with entries in the intervals is positive definite | False (not shown with this S) |

- For `krawczyk.test` and `roots1d.isolate`, the original function must be continuously differentiable on the whole region examined, and the functions passed in must correctly enclose its values and derivatives over the same range of parameters. This is the user's responsibility.
- Double roots and tangencies cannot be counted. Leave such a box undecided, or transform the expression exactly.

**Why `matrix.definite` is sound.** The input is an interval matrix equal to its transpose, of size 1×1 to 32×32. For a real symmetric matrix M with entries in the intervals and a rational matrix S, T = SᵀMS is enclosed exactly. If in every row the lower end of the diagonal entry exceeds the sum of the upper bounds of the absolute values of the other entries, T is strictly diagonally dominant and positive definite. If Sx = 0 then xᵀTx = 0, so x = 0; hence S is invertible and M is positive definite too. **The conclusion is right whatever S is passed.** `suggest` only proposes an S, and no conclusion rests on it. **A ledger has no operation for this test.** If a claim depends on it, keep the interval matrix, S and `margin` in a separate file.

## 6. The search and the accounting

`cover.run(header, classify, out=…)` hands the boxes to `classify` in order. Only five decisions can be returned.

| Decision | Class | Condition |
|---|---|---|
| `DECIDED(answer)` | Claimed | The answer is settled on the whole box |
| `NO_SOLUTION` | Claimed | The whole box has no solution |
| `EXCLUDED(X_…)` | Excluded | The whole box lies in an exclusion declared beforehand |
| `UNDECIDED(reason)` | Undecided | Cannot be settled. One reason code is kept |
| `SPLIT(axis)` | — | Bisect along that axis and go on. Never a leaf |

- One call of `classify` uses one unit of `budget`. Boxes that are only split are counted too.
- When the budget runs out, **every** box not yet visited is written as undecided with `BUDGET`, and the run ends normally. None is dropped.
- The output folder must not exist yet. Nothing is overwritten. A run stopped by an exception leaves its files unfinished.
- Exclusions cannot be added on the way. An undeclared exclusion stops the run at once.

**Accounting.** The numbers of leaves and the volumes of claimed, excluded and undecided add up exactly to the whole. The denominator of every fraction is **the whole, exclusions included**. The undecided reasons `classify` can return are `BOUNDARY`, `SINGULARITY`, `SIGN`, `KRAWCZYK`, `OVERLAP`, `DEPTH`, `INNER_LIMIT`, `INCOMPLETE` and any `U_…` declared in a format 0.5 header. Only `cover.run` writes `BUDGET`.

## 7. The ledger

One result is a pair: `ledger.jsonl` (the header on line 1, the leaves from line 2) and `CLAIMS.md` (the summary). The text is UTF-8. Rational numbers, such as the ends of intervals, are written as reduced strings; `budget`, call counts and the like are integers.

### What the header must hold

| Item | Content |
|---|---|
| `problem` | Name, axes, formula, observation expressions; witnesses and rules from format 0.4; scans from 0.5 |
| `domain` | The whole box, before any exclusion |
| `claim` | What is meant to be claimed |
| `excluded` | Code, condition and reason of each exclusion; `"なし"` (the fixed word for "none") if there are none |
| `conventions` | Treatment of boundaries and singularities |
| `budget`, `limits` | The outer limit on calls and the inner limits; `"なし"` if there is no inner limit |
| Filled in automatically | Ledger format, package version, backend and its versions, precision, evidence grade |

If any of `claim`, `excluded`, `conventions` or `limits` is missing, `classify` is never called.

### The three formats

| Format | How to choose it | What it adds | What the ledger alone can show |
|---|---|---|---|
| 0.3 | Default | Observations computed from the axes of the box | The accounting, and that the observations reproduce |
| 0.4 | `ledger.FORMAT4` | Witnesses, rules, notes on leaves, `powi`, `horner` and others | After a replay of every leaf: each claimed leaf covered by a rule meets the declared sign conditions |
| 0.5 | `ledger.FORMAT5` | Scans and covers, `counts` in rules, `U_…`, `poly_mv`, `clip_ok`, `split` | After a replay of every leaf: on each leaf whose rule has `counts`, **the declared range holds exactly n simple roots of the declared function** (apart from pieces that `tests` rules out of the count) |

- Rules are checked on every leaf they apply to, both when writing and when checking. A decision that breaks a rule stops the run at once.
- "The rule passed" and "the number was shown" are different things. A format 0.4 rule checks only the signs of the observations it names; it has no means of covering what lies outside the windows. **To show from the ledger that no root lies outside the windows, use a format 0.5 cover.**
- Choosing format 0.5 does not by itself settle a number. A leaf labelled `roots=2` whose rule asks only for signs passes a full replay with no cover.
- A witness, such as a root window, is data found by the maker. The check does not search for it again; it confirms that the declared conditions hold on it.

## 8. The check

There is `check.verify(out, *, leaves=(), backend=None)`, and this one line:

```sh
python -m geoenclosure.check OUT [--leaves all|none] [--backend arb|stdlib]
```

| Step | Always | With selected leaves, `leaves="all"`, or the default of the one line |
|---|---|---|
| Binary tree, tiling, how `budget` was used | ○ | ○ |
| Rebuild the accounts of the three classes from the leaves and compare with the summary to the byte | ○ | ○ |
| SHA-256 of the ledger | ○ | ○ |
| Rules, and how the pieces of a cover join | ○ | ○ |
| Recompute the observations and match them to the exact ends | — | ○ |
| Recompute the pieces of the covers | — | ○ |

- The check runs neither `classify` nor any string in the ledger as a program.
- `leaves=()`, the default of the function, recomputes nothing. **After a production run, replay every leaf.**
- The exit code of the one line is 0 for a pass, 1 for a failure or an unreadable file, and 2 for a usage error.
- The report gives the number of leaves with a rule (rules that refer to a witness or a count separately from those that do not), claimed leaves without a rule, and leaves with at least one recomputed cover.
- **What a full replay does**: it checks every leaf and, for each leaf the run evaluated, recomputes all registered observations and all recorded cover pieces. Leaves never evaluated are counted separately. Witnesses are taken as recorded, and `classify` is not run.
- **`PASS` alone says nothing about a number of roots.** That can be stated only when all of these hold:
  1. In format 0.5, the scan and the number n are written in the rule's `counts`, and each leaf concerned holds a cover of that scan
  2. Every leaf was replayed and the check passed
  3. A person has confirmed that the declarations (function, derivative, range, places not counted and so on) are what was intended

  Then, for every parameter value in each box the rule applies to, there are exactly n simple roots of the kind being counted. Pieces ruled out by `tests` may hold roots that are not counted. When you declare `tests`, also write the condition that keeps root windows out of them (`admit`). `admit` may be omitted, but then a window lying in such a place is counted. Do not extend the conclusion to undecided leaves or to leaves without a rule.
- To confirm that a ledger you received is the one that was published, compare it with a SHA-256 published in a separate place.

**What the check cannot tell you**

1. Whether the formula and the quantity measured fit the question
2. Whether the reasons for the exclusions and the reasoning in `classify` are right
3. Whether the declarations mean what they should: whether the declared derivative really is the derivative of the function; whether the ends of the range (`start`, `end`), the places not counted (`tests`) and the polynomial for near 0 and far away (`ends`) are as intended; whether the rules tie the witnesses a scan uses to their intended meaning; whether both sides of a `clip_ok` enclose the same quantity
4. When and by whom the ledger was made. If the decisions of two leaves are exchanged and the hash in the summary is updated, the ledger can still pass a replay, provided the exchanged leaves break no rule. Compare it with a SHA-256 published beforehand in a separate place

## 9. Versions and compatibility

| | software 1.0 | software 1.1 |
|---|---|---|
| Package version written in the ledger (`package_version`) | 0.3.2 | 1.1.0 |
| Ledger formats it can write | 0.3 | 0.3 (default), 0.4, 0.5 |
| Ledger formats it can read | 0.1, 0.2, 0.3 | 0.1 to 0.5 (fourteen fixed pairs of format and version) |
| Self-test | 60 tests | 117 tests |

- Every call of 1.0 works unchanged in 1.1. A format 0.3 `ledger.jsonl` is written with the same bytes apart from the package version in the header; the hash line of `CLAIMS.md` changes accordingly.
- **The checker of 1.0 refuses ledgers written by 1.1**, because the package version differs. Check a 1.1 ledger with 1.1.

**One number.** From 1.1 on, the published number and the package version are the same (1.1 = 1.1.0). Only for 1.0 was the package version 0.3.2. Versions 0.4.0 to 0.6.0 were intermediate and were not released.

**Added since 1.0**

| Intermediate version | Added |
|---|---|
| 0.4.0 | `roots1d.isolate`, `powi`, `horner`, the midpoint of an interval |
| 0.5.0 | Ledger format 0.4 (witnesses, rules, notes), `poly`, `shrink`, `clear_end`, `dyadic` |
| 0.6.0 | Ledger format 0.5 (scans, covers, `counts`), `to_cover`, `fraction`, `exact` |
| 1.1.0 | `decimal`, `decimals`, `significant`, `coarsen`, `matrix`, `expr`, checking of every leaf and the one-line command |

Each addition came from a record of where makers had stumbled in the experiments.

## 10. Tests

- The 117 self-tests are run in four combinations: Python 3.11 and 3.13, backends `stdlib` and `arb`. Success is `FAILURES 0`.
- Scripts that look for errors on purpose are run on both backends. They compare rounding, printing and positive definiteness (`fuzz_ge_1_1_0.py`), covers and tampered covers (`fuzz_ge_0_6_0_cover.py`) and root windows (`fuzz_ge_0_5_0.py`) with separate exact rational calculations.
- Ledgers written by earlier versions are confirmed to be read as the earlier version read them.
- Passing the self-test does not show that a user's formulas or decisions are right.

**Results (2026-12-24, on a research PC; the published zip itself, after the reviewers' findings were fixed)**

| Test | Environment | Result |
|---|---|---|
| 117 self-tests | Python 3.11 and 3.13 × `stdlib` and `arb` | `FAILURES 0` in all four |
| `fuzz_ge_1_1_0.py` (rounding, printing, positive definiteness; 2,000 trials with each of seeds 1 and 2) | 3.13, both backends | No error. The margin of positive definiteness equals the value computed over all vertices, up to order 3 |
| `fuzz_ge_0_6_0_cover.py` (covers and tampered covers; 300 trials with each of seeds 1 and 2) | Same | No error. The checks of rules and covers refused every tampered cover |
| `fuzz_ge_0_5_0.py` (root windows and others; 2,000 trials with each of seeds 1 and 2) | Same | No error |
| 67 ledgers written by earlier versions | 3.13 | Read as the earlier version read them |
| Examples of the Guide (Japanese and English, 5 each) | `stdlib` | Output as printed in the Guide |
| 12 copies, each with a different deliberate error | 3.13, `stdlib` | The self-test found all 12 |

`arb` was tested with `python-flint` 0.9.0. The 12 errors were chosen by the outside reviewer (Codex). The self-test of the previous candidate had missed 5 of them, so tests were added. The figure concerns those chosen errors; it does not mean that every error would be found.

**Outside review.** The reviewer (Codex) examined the published zip in its own environment and judged it fit to publish. The self-test passed on Python 3.11, 3.12 and 3.13 with both backends, and an independent comparison of the positive definiteness test on 1,127 matrices found no disagreement. Ten pairs of ledgers, written by software 1.0 and 1.1 from the same examples, differed only in the package version and the hash that follows from it. Python 3.10 and operating systems other than Linux were not tested.

## 11. Responsibility and licences

Package: MIT. Documents: CC BY 4.0. **Everything is provided as is, without warranty.** Responsibility for any result lies with the user. Do not make it the only basis for a decision that affects safety, human life or money. There is no such thing as "GeoEnclosure certification".

---

Draft and English version: Claude (Anthropic). Reviews of the Japanese version: Gemini (Google) and Codex (OpenAI, which also proposed revised wording). Policy, rulings and the decision to publish: the author.
