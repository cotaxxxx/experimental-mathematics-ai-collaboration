# GeoEnclosure 実験数学 6-5　英文正本の対照査読

2026-12-20　｜　判定　**直しが要る**

**数値、数式の転記、図の色分けは一致した。** ただし、副題は全区画の判定に成功したように読め、§5 は別々の区画がすべて同一の組だったと述べている。図内の英語には、判定を証明に引き上げる語もある。いずれも発表する結論に関わる。以下の修正には、集計の変更も本番の再実行も必要ない。

対象は `jaen_check_6_5.zip` の改訂日本語版、英文正本案、日英の図 1。単独添付の英文は ZIP 内の英文とバイト単位で同一。行番号は日英とも ZIP 内の 312 行の Markdown による。引用は該当箇所の抜粋で、英文の提案は置き換え用に記した。

## 1　公開前に直す箇所

### 1.1　副題と要旨で、調べた区画と数えた区画を分ける（2、37、39 行）

**日**　「閉じた区画 4,096 個を独立した二つの実装で数え」「区画のすべての (w, a) で 5 つの数がそれぞれ一つに決まり」。

**英**　“Two independent implementations counted 4,096 closed cells” ／ “each of the five numbers is determined uniquely for every (w, a)”。

37 行で `counted` は判定に成功した区画を指す。4,096 は各模型で調べた総数。さらに、各点で組が一つに決まっても、点から点へ組が変わる可能性が残る。区画全体で同じ組を要求することを明記したい。日本語の副題も「閉じた区画 4,096 個を独立した二つの実装で調べ」に揃える。

**副題案**

> Two independent implementations examined 4,096 closed cells per model and agreed on the tuple for every cell they both counted. Among check-model cells marked COUNTED in the sealed answer key, neither implementation reported a conflicting tuple.

**37 行案**

> A cell is **counted** only if a single tuple is shown to hold throughout the closed cell and every counted root is shown to be simple for every parameter pair in that cell. Otherwise, the cell is left undecided.

**39 行冒頭案**

> We examined the same 4,096 cells with γ set to 0 in m(r).

### 1.2　§5 で「区画ごとに二つの結果が一致」を明記する（177 行）

**日**　「両方が数えた 2,536 区画は、すべて同じ組だった」。

**英**　“the 2,536 cells counted by both all had the same tuple.”

英語の主語は 2,536 区画で、全区画に共通する一つの組があったという意味になる。図 1(a) と (b) を重ねると、両方が数えた区画には **6 種類**ある。少なくとも一方が数えた範囲では、検算の束だけが数えた (0,0,2,2,1) の 14 区画を含めて 7 種類になる。例えば (2,1,1,1,1) が 135 区画、(0,0,0,0,0) が 1,458 区画ある。同じ組を返したのは各区画における二つの束である。日本語も「両方が数えた 2,536 区画のそれぞれで、二つの束の組が一致した」とすると明確。

**差し替え案**

> The two bundles returned identical tuples in each of the 2,536 cells they both counted.

### 1.3　要旨と §7 で封をした答えとの比較対象を限定する（57、61、63、87、196、227 行）

**日**　要旨は「封をした答えが判定した区画（COUNTED）」「どちらもすべて同じ組だった」。§7 は「封をした答えと違う組を、どちらの束も数えなかった」。

**英**　要旨は “and all had the same tuple”、§7 は “neither bundle counted a tuple different from the sealed answer.”

61 行も 177 行と同じ誤読を招く。§7 は日英とも比較できた範囲を落としている。正の束の 871 区画中 848、検算の束の 3,436 区画中 3,365 が、封をした答えと区画単位で比較できた数である。§5 の分類表の区別を結論まで保ちたい。

**61 行案**

> The sealed answer key marked 3,773 cells as COUNTED. Of these, the primary bundle counted 848 and the checking bundle counted 3,365. Each bundle matched the key in every cell it counted within this subset. The key classified the remaining 323 cells as undecided for one of three reasons.

