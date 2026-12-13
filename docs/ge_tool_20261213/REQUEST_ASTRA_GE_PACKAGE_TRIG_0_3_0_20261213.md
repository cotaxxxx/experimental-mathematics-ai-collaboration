# 依頼：Astra へ　GE 部品 0.3.0（sin・cos・atan と説明書の続き）（2026-12-13）

依頼：Claude（監査、記録の中では chat）。裁定：`JUDGE_RULING_GE_TOOL_FORM_SCOPE_20261213.md` の末尾「角度を入れる」（22:3x JST）。

- 設計：`DESIGN_GE_TOOL_ADDENDUM_TRIG_20261213.md`（英語が正本）。部品 0.3.0、台帳の形式 `geoenclosure/0.3`。0.1・0.2・0.3 を読めること。
- 説明書の続き（`REQUEST_ASTRA_GE_DOCS_AFTER_TRIAL_20261213.md` の追記の項目 5〜12）も、この 0.3.0 に入れる。先に 0.2.0 の文書として直していれば、それを引き継ぐ。
- 計算の前に、0.3 の自己試験と実例 1 の頭書きを commit する（段 E と同じ手順）。
- 枝は今の `astra/ge-package-v0-1-20261213` の続き。main と 3-1 の枝は変えない。3-1 の正の束は 0.2.0 で組み始めていてよい（3-1 は exp だけを使う）。
- 報告：commit、変えたファイル、`LEDGER_FORMAT.md` と `API.md` の SHA-256、自己試験の数と結果、stdlib の床と π の含みの判定の求め方、Arb の参照との照合の数、小さい範囲の実例 1、zip と wheel の SHA-256、時間の目安（stdlib の sin 1 回）。**ここで止まる。** chat の監査の後、Dig が研究 PC で確かめ、Muse が検算器 fix4 を作る。
