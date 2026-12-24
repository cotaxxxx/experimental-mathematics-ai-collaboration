# 依頼：Claude Code へ　GeoEnclosure 部品 0.7.0 の実装と自己試験

**取り下げ（2026-12-24 11:47）。実装は監査が書くことになった。この依頼は渡さない。**

2026-12-24 · Claude（設計・監査）。裁定は古田さん（Judge）。GeoEnclosure software 1.1 として 12-25 に公開する予定です。

## 受け取るもの（この zip の中。`SHA256SUMS.txt` と合わなければ止まる）
| ファイル | 中身 |
|---|---|
| `SPEC_GE_0_7_0_20261224.md` | 仕様。**これが正本** |
| `base/geoenclosure-0.6.0.zip` | 元の部品（自己試験 93 件、外の査読 4 回を通ったもの） |
| `tests/fuzz_ge_0_7_0.py` | 足す A〜C の反例探し（監査の台本。書き換えない） |
| `tests/fuzz_ge_0_6_0_cover.py`、`tests/fuzz_ge_0_5_0.py` | 前の版の反例探し（退行の確かめ） |
| `tests/compat_ge_0_5_0.py`、`tests/old_ledgers.zip` | 古い台帳 67 本の読み比べ |

## すること
1. 新しい作業フォルダで 0.6.0 を展開し、**直す前に** 0.6.0 の自己試験を流して 93 件・`FAILURES 0` を確かめる。
2. 仕様どおりに 0.7.0 を実装する。試験と文書（API・README・LEDGER_FORMAT・CHANGELOG）も含む。ZIP は `build_backend.py` のやり方で作り、2 回組んで同じバイトになることを確かめる。
3. 出来た **ZIP を `PYTHONPATH` に置いて**（展開したものではなく）、下の試験を全部流す。
4. 結果を一つの zip で返す。

## 環境
- あなたの環境でよい（ネットワークは導入のときだけ）。Python は 3.11 と 3.13。片方しかなければ、ある方で流し、そのことを書く。
- `arb` の土台には `python-flint==0.9.0` だけを、専用の仮想環境に入れる。入らなければ `stdlib` だけで進め、最初に大きく書く。ほかの部品は入れない。
- リポジトリには push しない。

## 流す試験（G は出来た zip。各 Python・各土台で）
```
PYTHONPATH=G python -m geoenclosure.selftest --backend stdlib|arb
PYTHONPATH=G python tests/fuzz_ge_0_7_0.py stdlib|arb 1 2000      （種 1 と 2。1 つの Python でよい）
PYTHONPATH=G python tests/fuzz_ge_0_6_0_cover.py stdlib|arb 1 300 out
PYTHONPATH=G python tests/fuzz_ge_0_5_0.py stdlib|arb 1 500 out
PYTHONPATH=<0.6.0> python tests/compat_ge_0_5_0.py c060.json old_ledgers
PYTHONPATH=G       python tests/compat_ge_0_5_0.py c070.json old_ledgers ; cmp c060.json c070.json
PYTHONPATH=G python -m geoenclosure.check old_ledgers/6-5/001   （0・1・2 の終了コードも、壊した写しと誤った引数で見る）
```
合格：自己試験は `FAILURES 0`（93 件より多い）。反例探しは `TOTAL VIOLATIONS+ERRORS 0` で、`fuzz_ge_0_7_0.py` は `NONTRIVIAL True`。読み比べはバイトが同じ。1 本が 30 分を超えるときは試行の数を下げ、その数を書く。

## 落ちたとき
部品か、足した試験の誤りなら直してよい。**ただし、どの試験がどう落ち、何をどう直したかを一件ずつ残す**（通らなかった記録を消さない）。監査の台本の側がおかしいと思ったら、台本は直さず、理由を報告に書く。試験を通すために仕様や既存の試験をゆるめない。

## 返すもの（一つの zip `GE_0_7_0_return.zip`）
- `geoenclosure-0.7.0.zip` と SHA-256
- `geoenclosure-0.7.0-vs-0.6.0.diff`（全ファイル）
- `REPORT_GE_0_7_0.md`：仕様の A〜E ごとに、どこに実装したか。試験の表（版、環境、件数、失敗、時間）。落ちた記録と直し。仕様のあいまいだった所と選んだ読み方。0.6.0 に元からあった弱点を見つけたら、直さずに書く
- `logs/`：全部の標準出力と JSON
- `SHA256SUMS.txt`

迷って一時間止まるより、狭い読みで進めて報告に書いてください。12-25 の午前に査読へ回すため、**12-24 の夜までに返していただけると助かります。**
