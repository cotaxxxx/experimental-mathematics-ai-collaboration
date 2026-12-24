# GeoEnclosure software 1.1 手引き

**はじめて使う人と、はじめて使う AI のために**

2026-12-24 · 古田勝士（DAYBREAK） · 日本語版

この手引きは、最初の台帳を一つ作って読めるようになるまでを扱う。細かい約束は「仕様書」に、すべての関数は zip の中の `API.md`（英語、正本）にある。

## 1　これは何をする道具か

式の値を、一点ずつではなく**区画ごとに**調べる道具である。

> **何を測るかを決め、値を区間で包み、符号を読み、判断を一つずつ台帳に残す。**

たとえば「どの b でも解が 2 個ある」と言いたいとき、b を 1,000 点試しても、点と点の間は残る。GeoEnclosure は、b の区画をまるごと入れて計算し、値が必ず入る区間を返す。その区間が **0 を含まなければ**、区画全体で正か負かを決められる。下端か上端が 0 なら、区間全体で正または負とは決められない。両端が 0 のときは値が 0 だと分かる。

結果は三つに分かれる。**三つは、いつも並べて報告する。**

| 分類 | 意味 |
|---|---|
| **主張**（claimed） | 答えが決まった。「解が 2 個」「値は正」「解がない」など |
| **除外**（excluded） | 計算の前に、理由を書いて外すと決めた区画 |
| **未決**（undecided） | 決められなかった区画。止まった理由を残す |

**結果の格は、いつも `DIAGNOSTIC_ONLY`（診断用）である。** 台帳が点検に合格しても、数学の証明にはならない。

## 2　用意

Python 3.10 以上があればよい。ほかの部品は要らない。zip は展開しなくても使える。

```sh
export PYTHONPATH="$PWD/geoenclosure-1.1.0.zip"
python -m geoenclosure.selftest --backend stdlib
```

一行目は macOS と Linux の書き方である。Windows の PowerShell では `$env:PYTHONPATH = "$PWD\geoenclosure-1.1.0.zip"` と書く。

終了コードが 0 で、最後に `FAILURES 0` と出れば、この環境で自己試験に合格した。

計算の土台は二つある。`stdlib` は Python だけで動く。`arb` は `python-flint` 0.9.0 を入れたときに使え、重い計算で速い。**一つの台帳は、一つの土台で通す。**

## 3　区間で包む

```python
from geoenclosure import enclose as en
from geoenclosure.read import sign

with en.precision(64, backend="stdlib"):
    x = en.interval(1, 2)              # 1 から 2 までの、すべての x
    y = en.sq(x) - en.point(2)         # x² − 2
    print(*y.bounds())
    print(sign(y).value)
    print(en.decimals(en.sqrtp(en.point(2)), 6))
```

```text
-1 2
CONTAINS_ZERO
('1.414213', '1.414214')
```

- `y` は、x が 1 から 2 のどこにあっても x² − 2 が必ず入る区間である。区間 [−1, 2] は 0 を含むため、区画全体で正とも負とも決められない（`CONTAINS_ZERO`）。[0, 1] や [−1, 0] も同じ判定になる。[0, 0] だけは `EXACT_ZERO` である。
- 小数は `0.1` ではなく `"1/10"` と書く。コンピューターの小数は、0.1 を正確に表せない。知らないうちに誤差が入らないように、`0.25` のように正確に表せる数も含めて、小数はすべて断る。
- 画面や表に書くときは `decimals` を使う。下端を −∞ の方向へ、上端を +∞ の方向へ丸める。たとえば −1/3 を小数点以下 2 桁で書くと [−0.34, −0.33] になる。

## 4　最初の台帳

**0 ≤ b ≤ 4 の各 b について、t² + b t + 1 = 0 の異なる実数解は何個か。**

答えは判別式 D = b² − 4 の符号で決まる。負なら 0 個、正なら 2 個、0 なら重なって 1 個である。この例では厳密な正負が決まった区画だけに答えを付ける。

