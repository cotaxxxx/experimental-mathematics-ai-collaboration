# 依頼：Dig へ　実験数学 6-4 検算の束（Muse 版 1）の本番（2026-12-20）

依頼：Claude（監査）。監査の記録 `CHAT_AUDIT_MUSE_EXPERIMENT_6_4_CHECK_V1_20261220.md`（受け入れ）。正の束（Gemini 版 2）の本番とは別の束。並べて流してよい。

## 手順

1. Judge から zip（`spin-shadow-6-4-check-20261220.zip`、18,668 B、SHA-256 `1208f8da007bc87d04b7e5570f6e5ec9aa7383643683a62e8b8b63ca7df72a5e`）を受け取り、新しい空のフォルダ（以下 M）で展開する。`spin-shadow-6-4-check/` の中で `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. 環境：`GE040_TEST_…` の `py313-arb` の python をそのまま使う（標準ライブラリだけで動く。部品の zip は要らない）。新しく何も入れない。`python --version` を記録する。
3. 隔離：bwrap の中で流す（ネットワークなし、書けるのは作業フォルダだけ）。以下はすべて `M/spin-shadow-6-4-check/` の中で。
4. 試験：`PYTHONDONTWRITEBYTECODE=1 python tests.py > tests.log 2>&1; echo "exit $?"`（17 件合格のはず）。
5. 試しの再現（約 10 秒）：
   ```sh
   mkdir -p /tmp/t64m
   PYTHONDONTWRITEBYTECODE=1 python solver.py trial-main /tmp/t64m/trial_main.csv > trial.log 2>&1
   PYTHONDONTWRITEBYTECODE=1 python solver.py trial-check /tmp/t64m/trial_check.csv >> trial.log 2>&1
   for m in main check; do cmp /tmp/t64m/trial_$m.csv trial_$m.csv && echo "$m same"; done
   ```
   2 つとも same のはず（cmp はバイトの比較だけで、中身は表示しない）。違えば止まって報告。
6. 本番（各 1 回、やり直さない。本題は十数分、答え合わせは十分前後の見込み。2 つを並べて流してよい）：
   ```sh
   mkdir RESULT64M
   date; PYTHONDONTWRITEBYTECODE=1 python solver.py main RESULT64M/cells_main.csv > run_main.log 2>&1; echo "exit $?"; date
   date; PYTHONDONTWRITEBYTECODE=1 python solver.py check RESULT64M/cells_check.csv > run_check.log 2>&1; echo "exit $?"; date
   ```
   **標準出力は log に入れ、画面に出さない**（数えた区画の数が出るため）。

## 返してほしいもの

- `python --version`、tests.log の最後の行と終了コード、試しの cmp の 2 行
- 本番 2 つそれぞれの開始と終了の時刻、時間、終了コード
- SHA-256 と行数：`RESULT64M/cells_main.csv`、`RESULT64M/cells_check.csv`（見出しを除いて 4,096 のはず）、`run_main.log`、`run_check.log`
- 終了コードが 0 でなければ、その log の最後の 3 行（止まった理由）

**中身は開けないでください。** 数えた区画の数も、log の中身も見ないでください。`RESULT64M/` と 2 つの log を一つの zip にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。監査は、両方の本番が終わるまで結果を開けません。
