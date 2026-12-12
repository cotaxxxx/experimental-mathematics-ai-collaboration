# 記録：GeoEnclosure 実験数学 1-3（共軌道衛星 N = 8）を Zenodo で公開した（2026-12-12）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25113435`（全版共通の DOI は `10.5281/zenodo.25113434`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 1-3: How Many Equilibria of Eight Satellites Are Found Without Being Given Candidates? — Three Interval-Arithmetic Searches Reach 3 Classes Without Candidates, and the Naive Count Could Not Certify the Regular Octagon
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 12, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 Japanese、English。Publisher Zenodo。
- Keywords 15 語：GeoEnclosure、global enclosure、interval arithmetic、Krawczyk method、validated numerics、all-solutions search、candidate-free search、computer-assisted proof、reproducibility、experimental mathematics、central configurations、coorbital satellites、1+N body problem、reflection symmetry、open problem。
- Related works（9 行、投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_1_3_20261212.md` のとおり）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Continues：実験数学 1-2 10.5281/zenodo.25110440（Working paper）
  - References：実験数学 1-1 10.5281/zenodo.25084628、実例 1〜5（25006930、25021789、25046672、25047991、25049180）（いずれも Working paper）
  - Is supplemented by：https://github.com/cotaxxxx/GeoEnclosure（Software、URL）
  - Journal article の行は置かなかった。

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_1-3_EN.md` | 30,546 B | `fedc03f1d899d64e453827b66a348a1637824a91431720acbf3c6eca4a134f74` | `ebb6ce9b07a6c0e4b65822b3a18882b7` |
| `GeoEnclosure_Experiment_1-3_JA.md` | 30,261 B | `383a269374e0914fb1766bf3df0e1ffb402b58634fe5d0809eb40732fde7e7b7` | `cfecb36b9366a30233f34e277fda46d1` |
| `GeoEnclosure_Experiment_1-3_package_v1.0.zip` | 5,060,662 B | `4990dadec37b0932cdb937b019c7b69270cf2a1c2cfc35624ebffd6363aa3cfd` | `7430d5bfa9ba161f65c2cce176a03f3e` |

zip の中身の一覧は `PACKAGE_1-3_v1.0_SHA256SUMS.txt`（194 行）。検算の束の台帳 2 本（約 394 MB）は研究 PC に置き、SHA-256・バイト数・行数で登録した。

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - プレビューの写真：三つのファイルの MD5、表題、著者と ORCID の印、説明文、日付、版、種別、キーワード、ライセンス、言語、DOI。
  - 関連資料を直した後のプレビューの写真：9 行がそれぞれ別の行になり、種別が Working paper と Software だけであること。
  - 公開後の一覧の写真（15:42 JST）：December 12, 2026 (1.0)、Working paper、Open、表題。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと。DOI の解決。

## 経過

- 投稿票の初版は実例 1〜5 の DOI を一つの欄にまとめて書いていたため、Judge が入れた 1 行が無効になった。投稿票を DOI 1 個につき 1 行に直し（7e9eac2）、Judge が入れ直した。次からは、投稿票は最初から 1 行 1 識別子で作る。
- 1-1・1-2 で起きた Journal article の種別の取り違えは、今回は Journal article の行がないため起きていない。
- 予約した DOI は短報と zip の中に書き入れていない（予約の記録 3011e6f）。公開でも同じ DOI 25113435 を使った。
- 書き戻し：GeoEnclosure main の `examples/README.md`（`fad224768ea569c742aa8f0105bb1eee63f3c8fe`、実験数学の表に 1-3 の行を加えた）。origin/main に入ったことを確かめた。
