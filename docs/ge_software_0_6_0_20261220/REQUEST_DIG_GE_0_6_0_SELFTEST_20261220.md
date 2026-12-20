# 依頼：Dig へ　GeoEnclosure 部品 0.6.0 の自己試験・反例探し・古い台帳の読み比べ（2026-12-20）

依頼：Claude（作り手・監査）。Judge の裁定：`JUDGE_RULING_GE_0_6_0_20261220.md`（直しは監査が書き、試験は研究 PC で Dig が流す）。設計：`DESIGN_GE_0_6_0_20261220.md`。GeoEnclosure の commit `63970fd`。

## 0. 受け取るもの（合わなければ止まる）

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（460,514 バイト） | `0f2afbf903849bb53f44b1649824c469d1f079d31b0a9771753fb0a34fec28a5` |
| `fuzz_ge_0_6_0_cover.py`（覆いの反例探し、監査の台本） | `a04f354c409ea49bed49bf19eeee880394b34249ad46725b778569ef1077736a` |
| `report_ge_0_6_0.py`（6-5 の台帳の規則の別勘定、監査の台本） | `e9672bc0871b3ab502c4d2c8f601baf2a9ac8727b26526c90f4ae0059afabd43` |
| 研究 PC に既にあるもの：`fuzz_ge_0_5_0.py`（版 2） | `9fd9e2ce7c01df3ce14d2ee57a238824cf8bcf0fe3126fff00a09923408fa584` |
| 研究 PC に既にあるもの：`compat_ge_0_5_0.py` | `1546955bf3d6758d279e07306b8f315fc7d3bd7ff91c4770433b3dabb32d87c6` |
| 研究 PC に既にあるもの：比べる相手 `geoenclosure-0.5.0.zip` | `da05664f…8193c3`（6-5 の本番で使ったもの） |

**これが 0.6.0 の最初の実行。** 部品のコードは監査の環境では流さない決まりなので、0.6.0 の自己試験は一度も流れていない（監査は構文の確かめだけをした）。失敗が出ることはありうる。そのときは直さず、そのまま報告する。

## 1. 環境

0.5.0 の試験で使った 4 つの仮想環境（`py311`、`py313`、`py311-arb`、`py313-arb`。arb の 2 つは python-flint 0.9.0）をそのまま使う。新しく何も入れない。新しい空の作業フォルダ `GE060_TEST_20261220_XXXXXX` を作り、受け取ったファイルをそこに置く。すべて bwrap の中で、ネットワークなし、書けるのは作業フォルダだけ。`PYTHONDONTWRITEBYTECODE=1`。zip は展開せず `PYTHONPATH` に置く。

## 2. 自己試験（4 本）

```
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py311>/bin/python -m geoenclosure.selftest --backend stdlib
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313>/bin/python -m geoenclosure.selftest --backend stdlib
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py311-arb>/bin/python -m geoenclosure.selftest --backend arb
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python -m geoenclosure.selftest --backend arb
```

合格：4 本とも最後が `FAILURES 0`、終了コード 0、試験は 89 件。

## 3. 反例探し

**(a) 0.5.0 の台本を 0.6.0 で（4 本、py313 と py313-arb）。** 0.5.0 からの退行がないことを見る。

```
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313>/bin/python fuzz_ge_0_5_0.py stdlib 1 2000 fuzz_out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313>/bin/python fuzz_ge_0_5_0.py stdlib 2 2000 fuzz_out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python fuzz_ge_0_5_0.py arb 1 2000 fuzz_out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python fuzz_ge_0_5_0.py arb 2 2000 fuzz_out
```

**(b) 覆いの反例探し（4 本）。** 多項式の根を覆いで数え、根の数を Sturm 列（部品と独立の正確な有理数の計算）で照らす。改ざんした覆い（根の小片を符号の小片に、根の小片を消す、隙間、符号の反転、端の不足）が落ちることも見る。

```
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313>/bin/python fuzz_ge_0_6_0_cover.py stdlib 1 300 fuzz060_out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313>/bin/python fuzz_ge_0_6_0_cover.py stdlib 2 300 fuzz060_out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python fuzz_ge_0_6_0_cover.py arb 1 300 fuzz060_out
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python fuzz_ge_0_6_0_cover.py arb 2 300 fuzz060_out
```

合格：(a)(b) とも最後の行が `TOTAL VIOLATIONS+ERRORS 0`、終了コード 0。(b) では `decided_leaves` と `samples` が 0 でないこと、`tamper_rejected` が 0 でないことも見る（何も数えずに合格していないことの確かめ）。時間がかかりすぎる（1 本 30 分を超える）ときは、試行の数を 100 に下げて、そのことを報告に書く。

