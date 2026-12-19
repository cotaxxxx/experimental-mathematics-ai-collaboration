# 記録：実験数学 6-3 を Zenodo で公開した（2026-12-20 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。公開は 06:03 JST に Judge の画面の写真で確認（一覧の表示「December 20, 2026 (1.0)」、Working paper、Open、ORCID の印）。

- DOI：`10.5281/zenodo.25429411`（全版共通の DOI は `10.5281/zenodo.25429410`、プレビューの表示による）
- 表題：GeoEnclosure Experimental Mathematics 6-3: Counting Horizons, Light Rings and Circular Orbits of Regular Black Holes (Charged Hayward and Bardeen) Cell by Cell with the Same Six Numbers as 6-1 — Two Independent Bundles Agree in Every Cell Both Counted, and Neither Counted a Value Different from the Sealed Answers for the Check Model and the Two Lines
- 公開日：2026-12-20（Zenodo の既定は UTC の 12-19 だった。Judge の判断で頭書きにそろえた）
- 種別：Working paper、Open。ライセンス CC BY 4.0・MIT。言語 English。Keywords 16 語、Related works 9 行。投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_6_3_20261220.md`。

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（プレビューと一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_6-3_EN.md` | 38,587 B | `959cf73b4a5cdba260fb554840d673410fc78c4fbd3b0e9174cc1f01808f614a` | `672c4389df20cf8fa4f2714e096c3559` |
| `GeoEnclosure_Experiment_6-3_package_v1.0.zip` | 4,556,489 B | `00023035481433e2df99797b12e763e17499daef8e5f34b2cfb8b832cfb2af14` | `6c5255e4852c8e308c51f18415730a14` |
| `GeoEnclosure_Experiment_6-3_figures.zip` | 350,459 B | `2f91c9ceb76158e35d4436c49b6622aa328d895ce7c9ffd7d4d30273acbdc186` | `4433a4c121090bf8d23253118ec31bed` |

## chat が確かめたこと・確かめていないこと

- **確かめた：** プレビューの写真で、3 ファイルの名前と MD5、表題、関連資料 9 行、キーワード 16 語、ライセンス 2 つ、種別、言語、DOI。公開後の一覧で公開日 December 20, 2026 と版 1.0。
- **確かめていない（研究 PC に頼む）：** API の値、3 ファイルの取り直し、一式の zip の中の照合、DOI の解決。`zenodo_check_6_3_20261220.py`（6-1・6-2 の v2 と同じ確かめ、IPv4 だけ）で確かめる。

## 研究 PC での確かめ（Dig、2026-12-20 07:21 JST 報告）

`zenodo_check_6_3_20261220.py` を研究 PC で流した結果（Dig の報告の転記）：

| 確認項目 | 結果 |
|---|---|
| 公開ファイル（取り直して SHA-256・大きさを照合） | 3/3 一致 |
| 一式の zip の中のファイル | 77 |
| zip の中の SHA256SUMS | 76 行、不一致 0 |
| 版の DOI `10.5281/zenodo.25429411` | HTTP 200 |
| 全版共通の DOI `10.5281/zenodo.25429410` | HTTP 200 |

**判定：ALL OK。** 6-3 の公開の確かめはこれで閉じる。
