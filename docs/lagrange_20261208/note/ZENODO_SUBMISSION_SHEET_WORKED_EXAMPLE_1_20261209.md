# Zenodo 投稿票：GeoEnclosure 実例 1（ラグランジュ点）

2026-12-09 · chat が用意。**投稿するのは Judge。** 下の「投稿前に済ませること」が先。

## 投稿前に済ませること

| # | 項目 | 状態 |
|---|---|---|
| 1 | Judge が結果を採用する（正の束 `5ea35bb`） | **済**（2026-12-09、A1 相当。裁定 `JUDGE_RULING_LAGRANGE_ADOPTION_20261209.md`） |
| 2 | Judge が短報を通読して確認する（日本語が正本） | **済**（2026-12-09 09:34、修正なし） |
| 3 | chat 以外の目で短報を一度読む | **済**：前稿を Astra が査読（反映 `cf803c4`）、改訂部分を Muse が監査（誤りなし、`MUSE_REVIEW_OF_REVISION_20261209.md`）。改訂していない部分を通して読んだのは Astra だけ |
| 4 | `examples/README.md` の番号を直す（実例 1 ＝ ラグランジュ点、三軸は論文 II として別掲） | **済**（GeoEnclosure main `3d822a5`、`0c26d45`） |
| 5 | 短報の頭書き「chat の草稿（Judge 未確認）」を外し、日付を公開日にする | **済**（Version 1.0、2026-12-09） |
| 6 | 公開後、DOI を README に書き戻す（短報は変えない） | **済**（2026-12-09 公開、doi:10.5281/zenodo.25006930。記録 `RECORD_WORKED_EXAMPLE_1_PUBLISHED.md`） |

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper（GeoEnclosure 本体と同じ） |
| Title | GeoEnclosure Worked Example 1: 10 Slabs Undecided after 470 Seconds, All 13 Slabs Covered in 0.08 Seconds — The Lagrange Points as a Test Case |
| Creators | Furuta, Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開日 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | 文書 CC BY 4.0、コード MIT |
| Keywords | GeoEnclosure; interval arithmetic; computer-assisted proof; restricted three-body problem; Lagrange points; Krawczyk method; reproducibility; experimental mathematics; rigorous numerics |

### Description（英語。そのまま貼れる）

```
Two versions of the same verified computation were each run once, with the interval arithmetic, the rule for the direction of bisection and the limit on sign tests per slab held equal. The naive version, which encloses the gradient of the effective potential directly, reached the test budget on 10 of 13 slabs (undecided) after 11,168,459 sign tests and 470.4 CPU seconds. The GeoEnclosure version, which factors out the symmetry and the degenerate factor before entering the boxes, covered all 13 slabs in 5,370 tests and 0.08 CPU seconds. The limit was on sign tests per slab, not on time.

The test case is the Lagrange points of the planar circular restricted three-body problem, for all mass ratios in [1e-4, 1/2]. That there are exactly five stationary points is classical and provable on paper; this note does not claim it. It records how much the choice of the measured quantity matters.

The record includes what did not work: an independent check bundle by a different maker stopped at its budget after covering 1.4e-7 of the volume. Section 7 states what the example shows and what it does not.

Contents: the short report (Japanese original and English translation), the preregistered verification method and reproduction code, the result of the single run, the independent check bundle and its result, and the audit records. Evidence grade: DIAGNOSTIC_ONLY.

Use of AI: the verification method and code were made by Claude Code (Anthropic) under the author's direction; the check bundle by ChatGPT (OpenAI); audits and the draft of the note by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 |
|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） |
| References | 10.5281/zenodo.24581453（論文 II） |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure |

## 上げるファイル

| ファイル | 中身 |
|---|---|
| `GeoEnclosure_Worked_Example_1_EN.md` | 短報（英訳）。最初に表示させる |
| `GeoEnclosure_Worked_Example_1_JA.md` | 短報（日本語、正本） |
| `GeoEnclosure_Worked_Example_1_package_v1.0.zip` | 再現一式（約 12 MB、269 ファイル）。短報・正の束・その結果・検算の束・その結果・監査記録・SHA256SUMS |

zip に入れていないもの（大きさのため。README に明記）：

- 正の束の元出力の分割アーカイブ（約 130 MB）。GitHub の枝 `5ea35bb` にある。
- 検算の束の符号台帳二本（約 1.80 GB と 1.56 GB）。研究 PC に保管し、SHA-256 だけ登録。

確定版の SHA-256：

```
fcdcc9613fb745a21119959c7707ee859bc0a2e562842eeac498ff2c2e461d81  GeoEnclosure_Worked_Example_1_package_v1.0.zip
86716b00962f96c9f2e166660c6cec12581e1ed47f555db219292eb4a20063ea  GeoEnclosure_Worked_Example_1_EN.md
ef6f29657bc51f0566e998692bdb4b364f7e5eed8d77456f1b139a061e697643  GeoEnclosure_Worked_Example_1_JA.md
```

## 判断が要る点

1. **登録の形は決定済み。** 別の登録（新しい DOI）にする（Judge 2026-12-09）。
2. **監査記録を公開物に入れるか。** zip の `audit/` に Judge の裁定書と chat の監査記録が入っている。外したければ外せる。
3. **PDF を付けるか。** 本体は Markdown で公開している。同じ形にそろえた。

## 追記（2026-12-09 夜）

- 予約された DOI：`10.5281/zenodo.25006930`。確定版を変えずに登録する（裁定 `1e0ce71`）。
- zip は同じ手順で組み直した。中身は同じ commit（`803a235`、`5ea35bb`、`3f173e8`、`1ed7e54`、記録は `26646d4`）から取り、269 項目（239 ファイルと 30 フォルダ）、12,251,235 バイト。zip の SHA-256 は上の値に替わった（朝の `f9e570e0…faa96` は作成時刻の違いによる別のバイト列）。ファイルごとのハッシュの一覧は `PACKAGE_v1.0_REBUILD_SHA256SUMS.txt`。
- chat は朝の zip と一字ずつ比べてはいない。同じであることの根拠は、同じ手順・同じ commit・同じ項目数と、短報二つのハッシュの一致である。
- Keywords に `rigorous numerics` を足した（Judge、九語）。
