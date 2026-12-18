# 依頼：Dig へ　6-1 正の束（Gemini 版 2）の本番（結果は封をしたまま）（2026-12-19）

依頼：Claude（監査、記録の中では chat）。監査は通過（`CHAT_AUDIT_GEMINI_EXPERIMENT_6_1_PRIMARY_V2_20261219.md`）、Judge の裁定 2026-12-19 05:5x JST「受け入れて本番へ」。12/22 の再開後に流す。検算の束の本番（`REQUEST_DIG_EXPERIMENT_6_1_CHECK_FULL_20261218.md`）とは独立。

1. Judge から 2 つの zip を受け取る。
   - 正の束 `exp6_1_primary_gemini_v2_20261219.zip`（SHA-256 `fedb1ba4848418404ba06a36ca0bc3fc80b02b0380f26a302cf69a4f73f36fc2`、23,145 バイト）
   - 部品 `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`（SHA-256 `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`）

   それぞれ新しい空のフォルダで展開する。正の束は `sha256sum -c SHA256SUMS.txt`（10 件）を通し、`exp6_1_solver.py` が `1b18356e3517aded9c5f8b0acee9b75e5d9d65ec35e667f614f54d027845ecc3` であることを確かめる。合わなければ止まる。
2. bwrap の隔離（ネットワークなし、書けるのは作業フォルダだけ）。新しい部品は入れない（標準ライブラリだけ、Python 3.10 以上）。部品は `PYTHONPATH` で渡す。
3. 部品の自己試験を 1 回：`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<部品のフォルダ> python3 -m geoenclosure.selftest --backend stdlib`（60 件、FAILURES 0）。
4. 本番を 1 回だけ流す（README のとおり）：
   `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<部品のフォルダ> python3 exp6_1_solver.py --mode production --model both --backend stdlib --out-root production_results`
   見込みは本題が 1〜2 時間、答え合わせが 20〜30 分。例外で止まったら（光の輪の恒等式の破れ `TOPOLOGICAL CHECK FAILED` を含む）、そのまま報告する。やり直さない。
5. **結果の中身（区画の数の内訳、未決の数、標準出力の COUNTED と UNDECIDED の数）は報告に書かない。** 報告に書くのは次だけ。
   - 模型ごとの `cells.csv` と `ledger.jsonl` の SHA-256
   - `cells.csv` の行数（見出しを除いて 4,096）
   - 時間、終了コード、自己試験の結果、`replay_ok` の真偽
   `production_results` を丸ごと zip にして Judge 経由で chat に渡す（chat は両方の本番がそろうまで中身を開かずにハッシュだけ記録する）。Gemini には渡さない。
6. push しない。
