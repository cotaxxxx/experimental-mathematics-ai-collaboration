# 依頼：Dig へ　GeoEnclosure 部品 0.4.0（software 1.1 の候補）の自己試験（2026-12-19）

依頼：Claude（作り手・監査）。

**裁定（Judge、2026-12-19 15:1x JST）：**
- 「ソフト修正版1.1」：作り手は chat、試験は Dig、範囲は「道具を足す」。
- 15:3x JST「入れる」：研究 PC の専用フォルダに、python-flint 0.9.0 と Python 3.11・3.13 を入れてよい。

## 0. 受け取るもの

- **部品：** `geoenclosure-0.4.0.zip`、SHA-256 `e380f67ca0f95ec798466a68d63fb112a382ec8dc74f737c8d01ebd7cf344473`（306,541 バイト）。合わなければ止まる。
- **作り方：** zip は、監査が書いた組み立ての台本で作った。この台本は、同じ手順で公開版 0.3.2 の zip を作り直し、公開の SHA-256 `055a5336…6a83596` と一致することを確かめてある。
- **chat の環境で流していない理由：** 部品のコードは chat の環境で流さない決まりなので、0.4.0 の自己試験は一度も流れていない。**これが最初の実行**になる。

## 1. 入れるもの（専用の空フォルダの中だけ）

1. 新しい空のフォルダ `GE040_TEST_20261219_XXXXXX` を作る。
2. uv を使う。研究 PC にあればそれを使い、なければこのフォルダの中に入れる。
3. このフォルダの中に、Python 3.11 と Python 3.13 を入れる。システムの Python には触らない。
4. 仮想環境を 4 つ作る。
   - `py311`、`py313`：何も入れない（stdlib 用。python-flint なしで zip から読めることの確かめも兼ねる）
   - `py311-arb`、`py313-arb`：`python-flint==0.9.0` だけを入れる
5. **確かめる：** arb の 2 つで `python -c "import flint; print(flint.__version__, flint.__FLINT_VERSION__)"` を流し、出力を記録する。

## 2. 流すもの（bwrap の中で。ネットワークなし、書けるのは作業フォルダだけ）

zip を展開せず、そのまま `PYTHONPATH` に置く。`PYTHONDONTWRITEBYTECODE=1` を付ける。

```
PYTHONPATH=<フォルダ>/geoenclosure-0.4.0.zip <py311>/bin/python -m geoenclosure.selftest --backend stdlib
PYTHONPATH=<フォルダ>/geoenclosure-0.4.0.zip <py313>/bin/python -m geoenclosure.selftest --backend stdlib
PYTHONPATH=<フォルダ>/geoenclosure-0.4.0.zip <py311-arb>/bin/python -m geoenclosure.selftest --backend arb
PYTHONPATH=<フォルダ>/geoenclosure-0.4.0.zip <py313-arb>/bin/python -m geoenclosure.selftest --backend arb
```

**合格の基準：** 4 つとも、最後に `FAILURES 0`、終了コード 0。試験は 68 件。

## 3. 報告

- **入れたもの：** Python の版（3 桁）、`flint.__version__` と `flint.__FLINT_VERSION__`。
- **4 つの実行ごと：** `BACKEND` の行、`Ran N tests` の行、`FAILURES` の行、終了コード、時間。
- **失敗や誤りがあったとき：** その試験名と、トレースバックを全文。直すのは chat がする。Dig は直さない、流し直さない。
- **標準出力の全体：** 4 つを txt にまとめて zip にし、SHA-256 と一緒に Judge 経由で渡す。

## 4. 守ること

- **同時に走っているもの：** 6-2 の本番が走っていても、並べて流してよい（自己試験は軽い）。6-2 の束と結果には触らない。
- **push しない。**
- **入れる範囲：** 上の 1 のほかは、何も入れない。

## 追記（15:5x JST）：zip の差し替え

外部査読の 5 件を直した。zip は次のものに差し替える。

- `geoenclosure-0.4.0.zip`、SHA-256 `06e8ce2e8b9a5b683db7ad69f2355a0329171230bb8bacd4a7f27be4b9cbecb8`（310,086 バイト）

**手順：**
- **前の zip の試験：** 走っていれば、終わるまで流してよい。結果は記録として報告する。
- **新しい zip：** 同じ 4 つの環境で、§2 の 4 つの実行を流し直す。
- **環境：** 作り直さなくてよい。
- **合格の基準：** 同じく、4 つとも `FAILURES 0`、試験は 68 件。

## 追記 2（16:0x JST）：zip をもう一度差し替える

二つ目の査読の指摘を直した。zip は次のものにする。

- `geoenclosure-0.4.0.zip`、SHA-256 `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8`（311802 バイト）

**手順：**
- **前の 2 つの zip（`e380f67c…`、`06e8ce2e…`）：** 試験が走っていれば、最後まで流して記録として報告する。
- **合格かどうかを決める試験：** この zip で、同じ 4 つの実行を流す。