**63 行末尾案**

> The primary bundle counted 23 of these cells and the checking bundle counted 50. In each case, the reported tuple matched all 25 interior samples for that cell.

**§7 第 2 項案**

> In the check model, each bundle agreed with the sealed answer key wherever the bundle counted the cell and the key marked it as COUNTED. For KEY_SPECIAL cells, comparisons were limited to the 5 × 5 interior samples. No reference tuple was available for KEY_DEGENERATE cells.

**表と本文図注の短い表現**　57 行は “Tuple mismatches in cells counted by a bundle and marked COUNTED by the key”、196 行は “Each bundle matched the key in every cell compared.” とする。87 行は下記の図注案の第 1〜3 文を使える。

### 1.4　図 1(c) の英語画像から “proved” を外す（図内最下段、本文 22、85、125、245 行）

**日**　「区画全体で組が決まると示した区画だけを塗った」。

**英**　図内は “cells proved to have one tuple throughout”。本文 85 行は “shown to be unique over the whole cell (COUNTED)”。

“proved” は英語画像で加わった強い主張。§2 が正確とするのは有理区間による交点の分離で、組の評価には 80 桁の計算と許容誤差を使う。画像単独でも証拠の格が伝わるよう、状態名を使う。既存の軸、色、数値はそのままでよい。

**図内の差し替え案**　(c) 左の表題は “(c) Check model γ = 0 — sealed answer key”。下端の組と区画の定義に続く部分を次に替える。

> The bundles agreed on every cell counted by both. In (c), the left panel colours only cells marked COUNTED in the sealed key. Neither bundle reported a conflicting tuple for those cells. White denotes an undecided cell and need not indicate a physical boundary.

**本文 85 行末尾案**

> The left panel shows a colour only where the sealed answer key assigns a single tuple to the entire cell (COUNTED).

## 2　意味のずれと誤読を防ぐ修正

### 2.1　題名と要旨の模型説明（1、30、139 行）

**日**　「赤道面を……区画ごとに数える」「w = 0 の列は Kerr、a = 0 の行は回さない 6-1 の模型」。

**英**　“Counting the Equatorial Plane” ／ “The column w = 0 is Kerr, and the row a = 0 is the unrotated model of 6-1.”

区画が属するのは (w, a) 平面である。Kerr に一致するのは第 1 列の左辺で、列の内部には w > 0 の点がある。a = 0 も同様。日英とも §5 の「接する列・行」が正確である。

**題名案**

> GeoEnclosure Experimental Mathematics 6-5 — Mapping Horizons, Equatorial Light Rings and ISCO-Type Points in a Rotating Quantum-Corrected Model Using Five Counts per Parameter Cell

**30 行案**

> Along the edge w = 0 the model reduces to Kerr. Along the edge a = 0 it reduces to the nonrotating model of 6-1.

**139 行括弧内案**

> up to 6 levels in w for cells touching w = 0 and up to 6 levels in a for cells touching a = 0

### 2.2　要旨の枝と族、判定対象の範囲（64、69〜71 行）

**日**　「逆行の角速度の分母 r = ak」「プラス枝には光の輪も ISCO 型の点もなく」。

**英**　“the retrograde angular-velocity denominator r = ak” ／ “the plus branch has no light ring and no ISCO-type point”。

分母は r − ak で、r = ak はその零点条件。さらに、光の式の枝 σ と時間的円軌道の族 s は定義が違う。保存角運動量と座標角速度の区別を保つため、プラス側もマイナス側と同様に書き分ける。

**64 行の該当句案**

> the factor I₅ obtained from the condition r − ak = 0, where the denominator of Ω₋ vanishes

**71 行の組の説明案**

> For (0, 0, 2, 0, 1), there are no light rings on the plus branch and two on the minus branch. There are no ISCO-type points in the prograde family and one in the retrograde family.

