# 監査：Astra の GeoEnclosure 0.3.1 の直し（2026-12-15）

監査：Claude（記録の中では chat）。報告 06:46 JST（Judge の中継）。依頼：`REQUEST_ASTRA_GE_0_3_1_FIXES_20261215.md`。もと：`CHAT_AUDIT_CODEX_GE_SOFTWARE_REVIEW_0_3_0_20261215.md`。

**判定：受け入れ。0.3.1 は `astra/ge-package-v0-1-20261213` @ `6bc8748f040c2d4838974eeb52e4f28ad2f33aef` で固まる。研究 PC での作り直しを Dig に頼む。**

## 経過

- 事前登録 `92eb889`（06:28:55 JST、`prereg/v031_selftests.jsonl` の見出し 10 件だけ）→ 直し `6bc8748`（06:36:58 JST）。親は b744520。枝の先頭は 6bc8748（chat が取得して確認）。ほかの実験の枝は変わっていない。
- ZIP `geoenclosure-0.3.1.zip` 259,050 B、SHA-256 `9ffe8f969adf13351235010778b40041d704241cada59830e94b0ae422657816`。wheel 102,568 B、SHA-256 `342e85758849c6f5e2f6f42ec22a007ef7c151b04659d3b58ac3074cc6104965`（Astra の報告。Python 3.11〜3.13 で同じ）。
- 自己試験：50 件 → 56 件。3.11・3.12・3.13 × stdlib・arb × ソース・ZIP・wheel・導入後の 24 通りがすべて FAILURES 0（Astra の報告と `evidence/v031/selftest.txt`）。

## 差分を読んで確かめたこと（chat はコードを流していない）

| # | 直し | chat の読み |
|---|---|---|
| 1 致命 | `_core.exact_fraction`：`type(q) is Fraction` かつ分子・分母が `type(...) is int` のときだけそのまま。それ以外は `operator.index` で組み込みの `int` にして作り直す（`numbers.Integral` でなければ `TypeError`）。`rational()`、`qstr()`、`Interval.__post_init__`（大小の比較の**前**に正規化）、`Tiling`・`KResult`・`Totals` の有理数の欄 | 正しい。Fraction の派生型も作り直される。`Box` は前から `rational()` を通る。区間どうしの演算は新しい `Interval` を作るので、コールバックの戻り値もここで正規化される。arb の `fmpq` には手を入れていない（固定幅の整数を持てない） |
| 2 重い | `_wire._integer`：変換の前に `0\|[1-9][0-9]*` に完全一致を要求 | 正しい。Python の `re` で文字列のパターンの `[0-9]` は ASCII だけ |
| 3 軽い | `cover.run`：`Path(out).absolute()` | 正しい。作業フォルダを変えられても書き込み先は変わらない |
| 4 軽い | `build_backend._archive`：出力フォルダか配布物の名前がシンボリックリンクなら拒否。出力フォルダの中の一時フォルダで `ZipFile(..., "x")` で新しく作り、閉じてから `replace` | 正しい。`replace` は名前を置き換えるだけで、リンクの先をたどらない |
| 5 軽い | `check.verify`：`backend` が `None` でなければ文字列であることを先に確かめる | 正しい |
| 6 文書 | API.md・LEDGER_FORMAT.md・README 警告 8 に「`INTERVAL_MATCH` は観測式だけ、判定の入れ替えは要約のハッシュを書き換えると通りうる、公開した SHA-256 と照らす」 | 依頼どおり |

ほか：読み手は geoenclosure/0.3 の台帳で `package_version` が `0.3.0` と `0.3.1` の両方を受け付ける（4-1 など 0.3.0 の台帳を 0.3.1 で読み直せる）。LEDGER_FORMAT §8 の例のハッシュは 0.3.1 のものに改め、0.3.0 のものは表に残した。全角の「８」の例を拒否の例に加えた。

## 気づき

- `requires-python >=3.10` だが、0.3.1 の試験は 3.11〜3.13。0.3.0 では Codex が 3.10 と 3.14 でも自己試験を流している。研究 PC の作り直しで、手元にあれば 3.10・3.14 も流してもらう。
- CHANGELOG の 0.3.1 の項の文案は報告にある。12/24 の合流のときに chat が Claude Code の枝の `package/CHANGELOG.md` に入れる。

## 次

1. Dig：`REQUEST_DIG_GE_0_3_1_REBUILD_20261215.md`。
2. 合流の下見を 6bc8748 に対してやり直す（12/24 の前）。

## 裁定（Judge、2026-12-15 06:5x JST、ボタン 2 問、どちらも chat の推奨どおり）

- 角度の試験は 0.3.1 の ZIP（`9ffe8f96…`）で行う（`PREREG_COLD_START_TRIAL_GE_V0_1_20261213.md` の追記）。
- Codex に 0.3.1 の直しの確認を頼む（`REQUEST_CODEX_GE_0_3_1_RECHECK_20261215.md`）。

## 研究 PC での作り直し：PASS（Dig、2026-12-15 06:52 JST 完了、記録 `RECORD_DIG_GE_0_3_1_REBUILD_PASS_20261215.md`）

- bwrap（ネットワークなし）で 2 回作り、ZIP `9ffe8f96…7816`（259,050 B）と wheel `342e8575…4965`（102,568 B）が 2 回とも一致。ZIP と wheel の LICENSE は最上位の LICENSE とバイト一致。
- ZIP からの自己試験 56 件：Python 3.12.16 の stdlib・arb、3.14.4 の stdlib で FAILURES 0、終了 0。ビルドの試験 1 件 OK。Python 3.10 は研究 PC に無く未実行（3.10 は Codex の再確認で合格）。
- この作り直しは 0.3.2 の裁定（07:1x）より前に流れていた。0.3.1 の確認の記録として残す。12/25 に出すのは 0.3.2 で、0.3.2 は改めて作り直しを頼む。
