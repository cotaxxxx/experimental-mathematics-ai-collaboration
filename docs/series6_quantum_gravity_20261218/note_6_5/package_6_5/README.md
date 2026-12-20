# GeoEnclosure Experiment 6-5 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-20.

This package holds everything behind the note `note/GeoEnclosure_Experiment_6-5_EN.md`: the quantum-corrected model of 6-1 made to rotate (m(r) = r³/(r³ + w(r + γ)) in the Gürses–Gürsey form, γ = 9/2), and a count, in each of 64 × 64 closed cells of the parameter plane (w, a) ∈ [0, 8/5] × [0, 5/4], of five numbers of the equatorial plane: horizons h, light rings on each branch p₊ and p₋, and ISCO-type points (simple roots of dE/dr = 0) on the prograde and retrograde families i₊ and i₋. Two independent bundles counted; the check model (γ replaced by 0) has a sealed answer. Evidence grade DIAGNOSTIC_ONLY: nothing here is claimed as proved.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese, with its script. It is drawn from the tables in `results/` |
| `primary/` | The primary bundle (version 2.1, the accepted one) as received from its maker (Gemini), byte for byte; and the component it used, GeoEnclosure 0.5.0, byte for byte (`geoenclosure-0.5.0.zip`). 0.5.0 is **not** published on Zenodo; its design, ruling, tests and review records are in `audit/ge_software_0_5_0_20261220/` |
| `check/` | The checking bundle (version 2, the accepted one) as received from its maker (Muse), byte for byte |
| `results/primary_full/` | The primary bundle's production run: `full_main_ledger/` and `full_check_ledger/` (ledger and CLAIMS each), the run logs, and the outputs of the full replay of the claimed leaves (`verify_all_6_5.py`) |
| `results/` | The four production cell tables (`primary_*`, `checker_*`), the checking bundle's run logs, the comparison outputs, the output of the audit's check of every number quoted in the note (`check_numbers_6_5_output.txt`), and `answer_key/` (the sealed answer, the curves and log behind it, the script that made it, the audit's floating-point cross-check, and the floating-point preview of the main model with its script) |
| `chat_checks/` | The comparison script, the script that rechecks every number in the note, the leaf-replay script, the audit's sympy checks of the checking bundle's formulas, and the audit's check of review 1's counterexamples |
| `audit/` | Plan, design, seal record, requests, audits, research-PC records, result record, memo, review log and reviews, the Judge's rulings, the component fix log, and the records of component 0.5.0 |

## Reproducing the comparison, the numbers and the figure

All commands are run from the top of the unpacked package, with Python 3 and no extra packages (the figure needs matplotlib and numpy).

```
python3 -I chat_checks/compare_6_5.py results/primary_cells_main.csv results/checker_cells_main.csv > compare_main.json
python3 -I chat_checks/compare_6_5.py results/primary_cells_check.csv results/checker_cells_check.csv results/answer_key/ANSWER_KEY_6_5_CHECK_GAMMA0.csv > compare_check.json
python3 -I chat_checks/check_numbers_6_5.py results > check_numbers_6_5_output.txt
python3 -I figure/make_figure_6_5.py results .
```

The outputs are byte-identical to the files of the same names in `results/` and `figure/`. To regenerate the sealed answer and the preview, see `results/answer_key/make_answer_key_6_5.py` and `float_6_5.py` (they need mpmath and sympy).

## Replaying the ledgers

`chat_checks/verify_all_6_5.py` passes every claimed leaf of one ledger to `check.verify` of component 0.5.0, which recomputes each observable and checks it against the rules. It needs the component (unpack `primary/geoenclosure-0.5.0.zip`) on `PYTHONPATH`:

```
python verify_all_6_5.py results/primary_full/full_main_ledger arb REPORT.json
```

On the research PC this printed `PASS unruled=0 replayed_all=True` for both ledgers (4,908 and 2,022 claimed leaves). The replay checks that the ledgers are consistent with themselves and their rules; it is not an independent proof. The rules of format 0.4 check local facts of each window; that there is no root outside the windows is decided inside the classifier and is not in the ledgers (see §7 of the note).

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap, no network). If you run them, do so in an isolated environment. The primary bundle needs the 0.5.0 component on `PYTHONPATH` and uses the Arb backend (python-flint). See `audit/series6_quantum_gravity_20261218/REQUEST_DIG_EXPERIMENT_6_5_PRIMARY_TRIAL_AND_FULL_20261220.md` and `REQUEST_DIG_EXPERIMENT_6_5_CHECK_FULL_20261220.md` for the exact commands, and `RECORD_DIG_EXPERIMENT_6_5_PRODUCTION_HASHES_20261220.md` for the hashes of the outputs.

## Not included

The cited papers are cited, not included. Earlier versions of the two bundles and of the sealed answer, which were not accepted or not used, are not included; their hashes and the reasons are in the audit records. A verification script supplied by review 1 was not run by the audit and is not included; the audit's own check of review 1's counterexamples is `chat_checks/chat_check_review1_6_5.py`. The records in `audit/` are mostly in Japanese; the note is the English account.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
