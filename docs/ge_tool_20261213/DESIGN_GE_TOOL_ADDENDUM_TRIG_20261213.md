# Design addendum: sin, cos and atan in the GeoEnclosure package (2026-12-13)

Design: Claude (audit, "chat" in the records). Ruling: Judge, 2026-12-13 22:3x JST (`JUDGE_RULING_GE_TOOL_FORM_SCOPE_20261213.md`, last section). English is canonical. This follows the exp/log addendum (`DESIGN_GE_TOOL_ADDENDUM_EXP_LOG_20261213.md`) and uses the same idea: endpoints are **defined values on the 2^-p grid**, so any correct implementation, including an independent checker, reproduces them exactly.

## Versions

- Package **0.3.0**. Ledger format **`geoenclosure/0.3`** = `geoenclosure/0.2` plus three unary probe operations and one state. Nothing else changes.
- 0.3.0 writes only `geoenclosure/0.3` and reads 0.1, 0.2 and 0.3 with their own grammars and version pairs (`0.1`/`0.1.0`, `0.2`/`0.2.0`, `0.3`/`0.3.0`, and the matching `CLAIMS.md` titles). `sin`, `cos`, `atan` and the new state are invalid in 0.1 and 0.2 at any nesting depth.

## API

| Call | Contract |
|---|---|
| `sin(x: Interval) -> Interval` | Enclose sin on the interval. Raise `ValueError` if an endpoint has absolute value greater than 1024. |
| `cos(x: Interval) -> Interval` | Enclose cos on the interval. Same range limit. |
| `atan(x: Interval) -> Interval` | Monotone: [down(atan lo), up(atan hi)]. No range limit. |

## Endpoint values (both backends)

For a rational q let `down_f(q)` and `up_f(q)` be the lower and upper grid values of f(q):

- **stdlib**: s = 2^p, k = ⌊s·f(q)⌋, down = k/s, up = (k+1)/s. Exact cases: sin(0) = 0, cos(0) = 1, atan(0) = 0 (both directions). For rational q ≠ 0, sin q, cos q (Lindemann) and atan q (Lambert: tan of a nonzero rational is irrational) are irrational, so the floor is unique. A correct method refines a rigorous enclosure until the floor is unique; document it in API.md.
- **arb**: on each radius-zero endpoint v at working precision p, `v.sin()`, `v.cos()`, `v.atan()`; `lower()` for down and `upper()` for up, exactly once.

## Intervals

- `atan([a,b]) = [down_atan(a), up_atan(b)]`.
- `sin([a,b])`:
  - hi = 1 if [a,b] contains a point π/2 + 2kπ (k integer); otherwise hi = max(up_sin(a), up_sin(b)).
  - lo = −1 if [a,b] contains a point −π/2 + 2kπ; otherwise lo = min(down_sin(a), down_sin(b)).
- `cos([a,b])`:
  - hi = 1 if [a,b] contains a point 2kπ; otherwise hi = max(up_cos(a), up_cos(b)).
  - lo = −1 if [a,b] contains a point π + 2kπ; otherwise lo = min(down_cos(a), down_cos(b)).
- Containment is a **mathematical** test. The critical points are irrational except 0 (for cos, k = 0), so a rational endpoint never equals a nonzero critical point and the test is decided exactly by refining a rigorous enclosure of π until it separates. The point 0 belongs to [a,b] exactly when a ≤ 0 ≤ b. Never decide containment with floating point or a fixed approximation of π. This keeps lo and hi identical across implementations.
- When a = b the result is [down_f(a), up_f(a)] (or the exact value at 0).

## Ledger probe language (§7, format 0.3)

| Array | Enclosed quantity |
|---|---|
| `["sin",u]`, `["cos",u]` | Sine, cosine. An endpoint of u with absolute value greater than 1024 gives `"TRIG_RANGE"`. |
| `["atan",u]` | Arctangent. |

State strings propagate as in §7 and provide no evidence. Add exact replay examples at p = 4 and p = 32 for each operation, including an interval containing π/2 and one containing π, in the same style as the exp/logp table.

## Documents

- Fold in the pending README items 5–12 of `REQUEST_ASTRA_GE_DOCS_AFTER_TRIAL_20261213.md` (addendum 93f1cbb).
- Add a short README example with an angle (for example, counting solutions of an equation in θ), and state that angles are in radians.
- Update the list of operations everywhere it appears (README, API.md, LEDGER_FORMAT.md).

## Self-tests and acceptance

- Self-tests for the three operations on both backends: exact points, monotone and non-monotone intervals, intervals containing each kind of critical point, endpoints very close to π/2 and π (straddling by adjacent multiples of 2^−256), the range limit and its state, replay of all new probes, rejection in 0.1 and 0.2 ledgers, and reading of 0.1 and 0.2 ledgers.
- Compare stdlib floors with a high-precision Arb reference, as for exp/logp.
- Re-run the existing self-tests and the Worked Example 1 acceptance (both backends) on 0.3.0 with newly registered 0.3 headers; the results must be unchanged (roots=5, undecided 0).
- The independent ledger checker (Muse) is updated from the 0.3 format document alone (fix4).
