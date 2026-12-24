# GeoEnclosure Experiment 7-4 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. @DATE@.

This package holds the records behind the note `note/GeoEnclosure_Experiment_7-4_EN.md`, an additional report to GeoEnclosure Experimental Mathematics 7-3 (doi:@DOI73@). For 200 columns of the flux n₁, it encloses the energy V at the two neighbouring lattice points between which V changes from negative to positive along the valley followed from the reference flux of G. B. De Luca, E. Silverstein and G. Torroba, "A Frontier de Sitter model in M theory" (arXiv:2612.30255). The model is the work of those authors. They were not involved in this package. The evidence grade of the computational records is DIAGNOSTIC_ONLY.

**The two bundles and the GeoEnclosure component are not repeated here.** They are in the package of 7-3 (`primary/`, `check/`, `component/`), and were used without changing a character. `SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Place | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/`, `fig_7_4.py` | Figure 1 in English and Japanese, and its script |
| `drivers_7_4/` | The two scripts that choose the points and hand them to the bundles, and the report of the trial run |
| `ledger/ledger_primary.jsonl` | The production ledger of the primary bundle, 47 MB unpacked |
| `production/` | Logs, run records and the maker's own comparison, as received |
| `result_7_4/` | The tables of both bundles, the output of the audit's comparison and ledger reading, the report of production, and `key/`: the floating-point preview, sealed by hash before the runs |
| `result_7_3/primary/cells_main.csv` | The table of 7-3, needed by the comparison |
| `compare_7_4.py` | The comparison and the unsealing |
| `ledger_read_7_3/` | The audit's own reader of the ledger (written for 7-3) and its adapter for 7-4 |
| `preview_7_4_test/` | The floating-point test on 103 columns with n₂ = 2: `test_n2_2.json` holds, per column, k, n₁, the g_eff at which V = 0, the first lattice g_eff above it, and V there |
| `note_7_4/`, `review/` | Checks of review points and of the numbers in the two languages; the reviews with the audit's answers. The Muse review is a summary by the audit |
| `audit/` | Design, request, seal record, audit of the scripts, policy, drafts, and the script that built this package |

The Python files in `result_7_4/key/` and `preview_7_4_test/` keep the paths of the audit's workspace. They are included as a record, not to be run as they are.

## Columns of the tables

`cells_primary.csv` and `cells_check.csv`, one line per point:

| Column | Meaning |
|---|---|
| k | −100 to 99; n₁ = 2/3 + 4k/3 |
| i, j | The numbering of 7-3: i = k + 11; g_eff = 78800 + 8j + 6 for odd i, 78800 + 8j + 2 for even i |
| status | P: valley, V > 0. N: valley, V < 0 |
| v_lo, v_hi | Interval of V in units of 10⁻³⁶ M₄⁴ |
| stage, R, rho | Checker bundle only: the stage of precision and its settings |

`points.csv`: `g_neg`, `g_pos` are the two neighbouring g_eff in each column.

## Repeating the checks

From the top of the unpacked package, with Python 3 (numpy for the third, matplotlib for the fourth):

```
python3 -I compare_7_4.py
python3 -I ledger_read_7_3/read_ledger_7_4.py ledger/ledger_primary.jsonl result_7_4/primary/cells_primary.csv
python3 -I note_7_4/check_review_7_4.py
python3 fig_7_4.py en figure
```

The first three print the contents of `result_7_4/compare_7_4_output.txt`, `result_7_4/ledger_read_7_4_output.txt` (the number of seconds may differ) and `note_7_4/check_review_7_4_out.txt`. The second recomputes the conditions of every certificate in exact integer arithmetic and prints the number of errors (`nbad`), which is 0. It starts from the intervals of the derivatives and of V recorded in the ledger; it does not derive those intervals again.

## Running the bundles

The bundles were written by AI makers. If you run them, do so in an isolated environment. The commands are at the head of each script in `drivers_7_4/` and in `audit/`.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