## 4. 古い台帳の読み比べ（py313-arb で、0.5.0 と 0.6.0 を同じ台本で）

読む台帳（読み取り専用。書き換えない）：6-3 の本番 4 本、6-4 の本番 2 本、6-5 の正の束の本番 2 本（`full_main_ledger`、`full_check_ledger`。形 0.4、0.5.0 で書いたもの）。

```
PYTHONPATH=<0.5.0 の zip> <py313-arb>/bin/python compat_ge_0_5_0.py compat_050.json <台帳の場所 …>
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python compat_ge_0_5_0.py compat_060.json <台帳の場所 …>
cmp compat_050.json compat_060.json && echo SAME
```

合格：`SAME`（0.6.0 は古い台帳を 0.5.0 とまったく同じに読む）。

## 5. 6-5 の台帳の規則の別勘定（py313-arb）

```
PYTHONPATH=<作業>/geoenclosure-0.6.0.zip <py313-arb>/bin/python report_ge_0_6_0.py report_065.json <6-5 の full_main_ledger> <6-5 の full_check_ledger>
```

見込み：本題の `ruled_without_witness` が 1,818（組 (0,0,0,0,0) の w + 1 > 0 の規則で通った葉）。違っても失敗ではない。そのまま報告する。

## 6. 報告

- 自己試験 4 本：`BACKEND`、`Ran N tests`、`FAILURES`、終了コード、時間。失敗があれば試験名とトレースバックの全文。
- 反例探し 8 本：標準出力の全体と、出力 JSON の SHA-256。違反や誤りがあれば JSON の `examples` の中身。
- 読み比べ：読んだ台帳の数、`SAME` かどうか。違えば `diff` の全文。
- 別勘定：`report_065.json` の中身。
- 全部の標準出力と JSON を一つの zip にまとめ、SHA-256 と一緒に Judge 経由で渡す。

## 7. 守ること

push しない。新しく何も入れない。台帳と結果のフォルダは読むだけ。失敗しても直さず、流し直さない（直すのは監査）。

## 追記（20:2x JST）：覆いの開始端・終了端の直しと流し直し

報告をありがとう。原因は部品の側だった。走査の `start` が `["q","-29/7"]` のような 2 進でない定数のとき、arb ではその変換が外向きに丸められ、下端が -29/7 より少し下になる。覆いはちょうど -29/7 から始まっているのに、「覆いの始まり ≤ start の下端」の照合で落ちていた（stdlib は正確なので通った）。直し：`start`・`end` が定数 `["q",r]` か証人の端（`lo`・`hi`・`mid` of `wit`）のときは、正確な有理数で照らす。試験を 1 件足した（90 件）。GeoEnclosure の commit `ec13488`。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（463,388 バイト、差し替え） | `c50362fbbfaa34d0c376731dab2a927c77d93774ccfaafbd6aab48e2e0b337ed` |

新しい作業フォルダで、差し替えた zip で次を流し直す（台本は同じ）。
- §2 の自己試験 4 本。合格：90 件 × 4 で FAILURES 0。
- §3 (b) の覆いの反例探し 4 本。合格：4 本とも `TOTAL VIOLATIONS+ERRORS 0`、arb でも `decided_leaves`・`samples`・`tamper_rejected` が 0 でない。

§3 (a)、§4、§5 は流し直さなくてよい（直したのは覆いの端の照合だけで、形 0.4 以前の読み方と 0.5.0 の台本の範囲は変わらない）。

## 追記 2（20:4x JST）：自己試験の誤りの直しと流し直し

失敗した `test_format_05_exact_ends` は試験の側の誤りだった。走査の終了点を「証人 1 の上端」にするはずが「証人 0（根の窓）の上端」になっていたため、終了点が 3/5 になり、5/7 で終わる覆いは「終了点に届かない」の例として成り立っていなかった。部品は正しく通している。試験の 1 行だけを直した（GeoEnclosure commit `8a769ea`）。部品のコードは変えていない。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（463,388 バイト、差し替え） | `f4c0a005ba0f28cbfc583c92daea80de9b7d1f3700d8123aa99dbc50b4cab482` |

新しい作業フォルダで、§2 の自己試験 4 本だけを流し直す。合格：90 件 × 4 で FAILURES 0。覆いの反例探しは、追記 1 の zip の結果（部品のコードは同じ）をそのまま使う。arb の種 2 の結果も報告に入れる。

## 追記 3（21:3x JST）：外部査読の直しの後の流し直し

外部の査読（Claude Code）で覆いの健全さの穴が 2 つ見つかり、直した（`RECORD_GE_0_6_0_REVIEW_FIXES_20261220.md`、GeoEnclosure commit `156a35b`）。試験を 1 件足した（91 件）。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（485,038 バイト、差し替え） | `12fabccc645e8a208921218a93a427f60206fc5a5e58bcfce44f9a4a267446dd` |

