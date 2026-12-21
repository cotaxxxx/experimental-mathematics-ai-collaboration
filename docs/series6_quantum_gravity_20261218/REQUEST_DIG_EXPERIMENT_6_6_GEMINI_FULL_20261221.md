# 依頼：Dig へ　実験数学 6-6　Gemini の正の束（第三の束）の本番（2026-12-21）

依頼：Claude（監査）。監査の記録：`CHAT_AUDIT_GEMINI_EXPERIMENT_6_6_PRIMARY_V1_20261221.md`（v1 を受け入れ）。二つの束の結果はもう開けてある。この束は、開封の後に届いた第三の束。

## 受け取るもの

- `gemini_6_6_primary_submission.zip`（68,897 B、SHA-256 `b9daba1cecb89419f0afdbb9ad9a74b9f73b9fbe1c8b1021d54411d3e380739a`）
- 部品は研究 PC にある `geoenclosure-0.6.0.zip`（SHA-256 `b6ec8fe10672c962af8aa1131cbd7de2f325cc18704153582f3c3e8829827c0a`）を使う。この束には部品が入っていない。

## 手順

1. 新しい空の作業フォルダ `EXP66G_20261221_XXXXXX`（以下 W）を作る。
2. zip を W の中の新しい空のフォルダ B に展開する。B で `sha256sum -c SHA256SUMS.txt` を流す（10 件）。
3. 部品の zip の SHA-256 を確かめて、W にコピーする（`$W/geoenclosure-0.6.0.zip`）。合わないものがあれば止まる。
4. 環境：`py313-arb` の python をそのまま使い、**`--backend stdlib`** で流す。新しく何も入れない。
5. 隔離：すべて bwrap の中で行う。ネットワークなし、束は読むだけ、書けるのは W だけ。`PYTHONDONTWRITEBYTECODE=1`、`export PYTHONPATH="$W/geoenclosure-0.6.0.zip"`。
6. 試しの再現（W の中で）：
   ```sh
   python -B B/exp66.py --model check --mode trial --backend stdlib --out "$W/trial_check" > "$W/trial_check.log" 2>&1; echo "exit $?"
   python -B B/exp66.py --model main  --mode trial --backend stdlib --out "$W/trial_main"  > "$W/trial_main.log"  2>&1; echo "exit $?"
   for m in check main; do
     cmp "$W/trial_$m.csv"              "B/trial_$m.csv"              && echo "$m csv same"
     cmp "$W/trial_$m/ledger.jsonl"     "B/trial_$m/ledger.jsonl"     && echo "$m ledger same"
     cmp "$W/trial_$m/CLAIMS.md"        "B/trial_$m/CLAIMS.md"        && echo "$m claims same"
   done
   ```
   6 つとも same のはず。違えば止まって、違ったファイルの名前を報告する。

### 関門（全部そろえば本番へ）

照合 10 件 OK、部品の SHA-256 一致、試しの終了コード 0 が 2 つ、cmp 6 つとも same。

7. 本番（模型ごとに 1 回ずつ、RN を先に順に流す。やり直さない。束には並列化がないので 1 プロセス）：
   ```sh
   mkdir -p "$W/RESULT66G"
   date; python -B B/exp66.py --model check --mode full --backend stdlib --out "$W/RESULT66G/full_check" > "$W/run_check.log" 2>&1; echo "check exit $?"; date
   date; python -B B/exp66.py --model main  --mode full --backend stdlib --out "$W/RESULT66G/full_main"  > "$W/run_main.log"  2>&1; echo "main exit $?";  date
   ```
   CSV は `RESULT66G/cells_check.csv` と `RESULT66G/cells_main.csv` にできる。
8. 全葉の再生（束の本番は葉の約 1% しか再生しないため、別に全葉を再生する。分類は流し直さない）：
   ```sh
   for m in check main; do
     date
     python -B -c "import sys,json; from geoenclosure import check
   d=sys.argv[1]; n=sum(1 for _ in open(d+'/ledger.jsonl'))-1
   r=check.verify(d, leaves=range(n), backend='stdlib')
   print(json.dumps({'leaves':n,'ruled':r.ruled,'ruled_with_witness':r.ruled_with_witness,'ruled_without_witness':r.ruled_without_witness,'unruled':r.unruled,'covered':r.covered}))" "$W/RESULT66G/full_$m" > "$W/verify_$m.log" 2>&1
     echo "verify $m exit $?"; date
   done
   ```

**標準出力は log に入れ、画面に出さない。**

## 返してほしいもの

- `python --version`
- 照合の結果
- 試しの終了コードと、cmp の 6 行
- 本番と再生：それぞれの開始と終了の時刻、終了コード
- `verify_check.log` と `verify_main.log` の中身（1 行ずつ。二つの束の結果はもう開けてあるので、見てよい）
- SHA-256 と行数：`RESULT66G/cells_check.csv`、`RESULT66G/cells_main.csv`（見出しを除いて 4,096 のはず）、各 `ledger.jsonl`、各 log
- 終了コードが 0 でなければ、その log の最後の 3 行

`RESULT66G/` と log を一つの zip（`production_gemini_6_6.zip`）にまとめて `~/ダウンロード/` に置き、その SHA-256 も書いてください。
