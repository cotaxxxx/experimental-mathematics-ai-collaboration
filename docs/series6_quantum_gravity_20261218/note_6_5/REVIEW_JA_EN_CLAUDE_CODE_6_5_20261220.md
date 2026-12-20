# GeoEnclosure 実験数学 6-5　日本語版と英語版の照合（査読 2：Claude Code）

対象：
- 日本語版 CHAT_DRAFT_EXPERIMENT_6_5_NOTE_JA_20261220.md（jaen_check_6_5 の zip 内）
- 英語版 CHAT_DRAFT_EXPERIMENT_6_5_NOTE_EN_20261220.md（アップロードされた単体ファイル。zip 内のものとバイト単位で同じ）
- 図 figure_6_5_ja.png、figure_6_5_en.png
- 依頼 REQUEST_JA_EN_CHECK_6_5_20261220.md

## 判定：軽微な直しで一致

英語版は日本語版と同じことを言っている。数・主張の強さ・断り・図の凡例で、意味の違いは見つからなかった。

直しを勧めるのは次の 2 点だけで、どちらも英語版の訳の問題ではない。日本語版にも同じ形である。
- §7「示すこと」の 2 つ目が、副題や要旨より強く読める。
- §2 の断りが、要旨の「模型」にない文を指している。

英語版を正本にするなら、両方を同じように直すとよい。

## 依頼の観点ごとの結果

1. **数.** 本文・表・図の数を突き合わせ、すべて対応した。依頼にある 2 か所も、言い方の違いだけで数は同じ。
   - §1 の「2 つか 0」は "two or zero"。
   - §3 の「w を 6 段、a を 6 段」は "up to 6 levels in w … and in a"。
2. **主張の強さ.**
   - **副題・要旨・図の注記：** 「封をした答えが判定した区画で、違う組を数えなかった」は、英語でも "in the cells the sealed answer decided" / "where they decided" と限定がついている。
   - **§7：** 下の指摘 1 を参照。
   - **KEY_DEGENERATE の 21 区画の帯：** 浮動小数点の下見であり証明ではない、という断りは英語でも同じ。
   - **見えたこと 2（偶奇と [8][9]）：** 英語でも次の点が保たれている。
     - 偶奇は数え方から決まり、新しく分かるのは「2 を超えない」ことだけ。
     - [8][9] とは「矛盾しない」と言うにとどめ、仮定は確かめていない。
     - γ = 0 は r = 0 で曲率が発散し、[8] の滑らかさの仮定を満たさない。
   - **§7 の「示さないこと」：** 本題には封をした答えがないこと、γ の項、共通の設計の 3 つの断りは、英語でも同じ強さ。
   - **台帳の範囲：** 局所的な事実であること、unruled = 0、w + 1 > 0 の 1,818 葉は、英語でも同じ。
   - **先行研究：** 「最初だとは主張しない」は "We do not claim to be first"。§2 の「場の方程式の解かを問わない」も訳されている。参照先については指摘 2 を参照。
3. **抜け・足し.** 段落・箇条・表の行・注記を対応させた。抜けや足しは見つからなかった。§8 の 6 項目、§5 の Kerr の列（(0, 0, 1, 1, 1)、F₋ の根は r > 4 に一つ）、区画 (5, 47) と曲線 8、査読 2 の仮説も、英語版に入っている。
4. **用語.** 対応は一貫している。
   - 封をした答え → sealed answer
   - 数えた／判定した → counted / decided
   - 正の束／検算の束 → primary bundle / checking bundle
   - 本題／答え合わせ → main model / check model
   - 光の輪 → light ring。photon orbit は定義の言い換えと文献の言い方に限られる。
   - ISCO 型の点 → ISCO-type point
   - 枝／族 → branch / family。光の輪が σ、時間的な軌道が s で、日英とも同じ。
   - 葉 → leaf。"the last sub-cell of the splitting" と定義している。

   ごく小さな揺れは指摘 3 に書いた。
5. **図.** 日英の図は、塗り分け・枠・目盛りが同じ。対応は次のとおり。
   - パネル題：(a)(b)(c)、正の束、検算の束
   - (b) の凡例：両方 / 検算の束だけ / 正の束だけ / 両方とも未決 → both / checking bundle only / primary bundle only / neither (both undecided)
   - 組の凡例：地平線 2 つ・地平線なし → two horizons / no horizon
   - 下の注記：2 文とも対応

   違いは (b) の凡例の位置だけ。日本語版はパネルの中、英語版はパネルの下にある。意味は変わらない。
