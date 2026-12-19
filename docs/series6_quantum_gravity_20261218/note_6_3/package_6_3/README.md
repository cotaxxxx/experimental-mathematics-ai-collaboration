# GeoEnclosure Experiment 6-3 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-20.

This package holds everything behind the note `note/GeoEnclosure_Experiment_6-3_EN.md`: counting horizons, light rings and circular orbits of regular black holes cell by cell — the charged Hayward model over (ℓ, q) ∈ [0, 5/4]², Reissner–Nordström on the same plane as a check model, and the Hayward and Bardeen lines — with two independent bundles and sealed answers for the check model and the two lines. Evidence grade DIAGNOSTIC_ONLY: nothing here is claimed as proved.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figures 1 and 2 in English and Japanese, with their scripts. Figure 1 is drawn from the tables in `results/`; Figure 2 is a floating-point reference figure, not a claim |
| `primary/` | The primary bundle as received from its maker (Claude Code), byte for byte; and the component it used, GeoEnclosure 0.4.0, byte for byte (`geoenclosure-0.4.0.zip`). 0.4.0 is **not** published on Zenodo; its review records are in `audit/ge_software_1_1_20261219/` |
| `check/` | The checking bundle as received from its maker (Muse), byte for byte |
| `results/primary_full/` | The primary bundle's production run: ledgers and CLAIMS for the four models, `run_report.json`, `run.log` |
| `results/` | The eight production cell tables (`primary_*`, `checker_*`), the comparison outputs, extra counts for the note (`stats_6_3.json`), and `answer_key/` (the sealed answers as sealed and opened, the script that made them, its log of critical values, and the audit's floating-point cross-check) |
| `chat_checks/` | The comparison script and the script for the extra counts |
| `audit/` | Design, seal record, requests, audits, research-PC records, comparison record, review log and reviews, the Judge's rulings, the component fix log, and the records of component 0.4.0 |

## Reproducing the comparison and the figures

All commands are run from the top of the unpacked package, with Python 3 and no extra packages (the figures need matplotlib and numpy).

```
python3 -I chat_checks/compare_6_3.py results/primary_main_cells.csv results/checker_cells_main.csv > compare_main.json
python3 -I chat_checks/compare_6_3.py results/primary_check_cells.csv results/checker_cells_check.csv results/answer_key/ANSWER_KEY_6_3_CHECK_PLANE.csv > compare_check.json
python3 -I chat_checks/compare_6_3.py results/primary_hayward_cells.csv results/checker_cells_lines_hayward.csv results/answer_key/ANSWER_KEY_6_3_HAYWARD_LINE.csv > compare_hayward.json
python3 -I chat_checks/compare_6_3.py results/primary_bardeen_cells.csv results/checker_cells_lines_bardeen.csv results/answer_key/ANSWER_KEY_6_3_BARDEEN_LINE.csv > compare_bardeen.json
python3 -I chat_checks/compare_6_3.py --lines results/primary_hayward_cells.csv results/primary_bardeen_cells.csv > lines_primary.json
python3 -I chat_checks/compare_6_3.py --lines results/checker_cells_lines_hayward.csv results/checker_cells_lines_bardeen.csv > lines_check.json
python3 -I chat_checks/stats_6_3.py results > stats_6_3.json
python3 -I figure/make_figure_6_3.py results en figure_6_3_en.png
python3 -I figure/make_figure_6_3_2.py en figure_6_3_2_en.png
```

The JSON outputs are byte-identical to the files of the same names in `results/`. To regenerate the sealed answers, unpack `results/answer_key/SEALED_6_3_answer_keys.zip` and see `make_answer_key_6_3.py` (it needs mpmath and sympy).

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap). If you run them, do so in an isolated environment. The primary bundle needs the 0.4.0 component on `PYTHONPATH` and python-flint 0.9.0 for the registered arb backend. See `audit/series6_quantum_gravity_20261218/REQUEST_DIG_EXPERIMENT_6_3_PRIMARY_FULL_20261219.md` and `REQUEST_DIG_EXPERIMENT_6_3_CHECK_FULL_20261219.md` for the exact commands, and `RECORD_DIG_EXPERIMENT_6_3_PRODUCTION_HASHES_20261219.md` for the hashes of the outputs.

## Not included

The cited papers are cited, not included. The records in `audit/` are mostly in Japanese; the note is the English account.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
