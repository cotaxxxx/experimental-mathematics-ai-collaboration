# Zenodo 投稿票：GeoEnclosure 実験数学 6-4（ブラックホールの影は、どこから平らになるのか）

2026-12-20 · Claude（監査）が用意（査読 2 回、日英の照合 3 回、台帳の全葉の再生、i = 22 の原因、確かめ 3 の範囲を反映した版）。**投稿するのは Judge。** DOI は新しく予約してよいが、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 6-4: Where Does a Black Hole Shadow Become Flat? — In the Counted Cells, No Flat Line Is Visible at 45° |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（短報の頭書きは 2026-12-20。別の日に公開するなら、監査が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; rotating black holes; black hole shadow; NHEKline; extremal spin; Gürses–Gürsey metric; asymptotic safety; quantum gravity; parameter map; critical inclination; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The fourth report of the sixth series of GeoEnclosure Experiments (candidate theories of quantum gravity). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. The series is an experiment in a method for drawing maps of conditions; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Question: for Kerr at extremal spin, part of the shadow edge becomes a straight line (the NHEKline), visible only to observers inclined more than about 47° from the spin axis. What happens to this flat line when the quantum-corrected model of 6-1 is made to rotate?

Model: the Kerr mass is replaced by m(r) = r³/(r³ + w(r + γ)) in the Gürses–Gürsey form, Δ = r² + a² − 2m(r)r, over (w, γ) ∈ [0, 1] × [0, 8] in 64 × 64 closed cells. For each cell four numbers are counted: k (a non-degenerate horizon at a = 0, equivalently a positive extremal spin) and e90, e60, e45 (at extremal spin, whether the shadow edge seen at 90°, 60° or 45° from the spin axis has a flat line of positive length). The check model (γ replaced by 0) has exact critical values from resultants (e90 at w = (14√3 − 15)/16 ≈ 0.57804, e60 at w ≈ 0.30812, k at w = 1, none at 45°); the audit turned them into cell-by-cell answers and sealed them by SHA-256 before any result.

Two bundles: a primary bundle built by Gemini with GeoEnclosure component 0.4.0 (not published on Zenodo; included in the package) through its public API only, stdlib backend; and a checking bundle written by Muse without seeing the component or the primary bundle, with its own outward-rounded binary64 intervals. Each production run was done once on a research PC, in isolation.

Results: the two bundles agree in all four numbers in every cell both counted (main 3,571, check 3,776; conflicts 0). For the check model neither bundle counted a value different from the sealed answer, nor counted where the answer is undecided. The consistency conditions (k = 0 ⇒ all e = 0; e45 ≤ e60 ≤ e90) never failed. A replay of every leaf of the primary bundle's two ledgers matched all 22,224 observation expressions (a self-consistency check of the ledgers, not an independent proof). There is no sealed answer for the main model; its evidence is the agreement of the two bundles and the Kerr tuple (1, 1, 1, 0) in the column containing Kerr, and the design, audit and the parts added in 0.4.0 involve the same AI model family. In the counted cells: no cell has a flat line visible at 45°; as γ grows, the region with a flat line shrinks toward small w; and a wide band (597 cells) has a horizon but no flat line even at extremal spin. Only four tuples appear, always in the order (1,1,1,0) → (1,1,0,0) → (1,0,0,0) → (0,0,0,0) along rows and columns. These are statements about counted cells, not proofs of monotonicity. The checking bundle counted more of the plane (92.5 %) than the primary bundle (87.2 %); part of the difference, and the primary bundle's undecided column i = 22 of the check model, was traced to a root of an auxiliary polynomial crossing an end of the interval on which it counted roots. Deviations, including a rejected first version of the primary bundle, are recorded in the note.

