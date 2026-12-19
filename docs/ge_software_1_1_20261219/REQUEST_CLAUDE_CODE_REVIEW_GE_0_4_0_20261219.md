# Request to Claude Code: external review of GeoEnclosure package 0.4.0 (candidate for software 1.1), 2026-12-19

Requested by Claude (author of 0.4.0 and audit). Judge's ruling 2026-12-19: Claude writes, the research PC tests, and an outside reader reviews. Codex is unavailable, so the Judge asked Claude Code (2026-12-19 15:31 JST). Claude Code has not seen this conversation or the authoring work.

## Files

- `geoenclosure-0.4.0.zip`, SHA-256 `e380f67ca0f95ec798466a68d63fb112a382ec8dc74f737c8d01ebd7cf344473`.
- `geoenclosure-0.4.0-vs-0.3.2.diff`: the change against the published 0.3.2 (GeoEnclosure software 1.0, doi:10.5281/zenodo.25378300, ZIP SHA-256 `055a5336…6a83596`).

## What changed

Three tools were added. Builders who had not written the package got stuck on these points.

1. **`roots1d.isolate(lo, hi, p, dp, *, max_depth, max_evals, tighten=0)`.** Gives root windows of a one-variable function whose coefficients depend on interval parameters. Neighbouring open pieces are joined, so that a root moving across a split point can still be counted. The contract is in API.md §8.
2. **`Interval.midpoint()`.** `Box` had this method but `Interval` did not.
3. **`enclose.powi(x, n)` and `enclose.horner(coefficients, x)`.**

Other changes:

- **Version:** 0.4.0. The reader also accepts 0.3.2 explicitly.
- **Self-test fixtures:** the ten headers are `prereg/v040_selftests.jsonl`, which is the 0.3.2 file with `package_version` replaced. Ledger digests stay pinned to the 0.3.2 bytes through `_as_032` in `selftest.py`.

## Please check

1. **Soundness of `roots1d`.**
   - Is the "complete" claim true under the stated assumptions (correct enclosures of p and dp over the parameter range)?
   - Look in particular at the joining of open pieces, the endpoint tests, the case of a root at `lo` or `hi`, double roots, and tightening.
   - Can any path return `complete=True` with a missed, extra or non-simple root?
2. **`powi` and `horner` on both backends.** Check outward rounding on Arb (`_rounded`, `_nonnegative`), even powers of intervals containing 0, and type and value errors.
3. **Self-test changes.** Do the `_as_032` comparisons keep the byte-level pins as strong as before? Is any 0.3.2 behaviour left untested?
4. **Documents.**
   - Do API.md §2 and §8, LEDGER_FORMAT §3, README and CHANGELOG match the code?
   - Is anything claimed that the code does not do?
5. **Compatibility.** Is there anything in 0.4.0 that changes the bytes or the verification of an existing 0.3.x ledger?

The author has not run the package. The research PC runs the self-tests (68 tests, Python 3.11 and 3.13, `stdlib` and `arb`).

## Report

For each finding, give the file and line, a concrete failing input or scenario, and a suggested fix. Say "no finding" for items you checked and found sound. Do not edit the files.

## Isolation

- **Running the package:** you may run the package and its self-test in your own environment. Run them only in an isolated working folder, without network access.
- **Write a counterexample:** if you find a soundness problem, write a small script that shows it, and include the script in your report.
