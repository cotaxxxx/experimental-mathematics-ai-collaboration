# 依頼（Dig）：実験数学 2-1 検算の束（Muse、fix1）の本番を研究 PC で一度だけ流す

- 根拠：`JUDGE_RULING_EXPERIMENT_2_1_CHECK_EXECUTION_20261213.md`（この依頼書と同じ commit）。
- 束：このリポジトリの `docs/truss_20261213/muse_zips/truss-2-1-check-20261213-fix1.zip`。SHA-256 `851a0631a74e9d1017b9443f941ca7e56188f621d0b56eba3e0ee403c29f351a`。

## 手順

1. 新しい空のフォルダに zip を置く。SHA-256 を照合してから展開する。
2. numpy が使えるかを確かめる（`python3 -c "import numpy; print(numpy.__version__)"`）。
   - 使えなければ、そこで止めて報告する。パッケージを入れるには Judge の承認が要る。
3. `truss-2-1-check/` に移る。メモリの上限 8 GiB・スワップなしで、次の 4 本を一本ずつ流す。上限の付け方は、正の束と同じく `systemd-run --user --scope -p MemoryMax=8G -p MemorySwapMax=0`。

```sh
python3 solver.py --case 1 --out solver_case1.jsonl
python3 solver.py --case 2 --out solver_case2.jsonl
python3 reader.py --case 1 --out reader_case1.jsonl
python3 reader.py --case 2 --out reader_case2.jsonl
python3 compare.py solver_case1.jsonl reader_case1.jsonl map_case1.svg
python3 compare.py solver_case2.jsonl reader_case2.jsonl map_case2.svg
```

   - 入口（entrance_check.py）は流さない。入口は実行済み。
   - 止まっても再試行しない。残ったものを保全する。
4. 記録するもの：
   - 各コマンドの終了コード
   - 開始と終了の時刻
   - 経過時間
   - 最大の常駐メモリ
   - 機器の情報

## 登録

- GeoEnclosure の新しい枝 `muse/truss-2-1-check-20261213` に、新しい commit で登録する。
  - 枝の起点は main。
  - 置き場所は `examples/truss-2-1-check/`。
  - 中身は、展開した束（旧 zip と fix1 の zip も含む）、`runs/` の下の出力すべて（jsonl、summary.json、SVG、照合の記録）、実行の記録。
- 正の束の枝・結果・監査の下見は、この枝に入れない。
- 束のファイルは変えない。
