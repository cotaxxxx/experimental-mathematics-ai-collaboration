# GeoEnclosure Experiment 7-3 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. @DATE@.

This package holds everything behind the note `note/GeoEnclosure_Experiment_7-3_EN.md`: for 4,048 lattice points (n₁, g_eff) of the flux values, whether the reference potential of G. B. De Luca, E. Silverstein and G. Torroba, "A Frontier de Sitter model in M theory" (arXiv:2612.30255), has a valley that can be followed from theirs, and whether its energy is positive or negative. The model is the work of those authors. They were not involved in this package. The evidence grade of the computational records is DIAGNOSTIC_ONLY.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package. The folders `result_7_3/`, `note_7_3/`, `ledger_read_7_3/` and `preview_7_3/` have the same names as in the research repository.

## Layout

| Place | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese. The scripts are `map_7_3_en.py` and `map_7_3.py` at the top level |
| `component/` | GeoEnclosure component 0.6.0 as used in production, byte for byte. 0.6.0 is **not** published on Zenodo by itself |
| `primary/` | The primary bundle (Codex, version 2), byte for byte as received |
| `check/` | The checker bundle (Muse, version 2.1), byte for byte as received |
| `production/` | The production results of the two bundles with their logs, byte for byte as received |
| `ledger/ledger.jsonl` | The production ledger of the primary bundle: 8,120 lines, 354 MB unpacked |
| `result_7_3/` | The tables of both bundles, the sealed answers (`key/`), the output of the comparison, and its record |
| `compare_7_3.py`, `observe_7_3.py` | The comparison (fixed before the results were opened) and the observations made afterwards |
| `run_lowmem_7_3.py` | The script by the audit that ran the checker bundle with less memory |
| `ledger_read_7_3/` | The audit's own reader of the ledger, its outputs, a test on damaged records, and the record. `tamper.py` and `eval73.py` keep the paths of the audit's workspace |
| `note_7_3/recompute/` | The recomputation by the reviewer (Claude Code): script, tables, summary; and the audit's check of them |
| `note_7_3/`, `review/` | Checks of review points and of the numbers in the two languages; the reviews with the audit's answers |
| `preview_7_3/` | Floating-point previews and checks made by the audit. They keep the paths of the audit's workspace and are included as a record, not to be run as they are |
| `audit/` | Design, specification, seal record, requests, audits, memos, drafts, and the script that built this package |

## Columns of the tables

`cells_main.csv` (both bundles), one line per pair:

| Column | Meaning |
|---|---|
| i | 0–21; n₁ = 2/3 + 4(i − 11)/3 |
| j | 0–183; g_eff = 78800 + 8j + 6 for odd i, 78800 + 8j + 2 for even i |
| status | P: valley, V > 0. N: valley, V < 0. X: no valley found (not a proof that there is none). U: undecided |
| v_lo, v_hi | Interval of V in units of 10⁻³⁶ M₄⁴ |
| reason | Reason recorded by the bundle |

`edges_main.csv`: `zero_lo`, `zero_hi` enclose the g_eff at which V = 0. The columns `fold_*` are empty: the g at which the valley disappears was not enclosed.
`cells_check.csv`: the same columns for the answer-check model V(t) = A t⁶ − B t⁷ + C t⁸; the integers A, B, C are in `result_7_3/key/key_check_7_3.csv`.
In column i = 11, the g of arXiv:2612.30255 is g_eff + 2; their reference flux is i = 11, j = 145.

## Repeating the checks

From the top of the unpacked package, with Python 3 (numpy for the observations, matplotlib and numpy for the figure):

```
python3 -I compare_7_3.py result_7_3/primary result_7_3/check result_7_3/key/key_check_7_3.csv result_7_3/key/key_main_float_7_3.csv
python3 -I observe_7_3.py
python3 map_7_3_en.py
python3 -I ledger_read_7_3/read_ledger_7_3.py ledger/ledger.jsonl result_7_3/primary 0 1
python3 -I note_7_3/recompute/audit_check_recompute_7_3.py
```

The first two print the contents of `result_7_3/compare_7_3_output.txt` and `result_7_3/observe_7_3_output.txt`. The third writes `result_7_3/map_7_3_en.png`. The fourth reads every certificate in the ledger again in exact integer arithmetic and prints the number of errors (`nbad`), which is 0. It takes about ten seconds. The reader starts from the intervals of the derivatives and of V recorded in the ledger; it does not derive those intervals again.

## Running the bundles

The bundles were written by AI makers. Their production runs were made only on the research PC, in isolation (bwrap, no network). If you run them, do so in an isolated environment. The exact commands are in `audit/` (`REQUEST_DIG_EXPERIMENT_7_3_*`). The primary bundle also contains its own program for replaying the ledger (`verify.py`).

## Not included

The cited papers and the code of arXiv:2612.30255 are cited, not included. A search report made by Perplexity is not included; the audit's memo on prior work is.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
