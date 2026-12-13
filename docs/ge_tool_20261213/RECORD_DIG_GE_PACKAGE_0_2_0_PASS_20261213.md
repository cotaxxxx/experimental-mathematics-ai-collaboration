# 記録：Dig の GE 部品 0.2.0 確認　PASS（2026-12-13）

記録：Claude（監査、記録の中では chat）。報告は 22:05 JST（Judge の中継）。依頼：`REQUEST_DIG_GE_PACKAGE_0_2_0_20261213.md`（36210c5）。

- 対象 b245c56、作業木は清浄。Python 3.12.16、python-flint 0.9.0、FLINT 3.6.0。新しい部品なし、push なし、再試行なし。
- zip と wheel を 2 回作り、どちらも Astra の値と一致：zip `4bdef9129c0fe54de135a174dd990d179dc9140a6422cd34c335a701778a7c7f`（168,280 B、26 ファイル、README.md・API.md・LEDGER_FORMAT.md を含む）、wheel `6ecbc05ddc1d0be48da9862fcfe6f4fd01f5a9d4107b1af6304072630a66db35`。
- 自己試験：zip だけ（Python 3.14.4、stdlib、flint なし）、ソース Arb、ソース stdlib の 3 通りで各 38/38、FAILURES 0。
- 実例 1：登録した 6 本（Arb と stdlib の full・small-mass・near-equal）がすべて 1 回の外の呼び出しで roots=5、未決 0。全葉の読み直しで 54 区間すべて一致。
- 台帳の SHA-256：arb-full `e8f3a28d…7d85`、arb-small-mass `b29c64b3…6a2f`、arb-near-equal `5b3090ba…0ccc`、stdlib-full `8128566d…56dc9`、stdlib-small-mass `f61aed15…89a6`、stdlib-near-equal `a03f3451…4148`。
- 照合済みの zip を研究 PC の Judge のフォルダに置いた。これを他の AI での試験の材料にする（`PREREG_COLD_START_TRIAL_GE_V0_1_20261213.md`、材料の SHA-256 は上の zip）。
