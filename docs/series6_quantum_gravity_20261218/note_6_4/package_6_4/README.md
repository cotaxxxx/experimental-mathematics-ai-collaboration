# GeoEnclosure Experiment 6-4 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-20.

This package holds everything behind the note `note/GeoEnclosure_Experiment_6-4_EN.md`: the quantum-corrected model of 6-1 made to rotate (m(r) = r³/(r³ + w(r + γ)) in the Gürses–Gürsey form), and a count, cell by cell over (w, γ) ∈ [0, 1] × [0, 8] in 64 × 64 closed cells, of whether there is a horizon (k) and whether the extremal shadow edge seen at 90°, 60° and 45° from the spin axis has a flat line (e90, e60, e45). Two independent bundles counted; the check model (γ replaced by 0) has sealed answers. Evidence grade DIAGNOSTIC_ONLY: nothing here is claimed as proved.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figures 1 and 2 in English and Japanese, with their scripts. Figure 1 is drawn from the tables in `results/`; Figure 2 is a floating-point reference figure, not a claim |
| `primary/` | The primary bundle (version 2, the accepted one) as received from its maker (Gemini), byte for byte; and the component it used, GeoEnclosure 0.4.0, byte for byte (`geoenclosure-0.4.0.zip`, the same zip as in 6-3). 0.4.0 is **not** published on Zenodo; its review records are in `audit/ge_software_1_1_20261219/` |
| `check/` | The checking bundle as received from its maker (Muse), byte for byte |
| `results/primary_full/` | The primary bundle's production run: `ledger_prod_main/` and `ledger_prod_check/` (ledger and CLAIMS each), and `run.log` |
| `results/` | The four production cell tables (`primary_*`, `checker_*`), the checking bundle's run logs, the comparison outputs, extra counts for the note (`stats_6_4.json`), the full ledger replay (`replay_6_4.json`), and `answer_key/` (the sealed answer as sealed and opened, the script that made it, its log, and the audit's floating-point cross-check) |
| `chat_checks/` | The comparison script, the script for the extra counts, the ledger replay script, and the floating-point scan for the cause of the primary bundle's undecided column i = 22 (`endpoint_crossing_scan_6_4.py`) |
| `audit/` | Plan, design, seal record, requests, audits, research-PC records, result record, review log and reviews, the Judge's rulings, the component fix log, and the records of component 0.4.0 |

## Reproducing the comparison and the figures

All commands are run from the top of the unpacked package, with Python 3 and no extra packages (the figures need matplotlib and numpy).

```
python3 -I chat_checks/compare_6_4.py results/primary_cells_main.csv results/checker_cells_main.csv > compare_main.json
python3 -I chat_checks/compare_6_4.py results/primary_cells_check.csv results/checker_cells_check.csv results/answer_key/ANSWER_KEY_6_4_CHECK_GAMMA0.csv > compare_check.json
python3 -I chat_checks/stats_6_4.py results stats_6_4.json
python3 -I figure/make_figure_6_4.py results .
python3 -I figure/make_figure_6_4_2.py .
```

The three JSON outputs are byte-identical to the files of the same names in `results/`. To regenerate the sealed answer, unpack `results/answer_key/SEALED_6_4_answer_key.zip` and see `make_answer_key_6_4.py` (it needs mpmath and sympy).

## Replaying the ledgers

`chat_checks/ledger_replay_6_4.py` passes every leaf of the two ledgers to `check.verify` of component 0.4.0, which recomputes each observation expression. It needs the component (unpack `primary/geoenclosure-0.4.0.zip`) on the import path:

```
python3 -I -B -c 'import sys, runpy; sys.path.insert(0, sys.argv.pop(1)); sys.argv.pop(0); runpy.run_path(sys.argv[0], run_name="__main__")' <component dir> chat_checks/ledger_replay_6_4.py results/primary_full replay_6_4.json
```

On the research PC this gave 22,224 INTERVAL_MATCH and 0 mismatches over 11,112 leaves; its output is `results/replay_6_4.json`. The replay checks that the ledgers are consistent with themselves; it is not an independent proof, and the decisions on e (the r* window and the sign of Φ) are not in the ledgers.

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap). If you run them, do so in an isolated environment. The primary bundle needs the 0.4.0 component on `PYTHONPATH` and uses the stdlib backend. See `audit/series6_quantum_gravity_20261218/REQUEST_DIG_EXPERIMENT_6_4_PRIMARY_FULL_20261220.md` and `REQUEST_DIG_EXPERIMENT_6_4_CHECK_FULL_20261220.md` for the exact commands, and `RECORD_DIG_EXPERIMENT_6_4_PRODUCTION_HASHES_20261220.md` for the hashes of the outputs.

## Not included

The cited papers are cited, not included. Version 1 of the primary bundle, which was not accepted, is not included; its hash and the reason are in the audit records. The records in `audit/` are mostly in Japanese; the note is the English account.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