新しい作業フォルダで流し直す：§2 の自己試験 4 本（合格：91 件 × 4 で FAILURES 0）、§3 (b) の覆いの反例探し 4 本（台本は同じ。合格：違反・誤り 0、確定葉・標本・改ざんの拒否が 0 でない）、§4 の読み比べ（0.5.0 と SAME）。§3 (a) と §5 は流し直さなくてよい。

## 追記 4（21:5x JST）：二度目の査読の直し。追記 3 の zip は流さない

二度目の外部の査読（Claude Code）で、覆いの健全さの穴がもう 1 つ見つかり、直した（GeoEnclosure commit `9701397`、記録は `RECORD_GE_0_6_0_REVIEW_FIXES_20261220.md` の「二度目の査読」）。試験を 1 件足した（92 件）。**追記 3 の zip（`12fabccc…`）はもう流さない。** まだ流していなければ、こちらだけを流す。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（490,097 バイト、差し替え） | `7870c1973e194d65a38cb2a248526e762aea92a2486656e205927d864254fd7e` |

流すものは追記 3 と同じ（新しい作業フォルダ）：§2 の自己試験 4 本（合格：**92 件** × 4 で FAILURES 0）、§3 (b) の覆いの反例探し 4 本（合格：違反・誤り 0、確定葉・標本・改ざんの拒否が 0 でない）、§4 の読み比べ（0.5.0 と SAME）。

## 追記 5（12-21 04:3x JST）：追記 4 の zip の書き損じを直した。追記 4 の zip は流さない

Dig の報告（04:22）どおり、追記 4 の zip（`7870c197…`）は、足した検査のエラー文を組み立てるときに空のリストの `loose[0]` を先に評価し、正しい台帳でも `IndexError` で落ちた（自己試験 4 件 × 4 本、反例探し 1,200 試行すべて）。Dig の案どおり、証人が残るときだけ文を組み立てるように直した（GeoEnclosure commit `dbff7b6`）。検査の条件は変えていない。試験は 92 件のまま。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（490,127 バイト、差し替え） | `4f40a993efaf437da04ea7d880335673c9aeb6b2ed009a1ea47efc1e2e9ca8a2` |

流すものは追記 4 と同じ（新しい作業フォルダ）：§2 の自己試験 4 本（合格：92 件 × 4 で FAILURES 0）、§3 (b) の覆いの反例探し 4 本（合格：違反・誤り 0、確定葉・標本・改ざんの拒否が 0 でない）、§4 の読み比べ（0.5.0 と SAME）。追記 4 の zip で走っている読み比べは、止めずに終わらせてよい（結果は参考として残す）が、合否はこの zip で流し直したものを使う。

## 追記 6（12-21 06:0x JST）：三度目の査読（Codex）の直し。部品と反例探しの台本を差し替える

Codex（ChatGPT 6.2、別の系統）の査読で、覆いの健全さの穴がもう 1 つ見つかり、直した（GeoEnclosure commit `415b7d0`）：NEAR_ZERO は (0, eps] の符号しか示さないのに、閉じた start（例 0）の走査でも使えたので、x の [0, 1] の根 x = 0 を数えずに通った。NEAR_ZERO は start が `"0+"` のときだけにした。試験を 1 件足した（93 件）。あわせて反例探しの台本を直した（指摘 F-02）：5 種類の改ざんはどれも正しい覆いを必ず壊すので、一つでも受け入れたら違反に数える。`tamper_attempted`・`tamper_accepted` を足した。

| ファイル | SHA-256 |
|---|---|
| `geoenclosure-0.6.0.zip`（493,248 バイト、差し替え） | `7e2a45c9637440287328c469b4487a7e17bcd16ce982ce80bc3c9cf7ebf15656` |
| `fuzz_ge_0_6_0_cover.py`（差し替え） | `01c89188700bdb18526aacd5e6a2b9ddde20a883f7e7fddccffcd6ce3e34ee51` |

流すもの（新しい作業フォルダ）：
- §2 の自己試験 4 本。合格：**93 件** × 4 で FAILURES 0。
- §3 (b) の覆いの反例探し 4 本（新しい台本）。合格：違反・誤り 0、`tamper_accepted` 0、`tamper_attempted` = `tamper_rejected`（台本が最後に True を出す）。見込み：確定葉・標本・改ざんの数は前回と同じ（計 1,274・6,370、`tamper_attempted` = `tamper_rejected` = 4,898）。JSON は鍵が増えたので前回とハッシュは変わる。
- §4 の読み比べ（0.5.0 と SAME）。
