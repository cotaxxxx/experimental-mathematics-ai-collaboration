# Zenodo 投稿票：GeoEnclosure 実験数学 5-2（第 2 高調波を加えた蹴られた回転子の固定点と周期 2 の軌道）

2026-12-17 · Claude（監査）が用意（Codex の再査読と Gemini の査読を反映した版）。**投稿するのは Judge。** DOI は新しく予約してよいが、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 5-2: Fixed Points and Period-2 Orbits of a Kicked Rotor with a Second Harmonic over the Parameter Square [0, 2]² — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Cell-by-Cell Answer for c = 0 |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（短報の頭書きは 2026-12-17。別の日に公開するなら、chat が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; kicked rotor; standard map; fixed points; periodic orbits; linear stability; inverse hyperbolic orbits; Lefschetz fixed-point theorem; quantum chaos; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The second report of the fifth series of GeoEnclosure Experiments (the classical side of quantum chaos). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. The series is an experiment in a method of exploring a whole parameter space; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY. No quantum computation is made.

Model: the kicked rotor p′ = p + f(θ), θ′ = θ + p′ on the torus, with f(θ) = K sin θ + L cos θ + c sin 2θ. Its fixed points and its orbits of exact period two were counted by linear-stability type — elliptic, hyperbolic, inverse hyperbolic, from the trace of the linearized map — on 64 × 64 closed cells of (K, L) ∈ [0, 2]², for every point in a cell; main model c = 3/2 (a second harmonic), answer check c = 0, the standard map, whose cell-by-cell answer was computed from the closed form and sealed by SHA-256 before any result.

Two bundles, two formulations: a primary bundle built with the GeoEnclosure software package 0.3.2 through its public interface reduces period two to one variable on two lifted circles and, near the diagonal, counts the zeros of a mean-value integral instead of dividing; a check bundle written without seeing the package keeps the two-dimensional system in mean and half-difference angles, counts at the cell centre with interval Krawczyk and excludes changes over the whole cell. Each full run was done once on a research PC, the check bundle's tables sealed until the primary run had finished.

Results: the two bundles agree on every cell that both count (main 1,896, answer check 3,779; conflicts 0). The index identities f_h = f_e + f_i and n_h = n_e + n_i − f_i, from the Lefschetz numbers of the map and its square, hold on every counted cell of all four tables. On the answer check the primary bundle matched the sealed answer on all 4,096 cells in status and on all 3,968 counted cells in all six numbers; the check bundle overclaims nowhere. With the second harmonic, ten distinct tuples occur on the 3,551 cells counted by the primary bundle; the number of period-2 orbits has the parity of the number of inverse-hyperbolic fixed points, which a short argument given in review shows to be at most one on the whole square, undecided cells included; the 1,464 cells with one such fixed point are exactly those with three period-2 orbits. The check bundle counted 74 % of the primary-counted cells without an inverse-hyperbolic fixed point but only 24 % of those with one; 1,655 cells are counted by the primary bundle alone. Deviations, including the audit's comparison of trial cells with the sealed table before the full runs, are recorded in the note.

Contents: the note (English), Figure 1 with its script, the primary bundle and the package source as run, the primary bundle's full-run output with its ledgers, the check bundle (versions 1 and 2) and its full-run tables, all cell tables, the comparison and answer-key scripts with the unsealed answer and outputs, the grid check of the lemma, the audit's floating-point preview scripts, and the design, rulings, requests, audits and review log.

Use of AI: GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic); reviews of the note by Codex (OpenAI), Claude Code (Anthropic), Muse (Meta, given the note only), ChatGPT (OpenAI, in the conversation that built the primary bundle) and Gemini (Google), the last also giving the argument that there is at most one inverse-hyperbolic fixed point, which the audit re-derived. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、10 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25285312（実験数学 5-1） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25281607（実験数学 4-3） | DOI | Publication / Working paper |
| References | 10.1007/BFb0021757（Casati ら） | DOI | **Publication / Book section** |
| References | 10.1103/PhysRevLett.49.509（Fishman ら） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevE.110.024206（Mugnaine ら 2024） | DOI | Publication / Journal article |
| References | 10.1103/6v36-6h3s（Mugnaine ら 2025） | DOI | Publication / Journal article |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/kicked-rotor-5-2-20261216/examples/kicked-rotor-5-2 | URL | Software |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/kicked-rotor-5-2-20261216/package | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/kicked_rotor_5_2_20261216 | URL | Other |

- Chirikov と Greene は DOI を短報に書いていないので、短報の文献だけに置く（5-1 と同じ扱い）。
- Casati らの行は講義録の 1 章なので、種類を **Book section** にする。

## 上げるファイル（3 個）

正の束の本番の出力は Dig の zip（`ee3321ed…83ca`、18,967,517 B）を、検算の束 版 2 の本番の表は zip（`1f492e1d…8b17`）を、どちらもそのまま入れた（一式の zip の中では zip と png は無圧縮で格納）。組み立ては 2 回して同じバイト。新しいフォルダに展開して全ファイルのハッシュ（137 件）が合い、同梱の台本で突き合わせの出力と答えの表を再現した（どちらもバイト単位で一致）。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_5-2_EN.md` | 26,338 B | `0fd76fb2d7e44f47f827347f319e25488886b219b3647314414f5dc6681959a7` | `0a5a677989bbaedd007bc483bdef95b4` |
| `GeoEnclosure_Experiment_5-2_package_v1.0.zip` | 20,047,514 B | `d35aa2e03ee257ea97d21bb84d98699659d042f543abf2f7971c6ef6a1542eaf` | `a39c317c36f7636befbaebda8e2277ae` |
| `GeoEnclosure_Experiment_5-2_figure_1.zip` | 137,605 B | `bea9dcfc932341f03423a5cc7f68c54fd647348be92b81dca3c3af30022c70e7` | `6655b62e0f5ff8bb6c72340ed4251011` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_5_2_en.png`）。
- 一式の zip の中身の一覧（138 ファイル）は `PACKAGE_5-2_v1.0_SHA256SUMS.txt`。
