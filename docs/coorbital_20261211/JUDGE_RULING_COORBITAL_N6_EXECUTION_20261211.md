# Judge 裁定：共軌道衛星 N = 6 の正の束を研究 PC で流す。検算の束は Claude Code に頼む

- 日時：2026-12-11 朝（JST）、Judge（古田勝士）。ボタンで「今流す（推奨）」と「Claude Code（推奨）」。記録：Claude（監査、記録の中では chat）。時刻はこの記録を加えた commit を正とする。
- **この記録を加えた commit の 40 桁の ID を、実行の承認とする**（束の `COORBITAL_EXECUTION_APPROVAL`）。
- 監査：`CHAT_AUDIT_ASTRA_COORBITAL_N6_PRIMARY_BUNDLE_8ceff02.md`（9f534b0、合格）。

## 決定

1. **正の束を、検算の束より先に流す。** 束の手順書 `RUN_PC.md` は「両束の監査と別の実行承認の後」と書いているが、Judge はこの承認で、検算の束を待たずに流すことを認める（これまでの実例との違いとして記録する）。
2. 対象：GeoEnclosure `astra/coorbital-n6-20261211` @ 8ceff0232c22bbcb4abdbdee2e839b41ef14a232。束 `coorbital-n6-primary.tar.gz` の SHA-256 d4fdc59658e5a411ff2a7422f3e1ca7b6d4754552ecd9c29a3b77714d33afaf3。
3. Dig が研究 PC で `RUN_PC.md` の順に流す：配布物の照合 → 人工の記録の再現 → 入口の verify → 素朴版 → その読み直し → GeoEnclosure 版 → その読み直し。各段一回、再試行しない、起動は `env --default-signal=INT`、一度に一つの束。素朴版が予算切れでも読み直しと GeoEnclosure 版へ進む。停止・未完・失敗の記録もすべて残す。
4. 結果の置き場所：`dig/coorbital-n6-primary-result-20261211`（GeoEnclosure）。
5. 検算の束は Claude Code に頼む（制限が解けてから）。**Claude Code は正の束の枝と結果の枝を見ない。** 依頼書は `REQUEST_CLAUDE_CODE_COORBITAL_N6_CHECK_20261211.md`。
6. 結論は Huangfu & Meng（arXiv:2610.31036v1）の定理 1.1 と命題 4.4 を前提にしたものになる。
