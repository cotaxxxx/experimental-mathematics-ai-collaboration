# 依頼：Dig へ　4-2 検算の束（Muse v1）の本番（結果は封をしたまま）（2026-12-15）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_MUSE_EXPERIMENT_4_2_CHECK_V1_20261215.md`。4-1 と同じ手順。

1. Judge から zip（`4-2検算の束.zip`、SHA-256 `cf477ad6cc587e9c8893d1bfed80cb1fa18971b50d495221fb7a5f18e55fa6dd`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）、新しい部品は入れない（標準ライブラリだけ）。
3. `PYTHONDONTWRITEBYTECODE=1 python3 tests.py` を 1 回。
4. 本番を各 1 回（README のとおり）：
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main --cells all --out cells_main.csv`
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --cells all --out cells_check.csv`
   例外で止まったら（SEP の区画で負の小行列式、区間の共通部分が空、を含む）、そのまま報告する。やり直さない。
5. **結果の中身（区画の数の内訳）は報告に書かない。** 報告は、各 CSV の SHA-256、行数、時間、終了コード、tests の結果だけ。CSV は研究 PC の Judge のフォルダ（権限 700/600）に置く。正の束の作り手（Astra）には渡さない。
6. push しない。
