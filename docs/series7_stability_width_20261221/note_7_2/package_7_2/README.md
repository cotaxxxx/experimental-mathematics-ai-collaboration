# GeoEnclosure Experiment 7-2 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. @DATE@.

This package holds everything behind the note `note/GeoEnclosure_Experiment_7-2_EN.md`: the number and type of the bands of stable equatorial circular orbits, prograde and retrograde, and intervals for the finite widths and gaps, in each of 64 × 64 closed cells of the plane (w, a) ∈ [0, 8/5] × [0, 5/4] of a rotating quantum-corrected (Bonanno–Reuter mass function, Gürses–Gürsey form) model, with γ = 9/2 (main model) and γ = 0 (answer check). Both models have a sealed answer. The evidence grade of the computational records is DIAGNOSTIC_ONLY.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese, with its scripts |
| `component/` | GeoEnclosure component 0.6.0 as used in production, byte for byte. 0.6.0 is **not** published on Zenodo; its records are in the package of Experiment 7-1 |
| `primary/` | The primary bundle (Codex), byte for byte as received |
| `check/` | The checker bundle (Muse), byte for byte as received |
| `results/primary/`, `results/check/` | The production tables and logs of the two bundles |
| `results/primary_full/` | The full production result of the primary bundle, with its 8,192 ledgers, byte for byte as received |
| `results/key/` | The sealed answers for both models with their script, and the preview of the design stage |
| `results/` (top level) | The comparison script and its output, the audit's reading of the ledgers and its outputs, the comparison record |
| `review/` | The reviews and the audit's answers |
| `chat_checks/` | The audit's checks of formulas, lemmas, review points and numbers |
| `audit/` | Design, seal record, requests, audits, memo, drafts, the component fix log, and the script that built this package |

## Reproducing the comparison and the figure

From the top of the unpacked package, with Python 3 (the figure needs matplotlib and numpy):

```
python3 -I results/compare_7_2.py results/primary results/check results/key > compare_7_2_out.txt
python3 figure/make_figure_7_2.py results figure_7_2_en.png en
```

The first output is byte-identical to `results/compare_7_2_out.txt`. The figure takes about two minutes.

To repeat the audit's reading of the ledgers, unpack `results/primary_full/production_primary_7_2_result.zip` into an empty folder F and run `python3 -I results/chat_read_ledgers_7_2.py F/RESULT72P main` (then `check`). This needs numpy and a few GB of memory.

## Running the bundles

The bundles were written by AI makers. Their production runs were made only on the research PC, in isolation (bwrap, no network). If you run them, do so in an isolated environment. The exact commands are in `audit/` (`REQUEST_DIG_EXPERIMENT_7_2_*`).

## Not included

The cited papers are cited, not included. The scripts printed in the reviews were read but not run by the audit.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
