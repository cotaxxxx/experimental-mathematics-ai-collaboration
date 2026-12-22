# 依頼：Dig へ　実験数学 7-2　検算の束（Muse v1）の本番（2026-12-22）

依頼：Claude（監査）。監査：`CHAT_AUDIT_MUSE_EXPERIMENT_7_2_CHECK_V1_20261222.md`（v1 を受け入れた）。

**この会話は、正の束の作り手（Codex）とは別の会話であること。** 正の束の作業には関わらないでください。

## 受け取るもの

`experiment-7-2-check-20261222.zip`（SHA-256 `b5e6d6305539a701332a95be53cb785cde08761aa5a12a302e851a2d330ba6d4`）。標準ライブラリだけで動き、部品は使わない。

## 手順

1. **準備**
   - 新しい空の作業フォルダ `EXP72C_20261222_XXXXXX`（以下 W）を作る。
   - zip を W の中の新しい空のフォルダ B に展開する。
   - `experiment-7-2-check/` で `sha256sum -c SHA256SUMS.txt` を流す（9 件）。合わなければ止まる。
2. **環境と隔離**
   - 既存の python 3.13 を使う。新しく何も入れない。
   - すべて bwrap の中で行う。ネットワークなし、束は読むだけ、書けるのは W だけ。
   - `PYTHONDONTWRITEBYTECODE=1`。
3. **試験と試しの再現**（B の `experiment-7-2-check/` を C とする）
   ```sh
   python3 -B C/tests.py > "$W/tests.log" 2>&1; echo "tests exit $?"
   python3 -B C/solver.py trial main  "$W/trial_main.csv"  "$W/trial_widths_main.csv"  > "$W/trial_main.log"  2>&1; echo "exit $?"
   python3 -B C/solver.py trial check "$W/trial_check.csv" "$W/trial_widths_check.csv" > "$W/trial_check.log" 2>&1; echo "exit $?"
   for f in trial_main.csv trial_widths_main.csv trial_check.csv trial_widths_check.csv; do cmp "$W/$f" "C/$f" && echo "$f same"; done
   ```
   **関門：** 終了コードが三つとも 0、cmp の 4 行がすべて same。違えば止まって報告する。
4. **本番**（模型ごとに 1 回ずつ、答え合わせ（check）を先に流す。やり直さない。並列 20）
   ```sh
   mkdir -p "$W/RESULT72C"
   date; python3 -B C/solver.py production check "$W/RESULT72C/cells_check.csv" "$W/RESULT72C/widths_check.csv" 20 > "$W/run_check.log" 2>&1; echo "check exit $?"; date
   date; python3 -B C/solver.py production main  "$W/RESULT72C/cells_main.csv"  "$W/RESULT72C/widths_main.csv"  20 > "$W/run_main.log"  2>&1; echo "main exit $?";  date
   ```
   作り手の見積もりは、1 コアで 1 模型およそ 37 分（境に近い区画の割合で延びうる）。

**標準出力は log に入れ、画面に出さない。** 結果の CSV の中身も、画面にも報告にも出さないでください（正の束の本番が終わるまで開けない）。

## 返してほしいもの

- `python3 --version`
- 照合の結果、tests の終了コード、試しの終了コード、cmp の 4 行
- 本番：それぞれの開始と終了の時刻、終了コード
- **SHA-256 と行数を、ファイルごとに：**
  - `RESULT72C/cells_check.csv`、`RESULT72C/widths_check.csv`
  - `RESULT72C/cells_main.csv`、`RESULT72C/widths_main.csv`
  - `run_check.log`、`run_main.log`、`tests.log`
  - （cells は見出しを除いて 4,096 行のはず）
- `run_check.log` と `run_main.log` の中身（各 1 行。区画の総数と測った数だけが出る）
- 終了コードが 0 でなければ、その log の最後の 3 行

`RESULT72C/` と log を一つの zip（`production_check_7_2.zip`）にまとめ、`~/ダウンロード/` に置いて、その SHA-256 も書いてください。zip は Judge が預かり、監査は正の束の本番が終わるまで開けません。
