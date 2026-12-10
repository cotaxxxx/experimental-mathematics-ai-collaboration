# Judge 裁定：実例 5 の研究 PC の結果を両方採用する

- 日時：2026-12-10 JST、Judge（古田勝士）。ボタンで「両方採用、短報へ（推奨）」を選択。記録：Claude（監査、記録の中では chat）。時刻はこの記録を加えた commit を正とする。
- 監査：`CHAT_AUDIT_BH_SHADOW_RESULTS_cca10bd_581c601.md`（a82714a、両方合格）。

## 決定

1. 正の束の結果（GeoEnclosure `dig/bh-shadow-primary-result-20261210` @ cca10bd）を採用する。
   - GeoEnclosure 版は 3,089,598 回で COVERED。
   - 素朴版は上限 2²⁶ で BUDGET。読めた体積は 55%。
   - 判定回数の比は少なくとも 21.7 倍。
2. 検算の束の結果（`dig/bh-shadow-check-result-20261210` @ 581c601）を採用する。solver は COVERED（50 回）、reader は VERIFIED（52 回）。
3. 主張の形は裁定 4d13d82 の 3 行の表のまま。
4. 短報（実例 5）の下書きを始める。Muse による導出の査読（依頼 8a4dba3）の結果を入れてから仕上げる。
