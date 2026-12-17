# 記録：GeoEnclosure 実験数学 5-1（凸なビリヤード台の往復軌道）を Zenodo で公開した（2026-12-16 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25285312`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25285311`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 5-1: Bouncing-Ball Orbits of a Convex Billiard over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and Neither Overclaims against the Sealed Closed Form
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。一覧の表示は December 16, 2026 (1.0)（公開は 2026-12-16 21:1x JST）。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_5_1_20261216.md`）。
- Related works（13 行）：Is documented by（docs/billiard_5_1_20261215、Other）、Is supplement to（研究ノート 24421364）、Is supplemented by（GeoEnclosure 枝 astra/billiard-5-1-20261216 の examples/billiard-5-1 と package、Software 2 行）、References 9 行（4-3 25281607、4-2 25231482、4-1 25210756 は Working paper。Gutzwiller 10.1063/1.1665596、Heller 10.1103/PhysRevLett.53.1515、Kogelnik・Li 10.1364/AO.5.001550 は Journal article。arXiv:nlin/0410019、arXiv:2410.02509、arXiv:2602.15272 は Preprint）。

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_5-1_EN.md` | 27,564 B | `e1a82de665ecc23a4fb54a4d8046ab40fc16f6be456c22ced63555e660b426ef` | `2c136f8bc6acc682f8d5e8a2b28c1cff` |
| `GeoEnclosure_Experiment_5-1_package_v1.0.zip` | 227,732,478 B | `e814de680de5ec58586c2728376093fc2b824067bc11e2d93d8b2dcc07c47159` | `6b103fea44799aeb512f7230e35eb861` |
| `GeoEnclosure_Experiment_5-1_figure_1.zip` | 121,248 B | `0bba0a83cd5777a70fd41f586d8e8cbf7844cd40256ab18dfa1d51acfe6733de` | `587da8ce17252fe52832ff5c7810f8fe` |

パッケージ zip の中身の一覧は `PACKAGE_5-1_v1.0_SHA256SUMS.txt`（133 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 134 ファイル）。正の束の本番の出力は Dig の zip（`004f46f7…ef1b`）、検算の束 版 2 の本番の表は zip（`4b7bfd57…107d`）をそのまま入れた。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの写真（20:48 JST ごろ）で、表題、著者、説明文（Use of AI まで）、版、日付、種別、言語、キーワード 16 語、ライセンス 2 つ、3 ファイルの名前と MD5、DOI、関連資料 13 行。Gutzwiller の行の種類が Working paper になっていたので Journal article に直してもらい、直した後の写真（20:53 JST）で確認。公開後の一覧の写真（21:17 JST）で、公開済みの印、December 16, 2026 (1.0)、Working paper、Open、表題、著者と ORCID の印。
- 研究 PC で確かめた（2026-12-17 22:21 JST 開始、`../../kicked_rotor_5_2_20261216/chat_checks/zenodo_check_20261217.py` と出力 `…_output.txt`）：API の公開日 2026-12-16、版 1.0、Working paper、CC BY 4.0、キーワード 16、関連資料 13。3 ファイルの大きさと MD5 が一致し、取り直した SHA-256 も一致。zip の中は 134 ファイル（一覧 133 行と一覧自身）で食い違い 0。DOI と全版共通の DOI はどちらも解決（200）。

## 経過

- 査読 4 本（Astra〔正の束の作り手の会話〕、Claude Code、Muse、Codex）。Codex の査読で本題の縦の軌道が平面全体で g < −1/200 と示され、監査が導き直して確かめた。記録は `REVIEW_LOG_5_1_20261216.md`。
- 予約した DOI は短報と zip の中に書き入れていない。
- 一式は一度、証明書の台帳を外して軽くする案を作ったが、Judge の「いや大丈夫」で取り消し、元の一式（上の表）を上げた。
- 書き戻し：GE 1.0 のまとめ（総覧）に系列 5 と 3.12、§4.0・§4.1・§4.5 の行、役割を足した。GeoEnclosure main の `examples/README.md` に 5-1 の行を加える。