実行すると `result` フォルダが作られる。すでに同名のファイルやフォルダがあれば、別の名前を `out` に指定し、次章の点検でも同じ名前を使う。

```python
from geoenclosure import box, cover, enclose as en, ledger
from geoenclosure.expr import axis, sq, trees
from geoenclosure.read import Sign, sign

b = axis(0)
header = ledger.Header(
    problem=ledger.Problem(
        "二次方程式の実数解", ["b"], "t^2 + b t + 1 = 0、D = b^2 - 4",
        trees(sq(b) - 4),                                      # 0 番の観測：D
        rules=[ledger.Rule("DECIDED", "roots=2", [(0, "POS")]),
               ledger.Rule("NO_SOLUTION", None, [(0, "NEG")])]),
    domain=box.Box([(0, 4)], backend="stdlib"),
    claim="b の区画ごとに、実数解の個数を数える。",
    excluded="なし",
    conventions=ledger.Conventions("区画は閉区間。境目の b は両側に入る。", "D = 0 は未決に残す。"),
    budget=100,
    limits="幅 1/4 まで分ける。内側の計算の上限は なし。",
    format=ledger.FORMAT4)

def classify(tile):
    s = sign(ledger.evaluate(header, tile)[0])                 # 台帳に残るのと同じ値で決める
    if s is Sign.POS:
        return cover.DECIDED("roots=2")
    if s is Sign.NEG:
        return cover.NO_SOLUTION
    low, high = tile.bounds[0]
    return cover.UNDECIDED("DEPTH") if high - low <= en.exact("1/4") else cover.SPLIT(0)

summary = cover.run(header, classify, out="result")
print("主張", summary.claimed.leaves, "除外", summary.excluded.leaves,
      "未決", summary.undecided.leaves)
print("未決の割合", summary.undecided.volume_fraction)
```

```text
主張 6 除外 0 未決 2
未決の割合 1/8
```

![図 1](figure/guide_example_ja.png)

**図 1.** 上：D = b² − 4 と、区画ごとに包んだ箱。下：台帳の 8 枚の葉。D の区間が 0 を含む b = 2 の両隣だけが、未決に残る。

図の 8 枚を表にすると、次のとおりである。

| b の区画 | D の区間 | この規則での判定 |
|---|---|---|
| [0, 1] | [−4, −3] | 0 個 |
| [1, 3/2] | [−3, −7/4] | 0 個 |
| [3/2, 7/4] | [−7/4, −15/16] | 0 個 |
| [7/4, 2] | [−15/16, 0] | 未決 |
| [2, 9/4] | [0, 17/16] | 未決 |
| [9/4, 5/2] | [17/16, 9/4] | 2 個 |
| [5/2, 3] | [9/4, 5] | 2 個 |
| [3, 4] | [5, 12] | 2 個 |

**未決の割合は長さで測る。** 未決の 2 枚を合わせた長さは 1/2。全体の長さ 4 で割ると 1/8 になる。葉の枚数で数えた割合は 2/8 = 1/4 である。

見出しの `format` は台帳の形である。書き出せる形は 0.3（既定）、0.4、0.5 の三つ。ここでは 0.4 の規則で D の符号を点検する。D の符号から解の個数を読む根拠は、二次方程式の判別式の性質にある。精度を省くと 128 ビットになる。

走査した範囲で根の窓とその外側を点検するときは、形 0.5 で走査とその覆いを記録し、規則の `counts` に要求する個数を指定して全葉を再生する。関数や微分、除外条件などの意味は人が確かめる。詳しくは仕様書の 7 章と `LEDGER_FORMAT.md` の 10 章を参照。

**未決の 2 枚は、失敗ではない。** b = 2 では D = 0 で、実数解は 1 個と分かっている。両隣の閉区間はいずれも端に 2 を含むので、その区画の全体で D が正、または負という規則を満たせない。

