# GeoEnclosure Experiment 6-1 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-19.

This package holds everything behind the note `note/GeoEnclosure_Experiment_6-1_EN.md`: counting horizons, light rings, static points and the ends of stable circular orbits of a quantum-corrected (Bonanno–Reuter-type) black hole, f(x) = 1 − 2x²/(x³ + w(x + γ)), cell by cell over (w, γ) ∈ [0, 8/5] × [0, 8], with two independent bundles and a sealed answer for γ = 0. Evidence grade DIAGNOSTIC_ONLY: nothing here is claimed as proved.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese, with the script that draws it from the cell tables in `results/` |
| `primary/` | The primary bundle, versions 1 and 2, as received from its maker (Gemini), byte for byte; and the package it used, GeoEnclosure software 1.0 (package 0.3.2), byte for byte as published (doi:10.5281/zenodo.25378300) |
| `check/` | The check bundle, version 1, from its maker (Muse): the eight files of its zip, byte for byte as inside the zip. The zip itself (`quantum-bh-6-1-check-20261218.zip`, SHA-256 b2c14755…0ed8, 16,966 bytes) is not included; the research PC read the SHA-256 of each file inside it without unpacking, and they match (`audit/series6_quantum_gravity_20261218/note_6_1/RECORD_DIG_6_1_CHECK_ZIP_MEMBERS_20261219.md`) |
| `results/` | The full-run cell tables of both bundles, the primary bundle's CLAIMS and ledgers, the comparison output (`compare_main.json`, `compare_gamma0_with_key.json`) and an earlier overview map |
| `chat_checks/` | The sealed answer as sealed (`SEALED_6_1_answer_key.zip`) and opened, the script that generated it, and the comparison script |
| `audit/` | Design, seal record, requests, audits, research-PC records, comparison record, review log, the Judge's rulings, the package fix log and findings |

## Reproducing the comparison

All commands are run from the top of the unpacked package, with Python 3 (sympy for the answer key; matplotlib and numpy for the figure).

```
python3 -I chat_checks/compare_6_1.py results/gemini_primary_main_cells.csv results/muse_check_cells_main.csv > compare_main.json
python3 -I chat_checks/compare_6_1.py results/gemini_primary_gamma0_cells.csv results/muse_check_cells_check.csv chat_checks/ANSWER_KEY_6_1_CHECK_MODEL.csv > compare_gamma0_with_key.json
python3 -I chat_checks/make_answer_key_6_1.py          # writes ANSWER_KEY_6_1_CHECK_MODEL.csv in the current folder
python3 -I figure/make_figure_6_1.py results figure_6_1_en.png en
```

The outputs are byte-identical to `results/compare_main.json`, `results/compare_gamma0_with_key.json`, `chat_checks/ANSWER_KEY_6_1_CHECK_MODEL.csv` and `figure/figure_6_1_en.png` (run the last two in a scratch folder, or move the outputs aside first).

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap). If you run them, do so in an isolated environment. The full runs took 548.71 s (primary, both models) and 539.33 s + 10.51 s (check bundle) on a Ryzen 9 9900X; see `audit/series6_quantum_gravity_20261218/REQUEST_DIG_EXPERIMENT_6_1_PRIMARY_FULL_20261219.md` and `REQUEST_DIG_EXPERIMENT_6_1_CHECK_FULL_20261218.md` for the commands and `RECORD_DIG_EXPERIMENT_6_1_RUNS_20261219.md` for the hashes of the outputs.

## Not included

The paper of Bonanno and Reuter (Phys. Rev. D 62, 043008) is cited, not included. The records in `audit/` are mostly in Japanese; the note is the English account.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
