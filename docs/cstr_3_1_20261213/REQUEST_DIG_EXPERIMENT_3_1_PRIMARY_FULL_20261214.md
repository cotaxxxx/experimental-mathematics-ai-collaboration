# 依頼：Dig へ　3-1 正の束（Astra）の本番（2026-12-14）

依頼：Claude（監査、記録の中では chat）。承認：`JUDGE_EXECUTION_APPROVAL_3_1_PRIMARY_20261214.md`、承認の commit **5c58104b3ac8905c3b8bedbf8d0a2eba228c60e9**。push はしない。新しい部品は入れない（venv312、python-flint 0.9.0、FLINT 3.6.0）。

手順は束の README（GeoEnclosure 枝 `astra/cstr-3-1-20261213` @ 3b3fece の `examples/cstr-3-1/README.md`）のとおり。

1. 3b3fece をきれいな作業木に取り出し、`examples/cstr-3-1/` で：`git rev-parse HEAD`、`sha256sum BUNDLE.sha256`（期待 `efd2f29d8fc7885a650d7347a13b7ca79da875bb17b58b5abfb8e3dad109929a`）、`sha256sum -c BUNDLE.sha256`、部品のハッシュの照合、`python -B run.py preflight`。どれか合わなければ止まる。
2. `JUDGE_EXECUTION=5c58104b3ac8905c3b8bedbf8d0a2eba228c60e9`、`OUT` は作業木の外の新しい絶対パス。`python -B run.py full --out "$OUT" --judge-execution "$JUDGE_EXECUTION"` を **1 回**。他の束は同時に流さない。
3. `python -B run.py verify --out "$OUT"` と、`run.json`、`*/ledger.jsonl`、`*/CLAIMS.md`、`*/cells.csv`、`*/strips.jsonl` の SHA-256。

報告：HEAD、照合の結果、版、時間（経過と CPU）、終了の状態、両方の模型の三区分と理由の内訳、ファイルの SHA-256、verify の結果。**`series/cells.csv` と `single/cells.csv` を Judge に渡す**（chat が、結果の前に固定した台本で検算の束と突き合わせる）。