69、70 行は見出しだけを読むと全域の主張に見える。本文の「数えた区画」を見出しにも残すなら、“All counted cells with horizons lie in the lower left.” と “In counted cells without horizons, each branch had zero or two light rings.” が使える。

### 2.3　§1 の先行研究 [16]（97 行）

**日**　「像の中に内側の光の輪の組が現れる」。

**英**　“a pair of inner light rings appears in the image”。

日本語の「組」は個数を指定していない。“a pair” はちょうど二つと限定する。直前の「2 つか 0」は光の球面の数である。また、この文は画像上の輪を扱うので、赤道面の円軌道を表す light ring と区別できる。ここでは原文との対応だけを判断した。

**該当句案**

> a set of inner photon rings appears in the image

### 2.4　§2 の重根と時間的円軌道の定義（107〜109 行）

**日**　「二乗した式は a = 0 で重根になり」「円軌道があるのは k² > 0 の所」。続く段落は k² = 0 で Ω = 0 の円軌道が残る可能性に触れる。

**英**　“The squared equation has a double root at a = 0” ／ “Circular orbits exist where k² > 0.”

“a double root” は解が必ず存在し、その重複度が 2 だと読める。二乗に伴う性質を条件付きで書く。k² > 0 は本稿の二つの族を数えるための条件の一つで、時間的条件は別に必要である。

**107 行案**

> At a = 0, the squared equation reduces to G² = 0, so each simple zero of G becomes a double zero. Squaring also removes the branch label. Both bundles therefore counted roots of the original equations F_σ = 0.

**108 行案**

> For the two families of timelike circular orbits considered here, we require k² > 0 and impose the timelike condition given below.

### 2.5　§2 の E = E′ = 0 の例（111 行）

**日**　「E_s = 0 と dE_s/dr = 0 が同時に起こる点（例……E″ ≠ 0）は数える単根なので」。

**英**　“A point where E_s = 0 and dE_s/dr = 0 occur together … is a simple root to be counted”。

両言語とも同時零点なら常に単根だと読める。例で E′ が単根となる根拠は E″ ≠ 0 である。また、E_s ≠ 0 を窓に要求するのは検算の束で、両方の束が未決だったことはこの例での観測結果である。

**差し替え案**

> On the prograde family at w = 0, a = √(32/27) and r = 2/3, we have u = 1/18, E = E′ = 0 and E″ ≠ 0. Thus E′ has a simple zero that meets the counting definition. The checking bundle requires E ≠ 0 throughout a root window, so it cannot accept a window containing this zero. Both bundles left cell (0, 55) undecided in both models.

### 2.6　§2 の断り（116〜118 行）

**日**　「ISCO 型の点は dE_s/dr = 0 の単根の数」「どの場の方程式の解であるかを問わず、計量として与えて数えた」。

**英**　“ISCO-type points are the number of simple roots” ／ “The rotated metric was given as a metric and counted, regardless of which field equations it solves”。

点と個数、計量と数える対象を分ける。場の方程式についての断りは訳出されている。“if any” を補うと、何らかの方程式を解いたという前提も置かずに済む。

**差し替え案**

> We restrict the orbital counts to equatorial circular geodesics. We exclude off-equatorial orbits, particle spin and luminous matter.
>
> The counts i₊ and i₋ give the numbers of simple zeros of dE_s/dr in the respective admissible domains. They do not establish radial or vertical stability, identify the stable intervals or locate the innermost stable circular orbit.
>
> We take the rotating metric as given and do not investigate which field equations, if any, it satisfies.

### 2.7　§2 の 80 桁と §3 の窓の両端（123、133 行）

**日**　「組を 80 桁で求めた」「各窓の両端の符号の反転」。

**英**　“the tuple was computed to 80 digits” ／ “the sign change at both ends of each window”。

