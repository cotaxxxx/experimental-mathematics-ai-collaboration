# Zenodo 投稿票：GeoEnclosure 実験数学 2-1（2 自由度のトラス）

2026-12-13 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 2-1: Two Bars in a Shallow Arch and a Gravitational Lens Made of Two Galaxies Obey Equations of the Same Form — Equilibrium Counts per Load Cell by Interval Arithmetic; Revising the Shared Search and Certification Rules Cut the Undecided Cells to About One Fifth |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、17 語） | GeoEnclosure; global enclosure; interval arithmetic; Krawczyk method; validated numerics; all-solutions search; parameter map; reproducibility; experimental mathematics; AI-assisted research; von Mises truss; snap-through; planar two-spring mechanism; structural mechanics; gravitational lensing; singular isothermal sphere; pseudo-caustic |

### Description（英語）

```
The first report of the second series of GeoEnclosure Experiments (structural mechanics). GeoEnclosure is not a new theory or algorithm but a tool that combines existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. The aim is to measure which parts of the design help, and by how much; no count of equilibria is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: a two-degree-of-freedom von Mises truss (supports at (−1, 0) and (1, 0), height 1/5, linear springs with constant 1 and natural length √(26/25)) under a constant load P at the apex. The load rectangle of each of two ranges, (1) a physical range with both bars within ±20% of their natural length and (2) the whole plane except the supports, was split into 64 × 64 cells, and a cell was counted only if exactly k equilibria were confirmed for every load in the cell.

Three settings of a primary bundle, differing only in the setup (naive; starting range narrowed per cell; narrowed range plus a force enclosure combining elliptic and direction formulas), left exactly the same cells undecided in the first round (1,276 of 4,096 in (1), 2,472 in (2)). A rematch that revised the search and certification rules shared by the three settings, under the same caps, reduced them to 236 and 531–542, and confirmed cells with 4 equilibria in (2). A check bundle by a different maker with two implementations was run independently. When more than one track assigned a count to the same cell, the counts disagreed in 0 cells; the audit's floating-point spot checks also agreed. Narrowing the starting range reduced the decisions in both rounds and both ranges (to about 1/2.4 in (1) and 1/1.9 in (2) on the cells counted by all three settings). The effect of changing the force enclosure depended on what was counted and how: within 1% on the common cells of the rematch, about 24% fewer decisions on the common cells of (2) in the first round, and more decisions over all cells in (1).

A note for researchers: dividing the equilibrium equation by 2 gives the lens equation of two singular isothermal spheres (half the load ↔ source position, apex ↔ image position, supports ↔ galaxy centres, Einstein radii L0/2). The circle across which equilibria increase one at a time is the pseudo-caustic of lensing theory; the potential energy is twice the Fermat potential plus a term independent of position, and the stiffness matrix is twice the Jacobian of the lens map (det K = 4/μ with the signed magnification; a zero eigenvalue at the snap-through ↔ critical curve and caustic). Priority is not claimed. A hand calculation after the fact shows 5 equilibria at zero load, so the 4 cells at the origin have no single count: among the undecided cells, some could be given a single count once the rules were revised, and some cannot. The discrepancy between the maximum of 5 images reported for two singular isothermal spheres and a report of 6 real solutions for planar two-spring mechanisms is left open. Seven failures and deviations are recorded.

Contents: the note (Japanese original and English translation), Figure 1 with its script and input, the bundles (first round, rematch, check), the production results and ledgers, and the rulings, requests, audits, audit scripts and pre-publication reviews.

Use of AI: primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the primary bundle; research-PC runs by a separate ChatGPT conversation; audit and draft by Claude (Anthropic); pre-publication reviews by ChatGPT and Gemini (Google). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、12 行）

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25119593（実験数学 1-5、総評） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3、重力レンズの像の数） | Publication / Working paper |
| References | 10.1115/1.2826717（Pigoski & Duffy 1995） | **Publication / Journal article** |
| References | 10.1177/027836499801700108（Hines, Marsh & Duffy 1998） | **Publication / Journal article** |
| References | 10.1016/j.ijnonlinmec.2008.08.011（Kwasniewski 2009） | **Publication / Journal article** |
| References | arXiv:astro-ph/9712087（Evans & Wilkinson 1998） | **Publication / Journal article** |
| References | arXiv:0804.3743（Shin & Evans 2008） | **Publication / Journal article** |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/truss-2-1-v2-20261213/examples/truss-2-1/v2 | Software |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure/tree/dig/truss-2-1-v2-result-20261213/examples/truss-2-1/v2/results | Dataset |
| Is documented by（URL） | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/truss_20261213 | Other |

- **Journal article の 5 行は、これまで Working paper に化けやすかった所。** プレビューで確かめる。
- arXiv の 2 行は、識別子の種類が arXiv と自動で判定されるかを確かめる。判定されなければ、URL（https://arxiv.org/abs/astro-ph/9712087、https://arxiv.org/abs/0804.3743）で入れる。

## 上げるファイル（5 個）

| ファイル | 大きさ | SHA-256 | MD5 |
|---|---:|---|---|
| `GeoEnclosure_Experiment_2-1_JA.md` | 38,420 B | `ae4ceaccfe5b53a58a6764c77d0da2f42dadc841952623174f6dd312255cf1b7` | `cfa9c6f44ccf4b0bc657e059313ae692` |
| `GeoEnclosure_Experiment_2-1_EN.md` | 38,550 B | `9b5a4b29b859b0210edc3d1ccb051746660ec0ad67e57015b22bb591358fa555` | `67bc5c742546340872fcb8740b3fa7b3` |
| `figure_2_1_ja.png` | 233,208 B | `87f98684ff1cab408cc3665ec2ae4c13d0ed66f940094eb56c7c046296792204` | `148825eb591a9afd6938d4bf9037de0d` |
| `figure_2_1_en.png` | 225,393 B | `673c096e0052b2b92870eb39633b39e091039edd7b8ef853d49b1dad93905ead` | `0197889f4a2925eca2a5a1ee6e3a071f` |
| `GeoEnclosure_Experiment_2-1_package_v1.0.zip` | 6,451,367 B | `eaaa1529092e18fdb07746170513c84546e65bcd36308e6b9cac1aa4c5c4f896` | `ac8b5b008bf785c5c14ec12b3b5349d9` |

- PNG は、1-5 のように保存の段階で作り直されることがある。プレビューで MD5 を必ず照合する。合わなければ zip に包んで渡す。
- zip の中身の一覧は `PACKAGE_2-1_v1.0_SHA256SUMS.txt`（318 行）。

## 監査の確かめ

- zip を空のフォルダに展開し、SHA256SUMS.txt の全行が一致することを確かめた。
- 短報と zip に、2-1 の予約 DOI は入っていない（まだ予約していない）。1-5 の DOI は関連資料として入っている。
- 短報の日付は 2026-12-13。公開が翌日以降になるなら、日付を直して作り直す。
- 日本語版と英語版の数字の照合：違いは表記によるものだけ（① ↔ (1)、20 万 ↔ 200,000、「荷重 0」↔ "zero load" など）。
