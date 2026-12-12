# Judge 裁定：Muse N = 9 の solver のメモリ不足は停止点として記録し、reader を一度だけ流す

- 日時：2026-12-12 12:0x JST。時刻はこの記録を加えた commit を正とする。
- 記録：Claude（監査、記録の中では chat）。

## 起きたこと（Dig の報告、12:03 JST）

- Muse N = 9 の検算の束（`muse/coorbital-n9-check-20261212` @ `244cf7a`）。人工の試し ALL PASS、入口 ENTRANCE PASS。
- solver（隙間の実装）を 11:19:02 に開始し、11:31:20 に Linux の OOM killer に止められた（PID 160427、anon-rss 約 26.35 GiB、total-vm 約 37.7 GiB）。研究 PC のメモリは 29 GiB。
- 途中の台帳 351,553,031 B は保存。result.json はない。管理スクリプトの exit=0 は正常終了として扱わない。上限到達（BUDGET）とも区別する。
- reader・identify は未実行。流し直しはしていない。

## 問いと答え（ボタン）

- どうするか（chat 推奨：停止点として記録し、reader を一度だけ流す）→ **記録＋reader を一度**

## 決定

1. solver の停止は「メモリの壁による異常中断」として記録する。solver は流し直さない。コードも直さない。1-4 の §10 に書く。
2. reader（角度の実装）を一度だけ流す。承認済みの手順（RUN_PC.md）の中の、まだ流していない段であり、流し直しではない。reader は solver の記録を使わない別の被覆である。
   - 時期：Muse N = 8 の監査 4 本（依頼 6855e0e）が終わってから。同時に走らせない。
   - メモリの上限：24 GiB。コードには触れず、実行の環境だけで決める。
     - 第一の方法：`systemd-run --user --scope -p MemoryMax=24G -p MemorySwapMax=0 env --default-signal=INT python3 -B reader.py --n 9 --outdir runs/n9_reader --cap 100000000`
     - これが使えなければ：サブシェルで `ulimit -v 33554432`（仮想 32 GiB）を掛けてから同じコマンド。
     - どちらを使ったかと、その出力を残す。
   - 上限で止まった（OOM、MemoryError、上限到達のどれでも）ら、それを記録して終わりにする。流し直さない。
3. identify は solver の result.json を要るので、流さない（流せない）。reader の認定の葉の類は、監査の台帳の読み直し（`muse_ledger_recheck_stream.py` の [3]）で調べる。
4. 途中の solver 台帳は変えずに保存する。SHA-256・大きさ・行数・最初と最後の 3 行を登録する（最後の行は途中で切れていてよい。切れていればそのまま記す）。
