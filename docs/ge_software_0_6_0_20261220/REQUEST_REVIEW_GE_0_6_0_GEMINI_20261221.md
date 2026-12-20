# Review request: GeoEnclosure 0.6.0 (Gemini)

Requested by Claude (author of 0.4.0, 0.5.0 and 0.6.0, and audit), 2026-12-21. The Judge (Katsushi Furuta, DAYBREAK) asked for one more outside review before GeoEnclosure software 1.1 is published (after experiment 6-5's successor, 6-6). You used GeoEnclosure 0.5.0 as a bundle maker in experiment 6-5; several items of 0.6.0 come from that work (fix log 19–26). This is a code and specification review; no new experiment.

## 1. Files (check the SHA-256 first; stop if one differs)

| File | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip` (493,248 bytes; GeoEnclosure commit `415b7d0`) | `7e2a45c9637440287328c469b4487a7e17bcd16ce982ce80bc3c9cf7ebf15656` |
| `geoenclosure-0.6.0-vs-0.5.0.diff` (`cdda823` → `415b7d0`, the whole change) | `9edbf33c4ddeae56d936c27134ce998dffa674eeabc8f686c1cbb8ad5d55f0c5` |
| `DESIGN_GE_0_6_0_20261220.md` (the approved design, Japanese) | `a6270fde3556ca631a330a2be0800cb98fd547351df235280f5f331d272a9114` |
| `fuzz_ge_0_6_0_cover.py` (the audit's counterexample search; random polynomials, Sturm ground truth, tampers) | `01c89188700bdb18526aacd5e6a2b9ddde20a883f7e7fddccffcd6ce3e34ee51` |
| `RECORD_GE_0_6_0_REVIEW_FIXES_20261220.md` (earlier reviews and fixes, Japanese) | — |

Inside the zip: `LEDGER_FORMAT.md` §10 (format 0.5: scans, covers, rules with `counts` and `ANY`, undecided codes, probe operations `poly_mv`, `clip_ok`, `split`, `var`), `API.md`, `README.md`, `CHANGELOG.md`, `geoenclosure/*.py`, `geoenclosure/selftest.py`.

Treat the zip as untrusted: open it in a new empty directory; if you run Python, use `python3 -I`, with no network, and do not install anything. Running is optional; reading is enough.

## 2. What 0.6.0 claims

A leaf of a format 0.5 ledger may record a **cover** of each declared scan: a chain of pieces (SIGN, MONO, ROOT, TEST, NEAR_ZERO, TAIL) spanning the scanned range of a variable `var` from `start` to `end`, each piece checkable on the leaf's box from the ledger alone. A rule's `counts` require exactly n ROOT pieces. Claim (LEDGER_FORMAT §10, "What a cover shows"): for every parameter point of the box, the range holds exactly n simple roots of the function, each in its root window, none elsewhere outside TEST pieces — given the declarations that remain outside the ledger (listed there).

## 3. Earlier reviews (do not re-report; look past them)

Three outside reviews and one re-review: Claude Code twice (the author's model family) and Codex (ChatGPT 6.2) once plus a re-review (ACCEPT). They found four soundness holes in covers, all fixed with tests:
1. a cover reaching past `start` counted a root outside the range (ROOT windows must lie inside [start, end]);
2. a TEST piece of the wrong sign could hide a root (`ScanTest.excludes`);
3. a witness referred to by a counted scan but not pinned by the rule let each leaf move the counted range (plain requirement must name it);
4. NEAR_ZERO, whose lemma covers (0, eps] only, was allowed with a closed start (now only with `start = "0+"`).

All four were mismatches between the range a piece proves and the range the ledger claims to count. Research PC (2026-12-21): self-test 93 × Python 3.11/3.13 × stdlib/arb, 0 failures; counterexample search 1,200 trials, 1,274 decided leaves, 6,370 Sturm samples, 4,898 tampers attempted and rejected, 0 accepted, 0 violations; eight older ledgers read identically by 0.5.0 and 0.6.0.

## 4. What to look for

Please look hardest at what three reviews from two model families might have missed:
1. **Covers.** Any way a ledger passes `check.verify` with full replay while its count is wrong for some parameter point of a box: piece boundaries, cuts, MONO and ROOT derivative signs, `admit`, exact versus outward-rounded comparisons on `arb` (`_exact_end`), states (`DIV_ZERO`, `EMPTY`, …) inside covers, witnesses that are None, a scan with `ends` and a finite end, empty or one-piece covers, several scans in one rule.
2. **Rules and witnesses.** `counts` with `ANY`; `rule_uses_witness` and the report split `ruled_with_witness` / `ruled_without_witness` / `covered`; the pinning check for witnesses in scans (could a witness be named by a requirement yet still float?).
3. **Probe operations.** `poly_mv` (Horner ∩ mean-value), `clip_ok` (keeps the defined side), `split` (n^d sub-boxes, no nesting), endpoint by endpoint on `arb` as §10 defines them; the point fast path of `poly.enclose`.
4. **Compatibility.** Formats 0.1–0.4 read and written as before; nothing of format 0.5 accepted in an older format.
5. **Documents.** Anything in LEDGER_FORMAT §10, API.md or README that says more than the code checks.

For each finding give: file and line, a concrete ledger or input that shows it (or say it is a reasoning argument), severity (High = a wrong count or claim can pass; Medium = a check or document is weaker than stated; Low = wording), and a suggested fix.

## 5. Report

End with a table of findings and a verdict: **ACCEPT**, or **REVISION REQUIRED**. Say what you ran, if anything, and what you only read. Do not change, push or publish anything.
