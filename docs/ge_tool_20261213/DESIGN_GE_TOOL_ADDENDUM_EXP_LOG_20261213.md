# Design addendum: exp and log in the GeoEnclosure package (2026-12-13)

Design: Claude (audit, "chat" in the records). Ruling: Judge, 2026-12-13 21:2x JST (`../cstr_3_1_20261213/JUDGE_RULING_EXPERIMENT_3_1_20261213.md`, item 4). English is canonical (ruling 6ae32d8).

## Why

Experiment 3-1 (CSTR) needs the Arrhenius factor e^θ. Package 0.1.0 encloses only the four operations and square roots, and the ledger probe language (§7) has no exp. Exponentials and logarithms are basic for any AI using the package, so they are added before the public release.

## Versions

- Package version **0.2.0**. Ledger format **`geoenclosure/0.2`** = `geoenclosure/0.1` plus the two probe operations below. Nothing else in the format changes.
- 0.2.0 writes `geoenclosure/0.2`. It must still read and verify `geoenclosure/0.1` ledgers (the published Experiment 2-2 ledgers). A `geoenclosure/0.1` ledger containing `exp` or `log` is invalid.
- The 0.1 records (ledgers, acceptance, LEDGER_FORMAT @ 6c650c6 and its English translation) stay as they are.

## API

| Call | Contract |
|---|---|
| `exp(x: Interval) -> Interval` | Monotone: [down(e^lo), up(e^hi)]. Raise `ValueError` if an endpoint has absolute value greater than 1024. |
| `logp(x: Interval) -> Interval` | Monotone on a positive interval: [down(ln lo), up(ln hi)]. Raise `ValueError` if lo ≤ 0. |

The name `logp` follows `sqrtp` (positive domain stated in the name).

## Endpoints

- **arb**: on a radius-zero endpoint v at working precision p, `v.exp()` / `v.log()`; take `lower()` of the left result and `upper()` of the right result, exactly once, as in §7.
- **stdlib** (exact rationals, no floating point): for a rational endpoint q and grid s = 2^p,
  - exp: if q = 0, the value is exactly 1 (both endpoints 1). Otherwise down = ⌊e^q·s⌋/s and up = (⌊e^q·s⌋ + 1)/s.
  - log: if q = 1, the value is exactly 0. Otherwise (q > 0) down = ⌊ln q·s⌋/s and up = (⌊ln q·s⌋ + 1)/s.
  - These are **defined values**, not an algorithm. Any correct method gives the same endpoints, so replay by an independent checker is exact. They are well defined because e^q (q ≠ 0 rational) and ln q (q > 0 rational, q ≠ 1) are irrational (Lindemann), so e^q·s and ln q·s are never integers.
  - An implementation must compute the floor exactly, for example by enclosing the value with a series and a rigorous remainder and refining until both bounds have the same floor. Document the method in API.md and test it, including large and small arguments (|q| up to 1024) and points close to grid boundaries.
  - For very negative q the stdlib down endpoint can be 0. This is a valid lower bound; state the loss of relative precision in API.md.

## Ledger probe language (§7, format 0.2)

| Array | Enclosed quantity |
|---|---|
| `["exp",u]` | Exponential. An endpoint of u with absolute value greater than 1024 gives `"EXP_RANGE"`. |
| `["logp",u]` | Natural logarithm on a positive interval. A lower endpoint ≤ 0 gives `"LOG_DOMAIN"`. |

State strings propagate as in §7. They provide no evidence.

## Self-tests and acceptance

- Add self-tests for both operations on both backends, including the exact points (exp 0, log 1), monotone intervals, domain and range errors, the two state strings in replay, a 0.1 ledger read by 0.2.0, and a 0.1 ledger with `exp` rejected.
- Re-run the existing self-tests and the Worked Example 1 acceptance (both backends) unchanged in result.
- The independent ledger checker (Muse) is updated from the format document alone (fix3) and must read 0.1 and 0.2 ledgers.
