# Zenodo 投稿票：GeoEnclosure 実験数学 1-4（共軌道衛星 N = 9）

2026-12-12 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 1-4: How Far Does the Tool Reach for Nine Satellites When the Support of Reflection Symmetry Runs Out? — The GeoEnclosure Version Restricted to Reflection-Symmetric Solutions and the Unrestricted Check Both Reach the Single Class of the Regular Nonagon, While the Naive Count and Memory Hit Walls |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ） | GeoEnclosure; global enclosure; interval arithmetic; Krawczyk method; validated numerics; all-solutions search; candidate-free search; computer-assisted proof; reproducibility; experimental mathematics; central configurations; coorbital satellites; 1+N body problem; reflection symmetry; open problem |

### Description（英語）

```
An experiment with GeoEnclosure, a tool built from existing theory: decide what to measure (here, only configurations on a mirror axis), enclose the whole domain with interval arithmetic, and read the signs, recording every decision in a ledger. The aim is not to prove a count but to measure how far GeoEnclosure can verify. The test bed is the count of central configurations of N = 9 equal coorbital satellites (limit of vanishing satellite mass), counted up to rotation, reflection and relabelling. This is the case N = 9 of the first part of Problem 14 of Albouy, Cabral & Santos ("If N >= 9, should the infinitesimal bodies form a regular polygon?"), solved for N > e^73 by Casasayas, Llibre & Nunes and supported numerically by Cors, Llibre & Ollé; within the literature we checked, no proof for N = 9 was found.

N = 9 is where the theorem supporting the setup runs out: the reflection-symmetry theorem used in Experiments 1-1 to 1-3 (Huangfu & Meng, arXiv:2610.31036, preprint) covers N = 5 to 8. So the GeoEnclosure version restricts the search to reflection-symmetric solutions (chart O, 4 variables). With Z the set of all solutions and Z_sym the reflection-symmetric ones, it diagnoses Z_sym, without needing the assumption that every solution is symmetric. No bundle is given candidate roots or the expected number of classes.

The GeoEnclosure version closed the reflection-symmetric range in 6,207 decisions (27 s CPU) and certified only the regular nonagon. The naive version (8 dimensions) stopped at the cap of 524,288 decisions (6,450 s CPU) without certifying any class. A check bundle by a different maker, assuming no reflection symmetry, covered the whole domain with its angle implementation (6,978,421 decisions, 0 undecided) and reached only the regular nonagon, so it diagnoses Z; its gap implementation ran out of memory (about 26 GiB resident on a 29 GiB machine) and is recorded as a stopping point, not re-run. The ratio of about 84 compares decision counts on different ranges and is not a lower bound on a speed ratio for the same problem; no comparison with existing interval all-solutions tools was made. An independent audit re-read the ledgers, re-excluded every excluded leaf, checked every slab cut away by contraction (980,758 slabs, 0 unconfirmed) and re-certified the certified box. Whether the regular nonagon is the only central configuration for N = 9 is posed as an open problem. Evidence grade DIAGNOSTIC_ONLY.

Failures and deviations are included: the out-of-memory interruption, class identification not run, an environment installed before approval, a preregistered depth cap (320) differing from the code (256), and the record that the N = 9 check bundle was fixed before its maker saw the N = 8 count (Experiment 1-3).

Contents: the short report (Japanese original and English translation), the primary bundle and its research-PC results, the check bundle with all runs and audit outputs (its two ledgers of about 690 MB are kept on the research PC and listed by SHA-256, size and line count), and the rulings, audit records, reviews and the audit's checking scripts.

Use of AI: the primary bundle was made by ChatGPT (OpenAI, version 6.3) under the author's direction; the check bundle by Muse (Meta) without seeing the primary bundle; research-PC runs by a separate ChatGPT conversation; audits and the draft of the note by Claude (Anthropic); pre-publication reviews by ChatGPT and Gemini (Google), with a re-review by Gemini. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個）

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| Continues | 10.5281/zenodo.25113435（実験数学 1-3） | Publication / Working paper |
| References | 10.5281/zenodo.25110440（実験数学 1-2） | Publication / Working paper |
| References | 10.5281/zenodo.25084628（実験数学 1-1） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| References | 10.5281/zenodo.25047991（実例 4） | Publication / Working paper |
| References | 10.5281/zenodo.25049180（実例 5） | Publication / Working paper |
| References | 10.1007/s10569-012-9431-1（Albouy, Cabral & Santos 2012、問題 14） | **Publication / Journal article** |
| References | 10.1007/BF00693325（Casasayas, Llibre & Nunes 1994） | **Publication / Journal article** |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

- 12 行。**Journal article の 2 行は、1-1・1-2 で Working paper に化けた所。** プレビューで、この 2 行が Journal article になっていることを必ず確かめる。

## 上げるファイル

- zip は 5,128,034 バイト、220 項目（197 ファイルと 23 フォルダ）。内訳：短報 2、正の束 52、その結果 40、検算の束 50、裁定・監査・査読・監査の検査コード 49、README・ライセンス 3、一番上の SHA256SUMS.txt 1。
- 大きさのために除いたもの：検算の束の台帳 2 本（約 690 MB。うち隙間の実装の 1 本はメモリ切れで中断した途中の台帳）。SHA-256・バイト数・行数は README と `check-bundle/runs/LEDGERS.json`。
- ファイルごとのハッシュは `PACKAGE_1-4_v1.0_SHA256SUMS.txt`（196 行）。

```
03a24b112081debecba953ff44ebd023ea0233aa86eab33d6808a3f20cdf3ec8  GeoEnclosure_Experiment_1-4_package_v1.0.zip
6091c8c1a6dd5e7859e27cf07cfcf353e4f249f967acf4e506741729a3eb569f  GeoEnclosure_Experiment_1-4_EN.md
9bc1b7868657ff995fc1f0c4f9dabe5b6f1cecb7aa74fd5464da43cb5ee55827  GeoEnclosure_Experiment_1-4_JA.md
```

MD5：

```
5eb0a9914de9787348bf5e1093ccb852  GeoEnclosure_Experiment_1-4_package_v1.0.zip
c0a90a54c75343bb95bb9b64107c5560  GeoEnclosure_Experiment_1-4_EN.md
6371b078b3170add06bd609cb1e2228a  GeoEnclosure_Experiment_1-4_JA.md
```

## 公開の前の確認

- 研究 PC の中の場所と機器の名前が 5 ファイルにある。これまでと同じくそのまま入れる。
- メールアドレス、鍵・パスワード・トークンの類は見つからなかった。
- zip を空のフォルダに展開し、SHA256SUMS.txt の全行が一致することを確かめた。中の短報 2 本は、この場所の確定版と同じ。
- 短報の日付は 2026-12-12。公開が翌日以降になるなら、日付を直して作り直す。
- 著者の通読が済むまで、DOI の予約と上げは待つ。
