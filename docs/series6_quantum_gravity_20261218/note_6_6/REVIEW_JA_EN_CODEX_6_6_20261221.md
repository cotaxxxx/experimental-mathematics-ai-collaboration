# GeoEnclosure 実験数学 6-6　日英照合報告

2026-12-21　｜　ChatGPT（OpenAI）　｜　**判定　軽微な直しで一致**

照合対象は日本語参考訳 CHAT_DRAFT_EXPERIMENT_6_6_NOTE_JA_20261221(3).md と英語正本案 CHAT_DRAFT_EXPERIMENT_6_6_NOTE_EN_20261221.md。両版とも 323 行で、以下の行番号は共通である。

**数値、式、表の組、先取を主張しない旨、§10 の命題の仮定と結論は一致する。** 一方の版だけにある実質的な段落・実験結果は見当たらない。最も重要なのは、三実装の各組の照合と和集合の照合を英語でも一意に読めるようにすること。日英に共通する要約の問題を翻訳の差と分けた。

## 1　英語正本で意味を明確にする箇所

### 1. 副題 2 行　比較は実装の組ごとに行う

- 日本語「三つの別々の実装で数えた区画どうしの食い違いは 0、答え合わせの誤りも 0」
- 英語 “Three separately built implementations disagreed in no cell that they both counted, and made no error against the sealed answer.”
- 三者が主語なのに both を使うため、どの二者か分からない。封の対象と開封後の照合も区別する。
- 英語案 “Each pair of implementations agreed on every cell both counted. All three matched the sealed RN answer wherever they returned a tuple. The third implementation was checked after unsealing.”

### 2. 要旨 68 行、§10 280・290 行　三実装の和集合

- 日本語「三つの束が数えた区画は、どれも」「三つの束の数えた区画」
- 英語 “Every cell counted by the three bundles” / “the cells counted by the three bundles”
- §5 の “counted by all three bundles” は共通部分 3,345 区画。ここは少なくとも一つが数えた 3,669 区画。英語も日本語も明記する。
- 英語案 “Every tuple reported by any of the three bundles agreed with the post-unsealing reference classification. Together, the bundles counted 3,669 distinct cells.”
- 日本語案「三つの束の少なくとも一つが数えた 3,669 区画で、各束の組はすべて開封後の解析による判定と一致した。」

### 3. 要旨 22 行　減衰する対象

- 日本語「ブラックホールを揺らすと、決まった振動数で、決まった速さで減衰しながら鳴る」
- 英語 “A perturbed black hole rings at definite frequencies and dies away at definite rates”
- dies away の主語が black hole になっている。減衰するのは振動。
- 英語案 “After a black hole is perturbed, its ringdown can be described by quasinormal modes, each with a characteristic frequency and damping rate.”

### 4. §1 90 行　既報の調査範囲

- 日本語「二つの母数の全域で、展開に依らず示した既報は見つからなかった」
- 英語 “We found no earlier proof over the whole two-parameter domain without expansion”
- 「既報」を proof に絞り、何を展開しないのかも略している。66 行の限定に合わせる。
- 英語案 “Our search found no earlier work establishing this inequality throughout the stated domain without a perturbative expansion.”

### 5. §2 110 行　極大・極小

- 日本語「V の極大」「極小」
- 英語 “a maximum of V” / “a minimum”
- 大域的最大・最小と誤読される。日本語どおり “a local maximum of V” / “a local minimum of V” とする。

### 6. §5 194 行　未決理由の件数

- 日本語「w = 0 の列 64」「地平線の窓の上の P < 0 が示せない 11」
- 英語 “column w = 0 64” / “P < 0 not shown on the horizon window 11”
- 数が式や窓の番号に見える。数を先に置く。
- 英語案 “Of the 751 undecided cells in the main model, 460 had unresolved signs, 116 had an inconclusive light-ring scan, 100 had an inconclusive horizon scan, 64 touched w = 0, and 11 lacked a verification of P < 0 throughout the outer-horizon window. For RN, 832 cells were undecided.”

### 7. §8 227 行　CSV の同一性

