# 依頼：Dig へ　実験数学 6-6 正の束（Codex v1）の本番（2026-12-21）

依頼：Claude（監査）。監査の記録 `CHAT_AUDIT_CODEX_EXPERIMENT_6_6_PRIMARY_V1_20261221.md`（v1 を受け入れ）。検算の束の本番は済んでいる（結果は封のまま）。

## 受け取るもの

- `production_primary_6_6_bundle.zip`（552,199 B、SHA-256 `0a2147ef9530029bf5dc79eab4c575e8ab4e5715fa251d930c75044b3b437f9e`）

## 手順

1. 新しい空の作業フォルダ `EXP66P_20261221_XXXXXX`（以下 W）を作り、zip を W の中の新しい空のフォルダ B に展開する。`B/qnm-6-6-primary/` で `sha256sum -c SHA256SUMS.txt`（21 件）。合わなければ止まる。
2. 環境：`py313-arb` の python をそのまま使う（この束は標準ライブラリと同梱の部品だけ）。新しく何も入れない。
3. 隔離：すべて bwrap の中で、ネットワークなし、束は読むだけ、書けるのは W だけ（並列の一時ファイルも W に）。`PYTHONDONTWRITEBYTECODE=1`。以下は `B/qnm-6-6-primary/` の中で。
4. 部品の自己試験：`PYTHONPATH="$PWD/geoenclosure-0.6.0.zip" python -m geoenclosure.selftest --backend stdlib > "$W/selftest.log" 2>&1; echo "exit $?"; tail -2 "$W/selftest.log"`（93 件、FAILURES 0 のはず）。
5. 試しの再現：
   ```sh
   python -B run.py trial --workers 2 --out "$W/trial" > "$W/trial.log" 2>&1; echo "exit $?"
   cmp "$W/trial/main/trial_main.csv"   trial_results/main/trial_main.csv   && echo "main csv same"
   cmp "$W/trial/check/trial_check.csv" trial_results/check/trial_check.csv && echo "check csv same"
   cmp "$W/trial/main/ledger/ledger.jsonl"  trial_results/main/ledger/ledger.jsonl  && echo "main ledger same"
   cmp "$W/trial/check/ledger/ledger.jsonl" trial_results/check/ledger/ledger.jsonl && echo "check ledger same"
   ```
   4 つとも same のはず（出力のフォルダの名前が違えば、README の形に合わせる）。違えば止まって報告。

### 関門（全部そろえば本番へ）

照合 21 件 OK、自己試験の終了コード 0 と FAILURES 0、試しの cmp 4 つとも same。

6. 本番（模型ごとに 1 回ずつ、順に、同時に流さない。やり直さない。10 並列）：
   ```sh
   date; python -B run.py main  --workers 10 --out "$W/RESULT66P/main"  > "$W/run_main.log"  2>&1; echo "main exit $?";  date
   date; python -B run.py check --workers 10 --out "$W/RESULT66P/check" > "$W/run_check.log" 2>&1; echo "check exit $?"; date
   ```
7. 全葉の再生（分類は流し直さない）：
   ```sh
   date; python -B run.py verify --out "$W/RESULT66P/main"  > "$W/verify_main.log"  2>&1; echo "verify main exit $?";  date
   date; python -B run.py verify --out "$W/RESULT66P/check" > "$W/verify_check.log" 2>&1; echo "verify check exit $?"; date
   ```

**標準出力は log に入れ、画面に出さない**（数えた区画の数が出るため）。

## 返してほしいもの

- `python --version`、照合の結果、自己試験の最後の 2 行と終了コード、試しの終了コードと cmp の 4 行
- 本番と再生：それぞれの開始と終了の時刻、終了コード
- SHA-256 と行数：`RESULT66P/main/cells_main.csv`、`RESULT66P/check/cells_check.csv`（見出しを除いて 4,096 のはず）、各 `ledger/ledger.jsonl`、各 log
- 終了コードが 0 でなければ、その log の最後の 3 行

**本番と再生の中身は開けないでください**（CSV・台帳・verify.json・log の中身、数えた区画の数）。`RESULT66P/` と log を一つの zip（`production_primary_6_6.zip`）にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。両方の本番が揃ったので、Judge の指示があれば、監査が封を開けて照らします。
