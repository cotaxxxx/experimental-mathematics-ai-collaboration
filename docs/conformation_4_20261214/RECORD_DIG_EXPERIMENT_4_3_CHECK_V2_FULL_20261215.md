# Dig 実行報告：4-3 検算の束 Muse v2 本番

日付：2026-12-15（Asia/Tokyo）。実行担当：Dig（ChatGPT、研究 PC 操作）。
対象：Judge から受領した `4-3検算の束v2.zip`。
依頼：この会話の「4-3 検算の束（Muse v2）の本番（2026-12-15）」。
監査：[CHAT_AUDIT_MUSE_EXPERIMENT_4_3_CHECK_V2_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/conformation_4_20261214/CHAT_AUDIT_MUSE_EXPERIMENT_4_3_CHECK_V2_20261215.md)（取得した blob SHA：`841c72f2f306e2194727a0f1c06a10c03708de32`）。

## 結果

**完了。試験 16 件がすべて合格し、本題 main・答え合わせ check は各 1 回、いずれも終了コード 0。**
完了時刻は **2026-12-15T14:27:55.209043+09:00**。R に関する単調性違反、空の区間共通部分、その他の例外による停止はなかった。

指定 ZIP の一致を確認して新しい空のフォルダへ展開した。隔離内の `sha256sum --check SHA256SUMS.txt` は **7/7 OK、終了コード 0**。実行後も ZIP と展開した全 8 ファイル（7 対象と SHA256SUMS.txt）のバイトは実行前と同じ。

v1 は実行していない。試験・本番の再試行、新しい依存部品の導入、push、Astra への共有は行っていない。

## 入力と環境

- 入力 ZIP：17,883 bytes。
- 期待値・実測値：`0bf066c564b87ea0d9993f213a23c3aa9de0e813c9e2f58bb119e7e91b9a6968`。
- 研究 PC：daybreak-works。
- Python：**3.12.16**。完全な表示：`3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]`。
- 使用環境：Python 標準ライブラリのみ。GeoEnclosure、python-flint、FLINT は使用していない。
- Python 配置：`/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu`。
- 隔離：`bwrap --unshare-all --die-with-parent --new-session --cap-drop ALL`。ホストと別のネットワーク名前空間で、インターフェースは `lo` のみ。
- ソース、Python 実行環境、`/usr`、隔離のルートは読み取り専用。書き込み可能なホストの場所は `/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o/work` のみ。`/tmp` は同フォルダの `tmp` に対応する。
- 全段で `PYTHONDONTWRITEBYTECODE=1`。試験、本題、答え合わせはそれぞれ別の Python プロセス。
- 研究 PC の共有ロックと、排他的に作成した開始マーカーで重複実行を防いだ。

## 実行結果と時間

時間は bwrap 起動から対象プロセス終了までの壁時計時間。solver 内部時間はプログラム自身が出力した値。

| 段階・模型 | 開始 JST | 終了 JST | 壁時計時間（秒） | solver 内部（秒） | 終了コード | CSV 行数（見出し込み） | CSV bytes |
|---|---|---|---:|---:|---:|---:|---:|
| tests.py（16 件） | 2026-12-15T14:27:11.492400+09:00 | 2026-12-15T14:27:13.758833+09:00 | 2.266400 | — | 0 | — | — |
| main | 2026-12-15T14:27:13.761437+09:00 | 2026-12-15T14:27:33.717514+09:00 | 19.956030 | 19.92 | 0 | 4,097 | 73,191 |
| check | 2026-12-15T14:27:33.720234+09:00 | 2026-12-15T14:27:55.206145+09:00 | 21.485867 | 21.45 | 0 | 4,097 | 73,547 |

各 CSV は 4,096 データ行と見出し 1 行。列は `i,j,status,N,reason`。

実行した本番の引数（隔離内）：

```text
PYTHONDONTWRITEBYTECODE=1 /runtime/bin/python3.12 tests.py
PYTHONDONTWRITEBYTECODE=1 /runtime/bin/python3.12 solver.py --model main --out /work/Judge/cells_main.csv
PYTHONDONTWRITEBYTECODE=1 /runtime/bin/python3.12 solver.py --model check --out /work/Judge/cells_check.csv
```

tests.py の完了表示：`all 16 tests passed`。同梱試験に含まれる小さい試し以外の試しは追加していない。solver の通常の集計・時間は stderr に出るため、標準出力・標準エラーをともに原本ログとして保存した。

## CSV の SHA-256

| 原本ファイル | SHA-256 |
|---|---|
| cells_main.csv | `3345fc43d3f9a3130e94c7e4b49fb61eea8207f1d2e62b631cb9a6688c7344d8` |
| cells_check.csv | `c4443ee7b01e5681028062647d87357a61229f1b215d96ffe2c4fd68555969c0` |

## Judge への成果物

出力 ZIP：`stepped-well-4-3-check-v2-full-output-20261215.zip`（20,234 bytes）。

SHA-256：`db20b3036b7b5d2875828ddf2e01d3354c1d62777e815f68c3e7d33512d2cdaf`。

ZIP 内は `cells_main.csv`、`cells_check.csv`、両 CSV の `SHA256SUMS.txt`。ZIP の CRC と各メンバーの原本とのバイト一致を研究 PC で確認し、転送後にも ZIP 全体と各 CSV の SHA-256・バイト数・行数を照合した。

個別に渡す CSV の名前は `muse_4_3_v2_cells_main.csv` と `muse_4_3_v2_cells_check.csv`。原本から名前だけを変えたコピーで、バイトと SHA-256 は上表と同じ。

正の束 4-3 の完了記録（2026-12-15 13:00:45 JST、終了コード 0）を確認済み。今回の依頼に従い、CSV そのものを Judge に渡す。

## 研究 PC の保存場所

- 実行ルート：`/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o`
- 原本 CSV と SHA256SUMS.txt：`/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o/work/Judge`
- 配布 ZIP：`/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o/delivery/stepped-well-4-3-check-v2-full-output-20261215.zip`
- この報告：`/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o/delivery/RECORD_DIG_EXPERIMENT_4_3_CHECK_V2_FULL_20261215.md`
- 実行結果：`/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o/execution-results.json`
- 各段の引数・標準出力・標準エラー・開始終了記録：`/home/daybreak/STEPPED_WELL_4_3_MUSE_V2_20261215_lbldnw7o/logs/`
- 開始／完了マーカー：`/home/daybreak/DIG_REQUESTS/EXPERIMENT_4_3_20261215/MUSE_V2_FULL_STARTED.json`、`MUSE_V2_FULL_COMPLETED.json`

Judge フォルダの権限は **0700**、原本 CSV は **0600**。原本は保管したまま、成果物をコピーした。

## 実行記録のハッシュ

| 記録 | SHA-256 |
|---|---|
| 実行管理台本 controller.py | `c9a0c9278c3838846918e317c6ce4f8009499b6b68857bd9c196e611cd20b6da` |
| tests.stdout | `aee7e21912156e298995dcb77741ae6ee589938982ab379442cf11d6a3f5d6b6` |
| tests.stderr | `c363638b2014cd06010dee24fb9d9432d3045089125445e2721de3ca949f4657` |
| full-main.stderr | `72a1047dff8934574e8110188c961d7f927a28666477943f1673bdc937299a3d` |
| full-check.stderr | `5edc5c7ee28b141067c17e07eb5f530898cebb3f71b138e01d9ca18cbcfa2a5d` |

実行管理プロセスも終了コード 0。計算結果の解釈・正の束との突き合わせ・採否は、この実行報告の対象外。証拠の格は束の定義どおり DIAGNOSTIC_ONLY。