- 日本語「§6 の件数の確かめで補った」
- 英語 “This was covered by the count check of §6.”
- covered は欠落を完全に補えたとも読める。202 行の「件数の一致はファイルの同一性の証明にならない」を維持する。
- 英語案 “The count check in §6 provided a partial cross-check. It could not establish file identity.”

### 8. §9 232・240 行　公開の一式に何が含まれるか

- 日本語「次を置く」「公開の一式には、相対パスで動く版を別に添える」「再現の一式に入れる」
- 英語 “holds” / “The public package adds a version …” / “go into the reproduction package”
- 英語は収録済みとも読める。予定として述べる場合は “The public package will also include a version that uses relative paths. The reproducibility package will contain all three bundles and their production outputs.” とする。収録済みなら現在形でよい。

## 2　両版に共通する範囲・表記の注意

以下は翻訳の相違ではない。依頼書で指定された主張の範囲と、本文内の表記の一貫性に限って挙げる。

| 箇所 | 日本語 | 英語 | 両版での修正 |
|---|---|---|---|
| 題名、66・211・212 行 | 「全域」「数えた区画では」「Q > 1/2」 | “Everywhere”, “In counted cells”, “Q > 1/2” | §10 の条件を副題にも示す。211 行に w > 0 を戻し、212 行は「光の輪ありと判定した 672 区画」／“the 672 counted cells with an outer unstable light ring” とする。 |
| 題名 | 「符号を 4,096 区画で数え」 | “Signs … Counted on 4,096 Cells” | 全区画で符号を確定したと読める。調べた対象は各模型 4,096 区画。「各模型で 4,096 区画を調べ」／“We examined 4,096 closed cells per model.” とする。 |
| 64・123 行 | 「q < 0.9025…」「λ の符号」 | “q < 0.9025…” / “the sign of λ” | 丸め値なら q* ≈ 0.9025 として q < q* と書く。両版とも「λ − λ_S の符号」／“the sign of λ − λ_S”。64 行の比較範囲を 0 < w < w* と w* < w < 9/8 に限定する。 |
| 68・290 行 | 「この命題から」「その証明から」 | “This proposition fixes …” / “The proof fixed …” | §10 は符号の命題と根数の二頂点判定を併用する。「命題と二頂点の判定を組み合わせて」／“Together, the proposition and the two-corner test determine the reference classification.” |
| 80 行 | 「虚部（減衰）は小さく」 | “the imaginary part (damping) smaller” | 22 行の時間規約に合わせ、「虚部の絶対値」／“the magnitude of the imaginary part” とする。 |
| 160・210 行 | 「開封の後に届いた」「開封の後に…作られた」 | “arrived after …” / “built after unsealing” | 到着時点と作成時点は異なる。§4 に揃え「結果を見ずに作られ、開封後に届いた」／“developed without access to the results and received after unsealing”。 |
| 212 行 | 「減衰の向きが…入れ替わる」 | “the direction of damping reverses” | 減衰から増幅への転換とも読める。「Schwarzschild との大小が入れ替わる」／“the damping rate crosses the Schwarzschild value”。 |
| 216 行 | 「光の輪の存在そのもの」 | “the existence of a light ring itself” | 命題単独の限界と §10 後半を分ける。「命題だけでは存在は示さない」／“The proposition alone does not establish existence. The two-corner test addresses existence and root counts separately.” |
| 288 行 | 「Ω_c で 59/27、λ で −1298/405」 | “59/27 for Ω_c and −1298/405 for λ” | 286 行に揃え、両版とも Ω_c/Ω_S、λ/λ_S と明記する。 |

### 題名・副題の対訳案

**日本語**

GeoEnclosure 実験数学 6-6　量子補正模型の外側の不安定な光の輪では、減衰は Schwarzschild より遅い

w > 0、γ ≥ 0 で、静的な外部領域にある最外の光の輪が存在し、光の輪の方程式の単根である場合を扱う。各模型で 4,096 区画を調べ、開封後に三つの不等式を摂動展開を使わずに証明した。

