# Zenodo 投稿票：GeoEnclosure 実験数学 4-1（二つのねじれ角の配座の地図）

2026-12-15 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 4-1: A Conformation Map of a Chain with Two Torsion Angles — Coupling Creates Bands with Five and Seven Minima, and the Two Bundles Agree on Every Cell That Both Count |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; Arb; conformational analysis; torsion angles; potential energy surface; torus; Morse theory; stationary points; Krawczyk method; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The first report of the fourth series of GeoEnclosure Experiments (molecular shape and quantum problems). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: a shape-only energy of a chain with two torsion angles on the torus, E = V(φ₁) + V(φ₂) − κ sin φ₁ sin φ₂, with V(φ) = (u/2)(1 + cos φ) + (v/2)(1 − cos 2φ) + (1/2)(1 + cos 3φ) of OPLS type. The coupling raises the energy of opposite-sign gauche pairs. No real molecule or force field is claimed. The stationary points (minima, saddles, maxima) are counted as points of the labelled torus on 64 × 64 closed cells of (u, v) = (V₁/V₃, V₂/V₃) ∈ [−8, 8] × [−4, 4]; a cell is counted only if one triple holds and no stationary point is degenerate for every parameter in it. Main model κ = 1/2; answer check κ = 0, whose counts follow in closed form and were sealed by SHA-256 before any result.

Two bundles: a primary bundle built with the GeoEnclosure software package (beta 0.3.0, Arb at 128 bits) through its public interface only, measuring cosines and sine signs, isolating stationary points exactly in rational arithmetic and confirming each by a two-dimensional Krawczyk test; and a check bundle written without seeing the package, the primary bundle or its documents (binary64 with outward rounding), counting in r = φ/π.

Results (research PC, one run each): for κ = 1/2 both counted 2,862 cells with no difference in any count; 52 cells were counted by the primary bundle only and 1,182 were undecided in both. For κ = 0 both counted 3,746 cells with no difference; the primary bundle reproduced the sealed closed form on all 3,750 cells where it is constant and was undecided exactly on the 346 cells its boundary touches. With coupling, narrow bands appear with 5 and 7 minima and with unequal numbers of minima and maxima (5/14/9, 7/11/4 and their mirror images), which no product of one-torsion counts can give. Whenever the number of minima is odd, the trans–trans point is a minimum. These are observations of the map; odd counts from coupling are known for real molecules (n-pentane has eleven minima).

Checks: minima − saddles + maxima = 0 on every counted cell; a mirror symmetry v → −v exchanging minima and maxima, derived by the audit after the results and not told to either builder, holds on all four tables. The angle operations of the package (sin, cos, atan) were used in full runs for the first time; no defect was found.

Contents: the note (English), Figure 1 with its script, the primary bundle and the package source as run, the primary bundle's full-run ledgers, the check bundle, all four cell tables, the comparison and answer-key scripts with the unsealed answer and their outputs, and the rulings, requests, audits, literature notes and review log.

Use of AI: package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、9 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25185387（実験数学 3-1） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25152915（実験数学 2-2） | DOI | Publication / Working paper |
| References | arXiv:0907.3110（Gruzman, Karton, Martin 2009） | arXiv | **Publication / Preprint** |
| References | 10.1039/C0CP02644A（Zheng ら 2011） | DOI | **Publication / Journal article** |
| References | arXiv:1907.07770（Membrillo-Solis ら 2019） | arXiv | **Publication / Preprint** |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/conformation-4-1-20261215/examples/conformation-4-1 | URL | Software |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/conformation-4-1-20261215/package | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/conformation_4_20261214 | URL | Other |

- arXiv の 2 行は Scheme を **arXiv** にする（DOI のままだと 3-1 の Handle のように赤い誤りが出る）。Preprint と Journal article の種類も、プレビューで確かめる。
- Is supplemented by の 2 行は、関係を **Is supplemented by** にする（3-1 で Is supplement to になっていた所）。

## 上げるファイル（3 個）

正の束の本番の出力は Dig の zip（`3336b2eb…8c09`、05:19 JST に受領、中の 8 ファイルは記録の一覧と一致）から入れた。組み立ては 2 回して同じバイト。展開して全ファイルのハッシュが合い、同梱の突き合わせの台本で食い違い 0 を再現。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_4-1_EN.md` | 19,773 B | `ec462d6870fcbd343feb9e0e93416743273fe5a740e4a41b7b9321cff9ddc0b5` | `f405e8d6c7548f029f8525ea9b2e32ec` |
| `GeoEnclosure_Experiment_4-1_package_v1.0.zip` | 1,591,397 B | `4218080dcaca961d9042fd62d18847e4888be11397163832780a877ab9506d99` | `852e41ced52b221396947da0b5d6bea5` |
| `GeoEnclosure_Experiment_4-1_figure_1.zip` | 75,511 B | `a30070df75e76f70a9cc85b6fc63bc52cb6b970b635bc82c90d52632681ad74f` | `530616760bd7bbc98a2f28733c8821bb` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_4_1_en.png`）。下書きの印「DRAFT for review」を外しただけ。
- 一式の zip の中身の一覧（111 ファイル）は `PACKAGE_4-1_v1.0_SHA256SUMS.txt`。投稿票・この一覧・日本語の参考訳は束に入れない。
- 図の zip は PNG を包んだもの（無圧縮、SHA256SUMS と MD5SUMS 入り）。
