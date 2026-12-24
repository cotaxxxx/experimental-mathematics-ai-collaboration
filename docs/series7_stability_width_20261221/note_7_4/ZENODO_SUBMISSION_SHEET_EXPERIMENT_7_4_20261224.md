# Zenodo 投稿票：GeoEnclosure 実験数学 7-4（7-3 の追加レポート：正のエネルギーはどこまで 0 に近づくか）

2026-12-24 · Claude（監査）が用意。査読（Gemini・Muse）、先行研究の調べ、Judge の通読を反映した版。

**投稿するのは Judge。** この短報の予約 DOI は、短報と zip に書き入れない。**先に 7-3 を公開し、その DOI を監査が入れてから、下の 3 ファイルを組み立てる。**

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 7-4: How Close to Zero Can the Positive Energy Come in an M-Theory de Sitter Model? — An Additional Report to 7-3 |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-24（別の日に公開するなら、監査が作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |

### Keywords（1 語ずつ、14 語）

```
GeoEnclosure
M-theory
de Sitter vacua
flux compactification
flux vacua
string landscape
cosmological constant
Bousso-Polchinski
interval arithmetic
Krawczyk test
validated numerics
independent verification
experimental mathematics
AI-assisted research
```

### Description（英語）

```
A short additional report to GeoEnclosure Experimental Mathematics 7-3. It examines the reference potential of G. B. De Luca, E. Silverstein and G. Torroba, "A Frontier de Sitter model in M theory" (arXiv:2612.30255). The model and the mechanism are the work of those authors. They were not involved in this report.

Question: when the range of the flux n₁ is widened from the 22 columns of 7-3 to 200, how close to 0 does the first positive energy in a column come?

Method: the two separately built bundles of 7-3 were used unchanged. In each column, the two neighbouring lattice points between which the energy V changes from negative to positive were enclosed, with a Krawczyk test, a positive definite Hessian and an interval for V that does not contain 0.

Results: all 400 points were decided, with the same sign in both bundles. The smallest positive value is V = 0.006145 × 10⁻³⁶ M₄⁴ at n₁ = −202/3, g_eff = 64466, about 1/17 of the smallest value in 7-3. If the lattice points hit the line V = 0 at random, the expected scale of the smallest value is about 0.035, and a value this small or smaller has a chance of about 16%; it is not unusually small. "At random" is only a rule of thumb: near n₁ ≈ ±98 the values line up in smooth arcs.

Limits: only the reference potential was examined, without corrections. The smallest V is about 1/4,000 of the size of the corrections that the authors estimate for the reference flux, so it is not known whether the energy with corrections is positive. 200 is not a number of vacua. The evidence grade of the computational records is DIAGNOSTIC_ONLY. The question goes back to Bousso and Polchinski (2000); no claim of novelty is made.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its script, the two scripts that hand the points to the bundles, tables, logs, the production ledger of the primary bundle, the sealed preview, the comparison and its output, the audit's reading of the ledger, the reviews with the audit's answers, and the design, request, seal record and audits. The bundles themselves are in the package of 7-3.

Use of AI: design, audit, sealed answers, comparison, figure, draft and English version by Claude (Anthropic); the scripts and the calculation by Claude Code (Anthropic, a separate conversation); primary bundle by Codex (OpenAI) and checker bundle by Muse (Meta), both made for 7-3; literature search by Perplexity and Claude; reviews by Gemini (Google) and Muse (Meta). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、9 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | （7-3 の DOI。公開後に入れる） | DOI | Publication / Working paper |
| References | arXiv:2612.30255（文献 [1]） | arXiv | Publication / Preprint |
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0） | DOI | Software |
| References | 10.1088/1126-6708/2000/06/006（文献 [3]） | DOI | Publication / Journal article |
| References | arXiv:0812.3247（文献 [4]） | arXiv | Publication / Preprint |
| References | arXiv:1706.08503（文献 [5]） | arXiv | Publication / Preprint |
| References | arXiv:2605.05357（文献 [6]） | arXiv | Publication / Preprint |
| References | 10.1088/1126-6708/2005/06/056（文献 [7]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series7_stability_width_20261221 | URL | Other |

## 上げるファイル（3 個。7-3 の DOI を入れて組み立てたあとに、大きさと MD5 を書く）

- `GeoEnclosure_Experiment_7-4_EN.md`
- `GeoEnclosure_Experiment_7-4_package_v1.0.zip`（約 11 MB）
- `GeoEnclosure_Experiment_7-4_figures.zip`

仮の DOI での試し組み（2026-12-24）：66 ファイル。2 回組み立てて同じバイト。展開した一式の中だけで、照合、台帳の読み取り（誤り 0）、査読の点検、図（英語）が一致。

## 公開の手順（Judge）

1. 新しい登録に 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。公開後、DOI を監査に知らせる。
