# 系列 6「量子重力の候補理論」の構想（2026-12-18）

記録：Claude（監査、記録の中では chat）。

## 裁定（Judge、2026-12-18 18:4x JST、ボタン「系列 6、6-1 がブラックホール」、chat の推奨どおり）

- Judge の発案「量子重力理論を GeoEnclosure で測れるんじゃない」。chat の答え：理論そのものは測れない（正解の式がまだ一本でない。どれが正しいかは観測が決める）。候補理論が出す具体的な式の「数と符号の地図」なら測れる。
- 系列 6 とする。**6-1 量子補正を入れたブラックホール**（漸近的安全性の Bonanno–Reuter の時空など）：地平線の数（0・1・2）、光子球の数、影の縁が、パラメータでどう変わるか。実例 5 の延長。**6-2 漸近的安全性の固定点**：物質場の数（スカラー・フェルミオン・ベクトル）で、固定点の有無と臨界指数の符号がどう変わるか。
- 先行研究の調べは今から chat が行う。設計は GE 1.0 の登録（2026-12-19）の後。

## 限界（設計の前提）

- 6-2 の式は、無限にある項を途中で切った近似（打ち切り）。包めるのは打ち切りの式の答えまで。
- 結果は DIAGNOSTIC_ONLY。新しい物理を主張しない。

## 先行研究の最初の当たり（2026-12-18、検索の結果だけ。中身はまだ読んでいない）

6-1：
- Bonanno & Reuter, Renormalization group improved black hole spacetimes, hep-th/0002196（元の論文）
- Shadow of a Renormalization Group Improved Rotating Black Hole, arXiv:2408.00226
- Shadow and deflection angle of rotating black hole in asymptotically safe gravity, arXiv:1904.07652
- Shadow of Quantum Improved Regular Kerr Black Hole and parameter constraints with EHT observations, arXiv:2410.15745
- Renormalization-group improved Schwarzschild black hole: shadow, ringdown, and strong cosmic censorship, arXiv:2604.24798
- Shadow of Bonanno-Reuter Black Hole in Plasma Medium, arXiv:2603.11741
- Black Holes in Asymptotically Safe Gravity（総説）, arXiv:2302.04272
- 影の研究は多い（2024〜2026）。多くはパラメータを固定した数値の図。全域を区間で包んで数を分類したものがあるかを、読んで確かめる。

6-2：
- Donà, Eichhorn & Percacci, Matter matters in asymptotically safe quantum gravity, arXiv:1311.2898
- Donà, Eichhorn & Percacci, Consistency of matter models with asymptotically safe quantum gravity, arXiv:1410.4411
- Asymptotic safety of gravity with matter, arXiv:2212.07456
- Asymptotically safe gravity（総説）, arXiv:2003.00044

## 6-1 の先行研究の読み（2026-12-18 19:0x JST、chat。要旨と本文の一部を読んだ段階）

- **Bonanno & Reuter (2000)**, Phys. Rev. D 62, 043008, hep-th/0002196：走る Newton 定数で Schwarzschild を改良。質量が臨界質量 M_cr より大きいと地平線 2 個、等しいと 1 個、小さいと 0 個。走る G(r) の形（よく引かれる形 G(r) = G₀r³/[r³ + ω̃G₀(r + γG₀M)]）は本文で確かめる。
- **Eichhorn & Held**, Black holes in asymptotically safe gravity and beyond, arXiv:2212.09495（総説）：f(r) = 1 − 2G₀M/[r(1 + ξG₀²M/r³)] の形では、地平線は ξ = (32/27)G₀M² で合わさって消え、光子球は内側に 2 つ目が現れ、ξ ≈ 1.808 G₀M² で合わさって消える。ξ ∈ [1.185, 1.808] では地平線のない天体が光の輪を持つ。1 パラメータの問題。
- **Alencar ほか由来の RG 改良 Schwarzschild**（arXiv:2604.24798）：(ξ, γ) の 2 パラメータ。地平線の臨界曲線 ξ_crit(γ) を格子の数値と二分で求めた。光子球は 1 個として扱い、複数の光子球は調べていない。全域の解析的な分類はしていない。
- **Zeng, Ling & Jiang**, arXiv:2207.07529（別の正則ブラックホール）：地平線のない段階では光子球が必ず対（外が不安定、内が安定）で現れる。(z, ω) の相図は主に数値。
- **Cunha, Berti & Herdeiro (2017)**, arXiv:1708.04211：地平線のない超コンパクト天体は光の輪を少なくとも 2 つ（一般に偶数個）持ち、内側は安定。**Hod**, arXiv:1710.00836：縮退した光の輪では奇数個もありうる（例外）。→ 実例 5 の「等号の例外」と同じ形の問い。
- 位相的な数え方（巻き数）で光子球を分類する研究もある（例：arXiv:2603.05130）。

### 見えてきた隙間（設計の候補）

- Bonanno–Reuter の元の形を M でそろえると、x = r/M、w = ω̃/M²、γ の 2 パラメータ。地平線は 3 次式 x³ − 2x² + wx + γw = 0、光子球は 6 次式 x⁶ − 3x⁵ + 2wx⁴ + (2γ − 1)wx³ + w²x² + 2γw²x + γ²w² = 0（chat が式から導いた。設計で作り手が導き直す）。
- (w, γ) の全域で「地平線の数・不安定な光子球の数・安定な光子球の数」の組を数えた地図は、読んだ範囲では見当たらない（どれも格子の数値か 1 パラメータ）。地平線が消えてから光子球の対が消えるまでの帯、縮退の例外（Hod）がどこに出るかが見どころ。
- 答え合わせ：γ を固定した切り口や、Eichhorn & Held の 1 パラメータの値（32/27、約 1.808）を封をした答えに使える。多項式なので判別式でも答えが出せる。
- 回転（Kerr 型）の影は重いので、6-1 では扱わないか、後の回に回す。

## 6-2 の先行研究（未読、次に読む）

- Donà, Eichhorn & Percacci (2014) arXiv:1311.2898 とその続編 arXiv:1410.4411 が出発点。

## 中断（Judge、2026-12-18 21:30 JST）：利用の制限のため 12/22 まで止める

再開のときの状態：
- 設計 d5a71c0 承認済み。答えの控えは封をしてハッシュだけ記録（`CHAT_SEAL_EXPERIMENT_6_1_20261218.md`）。控えの zip は Judge が預かる（chat の手元の写しは消えることがある）。突き合わせの台本は commit 済み。
- 正の束（Astra）：報告 1 で多項式の導出まで（4 つとも一致）。残りは親の確認、数え方の登録、実装、台帳の見出し、小さい試し。続きを貼る文は会話にある（依頼書の残りを進めて報告して止まる）。
- 検算の束（Muse 版 1）：監査通過、本番を承認。Dig への依頼 `REQUEST_DIG_EXPERIMENT_6_1_CHECK_FULL_20261218.md` は、まだ流れていない（再開後に流す）。
- 6-2（漸近的安全性の固定点）の先行研究はまだ読んでいない。

## 次の候補（Judge「ですね」、2026-12-18 21:34 JST）

- 系列 6 が落ち着いたら：研究 1-2（3 軸楕円体族、doi:10.5281/zenodo.24581453）の続き。論文は四本の境目の弧と出入りを証明したが、各領域の停留点の数は決めていない。(y, z) ∈ [1/4, 1] × [1, 7] を区画に分け、区画ごとに停留点の数と型を数え、境目の弧と照らす実験。きっかけは、研究 1-2 のダウンロードが閲覧より多いこと（閲覧 8、ダウンロード 25、2026-12-18 の一覧）。
