# 記録：実験数学 6-4 本番のハッシュ（Dig、2026-12-20）

記録：Claude（監査）。Dig の報告（07:34:55 JST の監視報告、Judge の中継 07:41）の転記。監査はこの記録を commit するまで結果を開けていない。封をした控えも開けていない。

## 始まる前の確かめ

| 束 | Python | 部品・試験 | 試しの再現 |
|---|---|---|---|
| 正の束（Gemini 版 2、zip `e02a33a6…`） | 3.13.18 | selftest stdlib FAILURES 0 | 終了コード 0、台帳 main・check とも same |
| 検算の束（Muse 版 1、zip `1208f8da…`） | 3.13.18 | tests 17/17、終了コード 0 | CSV main・check とも same |

いずれも bwrap の中、ネットワークなし。新規インストールなし、台本の改変なし、再試行なし。

## 本番

| 実行 | 開始（JST） | 終了（JST） | 時間 | 終了コード |
|---|---|---|---:|---:|
| 正の束（main と check を続けて） | 07:17:36 | 07:21:00 | 204 秒 | 0 |
| 検算・本題 | 07:20:38 | 07:21:39 | 61 秒 | 0 |
| 検算・答え合わせ | 07:20:38 | 07:21:07 | 29 秒 | 0 |

正の束は、試しからの見込み（3 時間前後）よりずっと短かった。研究 PC が速いことと、試しの 24 区画が境の近くに寄っていたことによると思われるが、理由は結果を開けてから確かめる。

## 正の束の出力

| ファイル | 行数 | SHA-256 |
|---|---:|---|
| `RESULT64/cells_main.csv` | 4,097 | `38732775f4f7b3e3790d8275dac4b809076ac808f9381a529f374d18c2b2559f` |
| `RESULT64/cells_check.csv` | 4,097 | `6b32c6286e871902a48c64f81021ada16697cffb955b21db2955f50f6c6c0c16` |
| `RESULT64/ledger_prod_main/ledger.jsonl` | 11,008 | `4a31b413260b02a4e52d3572bedfed14ae675e3c4409f38048d417db988915c4` |
| `RESULT64/ledger_prod_check/ledger.jsonl` | 106 | `16e487d8fe45de8831dc8f7a3be84ab93661c6ae238cb6e84d7dff33b4b68ae8` |
| `run.log` | 2 | `bda368bc10e71294ae46fb3ddf53dd90b62c7f901aeef6859012ab45115e8f97` |

台帳の見出し（1 行目）の SHA-256：main `9e9f0db41dfb66763be34d05ccdf91ab699409e203c5c2d58e40542ed91a6665`、check `13164004c06f162f9e60e7a294dbd875d94d5b16f1379ade40a2541d21a97353`。

## 検算の束の出力

| ファイル | 行数 | SHA-256 |
|---|---:|---|
| `RESULT64M/cells_main.csv` | 4,097 | `5f51e7fd75cbd115c9248a03c8538680cb0f2f746f508ebdab7af561bc8a9bc2` |
| `RESULT64M/cells_check.csv` | 4,097 | `ec8097ae11ac92b0c4176c78019b2d45474e3731dbb945cac834f84596175a69` |
| `run_main.log` | 1 | `b2bff4fdd515218c9c13c3ca907ec3afef6566cc1964e43266b17951e951e29a` |
| `run_check.log` | 1 | `90b9952453252e8c1557403d43a431a1a4b7d8e0029020e6b30874e5ef9eaa29` |

## 提出用 zip（研究 PC の `~/ダウンロード/`）

| zip | 大きさ | SHA-256 |
|---|---:|---|
| `production_primary_6_4.zip` | 3,299,873 B | `68c42aa70ce8f76d85f51f9bed829edc240fc83823eb7be59172a62e80418713` |
| `production_checker_6_4.zip` | 17,984 B | `3a00ceb91f105926641c66d4098b0c9178cc4b4f953b36acb484ef5699be41a4` |
