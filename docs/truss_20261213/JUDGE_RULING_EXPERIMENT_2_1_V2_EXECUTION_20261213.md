# 裁定：実験数学 2-1 再戦（v2）の正の束の本番の実行承認（2026-12-13）

記録：Claude（監査、記録の中では chat）。ボタンで問い、chat の推奨（承認）を添えた。Judge の答えは「**承認**」。

- 対象：GeoEnclosure の枝 `astra/truss-2-1-v2-20261213` @ 132c3cf の `examples/truss-2-1/v2/truss-2-1-v2-primary.tar.gz`。SHA-256 `ce6a7031f10a3f65f96cbcf1818072d13d460090f6cae94cd25545d694c196f5`。
- 監査：1d30ad6。
- 実行：研究 PC で、v2 の pc.py が決めた順に一度だけ流す。
  - 順番：① 素朴 → 範囲だけ → GeoEnclosure、② も同じ順。各組で solver の後に reader。
  - 再試行はしない。
  - メモリの上限 8 GiB、スワップなし。
- この裁定の commit の 40 桁が `--judge-execution` の値になる。
- 本番の後に、初戦との照合（compare_v1.py）を流す。初戦の結果は読むだけで、書き換えない。
- 実行者：Dig。依頼書は `REQUEST_DIG_TRUSS_2_1_V2_RUN_20261213.md`（次の commit）。
