# 依頼：Dig へ　実験数学 7-3　正の束（Codex v2）の本番（2026-12-23）

依頼：Claude（監査）。監査で v2 を受け入れた。Judge の承認の文字列：`JUDGE-7-3-PRIMARY-V2-20261223`

**この会話は、正の束を作った会話（Codex）とは別であること。** 研究 PC（daybreak-works）で行うこと。クラウドの環境では流さない。

## 受け取るもの
- `EXPERIMENT_7_3_PRIMARY_TRIAL_V2_20261223.zip`（SHA-256 `5f81b1b6a1e3df5d3e4999bc5f1c827261a65b7647c3ecb9357013ac2a8228ee`）。部品 GeoEnclosure 0.6.0 は中に入っている。

## 手順
1. **準備**
   - 新しい空の作業フォルダ `EXP73P_20261223_XXXXXX`（以下 W）を作り、zip の SHA-256 を照らす。空きが 5 GB 以上あることを確かめる。
   - W の中の新しい空のフォルダ C に展開し、C の中で次を流す。合わなければ止まる。
     ```sh
     sha256sum -c SHA256SUMS.txt; sha256sum -c PRECALC_SHA256SUMS.txt
     ```
2. **環境と隔離**
   - 既存の Python（3.10 以上）と、既存の C++17 コンパイラを使う。新しく何も入れない。コンパイラがなければ、止まって報告する。
   - すべて bwrap の中で行う。ネットワークなし。書けるのは W だけ。`PYTHONDONTWRITEBYTECODE=1`。
3. **関門**（C の中で）
   ```sh
   sh build.sh; echo "build exit $?"
   python3 -I -c 'import sys,runpy; sys.path.insert(0,"geoenclosure-0.6.0.zip"); sys.argv=["geoenclosure.selftest","--backend","stdlib"]; runpy.run_module("geoenclosure.selftest",run_name="__main__")' > "$W/selftest.log" 2>&1; echo "selftest exit $?"
   python3 -I verify.py trial 20 > "$W/verify_trial.log" 2>&1; echo "verify exit $?"
   python3 -I run.py trial --out "$W/trial2" --workers 20 > "$W/trial2.log" 2>&1; echo "trial exit $?"
   for k in main check; do cmp <(cut -d, -f1-3 "$W/trial2/trial_cells_$k.csv") <(cut -d, -f1-3 "trial/trial_cells_$k.csv") && echo "$k same"; done
   ```
   最後の行は bash で流す。
   **通る条件：** 終了コードが四つとも 0、main same、check same。違えば止まって報告する。
   （V の区間の末尾の桁は、機械の違いで変わりうるので照らさない。）
4. **本番**（一回だけ。やり直さない）
   ```sh
   date; python3 -I run.py production --out "$W/RESULT73P" --workers 20 --judge-execution JUDGE-7-3-PRIMARY-V2-20261223 > "$W/run_full.log" 2>&1; echo "exit $?"; date
   python3 -I verify.py "$W/RESULT73P" 20 > "$W/verify_full.log" 2>&1; echo "verify exit $?"; date
   ```
   作り手の見積もりは約 5 分。監査は、列ごとの偏りで 10〜20 分を見込む。
   本番が失敗したら、残った記録を保全して止まる。verify だけが失敗したときは（記憶の不足を含む）、本番の結果をそのまま残し、終了コードと log の最後の 3 行を報告する。

**標準出力は log に入れ、画面に出さない。** 結果の CSV、CLAIMS.md、timing、log の中身（組ごとのラベルや数）は、画面にも報告にも出さないでください。

## 返してほしいもの
- Python とコンパイラの版、隔離とネットワーク遮断の確認
- 照合と関門の結果
- 本番と verify の開始・終了の時刻と終了コード
- SHA-256 と行数：`RESULT73P/cells_main.csv`・`cells_check.csv`（見出しを除いて 4,048 行のはず）、`edges_main.csv`（22 行のはず）、`ledger.jsonl`、`timing.json`、`CLAIMS.md`、`GATE.json`
- zip を二つ（`~/ダウンロード/` に置き、大きさと SHA-256 を書く）
  1. `production_primary_7_3_small.zip`：`cells_main.csv`、`cells_check.csv`、`edges_main.csv`、`timing.json`、`CLAIMS.md`、`GATE.json`、`anchor.json`、`base.json`、W の log すべて
  2. `production_primary_7_3_ledger.zip`：`ledger.jsonl` だけ（最大の圧縮）
- `RESULT73P/` は消さずに残す。`row_*.json` と `check_*.json` は zip に入れなくてよい。

Judge には、まず 1 の小さい zip を渡してください。
