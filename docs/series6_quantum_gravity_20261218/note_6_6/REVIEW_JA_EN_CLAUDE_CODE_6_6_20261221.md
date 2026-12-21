# 実験数学 6-6 短報：日本語版と英語版の照合（Claude Code）

2026-12-21 · 依頼書 `REQUEST_JA_EN_CHECK_6_6_20261221.md` への返答

照合したもの：
- 日本語版 `CHAT_DRAFT_EXPERIMENT_6_6_NOTE_JA_20261221.md`（324 行）
- 英語版 `CHAT_DRAFT_EXPERIMENT_6_6_NOTE_EN_20261221.md`（324 行）
- 英語の図 `figure_6_6_en.png`

## 判定

**軽微な直しで一致**

- 主張の強さ、事前と事後の区別、条件の付け方は、どの節でも日本語版と同じです。
- 抜けた文も、足された文もありません。
- 直してほしいのは、英語として誤読されうる所と、用語の揃いの数か所です。
- うち一つ（§1 の「虚部が小さい」）は、英語では減衰の向きを逆に読まれうるので、先に直すことを勧めます。

## 機械で確かめたこと（人の目による確かめの補助）

1. 節ごとに、数字の多重集合を比べた。15 の節が一対一に対応する。日本語版だけにある数字は、次の語の言い換えだけだった。
   - 「0」（副題）→ in no cell / no error
   - 「6 本目」→ sixth、「1 回」→ one run
   - 「1 次の WKB」→ first-order WKB、「0 になる例」→ two, then zero
   - 「1 プロセス」→ one process、「反例は 0」→ no counterexample、「1 点」→ single corner

   英語版だけにある数字はない。
2. 文献 [1]〜[18] の 18 行は、文字単位で同じ。
3. 逆引用符の中の文字列（ファイル名、SHA-256）と、7 桁以上の 16 進の文字列（commit 415b7d0・5e4b5b3、zip の SHA-256）は、両版で同じ集合だった。

## 人の目で確かめたこと（依頼の 1〜3）

- **数：** 依頼の 1 に挙がった対象をすべて、一つずつ目で突き合わせた。違いはなかった。
  - 区画数と組、列の番号（0・32・39・40・44・45、i = 3〜7、i = 1〜8）
  - 式：P、G_Ω、G_λ、K、A、B、S、T、J、F、∂_w F、∂_γ F
  - 値と係数：w* = 0.8144166…、q < 0.9025…、展開の四つの係数、∂P/∂x = 243、∂P/∂w = 135 + 54γ
  - [5] との照合：w = 118/(15πM²)、−1652/135、59/27、−1298/405
  - 時間（10・3・64・39・42・28・58・176 秒）と 12-21 18:59
  - 葉の数（4,764/6,033、4,096/6,208）
  - 未決の理由の内訳（460 + 116 + 100 + 64 + 11 = 751、242 + 205 = 447）
- **主張の強さ：** 依頼の 2 の項目は、どれも日本語版と同じ強さだった。
  - **題名と副題：** 「全域で」は Everywhere、「証明した」は Then Proved / proved without a perturbative expansion。
  - **先取：** 要旨 l.66 と §7 l.218 の両方にある。専門家でないこと、調査が網羅的でないこと、§10 の命題を含むこと、既報が優先することが、すべて訳されている。
  - **事前と事後：**「計算の前に分かっていたこと」は Q だけ。§10 は "Read it apart from both the prior design and the sealed RN answer"。§10 l.290 は "not an answer check under the sealing rules"。
  - **第三の束：** 要旨・§3・§4・§5・§8 で、開封の後に届いたこと、結果を見ていないこと、比べ合わせに入らないことが書かれている。
  - **第四の盲検の束としては扱わないこと：** l.290 にある。
  - **CSV の件数：** §6 l.202 で "does not prove that the CSVs at opening are the same files"。
  - **台帳の再生：** §5 l.191 で "In all claimed leaves (… of 6,033 leaves …)" と "The remaining leaves are undecided leaves"。
  - **示さないこと：** §7 の 4 項がそろっている。
  - **§1 の表：** 「既知」は Known、「一致」は agree、「見つからなかった」は We found no earlier proof。強さは同じ。
