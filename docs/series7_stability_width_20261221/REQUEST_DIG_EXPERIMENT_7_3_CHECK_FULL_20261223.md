# 依頼：Dig へ　実験数学 7-3　検算の束（Muse v2.1）の本番（2026-12-23）

依頼：Claude（監査）。監査で v2.1 を受け入れた。

**この会話は、束を作った会話（Muse、Codex）とは別であること。** 正の束の本番を流した会話でもかまわない。ただし、`EXP73P_…` の結果は開かないこと。研究 PC（daybreak-works）で行う。クラウドの環境では流さない。

## 受け取るもの
- `CHECK_7_3_V2_1.zip`（SHA-256 `363862bf62ac2b660467d275ee33a21ffa169e4bc5a2898ee8915429d01af087`）

## 手順
1. **準備**
   - 新しい空の作業フォルダ `EXP73C_20261223_XXXXXX`（以下 W）を作り、zip の SHA-256 を照らす。
   - W の中の新しい空のフォルダに展開し、`experiment-7-3-check-v2-1/`（以下 C）の中で `sha256sum -c SHA256SUMS` を流す（8 件）。合わなければ止まる。
2. **環境と隔離**
   - 既存の Python を使う。標準ライブラリだけで動く。新しく何も入れない。
   - すべて bwrap の中で行う。ネットワークなし、束は読むだけ、書けるのは W だけ。`PYTHONDONTWRITEBYTECODE=1`。
3. **関門**（C の中で、bash。二つは同時に流してよい。30 分ほどかかる）
   ```sh
   python3 -B tests.py > "$W/tests.log" 2>&1; echo "tests exit $?"
   python3 -B solver.py trial --outdir "$W/trial2" > "$W/trial2.log" 2>&1; echo "trial exit $?"
   for k in main check; do cmp <(cut -d, -f1-3 "$W/trial2/trial_cells_$k.csv") <(cut -d, -f1-3 "trial_cells_$k.csv") && echo "$k same"; done
   ```
   **通る条件：** 終了コードが二つとも 0、main same、check same。違えば止まって報告する。
   （V の区間の末尾の桁と、境の近似の括弧は、機械の違いで変わりうるので照らさない。）
4. **本番**（一回だけ。やり直さない。関門の計算がすべて終わってから始める）
   ```sh
   date; python3 -B solver.py production --outdir "$W/RESULT73C" --jobs 20 > "$W/run_full.log" 2>&1; echo "exit $?"; date
   ```
   - 2〜4 時間を見込む。列ごとの重さが違うので、後半は少ない数のプロセスだけが動く。止まったように見えても、CPU を使っていれば待つ。
   - 結果の CSV は最後にまとめて書かれる。途中では何も出ない。
   - **本番の間、研究 PC でほかの重い計算をしない。** 1 組 600 秒の上限があり、遅くなると未決が増える。
   - PC の自動の休止（サスペンド）を止めておく。
   - 6 時間を超えたら、止めずに状況（経過時間、動いているプロセスの数）を報告する。
   - 失敗したら、残った記録をそのまま保全して止まる。

**標準出力は log に入れ、画面に出さない。** 結果の CSV と log の中身（組ごとのラベルや数）は、画面にも報告にも出さないでください。

## 返してほしいもの
- Python の版、隔離とネットワーク遮断の確認
- 照合と関門の結果
- 本番の開始と終了の時刻、終了コード
- SHA-256 と行数：`cells_main.csv`・`cells_check.csv`（見出しを除いて 4,048 行のはず）、`edges_main.csv`（22 行のはず）、log すべて
- zip 一つ（`production_check_7_3_result.zip`）：上の CSV 三つと log すべて。`~/ダウンロード/` に置き、大きさと SHA-256 を書く
