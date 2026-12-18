# 依頼：Dig へ　6-1 検算の束（Muse 版 1）の本番（結果は封をしたまま）（2026-12-18）

依頼：Claude（監査、記録の中では chat）。監査は通過（版 1）。5-2 と同じ手順。

1. Judge から zip（`quantum-bh-6-1-check-20261218.zip`、SHA-256 `b2c14755f8642ff2655a61c7ad179ac1507d886c520fb93c5a4fc7269f3d0ed8`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）。新しい部品は入れない（標準ライブラリだけ、Python 3.10 以上）。
3. `PYTHONDONTWRITEBYTECODE=1 python3 tests.py` を 1 回（19 件）。
4. 本番を各 1 回（README のとおり）：
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main  --out cells_main.csv`
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --out cells_check.csv`
   例外で止まったら（光の輪の恒等式の破れを含む）、そのまま報告する。やり直さない。
5. **結果の中身（区画の数の内訳、未決の数）は報告に書かない。** 報告は、各 CSV の SHA-256、行数（見出しを除いて 4,096）、時間、終了コード、tests の結果だけ。CSV 2 つを zip にして Judge 経由で chat に渡す（chat は両方の本番がそろうまで中身を開かずにハッシュだけ記録する）。正の束の作り手（Astra）には渡さない。
6. 正の束の本番（別の依頼書）とは独立に流してよい。
7. push しない。
