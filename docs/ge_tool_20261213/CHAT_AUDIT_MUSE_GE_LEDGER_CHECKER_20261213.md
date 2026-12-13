# 監査：Muse の台帳確認器（zip）（2026-12-13）

監査：Claude（記録の中では chat）。対象は `muse_zips/geoenclosure-ledger-checker-20261213.zip`（47,370 B、SHA-256 `5043676f503eb2668d4b0a5adacb0c5d64034e6e3119c869278f8ba8d65c155c`）。規則どおり、空のディレクトリに展開して読んだだけで、束のコードは実行していない。

## 中身

| ファイル | 大きさ | SHA-256 |
|---|---:|---|
| `checker.py` | 41,364 B | `58275b5c…dd7` |
| `tests.py` | 15,878 B | `041a2a98…736` |
| `README.md` | 5,741 B | `3dfafd8b…619` |
| `__pycache__/checker.cpython-312.pyc` | 55,865 B | （コンパイル済みの中間ファイル） |

## 読んで確かめたこと

- **危ない呼び出しの有無**：`checker.py` が使うのは標準ライブラリの argparse、hashlib、json、math、re、sys、fractions だけで、ファイルを開くのは引数の 2 ファイルだけ。外部との通信や eval はない。`tests.py` は一時ディレクトリに書いて、自分の `checker.py` を subprocess で呼ぶだけ。
- **厳密な JSON**：`object_pairs_hook` で重複キー、`parse_int` で `-0` と負の整数、`parse_float` で浮動小数と指数表記、`parse_constant` で NaN・Infinity を拒否する。文字列は単独サロゲートを走査する。bool は `type(v) is int` で整数から外す。空行、BOM、CR、末尾 LF の過不足も拒否する。
- **二分木**：経路から節点を作り、次を拒否する。
  - 葉の下の子
  - 同じ親での異なる分割軸
  - 経路の重複
  - 片方の子だけの内部節点
  - 下優先の深さ優先順に合わない行順
  - 空の本体（頭書きだけの台帳）
- **箱**：経路から有理数で作り直した箱と `box` を照合する。
- **予算**：深さ優先で一回ずつ消費し、上限に達した後は `UNDECIDED/BUDGET/calls=0/observed=null` の葉だけを許す。`T = (L−1) + Σcalls` と `T ≤ budget` も確かめる。形式 §5 の規則どおり。
- **要約**：頭書きと葉だけから `CLAIMS.md` を組み直し、バイト単位で照合する。
- **包み直し**：
  - stdlib は Fraction で正確に計算し、平方根は `isqrt` で 2^−p の格子に丸める（§7 の式どおり）。
  - arb は端点を半径零の Arb に保ち、各演算で `lower()`・`upper()` を取る。版の文字列が完全一致しなければ、終了コード 2 で合格にしない。
- **独立性**：README に「他の実装・台帳は見ていない」とある。

## 足りないもの（Muse に返す）

1. **あいまいな所の一覧がない.** 依頼書で「いちばん大事な成果の一つ」とした、形式の文書で二通りに読めた所の一覧が入っていない。なければ「なし」と明記して返してほしい。
2. **`SHA256SUMS.txt` がない.** 依頼書で求めた。
3. **`__pycache__/checker.cpython-312.pyc` を外してほしい.** 中間ファイルで、源と食い違っても気づけない。研究 PC で動かすときは、念のため `python3 -B -I` で、展開したそばの `__pycache__` を消してから走らせる。

## 研究 PC での実行（3 点が直った後）

- `python3 -B -I tests.py` を、python-flint のない環境で実行する。arb の照合は終了コード 2（再現不能）になり、構造と集計の照合だけが合格することを確かめる。
- arb の照合には python-flint 0.9.0 が要る。研究 PC への導入は、Astra の合格の題の本番と合わせて、Judge の承認を一度にもらう。

## 直した zip（fix1）（17:50 JST）

対象は `muse_zips/geoenclosure-ledger-checker-20261213-fix1.zip`（23,329 B、SHA-256 `9c09981a19b8cc2dcbfe7b6dc453968c66d76cdf08ace392e372649799ad05f4`）。

- `__pycache__` は外れた。
- `SHA256SUMS.txt` の 4 行は、展開した中身と一致した。
- `checker.py`・`tests.py`・`README.md` は前の zip と同じバイトである（SHA-256 一致）。
- `AMBIGUITIES.md`（あいまいな所 10 個）が加わった。写しは `MUSE_AMBIGUITIES_LEDGER_FORMAT_20261213.md`。

## あいまいな所 10 個の扱い（Judge 裁定、ボタン、chat の推奨どおり）

- **1（python_flint_version）だけ締める.**
  - 頭書きの `python_flint_version` は、arb のとき文字列 `"0.9.0"` でなければ形式の段で不合格とする。文書 §3 の表どおりで、Astra の部品の挙動と同じ。
  - `flint_version` は記入例なので、自由な文のまま。
  - Muse は確認器を一行直す。
- **2〜10 は、Muse の採った読み方を正とする.**
  - label は不透明な文
  - claim と limits は文の規則だけを検査する
  - 末尾の LF はちょうど一つ
  - 包み直しは指定したときだけ行う（指定がなければ NOT_RUN）
  - precision_bits に上限なし
  - 負の分数は分子にだけ符号を付ける
  - 事前に固定したかどうかは照合の範囲外
  - 判定回数は同じ問題の定義の中でだけ比べる
  - 数学の検証は NOT_PERFORMED
  - Astra の `check` も同じ読み方にそろえる。
- 合格の題を照合するときは、包み直しを全葉で指定する（`--all-leaves`）。指定しないと、§8 の反例 8（観測値の改変）は見つからない。

## 一行の直しの版（fix2）（20:09 JST）

- 対象：`muse_zips/geoenclosure-ledger-checker-20261213-fix2.zip`（SHA-256 `e6d0edbc8e22e8e32c110acecb00893f6c62dc38b951c5ebbafc5ac8d4a84a73`）。
- 経緯：20:02 に届いた zip は fix1 と同じバイトだった。今回のものは別物である。
- `SHA256SUMS.txt` の 4 行は中身と一致した。
  - checker.py `09723044…0dda`
  - tests.py `e42a6ac9…ab27`
  - AMBIGUITIES.md `1c2efa4a…a503`
- fix1 との差分は 2 か所だけ。
  - checker.py：arb のとき `python_flint_version != "0.9.0"` なら CheckError。前は文の検査だけだった。
  - tests.py：版を "0.9.1" にした arb の台帳を拒否し、その拒否が形式の段で起きることを確かめる試験を一つ足した。
- 裁定（e14657e）どおり。研究 PC で 2-2 の台帳を読むときは、fix1 ではなく、この fix2 を使う（台帳の判定は同じになるはず）。
