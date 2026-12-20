# Dig への依頼：One_Wave の解の枝の数を GE 0.6.0 で数える（研究 PC）

Judge の依頼（12-21 07:17「One_Wave の枝の数を GE で数える件お願いします」）。監査（Claude）が台本を書いた。監査の環境では部品を流さない裁定のため、台本は構文の検査だけ済み。流すのは研究 PC。

## 0. 受け取るもの（合わなければ止まる）

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（0.6.0 の最終、493,702 バイト） | `b6ec8fe10672c962af8aa1131cbd7de2f325cc18704153582f3c3e8829827c0a` |
| `run_one_wave_branches.py`（監査の台本） | `47bee39d2d3e316c134d274f0da526d45d80b374a7b5229a694c682451301a0c` |

## 1. 何をするか

One_Wave の研究ノート（12-21 改訂）§4〜§6・付録 A.1 の一致条件 S(z)² = 2/(1+√(1+q²))（S(z) = sin z / z）の解 z の個数を、q ∈ [1/8, 256] の各点について、q の箱ごとに台帳（形 0.5、覆いつき）で数える。式は f(z; q) = sin(z)² (1+√(1+q²)) − 2z²、走査は z ∈ [1/32, 12]。

台本は次も行う。
- 全葉を再生する `check.verify`。
- 部品と独立の答え合わせ。各こぶ (kπ, (k+1)π) で S² は一山なので、解の個数は 1 + 2 #{k : q_k < q}（q_k = 2a_k√(1+a_k²)、tan a_k = a_k）。
- 各確定葉の中点で、浮動小数点の格子（40,000 刻み）でも数え直す。

見込み（監査の手計算）：折り目は q₁ ≈ 41.369、q₂ ≈ 120.355、q₃ ≈ 238.798。解の個数は [1/8, q₁) で 1、(q₁, q₂) で 3、(q₂, q₃) で 5、(q₃, 256] で 7。未決の箱は 3 つの折り目のまわりの細い帯だけになるはず（幅 1/1024 未満で止める）。

## 2. 流し方

新しい作業フォルダで、2 本を順に（同時に流さない）。ネットワークなし、追加のインストールなし。台本は標準ライブラリと GE 0.6.0 だけを使う。

```
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python -I run_one_wave_branches.py arb out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313>/bin/python -I run_one_wave_branches.py stdlib out
```

`-I` で PYTHONPATH が効かない場合は、`-I` を外して、作業フォルダの外から台本の絶対パスで起動する。1 本が 60 分を超えたら止めて報告する（予算は 6,000 回の分類で頭打ち）。

## 3. 合格

各本で：
- `TOTAL VIOLATIONS 0`（独立の答え合わせとの不一致 0、格子との不一致 0）。
- `replayed_covers` が確定葉の数と同じ。`unruled` 0。
- 例外なく終了（終了コード 0）。

報告すること：解の個数ごとの葉の数と q の範囲、未決の箱の一覧と q の長さの合計、分類の回数、`ledger_sha256`、所要時間、`too_close_to_fold` があればその数。arb と stdlib の結果の違い（未決の帯の幅など）。

## 4. 返すもの

`out/one_wave_branches_arb.json`、`out/one_wave_branches_stdlib.json`、`out/ledger_arb/` と `out/ledger_stdlib/`（`ledger.jsonl`・`CLAIMS.md`）、端末の出力を一つの zip にまとめ、SHA-256 を添える。

## 5. 守ること

コードを変えない。失敗しても無断で流し直さない。push しない。部品と台本は作業フォルダの中だけで使う。