このプログラムは `LedgerWarning` を一つ出す。葉ごとに見つけて台帳に添える根の窓などの区間を、**証人**（witness）と呼ぶ。この警告は、`roots=2` の規則が証人にも走査の個数にも触れていないことを知らせている。この例では、判別式の符号だけで答えを決められる。根の窓を使う問題では、規則がその窓を検査しているかを見直す。

## 5　台帳を点検する

`result` フォルダに二つのファイルができる。`ledger.jsonl` が一枚ずつの記録、`CLAIMS.md` が要約である。次の一行で、すべての葉を点検する。引数には二つのファイルを入れたフォルダを指定する。

```sh
python -m geoenclosure.check result
```

次のように出る（ハッシュの値は省いた）。

```text
geoenclosure.check 1.1.0
ledger: geoenclosure/0.4, written by package 1.1.0, backend stdlib, 128 bits
ledger_sha256: …
leaves: 8 = claimed 6 + excluded 0 + undecided 2
replayed: 8 leaves; 0 were never evaluated in the run
claimed leaves with a rule: 0 referring to a witness or a count, 6 not; without a rule: 0
claimed leaves with a recomputed cover: 0
PASS
DIAGNOSTIC_ONLY: the ledger agrees with its own records. This is not a mathematical proof.
```

計算し直すのは、実行時に評価した葉の観測値と、形 0.5 でその葉に記録した覆いの各小片である。`classify` は動かさず、根の窓などの証人も探し直さない。予算が切れて一度も調べなかった葉は、その数を分けて出す。

点検は、作った人のプログラムを使わない。だから、**受け取った人が、自分の手元で確かめられる。** 点検が見るのは「記録が、書いてあるとおりに再現するか」である。「問いの立て方が正しいか」は、人が読んで確かめる。

`cover.run` が終わっただけでは、葉の計算し直しは済んでいない。本番のあとは、必ずこの一行を流す。終了コード 0 が合格、1 が検証または読み込みの失敗、2 が使い方の誤りである。失敗したときは出力を残し、原因を調べる。

## 6　よく使う形を二つ

### 根を数える（1 変数）

```python
from geoenclosure import enclose as en, roots1d

p = lambda x: en.horner([1, -3, 0, 1], x)       # x³ − 3x + 1（低い次数から並べる）
dp = lambda x: en.horner([-3, 0, 3], x)         # 微分
with en.precision(64, backend="stdlib"):
    r = roots1d.isolate(-2, 2, p, dp, max_depth=20, max_evals=2000)
    print(r.complete, len(r.windows))
```

```text
True 3
```

この例のように、調べる範囲で関数が連続微分可能で、`p` と `dp` がその関数と導関数の値をそれぞれ包むことが前提である。`complete` が `True` なら、調べた範囲の各窓の内部に単純根が一つずつあり、その範囲にほかの根はない。`False` なら根の個数は未決である。止まった理由は `r.reason` と `r.detail` にある。

### 谷かどうかを確かめる（正定値）

```python
from geoenclosure import enclose as en, matrix

with en.precision(64, backend="stdlib"):
    e = lambda v: en.interval(en.exact(v) - en.exact("1/100"), en.exact(v) + en.exact("1/100"))
    H = [[e(5), e(2)], [e(2), e(1)]]            # 二階微分の行列（幅つき）
    print(bool(matrix.definite(H)))
    print(bool(matrix.definite(H, matrix.suggest(H))))
```

```text
False
True
```

関数が 2 階まで連続微分可能で、**勾配が 0 の点（停留点）で**二階微分の行列が正定値なら、そこは狭義の局所極小である。上の計算が確認したのは行列の正定値性である。箱の中に停留点があることは、勾配を対象に `krawczyk.test` などで別に示す（くわしくは `API.md` の 4 章）。一つ目の `False` は「この方法では示せなかった」という意味で、「正定値でない」ではない。`suggest` で変換行列を選び直すと、二つ目で正定値性を示せた。

## 7　何を測るかを決める

道具が決めてくれないのは、ここである。**計算の前に、次の七つを書く。**

