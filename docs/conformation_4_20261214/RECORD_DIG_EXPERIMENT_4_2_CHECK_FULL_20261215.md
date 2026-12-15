# Dig 実行報告：実験数学 4-2 検算の束（Muse v1）の本番

状態：完了。指定の人工試験と両模型の本番はすべて終了コード0。
証拠の格：DIAGNOSTIC_ONLY。
実施：Dig（ChatGPT、研究 PC）。
本番完了日時：2026-12-15T12:49:33.888187+09:00（JST）。

本報告には区画の分類内訳を記載しない。CSV の同一性、行数、時間、終了コード、人工試験の結果、および保存・隔離の記録を示す。

## 1. 依頼と受領した束

- 依頼：[REQUEST_DIG_EXPERIMENT_4_2_CHECK_FULL_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/conformation_4_20261214/REQUEST_DIG_EXPERIMENT_4_2_CHECK_FULL_20261215.md) と Judge が本会話へ再掲した同依頼。
- 監査：[CHAT_AUDIT_MUSE_EXPERIMENT_4_2_CHECK_V1_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/conformation_4_20261214/CHAT_AUDIT_MUSE_EXPERIMENT_4_2_CHECK_V1_20261215.md)。
- Judge 添付の入力 ZIP：`4-2検算の束.zip`。
- 大きさ：12,354 bytes。
- 指定 SHA-256 と、受領時・研究 PC 転送後・実行後の SHA-256 が一致。

```text
cf477ad6cc587e9c8893d1bfed80cb1fa18971b50d495221fb7a5f18e55fa6dd
```

新しい作業フォルダ：

```text
/home/daybreak/ENTANGLEMENT_4_2_MUSE_V1_20261215_ztgxi_hs
```

展開先：

```text
/home/daybreak/ENTANGLEMENT_4_2_MUSE_V1_20261215_ztgxi_hs/extracted/qubit-4-2-check
```

`sha256sum --check SHA256SUMS.txt` は7件すべて OK、終了コード0。manifest の SHA-256 は `bb74eb2c8f2c978895029a11317ded081615c0cbf97c168cddea751e812e7f75`。

入力 ZIP に絶対パス・親ディレクトリ参照・シンボリックリンク・重複エントリはなく、元の束を変更せずに展開した。実行前後の全ソースファイルのハッシュも一致。

## 2. 実行環境と隔離

- Python：3.12.16。
- 詳細：`3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]`。
- 依存：Python 標準ライブラリのみ。新しい部品の導入なし。
- Python の既存配置：`/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu/bin/python3.12`。
- bwrap：`--unshare-all --die-with-parent --new-session --cap-drop ALL`。
- ソースと Python は読み取り専用。書き込み先は作業フォルダ `/home/daybreak/ENTANGLEMENT_4_2_MUSE_V1_20261215_ztgxi_hs/work`。
- 一時領域 `/tmp` は `/work/tmp` へのリンクとし、書き込みを同じ作業フォルダ内に収めた。
- ホストとネットワーク名前空間が異なることを確認。隔離内のインターフェイスは `lo` のみ。
- `PYTHONDONTWRITEBYTECODE=1`。最適化オプションは使わず、assert は有効。
- 研究 PC の共通ロックを取得し、人工試験 → main → check の順に実行した。

## 3. 人工試験

実行は1回。

```text
PYTHONDONTWRITEBYTECODE=1 python3 tests.py
```

| 試験 | 結果 | 経過秒 | 終了コード |
|---|---|---:|---:|
| tests.py | all 10 tests passed | 2.824837 | 0 |

`tests.py` に含まれる main/check 各24区画の CLI trial も、この1回の試験の中で実行された。追加の trial は行っていない。標準エラーは空。

## 4. 本番

本番は各模型1回ずつ。main が終了コード0で終わった後に check を開始した。

```text
PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model main --cells all --out /work/Judge/cells_main.csv
PYTHONDONTWRITEBYTECODE=1 python3 solver.py --model check --cells all --out /work/Judge/cells_check.csv
```

`python3` の実体は隔離内の `/runtime/bin/python3.12`。

