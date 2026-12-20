# 記録：実験数学 6-5 本番のハッシュ（2026-12-20）

記録：Claude（監査）。Dig の報告を写したもの。中身は開けていない（両方の本番が終わるまで、監査も開けない）。

## 正の束（Gemini v2.1、深さ 3、arb 128 ビット、20 並列）

依頼 `REQUEST_DIG_EXPERIMENT_6_5_PRIMARY_TRIAL_AND_FULL_20261220.md`。研究 PC の作業フォルダ `EXP65P_20261220_lTS69X`。Python 3.13.18。照合（zip・SHA256SUMS 6 件・model・部品・台本）すべて PASS、Arb selftest FAILURES 0。

- 試し（15:42:34〜15:42:43、9 秒）：本題 13/24、答え合わせ 9/24。unruled 0、TOO_MANY 0、深さ 3、arb。関門 PASS。
- 本番：本題 15:42:43〜15:47:53（310 秒）、答え合わせ 15:47:53〜15:58:04（611 秒）。終了コード 0。
- 全確定葉の再生（`verify_all_6_5.py`）：2 模型とも `PASS unruled=0 replayed_all=True`。

| ファイル | 行数 | SHA-256 |
|---|---:|---|
| `cells_main.csv` | 4,097 | `33fa131b3312718559adff2dcdc84a8bb510a20b37aaa9f22bcec864b03eb146` |
| `cells_check.csv` | 4,097 | `9013261a3ae6879328db1ae03ea193012a1cb55b6c1c4663dbf516c306266d18` |
| `full_main_ledger/ledger.jsonl` | 16,212 | `d0ccba53ec26b574decf0051b6ff963663f2c5e3c237cd31a9d409b8db5d29e5` |
| `full_check_ledger/ledger.jsonl` | 27,332 | `f5e2a1e440259e85c4566beeef4ca50c42fdf9e1684e1121a5f8cf5b01e3de64` |
| `run_main.log` | 28 | `0b585288449d36d9bbf4c24840eda996c2024936465cd140cc3c7752e493bdb2` |
| `run_check.log` | 28 | `965a0fe2db07b943cd768bbc2b3ce1cdabeec06e07f21e7b482c6ad80e9ae39d` |

- 台帳の見出しの SHA-256：本題 `1e69da6506893cbdc7b732a4d9a0d2eba14f8553609684099b92e8e2339c7c4c`、答え合わせ `2e4507b7c3202062472cc219487165785fe627a44e856cf53df88f2c2f325ad8`。
- 引き渡しの zip `production_primary_6_5.zip`：5,319,047 B、SHA-256 `77e7a5504169d7925c477210b977c812b5eba67eac0c0ecb8c137f78719cc083`。

## 検算の束（Muse v2）

依頼 `REQUEST_DIG_EXPERIMENT_6_5_CHECK_FULL_20261220.md`。照合 7 件 PASS、試験 562 件 PASS、試しの再現（cmp 2 つ same）PASS。

- 本番：本題 16:25:06〜16:32:51（465 秒）、答え合わせ 16:32:51〜16:47:05（854 秒）。20 並列。終了コード 0。

| ファイル | 行数 | SHA-256 |
|---|---:|---|
| `cells_main.csv` | 4,097 | `ae94e594873de2bfa717e41bb0138b5261b7430e1459baa80079b350fc7569e0` |
| `cells_check.csv` | 4,097 | `136be2520ccaeb62e70f44802a7387d7af2fae826e8707751822778136bc0311` |
| `run_main.log` | 1 | `37f9c21b5e1e9eeaa7bd6a30d7fbdcfcd3ed395b3e8672b0b1fa187994baa7a2` |
| `run_check.log` | 1 | `c0908b63dfbecc8d5ae8aab385c7454bd34df2de56683b2cdccbbceb0d2fea04` |

- 引き渡しの zip `production_check_6_5.zip`：19,190 B、SHA-256 `6d2a29ca4bfe06101cf630869cc16ac7fdbfdcc27734d027be25dcc90739de98`。
- 2026-12-20 17:20 JST、Judge が CSV 2 本と log 2 本を監査に渡した（開封）。4 本の SHA-256 は上の表と一致。