**English**

GeoEnclosure Experimental Mathematics 6-6 — Slower Damping at the Outer Unstable Light Ring in the Quantum-Corrected Model than in Schwarzschild

For w > 0 and γ ≥ 0, the comparison applies wherever the outermost light ring in the static exterior exists and corresponds to a simple root. We examined 4,096 closed cells per model. After unsealing, we proved the three inequalities without a perturbative expansion.

この案を使う場合は、現副題の三実装の一致と RN の照合を要旨に残す。

## 3　照合済みの内容

- 323 行の対応を追い、式と表を目視で突き合わせた。数字と数式記号も行ごとに機械照合した。数字の表記に差があった 2、20、44、51、80、91、160、261、270 行は、no、sixth、squared、one、first-order、zero、single 等による。数値の転記差はない。両版の 4 行目は正本・参考訳それぞれの役割に応じた表示。
- P、G_Ω、G_λ、K、A、B、S、T、J、F、D(x)、探索領域 𝒟、根の単純性、不等号、RN の二式・三次式・未決列 0、32、39、40、44、45、小さい w の四つの展開、−1652/135、59/27、−1298/405 の数字は一致。比較対象の省略は上表の共通事項。
- 135 行の commit 415b7d0、5e4b5b3 と SHA-256 全 64 桁、156–160 行の所要時間と実行並列数、190–191 行の全葉と主張した葉、193–195 行の理由別件数、§10 の 3,828、268、159、144 と列 1–8 は一致。
- 66・218 行の専門外・非網羅・先取を主張しない旨は一致。事前に決まっていた Q の符号（42 行）、開封後の命題・分類・展開（§10）、第三の束を封の比較に入れないこと（160 行）、第四の盲検の束として扱わないこと（290 行）が対応する。
- §6 の CSV の限界は明示的に一致。§7 の実際の準固有振動、近似誤差、場の方程式についての留保も一致。§1 の既知・一致・未発見の区別は保たれている。文献一覧は文字列として一致。
- 用語は primary / checker / third bundle、main model / RN、cell / sub-cell / leaf、light ring / photon sphere、damping で大きな揺れはない。counted は実装、decided は基準側という区別を 102 行でも守るなら “In each counted cell, we record the signs for the entire cell.” が明確。sealed RN answer と post-unsealing reference classification を使い分けると 2 種類の答えを識別しやすい。

## 4　図 1

**一致。** 添付の英語 WebP と、研究リポジトリの [日本語 PNG・英語 PNG](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218/note_6_6/figure_6_6) を照合した。日本語 PNG は添付にないためリポジトリ版を使用した。日本語の Git blob は 9e4279312ebff53b9bf1525e7c9b880e8721d06e、英語は 3be4e396be6dd880c323c64d2087ecd18412355b。

軸、目盛、凡例 5 種、二つの束の和、共通部分での不一致 0、光の輪ありとした区画での Q > 1/2、RN の γ 非依存、破線 3 本の注が対応する。各図の左右それぞれ 64 × 64 区画で中心付近の色を比較し、配置の差は左右とも 0。本文 §5 の二つの束の和と対応し、第三の束を含まない。

| 図の区分 | 左・本題 | 右・RN |
|---|---:|---:|
| 紫・地平線あり、振動が速く減衰も速い | 0 | 1,792 |
| 紺・地平線あり、振動が速く減衰が遅い | 481 | 320 |
| 桃・地平線なし、安定な輪もある | 171 | 192 |
| 緑・光の輪なし | 2,997 | 1,152 |
| 水色・二つの束とも未決 | 447 | 640 |

両版の 72 行は PNG を参照する。英語 WebP を単独で配布する場合は画像の相対パスを合わせる。

## 5　確かめていないこと

依頼書の範囲に従い、数値の独立再計算、証明の再査読、文献識別子の外部検証、実験・作図の台本やコードの再読は行っていない。公開一式の収録状況と実行可否は未確認。図の比較は表示内容と区画の色分類を対象とし、画像ファイルのバイト一致を意味しない。

COMPLETE
