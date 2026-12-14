# 依頼：Dig へ　4-1 検算の束（Muse v1）の本番（結果は封をしたまま）（2026-12-14）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_MUSE_EXPERIMENT_4_1_CHECK_V1_20261214.md`。3-1 と同じ手順。

1. Judge から zip（`4-1検算の束.zip`、SHA-256 `e02a2f0b3af7fc03d8621f936dcbd1bc7beb473f6f0511470893e448155ba780`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）、新しい部品は入れない。
3. `PYTHONDONTWRITEBYTECODE=1 python3 tests.py` を 1 回。
4. 本番を各 1 回（README のとおり）：
   - `python3 solver.py --kappa 0.5 --all --out cells_kappa_half.csv`
   - `python3 solver.py --kappa 0 --all --out cells_kappa_zero.csv`
   例外で止まったら（谷 − 峠 + 山 ≠ 0 を含む）、そのまま報告する。やり直さない。
5. **結果の中身（区画の数の内訳）は報告に書かない。** 報告は、各 CSV の SHA-256、行数、時間、終了コード、tests の結果だけ。CSV は研究 PC の Judge のフォルダ（権限 700/600）に置く。正の束の作り手（Astra）には渡さない。
6. push しない。