- **抜けと足し：** 段落・箇条・表の行は、両版で同数で同じ順だった。

## 指摘

### A　英語として誤読されうる所

**A1　副題：三つの実装に both**
- 日本語版：「三つの別々の実装で数えた区画どうしの食い違いは 0」
- 英語版："Three separately built implementations disagreed in no cell that they both counted"
- 問題：三つの主語に both が付いており、文法が崩れている。二つの実装の組ごとの比べ（日本語版の「区画どうし」）が読み取りにくい。
- 直し："Three separately built implementations disagreed in no cell counted by more than one of them, and made no error against the sealed answer."

**A2　§1「量子補正の模型」の段落：虚部が小さい（減衰の向き）**
- 日本語版：「実部は Schwarzschild より大きく、虚部（減衰）は小さくなる向きで」
- 英語版："The real part is larger than for Schwarzschild and the imaginary part (damping) smaller"
- 問題：e^{−iωt} の取り方では Im ω < 0 である。このため "the imaginary part … smaller" は、字義どおりには「より負になる」、つまり減衰が速いとも読める。本稿の結論と逆の向きである。
- 直し："… and the magnitude of the imaginary part (the damping rate) smaller"
- 日本語版も「虚部の大きさ（減衰の速さ）は小さくなる」と揃えることを勧める。

**A3　要旨「三つの束」：covers が動詞に読める**
- 日本語版：「台帳の新しい形 0.5（覆い：数えた根の個数を台帳だけから確かめられる記録）を、本番で初めて使った」
- 英語版："It was the first production use of ledger format 0.5 (covers: records from which …)"
- 問題："covers:" が動詞の三人称単数に読める。
- 直し："… ledger format 0.5, whose *covers* are records from which the number of counted roots can be checked from the ledger alone."
- あわせて、日本語版の「新しい」を英語版でも訳すとよい（"the new ledger format 0.5"）。意味の差は小さい。

**A4　§10 の証明の後の段落：arbitrary**
- 日本語版：「任意の有理数 (w, γ, x) の 300 点で正確に確かめた」
- 英語版："checked the identities of steps 2–4 exactly at 300 arbitrary rational points"
- 問題："arbitrary" は「どれでも」の意味が強い。どう選んだかが伝わらない。
- 直し：無作為に選んだのなら "300 randomly chosen rational points"。日本語版も「無作為に選んだ有理数の 300 点」とする。選び方は監査の記録で確かめてほしい。

**A5　要旨「見えたこと」の 4 項目め：proved がぶら下がっている**
- 英語版："What this note newly shows is that the Lyapunov exponent … lies strictly below the Schwarzschild value …, proved without a perturbative expansion (§10)."
- 問題："proved" が何に掛かるかが曖昧である。
- 直し（意味は日本語版と同じ）："What is new in this note is a proof, without a perturbative expansion, that the Lyapunov exponent of the outer unstable light ring lies strictly below the Schwarzschild value over the whole two-parameter domain (§10)."

**A6　要旨「問い」：[1] で始まる段落**
- 英語版 l.26 は "[1] (the leading formula in [1] uses ℓ …)" で始まる。式の後の段落が文献番号から始まるので、読みにくい。
- 直し：式の前の文の終わりに [1] を移す（"… and fixed overtone number n [1],"）。l.26 は "(The leading formula in [1] uses ℓ …)" で始める。

### B　用語の揃い

**B1　Check が四つの意味で使われている**
- 英語版で "Check" は次の四つを指している。
  - RN の模型（"For the check model", "RN (check)", "Check (RN)", 図の題 "Check (Reissner–Nordström)"）
  - 答え合わせ（l.44 の見出し "**Check.**"、l.58 の "Check: against the 3,712 cells …"）
  - 検算の束（checker bundle）
  - §6 の見出し "What was checked"
- 問題："Check (RN)" と "checker bundle" が近くに並ぶと取り違えやすい。日本語版は「答え合わせ」で揃っている。
- 直し：
  - RN の模型は "check model"。表は "RN (check model)"。
  - 答え合わせは "answer check"。l.44 は "**Answer check.**"、l.58 は "Answer check:"、§5 は "**Answer check (RN):**"。
  - 図の右の題は "Check model (Reissner–Nordström)"。

