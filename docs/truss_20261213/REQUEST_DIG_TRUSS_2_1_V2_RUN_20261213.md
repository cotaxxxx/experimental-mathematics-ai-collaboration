# 依頼（Dig）：実験数学 2-1 再戦（v2）の正の束の本番を研究 PC で一度だけ流す

- 根拠：Judge の実行承認 `1082357c8900b131a0d8a2136394d0bfb1b03c9f`（`JUDGE_RULING_EXPERIMENT_2_1_V2_EXECUTION_20261213.md`）。
- 束：GeoEnclosure の枝 `astra/truss-2-1-v2-20261213` @ `132c3cf` の `examples/truss-2-1/v2/truss-2-1-v2-primary.tar.gz`。SHA-256 `ce6a7031f10a3f65f96cbcf1818072d13d460090f6cae94cd25545d694c196f5`。

## 手順

1. 新しい空のフォルダに束と `.sha256` を置く。照合してからビルドする。手順は束の README「配布物の照合」のとおり（`sha256sum -c`、`SHA256SUMS.txt`、`FROZEN.sha256`、`sh build.sh`）。
2. 初戦と同じく、メモリの上限 8 GiB・スワップなしで、本番を一度だけ流す。

```sh
systemd-run --user --scope -p MemoryMax=8G -p MemorySwapMax=0 \
  python3 -B pc.py results --judge-execution 1082357c8900b131a0d8a2136394d0bfb1b03c9f
```

   - 機器の情報は、初戦で直した手順（`systemd-run --version`）で取る。
   - 止まっても再試行しない。残ったものを保全する。
3. 本番が終わったら、初戦との照合を一度流す。初戦の結果（GeoEnclosure の枝 `dig/truss-2-1-primary-result-20261213` @ `a71642d` の `examples/truss-2-1/results`）は読むだけで、書き換えない。

```sh
FIRST_RESULTS=<初戦の results のパス> python3 -B compare_v1.py "$FIRST_RESULTS" results results/v1_to_v2.json
```

## 登録

- GeoEnclosure の新しい枝 `dig/truss-2-1-v2-result-20261213` に、新しい commit で登録する。
  - 枝の起点は `astra/truss-2-1-v2-20261213` @ `132c3cf`。
  - 置き場所は `examples/truss-2-1/v2/results/`。
  - 中身は `results/` のすべて（`v1_to_v2.json` を含む）と、実行の記録（コマンド、終了コード、時刻、経過時間、最大の常駐メモリ、機器の情報）。
- 束のファイルは変えない。
- 結果は Muse と Muse の枝に渡さない。
