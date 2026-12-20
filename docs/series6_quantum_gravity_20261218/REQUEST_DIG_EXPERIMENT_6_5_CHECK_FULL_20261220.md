# 依頼：Dig へ　実験数学 6-5 検算の束（Muse v2）の本番（2026-12-20）

依頼：Claude（監査）。監査の記録 `CHAT_AUDIT_MUSE_EXPERIMENT_6_5_CHECK_V1_20261220.md`（v2 を受け入れ）。

**順番：** 手順 1〜5（照合・試験・試しの再現、1 コアで 10 分ほど）は、いま流れている正の束の本番と並べて流してかまいません。手順 6 の本番は、**正の束の本番と全葉の再生が終わってから**流してください（20 並列どうしで CPU を取り合わないため）。

## 受け取るもの

- `equatorial-6-5-check-v2-20261220.zip`（32,925 B、SHA-256 `0c1de811dd4a61a5be33755f2369d998456ba5df59d7f4f05654bf2da20c8afc`）

## 手順

1. 新しい空の作業フォルダ `EXP65C_20261220_XXXXXX`（以下 W）を作り、zip を W の中の新しい空のフォルダ B に展開する。`B/equatorial-6-5-check-v2/` で `sha256sum -c SHA256SUMS.txt`（7 件）。合わなければ止まる。
2. 環境：`py313-arb` の python をそのまま使う（この束は標準ライブラリだけ）。新しく何も入れない。
3. 隔離：すべて bwrap の中で、ネットワークなし、書けるのは W だけ。`PYTHONDONTWRITEBYTECODE=1`。以下は `B/equatorial-6-5-check-v2/` の中で。
4. 試験：`python tests.py > "$W/tests.log" 2>&1; echo "exit $?"; tail -1 "$W/tests.log"`（562 件、終了コード 0 のはず）。
5. 試しの再現：
   ```sh
   python solver.py trial-main  "$W/t_main.csv"  > "$W/trial.log" 2>&1; echo "exit $?"
   python solver.py trial-check "$W/t_check.csv" >> "$W/trial.log" 2>&1; echo "exit $?"
   cmp "$W/t_main.csv" trial_main.csv && echo "main same"; cmp "$W/t_check.csv" trial_check.csv && echo "check same"
   ```
   2 つとも same のはず。違えば止まって報告。

### 関門（全部そろえば、正の束が終わるのを待って本番へ）

- `SHA256SUMS.txt` 7 件 OK、試験の終了コード 0、試しの cmp が 2 つとも same

6. 本番（模型ごとに 1 回ずつ、やり直さない。20 並列）：
   ```sh
   mkdir -p "$W/RESULT65C"
   for m in main check; do
     date; python solver.py $m "$W/RESULT65C/cells_$m.csv" 20 > "$W/run_$m.log" 2>&1; echo "$m exit $?"; date
   done
   ```
   **標準出力は `run_*.log` に入れ、画面に出さない**（数えた区画の数が出るため）。

## 返してほしいもの

- `python --version`、照合の結果、試験の最後の行と終了コード、試しの終了コードと cmp の 2 行
- 本番：模型ごとの開始と終了の時刻、終了コード
- SHA-256 と行数：`RESULT65C/cells_main.csv`、`RESULT65C/cells_check.csv`（見出しを除いて 4,096 のはず）、`run_main.log`、`run_check.log`
- 終了コードが 0 でなければ、その log の最後の 3 行

**本番の中身は開けないでください。** 数えた区画の数も `run_*.log` の中身も見ないでください。`RESULT65C/` と `run_*.log` を一つの zip（`production_check_6_5.zip`）にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。監査は、両方の本番が終わるまで結果を開けません。
