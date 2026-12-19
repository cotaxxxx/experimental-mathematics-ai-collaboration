# 記録：実験数学 6-3 本番の出力のハッシュ（結果を開ける前）（2026-12-19）

記録：Claude（監査、記録の中では chat）。Dig の終了報告（22:27 JST、Judge の中継）から写す。監査はまだどの結果も開けていない。答えの控えも開けていない。突き合わせの台本 `chat_checks/compare_6_3.py`（2cf75abc…）は、結果を受け取る前に commit 済み。

## 実行

| 系統 | 開始 | 終了 | 時間 | 終了コード |
|---|---|---|---|---|
| 正の束（Claude Code 版 1、arb、py313-arb、python-flint 0.9.0、FLINT 3.6.0） | 21:48:01 | 22:07:10 | 19 分 09 秒 | 0 |
| 検算の束（Muse 版 1）本題 | 21:40:38 | 21:57:24 | 16 分 46 秒 | 0 |
| 検算の束 答え合わせ | 21:40:38 | 21:41:28 | 50 秒 | 0 |
| 検算の束 線 | 21:40:38 | 21:40:43 | 5 秒 | 0 |

- 各 1 回、やり直しなし、コードの変更なし、新しく入れたものなし。隔離は bwrap（ネットワークなし）。
- 正の束：部品の selftest（arb）FAILURES 0。試しの再現は 4 模型とも台帳がバイト単位で束の中の試しと同じ。本番の 4 つの台帳の見出しは、登録した見出しのバイト列と同じ。
- 検算の束：試験 39 件合格。
- 隔離の手直し：正の束の隔離で Python 本体のフォルダが見えず、読み取り専用で足して起動した（書き込み・ネットワークは開けていない。本番のやり直しではない）。

## 出力の SHA-256（行数は見出しを除く）

正の束：

| ファイル | SHA-256 | 行数 |
|---|---|---|
| main_cells.csv | `2558707787e010a189967cebb3ca942ca7352fe0c6e167809fbad555fd7f40eb` | 4,096 |
| check_cells.csv | `28e802e83325a033b4548dbc4e016cb364d4168e382698e7188fcacba943419d` | 4,096 |
| hayward_cells.csv | `960a96673ce01b573d4fd8b83a6abcf31e8a59c183d331bed27650ce8313e65f` | 64 |
| bardeen_cells.csv | `730ec24247a15456f8ac0455725c46abb636daa93a4508cb425f3c2fdaab9e4a` | 64 |
| main/ledger.jsonl | `34fa47bf435ab0e3efe125a33f40be382cba49a51f8cc9b813780965af94b3b5` | 4,097 行 |
| check/ledger.jsonl | `611841936828d07df0e3b4695a5c231ab927367acc1411258bcaa7655942a208` | 4,097 行 |
| hayward/ledger.jsonl | `83723236e65e7311a21284e90b8acdccaad31ab41b0cfa70a8435937468dff8a` | 65 行 |
| bardeen/ledger.jsonl | `0451a58207cf0b2313000e25f81ec0d387750acb43bcdb5cbe0015197f60b3c4` | 65 行 |
| run_report.json | `3587a0d322d44c11f7962825ae2f9042d5bb78fed0ae8006e3077e911421a16e` | |
| run.log | `b498bd18959d2856b29d3e180ee43fffdc7278f0d5a74b34f7c8f60d8f0a14a2` | |

検算の束：

| ファイル | SHA-256 | 行数 |
|---|---|---|
| cells_main.csv | `16bed1f57a99914c5e3632344fbd363605bfdeeb84e321f1fe005e3a653c5908` | 4,096 |
| cells_check.csv | `4487cfbbe68dc9b8fcd984e552be48d6764c9de1eeffdea970ed7a717d18ac27` | 4,096 |
| cells_lines_hayward.csv | `baff8e8ac86e83169819e999b9440f509c63301094b3d6b31378b6e7fc0c849a` | 64 |
| cells_lines_bardeen.csv | `a6178baf24960406fa8aad691d9a42db6ded9a8e64c8daa3c948bca7946fdc91` | 64 |

成果物の zip：

| ファイル | 容量 | SHA-256 |
|---|---|---|
| production_primary_6_3.zip | 851,556 B | `f387d0a16bb297f4036a6bbb849c809aa0b9b097e0a883b7709a8444d24ffbe0` |
| production_checker_6_3.zip | 18,585 B | `1d3ef1aceef4cc8fabe62bb2a0d4a0162adedc4bec918a488d92946f97d0432b` |
