# 監査：説明書の直し（04420b3）（2026-12-13）

記録：Claude（監査、記録の中では chat）。対象：GeoEnclosure 枝 `astra/ge-package-v0-1-20261213` の 04420b3（報告 22:30 JST）。

- 変更は `package/README.md`（+60 行）と `package/API.md`（+3 行）だけ。コード、台帳の形式、版 0.2.0 は変わっていない。wheel は前と同じ `6ecbc05d…db35`、zip は `da0bd6246538dd0afd2d190e2c5d2c3d98c82344d3d9f6e6fa602676c261abd9`（中の文書 2 つだけが違う、と報告）。
- 依頼書の 1〜4 は入った：
  1. API に `ledger.header_bytes`、`Header.backend`、`Interval.bounds()`。
  2. 「Singular roots and tangencies」の節：未決で残す道（`SINGULARITY`／`DEPTH`）と、厳密な縮約で測るものを変える道。「縮約の正しさは使う側が両方向に示す。`check.verify` は観測を再現するだけ」と明記。
  3. 深さの求め方（辺の長さの比）と、根の総数の足し方（`breakdown` の `roots=k` × 葉の数、除外・未決が 0 のときだけ総数、そうでなければ下限）。共有面の決まり。
  4. 予算の使用率の書き方（47 / 5,000 は 0.94% 使用）。
- **依頼書の追記（93f1cbb、項目 5〜12：Claude の報告書から）は入っていない.** Astra は追記の前の依頼書を読んだと見られる。追記の 8 項目を続けて頼む。

## 続き（b5cd26f、22:38 JST の報告）

- 追記の項目 5〜12 を README.md と API.md に入れた、と報告。版 0.2.0、コードと形式は変えていない。zip `12619a5597d8db10b7402b65410a82d9307fccedc52e33902bf0abab50848328`、wheel は従来と同じ。`python -I` の起動例を含む自己試験 6 通りで 38 件、FAILURES 0。
- この文書は 0.3.0（角度）にそのまま引き継ぐ（依頼 `REQUEST_ASTRA_GE_PACKAGE_TRIG_0_3_0_20261213.md`）。研究 PC での作り直しは 0.3.0 でまとめて行う。
