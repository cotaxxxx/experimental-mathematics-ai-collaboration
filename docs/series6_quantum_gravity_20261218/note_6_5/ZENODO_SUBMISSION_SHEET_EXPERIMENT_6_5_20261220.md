# Zenodo 投稿票：GeoEnclosure 実験数学 6-5（回転する量子補正模型の地平線・光の輪・ISCO 型の点）

2026-12-20 · Claude（監査）が用意（査読 3 回、日英の照合 2 回、Muse の英語版の監査を反映した版）。**投稿するのは Judge。** 予約した DOI は短報と zip に書き入れない（組み立ての台本が、予約した番号が入っていないことを、番号そのものを書かずにハッシュで確かめる）。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 6-5: Horizons, Equatorial Light Rings and ISCO-Type Points of a Rotating Quantum-Corrected Model, Counted by Five Numbers in Each Cell of the Parameter Plane |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（短報の頭書きは 2026-12-20。別の日に公開するなら、監査が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; rotating black holes; regular black holes; light rings; ISCO; circular orbits; horizonless spacetimes; Gürses–Gürsey metric; asymptotic safety; quantum gravity; parameter map; independent verification; experimental mathematics; AI-assisted research |

### Description（英語）

```
The fifth report of the sixth series of GeoEnclosure Experiments (candidate theories of quantum gravity). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. The series is an experiment in a method for drawing maps of conditions; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Question: in the equatorial plane of a Kerr black hole (0 < a < 1) there are two horizons, one light ring and one ISCO for each sense of rotation. When the quantum-corrected model of 6-1 is made to rotate, where and how do these numbers change?

Model: the Kerr mass is replaced by m(r) = r³/(r³ + w(r + γ)) in the Gürses–Gürsey form, Δ = r² + a² − 2m(r)r, γ = 9/2, over the parameter plane (w, a) ∈ [0, 8/5] × [0, 5/4] in 64 × 64 closed cells, including the region beyond a = 1 without a horizon. The metric is taken as given; which field equations it solves, if any, is not asked. For each cell five numbers are counted: the number of horizons h; the number of light rings on each branch of the light-ring equation, p₊ and p₋; and the number of ISCO-type points (simple roots of dE/dr = 0) on the prograde and retrograde families of timelike circular orbits, i₊ and i₋. A cell is counted only if one tuple is shown to hold throughout the closed cell with every counted root simple. The check model (γ replaced by 0) has candidate curves from discriminants and resultants; the audit turned them into cell-by-cell answers and sealed them by SHA-256 before any result.

Two bundles: a primary bundle built by Gemini with GeoEnclosure component 0.5.0 (not published on Zenodo; included in the package) through its public API only, Arb backend, with a format-0.4 ledger of root-window witnesses and sign rules; and a checking bundle written by Muse without seeing the component or the primary bundle, with its own outward-rounded binary64 interval and affine arithmetic. Each production run was done once on a research PC, in isolation.

Results: the two bundles gave the same tuple in each cell both counted (main 2,536, check 867; conflicts 0). In the check model, in the cells the sealed answer decided, neither bundle counted a tuple different from it, and neither counted a cell where the answer showed that the tuple changes. In the main model, all 3,487 cells counted by at least one bundle matched the audit's sealed floating-point preview at cell centres. Replaying every claimed leaf of the primary bundle's two ledgers gave unruled = 0; the format-0.4 rules check local facts of each window only, and 1,818 of the 4,908 claimed main-model leaves pass a rule that imposes no condition on counted roots. There is no sealed answer for the main model, and the design, audit, sealed answer, preview and the parts added in 0.5.0 involve the same AI model family. In the counted cells: cells with horizons lie only at w ≤ 1/5, a ≤ 215/256; without a horizon, each branch has zero or two light rings (never more); a wide band (743 cells) keeps a pair of light rings only on the minus branch; and only seven tuples appear. These are statements about counted cells, not proofs. The checking bundle counted more of the plane (85.1 %) than the primary bundle (62.0 %); one constraint behind the difference was traced to the ledger format (fix log items 19–22). Deviations, including a soundness hole found and fixed in the checking bundle before production, are recorded in the note.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its script, the primary bundle and component 0.5.0, the checking bundle, the production cell tables, ledgers, CLAIMS, run logs and replay outputs, the sealed answer with its curves, log and script, the floating-point preview and cross-check, the comparison, number-check and replay scripts and their outputs, the audit's sympy checks, and the plan, design, rulings, requests, audits, research-PC records, memo, reviews, review log, component fix log and the records of component 0.5.0.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in components 0.4.0 and 0.5.0 by Claude (Anthropic); primary bundle by Gemini (Google), given only the component and its documents, the design and the request; checking bundle by Muse (Meta); research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, sealed answer, preview, comparison, drafts and figures by Claude (Anthropic); reviews of the note by ChatGPT 6.2 (OpenAI; review 1), Claude Code (Anthropic; review 2 and a Japanese/English check, from the same AI model family as the audit), Gemini (Google; review 3, as the maker of the primary bundle), Codex (OpenAI; a Japanese/English check) and Muse (Meta; an audit of the English version, as the maker of the checking bundle). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、11 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0。正の束が使った 0.5.0 の元の版） | DOI | Software |
| References | 10.5281/zenodo.25415507（実験数学 6-1。回す前の模型） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25435590（実験数学 6-4。同じ回した模型の影） | DOI | Publication / Working paper |
| References | 10.1086/151796（Bardeen–Press–Teukolsky 1972、文献 [2]） | DOI | Publication / Journal article |
| References | 10.1063/1.522480（Gürses–Gürsey 1975、文献 [3]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.62.043008（Bonanno–Reuter 2000、文献 [6]） | DOI | Publication / Journal article |
| References | 10.1007/s10714-017-2236-5（Torres 2017、文献 [7]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevLett.119.251102（Cunha–Berti–Herdeiro 2017、文献 [8]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevLett.124.181101（Cunha–Herdeiro 2020、文献 [9]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.84.044030（Pugliese–Quevedo–Ruffini 2011、文献 [18]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218 | URL | Other |

- 部品 0.5.0 は Zenodo に版がないので、「Is supplement to」は付けない。0.5.0 の zip は一式に入っている。
- ほかの文献は短報の文献だけに置く。
- GeoEnclosure 1.0 の Resource type は、1.0 の登録の種別に合わせる（6-3・6-4 と同じ）。

## 上げるファイル（3 個）

組み立ては監査の台本 `build_package_6_5.py`（一式の中にも `audit/` にある）で 2 回して、同じバイト。新しいフォルダに展開して全ファイルのハッシュ（81 件）が合った。一式の中身だけで、比べる台本の出力 2 本、数の確かめ（63 件すべて OK）の出力、図 1（日英 2 枚）を作り直し、どれもバイト単位で一致した。束のコードと部品は監査の環境では流していない（台帳の再生は研究 PC で流した）。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_6-5_EN.md` | 52,319 B | `a73d73aae6d2d86c4a2229f8109221a02baa85d436adb5e49fa269b6bdd72e12` | `e2ef0a25598839d74c6d56b145bd00bd` |
| `GeoEnclosure_Experiment_6-5_package_v1.0.zip` | 6,315,530 B | `6f50707fcc41f0a5db3a20ce4b8cb785ff948ab4ff8bf499a31fe6cfd4067a99` | `705fae4497f2dd3dd2bbd4c28422c22d` |
| `GeoEnclosure_Experiment_6-5_figures.zip` | 162,069 B | `2c142e60819d31bb7eb4a1f7e1546a0e36b76dd7d9913159ac13d9d9bb96a8cd` | `a4cb1ad2b8bc57381a739e8e65e94eb0` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/`）。下書きとの違いは、頭書きの「Version 1.0」と図へのリンクだけ。日本語版の頭書きは「版 1.0（英語版が正本。これは日本語の参考訳）」。
- 一式の zip の中身の一覧は `PACKAGE_6-5_v1.0_SHA256SUMS.txt`（81 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 82 ファイル）。
- 束の zip 2 個と部品 0.5.0 の zip は、受け取ったバイトのまま入れた（正の束の版 2.1 efc43929…、検算の束の版 2 0c1de811…、部品 da05664f…。監査の記録と一致）。本番の表・台帳・ログは研究 PC の報告のハッシュと一致。CLAIMS 2 本と再生の出力 4 本は、受け取ったときのハッシュで固定した。
- 査読 1 が添えた確かめの台本は、監査が流していないので一式に入れていない（README に書いた）。

## 公開の手順（Judge）

1. 開いている新しい登録に上の 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 上の表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。
4. 公開後、DOI を監査に知らせる。監査が `RECORD_EXPERIMENT_6_5_PUBLISHED.md` を書き、研究 PC に API・再ダウンロード・DOI の解決の確かめを頼む。
