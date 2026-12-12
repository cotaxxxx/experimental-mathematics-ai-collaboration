# 記録：GeoEnclosure 実験数学 1-4（共軌道衛星 N = 9）を Zenodo で公開した（2026-12-12）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25114965`（全版共通の DOI は `10.5281/zenodo.25114964`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 1-4: How Far Does the Tool Reach for Nine Satellites When the Support of Reflection Symmetry Runs Out? — The GeoEnclosure Version Restricted to Reflection-Symmetric Solutions and the Unrestricted Check Both Reach the Single Class of the Regular Nonagon, While the Naive Count and Memory Hit Walls
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 12, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 Japanese、English。Publisher Zenodo。
- Keywords 15 語：1-3 と同じ（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_1_4_20261212.md`）。
- Related works（12 行）：
  - Continues：実験数学 1-3 10.5281/zenodo.25113435（Working paper）
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Is supplemented by：https://github.com/cotaxxxx/GeoEnclosure（Software、URL）
  - References：1-2 25110440、1-1 25084628、実例 1〜5（25006930、25021789、25046672、25047991、25049180）（いずれも Working paper）、Albouy, Cabral & Santos 10.1007/s10569-012-9431-1（Journal article）、Casasayas, Llibre & Nunes 10.1007/BF00693325（Journal article）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_1-4_EN.md` | 23,883 B | `6091c8c1a6dd5e7859e27cf07cfcf353e4f249f967acf4e506741729a3eb569f` | `c0a90a54c75343bb95bb9b64107c5560` |
| `GeoEnclosure_Experiment_1-4_JA.md` | 22,956 B | `9bc1b7868657ff995fc1f0c4f9dabe5b6f1cecb7aa74fd5464da43cb5ee55827` | `6371b078b3170add06bd609cb1e2228a` |
| `GeoEnclosure_Experiment_1-4_package_v1.0.zip` | 5,128,034 B | `03a24b112081debecba953ff44ebd023ea0233aa86eab33d6808a3f20cdf3ec8` | `5eb0a9914de9787348bf5e1093ccb852` |

zip の中身の一覧は `PACKAGE_1-4_v1.0_SHA256SUMS.txt`（196 行）。検算の束の台帳 2 本（約 690 MB、うち 1 本はメモリ切れで中断した途中の台帳）は研究 PC に置き、SHA-256・バイト数・行数で登録した。

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - 公開前のプレビューの写真（16:19〜16:21 JST）：三つのファイルの MD5、表題、著者と ORCID の印、説明文、日付、版、種別、関連資料、キーワード 15 語、ライセンス、言語、DOI と全版共通の DOI、Citation。
  - 直した後のプレビューの写真（16:23 JST）：Casasayas, Llibre & Nunes の行が Journal article になったこと。
  - 公開後の一覧の写真（16:24 JST）：公開済みの印、December 12, 2026 (1.0)、Working paper、Open、表題、著者。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと。DOI の解決。

## 経過

- プレビューで、Casasayas, Llibre & Nunes (1994) の参照の種別が Working paper になっていた（1-1・1-2 と同じ取り違え。投稿票では Journal article と太字で指定していた）。Judge が Journal article に直してから公開した。Albouy, Cabral & Santos の行は最初から Journal article だった。
- 予約した DOI は短報と zip の中に書き入れていない（予約の記録 ffe9a38）。著者の通読は ad4ef1d。
- 書き戻し：GeoEnclosure main の `examples/README.md`（`c33605325656e2fc5f89dc5c336ed9dd5ed17e5e`、実験数学の表に 1-4 の行を加えた）。origin/main に入ったことを確かめた。
- これで第 1 系列の計算の本（1-1〜1-4）はすべて公開した。残りは総評 1-5。