| 模型 | 開始（JST） | 終了（JST） | プロセス全体の経過秒 | solver 内部の計時秒 | 終了コード |
|---|---|---|---:|---:|---:|
| main | 2026-12-15T12:48:32.976863+09:00 | 2026-12-15T12:49:01.150275+09:00 | 28.173360 | 28.141 | 0 |
| check | 2026-12-15T12:49:01.152927+09:00 | 2026-12-15T12:49:33.885542+09:00 | 32.732567 | 32.700 | 0 |

二つの計時は範囲が異なる。プロセス全体の経過秒には起動・式の構築・CSV 出力等も含み、solver 内部の計時は区画を処理するループを測る。

両模型とも標準エラーは空。SEP と負の小行列式の矛盾、空の区間共通部分、その他の例外による停止は発生しなかった。再試行はしていない。

## 5. CSV の SHA-256 と行数

| ファイル | 行数（見出し込み） | データ行数 | バイト数 | SHA-256 |
|---|---:|---:|---:|---|
| cells_main.csv | 4097 | 4096 | 82522 | 70b4e04a7d9c40645602ff86e9b94aeecc2dd907897306ee1c38309976a77c7e |
| cells_check.csv | 4097 | 4096 | 82276 | 8f8d79ad3c2e420457b0a498e21de5d3cdea917036c6fd2e7e46cffebed7a81f |

両 CSV の列は `i,j,status,class,reason`。この報告では分類列の集計を行っていない。

## 6. Judge 向け保存と受け渡し

研究 PC の保存フォルダ（権限0700）：

```text
/home/daybreak/ENTANGLEMENT_4_2_MUSE_V1_20261215_ztgxi_hs/work/Judge
```

このフォルダ内の `cells_main.csv` と `cells_check.csv` は権限0600。ハッシュ一覧 `SHA256SUMS.txt` も同じ場所に保存した。

正の束は、既存の完了記録により 2026-12-15 10:15:05 JST に完了済み。正の束の依頼書の項目5に従い、今回の検算 CSV は Judge に引き渡せる。正の束を再実行していない。

正の束の既存記録：

```text
/home/daybreak/ENTANGLEMENT_4_2_PRIMARY_20261215_9fuiipoo/delivery/RECORD_DIG_EXPERIMENT_4_2_PRIMARY_FULL_20261215.md
```

受け渡し用 ZIP には原名の CSV 2本とその SHA256SUMS.txt を格納し、圧縮後に全メンバーが原本とバイト一致することを確認した。チャット用の CSV コピー名は `muse_4_2_cells_main.csv` と `muse_4_2_cells_check.csv` とし、内容のバイト列は原本と同じ。

Astra への送信、GitHub への push は行っていない。

引渡し ZIP：`entanglement-4-2-check-full-output-20261215.zip`（20,522 bytes）。SHA-256：

```text
336c9c4f9adda4a4fd8ad850d508b50b6403fcafd24e5fd847c411137791ca25
```

## 7. 記録

- 実行結果：`/home/daybreak/ENTANGLEMENT_4_2_MUSE_V1_20261215_ztgxi_hs/execution-results.json`。
- 各段の引数・開始終了日時・経過時間・終了コード：`/home/daybreak/ENTANGLEMENT_4_2_MUSE_V1_20261215_ztgxi_hs/logs/`。
- 分類に関する数字を含む標準出力は研究 PC の実行ログに保存し、本報告へ転載していない。
- 実行制御スクリプトの SHA-256：`ab637f825d21e7e2b55176176767c60a1b5a756d86e0776c25d80135d49a2777`。

| 段 | 標準出力 SHA-256 | 標準エラー bytes | 終了コード |
|---|---|---:|---:|
| versions-and-isolation | 93bffd36b1696c2fdcdca4459b9df68e1fc51c8459f9d277e35e6a611a0adf83 | 0 | 0 |
| sha256sum | c9be6a6c1665d3c9f8ccec44a0ad4dd0f1dece93b1b576f90ecfbbbac21dbfe2 | 0 | 0 |
| tests | 557f588e774312ce691dedf0e9e869166d42d1cd61f95c6c198a801f3f7c1853 | 0 | 0 |
| full-main | 7e1137c49e6983a9551ee2a2daf3f5086f055343e6980c49fe29e55108614b30 | 0 | 0 |
| full-check | d318d0bc9133f30c2ea2496f70f5faf32ad0ea73ae5ead48f1b5e740042b76a6 | 0 | 0 |

実験の結果の採否や数学的な主張の格は変更していない。
