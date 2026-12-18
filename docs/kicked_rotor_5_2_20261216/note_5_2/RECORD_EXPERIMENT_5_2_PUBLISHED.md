# 記録：GeoEnclosure 実験数学 5-2（第 2 高調波を加えた蹴られた回転子の固定点と周期 2 の軌道）を Zenodo で公開した（2026-12-17 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25306626`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25306625`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 5-2: Fixed Points and Period-2 Orbits of a Kicked Rotor with a Second Harmonic over the Parameter Square [0, 2]² — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Cell-by-Cell Answer for c = 0
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。一覧の表示は December 17, 2026 (1.0)（公開は 2026-12-17 20:2x JST）。ライセンス CC BY 4.0・MIT。言語 English。Publisher Zenodo。
- Keywords 16 語：GeoEnclosure から AI-assisted research まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_5_2_20261217.md`）。
- Related works（10 行）：Is supplement to（研究ノート 24421364）、References 6 行（5-1 25285312、4-3 25281607 は Working paper。Casati ら 10.1007/BFb0021757 は Book chapter〔Zenodo に Book section がないため〕。Fishman ら 10.1103/PhysRevLett.49.509、Mugnaine ら 10.1103/PhysRevE.110.024206、10.1103/6v36-6h3s は Journal article）、Is supplemented by（GeoEnclosure 枝 astra/kicked-rotor-5-2-20261216 の examples/kicked-rotor-5-2 と package、Software 2 行）、Is documented by（docs/kicked_rotor_5_2_20261216、Other）。

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_5-2_EN.md` | 26,338 B | `0fd76fb2d7e44f47f827347f319e25488886b219b3647314414f5dc6681959a7` | `0a5a677989bbaedd007bc483bdef95b4` |
| `GeoEnclosure_Experiment_5-2_package_v1.0.zip` | 20,047,514 B | `d35aa2e03ee257ea97d21bb84d98699659d042f543abf2f7971c6ef6a1542eaf` | `a39c317c36f7636befbaebda8e2277ae` |
| `GeoEnclosure_Experiment_5-2_figure_1.zip` | 137,605 B | `bea9dcfc932341f03423a5cc7f68c54fd647348be92b81dca3c3af30022c70e7` | `6655b62e0f5ff8bb6c72340ed4251011` |

パッケージ zip の中身の一覧は `PACKAGE_5-2_v1.0_SHA256SUMS.txt`（137 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 138 ファイル）。一式は 2 回作ってバイトが一致し、比較と答え合わせを一式の中身から再現した。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの写真（20:05 JST ごろ）で、表題、著者、説明文（Use of AI まで）、版、種別、言語、キーワード 16 語、ライセンス 2 つ、3 ファイルの MD5、DOI、関連資料 10 行。短報のファイル名が `…_EN(2).md` になっていたことと、日付が 2026-12-16 だったことを直してもらい、直した後の写真（20:27 JST）で確認。公開後の一覧の写真（20:30 JST）で、一番上に December 17, 2026 (1.0)、Working paper、Open、表題。
- 研究 PC で確かめた（2026-12-17 22:21 JST 開始、`../chat_checks/zenodo_check_20261217.py` と出力 `zenodo_check_20261217_output.txt`）：API の公開日 2026-12-17、版 1.0、Working paper、CC BY 4.0、キーワード 16、関連資料 10。3 ファイルの大きさと MD5 が一致し、取り直した SHA-256 も一致。zip の中は 138 ファイル（一覧 137 行と一覧自身）で食い違い 0。全版共通の DOI 25306625 は解決（200、記録 25306626 へ）。
- 解決（2026-12-18 19:16 JST）：保存し直しの約 5 分後、研究 PC で doi.org が 302、DataCite の API が登録を返した（id 10.5281/zenodo.25306626）。以下はそれまでの経過。
- 経過：版の DOI 10.5281/zenodo.25306626 が doi.org で 404（公開から約 2 時間後の確認）。2026-12-18 02:41 JST にもう一度確かめても doi.org は 404、DataCite の API も「存在しない」（404）。版の DOI が DataCite にまだ登録されていない。 2026-12-18 19:03 JST（公開から約 23 時間）にも doi.org・DataCite の API とも 404。 同日 19:1x JST、Judge が Manage record → Edit → 何も変えずに Publish（New version は使っていない）。ページの Technical metadata が「Created December 17, 2026／Modified December 18, 2026」に変わったことを写真（19:11）で確認。版は 1.0 のまま。

## 経過

- 査読 6 本（Codex 2 回、Claude Code、Muse〔短報だけ〕、Astra〔正の束の作り手の会話〕、Gemini）。Gemini の査読で反転双曲型の固定点が正方形全体で高々 1 つ（f_i ≤ 1）と示され、監査が導き直して §2 の補題にした。記録は `REVIEW_LOG_5_2_20261216.md`。
- 予約した DOI は短報と zip の中に書き入れていない。
- 監査が本番の前に封をした答えを開けて試しの区画と照らしたことは、短報の §8 の 4 に逸脱として書いた（4-1〜5-1 の分は総覧 §6）。
- 書き戻し：GE 1.0 のまとめ（総覧）§3.13 に DOI を記入。GeoEnclosure main の `examples/README.md` に 5-2 の行を加える。
