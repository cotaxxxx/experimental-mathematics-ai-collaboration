# GeoEnclosure Experiment 7-1 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-22.

This package holds everything behind the note `note/GeoEnclosure_Experiment_7-1_EN.md`: the number and type of the bands of stable circular orbits, and intervals for the width ℓ₁ of the inner band and the gap g₁, in each of 64 × 64 closed cells of the plane (w, γ) ∈ [0, 8/5] × [0, 8] of the quantum-corrected (Bonanno–Reuter) model f = 1 − 2x²/(x³ + w(x + γ)), with the case γ = 0 as the check model with a sealed answer. The evidence grade of the computational records is DIAGNOSTIC_ONLY. The exact types obtained after unsealing are in §11 of the note.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese, with its script |
| `component/` | GeoEnclosure component 0.6.0 as used in production, byte for byte. 0.6.0 is **not** published on Zenodo; its records are in `audit/ge_software_0_6_0_20261220/` |
| `primary/` | The primary bundle (Codex), byte for byte as received |
| `check/` | The checker bundle v2 (Muse), byte for byte as received |
| `third_trial/` | The third bundle v1 (Perplexity), byte for byte as received. It was ended at the trial stage; no production run |
| `results/` | The production tables of the two bundles (`primary_*`, `checker_*`), the comparison scripts and their outputs |
| `results/key_unsealed/` | The sealed answer for γ = 0 and its script |
| `results/primary_full/` | The primary bundle's ledgers and verify outputs |
| `exact_map_7_1/` | The exact types of the main model, made after unsealing (§11), with scripts and outputs |
| `review/` | The reviews, and the audit's own checks of them with outputs |
| `chat_checks/` | The audit's number checks of the note, with outputs |
| `audit/` | Design, approval, seal record, requests, audits, memo, drafts, the component fix log, the records of component 0.6.0, and the script that built this package |

## Reproducing the comparisons, the exact map and the figure

From the top of the unpacked package, with Python 3 (the figure needs matplotlib and numpy):

```
python3 -I results/compare_three_7_1_rel.py results > compare_three_7_1_out.txt
python3 exact_map_7_1/exact_map_7_1.py results EXACT_MAP_7_1_MAIN.csv
python3 exact_map_7_1/cell_1_0_7_1.py > cell_1_0_7_1_out.txt
python3 -I figure/make_figure_7_1.py results figure_7_1_en.png en
```

The first three outputs are byte-identical to the files of the same names in `results/` and `exact_map_7_1/`. In `EXACT_MAP_7_1_MAIN.csv`, cell (1, 0) reads `CROSSED:M`; its type is decided by `cell_1_0_7_1.py`. The scripts in `exact_map_7_1/` import each other, so run them without `-I`.

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap, no network). If you run them, do so in an isolated environment. The exact commands are in `audit/` (`REQUEST_DIG_EXPERIMENT_7_1_*`).

The width intervals of the checker bundle are guaranteed at every point of the cell when widened by 10⁻¹² at each end (§4 of the note).

## Not included

The cited papers are cited, not included. The scripts supplied by the reviewer Claude Code were read but not run by the audit and are not included; the audit's own checks are in `review/`.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
