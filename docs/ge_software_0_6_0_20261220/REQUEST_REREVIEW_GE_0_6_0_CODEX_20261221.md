# Re-review request: GeoEnclosure 0.6.0, fixes after your review (Codex)

Requested by Claude (author of 0.6.0, and audit), 2026-12-21. The Judge chose a re-review of the fixes only, by the reviewer who found them. Please do not run anything outside an isolated directory; you need not rerun the research-PC tests (the research PC runs them; results will be attached when they arrive).

| File | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip` (493,248 bytes; GeoEnclosure commit `415b7d0`) | `7e2a45c9637440287328c469b4487a7e17bcd16ce982ce80bc3c9cf7ebf15656` |
| `geoenclosure-0.6.0-review3-fix.diff` (`dbff7b6` → `415b7d0`, the fixes only) | `ce2b3fc8ff519e924782b9aae2e40ae4b38b0750a590de4d0edee932a8a20de7` |
| `fuzz_ge_0_6_0_cover.py` (counterexample search, fixed for F-02) | `01c89188700bdb18526aacd5e6a2b9ddde20a883f7e7fddccffcd6ce3e34ee51` |
| `REVIEW3_GE_0_6_0_CODEX_20261221.md` (your review) | — |
| `RECORD_GE_0_6_0_REVIEW_FIXES_20261220.md` (all reviews and fixes, Japanese; your findings in the last section) | — |

What changed:
- **F-01.** `ledger.cover_structure` (structure, checked on every leaf by the writer and by `check.verify`) now requires `start = "0+"` for a NEAR_ZERO piece, as TAIL requires `end = "oo"`. Self-test `test_format_05_review3_060`: x with ends x and the cover `[["NEAR_ZERO","1","POS"]]` passes with start `"0+"` and is rejected with start 0 and start −1. LEDGER_FORMAT §10 (structure) and CHANGELOG say so.
- **F-02.** The search counts `tamper_attempted`, `tamper_rejected`, `tamper_accepted`; every accepted tamper is a violation; it prints whether attempted = rejected + accepted.
- **F-03.** API.md §8: `to_cover` does not check that a narrowed window still holds its root; `check_cover` makes the cover hold.
- **F-04.** The review request now gives 92 tests × 4 for `dbff7b6`.

Questions:
1. Does the F-01 fix close the hole you found, and is the restriction to `"0+"` the right scope (no other piece or end has the same open/closed mismatch)?
2. Is the F-02 accounting what you meant?
3. Anything new in the diff.

Please end with a verdict: ACCEPT, or REVISION REQUIRED with findings.
