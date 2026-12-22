# Zenodo 投稿票：GeoEnclosure 実験数学 7-1（安定な円軌道の帯の本数と幅）

2026-12-22 · Claude（監査）が用意。査読（ChatGPT・Claude Code 2 回・Gemini）を反映した版。

**投稿するのは Judge。** 予約した DOI は、短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 7-1: Deciding the Number of Bands of Stable Circular Orbits and Enclosing Their Widths in a Quantum-Corrected Model — 4,096 Cells per Model |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-22（別の日に公開するなら、監査が作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; circular orbits; innermost stable circular orbit; orbital stability; static sphere; light rings; horizonless spacetimes; Bonanno–Reuter metric; asymptotic safety; discriminants; parameter map; independent verification; experimental mathematics; AI-assisted research |

### Description（英語）

```
The first report of the seventh series of GeoEnclosure Experiments (widths of stability). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. The evidence grade of the computational records is DIAGNOSTIC_ONLY; an analysis made after unsealing is reported separately.

Question: in the quantum-corrected (Bonanno–Reuter) model f = 1 − 2x²/(x³ + w(x + γ)), how many bands of stable circular orbits are there, and how large are the width of the inner band and the gap between the bands?

Method: the plane (w, γ) ∈ [0, 8/5] × [0, 8] was divided into 64 × 64 closed cells. In each cell the number of horizons, static spheres and stable bands and the kinds of band ends were decided, only when they hold throughout the cell with simple roots, and the widths were enclosed in intervals valid at every point of the cell. The case γ = 0 was the check model; its answer was sealed by SHA-256 before any result. Two separately built bundles: primary (Codex, with GeoEnclosure component 0.6.0) and checker (Muse, own interval arithmetic).

Results: 0 disagreements on the 3,483 main-model cells measured by both bundles (the checker bundle measured 3,666), and 0 mismatches with the sealed answer (3,520 and 3,776 cells, which repeat 55 and 59 independent columns). For γ = 0, as w increases, one band outside a horizon becomes two bands at w = 1; the outer end of the inner band changes from a light ring to a marginally stable orbit at w = 9/16 + 3√3/8; and the bands join at w = 3/4 + 1/√2. The splitting of the stable region is a known phenomenon, and the order of the types is the same as for Reissner–Nordström.

After unsealing: the type can change only on three algebraic curves, which gives the exact type of 3,717 main-model cells. Every cell measured by either bundle agrees with it. A short identity shows, for any static metric of this form, that σ (the stability function) vanishes where two light rings merge. The exact answer covers the types only, not the width intervals. The author is not a specialist in this field and the literature search was not exhaustive; no claim of priority is made.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its script, component 0.6.0, the two bundles, a third bundle ended at the trial stage, production tables, ledgers and logs, the sealed answer and its script, comparison scripts and outputs, the exact map with scripts, the reviews with the audit's own checks, and the design, approval, seal, requests, audits, memo, component fix log and records of component 0.6.0.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in components 0.4.0–0.6.0 by Claude (Anthropic); primary bundle by Codex (OpenAI, ChatGPT 6.2); checker bundle by Muse (Meta); third bundle (trial only) by Perplexity; research-PC runs by separate ChatGPT conversations; design, audit, sealed answer, comparisons, analysis after unsealing, drafts and figures by Claude (Anthropic); reviews by ChatGPT (OpenAI), Claude Code (Anthropic) and Gemini (Google). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、9 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0） | DOI | Software |
| References | 10.5281/zenodo.25415507（実験数学 6-1。同じ模型） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25486443（実験数学 6-6。前の回） | DOI | Publication / Working paper |
| References | 10.1103/PhysRevD.62.043008（文献 [1]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.83.024021（文献 [2]） | DOI | Publication / Journal article |
| References | 10.1142/S0218271815500200（文献 [3]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.102.084016（文献 [4]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.90.024035（文献 [5]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series7_stability_width_20261221 | URL | Other |

## 上げるファイル（3 個）

台本 `build_package_7_1.py` で 2 回組み立て、同じバイトになった。展開した一式の中だけで、照合の出力・正確な地図・(1, 0) の証明の出力・図（日英）を作り直し、バイト単位で一致した。束のコードと部品は監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_7-1_EN.md` | 36,048 B | `3759bae680bdb284bc3c14832e40861639e309343a4e51b4a6488aa17bea2ff6` | `180e1146c1592551672072c62cbc5fc8` |
| `GeoEnclosure_Experiment_7-1_package_v1.0.zip` | 2,661,290 B | `8364d3fc1314511c0b7ca7acbe764b46599950af1e4ee02f05038f09b7ed0090` | `c9636a8a18ca04f9ab1ed44803d4129a` |
| `GeoEnclosure_Experiment_7-1_figures.zip` | 483,934 B | `c9ea83ba3554846e0bc38c632f00fbbfdbca98c7521d2206e84dc60ff53cf7bd` | `d268e466fe4e0ec0777132fed39d699a` |

## 公開の手順（Judge）

1. 新しい登録に 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. DOI を予約したら、番号を監査に知らせる（一式に入っていないことを確かめる）。
4. Publish（取り消せない）。公開後、DOI を監査に知らせる。
