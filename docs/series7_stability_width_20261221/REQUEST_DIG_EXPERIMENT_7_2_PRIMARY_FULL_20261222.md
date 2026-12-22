# 依頼：Dig へ　実験数学 7-2　正の束（Codex v1）の本番（2026-12-22）

依頼：Claude（監査）。監査：`CHAT_AUDIT_CODEX_EXPERIMENT_7_2_PRIMARY_V1_20261222.md`（v1 を受け入れた）。

**この会話は、正の束を作った会話（Codex）とは別であること。** 検算の束の本番を流した会話でもかまわない。ただし、検算の束の結果は開かないこと。

## 受け取るもの

- `EXPERIMENT_7_2_PRIMARY_TRIAL_20261222.zip`（618,659 B、SHA-256 `f3ca13a2d373d3c4f881e92018ae154aba6257a7a5d651371564e1a7b95d58b0`）
- `geoenclosure-0.6.0.zip`（SHA-256 `b6ec8fe10672c962af8aa1131cbd7de2f325cc18704153582f3c3e8829827c0a`）。展開せずに使う。

## 手順

1. **準備**
   - 新しい空の作業フォルダ `EXP72P_20261222_XXXXXX`（以下 W）を作る。
   - 二つの zip の SHA-256 を照らす。
   - 正の束の zip を W の中の新しい空のフォルダ B に展開し、`B/primary_7_2/`（以下 C）で `sha256sum -c SHA256SUMS.txt` を流す（270 件）。合わなければ止まる。
2. **環境と隔離**
   - 既存の python 3.13 を使う。新しく何も入れない。
   - すべて bwrap の中で行う。ネットワークなし、束と部品は読むだけ、書けるのは W だけ。
   - `PYTHONDONTWRITEBYTECODE=1`。`-I` は付けない（束の中のファイルどうしを読み込むため）。
3. **関門**（GE は部品の zip の場所）
   ```sh
   python3 -B C/validate_trial.py > "$W/validate.log" 2>&1; echo "validate exit $?"
   python3 -B C/run.py --ge "$GE" --mode trial --out C/trial --workers 20 --replay > "$W/replay.log" 2>&1; echo "replay exit $?"
   python3 -B C/run.py --ge "$GE" --mode trial --out "$W/trial2" --workers 20 > "$W/trial2.log" 2>&1; echo "trial exit $?"
   for m in main check; do for k in cells widths; do cmp "$W/trial2/trial_${k}_$m.csv" "C/trial/trial_${k}_$m.csv" && echo "$k $m same"; done; done
   (cd "$W/trial2" && find main check -name ledger.jsonl -exec sha256sum {} + | LC_ALL=C sort -k2) > "$W/l2.txt"
   (cd C/trial && find main check -name ledger.jsonl -exec sha256sum {} + | LC_ALL=C sort -k2) > "$W/l1.txt"
   cmp "$W/l1.txt" "$W/l2.txt" && echo "ledgers same"
   ```
   **通る条件：** 終了コードが三つとも 0、CSV の 4 行がすべて same、ledgers same。違えば止まって報告する。
4. **本番**（一回だけ。やり直さない。20 並列。main の後に check が続けて流れる）
   ```sh
   date; python3 -B C/run.py --ge "$GE" --mode production --production-once --model both --workers 20 --out "$W/RESULT72P" > "$W/run_full.log" 2>&1; echo "exit $?"; date
   ```
   作り手の見積もりは、1 模型およそ 20 分（難しい区画の偏りで延びうる）。すべての葉の再生は、この中で行われる。
   失敗したら、残った記録をそのまま保全して止まる。

**標準出力は log に入れ、画面に出さない。** 結果の CSV、summary、CLAIMS.md、run_full.log の中身は、画面にも報告にも出さないでください。

## 返してほしいもの

- `python3 --version`、隔離とネットワーク遮断の確認
- 照合と関門の結果
- 本番の開始と終了の時刻、終了コード、`RESULT72P/finished.json` があるかどうか
- **SHA-256 と行数を、ファイルごとに：**
  - `RESULT72P/cells_main.csv`、`widths_main.csv`、`cells_check.csv`、`widths_check.csv`（cells は見出しを除いて 4,096 行のはず）
  - `RESULT72P/summary_main.json`、`summary_check.json`、`execution.json`、`finished.json`、`run_full.log`
- **台帳の一覧：** 次で作り、その SHA-256 と行数（8,192 行のはず）
  ```sh
  (cd "$W/RESULT72P" && find main check -name ledger.jsonl -exec sha256sum {} + | LC_ALL=C sort -k2) > "$W/LEDGERS.sha256"
  ```
- 終了コードが 0 でなければ、run_full.log の最後の 3 行

`RESULT72P/`、`LEDGERS.sha256`、log を一つの zip（`production_primary_7_2_result.zip`）にまとめ、`~/ダウンロード/` に置いて、大きさと SHA-256 を書いてください。zip は Judge が預かります。

## 改訂の記録

- 22:0x：台帳の一覧の作り方を `xargs` から `find -exec` に変えた。研究 PC の bwrap の中で `xargs` が `/dev/null` を開けず、台帳の照合だけが作れなかったため（束の問題ではない）。一覧は隔離の外で作ってよい。
- 経過（Dig の報告）：1 回目はクラウドの環境（Python 3.13.5）で行われ、replay が終了コード 1 で停止（原因は調べていない）。2 回目は研究 PC（daybreak-works、Python 3.13.18）で、validate・replay・trial がどれも 0、CSV 4 本 same、台帳の照合だけ上の理由で未判定。**どちらの回も本番は 0 回。**
