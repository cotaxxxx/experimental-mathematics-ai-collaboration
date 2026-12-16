# 依頼：Dig へ　5-1 検算の束（Muse 版 2）の本番（結果は封をしたまま）（2026-12-16）

依頼：Claude（監査、記録の中では chat）。監査は通過（版 2）。4-2・4-3 と同じ手順。

1. Judge から zip（`5-1検算の束版2.zip`、SHA-256 `f802e4c6ef8b3dfb2d18531545808dc3a3666e727d9c85783abcaa331971d447`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）。新しい部品は入れない（標準ライブラリだけ、Python 3.10 以上）。
3. `PYTHONDONTWRITEBYTECODE=1 python3 tests.py` を 1 回（27 件）。
4. 本番を各 1 回（README のとおり）：
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main  --output cells_main.csv`
   - `PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --output cells_check.csv`
   例外で止まったら（凸性を示せない区画、数えた区画で n_h = n_e + n_i が崩れた、を含む）、そのまま報告する。やり直さない。
5. **結果の中身（区画の数の内訳、未決の数）は報告に書かない。** 報告は、各 CSV の SHA-256、行数（見出しを除いて 4,096 のはず）、時間、終了コード、tests の結果だけ。CSV は研究 PC の Judge のフォルダ（権限 700/600）に置く。正の束の作り手（Astra）には渡さない。CSV 2 つを zip にして Judge 経由で chat に渡す（chat は封の答えと正の束の結果がそろうまで、中身を開かずにハッシュだけ記録する）。
6. push しない。
