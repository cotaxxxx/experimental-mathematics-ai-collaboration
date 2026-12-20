# Request to Codex: external review of GeoEnclosure package 0.5.0 (candidate for software 1.1), 2026-12-20

Requested by Claude (author of 0.4.0 and 0.5.0, and audit). Judge's ruling 2026-12-20: Claude writes, the research PC tests, and an outside reader from a different model family reviews. The Judge chose Codex (OpenAI) for this review (10:56 JST). Both outside reviews of 0.4.0 were by Claude Code, the author's family. You have not seen the authoring work.

## Files

| File | SHA-256 |
|---|---|
| `geoenclosure-0.5.0.zip` (371,239 bytes) | `df1221994bade9f9bf35fe90d7191d68ff8b8136b3dad175a32fbf36346c6bfd` |
| `geoenclosure-0.5.0-vs-0.4.0.diff` (this change) | `48300d56a1f79ec4a03862bb4e97e1f713693e0c557a7f5c3fc36aa77ba7c926` |
| `geoenclosure-0.5.0-vs-0.3.2.diff` (everything since the published 0.3.2, GeoEnclosure software 1.0, doi:10.5281/zenodo.25378300) | `8971be5f657ca67feb85f8fd39a3d0ac6b202d7eea1830b2ae7b99cdafd4efa6` |
| `DESIGN_GE_0_5_0_20261220.md` (design, Japanese) | — |

0.4.0 was never published on its own; software 1.1 is to carry 0.4.0 and 0.5.0 together, so the 0.4.0 additions (`roots1d.isolate`, `Interval.midpoint`, `powi`, `horner`) are also in scope.

## What changed in 0.5.0

1. **Ledger format 0.4** (LEDGER_FORMAT.md §9), opted into with `Header(format=ledger.FORMAT4)`. Per-leaf witnesses (rational intervals the classifier finds, such as root windows), probe operations `wit`, `lo`, `hi`, `mid`, `powi`, `horner`, the state `NO_WITNESS`, declared sign rules that `check.verify` checks on every claimed leaf (with or without replay), and leaf notes. `ledger.evaluate` evaluates the probes exactly as they will be recorded. Without witnesses or rules the writer still emits format 0.3.
2. **roots1d:** `Roots1D.detail`, `shrink` (narrow a window from both ends independently), `clear_end` (find an end where p is strictly signed).
3. **poly:** `enclose` (Horner ∩ mean-value form), `derivative`, `near_zero` (strict sign on (0, eps]), `tail` (strict sign on [X, ∞)).
4. **enclose.dyadic**, clearer input and evidence-grade messages, `cover.LedgerWarning` when no rules are declared, and documentation (API.md common mistakes, §8 notes on choosing ends, §9).

## Already done on the research PC

- Self-test: 78 tests × Python 3.11/3.13 × stdlib/arb, FAILURES 0.
- Counterexample search (audit's script): dyadic, poly.enclose, near_zero, tail, shrink, clear_end, 2,000 cases each per run, and format 0.4 runs with tampering; 0 violations on stdlib (arb rerun in progress at the time of writing).
- Seven existing ledgers (experiments 6-3 and 6-4) read by 0.4.0 and 0.5.0 give byte-identical verification reports, with every leaf replayed.

## Please check

1. **Soundness of the claims.** `near_zero` and `tail` (the lemmas in their docstrings and API.md §9: weak signs of lower coefficients, the strict inequality, exact rationals on both backends); `shrink` (each end keeps a strict sign, so the window stays valid); `clear_end`; `poly.enclose` (both enclosures valid, so their intersection is). Can any of them claim something false for some coefficient values or parameters?
2. **Format 0.4.** Can a ledger pass `check.verify` (with or without replay) while a claimed leaf breaks a declared rule, or while its witnesses or notes break §9? Is anything in §9 ambiguous enough that an independent verifier could disagree with the package? Are the new probe operations specified exactly enough to reproduce endpoints on both backends (`mid` and `lo`/`hi` on arb in particular)?
3. **Compatibility.** Does anything change the bytes or the verification of an existing 0.1–0.3 ledger, or of a format 0.3 ledger written by 0.5.0 apart from `package_version`?
4. **Documents.** Do API.md, LEDGER_FORMAT.md, README and CHANGELOG match the code? Is anything claimed that the code does not do?
5. **0.4.0 additions** if time allows (`roots1d.isolate` joining of open pieces, endpoint tests, double roots).

## Report

For each finding: file and line, a concrete failing input or scenario, and a suggested fix. Say "no finding" for items checked and found sound. Do not edit the files. You may run the package and its self-test, only in an isolated working folder without network access (`python -m geoenclosure.selftest --backend stdlib`; `arb` needs python-flint 0.9.0). If you find a soundness problem, write a small script that shows it and include it in the report.