**B2　sealed answer の呼び方**
- 英語版は次のように呼び方が揺れている。
  - l.59 "0 errors against the RN answer"
  - l.181 "the same tuple as the answer"
- 直し：どちらも "sealed answer" に揃える。本題の "correct answer"（§10）との区別がはっきりする。

**B3　§10 の表の "decided in total"**
- 英語版では、束が「数えた」（counted）、答えが「判定した」（decided）と使い分けている。
- §10 の表の行 "decided in total" は、束の和の列（3,649、3,669）にも掛かっている。
- 直し："counted / decided in total"。日本語版も「判定できた合計」を「数えた・判定した合計」にすると揃う。小さな点である。

**B4　§1 の表の 6 行目 "Places our (0, 1, 1) band"**
- 日本語版の「本稿の (0, 1, 1) の帯の位置づけ」（先行研究が帯の文脈を与える）の意味が伝わりにくい。
- 直し："Context for our (0, 1, 1) band"

上のほかの用語は揃っていた。
- primary／checker／third bundle、main model
- light ring（photon sphere は [17] の言い換えの 1 か所だけ）、outer unstable light ring
- damping（decay は使っていない。"dies away" は問いの導入の 1 か所）
- cell／sub-cell／leaf、static region
- 𝒟 と D(x)

### C　両版に共通の点（JA/EN の差ではない。直すなら両方）

**C1　題名の「全域で」／Everywhere**
- 両版とも、題名に条件がない。w > 0、γ ≥ 0、外側の不安定な光の輪であること、単根であること。
- w = 0 の辺では等号である。英語の "Everywhere" は、半径の全域やすべてのモードと読まれる余地が日本語より少し広い。
- 条件は副題・要旨・§10 にあるので、このままでも誤りではない。
- 直すなら："… Slower than Schwarzschild over the Whole Parameter Plane"／「母数の全域で」。

**C2　「この命題から区画ごとの正しい答えが決まる」**
- 要旨 l.68 と §10 l.290 にある。実際には、命題に加えて二頂点の論法（J、F の単調性）が要る。
- 直し："This proposition, together with the two-corner argument of §10, fixes …"／「この命題と §10 の二頂点の論法から」。

**C3　§7「示すこと」の第三の実装**
- 両版の記述：
  - §7："built after unsealing"／「開封の後に…作られた」
  - 要旨と §4："arrived after"／「届いた」
- 作った時点が記録で確かめられないなら、"delivered after unsealing"／「開封の後に届いた」に揃える。

## 図

英語の図を、英語版の本文と突き合わせた。

- **題と凡例：** 本文と合っていた。
  - 左右の題：Main model／Check。
  - 凡例の 5 項目（色の付いた組 4 つと undecided）が、§5 の表の「読み」と同じ意味で書かれている。
  - 注の "Union of the two bundles (0 disagreements where both counted)" は、本文の図の説明と同じ。
  - 注の "Every cell judged to have a light ring has Q > 1/2" は、要旨 l.60 と同じ。
- **破線：** w ≈ 0.814、1、9/8 にある。§2 の未決の列と合う。
- **RN の列：** 目で数えた。
  - 紫 28 列 × 64 = 1,792、紺 5 列 = 320、桃 3 列 = 192、緑 18 列 = 1,152。
  - 未決は 10 列 = 640（列 0・1、30〜33、39・40、44・45）。
  - §5 の表（二つの束の和）と合う。
- **直すとよい点：** B1 に合わせて、右の題を "Check model (Reissner–Nordström)" にする。

## 確かめていないこと

- **日本語の図 `figure_6_6_ja.png`：** 今回は受け取っていない（添付は英語の図だけ）。このため、日本語の図と英語の図のラベル・凡例・注の照合（依頼の 5 の前半）はしていない。
- **図の列の数え方：** 色の境を目で読んだもので、画素からは数えていない。
- **依頼書が対象外とした項目：** 数そのものの正しさ、証明、文献の識別子、台本は、今回は見直していない。いずれも前回までの査読と照合で確かめたものである。

COMPLETE
