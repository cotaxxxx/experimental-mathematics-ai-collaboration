# Zenodo 投稿票：GeoEnclosure 実験数学 6-1（量子補正を入れたブラックホールの地平線・光の輪・円軌道を、パラメータの平面の区画ごとに数える）

2026-12-19 · Claude（監査）が用意（ChatGPT 6.2 の日英一致の確かめを反映した版）。**投稿するのは Judge。** 予約した DOI（10.5281/zenodo.25415507）は、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 6-1: Horizons, Light Rings and Circular Orbits of a Quantum-Corrected Black Hole over the Parameter Plane (w, γ) ∈ [0, 8/5] × [0, 8] — Two Independent Bundles Agree on Every Cell Both Counted, and Neither Overclaims against the Sealed Answer for γ = 0 |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（短報の頭書きは 2026-12-19。別の日に公開するなら、chat が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; asymptotic safety; quantum gravity; regular black holes; light rings; photon spheres; innermost stable circular orbit; root isolation; parameter map; independent verification; sealed answer check; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The first report of the sixth series of GeoEnclosure Experiments (candidate theories of quantum gravity). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. We do not measure a theory of quantum gravity itself; we measure a concrete spacetime that one candidate (asymptotic safety) produces. The series is an experiment in a method for drawing maps of conditions; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: the black hole of Bonanno and Reuter (Phys. Rev. D 62, 043008), improved with a running Newton constant, with lapse f(x) = 1 − 2x²/(x³ + w(x + γ)) in units of the mass. The original paper fixes γ = 9/2 but treats γ as free; here the plane (w, γ) ∈ [0, 8/5] × [0, 8] is divided into 64 × 64 closed cells, and in each cell six numbers are counted for every point in the cell: horizons, unstable and stable light rings, static points, and the points where stable circular orbits begin (ISCO type) and end (OSCO type). Check model: γ = 0, whose cell-by-cell answer was computed exactly from the closed form and sealed by SHA-256 before any result.

Two bundles: a primary bundle built with GeoEnclosure software 1.0 (package 0.3.2) through its public API only, by an AI that took no part in building the package, isolating roots of four polynomials over whole cells in windows read from signs and monotonicity; and a check bundle written without seeing the package or the primary bundle, with its own outward-rounded binary64 intervals. Both checked the light-ring identity (two horizons: p_u − p_s = 1; none: 0) in every counted cell; it never failed. Each full run was done once on a research PC.

Results: the two bundles agree in all six numbers in every cell both counted (main 3,083, check 2,880; conflicts 0). Neither overclaims against the sealed answer (3,776 cells counted by the answer). In the main model four tuples appear, forming four bands along w: black hole; no horizon with two light rings (counted by the check bundle only); no light ring with a band of unstable circular orbits; all circular orbits stable. The check bundle counted 89.8 % of the main plane, the primary bundle 75.3 %. Where roots move with the parameters across split points, the package's Krawczyk test did not pass, and the primary bundle's maker switched to windows read from signs and monotonicity. Deviations, including how the primary bundle's registration was fixed, are recorded in the note.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its script, the primary bundle (versions 1 and 2) and the package it used, the check bundle (version 1), the full-run cell tables, ledgers and CLAIMS, the sealed answer as sealed and opened with the script that generated it, the comparison script and its output, and the design, rulings, requests, audits, research-PC records and review log.

Use of AI: GeoEnclosure software by ChatGPT (OpenAI) under the author's direction; primary bundle by Gemini (Google), given only the package and its documents, the design and the request (the first request went to the ChatGPT conversation that built the package, which stopped at the derivation because of usage limits); check bundle by Muse (Meta), without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, sealed answer, comparison and drafts by Claude (Anthropic); reviews of the note by ChatGPT (OpenAI; review 1 and the English–Japanese check), Muse (Meta; review 2) and Gemini (Google; review 3, from the same AI model family as the maker of the primary bundle). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、6 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.25378300（GeoEnclosure 1.0。正の束が使った部品 0.3.2 を含む） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25306626（実験数学 5-2） | DOI | Publication / Working paper |
| References | 10.1007/978-981-99-1596-5_5（Eichhorn–Held、文献 [2]） | DOI | Publication / Book section |
| References | 10.1140/epjc/s10052-025-14377-6（Urmanov ら、文献 [7]） | DOI | Publication / Journal article |
| References | 10.3390/universe7010002（Berry–Simpson–Visser、文献 [8]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218 | URL | Other |

- 文献 [1]（Bonanno–Reuter）、[3]、[4]、[5]、[6] は短報に DOI を書いていないので、短報の文献だけに置く（5-1、5-2、6-2 と同じ扱い）。
- 実験数学 6-2 はまだ公開していないので、関連には入れない。6-1 を先に公開したら、6-2 の短報の頭書きに 6-1 の DOI を足し、6-2 の一式を組み直す。

## 上げるファイル（3 個）

組み立ては監査の台本 `build_package_6_1.py`（一式の中にも `audit/` にある）で 2 回して、同じバイト。新しいフォルダに展開して全ファイルのハッシュ（60 件）が合い、検算の束の中の SHA256SUMS（7 件）も合った。一式の中身だけで、突き合わせの出力 2 本、答えの表、図 1 を作り直し、どれもバイト単位で一致した。束のコードは監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_6-1_EN.md` | 27,045 B | `620776cab10ae1251a52fe76226128ff99a1fb5ccbdf28b4c02674f9767b2d59` | `f50a9ee0d8ae394d4dbb0caf0c5ea90a` |
| `GeoEnclosure_Experiment_6-1_package_v1.0.zip` | 1,135,029 B | `0b43f5546df26a7a068517750cfbb348babb80f2f103c95bf8e864c9671454bf` | `a815780ef31d461d19e60b399243e480` |
| `GeoEnclosure_Experiment_6-1_figure_1.zip` | 77,092 B | `490db742c30e39f7d2645b7876f046ad0ecc71fd606a0f380db1624c8307c1de` | `19af87e6aab2a3a58057d6c7a513b611` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_6_1_en.png`）。下書きとの違いは、頭書きの「Version 1.0」と図へのリンクだけ。
- 一式の zip の中身の一覧（61 ファイル）は `PACKAGE_6-1_v1.0_SHA256SUMS.txt`（60 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 61 ファイル）。
- 正の束の zip 2 個と部品 0.3.2 の zip は、受け取ったバイトのまま入れた（ハッシュは監査の記録と一致）。検算の束は、zip の中身の 8 本を zip の中と同じ並びで入れた（研究 PC が zip の中から出したハッシュと一致。`RECORD_DIG_6_1_CHECK_ZIP_MEMBERS_20261219.md`）。

## 公開の手順（Judge）

1. いま開いている下書き（予約した DOI 10.5281/zenodo.25415507）に、上の 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 上の表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。
4. 公開後、chat に知らせる。chat が `RECORD_EXPERIMENT_6_1_PUBLISHED.md` を書き、6-2 の短報の頭書きに 6-1 の DOI を足して 6-2 の一式を組み直す。
