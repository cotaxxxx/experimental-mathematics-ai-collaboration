# Zenodo 投稿票：GeoEnclosure 実験数学 3-1（冷やした撹拌槽の定常状態　二つの束が同じ地図）

2026-12-14 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 3-1: Steady States of a Cooled Stirred-Tank Reactor — Two Independent Bundles Draw the Same Map, Including a Band with Five States |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; Arb; steady-state multiplicity; continuous stirred-tank reactor; CSTR; consecutive reactions; exothermic reactions; cusp bifurcation; parameter map; chemical engineering; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The first report of the third series of GeoEnclosure Experiments (chemical engineering). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. No count of steady states is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: a cooled continuously stirred tank with consecutive exothermic first-order reactions A → B → C, in dimensionless form with the large-activation-energy approximation (B = 15, S = 1/20, κ = 1/2, α = 2). A steady state is any real solution; nothing is clipped. The plane t = ln Da ∈ [−12, −2], β ∈ [0, 5/2] is split into 64 × 64 closed cells, and a cell is counted only if one number of steady states holds for every parameter in it. The single reaction A → B, whose count and boundary are known in closed form, is the answer check.

What is measured: both bundles reduce the three equations exactly to one equation in the temperature, F(θ) = 15X(1 + 2Y) − (1 + β)θ, with every zero in 0 < θ < 45. They then count differently. The primary bundle, built with the GeoEnclosure software package (v0.2.0, Arb at 128 bits, not yet released), certifies the crossing direction wherever a zero could lie and counts one zero per run of strips with the same direction. The check bundle, written without seeing the package, the primary bundle or its documents (binary64 with outward rounding), counts zeros on strips where F is certified monotone over the whole cell. Both certificates show that all zeros are simple over the closed cell, so the count is constant on it.

Results (research PC, one run each): for the consecutive reactions the bundles both counted 3,708 cells (1 steady state: 2,821; 3: 572; 5: 315) and gave a different count on none; 13 cells were counted only by the primary bundle and 375 were undecided in both. For the single reaction both counted 3,897 cells with no difference. By a floating-point audit diagnostic against the closed-form boundary, sealed by SHA-256 before any result, the primary bundle left exactly the 193 cells that the boundary appears to meet undecided and gave the closed-form count on all others; the check bundle did the same with 6 more undecided cells. For the consecutive reactions a band of cells with five steady states runs through the region with three. These are observations of the map, not claims.

The audit's comparison script was committed before any full-range result, and the check bundle's results were withheld until the primary run had finished. Deviations are recorded, including an error of the audit that disclosed to the primary bundle's builder that five-state cells exist in the plane. The times (primary 13.0 s and 5.3 s, check 0.97 s and 0.30 s) are not a speed comparison.

Contents: the note (English), Figure 1 with its script, the primary bundle and the package source as run, the primary bundle's full-run ledgers and summaries, the check bundle, both cell tables, the comparison and answer-check scripts with the sealed answer and their outputs, and the rulings, requests, audits and review log.

Use of AI: package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、7 行）

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25152915（実験数学 2-2、部品を初めて流した回） | Publication / Working paper |
| References | 10.1016/0009-2509(74)80089-8（Uppal, Ray, Poore 1974） | **Publication / Journal article** |
| References | hdl:10657/12589（Pikios 1977、博士論文）※識別子の種類は Handle | **Publication / Thesis** |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/cstr-3-1-20261213/examples/cstr-3-1 | Software |
| Is documented by（URL） | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/cstr_3_1_20261213 | Other |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/cstr-3-1-20261213/package | Software |

- Journal article と Thesis の行は、Working paper に化けやすい所。プレビューで確かめる。

## 上げるファイル（3 個）

正の束の本番の出力は Dig の zip（`2d141b7a…97da`、18:08 JST に受領、中の 9 ファイルは記録の一覧と一致）から入れた。組み立ては 2 回して同じバイト。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_3-1_EN.md` | 13,917 B | `0d8380cec500e0b58acfb0077bb35052a29920cae50ae9aacc0b1c2fbc910239` | `6662a14bc67f0acee254508a4dd68abe` |
| `GeoEnclosure_Experiment_3-1_package_v1.0.zip` | 1,777,345 B | `6d6b23f92abbdeba04d1d2419f14c5039078346f97b7218ef026e639b7aa7ec4` | `fd6be2beb92d49ae161b468e7079a98c` |
| `GeoEnclosure_Experiment_3-1_figure_1.zip` | 97,715 B | `8ef995ba029ee4b2ea2c6fbf296a9701518c644e0968f9290ab0cd9ccc4d8eb1` | `d9f00da1d63bd084ff15eb41f1a86100` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_3_1_en.png`）。下書きの印「DRAFT for review」を外しただけで、本文は 76e2728 の版。
- 一式の zip の中身の一覧（107 ファイル）は `PACKAGE_3-1_v1.0_SHA256SUMS.txt`。投稿票・この一覧・日本語の参考訳は束に入れない。
- 図の zip は PNG を包んだもの（無圧縮、SHA256SUMS と MD5SUMS 入り）。PNG を直接上げない。
