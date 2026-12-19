# Zenodo 投稿票：GeoEnclosure 実験数学 6-2（漸近的安全性の重力の固定点を、物質の数の平面の区画ごとに数える）

2026-12-19 · Claude（監査）が用意（ChatGPT 6.2 の日英一致の確かめを反映した版）。**投稿するのは Judge。** DOI は新しく予約してよいが、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 6-2: Counting the Fixed Points of Asymptotically Safe Gravity Cell by Cell over the Matter Plane (N_S, N_D) ∈ [0, 64] × [0, 32] (N_V = 12) and Sorting Them by Critical-Exponent Type — Two Independent Bundles Agree in Every Cell Both Counted, and Neither Counted a Value Different from the Sealed Answer for the Perturbative Approximation |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（短報の頭書きは 2026-12-19。別の日に公開するなら、chat が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; asymptotic safety; quantum gravity; functional renormalization group; fixed points; critical exponents; Krawczyk method; Poincaré–Hopf index; matter content; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The second report of the sixth series of GeoEnclosure Experiments (candidate theories of quantum gravity). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. Note 6-1 counted the shape of a spacetime; this note counts the conditions under which a theory can hold. The series is an experiment in a method for drawing maps of conditions; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Problem: asymptotic safety needs a fixed point with G̃ > 0 in the flow of the dimensionless Newton coupling G̃ and cosmological constant Λ̃, and its number and character depend on the matter coupled to gravity. Donà, Eichhorn and Percacci (DEP, Phys. Rev. D 89, 084035) selected one fixed point; here none is selected. With N_V = 12 fixed, the plane (N_S, N_D) ∈ [0, 64] × [0, 32] is divided into 64 × 64 closed cells, and in each cell every fixed point in the box G̃ ∈ [1/16, 64], Λ̃ ∈ [−64, 15/32] is counted by type of critical exponents, for every point in the cell. Main model: DEP's one-loop beta functions (type II cutoff). Check model: DEP's perturbative approximation, whose cell-by-cell answer was computed from the closed form and sealed by SHA-256 before any result.

Two bundles: a primary bundle built with GeoEnclosure software 1.0 (package 0.3.2) through its public API only, by an AI that had no part in writing the package; and a check bundle written without seeing the package or the primary bundle, with its own outward-rounded binary64 intervals. Both computed the winding number W along the box boundary independently of the fixed-point count and checked the index identity r₊₊ + r₋₋ + c₊ + c₋ − r₊₋ = W in every counted cell; it never failed. Each full run was done once on a research PC.

Results: the two bundles agree in all six numbers and W in every cell both counted (main 2,781, check 2,679; conflicts 0). Neither bundle counted a value different from the sealed answer. Both counted the same 90 cells that the answer had cautiously left undecided, all as "no fixed point"; an exact check after opening the seal showed that none of them has a fixed point in the box. In the main model three combinations appear in the counted cells: no fixed point; one fixed point with both θ positive (including the cells around the Standard Model point); and, counted by the check bundle only (409 cells), two fixed points, one with both θ positive and a saddle, a type that DEP's selection discards. The check bundle counted 92.8 % of the main plane, the primary bundle 67.9 %, and only 139 cells with roots. Deviations and failures, including a sealed answer sent with builder files and an audit slip, are recorded in the note.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its scripts, the primary bundle (versions 1–3) and the package it used, the check bundle (versions 1–3), the full-run cell tables, ledgers and CLAIMS, the sealed answer as sealed and opened with the script that generated it, the comparison script and its output, the two post-hoc check scripts with their outputs, and the design, rulings, requests, audits, research-PC records, reviews and review log.

Use of AI: GeoEnclosure software by ChatGPT (OpenAI) under the author's direction; primary bundle by Gemini (Google), given only the package and its documents, the design, the request and the DEP paper; check bundle by Muse (Meta), without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, sealed answer, comparison, post-hoc checks and drafts by Claude (Anthropic); reviews of the note by ChatGPT (OpenAI, 6.2; review 1, re-review and the English–Japanese check), Claude Code (Anthropic; review 2) and Gemini (Google; review 3, from the same AI model family as the maker of the primary bundle). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、6 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.25378300（GeoEnclosure 1.0。正の束が使った部品 0.3.2 を含む） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25415507（実験数学 6-1） | DOI | Publication / Working paper |
| References | 10.1103/PhysRevD.89.084035（DEP 2014、文献 [1]） | DOI | Publication / Journal article |
| References | 10.1139/cjp-2014-0574（DEP 2015、文献 [3]） | DOI | Publication / Journal article |
| References | 10.1007/JHEP05(2017)093（Biemans–Platania–Saueressig、文献 [5]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218 | URL | Other |

- 文献 [2]（Reuter）、[4]（Alkofer–Saueressig）は短報に DOI を書いていない。[6]（Milnor）は本。どれも短報の文献だけに置く（5-1、5-2 と同じ扱い）。
- 実験数学 6-1 は 2026-12-19 に公開した（doi:10.5281/zenodo.25415507）。短報の頭書きにも 6-1 の DOI を入れ、一式を組み直した。
- GeoEnclosure software 1.1（0.4.0）はこの実験で使っていないので、関連には入れない。

- 表題の頭は、短報（`# GeoEnclosure Experimental Mathematics 6-2`）と 6-1 の登録にそろえる。投稿票は最初「Experiment 6-2」と書いていた（chat の誤り。2026-12-19 21:0x JST、プレビューで見つけて直した）。

## 上げるファイル（3 個）

組み立ては監査の台本 `build_package_6_2.py`（一式の中にも `audit/` にある）で 2 回して、同じバイト。新しいフォルダに展開して全ファイルのハッシュ（74 件）が合った。一式の中身だけで、比べる台本の出力 2 本、答えの表、事後の確かめ 2 本の出力、図 1 を作り直し、どれもバイト単位で一致した。束のコードは監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_6-2_EN.md` | 33,134 B | `1d1d160408f7813ad00a46e410405ae7668b3ae79de904c3a59198ad9d9311ff` | `5731c5752504827473468ee989d02da7` |
| `GeoEnclosure_Experiment_6-2_package_v1.0.zip` | 1,425,536 B | `3eb03c0f8a638c8fdbe2a78b70ded5967b4a627022a174542574db52c67adf4e` | `daa945372bc6fe43d5c1b9a92acbe559` |
| `GeoEnclosure_Experiment_6-2_figure_1.zip` | 138,431 B | `8a5bbbff0da61cfa3f2a7a27ad9b5c1fd2e51b1fec940991be3b31a712a1d6ac` | `51e5e9b061bfd8f1194083daa93e05a4` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_6_2_en.png`）。下書きとの違いは、頭書きの「Version 1.0」と図へのリンクだけ。
- 2026-12-19 20:2x JST、6-1 の公開を受けて組み直した版（頭書きに 6-1 の DOI）。図の zip は前と同じバイト。
- 一式の zip の中身の一覧（75 ファイル）は `PACKAGE_6-2_v1.0_SHA256SUMS.txt`（74 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 75 ファイル）。
- 束の zip 6 個と部品 0.3.2 の zip は、受け取ったバイトのまま入れた（ハッシュは監査の記録と一致）。DEP の論文 PDF は入れていない。

## 公開の手順（Judge）

1. New upload で上の 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 上の表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。
4. 公開後、DOI を chat に知らせる。chat が `RECORD_EXPERIMENT_6_2_PUBLISHED.md` を書き、研究 PC に API・再ダウンロード・DOI の解決の確かめを頼む。