6. **英語の読みやすさ.** 大きな問題はない。指摘 4 に、任意の言い換えを 1 つ書いた。

## 指摘

### 1. §7「示すこと」の 2 つ目：判定した区画という限定がない

- **箇所：** §7「示すこと」の 2 つ目の箇条
- **日本語版：** 「答え合わせで、封をした答えと違う組を、どちらの束も数えなかったこと。」
- **英語版：** "In the check model, neither bundle counted a tuple different from the sealed answer."
- **問題：** 日英は一致している。ただし副題・要旨・図の注記にある「封をした答えが判定した区画で」という限定が、ここだけ落ちている。依頼が主張の強さを見るよう挙げた箇所なので、同じ限定に揃えたい。

  封をした答えが判定していない区画もある。そこで束が数えた組は、照らしていない。実際、未決のまま鍵の数に入った区画が、正の束で 2,925、検算の束で 408 ある。限定がないと、そうした区画まで照らしたように読める。
- **どう直すか：**
  - 英語："In the check model, in the cells the sealed answer decided, neither bundle counted a tuple different from the sealed answer."
  - 日本語：「答え合わせで、封をした答えが判定した区画では、封をした答えと違う組を、どちらの束も数えなかったこと。」

### 2. §2 の断りの参照先：要旨の「模型」に場の方程式の話がない

- **箇所：** §2 の最後の箇条
- **日本語版：** 「回転させた計量は、どの場の方程式の解であるかを問わず、計量として与えて数えた（要旨の『模型』の断りを参照）。」
- **英語版：** "The rotated metric was given as a metric and counted, regardless of which field equations it solves (see the caveat under "Model" in the Summary)."
- **問題：** 日英は一致している。ただし要旨の「模型」にある断りは、次の内容だけである。
  - この回し方は模型の選び方の一つ。
  - 漸近的安全性から導いたものではない。
  - Torres [7] が同じ形を作っている。

  場の方程式の解かどうかには触れていないので、読者が参照先を探しても該当する文が見つからない。
- **どう直すか：** 次のどちらか。日英で同じものを選ぶ。
  - (a) 要旨の「模型」の断りに 1 文足す。
    - 英語："… it is not a rotating spacetime derived from asymptotic safety, and we do not ask which field equations it solves."
    - 日本語：「…漸近的安全性から導いたものではなく、どの場の方程式の解であるかも問わない。」
  - (b) §2 の括弧を、実際の内容に合わせて書き換える。
    - 英語："(this way of rotating is one modelling choice; see "Model" in the Summary)"

### 3. 用語のごく小さな揺れ（任意）

- **"sealed answer" と "sealed answers"：**
  - 本文は単数 "the sealed answer" で通している。
  - 図はパネル (c) の題が "sealed answers"、注記が "the sealed answers where they decided" と複数。
  - 日本語は「封をした答え」で数を区別しないので、英語だけの揺れ。どちらでも意味は通る。揃えるなら、本文に合わせて図を単数（"sealed answer" / "where it decided"）にする。
- **"Disagreements" と "conflicting"：**
  - 要旨の表と §3 の結果は "Disagreements"。図の注記は "No conflicting tuple"。
  - 日本語はどちらも「食い違い」。
  - 図を "No disagreeing tuple" にするか、このままにするか。意味は同じなので、直さなくてもよい。

### 4. 英語の読みやすさ（任意）

- **箇所：** §5 の Kerr の列の文 "with F₋ having a single root at r > 4"
- **言い換え案：** "where F₋ has a single root, at r > 4" のほうが自然。意味は変わらない。

## 確かめていないこと

- 依頼の範囲外として、次は見ていない。
  - 数の正しさ（再計算）
  - 文献の識別子（DOI、arXiv 番号、巻・号・頁）。新しい文献 [18]〜[23] の書誌も含む。
  - コードの読み直し
- 本文の数値例は照合しただけで、値は検算していない。
  - w = 3402/28561 などの点
  - (4, 51) の角速度 +0.112／−0.144
  - 監査の浮動小数点の参考値（a = 1.02〜1.2、w = 10⁻⁶〜10⁻³ など）
- 図は 2 枚の PNG を目で比べただけ。図を作るコードや、元データとの対応は確かめていない。
- 日本語版が査読 1〜3 をすべて反映しているかは、この照合の対象外。英語版が日本語版と同じことを言っているかだけを見た。

COMPLETE
