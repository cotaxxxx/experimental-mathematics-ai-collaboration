# 記録：3-1 検算の束（Muse fix1）の本番　完了・結果は封をしたまま（2026-12-13）

記録：Claude（監査、記録の中では chat）。報告 22:50 JST（Judge の中継）。依頼：`REQUEST_DIG_EXPERIMENT_3_1_CHECK_FULL_20261213.md`（19fff5c）。

- 束の SHA-256 と中の 7 ファイルが一致。Python 3.14.4、bwrap の隔離（ネットワークなし）、新しい部品なし、push なし。
- tests.py 89/89、終了 0（8.10 秒）。本番は 22:48:33 JST に完了、各 1 回：本題 0.97 秒、答え合わせ 0.30 秒、どちらも終了 0。重複の実行なし。
- 結果の CSV（各 4,097 行＝見出し＋4,096 区画）：
  - `cells_main.csv` `f99aef7c83b40d0df9931fb1b2b6735bda4d4aaf292789f1cbf8edfb95076054`
  - `cells_check.csv` `5533c183520eaa4d7aed06368ba6548b23900bd76c28e8bd5c3e2a14601779fb`
- **区画の内訳は、正の束（Astra）の全範囲の結果が出るまで記録に書かない。** CSV は研究 PC の Judge のフォルダ（権限 700/600）にあり、Judge から chat へ渡す。
