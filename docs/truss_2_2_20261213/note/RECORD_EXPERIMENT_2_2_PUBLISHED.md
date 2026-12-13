# 記録：GeoEnclosure 実験数学 2-2（山形トラス、射影の一つの媒介変数）を Zenodo で公開した（2026-12-13）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25152915`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25152914`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 2-2: The Shallow Two-Bar Truss — Changing What Is Measured, the Run over All Cells Finished in About Three Minutes; the Two Methods Agree Wherever Both Give a Count
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 13, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_2_2_20261213.md`）。
- Related works（7 行）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Continues：実験数学 2-1 10.5281/zenodo.25141560（Working paper）
  - References：実例 1 10.5281/zenodo.25006930（Working paper）、Pigoski & Duffy 10.1115/1.2826717（Journal article）
  - Is supplemented by：GeoEnclosure 枝 astra/ge-package-v0-1-20261213 の package（Software）、dig/ge-package-v0-1-acceptance-20261213 の package/evidence/acceptance_full（Dataset）
  - Is documented by：experimental-mathematics-ai-collaboration の docs/truss_2_2_20261213（Other）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_2-2_EN.md` | 22,555 B | `5902a08379ef7b82b4b7a2670a99fc69f1e480f1a2702b02cd90c6dca1c478ec` | `59e778f7a8c0e88d6b2da1c58250736d` |
| `GeoEnclosure_Experiment_2-2_package_v1.0.zip` | 1,515,807 B | `10d65ab9065fdd40c7ffe317a47e4050ab169e4167fec2b77305739135e0e4da` | `9256745e190289e28f5425a9fd36ea80` |
| `GeoEnclosure_Experiment_2-2_figure_1.zip` | 96,889 B | `e142292de97d1a6cc48899de68e34e0058fe2c3c270f245212001c532dcac534` | `e24f7ad8ade8f747d0bcad94ef0a0456` |

パッケージ zip の中身の一覧は `PACKAGE_2-2_v1.0_SHA256SUMS.txt`（79 行）。束に入れた本文の図の参照は `../figure/figure_2_2_en.png`。

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - 公開前のプレビューの写真（最終は 21:03 JST ごろ）：表題、著者「Furuta, Katsushi」と ORCID の印、引用「Furuta, K. (2026).」、説明文（Dig の公開前査読の 3 点を反映した版）、日付、版、種別、キーワード 16 語、関連資料 7 行（Journal article の 1 行を含む）、ライセンス、言語、全版共通の DOI。
  - 同じプレビューのファイル欄：3 個の名前と MD5 がすべて一致し、合計 1.6 MB で余分なファイルがないこと。
  - 公開後の一覧の写真（21:04 JST）：公開済みの印、December 13, 2026 (1.0)、Working paper、Open、表題、著者。一覧の上から 2-2、2-1、1-5 の順。
- 確かめていない（研究 PC に依頼する）：API の値、3 ファイルの取り直し、DOI の解決。

## 経過

- 公開前査読：Muse、Astra（自己査読）、Gemini 2 回、Dig。Dig の 3 点（chart–branch の組み合わせ、時間の文の因果を外す、28.2 s を「2-1 の C++ の再戦」と明記）を反映して束を作り直した（1e7a2f5）。
- 最初のプレビューで 2 点を直した：
  1. 本文のファイル名が `GeoEnclosure_Experiment_2-2_EN(4).md` になっていた（ブラウザが付けた番号。MD5 は一致）。外して正しい名前で上げ直した。
  2. 著者の名が小文字で、引用に余分な点が出ていた（「Furuta, . katsushi .」、2-1 と同じ）。Given names を Katsushi に直した。
- 予約した DOI は短報と zip の中に書き入れていない。
- 書き戻し：GeoEnclosure main の `examples/README.md` の第 2 系列の欄に 2-2 の行を加える（この記録の後の commit）。
