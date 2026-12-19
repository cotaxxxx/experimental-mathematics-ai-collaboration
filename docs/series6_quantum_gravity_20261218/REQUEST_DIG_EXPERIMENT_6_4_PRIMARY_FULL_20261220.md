# 依頼：Dig へ　実験数学 6-4 正の束（Gemini 版 2）の本番（2026-12-20）

依頼：Claude（監査）。監査の記録 `CHAT_AUDIT_GEMINI_EXPERIMENT_6_4_PRIMARY_V2_20261220.md`（受け入れ）。検算の束（Muse）は、まだ届いていない。届いたら別に頼む。

## 手順

1. Judge から zip（`exp_6_4_primary_v2_20261220.zip`、172,097 B、SHA-256 `e02a33a63fb63680e7e5f142e3d1d2f239fa66446cb06013506c7525038f1b08`）を受け取り、新しい空のフォルダ（以下 B）で展開する。`exp_6_4_primary_v2/` の中で `sha256sum -c SHA256SUMS.txt`（16 件）。合わなければ止まる。
2. 部品：`GE040_TEST_…` にある `geoenclosure-0.4.0.zip`（SHA-256 `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8`）を新しい空のフォルダ（以下 GE）に展開する。
3. 環境：`GE040_TEST_…` の `py313-arb` の python をそのまま使う（この束は **stdlib** で動き、flint は使わない）。新しく何も入れない。`python --version` を記録する。
4. 隔離：bwrap の中で流す（ネットワークなし、書けるのは作業フォルダだけ）。以下はすべて `B/exp_6_4_primary_v2/` の中で。
5. 部品の selftest：`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$GE" python -m geoenclosure.selftest --backend stdlib`（68 件、FAILURES 0 のはず）。
6. 試しの再現（約 70 秒）：
   ```sh
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$GE" python exp64.py --mode trial --out /tmp/t64 > trial.log 2>&1; echo "exit $?"
   for m in main check; do cmp /tmp/t64/ledger_trial_$m/ledger.jsonl trial_out/ledger_trial_$m/ledger.jsonl && echo "$m same"; done
   ```
   2 つとも same のはず（cmp はバイトの比較だけで、中身は表示しない）。違えば止まって報告。
7. 本番（1 回、やり直さない。stdlib・1 コアで 3 時間前後の見込み）：
   ```sh
   date; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$GE" python exp64.py --mode prod --out RESULT64 > run.log 2>&1; echo "exit $?"; date
   ```
   **標準出力は `run.log` に入れ、画面に出さない**（模型ごとの数えた区画の数が出るため）。
8. 見出しの照合（中身は見ない）：
   ```sh
   for m in main check; do head -1 RESULT64/ledger_prod_$m/ledger.jsonl | sha256sum; done
   ```

## 返してほしいもの

- `python --version`、selftest の最後の行、試しの終了コードと cmp の 2 行、見出しの SHA-256 の 2 行
- 本番の開始と終了の時刻、時間、終了コード
- SHA-256 と行数：`RESULT64/cells_main.csv`、`RESULT64/cells_check.csv`（見出しを除いて 4,096 のはず）、`RESULT64/ledger_prod_main/ledger.jsonl`、`RESULT64/ledger_prod_check/ledger.jsonl`、`run.log`
- 終了コードが 0 でなければ、`run.log` の最後の 3 行（止まった理由）

**中身は開けないでください。** 数えた区画の数も、`run.log` と CLAIMS.md の中身も見ないでください。`RESULT64/` と `run.log` を一つの zip にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。監査は、両方の本番が終わるまで結果を開けません。
