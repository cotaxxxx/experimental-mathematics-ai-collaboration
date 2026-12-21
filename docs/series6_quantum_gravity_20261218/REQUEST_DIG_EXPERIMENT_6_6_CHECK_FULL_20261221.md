# 依頼：Dig へ　実験数学 6-6 検算の束（Muse v1）の本番（2026-12-21）

依頼：Claude（監査）。監査の記録 `CHAT_AUDIT_MUSE_EXPERIMENT_6_6_CHECK_V1_20261221.md`（v1 を受け入れ）。正の束（Gemini）はまだ作っている途中なので、この本番は先に流してかまいません。

## 受け取るもの

- `6-6検算の束.zip`（SHA-256 `d0e3d73cb9338b4312f1d275eca39875a32cd18b1a2507d4863c4ea2a94e9faf`）

## 手順

1. 新しい空の作業フォルダ `EXP66C_20261221_XXXXXX`（以下 W）を作り、zip を W の中の新しい空のフォルダ B に展開する。`B/qnm-6-6-check/` で `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. 環境：`py313-arb` の python をそのまま使う（この束は標準ライブラリだけ）。新しく何も入れない。
3. 隔離：すべて bwrap の中で、ネットワークなし、書けるのは W だけ。`PYTHONDONTWRITEBYTECODE=1`。
4. 試験：`B/qnm-6-6-check/` で `python tests.py > "$W/tests.log" 2>&1; echo "exit $?"; tail -1 "$W/tests.log"`（760 件、終了コード 0 のはず）。
5. 試しの再現：`trial` は今いるフォルダに `trial_main.csv`・`trial_check.csv` を書くので、束の外のフォルダで流す（束の中の同名ファイルを上書きしないため）。
   ```sh
   mkdir -p "$W/trial" && cd "$W/trial"
   python "$B/qnm-6-6-check/solver.py" trial > "$W/trial.log" 2>&1; echo "exit $?"
   cmp trial_main.csv  "$B/qnm-6-6-check/trial_main.csv"  && echo "main same"
   cmp trial_check.csv "$B/qnm-6-6-check/trial_check.csv" && echo "check same"
   ```
   2 つとも same のはず。違えば止まって報告。

### 関門（全部そろえば本番へ）

`SHA256SUMS.txt` 7 件 OK、試験の終了コード 0、試しの cmp が 2 つとも same。

6. 本番（模型ごとに 1 回ずつ、やり直さない。20 並列）：
   ```sh
   mkdir -p "$W/RESULT66C" && cd "$B/qnm-6-6-check"
   for m in main check; do
     date; python solver.py $m "$W/RESULT66C/cells_$m.csv" 20 > "$W/run_$m.log" 2>&1; echo "$m exit $?"; date
   done
   ```
   **標準出力は `run_*.log` に入れ、画面に出さない**（数えた区画の数が出るため）。

## 返してほしいもの

- `python --version`、照合の結果、試験の最後の行と終了コード、試しの終了コードと cmp の 2 行
- 本番：模型ごとの開始と終了の時刻、終了コード
- SHA-256 と行数：`RESULT66C/cells_main.csv`、`RESULT66C/cells_check.csv`（見出しを除いて 4,096 のはず）、`run_main.log`、`run_check.log`
- 終了コードが 0 でなければ、その log の最後の 3 行

**本番の中身は開けないでください。** 数えた区画の数も `run_*.log` の中身も見ないでください。`RESULT66C/` と `run_*.log` を一つの zip（`production_check_6_6.zip`）にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。監査は、両方の本番が終わるまで結果を開けません。
