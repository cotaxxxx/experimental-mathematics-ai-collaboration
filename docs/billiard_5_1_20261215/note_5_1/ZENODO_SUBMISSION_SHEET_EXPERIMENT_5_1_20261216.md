# Zenodo 投稿票：GeoEnclosure 実験数学 5-1（凸なビリヤード台の往復軌道）

2026-12-16 · Claude（監査）が用意。**投稿するのは Judge。** DOI は新しく予約してよいが、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 5-1: Bouncing-Ball Orbits of a Convex Billiard over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and Neither Overclaims against the Sealed Closed Form |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; billiards; periodic orbits; bouncing-ball orbits; linear stability; inverse hyperbolic orbits; width function; double normals; quantum chaos; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The first report of the fifth series of GeoEnclosure Experiments (the classical side of quantum chaos). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. The series is an experiment in a method of exploring a whole parameter space; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY. No quantum computation is made.

Model: a convex billiard table r(φ) = 1 + a cos 2φ + b cos 4φ + c cos 3φ. Its bouncing-ball (period-2) orbits were counted by linear-stability type — elliptic, hyperbolic, inverse hyperbolic, from g₁g₂ with g_k = 1 − L/R_k — on 64 × 64 closed cells of (a, b) ∈ [0, 1/10] × [−1/40, 1/40], for every point in a cell; main model c = 1/50, answer check c = 0 (closed form sealed by SHA-256 before any result).

Two bundles, one quantity: both measured the width W(θ), whose stationary points are the bouncing-ball orbits, with W″ = R₁ + R₂ − W giving the type. A primary bundle built with the GeoEnclosure software package 0.3.2 through its public interface groups angle bands over whole parameter boxes and proves monotonicity on each group; a check bundle written without seeing the package counts at the cell centre with interval Newton and excludes changes over the whole cell. Each full run was done once on a research PC, the check bundle's tables sealed until the primary run had finished.

Results: the two bundles agree on every cell that both count (main 3,283, answer check 3,625; conflicts 0), n_h = n_e + n_i holds on every counted cell, and against the sealed answer neither bundle overclaims (the primary bundle counts 3,702 of its 3,767 countable cells, the check bundle 3,633). The distortion c = 1/50 brings in triples the answer check cannot have: (0, 2, 2) with two inverse-hyperbolic orbits, (1, 2, 1), and six orbits (3, 3, 0) next to the origin (primary bundle only). In a lower-right wedge 176 cells are undecided in both bundles; a check added in review and confirmed by the audit shows that the main model's vertical orbit has g < −1/200 on the whole plane, so there g² is small but not zero.

Contents: the note (English), Figure 1 with its script, the primary bundle and the package source as run, the primary bundle's full-run output with ledgers and execution records, the check bundle (versions 1 and 2) and its full-run tables, all cell tables, the comparison, answer-key, vertical-orbit and floating-point probe scripts with the unsealed answer and outputs, and the design, rulings, requests, audits and review log.

Use of AI: GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison, probe and draft by Claude (Anthropic); reviews of the note by ChatGPT (OpenAI), Claude Code (Anthropic), Muse (Meta) and Codex (OpenAI), the last also showing the vertical-orbit bound, which the audit re-derived and checked. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、13 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25281607（実験数学 4-3） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25231482（実験数学 4-2） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25210756（実験数学 4-1） | DOI | Publication / Working paper |
| References | 10.1063/1.1665596（Gutzwiller） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevLett.53.1515（Heller） | DOI | Publication / Journal article |
| References | 10.1364/AO.5.001550（Kogelnik, Li） | DOI | Publication / Journal article |
| References | arXiv:nlin/0410019（Kamphorst, Pinto-de-Carvalho） | arXiv | **Publication / Preprint** |
| References | arXiv:2410.02509（Damasceno ら） | arXiv | **Publication / Preprint** |
| References | arXiv:2602.15272（Bishop ら） | arXiv | **Publication / Preprint** |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/billiard-5-1-20261216/examples/billiard-5-1 | URL | Software |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/billiard-5-1-20261216/package | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/billiard_5_1_20261215 | URL | Other |

- Berry、Robnik、Dullin らは DOI を確かめていないので、短報の文献だけに置く。
- arXiv の 3 行は Scheme を **arXiv**、種類を **Preprint** にする。Journal article の 3 行は種類を Journal article に。

## 上げるファイル（3 個）

正の束の本番の出力は Dig の zip（`004f46f7…ef1b`、217,593,156 B）を、検算の束 版 2 の本番の表は zip（`4b7bfd57…107d`）を、どちらもそのまま入れた（一式の zip の中では zip と png は無圧縮で格納）。組み立ては 2 回して同じバイト。新しいフォルダに展開して全ファイルのハッシュ（133 件）が合い、同梱の台本で突き合わせの出力を再現（両方の JSON がバイト単位で一致）、縦の軌道の上界の点検も PASS。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_5-1_EN.md` | 27,564 B | `e1a82de665ecc23a4fb54a4d8046ab40fc16f6be456c22ced63555e660b426ef` | `2c136f8bc6acc682f8d5e8a2b28c1cff` |
| `GeoEnclosure_Experiment_5-1_package_v1.0.zip` | 227,732,478 B | `e814de680de5ec58586c2728376093fc2b824067bc11e2d93d8b2dcc07c47159` | `6b103fea44799aeb512f7230e35eb861` |
| `GeoEnclosure_Experiment_5-1_figure_1.zip` | 121,248 B | `0bba0a83cd5777a70fd41f586d8e8cbf7844cd40256ab18dfa1d51acfe6733de` | `587da8ce17252fe52832ff5c7810f8fe` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_5_1_en.png`）。
- 一式の zip の中身の一覧（134 ファイル）は `PACKAGE_5-1_v1.0_SHA256SUMS.txt`。
