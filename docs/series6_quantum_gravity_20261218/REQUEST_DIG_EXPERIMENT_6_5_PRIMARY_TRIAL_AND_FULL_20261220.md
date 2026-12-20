# 依頼：Dig へ　実験数学 6-5 正の束（Gemini v2.1、深さ 3）の試しと本番（2026-12-20）

依頼：Claude（監査）。Judge 裁定：深さ 3、試しは研究 PC。検算の束（Muse）はまだ届いていない。届いたら別に頼む。

試しが下の「関門」を全部通ったら、**こちらの返事を待たずに**そのまま本番へ進んでください。通らなければ止まって報告。

## 受け取るもの（Judge から 2 つ）

- `exp65_primary_v2_1_20261220.zip`（29,346 B、SHA-256 `efc43929945dbcc671dff59d4f8db47d20ea71750be2195ff494dd12c8b633f8`）
- `verify_all_6_5.py`（監査の台本、1,871 B、SHA-256 `918e3438345244fdb2af5d12c4d263b71013eb0a9e98fcc6171e4e51d3c94c4e`）

## 手順

1. 新しい空の作業フォルダ `EXP65P_20261220_XXXXXX`（以下 W）を作る。zip を W の中の新しい空のフォルダ B に展開し、`B/exp65_primary_v2_1/` で `sha256sum -c SHA256SUMS.txt`（6 件）。`exp65_model.py` の SHA-256 が `9dcc53a464c4d39dc5ed47d81ce19c209e1f227b26534a450369f2f786ca464d`（v2 と同じ）であることも見る。合わなければ止まる。`verify_all_6_5.py` は W に置き、SHA-256 を照合する。
2. 部品：`/home/daybreak/GE050_TEST_20261220_kPAsIm/` の `geoenclosure-0.5.0.zip` を W に写し、SHA-256 `da05664f2036fe3095b224922d746ca4dbb826f0bd702ad7acaea05c1f8193c3` を照合する。展開せず `PYTHONPATH` に置く（以下 `GE=$W/geoenclosure-0.5.0.zip`）。
3. 環境：0.4.0 の試験で作った `py313-arb`（python-flint 0.9.0）の python をそのまま使う。新しく何も入れない。`python --version` を記録する。
4. 隔離：すべて bwrap の中で、ネットワークなし、書けるのは W だけ。`PYTHONDONTWRITEBYTECODE=1`。以下は `B/exp65_primary_v2_1/` の中で。
5. 部品の selftest：
   ```sh
   PYTHONPATH="$GE" python -m geoenclosure.selftest --backend arb
   ```
   79 件、`FAILURES 0` のはず。
6. 試し（24 + 24 区画、arb・128 ビット・深さ 3・20 並列）：
   ```sh
   mkdir -p "$W/TRIAL" "$W/RESULT65"
   date; PYTHONPATH="$GE:." python run_exp65.py --mode trial --model both --backend arb --precision 128 \
     --max-extra-depth 3 --workers 20 --out-root "$W/TRIAL" > "$W/trial.log" 2>&1; echo "exit $?"; date
   for m in main check; do head -1 "$W/TRIAL/trial_${m}_ledger/ledger.jsonl" | grep -c '追加最大深さ3'; done
   ```
   試しの数（`trial_main_verify.json`・`trial_check_verify.json`）は見てかまいません。

### 関門（全部そろえば本番へ）

- selftest が `FAILURES 0`
- 試しの終了コードが 0
- 見出しの grep が 2 つとも `1`
- 2 つの `trial_*_verify.json` で `max_extra_depth` が 3、`backend` が `arb`、`unruled` が 0

7. 本番（模型ごとに 1 回ずつ、やり直さない）：
   ```sh
   for m in main check; do
     date; PYTHONPATH="$GE:." python run_exp65.py --mode full --model $m --backend arb --precision 128 \
       --max-extra-depth 3 --workers 20 --out-root "$W/RESULT65" > "$W/run_$m.log" 2>&1; echo "$m exit $?"; date
   done
   ```
   **標準出力は `run_*.log` に入れ、画面に出さない**（数えた区画の数が出るため）。
8. 全葉の再生（本番の検証は 10 葉の抜き取りなので、確定した葉を全部再生する）：
   ```sh
   PYTHONPATH="$GE" python "$W/verify_all_6_5.py" "$W/RESULT65/full_main_ledger"  arb "$W/RESULT65/replay_all_main.json"
   PYTHONPATH="$GE" python "$W/verify_all_6_5.py" "$W/RESULT65/full_check_ledger" arb "$W/RESULT65/replay_all_check.json"
   ```
   画面に出るのは `PASS unruled=… replayed_all=…` か `FAIL …` の 1 行だけ。json は開けない。
9. 見出しの照合（中身は見ない）：
   ```sh
   for m in main check; do head -1 "$W/RESULT65/full_${m}_ledger/ledger.jsonl" | sha256sum; done
   ```

## 返してほしいもの

- `python --version`、selftest の最後の行、照合の結果（zip・SHA256SUMS・model・部品・台本）
- 試し：開始と終了の時刻、終了コード、grep の 2 行、2 つの `trial_*_verify.json` の全文
- 本番：模型ごとの開始と終了の時刻、終了コード
- 再生の 2 行
- SHA-256 と行数：`RESULT65/cells_main.csv`、`RESULT65/cells_check.csv`（見出しを除いて 4,096 のはず）、`RESULT65/full_main_ledger/ledger.jsonl`、`RESULT65/full_check_ledger/ledger.jsonl`、`run_main.log`、`run_check.log`、見出しの SHA-256 の 2 行
- 終了コードが 0 でなければ、その log の最後の 3 行（止まった理由）

**本番の中身は開けないでください。** 数えた区画の数も、`run_*.log`・`full_*_verify.json`・`replay_all_*.json`・CLAIMS.md の中身も見ないでください。`RESULT65/` と `run_*.log` を一つの zip にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。監査は、両方の本番が終わるまで結果を開けません。
