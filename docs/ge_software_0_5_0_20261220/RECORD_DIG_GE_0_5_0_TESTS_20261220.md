# 記録：GeoEnclosure 部品 0.5.0 の研究 PC での試験（Dig、2026-12-20）

依頼：`REQUEST_DIG_GE_0_5_0_SELFTEST_20261220.md`。zip `ac5ba661…0e54`（370,560 バイト）、台本 2 本、比べる 0.4.0 の zip の SHA-256 はすべて一致（Dig の報告、10:48 JST）。

## 自己試験（0.5.0 の最初の実行）

| Python | backend | 試験 | FAILURES | 終了コード | 時間 |
|---|---|---:|---:|---:|---:|
| 3.11.18 | stdlib | 78 | 0 | 0 | 0.271 秒 |
| 3.13.18 | stdlib | 78 | 0 | 0 | 0.261 秒 |
| 3.11.18 | arb | 78 | 0 | 0 | 0.266 秒 |
| 3.13.18 | arb | 78 | 0 | 0 | 0.255 秒 |

4 本とも初回で合格（新しい 10 件を含む）。

## 古い台帳の読み比べ（10:50 JST 受領）

- 0.4.0 と 0.5.0 の出力 JSON は同じ（SHA-256 どちらも `b38c8fc0…58e8`、`SAME`）。構造の誤り 0。
- 読んだ台帳は 7 本：6-3 の本番 4 本（main・check・hayward・bardeen）、6-4 の本番 2 本、6-4 の出力フォルダの最上位の台帳 1 本（本題の台帳と同じバイト）。全葉の再生はすべて INTERVAL_MATCH（6-3 main 86,016、check 20,480、hayward 384、bardeen 1,088、6-4 main 22,014、check 210）。
- 依頼で挙げた `package/acceptance` と `package/evidence` の台帳は、読んだ 7 本に入っていない（ledger.jsonl と CLAIMS.md の組がなかったと思われる）。

## 反例探し（版 1、10:50 JST 受領）

| 実行 | 結果 |
|---|---|
| stdlib 種 1 | 違反 0、誤り 14（すべて format 0.4 の項目） |
| stdlib 種 2 | 違反 0、誤り 25（同上） |
| arb 種 1・種 2 | 最初の項目で止まった（TypeError） |

stdlib では、dyadic・poly.enclose・near_zero・tail・shrink・clear_end の各 2,000 例、format 0.4 の改ざんの検出 41 例で、違反は 0。

**誤りの原因（監査が読んで確かめた）：**
1. **arb の停止：** 監査の台本が、arb でも有理数を `Fraction` のまま部品に渡していた。arb が受け取るのは `flint.fmpq` か文字列なので、部品は約束どおり `TypeError` を出した。台本の誤り。ただし部品の文は「expected Fraction, int or a rational string …, got Fraction」で、arb では意味が通らない。**部品の文を直した**（使っている backend が受け取る型 `fractions.Fraction` か `flint.fmpq` を名指しし、文字列なら両方で使えると添える。GeoEnclosure commit `c6c5b06`。自己試験に arb のときの確かめを足した。試験は 78 件のまま）。
2. **format 0.4 の `KeyError('observed')`：** 監査の台本が、改ざんする行を「"roots=1" を含む行」で選んでいたため、規則に同じ label を書いた見出しの行を選ぶことがあった。台本の誤りで、部品の誤りではない。葉の行だけを選ぶように直した。

台本は版 2（`fuzz_ge_0_5_0.py`、SHA-256 `9fd9e2ce…a584`）。部品の zip も作り直した（`geoenclosure-0.5.0.zip`、SHA-256 `df1221994bade9f9bf35fe90d7191d68ff8b8136b3dad175a32fbf36346c6bfd`、371,239 バイト）。自己試験 4 本と反例探し 4 本を、この二つで流し直してもらう。

## 差し替え版（zip `df122199…6bfd`、台本 版 2）の流し直し（10:54 JST 受領）

自己試験 4 本：3.11.18・3.13.18 × stdlib・arb、それぞれ 78 件、FAILURES 0、終了コード 0。反例探し 4 本は実行中。読み比べは流し直していない（変えたのは誤りの文だけ）。

## 差し替え版の反例探し（版 2）（11:01 JST 受領、Dig の報告 10:59:46 JST）

| backend | 種 | 違反 | 誤り | 終了コード |
|---|---:|---:|---:|---:|
| stdlib | 1 | 0 | 0 | 0 |
| stdlib | 2 | 0 | 0 | 0 |
| arb | 1 | 0 | 0 | 0 |
| arb | 2 | 0 | 0 | 0 |

項目別（4 本の合計）：dyadic・poly.enclose・shrink 各 8,000 件（未決 0）、near_zero 8,000 件（未決 402）、tail 8,000 件（未決 1,510）、clear_end 8,000 件（未決 314）、format 0.4 の実行と検査 160 件、改ざんの検出 150 件。合計 48,310 件で違反も誤りも 0。未決は部品が何も主張しなかった数。同じ種では stdlib と arb の項目別の数が一致した。

出力 JSON の SHA-256：arb 1 `2bb0b733…6930`、arb 2 `b89a4e64…29c3`、stdlib 1 `02621515…2466`、stdlib 2 `d900b07d…c169`。結果の zip：`results_ge050_v2.zip`（8,458 バイト、`dc5923f4…56f2`）、初版の `results_ge050.zip`（`d12d9881…85fe`）。どちらも研究 PC にある。この時に Judge が中継したファイルは初版のもの（前回と同じ）で、版 2 の zip はまだ届いていない。

**判定：** 研究 PC での試験は、差し替え版（zip `df122199…6bfd`）で自己試験・反例探し・古い台帳の読み比べ（初版の結果を引き継ぐ。変えたのは誤りの文だけ）のすべてで合格。外の査読（Codex）に進む。

## 版 2 の出力の受け取り（11:03 JST）

Judge が版 2 の出力 14 本（自己試験 4、反例探しのログ 4 と JSON 4、hashes.txt、status.txt）を中継した。`results_v2/` に置いた。反例探しの JSON 4 本の SHA-256 は Dig の報告と一致し、`examples` はすべて空。status.txt では 8 本とも終了コード 0。

## 外の査読の直しの後（zip `da05664f…93c3`）の流し直し（11:29 JST 受領、途中）

自己試験 4 本：3.11・3.13 × stdlib・arb、それぞれ 79 件、FAILURES 0、終了コード 0（回帰試験 `test_evaluate_uses_header_precision` を含む）。反例探し 4 本と古い台帳の読み比べ 2 本は実行中。

## 外の査読の直しの後（zip `da05664f…93c3`）：全試験合格（11:31 JST 受領、Dig の報告 11:30:53 JST）

出力 19 本を `results_v3/` に置いた（Dig の報告は `DIG_REPORT_v3.md`）。
- 自己試験：4 本とも `Ran 79 tests`、FAILURES 0。
- 反例探し：4 本とも違反 0・誤り 0、合計 48,310 件（未決 2,226）。JSON 4 本の SHA-256 は直しの前と同じ（台本と乱数の種が同じで、直した部分を通らないため）。
- 古い台帳の読み比べ：7 本、0.4.0 と 0.5.0 の出力は同じ（`b38c8fc0…58e8`、`SAME`）。
- status.txt：10 本とも終了コード 0。

**研究 PC での試験は、公開候補の zip `da05664f2036fe3095b224922d746ca4dbb826f0bd702ad7acaea05c1f8193c3` で完了。**
