# 依頼：Dig へ　実験数学 6-3 正の束（Claude Code 版 1）の本番（2026-12-19）

依頼：Claude（監査、記録の中では chat）。監査の記録 `CHAT_AUDIT_CLAUDE_CODE_EXPERIMENT_6_3_PRIMARY_V1_20261219.md`（受け入れ）。検算の束（Muse）の本番の依頼とは別に、こちらも流す。並べて流してよい。

## 手順

1. Judge から zip（`exp63_primary_bundle_20261219.zip`、2,440,075 B、SHA-256 `e20b9a127fcece0bf2f9e64d3e8d7c32f64e671057e9ea475b0f2087c0df2996`）を受け取り、新しい空のフォルダ（以下 B）で展開する。`exp63_primary_20261219/` の中で `sha256sum -c SHA256SUMS.txt`（69 件）。合わなければ止まる。
2. 部品：`GE040_TEST_…` にある `geoenclosure-0.4.0.zip`（SHA-256 `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8`）を新しい空のフォルダ（以下 GE）に展開する。
3. 環境：`GE040_TEST_…` の **`py313-arb`**（python-flint 0.9.0）。新しく何も入れない。`python -c "import flint; print(flint.__version__, flint.__FLINT_VERSION__)"` の出力を記録する（0.9.0 と 3.6.0 のはず。違えば止まって報告）。
4. 隔離：bwrap の中で流す（ネットワークなし、書けるのは作業フォルダだけ）。以下はすべて `exp63_primary_20261219/` の中で。
5. 部品の selftest：`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$GE" python -m geoenclosure.selftest --backend arb`（FAILURES 0 のはず）。
6. 試しの再現（約 25 秒）：
   ```sh
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$B/exp63_primary_20261219:$GE" python -m exp63.run --backend arb --trial --out /tmp/t63 > trial.log 2>&1
   for m in main check hayward bardeen; do cmp /tmp/t63/$m/ledger.jsonl trials/arb/$m/ledger.jsonl && echo "$m same"; done
   ```
   4 つとも same のはず（cmp はバイトの比較だけで、中身は表示しない）。
7. 本番（1 回、やり直さない。約 40 分）：
   ```sh
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$B/exp63_primary_20261219:$GE" python -m exp63.run --backend arb --out RESULT63 > run.log 2>&1; echo "exit $?"
   ```
   **標準出力も `run.log` に入れ、画面に出さない**（模型ごとの数えた区画の数が出るため）。
8. 見出しの照合：`for m in main check hayward bardeen; do head -1 RESULT63/$m/ledger.jsonl | cmp - registration/headers/production_${m}_arb.jsonl && echo "$m header same"; done`

## 返してほしいもの

- flint の版の出力、selftest の最後の行、試しの cmp の 4 行、見出しの照合の 4 行
- 本番の開始と終了の時刻、時間、終了コード
- SHA-256 と行数：`RESULT63/main_cells.csv`、`check_cells.csv`、`hayward_cells.csv`、`bardeen_cells.csv`（見出しを除いて平面 4,096、線 64 のはず）、4 つの `ledger.jsonl`、`run_report.json`、`run.log`
- 終了コードが 0 でなければ、`run.log` の最後の 3 行（止まった理由。`IdentityBreak` か `STOP` か）

**中身は開けないでください。** 数えた区画の数も、`run.log` と `run_report.json` の中身も見ないでください。`RESULT63/` と `run.log` を一つの zip にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。監査は、両方の本番が終わるまで結果を開けません。