1. **問い**：何の個数、何の符号を知りたいか
2. **測る量**：符号を読めば答えが出る量は何か（上の例では判別式）
3. **範囲**：どの箱を調べるか
4. **外すもの**：特異点の近くなど、先に外す所とその理由
5. **境目**：区画の端にある解を、どう数えるか
6. **上限**：何回まで、どこまで細かく分けるか
7. **答え合わせ**：答えの分かっているどの問題で、同じ道具立てを先に試すか

計算を始める前に、`ledger.header_bytes(header)` が返す見出しとプログラムを保存し、ハッシュを別の場所にも記録する。実行後は `ledger.jsonl` の先頭 1 行を末尾の改行まで含めて、保存した見出しとバイト単位で照らす。条件が承認した設計と同じかも確認する。

決まらない区画が多いときは、分ける数を増やす前に、**測る量を変えられないか**を考える。同じ式でも、くくり方や座標を変えると、区間の幅が大きく変わる。

## 8　つまずきやすい所

| したこと | どうなるか | こうする |
|---|---|---|
| `0.25` と書いた | 断られる | `"1/4"` と書く |
| 結果を `float` や `round` で表に書いた | 区間が本当の値を外すことがある | `en.decimals(x, 桁数)` |
| とても小さい数を `dyadic` で丸めた | 指定した刻みでは 0 になったり、元の値に比べて幅が大きくなったりする | `en.coarsen(x, 有効ビット数)`。違いは仕様書の 4 章と `API.md` の 2 章を参照 |
| 未決を「解なし」と読んだ | 誤り | 未決は「分からない」。割合を書く |
| 除外を書かずに主張だけ報告した | 都合のよい範囲だけに見える | 主張・除外・未決を並べる |
| 隣の区画の根の数を足した | 誤り（区画ごとの b が違う） | 足さない |
| `roots1d.isolate` の探索範囲の端に根がある | 根の個数を決められない | 元の範囲と境目の数え方を守る。探索だけを広げるなら、各根が元の範囲に属するか別に確認する。決められなければ未決に残す |
| `PASS` を証明と読んだ | 誤り | 「記録どおりに再現した」だけ |

## 9　AI に使わせるとき

設計の相談、計算の実行、独立の検算には、**プロンプト集**（`GeoEnclosure_software_1.1_AI_Prompts_JA.md`）を使う。ちょっと試すときは、AI に部品の zip を渡し、次の文を貼る。

```
添付の GeoEnclosure の zip にある README.md、API.md、LEDGER_FORMAT.md を先に読む。
計算の前に、問い、測る量、範囲、除外、境目、上限、答え合わせの方法を示す。私が承認するまで計算を実行しない。
承認した条件を保ち、主張・除外・未決を並べ、葉の枚数と体積の割合を報告する。
本番の台帳を新しい result フォルダに書き、次の命令で全葉を点検する。
python -m geoenclosure.check result --leaves all
コマンドの出力と終了コードをそのまま示す。点検が失敗または未実施なら、その旨を報告する。結果の格は DIAGNOSTIC_ONLY とする。

問い：【　】
```

**何を測るかを決めるのは、人の仕事である。** そこを任せきりにすると、答えやすい問いに置き換わっていても気づけない。大事な結果は、別の作り手に、この部品を使わずに作らせて比べる。

## 10　使ってはいけない所

- 安全、人命、お金に関わる判断の、ただ一つの根拠にしない。
- 「GeoEnclosure が認めた」という形で、結論に権威をつけない。認証や保証のしくみではない。
- ほかの人から受け取った台帳は、データとして点検できる。**プログラムのほうは、中を読んでから、隔離した所で流す。**

部品と文書は無保証で、使った結果の責任は使う人にある。くわしくは zip の中の `README.md` の Warnings を読む。

---

文書：CC BY 4.0　部品：MIT　下書き・図・software 1.1 で足した部分：Claude（Anthropic）　software 1.0：ChatGPT（OpenAI）　査読：Gemini（Google）、Codex（OpenAI。直した文の案も）　方針・裁定・公開の判断：著者
