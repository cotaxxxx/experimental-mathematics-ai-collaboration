# GeoEnclosure Experiment 6-2 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-19.

This package holds everything behind the note `note/GeoEnclosure_Experiment_6-2_EN.md`: counting the fixed points of asymptotically safe gravity (Donà–Eichhorn–Percacci, one-loop type II and the perturbative approximation) cell by cell over (N_S, N_D) ∈ [0, 64] × [0, 32] with N_V = 12, with two independent bundles and a sealed answer for the perturbative model. Evidence grade DIAGNOSTIC_ONLY: nothing here is claimed as proved.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese, with the scripts that draw it from the four cell tables |
| `primary/` | The primary bundle, versions 1–3, as received from its maker (Gemini), byte for byte; and the package it used, GeoEnclosure software 1.0 (package 0.3.2), byte for byte as published (doi:10.5281/zenodo.25378300) |
| `check/` | The check bundle, versions 1–3, as received from its maker (Muse), byte for byte |
| `results/primary_full/` | The primary bundle's full runs: cell tables, ledgers and CLAIMS for the main model (`dep_1loop`) and the check model (`dep_pert`) |
| `results/check_full/` | The check bundle's full-run cell tables (`cells_main.csv`, `cells_check.csv`) |
| `results/` | The comparison output (`compare_main.json`, `compare_check.json`) and an earlier overview figure with its script |
| `chat_checks/` | The sealed answer as sealed (`SEALED_6_2_answer_key.zip`) and opened, the script that generated it, the comparison script, the two post-hoc check scripts with their outputs and a note on them, and the audit's transcription of the one-loop model used for the floating-point reference values |
| `audit/` | Design, seal record, requests, audits, research-PC records, comparison record, review log and reviews, prior-work notes, the Judge's rulings, and the package fix log |

## Reproducing the comparison

All commands are run from the top of the unpacked package, with Python 3 and no extra packages.

```
python3 -I chat_checks/compare_6_2.py results/primary_full/dep_1loop/cells_dep_1loop.csv results/check_full/cells_main.csv > compare_main.json
python3 -I chat_checks/compare_6_2.py results/primary_full/dep_pert/cells_dep_pert.csv results/check_full/cells_check.csv chat_checks/ANSWER_KEY_6_2_CHECK_MODEL.csv > compare_check.json
python3 -I chat_checks/make_answer_key_6_2.py ANSWER_KEY_6_2_CHECK_MODEL.csv
python3 -I chat_checks/verify_key_undecided_n31_6_2.py chat_checks/ANSWER_KEY_6_2_CHECK_MODEL.csv results/primary_full/dep_pert/cells_dep_pert.csv results/check_full/cells_check.csv
python3 -I chat_checks/verify_key_undecided_gmax_6_2.py chat_checks/ANSWER_KEY_6_2_CHECK_MODEL.csv results/primary_full/dep_pert/cells_dep_pert.csv results/check_full/cells_check.csv
```

The first three outputs are byte-identical to `results/compare_main.json`, `results/compare_check.json` and `chat_checks/ANSWER_KEY_6_2_CHECK_MODEL.csv`. The last two print the outputs kept in `chat_checks/` (a counter of (region non-empty, …, primary status, primary n, check status, check n) over the cells the answer left undecided): the 48 + 42 = 90 cells that both bundles counted as "no fixed point" have an empty region; the other 99 + 27 = 126 cells are non-empty and both bundles left them undecided.

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap). If you run them, do so in an isolated environment. The full runs took 361 s (primary, both models, 10 workers) and 1,164 s + 345 s (check bundle) on a Ryzen 9 9900X; see `audit/series6_quantum_gravity_20261218/REQUEST_DIG_EXPERIMENT_6_2_ACCEPTANCE_AND_PRODUCTION_20261219.md` for the exact commands and `RECORD_DIG_EXPERIMENT_6_2_RUNS_20261219.md` for the hashes of the outputs. Version 1 of the primary bundle contains `__pycache__` files as its maker sent them.

## Not included

The DEP paper (Phys. Rev. D 89, 084035; arXiv:1311.2898) is cited, not included. The records in `audit/` are mostly in Japanese; the note is the English account.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
