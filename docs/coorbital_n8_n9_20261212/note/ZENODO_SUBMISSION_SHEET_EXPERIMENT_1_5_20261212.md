# Zenodo 投稿票：GeoEnclosure 実験数学 1-5（総評）

2026-12-12 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない（書き入れていないことを確かめた）。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 1-5: A Review of the Coorbital Satellite Problem with GeoEnclosure — Two Versions Differing Only in the Setup, a Check Bundle by a Different Maker, and an Audit, for N = 4, 6, 7, 8, 9 |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; global enclosure; interval arithmetic; Krawczyk method; validated numerics; all-solutions search; computer-assisted proof; reproducibility; experimental mathematics; AI-assisted research; design supervision; verification process; central configurations; coorbital satellites; 1+N body problem; reflection symmetry |

### Description（英語）

```
The review that closes the first series of GeoEnclosure Experiments (coorbital satellites; Experiments 1-1 to 1-4). GeoEnclosure is not a new theory or algorithm but a tool that combines existing theory: decide what to measure, enclose the values with interval arithmetic, and read the signs, recording every decision in a ledger. Its core is the setup, a customization of existing theory to the problem; in mathematical terms, the choice of the function to read and its domain. What GeoEnclosure emphasises is making the checking process part of the design and fixing the whole before computing, which in architecture is called design supervision: the design is drawn first, and someone other than the builder checks that the computation followed it. Existing interval solvers such as kv and IBEX use the same parts and can serve the enclosing stage.

Over N = 4, 6, 7, 8, 9 (central configurations of equal-mass 1+N coorbital satellites in the limit of vanishing satellite mass), the four reports repeated one pattern: two versions with the same grid, interval arithmetic, decision rules and rules for the caps, differing only in the setup (naive versus restricted to configurations on a mirror axis); a check bundle by a different maker without the reflection-symmetry assumption; an audit re-reading the ledgers; and a record of every stop and failure. The setup changed the cost greatly: decisions differed by about 9.5 times (N = 4) and 74 times (N = 6), the naive version stopped at its cap of 524,288 from N = 7 on, and the GeoEnclosure version closed within 13,000 decisions up to N = 9. The ratios mix the lowering of the dimension with a change in the fraction satisfying ordering conditions and were not separated. At N = 9, where the reflection-symmetry theorem runs out, the GeoEnclosure version diagnosed only reflection-symmetric solutions, and the unrestricted check covered all solutions.

Each stage of checking found a different kind of error: the two-track check found a maker's error (1-1), a pre-publication review by an independent AI conversation found a gap in the audit (1-2), the audit found a mismatch between preregistration and code (1-3), and comparing result files with OS records found an abnormal end logged as exit code 0 (1-4). The audit of parts cut away by contraction totals 6,121,619 slabs with 0 unconfirmed. The note gives a setup procedure and a design checklist for other problems, a list of failures and lessons, open questions (including the case N = 9 of Problem 14 of Albouy, Cabral & Santos), and corrections to Experiments 1-1 and 1-2, which remain at Version 1.0. No class count is claimed; evidence grade DIAGNOSTIC_ONLY. No new computation was run, and no comparison with existing solvers was made.

Contents: the review (Japanese original and English translation), the figure (decisions against N) with its script, and the drafts, rulings, reviews and records behind the review.

Use of AI: primary bundles by ChatGPT (OpenAI) under the author's direction; check bundles by Muse (Meta) without seeing the primary bundles; research-PC runs by a separate ChatGPT conversation; audits and drafts by Claude (Anthropic); pre-publication reviews by ChatGPT and Gemini (Google) as independent AI conversations. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、17 行）

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| Continues | 10.5281/zenodo.25114965（実験数学 1-4） | Publication / Working paper |
| References | 10.5281/zenodo.25113435（実験数学 1-3） | Publication / Working paper |
| References | 10.5281/zenodo.25110440（実験数学 1-2） | Publication / Working paper |
| References | 10.5281/zenodo.25084628（実験数学 1-1） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| References | 10.5281/zenodo.25047991（実例 4） | Publication / Working paper |
| References | 10.5281/zenodo.25049180（実例 5） | Publication / Working paper |
| References | 10.1098/rspa.2009.0115（Albouy & Fu 2009） | **Publication / Journal article** |
| References | 10.1007/s10569-012-9431-1（Albouy, Cabral & Santos 2012、問題 14） | **Publication / Journal article** |
| References | 10.1007/BF00693325（Casasayas, Llibre & Nunes 1994） | **Publication / Journal article** |
| References | 10.1007/s12346-012-0089-6（Xu 2013） | **Publication / Journal article** |
| References（URL） | https://verifiedby.me/kv/ | Software |
| References（URL） | https://github.com/ibex-team/ibex-lib | Software |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

- **Journal article の 4 行は、1-1・1-2・1-4 で Working paper に化けた所。** プレビューで 4 行とも Journal article になっていることを必ず確かめる。

## 上げるファイル（5 個）

- 短報 2 本（日本語・英語）、図の PNG 2 枚（本文の図を Zenodo の画面でも見られるように）、再現一式の zip。
- zip は 536,084 バイト、28 項目（25 ファイルと 3 フォルダ）。内訳：短報 2、図とスクリプト 5、裁定・査読・記録 14、README・ライセンス 3、一番上の SHA256SUMS.txt 1。新しい計算はないので、束と台帳は入れていない（1-1〜1-4 の再現一式にある）。
- ファイルごとのハッシュは `PACKAGE_1-5_v1.0_SHA256SUMS.txt`（24 行）。

```
88f2fe0074b8bb3007ae52dd474e5cb5907a2069ed1c7b32a5ce70f781c04f98  GeoEnclosure_Experiment_1-5_package_v1.0.zip
e0f279bb5548e897890ecf4f88ffec59b369f5010f08631d2a987d9fda107fe5  GeoEnclosure_Experiment_1-5_JA.md
57dafe5d571bebfb4ee9ea808f5b9087244759e1da4b078a792383c1d634b199  GeoEnclosure_Experiment_1-5_EN.md
bef28f73f84f34b6420eb6c51de0043ba6f52abc17c95e5b71b9539ab996050d  figure_1_5_ja.png
a053f23f956811ed4a315c22a18863d4bc915e797963ed82f15e48dd8a449391  figure_1_5_en.png
```

MD5：

```
4f45f2499576685ed620962dbfd06492  GeoEnclosure_Experiment_1-5_package_v1.0.zip
a3ec9e8535111a0eff8e03a0581d82e0  GeoEnclosure_Experiment_1-5_JA.md
09a0545f6ba29b1982c514d4181e7253  GeoEnclosure_Experiment_1-5_EN.md
e51d2d26585f42342cb4e6cef4a28235  figure_1_5_ja.png
41a9909e259d0eca981881100bc058e2  figure_1_5_en.png
```

## 公開の前の確認

- zip を空のフォルダに展開し、SHA256SUMS.txt の全行が一致することを確かめた。中の短報 2 本は、この場所の確定版と同じ。
- 予約 DOI（10.5281/zenodo.25119593）は短報にも zip にも入っていない（予約の記録は zip に入れていない）。
- 短報の日付は 2026-12-12。公開が翌日以降になるなら、日付を直して作り直す。
EOF
cd /home/claude/experimental-mathematics-ai-collaboration && git add docs/coorbital_n8_n9_20261212/note && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Experiment 1-5: English translation, package list, Zenodo sheet

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Rw8txkyfay5JRQsaMoYM5u" && git push -q origin main && git log origin/main --format='%h' -1