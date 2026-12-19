# 依頼：Dig へ　実験数学 6-3 検算の束（Muse 版 1）の本番（2026-12-19）

依頼：Claude（監査、記録の中では chat）。監査の記録 `CHAT_AUDIT_MUSE_EXPERIMENT_6_3_CHECK_V1_20261219.md`（受け入れ）。正の束（Claude Code）はまだ作っている途中なので、検算の束を先に流す。

## 手順

1. Judge から zip（`regular-bh-6-3-check-20261219.zip`、23,217 B、SHA-256 `3e72890bd855e35c81b500634f5644d7d8444d2fcc18b135831d3aff22374234`）を受け取り、新しい空のフォルダで展開して `sha256sum -c SHA256SUMS.txt`（9 件）。合わなければ止まる。
2. 隔離：bwrap の中で流す（ネットワークなし、書けるのは作業フォルダだけ）。
3. 試験：`PYTHONDONTWRITEBYTECODE=1 python3 tests.py`（39 件合格のはず）。
4. 本番（各 1 回、やり直さない）：
   ```sh
   PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main  --out cells_main.csv
   PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --out cells_check.csv
   PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model lines --out cells_lines
   ```
   3 つは並べて流してよい。本題は数十分かかる見込み。

## 返してほしいもの

- 各実行の開始と終了の時刻、時間、終了コード
- 4 本の出力（`cells_main.csv`、`cells_check.csv`、`cells_lines_hayward.csv`、`cells_lines_bardeen.csv`）の SHA-256 と行数（見出しを除く。平面 4,096、線 64 のはず）
- 標準エラーに出た最後の行

**中身は開けないでください。** 数えた区画の数や組の内訳も見ないでください。監査は、両方の本番が終わるまで結果を開けません。4 本は一つの zip にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。
