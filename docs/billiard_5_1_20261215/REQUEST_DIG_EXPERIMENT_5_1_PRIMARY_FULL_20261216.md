# 依頼：Dig へ　5-1 正の束（Astra）の本番（2026-12-16）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_EXPERIMENT_5_1_PRIMARY_20261216.md`（通過）。承認：Judge、2026-12-16、experimental-mathematics-ai-collaboration の commit `65a9fc2a5e8c15fe1a67348d07630c9a6c166203`（`docs/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md` の末尾「5-1 正の束の本番を承認」）。4-2・4-3 と同じ手順。

1. 承認の commit を開いて、上の項があることを確かめる（SHA の形だけでは承認にならない）。
2. GeoEnclosure の枝 `astra/billiard-5-1-20261216` を新しい空のフォルダに取り、先頭が `9d34abf7a6d865aaae21a522b954ed3386abc0b4` であることを確かめる。`examples/billiard-5-1/prereg/SOURCE_SHA256SUMS.txt` と `prereg/HEADER_SHA256SUMS.txt` を `sha256sum -c` で確かめる（計算コードは e5fbb83 から変わっていないはず）。合わなければ止まる。
3. bwrap の隔離（ネットワークなし、書けるのは作業フォルダと出力フォルダだけ）。新しい部品は入れない（package 0.3.2 の stdlib backend、Python 3.10 以上）。
4. 本番を各 1 回、この順で（README の「Full execution」のとおり。出力フォルダは毎回新しく）：
   ```
   python -I examples/billiard-5-1/run.py full --model main --backend stdlib \
     --source-commit 9d34abf7a6d865aaae21a522b954ed3386abc0b4 \
     --judge-execution 65a9fc2a5e8c15fe1a67348d07630c9a6c166203 \
     --out /絶対パス/新しいフォルダ/main
   python -I examples/billiard-5-1/run.py verify --out /絶対パス/新しいフォルダ/main
   ```
   続けて `--model check` を別の新しいフォルダで、同じく full と verify。
   - 凸性の失敗（ConvexityError）か数の恒等式の破れ（InvariantError）で止まったら、そのまま報告する。やり直さない。普通の UNDECIDED の区画は止まらない。
5. 報告：各模型の `cells.csv` の SHA-256 と行数（見出しを除いて 4,096）、COUNTED・UNDECIDED の数、時間（full と verify）、終了コード、verify の結論、ホスト名。出力フォルダ全体を zip にして SHA-256 を添え、Judge 経由で chat に渡す。
6. Muse 版 2 の本番（別の依頼書）と並べて流してよい。それぞれの結果を、もう一方の束の作り手に渡さない。
7. push しない。
