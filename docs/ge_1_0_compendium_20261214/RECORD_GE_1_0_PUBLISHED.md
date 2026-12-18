# 記録：GeoEnclosure 1.0（総覧と GeoEnclosure software 1.0）を Zenodo で公開した（2026-12-18 JST）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。

- DOI：`10.5281/zenodo.25378300`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25378299`、プレビューの表示による）
- 表題：GeoEnclosure 1.0 Compendium: Decide What to Measure, Enclose the Values, Read the Signs — A Research Note, Five Worked Examples, Five Series of Experiments, Two Research Papers and a Software Package
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。一覧の表示は December 18, 2026 (1.0)（公開は 2026-12-18 19:5x JST）。ライセンス CC BY 4.0・MIT。言語 English・Japanese。Publisher Zenodo。
- Keywords 16 語（投稿票 `ZENODO_SUBMISSION_SHEET_GE_1_0_20261218.md`。「sealed answer check」の重複と欠落をプレビューで直してもらった）。
- Related works：Compiles 21 行（研究ノート・実例 5・実験 13 本が Working paper、研究 1-1・1-2 が Preprint）、Is documented by（この研究の記録の docs/ge_1_0_compendium_20261214、Other）、Is supplemented by（GeoEnclosure の tree/software-1.0、Software）。

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo のプレビューと一致） |
|---|---|---|---|
| `GeoEnclosure_1.0_Compendium_EN.md` | 68,447 B | `391f7b5bc11ce2968c3aca28ec29adceb4b9ce5eb317e5eff7eb7f9690823bfc` | `74200b348f1b199abf0de59c50d258c1` |
| `GeoEnclosure_1.0_Compendium_JA.md` | 73,944 B | `a29e086592ee5536267b37d76d64c81fed2a5fe58ebfdd514166b86aacd9c4e4` | `2cde9e3280d3f5fab1caa4fc5c459f80` |
| `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip` | 275,411 B | `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596` | `3d9a3d1b03233e9355ce6a89ccf5b3df` |

総覧 2 本はこのフォルダの `GeoEnclosure_1.0_Compendium_EN.md`・`_JA.md` と同じ（下書きの CHAT_DRAFT とも同じ中身）。予約した DOI は総覧にも ZIP にも書いていない。

## chat が確かめたこと・確かめていないこと

- 確かめた：プレビューの写真（19:44〜19:50 JST）で、表題、日付、版、種別、著者、説明文（SHA-256 の段落と Use of AI まで）、3 ファイルの名前と MD5、関連資料 23 行、キーワード 16 語、言語、ライセンス 2 つ、DOI。公開後の一覧の写真（19:52 JST）で、一番上に December 18, 2026 (1.0)、Working paper、Open、表題。
- 確かめていない（研究 PC に依頼する）：API の値、3 ファイルの取り直し、DOI の解決。

## 書き戻し

- GeoEnclosure main（37c4ad3）：README に DOI の札と GeoEnclosure 1.0 の段落・引用、CITATION.cff に doi と date-released、SECURITY.md に DOI。タグ `software-1.0` は de07ccd のまま。
