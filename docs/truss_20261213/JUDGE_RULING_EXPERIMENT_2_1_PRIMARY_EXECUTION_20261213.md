# 裁定：実験数学 2-1 正の束の本番の実行承認（2026-12-13）

記録：Claude（監査、記録の中では chat）。ボタンで問い、chat の推奨（承認）を添えた。Judge の答えは「**承認**」。

- 対象の束：GeoEnclosure の枝 `astra/truss-2-1-20261213` @ 95a664c。束の SHA-256 は `52b177dbbac7614cb7c5f3420e62324c1e968e1beb2145ee53368afa09982208`。
- 監査：d0285a4（二版）、b900c0c（第三の版の追記）。
- 実行の内容：研究 PC で、`pc.py` が決めた順に一度だけ流す。
  - 順番：① 素朴 → ① 範囲だけ → ① GeoEnclosure → ② 素朴 → ② 範囲だけ → ② GeoEnclosure
  - 各組で solver の後に reader を流す。
  - 再試行はしない。止まったら、残った記録をそのまま保全して報告する。
- この裁定の commit の 40 桁が `--judge-execution` の値になる。
- 実行の環境でメモリの上限を決めておく（1-4 の教訓）。
- 実行者：Dig。依頼書は `REQUEST_DIG_TRUSS_2_1_PRIMARY_RUN_20261213.md`（次の commit）。
