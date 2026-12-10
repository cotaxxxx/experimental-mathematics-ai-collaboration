# Zenodo 投稿票：GeoEnclosure 実例 3（重力レンズの像の数）

2026-12-10 · Claude（監査）が用意。**投稿するのは Judge。** 公開日は **2026-12-10**（Judge。今夜の投稿に合わせて 12-11 から直した、5608a55）。

## 投稿前に済ませること

| # | 項目 | 状態 |
|---|---|---|
| 1 | 結果の採用 | **済**（裁定 1f03153：正の束と検算の束の両方） |
| 2 | Judge の通読（日本語が正本） | **済**（12-10 06:57、直しの指示なし） |
| 3 | 監査以外の目で短報を読む | **済**（Muse：「修正後に公開」。反映は e2e28bb） |
| 4 | 英訳 | **済**（数字は日本語と機械的に照合） |
| 5 | 頭書きを Version 1.0、日付を公開日に | **済**（2026-12-10、5608a55） |
| 6 | 再現一式の zip と SHA-256 | **済**（下） |
| 7 | 公開後、DOI を GeoEnclosure の `examples/README.md` に書き戻す | 公開のあと |

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Worked Example 3: The Side That Removed the Centre from the Equation Won — Counting the Images of a Gravitational Lens with Interval Arithmetic |
| Creators | Furuta, Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | **2026-12-10** |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | 文書 CC BY 4.0、コード MIT |
| Keywords | GeoEnclosure; interval arithmetic; computer-assisted proof; gravitational lensing; image multiplicity; singular isothermal sphere; external shear; astroid caustic; Krawczyk method; reproducibility; experimental mathematics; rigorous numerics |

### Description（英語。そのまま貼れる）

```
For the singular isothermal sphere lens with external shear gamma (0 < gamma < 1), the number of images of a source is 4 inside both the astroid caustic and the unit circle, 2 outside the astroid and inside the circle, 3 inside the astroid and outside the circle, and 1 outside both; the three-image region exists only for gamma > 1/3. This classical table is proved on paper here by two independent derivations (eliminating the image radius to get one angular equation; and counting roots of a radial equation on three intervals), both reviewed by hand. No new theorem is claimed.

What this note records is a comparison of two ways of recounting the table by verified computation on boxes, with the interval arithmetic, the bisection rule and the limit on tests held equal, each run once. The GeoEnclosure version, which measures the angular equation with r eliminated (so the singularity at the lens centre disappears from the formulas), covered case M (gamma in [1/4, 1/2], |y1| <= 3/2, |y2| <= 5/2, outside bands of width 1/8) in 563,852 tests and 1.44 s, and case T (around gamma = 1/3 on the axis) in 1,874,392 tests. The naive version, which encloses the lens equation as written, reached its budget of 67,108,864 tests in both cases with 21.1% (M) and 73.0% (T) of the volume outside the bands undecided, so the ratio is at least 119 (M) and 35 (T). It got stuck where an image approaches the centre. Every leaf read carried the image count of the table, and no three-image leaf reached gamma <= 1/3.

An independent check bundle by a different maker (paper proof plus exact root counts at 64 points) is included. Its entrance check first returned STOP because the implementation had added a lower bound on CPU time that was not in the plan; only that verdict was amended, without re-measuring, and both verdicts are recorded.

Contents: the short report (Japanese original and English translation), the derivations, plans and reproduction code, the results including the naive version's undecided ledgers, the check bundle with both entrance verdicts, operator logs including a failed setup step, and the rulings, audit records and reviews. Evidence grade: DIAGNOSTIC_ONLY.

Use of AI: the primary bundle was made by Claude Code (Anthropic) under the author's direction; the check bundle by ChatGPT (OpenAI); the derivations and the note were reviewed by Muse (Meta); audits and the draft of the note by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

## 上げるファイル

| ファイル | 中身 |
|---|---|
| `GeoEnclosure_Worked_Example_3_EN.md` | 短報（英訳）。最初に表示させる |
| `GeoEnclosure_Worked_Example_3_JA.md` | 短報（日本語、正本） |
| `GeoEnclosure_Worked_Example_3_package_v1.0.zip` | 再現一式。短報、正の束、その結果（素朴版の未決の台帳を含む）、検算の束（入口の旧判定と改訂判定）、その結果、裁定・監査・査読の記録 |

zip は 6,438,574 バイト、187 項目（166 ファイルと 21 フォルダ）。内訳は、短報 2、正の束 17、その結果 37、検算の束 38、その結果 37、裁定・監査・査読 31、README・ライセンス・一覧 4。除外したものはない。ファイルごとのハッシュは `PACKAGE_v1.0_SHA256SUMS.txt`。

確定版の SHA-256：

```
ba7295ebf094340a0a848d74d74b32f17f78dadacb1768aea70f0d7910682a2e  GeoEnclosure_Worked_Example_3_package_v1.0.zip
4a2a32f7562f3e4b6322c236cef7d25c765cc378b8063166faaea427a63114ca  GeoEnclosure_Worked_Example_3_EN.md
865029bbb2270a0a17995ca4b6c1f4443cdd4e0672f47e306f880b838581530f  GeoEnclosure_Worked_Example_3_JA.md
```

MD5（Zenodo の画面と照らす用）：

```
f46d2e51e6a142730b018e70e63df26d  GeoEnclosure_Worked_Example_3_package_v1.0.zip
9a2a5dd7e573c296b9039aa67a55cdc8  GeoEnclosure_Worked_Example_3_EN.md
22dd5a391ad92ebebd9771407a6c03ae  GeoEnclosure_Worked_Example_3_JA.md
```

## 公開の前の確認

監査が一式の全ファイルを機械的に調べた（2026-12-10）。

- 研究 PC の中の場所：`/home/daybreak/…` が運用のログに 44 か所。
- 機器の名前：`daybreak-works` が二つの `SYSTEM.log` に 1 か所ずつ。Judge の判断で、そのまま入れる（同じログは公開の GitHub の結果の枝にある）。
- 見つからなかったもの：IP アドレス、メールアドレス、鍵・パスワード・トークンの類。
- README に、記録の中の内輪の呼び名（Judge、Claude Code、Astra、Dig、chat、Muse）と実際の担当の対応表を置いた。chat は Claude（Anthropic）で、ChatGPT ではないと明記した。
