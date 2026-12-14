# 記録：GeoEnclosure 実験数学 3-1（冷やした撹拌槽の定常状態）を Zenodo で公開した（2026-12-14）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25185387`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25185386`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 3-1: Steady States of a Cooled Stirred-Tank Reactor — Two Independent Bundles Draw the Same Map, Including a Band with Five States
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 14, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_3_1_20261214.md`）。
- Related works（7 行）：
  - Is documented by：experimental-mathematics-ai-collaboration の docs/cstr_3_1_20261213（Other）
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Is supplemented by：GeoEnclosure 枝 astra/cstr-3-1-20261213 の examples/cstr-3-1 と package（Software 2 行）
  - References：実験数学 2-2 10.5281/zenodo.25152915（Working paper）、Uppal, Ray & Poore 10.1016/0009-2509(74)80089-8（Journal article）、Pikios 1977 hdl 10657/12589（Thesis、Handle）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_3-1_EN.md` | 13,917 B | `0d8380cec500e0b58acfb0077bb35052a29920cae50ae9aacc0b1c2fbc910239` | `6662a14bc67f0acee254508a4dd68abe` |
| `GeoEnclosure_Experiment_3-1_package_v1.0.zip` | 1,777,345 B | `6d6b23f92abbdeba04d1d2419f14c5039078346f97b7218ef026e639b7aa7ec4` | `fd6be2beb92d49ae161b468e7079a98c` |
| `GeoEnclosure_Experiment_3-1_figure_1.zip` | 97,715 B | `8ef995ba029ee4b2ea2c6fbf296a9701518c644e0968f9290ab0cd9ccc4d8eb1` | `d9f00da1d63bd084ff15eb41f1a86100` |

パッケージ zip の中身の一覧は `PACKAGE_3-1_v1.0_SHA256SUMS.txt`（107 ファイル）。正の束の本番の出力は Dig の zip（`2d141b7a…97da`）から入れた。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの写真（19:31〜19:33 JST）で、表題、著者と ORCID の印、引用「Furuta, K. (2026).」、説明文、日付、版、種別、キーワード 16 語、ライセンス、言語、全版共通の DOI、3 ファイルの名前と MD5（合計 1.9 MB）、関連資料 7 行。公開後の一覧の写真（19:34 JST）で、公開済みの印、December 14, 2026 (1.0)、Working paper、Open、表題、著者。一覧の上から 3-1、2-2 の順。
- 確かめていない（研究 PC に依頼する）：API の値、3 ファイルの取り直し、DOI の解決。

## 経過

- 査読 3 回（数字・式・図の整合はどれも同じ評価）。三人目の指摘で、副題、境の上の数、区画全体で数が一定である理由（§3）、浮動小数点の診断であることの明記、尖点の位置を直し、文献 [3] の書誌（Pikios 1977）を確定した（76e2728）。
- プレビューで 2 点を直した：Pikios の行の Scheme が DOI のままで不正と出た（Handle に直した）。examples/cstr-3-1 の行の関係が Is supplement to だった（Is supplemented by に直した）。
- 予約した DOI は短報と zip の中に書き入れていない。
- 書き戻し：GeoEnclosure main の `examples/README.md` に第 3 系列と 3-1 の行を加える（この記録の後の commit）。
