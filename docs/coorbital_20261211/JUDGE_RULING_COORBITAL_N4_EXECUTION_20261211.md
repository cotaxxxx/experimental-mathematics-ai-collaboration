# Judge 裁定：共軌道 N = 4 の正の束を研究 PC で流す

- 日時：2026-12-11 09:1x 頃（JST）、Judge（古田勝士）。ボタンで「今流す（推奨）」。記録：Claude（監査、記録の中では chat）。時刻はこの記録を加えた commit を正とする。
- **この記録を加えた commit の 40 桁の ID を、実行の承認とする**（束の `COORBITAL_N4_EXECUTION_APPROVAL`）。
- 監査：`CHAT_AUDIT_ASTRA_COORBITAL_N4_PRIMARY_BUNDLE_08058d9.md`（ce5087a、合格）。

## 決定

1. 対象：GeoEnclosure `astra/coorbital-n4-20261211` @ 08058d9b49f4d26089bc587ad87a6f6beb9a0570。束 `coorbital-n4-primary.tar.gz` の SHA-256 は 208264c0714c4a906b9cea02aa215b07c1703fd811058a00f63b66be422242b6。
2. 正の束を、検算の束より先に流す（N = 6 と同じ扱い）。
3. Dig が研究 PC で `RUN_PC.md` の順に流す。
   - 順番：配布物の照合 → 人工の記録の再現 → 入口の verify → 素朴版 → その読み直し → GeoEnclosure 版 → その読み直し。
   - 各段一回、再試行しない。起動は `env --default-signal=INT`、`OPENBLAS_NUM_THREADS=1`、一度に一つの束。
   - 素朴版が予算切れでも、読み直しと GeoEnclosure 版へ進む。
   - 停止・未完・失敗の記録もすべて残す。
4. 起動用スクリプトの名前は Python 標準のモジュール名（`operator` など）とぶつからないものにする（N = 6 で一度止まった件）。
5. 結果の置き場所：`dig/coorbital-n4-primary-result-20261211`（GeoEnclosure）。
6. 結果は第 2 弾 第 1 題（共軌道 N = 6）の短報の中の答え合わせとして使う。
