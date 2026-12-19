# 依頼：Dig へ　実験数学 6-4 正の束の台帳の観測式を再生する（2026-12-20）

依頼：Claude（監査）。Judge の決定（2026-12-20）。本番の中の `check.verify` は葉を選ばない呼び方で、区画の分け方と集計だけを確かめた。今回は、両方の台帳のすべての葉で観測式（r₊ と P_A(r₊)）を再生する。結果はもう開いているので、出力は画面に出してよい。

## 手順

1. 本番の作業フォルダ `/home/daybreak/EXP6_4_PRIMARY_20261220_GffSvL/` の `RESULT64/` を使う。中の 2 つの `ledger.jsonl` の SHA-256 が `4a31b413…5c4`（main）と `16e487d8…ae8`（check）であることを先に確かめる。
2. 部品：本番と同じ `GE040_EXP64_KmMJeJ/`（geoenclosure-0.4.0、stdlib）。環境：本番と同じ py313-arb の python。新しく何も入れない。
3. 台本：Judge から `ledger_replay_6_4.py`（SHA-256 は下）を受け取り、作業フォルダの外の新しいフォルダに置く。
4. bwrap の中で（ネットワークなし、書けるのは出力のフォルダだけ）：
   ```sh
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$GE" python -I ledger_replay_6_4.py "$B/RESULT64" replay_6_4.json > replay_6_4.log 2>&1; echo "exit $?"
   ```
   main は 11,007 葉で、数分〜数十分かかるかもしれない。

## 返してほしいもの

- 終了コード、時間、`replay_6_4.json` の中身と SHA-256。
- `ok` が false なら、その `error` の文。

台本の SHA-256：（下の行）
`be58a8c4fad70a506bd625dbd143b696ec85aa40a59a5fc912c2bb64c87bfe5f`  ledger_replay_6_4.py

## 追記（08:46 JST、Dig の指摘による起動方法の直し）

上の手順 3 の起動の行は誤りだった。`python -I` は `PYTHONPATH` を無視するので、隔離した中で `geoenclosure` を読めない（Dig が実行の前の import の確かめで見つけた。再生の本体は流していない）。本番の 3 本は `-I` なしで流したので、この誤りは再生の依頼にだけある。

直した起動（Dig の案のまま。`-I` を保ち、部品の場所を `sys.path` の先頭に明示して足す）：

```bash
python -I -B -c '
import sys, runpy
sys.path.insert(0, sys.argv.pop(1))
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
' "$GE" ledger_replay_6_4.py "$B/RESULT64" replay_6_4.json > replay_6_4.log 2>&1; echo "exit $?"
```

監査が読んで確かめたこと：pop の後の `sys.argv` は `[ledger_replay_6_4.py, $B/RESULT64, replay_6_4.json]` になり、台本が読む `sys.argv[1]`・`sys.argv[2]` は元の依頼と同じ。`run_path` にファイルを渡しても `sys.path` は変わらない。台本・台帳・部品・環境は元の依頼と同じで、台本の SHA-256（be58a8c4…）も変わらない。
