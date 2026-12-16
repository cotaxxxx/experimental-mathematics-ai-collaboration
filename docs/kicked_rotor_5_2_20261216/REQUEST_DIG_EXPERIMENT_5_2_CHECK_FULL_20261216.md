# 依頼：Dig へ　5-2 検算の束（Muse 版 2）の本番（結果は封をしたまま）（2026-12-16）

依頼：Claude（監査、記録の中では chat）。監査は通過（版 2）。5-1 と同じ手順。

1. Judge から zip（`kicked-rotor-5-2-check-v2-20261216.zip`、SHA-256 `4bb464a8e618667480f3078571c5b7a7cde50c164941766e6c0bba05ed7eefac`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）。新しい部品は入れない（標準ライブラリだけ、Python 3.10 以上）。
3. `PYTHONDONTWRITEBYTECODE=1 python3 tests.py` を 1 回（18 件）。
4. 本番を各 1 回（README のとおり）：
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main  --production --output cells_main.csv`
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --production --output cells_check.csv`
   例外で止まったら（恒等式の破れ、二重被覆の数が奇数、を含む）、そのまま報告する。やり直さない。
5. **結果の中身（区画の数の内訳、未決の数）は報告に書かない。** 報告は、各 CSV の SHA-256、行数（見出しを除いて 4,096）、時間、終了コード、tests の結果だけ。CSV 2 つを zip にして Judge 経由で chat に渡す（chat は両方の本番がそろうまで中身を開かずにハッシュだけ記録する）。正の束の作り手（Astra）には渡さない。
6. 正の束の本番（別の依頼書）と並べて流してよい。
7. push しない。
