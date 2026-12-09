# 記録：GeoEnclosure 実例 2（ロッシュ限界）を Zenodo で公開した（2026-12-10）

記録：Claude（通常監査）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25021789`（全版共通の DOI は `10.5281/zenodo.25021788`、下書きのプレビューの表示による）
- 表題：GeoEnclosure Worked Example 2: Lost the First Round, Won the Rematch — The Roche Limit with Interval Arithmetic
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043。画面に ORCID の印あり）
- 種別：Publication / Working paper、Open。Published December 10, 2026、Version 1.0。
- ライセンス：CC BY 4.0（文書）、MIT（コード）。言語：Japanese、English。
- Keywords（九語）：GeoEnclosure; interval arithmetic; computer-assisted proof; Roche limit; Roche ellipsoids; Krawczyk method; reproducibility; experimental mathematics; rigorous numerics
- Related works：Is supplement to 10.5281/zenodo.24421364、References 10.5281/zenodo.25006930、Is supplemented by https://github.com/cotaxxxx/GeoEnclosure

## 公開したファイル

| ファイル | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|
| `GeoEnclosure_Worked_Example_2_EN.md` | `fae9bbac0ceb7b103f57bcbdea19dc420255912399b2910f64b0ce722d801cbc` | `6804922963fd1da3f9e63258cdccebc3` |
| `GeoEnclosure_Worked_Example_2_JA.md` | `253b6935cac1d68a8adc0a4e02442ddc580a2c8b42c768dfff50694c568aba13` | `9a5ef38b717be239ab0cf969b611d47f` |
| `GeoEnclosure_Worked_Example_2_package_v1.0.zip` | `7bfc0464a03b95f9574a15f740b022f44ee95c98aa42f05033dfbabeb3b6e86b` | `80623136fd2f61cf9d75ff1ee22b7a07` |

zip の中のファイルごとのハッシュは `PACKAGE_v1.0_SHA256SUMS.txt`。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの画面で、三つのファイルの MD5、表題、著者と ORCID の印、日付、版、種別、説明文の五段落、ライセンス、言語、キーワード、関連 DOI、最初に表示されるファイル（英訳、頭書きは 2026-12-10 · Version 1.0）。公開後の一覧の画面で、公開済みの印と表題。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと（開けない）。全版共通の DOI の解決。Judge が英訳を読んだかどうか（chat は公開の前に読むよう二度頼んだ）。

## 経過

- 下書きの Publication date は、協定世界時の既定値で 2026-12-09 と出ていた。Judge が 2026-12-10 に直した。
- 予約した DOI は短報と zip の中に書き入れていない（実例 1 と同じ扱い）。
- 再現一式には、負けた最初の GeoEnclosure 版の台帳、止まった一回目の起動の記録、事前登録どおりの reader の未確認の結果、裁定と監査の記録（監査の訂正を含む）を入れた（裁定 `3c7c969`）。
- 書き戻し：GeoEnclosure main の `examples/README.md`（`4470ed915ebe34bf7da38a05a58d2e7b92195ec1`）。

## 残り

- Dig：STATE の更新（下の依頼文）。
- 失敗の記録の索引（裁定 `3c7c969` の 2）。実例 2 の公開が済んだので、着手できる。

## Dig への依頼文（STATE の更新。Judge の許可のもとで）

GeoEnclosure 実例 2（ロッシュ限界）を 2026-12-10 に Zenodo で公開した。doi:10.5281/zenodo.25021789、Version 1.0、Working paper。正の束の採用（主張 1・2）と検算の束の採用（二つの reader を併記）は Judge 2026-12-09、証拠の等級は DIAGNOSTIC_ONLY。記録は experimental-mathematics-ai-collaboration の `docs/roche_20261209/note/RECORD_WORKED_EXAMPLE_2_PUBLISHED.md`。GeoEnclosure の `examples/README.md` は更新済み（`4470ed915ebe34bf7da38a05a58d2e7b92195ec1`）。STATE に、公開済みの成果としてこの一行を加えてください。ほかの項目は変えないでください。
