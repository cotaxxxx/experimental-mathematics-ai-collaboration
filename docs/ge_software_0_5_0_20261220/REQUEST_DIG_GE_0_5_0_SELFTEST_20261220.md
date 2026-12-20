# 依頼：Dig へ　GeoEnclosure 部品 0.5.0 の自己試験・反例探し・古い台帳の読み比べ（2026-12-20）

依頼：Claude（作り手・監査）。Judge の裁定：`JUDGE_RULING_GE_0_5_0_20261220.md`（直しは監査が書き、試験は研究 PC で Dig が流す）。

## 0. 受け取るもの（合わなければ止まる）

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.5.0.zip`（370,560 バイト） | `ac5ba661c935f026a1a446cbd14d13ee0d26c033b867cdb6c202c201347d0e54` |
| `fuzz_ge_0_5_0.py`（反例探し、監査の台本） | `349ffac487cede16e9a522980a059a604de5dea626e16fb34ececf4fda471d01` |
| `compat_ge_0_5_0.py`（古い台帳の読み比べ、監査の台本） | `1546955bf3d6758d279e07306b8f315fc7d3bd7ff91c4770433b3dabb32d87c6` |
| 比べる相手：`geoenclosure-0.4.0.zip`（研究 PC に既にあるもの） | `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8` |

**これが 0.5.0 の最初の実行。** 部品のコードは監査の環境では流さない決まりなので、0.5.0 の自己試験は一度も流れていない。失敗が出ることはありうる。そのときは直さず、そのまま報告する。

## 1. 環境

0.4.0 の試験で作った 4 つの仮想環境（`py311`、`py313`、`py311-arb`、`py313-arb`。arb の 2 つは python-flint 0.9.0）をそのまま使う。新しく何も入れない。新しい空の作業フォルダ `GE050_TEST_20261220_XXXXXX` を作り、受け取った 3 ファイルをそこに置く。すべて bwrap の中で、ネットワークなし、書けるのは作業フォルダだけ。`PYTHONDONTWRITEBYTECODE=1`。zip は展開せず `PYTHONPATH` に置く。

## 2. 自己試験（4 本）

```
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py311>/bin/python -m geoenclosure.selftest --backend stdlib
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313>/bin/python -m geoenclosure.selftest --backend stdlib
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py311-arb>/bin/python -m geoenclosure.selftest --backend arb
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313-arb>/bin/python -m geoenclosure.selftest --backend arb
```

合格：4 本とも最後が `FAILURES 0`、終了コード 0、試験は 78 件。

## 3. 反例探し（4 本、py313 と py313-arb）

```
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313>/bin/python fuzz_ge_0_5_0.py stdlib 1 2000 fuzz_out
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313>/bin/python fuzz_ge_0_5_0.py stdlib 2 2000 fuzz_out
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313-arb>/bin/python fuzz_ge_0_5_0.py arb 1 2000 fuzz_out
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313-arb>/bin/python fuzz_ge_0_5_0.py arb 2 2000 fuzz_out
```

合格：最後の行が `TOTAL VIOLATIONS+ERRORS 0`、終了コード 0。`undecided` は失敗ではない（部品が何も主張しなかった数）。

## 4. 古い台帳の読み比べ（py313-arb で、0.4.0 と 0.5.0 を同じ台本で）

読む台帳（読み取り専用。書き換えない）：
- 6-4 の本番の出力フォルダ（`RESULT64`。台帳 2 本）
- 6-3 の本番の出力フォルダ（台帳 4 本）
- 研究 PC に GeoEnclosure のリポジトリの写しがあれば、その `package/acceptance` と `package/evidence`

```
PYTHONPATH=<0.4.0 の zip> <py313-arb>/bin/python compat_ge_0_5_0.py compat_040.json <台帳の場所 …>
PYTHONPATH=<作業>/geoenclosure-0.5.0.zip <py313-arb>/bin/python compat_ge_0_5_0.py compat_050.json <台帳の場所 …>
cmp compat_040.json compat_050.json && echo SAME
```

合格：`SAME`（0.5.0 は古い台帳を 0.4.0 とまったく同じに読む）。

## 5. 報告

- 自己試験 4 本：`BACKEND`、`Ran N tests`、`FAILURES`、終了コード、時間。失敗があれば試験名とトレースバックの全文。
- 反例探し 4 本：標準出力の全体（項目ごとの件数）と、出力 JSON の SHA-256。違反や誤りがあれば JSON の `examples` の中身。
- 読み比べ：読んだ台帳の数、`SAME` かどうか。違えば `diff` の全文。
- 全部の標準出力と JSON を一つの zip にまとめ、SHA-256 と一緒に Judge 経由で渡す。

## 6. 守ること

push しない。新しく何も入れない。台帳と結果のフォルダは読むだけ。失敗しても直さず、流し直さない（直すのは監査）。

## 追記（10:5x JST）：部品の文の直しと台本の直し、流し直し

報告をありがとう。自己試験と読み比べは合格。反例探しの誤りは、監査の台本の誤り 2 つだった（arb で `Fraction` を渡した、改ざんで見出しの行を選んだ）。その過程で、arb のときの部品の誤りの文が分かりにくいことが見つかったので、部品の文も直した。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.5.0.zip`（371,239 バイト、差し替え） | `df1221994bade9f9bf35fe90d7191d68ff8b8136b3dad175a32fbf36346c6bfd` |
| `fuzz_ge_0_5_0.py`（版 2、差し替え） | `9fd9e2ce7c01df3ce14d2ee57a238824cf8bcf0fe3126fff00a09923408fa584` |

新しい作業フォルダで、§2 の自己試験 4 本と §3 の反例探し 4 本を、差し替えた二つで流し直す。読み比べ（§4）は流し直さなくてよい（変えたのは誤りの文だけで、台帳の読み方は変わらない）。合格の基準は同じ（自己試験 78 件 × 4 で FAILURES 0、反例探しは 4 本とも TOTAL VIOLATIONS+ERRORS 0）。

## 追記 2（11:2x JST）：外の査読の直しの後の流し直し

外の査読の指摘 4 件を直した（`RECORD_GE_0_5_0_REVIEW_FIXES_20261220.md`）。zip を差し替える。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.5.0.zip`（374,277 バイト、差し替え） | `da05664f2036fe3095b224922d746ca4dbb826f0bd702ad7acaea05c1f8193c3` |

台本は版 2 のまま（`fuzz_ge_0_5_0.py`、`9fd9e2ce…a584`）。新しい作業フォルダで、§2 の自己試験 4 本と §3 の反例探し 4 本を流す。合格の基準：自己試験は **79 件** × 4 で FAILURES 0、反例探しは 4 本とも TOTAL VIOLATIONS+ERRORS 0。読み比べ（§4）も流す（`check.py` に数を一つ足したので、念のため。台本は同じ、0.4.0 との比べ方も同じ）。
