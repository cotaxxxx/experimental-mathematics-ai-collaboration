# 依頼：Dig へ　7-3 検算の束の本番の流し直し（メモリ対策）（2026-12-23）

依頼：Claude（監査）。12:04 に始めた本番で、メモリの不足とみられる接続断が起きた。束の計算は変えず、流し方だけを変えて流し直す。

**結果の CSV、`.pkl`、log の中身（組ごとのラベルや数）は、画面にも報告にも出さないでください。`EXP73P_…`（正の束の結果）は開かないでください。**

## 1. 前の本番の状態を確かめる（見るだけ）
```sh
date; uptime; free -h; df -h ~ | tail -1
pgrep -fc 'solver.py production'
ps -eo pid,etimes,time,rss,stat,args | grep '[s]olver.py production' | cut -c1-110
journalctl -k --since "12:00" | grep -iE "out of memory|oom" | tail -5
ls -l <前の W>/RESULT73C/ <前の W>/run_full.log
```
- `RESULT73C/` に CSV が三つそろい、プロセスが正常に終わっていれば、**流し直さない。** 初めの依頼書のとおり zip を作って報告する。
- 親と 20 個のワーカーが全部残り、CPU の時間が増え、メモリ不足の記録がなければ、止めずに状況を報告して待つ。
- それ以外（ワーカーが減った、メモリ不足の記録がある、PC が再起動した）なら、前の本番のプロセスだけを止め、前の W はそのまま残して、2 に進む。

## 2. 準備
- 新しい空の作業フォルダ `EXP73C2_20261223_XXXXXX`（以下 W2）を作る。
- `CHECK_7_3_V2_1.zip`（SHA-256 `363862bf62ac2b660467d275ee33a21ffa169e4bc5a2898ee8915429d01af087`）を照らし、W2 の中の新しいフォルダに展開し、`sha256sum -c SHA256SUMS`（8 件）を流す。`experiment-7-3-check-v2-1/` を C とする。
- `run_lowmem_7_3.py`（SHA-256 `f5965dd7c146b8120a1682901265a8ce119e7b7c608fe45a60c307f33310cfa2`）を照らし、W2 に置く。
- 隔離は前と同じ（bwrap、ネットワークなし、束は読むだけ、書けるのは W2 だけ、`PYTHONDONTWRITEBYTECODE=1`）。関門（tests と trial）は前回通っているので、流さない。
- `free -h` の available が 16 GB 以上あることを確かめる。足りなければ、始めずに報告する。

## 3. 本番
```sh
date; python3 -B "$W2/run_lowmem_7_3.py" "$C" "$W2/RESULT73C2" 10 > "$W2/run_full.log" 2>&1; echo "exit $?"; date
```
- 同時に動かすのは 10 個。1 個あたり 1 GB 以下、全体で 10 GB 前後の見込み。1〜3 時間を見込む。
- log には、終わった列の番号、時間、メモリの最大だけが出る（ラベルは出ない）。**進み具合の報告は、log の行数だけでよい。**
- 始めて 10 分後と 30 分後に `free -h` を見る。available が 4 GB を切ったら、止めて報告する。
- **途中で止まったときは、同じコマンドをもう一度流せば、終わった列を残して続きから始まる。** `RESULT73C2/` を消さないこと。二回続けて止まったら、流さずに報告する。
- 終わりの印は、log の最後の行の `ALL DONE` と終了コード 0。
- 本番の間、ほかの重い計算をしない。自動の休止を止めておく。

## 4. 返してほしいもの
- 1 の確かめの結果（前の本番がどうなっていたか）
- 開始と終了の時刻、終了コード、途中で止まった回数、メモリの最大
- SHA-256 と行数：`cells_main.csv`・`cells_check.csv`（見出しを除いて 4,048 行のはず）、`edges_main.csv`（22 行のはず）、`run_full.log`
- zip 一つ（`production_check_7_3_result.zip`）：CSV 三つ、`run_full.log`、前の本番の tests と trial の log。`~/ダウンロード/` に置き、大きさと SHA-256 を書く
