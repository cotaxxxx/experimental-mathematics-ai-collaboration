# 監査：実験数学 4-2 の結果の突き合わせ（2026-12-15）

監査：Claude（記録の中では chat）。台本 `chat_checks/compare_4_2.py`（SHA-256 `f025b203…6474`、d85a651 でどちらの本番の結果よりも前に commit）。出力 `results_4_2/compare_plus0.json`、`compare_zero1.json`。

## 入力

| | ファイル | SHA-256 |
|---|---|---|
| 正の束（Astra、10:15:05 JST 完了） | `results_4_2/primary_bundle_plus0_cells.csv`（stdlib） | `c4a4ef47…4361` |
| | `results_4_2/primary_bundle_zero1_cells.csv`（stdlib） | `91cee0a3…7d1a` |
| 検算の束（Muse v1、12:49:33 JST 完了） | `results_4_2/check_bundle_main_cells.csv` | `70b4e04a…7c7e` |
| | `results_4_2/check_bundle_check_cells.csv` | `8f8d79ad…a81f` |
| 答えの控え（chat、09:0x に封） | `results_4_2/ANSWER_KEY_4_2_CHECK_MODEL.csv` | `9c796fdd…9925` |

正の束の arb の cells.csv は、Dig の記録（`RECORD_DIG_EXPERIMENT_4_2_PRIMARY_FULL_20261215.md`）で stdlib のものと SHA-256 が同じ（バイトが同じ）。台本の backend の比較には同じファイルを 2 回渡した。

## 結果

| | 本題（N = \|+0⟩⟨+0\|） | 答え合わせ（N = \|01⟩⟨01\|） |
|---|---|---|
| 両方が数えた | 3,938 | 3,943 |
| **食い違い** | **0** | **0** |
| 片方だけが数えた | 0 | 0 |
| 両方未決 | 158 | 153 |
| SEP / ENT / BELL | 925 / 1,630 / 1,383 | 1,278 / 1,513 / 1,152 |
| 正の束の stdlib と arb | 全区画で同じ | 全区画で同じ |
| 答えの控えとの一致 | — | 正の束・検算の束とも全 4,096 区画で一致（言い過ぎ 0、取りこぼし 0） |

- **二つの束は、二つの模型の 4,096 区画すべてで、数えたかどうかも分類も同じ**だった（未決の理由の書き方だけが違う：正の束 DEPTH、検算の束 SIGN）。
- 固定した境の区画（q = 0 の p = 1/3 を含む (21, 0)、p = 1/√2 を含む (45, 0)、角 (0, 63)）は、両模型・両束で未決。
- SEP と負の小行列式が同じ箱で出る矛盾は、どちらの束でも起きなかった。
- 本題では、答え合わせ（白い雑音と |01⟩ の雑音）と比べて SEP の区画が 353 少なく、BELL の区画が 231 多い。

## 判定

正の束（部品 GeoEnclosure 0.3.2、二つの backend）と検算の束（部品を使わない独立の実装）は、全区画で一致した。答え合わせの模型では、どちらも封をした答えとすべての区画で一致した。**4-2 の短報に進んでよい。** 証拠の格は DIAGNOSTIC_ONLY。
