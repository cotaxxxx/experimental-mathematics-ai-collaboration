# 記録：GeoEnclosure 実験数学 4-3（段のある量子井戸の束縛状態の数）を Zenodo で公開した（2026-12-16 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25281607`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25281606`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 4-3: The Number of Bound States of a Stepped Quantum Well over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Closed Form on Every Cell and Matches a Count Formula for the Main Model Found after the Runs
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。一覧の表示は December 16, 2026 (1.0)（公開は 2026-12-16 19:00 JST ごろ）。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_4_3_20261216.md`）。
- Related works（8 行）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - References：実験数学 4-2 10.5281/zenodo.25231482、4-1 10.5281/zenodo.25210756（Working paper）、Barsan arXiv:1906.05697、Hernández-Cabrera・Aceituno arXiv:1408.1831（Preprint）
  - Is supplemented by：GeoEnclosure 枝 astra/stepped-well-4-3-20261215 の examples/stepped-well-4-3 と package（Software 2 行）
  - Is documented by：experimental-mathematics-ai-collaboration の docs/conformation_4_20261214（Other）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_4-3_EN.md` | 21,788 B | `b1c627ee73968c8b21d54484348f572f7cfe4887a919fe7832462000ebcc7286` | `cd06c9ea57ab3ec1642cddeeb7c43303` |
| `GeoEnclosure_Experiment_4-3_package_v1.0.zip` | 4,866,525 B | `8e654e1a083815ed4b091f78a26d5f1ff6155e54f7925780d1dd6ede3655173f` | `46ecd554b3c80860029f2e0c58a0afcd` |
| `GeoEnclosure_Experiment_4-3_figure_1.zip` | 114,683 B | `9dee9d7b7ae604fa1524252894c63c88da0eb5687be9cb3903cc53179f626444` | `7f60c35465cb83f455f47fc644ea4cbd` |

パッケージ zip の中身の一覧は `PACKAGE_4-3_v1.0_SHA256SUMS.txt`（374 ファイル）。正の束の本番の出力は Dig の zip（`33b3bbb2…60ae`）、検算の束 版 2 の出力は zip（`db20b303…2cdaf`）をそのまま入れた。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの写真（18:57 JST ごろ）で、表題、著者、説明文（Use of AI まで）、版、日付、種別、言語、キーワード 16 語（ö と min–max のダッシュ）、ライセンス 2 つ、3 ファイルの名前と MD5、DOI。関連資料は 1 行目の関係が Is supplemented by になっていたので Is documented by に直してもらい、直した後の写真（18:59 JST）で 8 行を確認。公開後の一覧の写真（19:00 JST）で、公開済みの印、December 16, 2026 (1.0)、Working paper、Open、表題、著者。一覧の上から 4-3、4-2、4-1 の順。
- 研究 PC で確かめた（2026-12-17 22:21 JST 開始、`../../kicked_rotor_5_2_20261216/chat_checks/zenodo_check_20261217.py` と出力 `…_output.txt`）：API の公開日 2026-12-16、版 1.0、Working paper、CC BY 4.0、キーワード 16、関連資料 8。3 ファイルの大きさと MD5 が一致し、取り直した SHA-256 も一致。zip の中は 374 ファイル（一覧 373 行と一覧自身）で食い違い 0。DOI と全版共通の DOI はどちらも解決（200）。

## 経過

- 査読 3 本（Muse、Claude Code、Codex）。Codex の査読で本題の数の式 N = ⌈(Lw + φ)/π⌉ が導かれ、事後の照合（封なし、正の束の位相の導出を書き直したもので独立性は低い）で数えた区画はすべて正しく、未決はすべて二つの角の数が違う。題に式との一致を入れた（Judge の裁定）。記録は `REVIEW_LOG_4_3_20261215.md`。
- 予約した DOI は短報と zip の中に書き入れていない。
- 書き戻し：GeoEnclosure main の `examples/README.md` に 4-3 の行を加える。GE 1.0 のまとめ（総覧）§3.11 の DOI をこの値で埋める。