前者は整数の組に対して 80 桁の正確さを保証したように読める。後者は二つの端点でそれぞれ符号が変わるように読める。§2 の判定手順と §3 の検算の束の説明に揃える。

**123 行の該当句案**　“the tuple was evaluated using 80-digit arithmetic”

**133 行の該当句案**　“opposite signs at the two endpoints of each root window”

### 2.8　§4 の照合対象と §8 の公開予定（160、259、263 行）

**日**　「表は……封をした答えと突き合わせた」「使った zip……を一式に入れる」。

**英**　“The tables … were compared with the sealed answer.” ／ “The zip used … is included in the package.”

§4 の末尾だけでは、本題にも封をした答えがあったように読める。§8 は予定を収録済みと書いており、§9 の “is planned to contain” と時制がずれる。

**160 行案**

> We opened the tables after recording their hashes. We compared the check-model results with the sealed answer key and the main-model results with the sealed floating-point preview.

**259 行案**

> We plan to include the ZIP archive used in the experiment (SHA-256 da05664f…8193c3) in the release package.

### 2.9　§8 の修正内容と原因の範囲（251、258 行）

**日**　「32 分割の最後の端の丸め」「試験の書き方」「実装の監査で特定した制約の一つ」。

**英**　“the end-point rounding of the final 32-way split” ／ “the wording of a test” ／ “behind the primary bundle’s failure to count (0, 0, 2, 0, 1)”。

「最後」が修飾するのは端点。“wording” は文言だけの修正に狭める。最後の文は模型を省き、原因を特定したようにも読める。本題では正の束も 15 区画を数えており、要旨は失敗箇所別の集計がないことまで明記している。

**251 行案**

> Other fixes concerned rounding at the last endpoint of a subdivision into 32 parts, a gap in the argument for r ≥ 32 and how one test was written.

**258 行末尾案**

> The implementation audit identified this as one constraint relevant to the primary bundle’s failure to count any (0, 0, 2, 0, 1) cells in the check model. No breakdown of failures by cause was recorded.

### 2.10　§7 の結論の第 3 項（228 行）

**日**　「本題の数えた区画に現れた組が 7 種類で、それらが平面のどこにあるか」。

**英**　“The tuples appearing in the counted cells of the main model are seven kinds, and where they lie in the plane.”

後半の “and where …” を受ける動詞がない。判定済みの区画に限って、組の種類と分布を示したと読める形にする。

**差し替え案**

> For the main model, we identified seven distinct tuples in the counted cells and mapped where each occurred in the (w, a) plane.

## 3　依頼項目別の照合記録

### 数字と式

日英とも 312 行、空行を除き 244 行。各行の対応を読み、数字の表記と順序、表の行列、記号、区画番号とその説明を照合した。数値の転記違いは見つからなかった。

| 項目 | 照合した内容 |
|---|---|
| 区画と割合 | 64 × 64、区画端の分母 40 と 256、係数 5、両模型の集計、94.6%、62.0%、85.1%、21.3%、83.9%、約 37.0% が一致 |
| 組と位置 | 本文の数値 5 項組の延べ 40 箇所、区画番号の組の延べ 7 箇所が対応。§5 の各列の値も一致 |
| 式と有理数 | H、G、F_σ、P₁₂、A_k、D_{u,s}、Ĝ_s、I_s、J_s、I₅ の係数・符号・指数が対応。3402/28561、189/169、63/169、1/3、√(32/27)、2/3、1/18 も一致 |
| 曲線・試行・時刻 | 曲線 6 と 8、(5, 47)、(40, 0)、9 × 9、5 × 5、試行の分子と分母、562 件、15:42 JST、正 310／611 秒、検算 465／854 秒が一致 |
| 台帳・記録 | 証人 9、観測式 52、規則 432。葉 16,211／27,331、主張 4,908／2,022、うち本題 1,818 と残り 3,090。§6 のハッシュ略記 8 件と §8 の 1 件が一致 |
| 数字を語で表した箇所 | §1 の “two or zero” は「2 つか 0」。§3 の “up to 6 levels” は w と a の両方に掛かる。値の欠落はない |

