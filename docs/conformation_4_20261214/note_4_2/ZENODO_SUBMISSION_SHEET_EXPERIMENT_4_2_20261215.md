# Zenodo 投稿票：GeoEnclosure 実験数学 4-2（色のついた雑音を混ぜた二つの量子ビットのもつれの地図）

2026-12-15 · Claude（監査）が用意。**投稿するのは Judge。** 下書きで予約した DOI（25231482）は短報と zip に書き入れていない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 4-2: An Entanglement Map of Two Qubits with Coloured Noise — Two Independent Bundles Agree on All 8,192 Cells, Undecided Ones Included, and Match the Boundary Formulas of Both Models |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; Arb; quantum entanglement; two-qubit states; coloured noise; Peres–Horodecki criterion; partial transpose; CHSH inequality; Bell nonlocality; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The second report of the fourth series of GeoEnclosure Experiments (molecular shape and quantum problems). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. The series is an experiment in a method of exploring a whole parameter space; findings are by-products. No classification is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Model: two qubits in the state ρ = pΦ⁺ + (1 − p)[qN + (1 − q)I/4] with coloured noise N = |+0⟩⟨+0| (main) or N = |01⟩⟨01| (answer check, whose closed-form answer was sealed by SHA-256 before any result). On 64 × 64 closed cells of (p, q) ∈ [0, 1]², every state in a cell is classified as not entangled, entangled, or CHSH-violating, by the sign of det ρ^{T_B} (a two-qubit state is separable if and only if det ρ^{T_B} ≥ 0) and of the principal minors of W = U − sI (CHSH is violated if and only if W is not positive semidefinite). No eigenvalue or root is computed.

Two bundles: a primary bundle built with the GeoEnclosure software package 0.3.2 through its public interface, run on both backends (standard library and Arb, byte-identical tables), and a check bundle written without seeing the package or the primary bundle. Each full run was done once on a research PC.

Results: the two bundles gave the same status and the same class on all 8,192 cells (7,881 counted, 311 undecided). Main model: 3,938 cells counted (96.1 %), 925 not entangled, 1,630 entangled, 1,383 CHSH-violating. Check model: 3,943 counted (96.3 %), equal to the sealed closed form on every cell. The map was made without knowing the main model's boundaries. After the runs, closed forms were derived in review: entangled if and only if p > p_E(q) = (√(1 + 2q − 2q²) − q)/(2 + √(1 + 2q − 2q²) − q), CHSH-violating if and only if 1 − 2p² < q(1 − p)√(1 − p²). Checked against them (not sealed), every counted cell has the right class and the 158 undecided cells are exactly the cells a boundary crosses (85 entanglement, 73 CHSH). Noise along |+0⟩ moves both boundaries to smaller p; at q = 1 every p > 0 is entangled and the CHSH threshold falls from 1/√2 to 0.567.

Software: an external review of the package found defects fixed in 0.3.1 and 0.3.2; the only one that could make an enclosure miss the true value (overflow with fixed-width integer parts) is used by no bundle here nor by any earlier published run.

Contents: the note (English), Figure 1 with its script, the primary bundle and the package source as run, the primary bundle's full-run output with ledgers and execution logs, the check bundle, all cell tables, the comparison, answer-key and post-hoc witness scripts with the unsealed answer and their outputs, and the rulings, requests, audits, literature notes and review log.

Use of AI: package and primary bundle by ChatGPT (OpenAI) under the author's direction; external software review of the package by Codex (OpenAI); check bundle by Muse (Meta) without seeing the package or the primary bundle; research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, comparison and draft by Claude (Anthropic); reviews of the note by Muse (Meta), Claude Code (Anthropic) and Codex (OpenAI), the last also deriving, after the runs, the boundary formulas of the main model. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、10 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25210756（実験数学 4-1） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25185387（実験数学 3-1） | DOI | Publication / Working paper |
| References | 10.1103/PhysRevA.40.4277（Werner 1989） | DOI | **Publication / Journal article** |
| References | arXiv:quant-ph/0604109（Augusiak, Demianowicz, Horodecki） | arXiv | **Publication / Preprint** |
| References | 10.1088/1751-8113/47/42/424025（Tran, Laskowski, Paterek 2014） | DOI | **Publication / Journal article** |
| References | arXiv:2608.17609（Trinh） | arXiv | **Publication / Preprint** |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/entanglement-4-2-20261215/examples/entanglement-4-2 | URL | Software |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/astra/entanglement-4-2-20261215/package | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/conformation_4_20261214 | URL | Other |

- arXiv の 2 行は Scheme を **arXiv** にする。Journal article と Preprint の種類もプレビューで確かめる。
- Is supplemented by の 2 行は、関係を **Is supplemented by** にする。

## 上げるファイル（3 個）

正の束の本番の出力は Dig の zip（`6584aacc…f5e3`、18:57 JST に受領、中の `SHA256SUMS` で全ファイル OK、区画の表 4 本は公開済みの表 c4a4ef47…・91cee0a3… と同じ）をそのまま `results/primary_full/` に入れた。組み立ては 2 回して同じバイト。展開して全ファイルのハッシュが合い、同梱の突き合わせの台本で食い違い 0、答えの控えとの一致、未決の区画の有理点の検算（85 + 73、89 + 64）を再現。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_4-2_EN.md` | 23,437 B | `0d394e53c88df5fcd3a55be2c8d73641f588462ff3845f5d6f5f7dd24d839942` | `b5c63eb82d86bb52e705aa239f0f0f58` |
| `GeoEnclosure_Experiment_4-2_package_v1.0.zip` | 2,584,188 B | `754d69c177b39d2851d18845ae278815f46732680af964a5c506c9e31ca5f4de` | `38dadcfb795d8403131817dd83b1d1bc` |
| `GeoEnclosure_Experiment_4-2_figure_1.zip` | 86,619 B | `095df16ea13f785261a0d549ffaf3f1274ba2b18ca9a0072fc42b40f4a49b668` | `3cd893952c6f9f234109ed25a6a5ae40` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/figure_4_2_en.png`）。下書きの印「DRAFT for review」を外しただけ。
- 一式の zip の中身の一覧（391 ファイル）は `PACKAGE_4-2_v1.0_SHA256SUMS.txt`。投稿票・この一覧・日本語の参考訳は束に入れない。
- 図の zip は PNG を包んだもの（無圧縮、SHA256SUMS と MD5SUMS 入り）。
