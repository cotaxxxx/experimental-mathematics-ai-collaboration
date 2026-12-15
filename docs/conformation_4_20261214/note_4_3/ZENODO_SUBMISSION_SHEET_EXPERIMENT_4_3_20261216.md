# Zenodo 投稿票：GeoEnclosure 実験数学 4-3（段のある量子井戸の束縛状態の数）

2026-12-16 · Claude（監査）が用意。**投稿するのは Judge。** DOI は新しく予約してよいが、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 4-3: The Number of Bound States of a Stepped Quantum Well over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Closed Form on Every Cell and Matches a Count Formula for the Main Model Found after the Runs |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; Arb; bound states; quantum well; stepped potential; Schrödinger equation; eigenvalue counting; min–max principle; phase method; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The third and last report of the fourth series of GeoEnclosure Experiments (molecular shape and quantum problems). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. The series is an experiment in a method of exploring a whole parameter space; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: a quantum well with left wall w²V, a flat floor of width 1/2, a step σV and right wall V. The number N of bound states was counted on 64 × 64 closed cells of (R, w) ∈ [0, 16] × [0, 1], for every point in a cell; main model σ = 1/4, answer check σ = 0 (closed form sealed by SHA-256 before any result).

Two bundles, two methods: a primary bundle built with the GeoEnclosure software package 0.3.2 through its public interface proves by min–max that N does not decrease in R or in w, so that a cell is decided by its two corners, and counts at each corner with a continuous phase; a check bundle written without seeing the package counts roots on pieces of an angle variable. Each full run was done once on a research PC.

Results: the two bundles agree on every cell that both count (main 3,549, answer check 3,521; conflicts 0). The primary bundle gives the count on 92.1 % of the main plane, leaves undecided only cells where a new state appears, and reproduces the sealed closed form on every cell of the answer check. After the runs, a count formula N = ⌈(Lw + φ)/π⌉ for the main model was derived in review; checked against it (not sealed, and less independent, since it rewrites the primary bundle's own phase derivation), every counted cell has the right N and every undecided cell has different counts at its two corners. The step never raises the count (a theorem by min–max); on the cells counted in both models the count is equal (2,605) or lower by exactly one (822).

Contents: the note (English), Figure 1 with its script, the primary bundle and the package source as run, the primary bundle's full-run output with ledgers and execution logs, the check bundle (versions 1 and 2) and its full-run output, all cell tables, the comparison, answer-key and post-hoc formula scripts with the unsealed answer and their outputs, and the rulings, requests, audits and review log.

Use of AI: GeoEnclosure software package and primary bundle by ChatGPT (OpenAI) under the author's direction; check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic); reviews of the note by Muse (Meta), Claude Code (Anthropic) and Codex (OpenAI), the last also deriving, after the runs, the count formula of the main model reported in §6. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、8 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25231482（実験数学 4-2） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25210756（実験数学 4-1） | DOI | Publication / Working paper |
| References | arXiv:1906.05697（Barsan） | arXiv | **Publication / Preprint** |
| References | arXiv:1408.1831（Hernández-Cabrera, Aceituno） | arXiv | **Publication / Preprint** |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/stepped-well-4-3-20261215/examples/stepped-well-4-3 | URL | Software |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/stepped-well-4-3-20261215/package | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/conformation_4_20261214 | URL | Other |

- arXiv の 2 行は Scheme を **arXiv**、種類を **Preprint** にする。教科書 2 冊（Landau–Lifshitz、Messiah）は識別子がないので短報の文献だけに置く。

## 上げるファイル（3 個）

正の束の本番の出力は Dig の zip（`33b3bbb2…60ae`）を、検算の束 版 2 の出力は zip（`db20b303…2cdaf`）を、どちらもそのまま入れた。組み立ては 2 回して同じバイト。展開して全ファイルのハッシュが合い、同梱の台本で、両方が数えた区画の食い違い 0、答えの控えとの一致（正の束は全区画、検算の束は言い過ぎ 0）、事後の数の式の照合（数えた 3,773・3,727 区画で一致、未決はすべて二つの角の数が違う）を再現。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_4-3_EN.md` | 21,788 B | `b1c627ee73968c8b21d54484348f572f7cfe4887a919fe7832462000ebcc7286` | `cd06c9ea57ab3ec1642cddeeb7c43303` |
| `GeoEnclosure_Experiment_4-3_package_v1.0.zip` | 4,866,525 B | `8e654e1a083815ed4b091f78a26d5f1ff6155e54f7925780d1dd6ede3655173f` | `46ecd554b3c80860029f2e0c58a0afcd` |
| `GeoEnclosure_Experiment_4-3_figure_1.zip` | 114,683 B | `9dee9d7b7ae604fa1524252894c63c88da0eb5687be9cb3903cc53179f626444` | `7f60c35465cb83f455f47fc644ea4cbd` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_4_3_en.png`）。
- 一式の zip の中身の一覧（374 ファイル）は `PACKAGE_4-3_v1.0_SHA256SUMS.txt`。
