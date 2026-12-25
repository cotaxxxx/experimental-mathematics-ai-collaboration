# 記録：GeoEnclosure software 1.1 の公開

2026-12-25 ｜ 記録：Claude（監査） ｜ 公開したのは Judge（古田勝士）

- DOI：10.5281/zenodo.25619928（全版共通の DOI は 10.5281/zenodo.25619927）
- 種別 Software、Version 1.1、公開日 2026-12-25。Judge の画面で 14:02 JST に公開済みの印を確認
- 登録の形：ソフトだけの新規登録。12-19 の裁定「1.0 の New version」を、2026-12-25 昼の Judge の裁定で置き換えた。1.0（10.5281/zenodo.25378300）は変えず、関連資料の Continues でつないだ
- 投稿票：`ZENODO_SUBMISSION_SHEET_GE_1_1_SOFTWARE_20261225.md`

## 公開ページとの照合（監査、公開の後）

題名、版、日付、種別、言語（English、Japanese）、ライセンス 2 つ、Keywords 13 語、Related works 3 行、ファイル 5 個（合計 736.8 kB）の名前・大きさ・MD5 が、投稿票と一致。

| ファイル | MD5 |
|---|---|
| geoenclosure-1.1.0.zip | 6b666ad6afdd0ff773e9f9e62f641f3e |
| GeoEnclosure_software_1.1_documents.zip | bd074657478265445839755cb14e9546 |
| GeoEnclosure_software_1.1_Guide_EN.md | 6f1e9e7beb20eb7b2a162b76e16be81d |
| GeoEnclosure_software_1.1_AI_Prompts_EN.md | 9f84ae40ea3bba449782d47261ae6116 |
| GeoEnclosure_software_1.1_Specification_EN.md | 586f35c11430e5f88af2af708b1e5b55 |

**研究 PC での照合（Dig、2026-12-25）：** 14:05:36〜14:05:46 JST に 5 個を Zenodo から落とし、SHA-256 が 5 個とも一致。DOI は登録 25619928 に行き着き、HTTP 200。根拠は Dig の報告の文による（報告の表の SHA-256 の欄は空で、値そのものは監査は見ていない）。

## 公開の前に見つけて直したこと

- 下書きに三軸の `PROP_A_PILOT_V3_result.zip` が混ざっていた。消した
- そのとき文書の zip も消えていた。上げ直した
- 種別が Working paper、言語が English だけ、Related works が空だった。直した

## DOI の書き戻し

`GeoEnclosure` の main、commit `78b81bbea389067726b523c474f14855b85e2fdc`：README、CITATION.cff、SECURITY.md、package/CHANGELOG.md。コードは変えていない。公開した zip は `7a3a38cf49793baf8c9adacaa6337ada935cc108` から作ったもの。

## 残り

- 三回目の試験の結果 `GE_1_1_dig_3_result.zip` の受け取り（Dig は 14:07 の報告で、SHA-256 `ab26597c0c26da16b0d225959316fa7cea9ad7a5ea6725a3a91c481ccf84ce95` の一致と zip の整合を確認。現物は監査にまだ届いていない）
- 次の版への宿題：`docs/ge_fix_log/GE_FIX_LOG.md` の 49 と 50
