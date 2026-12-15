# 記録：GeoEnclosure 実験数学 4-2（色のついた雑音を混ぜた二つの量子ビットのもつれの地図）を Zenodo で公開した（2026-12-15 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25231482`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25231481`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 4-2: An Entanglement Map of Two Qubits with Coloured Noise — Two Independent Bundles Agree on All 8,192 Cells, Undecided Ones Included, and Match the Boundary Formulas of Both Models
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。一覧の表示は December 15, 2026 (1.0)（公開は 2026-12-15 19:3x JST）。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_4_2_20261215.md`）。
- Related works（10 行）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - References：実験数学 4-1 10.5281/zenodo.25210756、3-1 10.5281/zenodo.25185387（Working paper）、Werner 10.1103/PhysRevA.40.4277（Journal article）、Augusiak ら arXiv:quant-ph/0604109（Preprint）、Tran ら 10.1088/1751-8113/47/42/424025（Journal article）、Trinh arXiv:2608.17609（Preprint）
  - Is supplemented by：GeoEnclosure 枝 astra/entanglement-4-2-20261215 の examples/entanglement-4-2 と package（Software 2 行）
  - Is documented by：experimental-mathematics-ai-collaboration の docs/conformation_4_20261214（Other）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_4-2_EN.md` | 23,437 B | `0d394e53c88df5fcd3a55be2c8d73641f588462ff3845f5d6f5f7dd24d839942` | `b5c63eb82d86bb52e705aa239f0f0f58` |
| `GeoEnclosure_Experiment_4-2_package_v1.0.zip` | 2,584,188 B | `754d69c177b39d2851d18845ae278815f46732680af964a5c506c9e31ca5f4de` | `38dadcfb795d8403131817dd83b1d1bc` |
| `GeoEnclosure_Experiment_4-2_figure_1.zip` | 86,619 B | `095df16ea13f785261a0d549ffaf3f1274ba2b18ca9a0072fc42b40f4a49b668` | `3cd893952c6f9f234109ed25a6a5ae40` |

パッケージ zip の中身の一覧は `PACKAGE_4-2_v1.0_SHA256SUMS.txt`（391 ファイル）。正の束の本番の出力は Dig の zip（`6584aacc…f5e3`）をそのまま入れた。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの写真（19:30 JST ごろ）で、表題、著者と ORCID の印、説明文（Use of AI まで）、版、日付、種別、言語、キーワード 16 語、ライセンス 2 つ、3 ファイルの名前と MD5、関連資料 10 行（arXiv 2 行の Scheme と Preprint、Journal article 2 行）。公開後の一覧の写真（19:33 JST）で、公開済みの印、December 15, 2026 (1.0)、Working paper、Open、表題、著者と ORCID の印。一覧の上から 4-2、4-1、3-1 の順。
- 確かめていない（研究 PC に依頼する）：API の値、3 ファイルの取り直し、DOI の解決。

## 経過

- 査読 3 本（Muse、Claude Code、Codex）。Claude Code の指摘で §4 の本番の順序と §3 の commit の順を直した。Codex の査読で本題の境の閉じた式が導かれ、事後の照合（封なし）で未決の位置まで全区画で一致。題を Codex 案に変えた（Judge の裁定）。記録は `REVIEW_LOG_4_2_20261215.md`。
- 予約した DOI は短報と zip の中に書き入れていない。
- 書き戻し：GeoEnclosure main の `examples/README.md` に 4-2 の行を加える（この記録の後の commit）。4-3 の短報の「関連」の 4-2 の DOI をこの値で埋める。