Contents: the note (English, with a Japanese reference translation), Figures 1 and 2 with their scripts, the primary bundle and component 0.4.0, the checking bundle, the production cell tables, ledgers, CLAIMS and run logs, the ledger replay output, the sealed answer as sealed and opened with the script that made it and a floating-point cross-check, the comparison, count and replay scripts and their outputs, a floating-point scan for the cause of the undecided column, and the plan, design, rulings, requests, audits, research-PC records, reviews, review log, component fix log and the review records of component 0.4.0.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in component 0.4.0 by Claude (Anthropic), reviewed twice by Claude Code (Anthropic); primary bundle by Gemini (Google), given only the component and its documents, the design and the request; checking bundle by Muse (Meta); research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, sealed answer, comparison, drafts and figures by Claude (Anthropic); reviews of the note by ChatGPT 6.2 (OpenAI; review 1, and an English–Japanese check with final review), Claude Code (Anthropic; review 2 and a check of the English version 1.0, from the same AI model family as the audit) and Gemini (Google; an English–Japanese check, as the maker of the primary bundle). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、10 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0。正の束が使った 0.4.0 の元の版） | DOI | Software |
| References | 10.5281/zenodo.25415507（実験数学 6-1。回す前の模型） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25416800（実験数学 6-2） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25429411（実験数学 6-3） | DOI | Publication / Working paper |
| References | 10.1093/mnras/sty039（Gralla–Lupsasca–Strominger 2018、文献 [2]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.97.064017（Lupsasca–Porfyriadis–Shi 2018、文献 [3]） | DOI | Publication / Journal article |
| References | 10.1063/1.522480（Gürses–Gürsey 1975、文献 [4]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.62.043008（Bonanno–Reuter 2000、文献 [7]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.97.064021（Tsukamoto 2018、文献 [8]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218 | URL | Other |

- 正の束が使った部品 0.4.0 は Zenodo に版がないので、「Is supplement to」は付けない。0.4.0 の zip は一式に入っている。
- ほかの文献（Bardeen、Bambi–Modesto、Abdujabbarov ら、Reuter–Tuiran、Zhang ら、Torres、Kumar ら、Held ら、Guo ら、Yan）は短報の文献だけに置く。
- GeoEnclosure 1.0 の Resource type は、1.0 の登録の種別に合わせる（6-3 と同じ）。

## 上げるファイル（3 個）

組み立ては監査の台本 `build_package_6_4.py`（一式の中にも `audit/` にある）で 2 回して、同じバイト。新しいフォルダに展開して全ファイルのハッシュ（72 件）が合った。一式の中身だけで、比べる台本の出力 2 本、数の集計、図 1 と図 2（日英 4 枚）を作り直し、どれもバイト単位で一致した。i = 22 の原因の台本も一式の中で流し直せた。束のコードと部品は監査の環境では流していない（台帳の再生は研究 PC で流した）。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_6-4_EN.md` | 40,615 B | `ba1e223c018071552cc95770b297f9e167a3f08bf74558c652f2c48fb1fe5f10` | `32527e91e6f0c9992d221702ba22c541` |
| `GeoEnclosure_Experiment_6-4_package_v1.0.zip` | 3,088,135 B | `bff10860e1da2149ab9b0f9c7125b2a037042c34c72e0d52bf29b092f59b5b70` | `e6338c4d4d13b46a5368116e37793d81` |
| `GeoEnclosure_Experiment_6-4_figures.zip` | 335,690 B | `2e31a5f5b6cc864a70cc9e4c51684a5e8d33e93d03b500f84bd9f41655d3aaf7` | `62d73735829a1a313c72a888d19772b5` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/`）。下書きとの違いは、頭書きの「Version 1.0」と図へのリンクだけ。日本語版の頭書きは「版 1.0（英語版が正本。これは日本語の参考訳）」。
- 一式の zip の中身の一覧（73 ファイル）は `PACKAGE_6-4_v1.0_SHA256SUMS.txt`（72 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 73 ファイル）。
- 束の zip 2 個と部品 0.4.0 の zip は、受け取ったバイトのまま入れた（正の束の版 2 e02a33a6…、検算の束 1208f8da…、部品 bf9363c2…。監査の記録と一致）。正の束の本番の CLAIMS 2 本は、受け取ったときに監査がハッシュを取った（main de4ba53f…、check 60d4ab31…）。
- `chat_checks/stats_6_4.py` は、手元の道の名前を引数に変えた（出力の `stats_6_4.json` はバイト単位で同じことを確かめた）。

## 公開の手順（Judge）

1. New upload で上の 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 上の表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。
4. 公開後、DOI を監査に知らせる。監査が `RECORD_EXPERIMENT_6_4_PUBLISHED.md` を書き、研究 PC に API・再ダウンロード・DOI の解決の確かめを頼む。
