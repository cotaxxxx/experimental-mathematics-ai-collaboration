# GeoEnclosure Experiment 6-6 — package of records (Version 1.0)

Katsushi Furuta (DAYBREAK), ORCID 0009-0005-3129-8043. 2026-12-21.

This package holds everything behind the note `note/GeoEnclosure_Experiment_6-6_EN.md`: the signs of the light-ring angular velocity Ω_c, Lyapunov exponent λ and their ratio Q = Ω_c/(2λ), relative to Schwarzschild, in each of 64 × 64 closed cells of the parameter plane (w, γ) ∈ [0, 8/5] × [0, 8] of the quantum-corrected model of 6-1 (f = 1 − 2x²/(x³ + w(x + γ))), with Reissner–Nordström as the check model with a sealed answer. Three separately built bundles counted. The evidence grade of the computational records is DIAGNOSTIC_ONLY. The proposition proved after unsealing (Ω_c > Ω_S, λ < λ_S, Q > 1/2 for w > 0, γ ≥ 0 at a simple outer unstable light ring) is in §10 of the note.

`SHA256SUMS.txt` lists the SHA-256 of every other file in this package.

## Layout

| Folder | What it holds |
|---|---|
| `note/` | The note (English, authoritative) and a Japanese reference translation |
| `figure/` | Figure 1 in English and Japanese, with its script. It is drawn from the tables in `results/` |
| `component/` | GeoEnclosure component 0.6.0 as used in production (code commit 415b7d0, final commit 5e4b5b3), byte for byte. 0.6.0 is **not** published on Zenodo; its records are in `audit/ge_software_0_6_0_20261220/` |
| `primary/` | The primary bundle (Codex), byte for byte as received |
| `check/` | The checker bundle (Muse), byte for byte as received |
| `third/` | The third bundle (Gemini; received after unsealing, built without seeing the results), byte for byte as received |
| `results/` | The six production cell tables (`primary_*`, `muse_*`, `gemini_*`), the sealed RN answer and its script, the comparison scripts and their outputs |
| `results/primary_full/` | The primary bundle's production: ledgers, CLAIMS, verify outputs, run, trial and self-test logs |
| `results/checker_full/` | The checker bundle's run logs |
| `results/third_full/` | The third bundle's production: tables, ledgers, CLAIMS, run, trial and full-replay logs |
| `review/` | Review 1 of the Japanese draft (with the proposition), the survey of earlier work, and the audit's own checks of them with outputs |
| `chat_checks/` | The audit's number check between the English and Japanese versions, with output |
| `audit/` | Design, rulings, seal record, requests, audits, research-PC records, comparison records, memo, reviews and Japanese/English checks, the component fix log, the records of component 0.6.0, and the script that built this package |

## Reproducing the comparisons and the figure

From the top of the unpacked package, with Python 3 (the figure needs matplotlib and numpy):

```
python3 -I results/compare_6_6_relative.py results > compare_6_6_result.json
python3 -I results/compare3_6_6.py results/third_full results/ > compare3_6_6_result.json
python3 -I figure/make_figure_6_6.py results figure_6_6_en.png en
python3 -I review/claude_check_6_6_review.py results/ > claude_check_6_6_review_output.txt
```

The first two outputs are byte-identical to the files of the same names in `results/`. `compare_6_6.py` is the original script, kept with its hash; it reads absolute paths of the work machine, and `compare_6_6_relative.py` is the same comparison with relative paths. The third rebuilds the English figure. The fourth recounts the per-cell correct answer of §10 by Sturm sequences (its random identity checks differ from run to run; the counts do not).

## Running the bundles

The bundles were written by AI makers and were run only on the research PC, in isolation (bwrap, no network). If you run them, do so in an isolated environment, with `component/geoenclosure-0.6.0.zip` on `PYTHONPATH` for the primary and third bundles. The exact commands are in the requests to the research PC in `audit/` (`REQUEST_DIG_EXPERIMENT_6_6_*`).

## Not included

The cited papers are cited, not included. The verification script supplied by review 1 was not run by the audit and is not included; the audit's own check is `review/claude_check_6_6_review.py`. The records in `audit/` are mostly in Japanese; the note is the English account.

## Licences

Documents and figures: CC BY 4.0 (`LICENSE-docs`). Code: MIT (`LICENSE`).
