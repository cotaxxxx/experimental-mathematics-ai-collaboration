# Zenodo 投稿票：GeoEnclosure 実験数学 2-2（山形トラス　何を測るかを変えたら約 3 分で完走）

2026-12-13 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 2-2: The Shallow Two-Bar Truss — Changing What Is Measured, the Run over All Cells Finished in About Three Minutes; the Two Methods Agree Wherever Both Give a Count |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; Arb; equilibrium counting; real projective line; parameter map; von Mises truss; snap-through; planar two-spring mechanism; structural mechanics; pseudo-caustic; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The second report of the second series of GeoEnclosure Experiments (structural mechanics). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. No count of equilibria is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: the same two-degree-of-freedom von Mises truss and the same 64 × 64 closed load cells as Experiment 2-1 (supports at (−1, 0) and (1, 0), height 1/5, linear springs with constant 1 and natural length √(26/25); range 1 with both bars within ±20% of their natural length, range 2 the whole plane except the supports). A cell is counted only if exactly k equilibria hold for every load in the cell.

What changed is what is measured. Experiment 2-1 searched the plane of apex positions. Here each position is described by its distances to the supports and a direction, one point of the real projective line, so the equilibrium condition becomes one scalar equation on a compact parameter, covered by at most three chart–branch combinations of 256 fixed sectors each. With this fixed-sector formulation, the run over all cells of both ranges finished in about three minutes in Python; this is not faster than the C++ rematch of 2-1 (28.2 s for three settings and a reader), and no speed comparison is made. On a fixed branch of an auxiliary quantity T with T ≠ 0, each admissible root gives one equilibrium; cells that cannot exclude T = 0 or a support are left undecided.

Results (research PC, one run, Python with Arb): range 1 counted 3,704 cells and left 392 undecided; range 2 counted 3,376 (including 56 cells with four equilibria) and left 720 undecided. Against the union of the six published primary runs of 2-1, no cell counted by both has a different count (3,704 cells in range 1, 3,234 in range 2). In range 2 the projective method classified 142 cells that 2-1 left undecided, including 32 more cells with four equilibria; 2-1 classified 332 cells that this method left undecided, mostly in bands around the two circles where an equilibrium can touch a support. Together the two reports leave 388 of 4,096 cells undecided in range 2 (2-1 alone: 530). Worked Example 1 (five planar equilibria for every mass ratio in [1/10000, 1/2]) was reproduced with the same software.

The method came from building a reusable GeoEnclosure software package (v0.1, not yet released); the headers were committed before the classifiers and the full run was done once. Two ledger checkers, one written from the ledger format alone without the package code, re-read all four ledgers and matched all 49,170 recorded observations. The developer of the method also developed 2-1 and knew its results; the classifier reads no published input and the comparison script was committed before the results. A self-review found, after the mathematical review had passed, that the inverse map holds only on a fixed branch with T ≠ 0; the code already handled this and no count changes. No speed comparison is made. Failures and deviations are recorded.

Contents: the note (English), Figure 1 with its script, the package source as run, the full-run ledgers and summaries, the comparison script and outputs, the independent ledger checker, and the rulings, requests, audits and pre-publication reviews.

Use of AI: package, derivation and classifiers by ChatGPT (OpenAI) under the author's direction; mathematical review and an independent ledger checker by Muse (Meta) without seeing the package code; research-PC runs by a separate ChatGPT conversation; audit, comparison and draft by Claude (Anthropic); pre-publication reviews by ChatGPT, Muse and Gemini (Google). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、7 行）

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| Continues | 10.5281/zenodo.25141560（実験数学 2-1） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.1115/1.2826717（Pigoski & Duffy 1995） | **Publication / Journal article** |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/ge-package-v0-1-20261213/package | Software |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure/tree/dig/ge-package-v0-1-acceptance-20261213/package/evidence/acceptance_full | Dataset |
| Is documented by（URL） | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/truss_2_2_20261213 | Other |

- Journal article の 1 行は、これまで Working paper に化けやすかった所。プレビューで確かめる。

## 上げるファイル（3 個）

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_2-2_EN.md` | 22,555 B | `5902a08379ef7b82b4b7a2670a99fc69f1e480f1a2702b02cd90c6dca1c478ec` | `59e778f7a8c0e88d6b2da1c58250736d` |
| `GeoEnclosure_Experiment_2-2_package_v1.0.zip` | 1,515,807 B | `10d65ab9065fdd40c7ffe317a47e4050ab169e4167fec2b77305739135e0e4da` | `9256745e190289e28f5425a9fd36ea80` |
| `GeoEnclosure_Experiment_2-2_figure_1.zip` | 96,889 B | `e142292de97d1a6cc48899de68e34e0058fe2c3c270f245212001c532dcac534` | `e24f7ad8ade8f747d0bcad94ef0a0456` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_2_2_en.png`）。
- 一式の zip の中身の一覧は `PACKAGE_2-2_v1.0_SHA256SUMS.txt`（79 行。投稿票・この一覧・日本語の参考訳は自分自身を指すか正本でないので、束に入れない）。導出の説明文 `package/acceptance/truss_2_1/README.md` は fc6d094 の直した版（`378b0f40…e2ee`）。
- 図の zip は PNG を包んだもの（無圧縮、SHA256SUMS と MD5SUMS 入り）。PNG を直接上げない（2-1 で保存の段階で作り直された）。
