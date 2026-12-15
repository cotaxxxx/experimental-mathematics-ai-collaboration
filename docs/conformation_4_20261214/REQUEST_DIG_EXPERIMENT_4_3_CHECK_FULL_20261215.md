# 依頼：Dig へ　4-3 検算の束（Muse v2）の本番（2026-12-15）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_MUSE_EXPERIMENT_4_3_CHECK_V2_20261215.md`。4-2 の検算の束と同じ手順。

1. Judge から zip（`4-3検算の束v2.zip`、SHA-256 `0bf066c564b87ea0d9993f213a23c3aa9de0e813c9e2f58bb119e7e91b9a6968`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。v1 の zip は流さない。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）、新しい部品は入れない（標準ライブラリだけ）。
3. `PYTHONDONTWRITEBYTECODE=1 python3 tests.py` を 1 回（16 件のはず）。
4. 本番を各 1 回（README のとおり）：
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main --out cells_main.csv`
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --out cells_check.csv`
   例外で止まったら（R についての単調性の違反、区間の共通部分が空、を含む）、そのまま報告する。やり直さない。
5. 報告は、各 CSV の SHA-256、行数、時間、終了コード、tests の結果。正の束の本番（4-3、13:00:45 JST 完了）は済んでいるので、CSV そのものも Judge に渡してよい。Astra には渡さない。
6. push しない。
