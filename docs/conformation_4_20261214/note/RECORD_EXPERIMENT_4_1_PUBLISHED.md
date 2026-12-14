# 記録：GeoEnclosure 実験数学 4-1（二つのねじれ角を持つ鎖の立体配座の地図）を Zenodo で公開した（2026-12-15 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25210756`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25210755`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 4-1: A Conformation Map of a Chain with Two Torsion Angles — Coupling Creates Bands with Five and Seven Minima, and the Two Bundles Agree on Every Cell That Both Count
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。一覧の表示は December 14, 2026 (1.0)（公開は 2026-12-15 05:4x JST。Zenodo の日付は UTC の 12/14 と見られる）。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_4_1_20261215.md`）。
- Related works（9 行）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - References：実験数学 3-1 10.5281/zenodo.25185387、2-2 10.5281/zenodo.25152915（Working paper）、Gruzman・Karton・Martin arXiv:0907.3110（Preprint）、Zheng ら 10.1039/C0CP02644A（Journal article）、Membrillo-Solis ら arXiv:1907.07770（Preprint）
  - Is supplemented by：GeoEnclosure 枝 astra/conformation-4-1-20261215 の examples/conformation-4-1 と package（Software 2 行）
  - Is documented by：experimental-mathematics-ai-collaboration の docs/conformation_4_20261214（Other）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_4-1_EN.md` | 19,773 B | `ec462d6870fcbd343feb9e0e93416743273fe5a740e4a41b7b9321cff9ddc0b5` | `f405e8d6c7548f029f8525ea9b2e32ec` |
| `GeoEnclosure_Experiment_4-1_package_v1.0.zip` | 1,591,397 B | `4218080dcaca961d9042fd62d18847e4888be11397163832780a877ab9506d99` | `852e41ced52b221396947da0b5d6bea5` |
| `GeoEnclosure_Experiment_4-1_figure_1.zip` | 75,511 B | `a30070df75e76f70a9cc85b6fc63bc52cb6b970b635bc82c90d52632681ad74f` | `530616760bd7bbc98a2f28733c8821bb` |

パッケージ zip の中身の一覧は `PACKAGE_4-1_v1.0_SHA256SUMS.txt`（111 ファイル）。正の束の本番の出力は Dig の zip（`3336b2eb…8c09`）から入れた。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの写真で、表題、著者と ORCID の印（初めは抜けていて直した）、説明文、版、種別、キーワード 16 語、ライセンス 2 つ、3 ファイルの名前と MD5、関連資料 9 行。公開後の一覧の写真（05:44 JST）で、公開済みの印、December 14, 2026 (1.0)、Working paper、Open、表題、著者と ORCID の印。一覧の上から 4-1、3-1、2-2 の順。
- 確かめていない（研究 PC に依頼する）：API の値、3 ファイルの取り直し、DOI の解決。

## 経過

- 査読 4 本（Gemini、二人目、図、Muse）。図の説明の「点線のセルがちょうど正の束だけのセル」を「62 のうち 52」に直した。文献の著者名の誤りを直した（467681d）。Judge が日本語の参考訳を通読して承認（2026-12-15 04:57 JST）。
- プレビューで 3 点を直した：ORCID の抜け、キーワード「torsion angles」の重複（一度両方消えたので 1 つ戻した）、MIT ライセンスの抜け。
- 予約した DOI は短報と zip の中に書き入れていない。
- 次の版で Muse に頼むこと：`_intersect` の代わりの処理（g_interval・h_interval の中だけ。二つの正しい包みの共通部分なので結果は正しいが、空になったら例外にする）。
- 書き戻し：GeoEnclosure main の `examples/README.md` に第 4 系列と 4-1 の行を加える（この記録の後の commit）。