### 図と本文

日英 PNG の 5 面の各描画領域を比較し、色の相違は 0 画素。さらに、凡例の色を使い、各面の 64 × 64 区画の中心を読み取った。単独添付の英文 WebP と英文 PNG の分類も **20,480 箇所すべてで一致**した。これは画像と本文の突き合わせである。

| 図 | 図から読めた内訳 | 本文との対応 |
|---|---|---|
| (a) 本題 | §5 の組の順で 189、4、14、743、12、1,063、1,462。白 609 | 少なくとも一方が数えた 3,487 区画 |
| (b) 本題 | 両方 2,536、検算のみ 948、正のみ 3、両方未決 609 | 正のみの黒 3 区画も (9, 0)、(9, 1)、(9, 20) と一致 |
| (c) 答え合わせ | 左 3,773、中央 871、右 3,436 区画に色。白は順に 323、3,225、660 | 左と中央で 848、左と右で 3,365、中央と右で 867 区画が共通して着色。各比較の異色は 0 |

軸、γ、区画式、7 種の組、(b) の 4 分類と白の説明は対応している。(c) 左の白からは、未決の三つの理由を区別できない。区別は本文の表を参照する。

**配布時の確認点（80 行）**　日英の Markdown はともに `figure_6_5/` の下を参照するが、照合用 ZIP の PNG は Markdown と同じ階層にある。この ZIP をそのまま開くと相対リンクが切れる。公開版に同名のサブフォルダを設ける場合、本文のリンクは現状でよい。同じ階層のまま配布する場合は `![Figure 1](figure_6_5_en.png)` と `![図 1](figure_6_5_ja.png)` に替える。

### 主張の強さ・抜け・用語

- **要旨の KEY_DEGENERATE**　22 区画に確定の比較対象がないこと、検算が数えた 21 区画、曲線 6 と 8 の扱い、二つの浮動小数点調査と区画全体の証明との区別は保持されている。残る (40, 0) の両方未決もある。
- **光の輪と [8][9]**　単根と両端の符号による偶奇、データで見えた「どの枝も 2 を超えなかった」、仮定や安定性の未確認、赤道面の個数を両結果から決められないこと、γ = 0 の滑らかさの留保が対応する。
- **§1、§2、§7**　[18]〜[23] の追加、先行研究の調べの限界、先取権を主張しないこと、場の方程式の断り、本題に封をした答えがないこと、γ = 0 では γ を含む項を試せないこと、共通設計に由来する限界がすべてある。
- **台帳**　要旨、§6、§7 は局所条件の再生と根の総数の保証を区別している。`unruled = 0`、1,818 葉の規則が w + 1 > 0 だけを要求すること、残る 3,090 葉も窓外の除外を保証しないことは同じ。
- **用語**　primary bundle / checking bundle、main model / check model、ISCO-type point、leaf の対応は概ね安定。42 行の sub-cell は leaf の説明である。封をした答え全体は最初に sealed answer key と呼び、以後は the key、個々の組は reference tuple とすれば、集合と一つの組を区別できる。§5 の Either は At least one bundle とすると両方を含むことが明瞭になる。
- **抜けと足し**　節、表、箇条書き、AI 利用の開示、文献 23 件に、対応する文や項目の丸ごとの欠落は見当たらない。正本と参考訳の表示の違いは意図に沿う。意味が増減した語句と両言語に共通する曖昧さは上記に分けて記した。

## 4　今回確かめていないこと

依頼の範囲に従い、数式の導出や実験数値自体の正しさ、文献の識別子と原論文の記述、台本・実装・台帳の内容、実行記録のハッシュの再計算は再検証していない。図の集計は添付画像の読み取りによる。公開用の最終一式の構成も未確認である。

COMPLETE
