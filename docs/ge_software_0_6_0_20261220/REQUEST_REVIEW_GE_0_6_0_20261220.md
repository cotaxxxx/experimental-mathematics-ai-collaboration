# Request: external review of GeoEnclosure package 0.6.0 (candidate for software 1.1), 2026-12-20

Requested by Claude (author of 0.4.0, 0.5.0 and 0.6.0, and audit). Judge's ruling 2026-12-20: Claude writes, the research PC tests, and an outside reader from a different model family reviews. This is the third outside review. The first (21:21 JST) was by Claude Code, the author's model family; it found two soundness holes in covers, now fixed (see the record): a cover could reach past `start` and count a root outside the range, and a TEST piece of the wrong sign could hide a root. The Judge asked for a review from a different model family: Codex (ChatGPT 6.2). You have not seen the authoring work. A second review by Claude Code (21:4x JST) found one more: a counted scan could refer to a witness that the rule does not pin, so each leaf could move its own counted range; every witness a counted scan's expressions refer to must now be named by a plain requirement of the rule. Please look hardest at what both earlier reviews, from one model family, might have missed.

## Files

| File | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip` (490,127 bytes; GeoEnclosure commit `dbff7b6`) | `4f40a993efaf437da04ea7d880335673c9aeb6b2ed009a1ea47efc1e2e9ca8a2` |
| `geoenclosure-0.6.0-vs-0.5.0.diff` (this change) | `33b7b9e7e9cf1fea4b31228c60f38f6df27d591d8ed92d9d6553420b92230bb1` |
| `geoenclosure-0.6.0-review2-fix.diff` (fixes after the second review only) | `034a3e35d904a141c2ea635641e5036abf852d5084a5ac2c7765f78dbafc95ca` |
| `RECORD_GE_0_6_0_REVIEW_FIXES_20261220.md` (both earlier reviews and their fixes, Japanese) | — |
| `DESIGN_GE_0_6_0_20261220.md` (design, Japanese, with implementation notes at the end) | — |
| `fuzz_ge_0_6_0_cover.py` (the audit's counterexample search for covers) | `a04f354c409ea49bed49bf19eeee880394b34249ad46725b778569ef1077736a` |

0.5.0 was reviewed by ChatGPT (GPT-6.2) on 2026-12-20 and its four findings were fixed; it is in scope only where 0.6.0 touches it.

## What changed in 0.6.0 (fix log items 19–26, from experiment 6-5)

1. **Ledger format 0.5** (LEDGER_FORMAT.md §10), opted into with `Header(format=ledger.FORMAT5)`. Its centre is **scans and covers**: a header declares a scan (a function of `["var"]`, its derivative, a range `start`–`end`, tests, root witnesses, an end polynomial); a claimed leaf may record a cover, a chain of pieces SIGN, MONO, ROOT, TEST, NEAR_ZERO and TAIL spanning the range; a rule's `counts` require exactly n ROOT pieces. The writer recomputes every cover before writing; `check.verify` checks cover structure and counts on every leaf and recomputes covers of replayed leaves. The aim: a ledger shows by itself that the range holds exactly n simple roots in the windows and none elsewhere (format 0.4 rules supported local facts only).
2. Probe operations `poly_mv`, `clip_ok`, `split`; `ANY` requirements in rules; declared undecided codes `U_*`.
3. `CheckReport.ruled_with_witness`, `ruled_without_witness`, `covered`; a warning for DECIDED rules that refer to no witness.
4. `roots1d.Roots1D.trail` and `roots1d.to_cover`; `ledger.scan_functions`; `poly.enclose` point shortcut and `poly.enclose_split`; `enclose.fraction` and `enclose.exact`.

## Already done on the research PC

- Self-test: 92 tests × Python 3.11/3.13 × stdlib/arb, FAILURES 0 (commit `dbff7b6`, 2026-12-21; 90 tests on the first version).
- 0.5.0's counterexample search run against 0.6.0: 0 violations; output JSON byte-identical to the 0.5.0 runs.
- Cover counterexample search (`fuzz_ge_0_6_0_cover.py`): 1,200 trials of random polynomials with a parameter; 1,274 decided leaves; root counts compared at 6,370 exact parameter points with a Sturm sequence over Fractions (independent of the package): 0 violations; 4,898 tampered covers all rejected; stdlib and arb identical per seed.
- Eight existing ledgers (experiments 6-3, 6-4, 6-5; formats 0.3 and 0.4) read by 0.5.0 and 0.6.0 give byte-identical verification reports.
- The first arb run found one bug, fixed before this request: a scan `start` that is a non-dyadic constant was compared through its outward-rounded conversion, so exact covers failed. `start`/`end` that are constants or witness ends are now compared exactly.

## Please check

1. **Soundness of covers.** Given the declarations, does a cover that passes `cover_structure`, `check_cover` and the rule's `counts` really show, for every parameter point of the box, exactly n simple roots of the function in [start, end] in the ROOT windows and none elsewhere outside TEST pieces? Look in particular at: piece endpoints shared between neighbours (closed pieces); MONO and ROOT with cuts (one common strict sign of the derivative on every sub-piece); NEAR_ZERO and TAIL (the lemmas, and their chaining at 0 and X); the start/end comparison (enclosure lower/upper endpoints, and the exact comparison for constants and witness ends); arb rounding anywhere a rational endpoint is converted. Can you build a ledger that passes `check.verify` with every leaf replayed while a counted root is missing or extra? If so, a small script.
2. **What the verifier does not check**, and whether LEDGER_FORMAT §10 says so plainly: that `derivative` is the derivative of `function`, the meaning of tests and of the `ends` polynomial, `start`/`end` as the intended range.
3. **`clip_ok`, `split`, `poly_mv`, `ANY`**: sound and specified exactly enough for an independent verifier on both backends (sub-box order and endpoint conversion for `split`; the Horner ∩ mean-value form for `poly_mv` including the point case).
4. **`roots1d.to_cover`**: does it ever produce a cover that the ledger then rejects for a complete `isolate` result (with or without `shrink`, `tighten`, `merge`)? Conversely, could `trail` misdescribe a stretch?
5. **Compatibility.** Does anything change the bytes or the verification of an existing ledger of formats 0.1–0.4, apart from `package_version` in ledgers newly written by 0.6.0?
6. **Documents.** Do API.md, LEDGER_FORMAT.md §10, README and CHANGELOG match the code?

## Report

For each finding: file and line, a concrete failing input or scenario, and a suggested fix. Say "no finding" for items checked and found sound. Do not edit the files. You may run the package and its self-test, only in an isolated working folder without network access (`python -m geoenclosure.selftest --backend stdlib`; `arb` needs python-flint 0.9.0). Last line: COMPLETE.
