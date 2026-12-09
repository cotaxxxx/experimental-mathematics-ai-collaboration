# Zenodo 投稿票：GeoEnclosure 実例 2（ロッシュ限界）

2026-12-10 · chat が用意。**投稿するのは Judge。** 公開日は 2026-12-10（Judge）。

## 投稿前に済ませること

| # | 項目 | 状態 |
|---|---|---|
| 1 | Judge が結果を採用する | **済**（正の束 `90b3ecb`、検算の束 `3f22be1`） |
| 2 | Judge が短報を通読する（日本語が正本） | **済**（2026-12-09 22:11。その後の追加は Judge の言葉による二か所と §6 の訂正） |
| 3 | chat 以外の目で短報を読む | **済**（Muse：査読「修正後に公開」、修正稿の確認「この文面で公開してよい」） |
| 4 | 英訳 | **済**（数字と式は日本語と機械的に照合済み）。Judge は登録の前に一度見る |
| 5 | 頭書きを Version 1.0 にし、日付を公開日にする | **済**（Version 1.0、2026-12-10、`9277a77`） |
| 6 | 再現一式の zip と SHA-256 | **済**（下） |
| 7 | 公開後、DOI を GeoEnclosure の `examples/README.md` に書き戻す | **済**（2026-12-10 公開、doi:10.5281/zenodo.25021789。記録 `RECORD_WORKED_EXAMPLE_2_PUBLISHED.md`） |

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Worked Example 2: Lost the First Round, Won the Rematch — The Roche Limit with Interval Arithmetic |
| Creators | Furuta, Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-10 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | 文書 CC BY 4.0、コード MIT |
| Keywords | GeoEnclosure; interval arithmetic; computer-assisted proof; Roche limit; Roche ellipsoids; Krawczyk method; reproducibility; experimental mathematics; rigorous numerics |

表題と説明文は、検索で拾われたときに中身が分かるように書いた（Judge の方針）。表題に Roche limit と interval arithmetic を入れ、説明文の最初に答えの数字と文献との食い違いを平文で置いた。

### Description（英語。そのまま貼れる）

```
For the classical Roche problem (mass ratio zero, rigid spherical planet, circular orbit, synchronous rotation, homogeneous incompressible ellipsoidal satellite), the maximum of mu = Omega^2/(pi G rho) along the sequence of equilibrium figures is unique and lies in [0.09009299710, 0.09009299714]. It is attained at axis ratios a2/a1 in [0.51134280425, 0.51134280429] and a3/a1 in [0.48257359817, 0.48257359821], and the Roche-limit distance coefficient (4/(3 mu_max))^(1/3) for equal densities lies in [2.45517564465, 2.45517564488]. Of the two values printed by Chandrasekhar, 0.090093 (1969 book) agrees with the interval and 0.090068 (1963 paper) does not. The values are classical; no new theorem is claimed.

What this note records is a comparison of three versions of the same verified computation, with the interval arithmetic, the bisection rule and the limit on sign tests held equal, each run once. The naive version covered the domain in 41,112 sign tests. The GeoEnclosure version as preregistered lost: it reached the budget of 1,048,576 tests with 431,529 boxes undecided. It could enclose the maximum but could not discard the rest. After one change, made after preregistration (the subtraction of two integrals moved from the box to its corner points), the amended version covered the domain in 969 tests, about 1/42 of the naive version. Because the lost version was kept and run under the same conditions, the cause of the loss could be pinned to that one change.

An independent check bundle by a different maker is included. Its reader as preregistered was unconfirmed (2 of 76 leaves); an amended reader, with limits registered before the code, confirmed all 76. Both results are recorded. A third claim (the sequence is a single curve and mu is unimodal) could not be made and is not claimed.

Contents: the short report (Japanese original and English translation), the preregistered verification method and reproduction code for the three versions, the results including the lost version and a first launch that stopped, the check bundle with both readers and their results, and the rulings and audit records. Evidence grade: DIAGNOSTIC_ONLY.

Use of AI: the primary bundle was made by Claude Code (Anthropic) under the author's direction; the check bundle by ChatGPT (OpenAI); the derivation was reviewed by Muse (Meta); audits and the draft of the note by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

## 上げるファイル

| ファイル | 中身 |
|---|---|
| `GeoEnclosure_Worked_Example_2_EN.md` | 短報（英訳）。最初に表示させる |
| `GeoEnclosure_Worked_Example_2_JA.md` | 短報（日本語、正本） |
| `GeoEnclosure_Worked_Example_2_package_v1.0.zip` | 再現一式。短報、正の束、その結果（負けた版の台帳と、止まった一回目の起動の記録を含む）、検算の束、その結果（二つの reader）、裁定と監査の記録 |

zip は 1,450,732 バイト、200 項目（180 ファイルと 20 フォルダ）。内訳は、短報 2、正の束 22、その結果 42、検算の束 36、その結果 40、裁定と監査 34、README・ライセンス・一覧 4。除外したものはない。ファイルごとのハッシュは `PACKAGE_v1.0_SHA256SUMS.txt`。

確定版の SHA-256：

```
7bfc0464a03b95f9574a15f740b022f44ee95c98aa42f05033dfbabeb3b6e86b  GeoEnclosure_Worked_Example_2_package_v1.0.zip
fae9bbac0ceb7b103f57bcbdea19dc420255912399b2910f64b0ce722d801cbc  GeoEnclosure_Worked_Example_2_EN.md
253b6935cac1d68a8adc0a4e02442ddc580a2c8b42c768dfff50694c568aba13  GeoEnclosure_Worked_Example_2_JA.md
```

MD5（Zenodo の画面と照らす用）：

```
80623136fd2f61cf9d75ff1ee22b7a07  GeoEnclosure_Worked_Example_2_package_v1.0.zip
6804922963fd1da3f9e63258cdccebc3  GeoEnclosure_Worked_Example_2_EN.md
9a5ef38b717be239ab0cf969b611d47f  GeoEnclosure_Worked_Example_2_JA.md
```

## 公開の前の確認（裁定 `3c7c969` による）

chat が一式の全ファイルを機械的に調べた（2026-12-09）。

- 研究 PC の中の場所：`/home/daybreak/…` が運用の記録とログに 137 か所ある。利用者名は公開の名義 DAYBREAK と同じ。実例 1 の公開済みの一式にも同じ種類の記録がある。
- メールアドレス：GitHub の noreply のアドレス（`…+cotaxxxx@users.noreply.github.com`）が 2 か所。
- 見つからなかったもの：IP アドレス、機器の名前、鍵・パスワード・トークンの類。

## 決まったこと（Judge、2026-12-09 夜）

1. 公開日は 2026-12-10。
2. 運用の記録は、研究 PC の中の場所を含めてそのまま入れる。
3. 裁定と監査の記録のうち四件は、頭書きに「Claude Code に読ませない」とある。二つの束の採否が済むまでの独立性の決まりで、公開によって解ける。

## 残っていること

- Judge が英訳を一度見る。
- 登録が 12-10 でなくなる場合は、短報の日付を直して zip とハッシュを作り直す。
