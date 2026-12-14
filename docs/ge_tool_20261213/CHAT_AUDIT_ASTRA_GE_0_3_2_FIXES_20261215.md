# 監査：Astra の GeoEnclosure 0.3.2 の直し（2026-12-15）

監査：Claude（記録の中では chat）。報告 07:26 JST（Judge の中継）。依頼：`REQUEST_ASTRA_GE_0_3_2_FIXES_20261215.md`。

**判定：受け入れ。0.3.2 は `astra/ge-package-v0-1-20261213` @ `10bfc1eb4b60d84594215f904a4f7efd394906e5` で固まる。12/25 に出す版はこれ。研究 PC での作り直しを Dig に頼む。**

## 経過

- 事前登録 `82662399db44751945f63fd79cf53a26aace5752`（07:17:16 JST、`prereg/v032_selftests.jsonl` の見出し 10 件だけ）→ 直し `10bfc1e`（07:23:36 JST）。親は 6bc8748。
- ZIP `geoenclosure-0.3.2.zip` SHA-256 `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`。wheel `geoenclosure-0.3.2-py3-none-any.whl` SHA-256 `028f41c24e821bb63cb9d12a86346f0ed0a15692dce60451a103cb45ed6f74e1`（`evidence/v032/selftest.txt` による。Python 3.10〜3.14 の 5 版で同じ）。
- 自己試験 60 件（56 → 60）：3.10.22・3.11.18・3.12.16・3.13.5・3.14.11 × stdlib・arb × ソース・ZIP・wheel・導入後の 40 通り、延べ 2,400 件で FAILURES 0（Astra の報告）。ビルドの試験 3 件、過去の台帳 54 組 66 葉の読み直しも合格。

## 差分を読んで確かめたこと（chat はコードを流していない）

- **A**：`Interval`・`Box`・`KResult`・`Tiling`・`Totals` に `__setstate__`（`self.__init__(**state)`）。戻すときに構築のときと同じ確かめと正規化（`__post_init__`、`Box.__init__` の `rational()`）を通る。frozen な dataclass の生成された `__init__` は `object.__setattr__` を使うので、戻した後でも動く。ほかの frozen な型（`Tile`、`Leaf`、`Header`、`Summary`、`CheckReport`、`Decision` ほか）は有理数をじかに持たない。`Box` や `Totals` を中に持つものは、中身がそれぞれの `__setstate__` を通る。`Leaf.observed` は文字列の組。漏れは見つからない。
- **B**：`_archive` はリンクの拒否の**後**で `path.parent.resolve(strict=True)` し、一時フォルダも置き換え先もその解決した場所を使う。一時フォルダは `TemporaryDirectory` の後始末で消える。
- 読み手は geoenclosure/0.3 の台帳で package_version `0.3.0`・`0.3.1`・`0.3.2` を受け付ける。
- 文書（API.md・LEDGER_FORMAT.md・README）は版の更新と pickle の一文。

## 残り

1. Dig：`REQUEST_DIG_GE_0_3_2_REBUILD_20261215.md`。一致したら、角度の試験の材料のハッシュを `PREREG_COLD_START_TRIAL_GE_V0_1_20261213.md` に書き足す。
2. CHANGELOG の 0.3.1・0.3.2 の項（文案は報告にある）を 12/24 の合流で入れる。合流の下見は 10bfc1e に対して行う。
3. 直しの差分は小さく、chat が読んで漏れがないことを確かめたので、Codex の三度目の確認は頼まない（Judge が望めば頼む）。

## 研究 PC での作り直し：PASS（Dig、2026-12-15 07:35 JST 完了、記録 `RECORD_DIG_GE_0_3_2_REBUILD_PASS_20261215.md`）

- bwrap（ネットワークなし）で 2 回作り、ZIP `055a5336…3596`（275,411 B）と wheel `028f41c2…74e1`（107,692 B）が 2 回とも一致。LICENSE はバイト一致。
- ZIP からの自己試験 60 件：Python 3.12.16 の stdlib・arb、3.14.4 の stdlib で FAILURES 0、終了 0、skip 0。ビルドの試験 3 件 OK。
- 角度の試験の材料として `/home/daybreak/GE_COLD_START_TRIAL_MATERIALS/geoenclosure-0.3.2.zip`（読み取り専用、隣に SHA-256 と出所の記録）に保管。
- **0.3.2 は 12/25 に出す版として確定。**
