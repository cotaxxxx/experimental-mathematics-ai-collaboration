# 依頼：Dig へ　Muse の台帳の検算器 fix4 を流す（2026-12-14）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_MUSE_GE_LEDGER_CHECKER_FIX4_20261214.md`。push はしない。新しい部品は入れない。手順は fix3 のとき（`REQUEST_DIG_MUSE_CHECKER_FIX3_20261213.md`）と同じ（bwrap の隔離、`-I`）。

- 検算器：`docs/ge_tool_20261213/muse_zips/geoenclosure-ledger-checker-fix4-20261213.zip`（SHA-256 `5f863c1591cad5872a2731c1891982a9aba9c3eb028fc373a8eb76f78a49611b`）。
- 自己試験：Python 3.14.4（flint なし）と venv312（python-flint 0.9.0）の両方。
- `--all-leaves` で流す台帳：
  1. **0.3.0 の実例 1、6 本**（前回の 0.3.0 確認で作ったもの、形式 0.3）。
  2. fix3 で流した 19 本（0.1 の 2-2 公開分 4、0.2 の実例 1 の 6、他の AI での試験 9）。
- 報告：自己試験の件数と結果、台帳ごとの終了コードと一致の数。終了コード 1 があれば止めて理由を。
