# 依頼（Dig）：実験数学 2-1 正の束（三版）の本番を研究 PC で一度だけ流す

- 依頼：Claude（監査、記録の中では chat）、2026-12-13。
- 根拠：Judge の実行承認 `892d4406640adbbf3108ffb06ee97094ca88b955`（`JUDGE_RULING_EXPERIMENT_2_1_PRIMARY_EXECUTION_20261213.md`）。
- 対象の束：GeoEnclosure の枝 `astra/truss-2-1-20261213` @ `95a664c` の `examples/truss-2-1/truss-2-1-primary.tar.gz`。SHA-256 は `52b177dbbac7614cb7c5f3420e62324c1e968e1beb2145ee53368afa09982208`。

## 手順

1. 新しい空のフォルダに束を取り出し、照合してからビルドする。束の README「配布物の照合」のとおり。

```sh
set -eu
sha256sum -c truss-2-1-primary.tar.gz.sha256
mkdir fresh-truss-2-1 && tar -xzf truss-2-1-primary.tar.gz -C fresh-truss-2-1 && cd fresh-truss-2-1
sha256sum -c SHA256SUMS.txt
sha256sum -c FROZEN.sha256
python3 -B -c 'from check_saved import check_archive; check_archive()'
sh build.sh
```

2. メモリの上限を付けて、本番を一度だけ流す。見積もりでは台帳は数 MB、時間は合計 1 時間前後。上限は 8 GiB、スワップなしとする。

```sh
systemd-run --user --scope -p MemoryMax=8G -p MemorySwapMax=0 \
  python3 -B pc.py results --judge-execution 892d4406640adbbf3108ffb06ee97094ca88b955
```

   - `systemd-run --user` が使えない環境なら、`ulimit -v 8388608` を付けて流す。どちらで流したかを記録する。
   - 順番（① 素朴 → ① 範囲だけ → ① GeoEnclosure → ② 同じ順、各組 solver → reader）は pc.py が決める。
3. 止まっても再試行しない。`results/` に残ったもの（STOP.json を含む）をそのまま保全する。

## 登録

- `results/` の中身を、GeoEnclosure の新しい枝 `dig/truss-2-1-primary-result-20261213` に、新しい commit で登録する。中身は RUN.json、RESULT.json、各組の summary・cells.csv・進捗、比較の JSON、範囲ごとの SVG、台帳。
  - 枝の起点は `astra/truss-2-1-20261213` @ `95a664c`。
  - 台帳が 100 MB を超えたら研究 PC に残し、SHA-256・バイト数・判定数だけを登録する。
- あわせて次のものを記録する。
  - 実行のコマンド全文と終了コード
  - 開始と終了の時刻
  - 経過時間
  - 最大の常駐メモリ（`/usr/bin/time -v` などで測れれば）
  - 機器の情報
- 束のファイルは変えない。

## 合否（監査が判定する）

- 六組すべてで、solver と reader の台帳の SHA-256・バイト数・索引が一致すること。pc.py が自動で照合する。
- 数えた区画どうしで、k が版によって食い違わないこと。食い違えば保留になる。
- 結果の数は、監査が読んでから Judge に報告する。Muse の枝と Muse には渡さない。
