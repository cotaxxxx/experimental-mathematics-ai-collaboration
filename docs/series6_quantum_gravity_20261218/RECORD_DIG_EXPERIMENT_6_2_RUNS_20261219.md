# 記録：実験 6-2 の本番（Dig の報告、2026-12-19 16:08 JST 受領）

結果の中身は、両方がそろってから監査が開く。この記録にはハッシュだけを書く。

| 実行 | 時間 | 終了コード |
|---|---:|---:|
| 正の束（Gemini 版 3、両模型、10 並列） | 361 秒 | 0 |
| 検算の束・本題（Muse 版 3） | 1,164 秒 | 0 |
| 検算の束・答え合わせ（Muse 版 3） | 345 秒 | 0 |

- **開始：** 15:14 JST。
- **正の束：** `verify=OK` が 2 件。部品 0.3.2 の自己試験は 60 件で FAILURES 0。
- **CSV：** 4 本とも 4,096 行（見出しを除く）。

| ファイル | SHA-256 |
|---|---|
| `cells_dep_1loop.csv`（正・本題） | `b2e68465360a0ce96f88603cd10cd24811aa81543a4c6d2ca0bd025b85b58dde` |
| `cells_dep_pert.csv`（正・答え合わせ） | `f57e1a800bc3d2a9e373591af58f8f68e44ac3e68a88c797455a6fbafc5d0eb8` |
| `ledger.jsonl`（正・本題） | `7ca9d17e1aab11b6a964a5d5e21753d477c8e9b8792ef5c71294aea0b7715f20` |
| `ledger.jsonl`（正・答え合わせ） | `424a9fd6742c4a4843a4bd386fe22c96d0ac379f445fb6bc6209a549f6de2668` |
| `cells_main.csv`（検算・本題） | `5d4790f351221114b6af42e727918c966ae22dc771eb52697e81165c6e1ca605` |
| `cells_check.csv`（検算・答え合わせ） | `55cec37acb8a124845cd126d1880790a2941009c908af1652e95d62d05c81c0e` |
| `production_primary_6_2.zip` | `3d28c373d38083c16bb18a4a475910eac00a9fec1b34a2bc448bcdc36914266b` |
| `production_checker_6_2.zip` | `e7d1dea30466e9be30a1a18da12194b92074a27da57605221d1148b558092e76` |

二つの zip は、研究 PC の `~/ダウンロード/` にある。Judge から受け取ったら、封をした控えを開けて突き合わせる。
