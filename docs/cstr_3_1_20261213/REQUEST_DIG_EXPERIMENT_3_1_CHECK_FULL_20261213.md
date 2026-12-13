# 依頼：Dig へ　3-1 検算の束（Muse fix1）の本番（2026-12-13）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_MUSE_EXPERIMENT_3_1_CHECK_FIX1_20261213.md`。push はしない。新しい部品は入れない（束は標準ライブラリだけ）。

- 束：experimental-mathematics-ai-collaboration の `docs/cstr_3_1_20261213/muse_zips/cstr-3-1-check-fix1-20261213.zip`（SHA-256 `4ca6f6395dc0426c6dc175273c076f6c453fe762d5942e18d45117ec38788d59`）。他の作り手のコードなので、空のフォルダで、前回と同じ bwrap の隔離（ネットワークなし）で流す。中の SHA256SUMS.txt を確かめる。
- 手順（README のとおり、各 1 回）：
  1. `PYTHONDONTWRITEBYTECODE=1 python3 -I tests.py`（89 件）
  2. `PYTHONDONTWRITEBYTECODE=1 python3 -I solver.py --problem main --full --out cells_main.csv`
  3. `PYTHONDONTWRITEBYTECODE=1 python3 -I solver.py --problem check --full --out cells_check.csv`
- **結果は伏せる.** 正の束（別の作り手）がまだ全範囲を流していないので、cells.csv の中身や区画の数の内訳を、正の束の作り手が読める所に置かない。push しない。
- 報告：Python の版、試験の結果、二つの本番の標準出力の 1 行（決定数・内訳・未決・時間）、`cells_main.csv` と `cells_check.csv` の SHA-256 と行数。**二つの CSV は Judge に渡す**（Judge から chat へ）。
