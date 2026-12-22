# Zenodo 投稿票：GeoEnclosure 実験数学 7-2（回転する模型の、安定な円軌道の帯）

2026-12-23 · Claude（監査）が用意。査読（Claude・Codex・Gemini）を反映した版。

**投稿するのは Judge。** 予約した DOI は、短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 7-2: Counting the Bands of Stable Circular Orbits, Prograde and Retrograde, and Enclosing Their Widths in a Rotating Quantum-Corrected Model — 4,096 Cells per Model |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-23（別の日に公開するなら、監査が作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; circular orbits; innermost stable circular orbit; orbital stability; rotating spacetimes; prograde and retrograde orbits; light rings; horizonless spacetimes; Bonanno–Reuter metric; asymptotic safety; parameter map; independent verification; experimental mathematics; AI-assisted research |

### Description（英語）

```
The second report of the seventh series of GeoEnclosure Experiments (widths of stability). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. The evidence grade of the computational records is DIAGNOSTIC_ONLY.

Question: when the quantum-corrected (Bonanno–Reuter) model is set rotating, how do the number of bands of stable equatorial circular orbits, the kinds of their ends, their widths and the gaps between them change, for prograde and for retrograde orbits?

Method: the plane (w, a) ∈ [0, 8/5] × [0, 5/4] was divided into 64 × 64 closed cells, for the main model (γ = 9/2) and a check model (γ = 0). In each cell the number of horizons and static rings and the kinds of band ends in both directions were decided, only when they hold throughout the cell with simple roots, and the finite widths and gaps were enclosed in intervals valid at every point of the cell. Answers for both models were sealed by SHA-256 before the production runs. Two separately built bundles: primary (Codex, with GeoEnclosure component 0.6.0) and checker (Muse, own interval arithmetic).

Results: 0 disagreements among the two bundles and the sealed answer on every cell compared. In the main model the primary bundle measured 3,471 cells, the checker bundle 3,345, and the sealed answer decided 3,662. In both models, cells with two retrograde bands were measured in every row of a. Cells with two prograde bands were measured only at a ≤ 105/256 in the main model, but this is not an upper limit: calculations after unsealing show that the region with two prograde bands stretches as a thin strip along the curve on which the horizon disappears and reaches a > 1 at small w. Such places are thinner than the cells or close to w = 0 and remained undecided. The first draft misread this; a reviewer pointed it out, and the note records it.

The splitting of the stable region is a known phenomenon, and the stability condition and the condition for merging light rings are known for metrics of this form (Dymnikova, Dobosz and Sołtysek 2022). The author is not a specialist in this field and the literature search was not exhaustive; no claim of priority is made.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its scripts, component 0.6.0, the two bundles, production tables and logs, all 8,192 ledgers of the primary bundle, the sealed answers and their script, comparison scripts and outputs, the audit's independent reading of the ledgers, the reviews with the audit's answers and checks, and the design, seal record, requests, audits, memo and component fix log.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in components 0.4.0–0.6.0 by Claude (Anthropic); primary bundle by Codex (OpenAI); checker bundle by Muse (Meta); research-PC runs by a separate ChatGPT conversation; design, audit, sealed answers, comparisons, drafts and figures by Claude (Anthropic); literature search by Perplexity; reviews by Claude (Anthropic, a separate conversation), Codex (OpenAI) and Gemini (Google). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、10 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0） | DOI | Software |
| References | 10.5281/zenodo.25446954（実験数学 6-5。同じ模型） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25523451（実験数学 7-1。前の回） | DOI | Publication / Working paper |
| References | 10.1103/PhysRevD.62.043008（文献 [1]） | DOI | Publication / Journal article |
| References | 10.1063/1.522480（文献 [2]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.88.024042（文献 [4]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevLett.120.201103（文献 [7]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.105.064026（文献 [8]） | DOI | Publication / Journal article |
| References | 10.3390/universe8020065（文献 [9]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series7_stability_width_20261221 | URL | Other |

## 上げるファイル（3 個）

台本 `build_package_7_2.py` で 2 回組み立て、同じバイトになった。展開した一式の中だけで、照合の出力と図（英語）を作り直し、バイト単位で一致した。束のコードと部品は、監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_7-2_EN.md` | 34,039 B | `1e31ee3827e27ed03776e55ebfbf269b80d95f0604e3550dcdd403e1ffcfe2d1` | `b1fda7e1be792bbf9c06b2e5b909f777` |
| `GeoEnclosure_Experiment_7-2_package_v1.0.zip` | 75,618,959 B | `7346a687d803314a92df2c00f65c8c18e211c4c0647c8a547d6b4a4907a560f4` | `637941ee145d084b8716aab4c09b021d` |
| `GeoEnclosure_Experiment_7-2_figures.zip` | 441,941 B | `e71777b924a490b3704a8588d336c6610e546c47a20d55a5e7a02f5039ee907a` | `6d245429b05e0c2bb790391033bfbcc7` |

## 公開の手順（Judge）

1. 新しい登録に 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。公開後、DOI を監査に知らせる。
