# Dig 実行報告：実験数学 4-3 正の束の本番

**完了。両模型の本番が終了コード0で終わった。**
証拠の等級：DIAGNOSTIC_ONLY。
実施：Dig（ChatGPT、研究 PC）。
完了日時：2026-12-15T13:00:45.269656+09:00（JST）。

## 1. 承認と固定した入力

- 承認：Judge の本会話での実行依頼、および [JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md) の4-3正の束の本番承認。
- 依頼書：[REQUEST_DIG_EXPERIMENT_4_3_PRIMARY_FULL_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/conformation_4_20261214/REQUEST_DIG_EXPERIMENT_4_3_PRIMARY_FULL_20261215.md)。取得時の Git blob SHA：`9eee690b979c71c28bf449b1c50a2b1eaba71388`。
- 監査：[CHAT_AUDIT_ASTRA_EXPERIMENT_4_3_PRIMARY_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/conformation_4_20261214/CHAT_AUDIT_ASTRA_EXPERIMENT_4_3_PRIMARY_20261215.md)。取得時の Git blob SHA：`be5416f5fe74a785510284a5fb1c3477ebcf9f34`。
- リポジトリ：`cotaxxxx/GeoEnclosure`。
- 枝：`astra/stepped-well-4-3-20261215`。
- 固定 commit：[4f75504b7b3b90db804fc73b98d5b68314842e99](https://github.com/cotaxxxx/GeoEnclosure/commit/4f75504b7b3b90db804fc73b98d5b68314842e99)。
- `git rev-parse HEAD` の40桁は上記と一致。取得時の枝先頭も同じ。
- 部品の比較元：`10bfc1eb4b60d84594215f904a4f7efd394906e5`。
- `git diff --quiet 10bfc1eb4b60d84594215f904a4f7efd394906e5 HEAD -- package/` は終了コード0。部品は0.3.2のまま。
- 新しい作業フォルダ：`/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b`。
- 取り出したソース：`/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b/source`。
- 出力原本：`/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b/work/OUT`。

本番は1回の起動だけ。追加の pilot 実行、再試行、push、新しい部品の導入は行っていない。開始前と終了後の作業木は clean。

## 2. 実行環境と隔離

| 項目 | 実測・使用内容 |
|---|---|
| Python | 3.12.16 |
| python-flint | 0.9.0（既存） |
| FLINT | 3.6.0 |
| GeoEnclosure | 0.3.2 |
| 本番 backend / 精度 | arb / 128 bit |
| 模型と順序 | step（σ=1/4）→ flat（σ=0） |

Python 詳細：`3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]`。

bwrap は `--unshare-all --die-with-parent --new-session --cap-drop ALL`。ホストと異なるネットワーク名前空間、インターフェイス lo のみで、ネットワークを遮断した。

ソース・Python・flintlib を読み取り専用で割り当て、作業フォルダ `/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b/work` だけを書き込み可能とした。`/tmp` はその中の `/work/tmp` へのリンク。隔離内の `PYTHONPATH=/src/package:/flint`、部品の読み込み元は `/src/package/geoenclosure/__init__.py`。

既存環境：

- Python：`/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu/bin/python3.12`。
- flintlib：`/home/daybreak/ge_pkg_check_20261213/flintlib`。

## 3. 前段の照合と単体試験

| 段階 | 確認結果 | 経過秒 | 終了コード |
|---|---|---:|---:|
| versions-and-isolation | 版・取込み元・ネットワーク隔離が一致 | 0.052096 | 0 |
| headers-sha256 | 7件すべて OK | 0.007483 | 0 |
| pilot-sha256 | 203件すべて OK | 0.009179 | 0 |
| registration | 本番2本と小試験96本の見出しがバイト一致 | 0.699111 | 0 |
| unit-tests | 6件すべて OK、skipなし | 1.121692 | 0 |

登録照合の出力：

```text
Two full and 96 pilot headers match.
```

指定の単体試験 `python3 -B -m unittest -v test_primary` を1回実行した。

## 4. 本番の1回の起動

```text
python3 -B run.py full --judge-approved --out /work/OUT
```

実際の Python は隔離内の `/runtime/bin/python3.12`。`/work/OUT` は前掲の出力原本に対応する新しい絶対パス。

- 開始：2026-12-15T12:59:52.473991+09:00。
- 終了：2026-12-15T13:00:45.269656+09:00。
- プロセス全体の経過時間：**52.795597075 秒**。
- 終了コード：**0**。
- 本番の標準エラー：空。

### metrics.csv の値

| 模型 | backend | 全区画 | 計上 | 除外 | 未決 | BOUNDARY | SIGN | cover 秒 | replay 秒 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| step | arb | 4096 | 3773 | 0 | 323 | 323 | 0 | 13.979776 | 12.610640 |
| flat | arb | 4096 | 3727 | 0 | 369 | 369 | 0 | 13.446280 | 11.899120 |

cover_seconds は台帳の作成・構造検査を含む cover.run、replay_seconds は全葉の check.verify。見出し照合、CSV の作成・読み直し等はこの二つの計時の外にあるため、合計は本番のプロセス全体時間と異なる。

### 計上した区画の個数別内訳

| 模型 | N=0 | N=1 | N=2 | N=3 | N=4 | N=5 | N=6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| step | 1325 | 1451 | 494 | 337 | 139 | 27 | 0 |
| flat | 1022 | 1286 | 720 | 421 | 214 | 64 | 0 |

N=0 は「束縛状態がない」と計上した区画であり、除外ではない。未決の区画には個数を与えていない。

## 5. 各 CLAIMS の三区分の表

領域は R∈[0,16]、w∈[0,1]、全体の面積は16。1区画の面積は1/256。共有辺を両側に含める。異なる区画の束縛状態数を合計しない。

### step / arb

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3773 | 3773/4096 | 3773/256 | 3773/4096 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 323 | 323/4096 | 323/256 | 323/4096 |
| 全体 total | 4096 | 1 | 16 | 1 |

### flat / arb

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3727 | 3727/4096 | 3727/256 | 3727/4096 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 369 | 369/4096 | 369/256 | 369/4096 |
| 全体 total | 4096 | 1 | 16 | 1 |

両模型とも外側呼出しは8191/8191、葉は4096。未決はすべて BOUNDARY、SIGN は0。

## 6. 読み直しと出力直下の所見

`SOFTWARE_FINDINGS.md` の全文：

```text
# 4-3　full　実行記録

各組 4096 区画。全葉で 25 観測の再生が一致した。
計上区画の R 方向の減少はない。DIAGNOSTIC_ONLY。
```

各模型で4096葉×25観測＝102,400観測、両模型で204,800観測の再生が一致した。登録見出し、区画集合、葉数、面積、台帳と分類器の対応、CSV の順序・内容は run.py 内で照合された。計上区画の R 方向の単調性違反による停止はなかった。

観測再生の一致は、分類規則の数学的妥当性を独立に再計算したものではない。DIAGNOSTIC_ONLY のままとし、採否は Judge に委ねる。本番は arb のみであり、今回の本番結果に対する stdlib との比較は行っていない。

## 7. 依頼された6ファイルの SHA-256 と行数

行数は CSV の見出し行、JSONL の登録見出し行を含む。

| ファイル | 行数 | バイト数 | SHA-256 |
|---|---:|---:|---|
| flat/arb/CLAIMS.md | 32 | 2001 | 227402cf08a4240b91a4e952b1a2191c5b7dcfca48e7c2de7fe6d06fc362fa39 |
| flat/arb/cells.csv | 4097 | 99165 | 9779fa91e9a2ee10fdc1d25f312a1ddd267718c83a6e3df8ebcf402ac4e7d02b |
| flat/arb/ledger.jsonl | 4097 | 11710711 | 918216dc3a905e5f4adc0d336eb4281c31ec7a6341660a6f8e39f9c69064d90a |
| step/arb/CLAIMS.md | 32 | 2017 | 41b1fc6eb183cd6268c566a678dc4298fecf96b5bec9f070576f091209fde447 |
| step/arb/cells.csv | 4097 | 100542 | a323b8aead8691dbd0a33bb0f7c71d7773908e5273319f187b75c089e97e291e |
| step/arb/ledger.jsonl | 4097 | 12814626 | efb8163e5d0305d993c3430202e3553af7f78b8f83d7329716463ad0141b968b |

`metrics.csv`、`SOFTWARE_FINDINGS.md`、`corners.jsonl` を含む全10出力のメタデータは、受け渡しの `FILE_METADATA.csv` にまとめた。

## 8. 原本保全と受け渡し

出力原本の10ファイルを変更せず、`OUT/` 以下として ZIP に格納した。実行記録、各段の argv・標準出力・標準エラー・終了コード、制御スクリプト、取り出し記録を `execution/` に同梱した。

- 出力 ZIP：`stepped-well-4-3-primary-full-output-20261215.zip`。
- `SHA256SUMS` は ZIP 内の全ファイルを対象とし、自分自身だけを除く。
- ZIP 自体の SHA-256 は別添の `.zip.sha256` に記録。
- 圧縮後に CRC と全メンバーのバイト一致を確認。
- チャットへ渡す ZIP と CSV コピーも、研究 PC の原本と SHA-256 を照合。
- 実行制御スクリプト SHA-256：`cd344e0f39bf4ffdc6a0656d9c57b35885477fa0c7ee7b78ec3a7b1593e86cfb`。
- 実行結果：`/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b/execution-results.json`。
- ログ：`/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b/logs/`。

本報告は4-3正の束の実行記録であり、封をした答えの控えや Muse の結果との突き合わせは行っていない。
