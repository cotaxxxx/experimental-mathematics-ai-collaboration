# 裁定：実験数学 系列 4（分子の立体配座）（2026-12-14）

記録：Claude（監査、記録の中では chat）。Judge の言葉とボタン（07:07–07:10 JST）。

- **題材.** Judge：「次、分子構造の立体配座はどうか？」→ 系列 4 として採る。ねじれ角（円・トーラスの上の角度）の谷・峠・山を数える。GeoEnclosure 部品 0.3.0 の角度（sin、cos、atan）を初めて本番で使う題材。
- **時期.** Judge：「クリスマス前に出すよ」「予定です」。**予定**として記録する（確約ではない）。3-1 の公開とクリスマス公開（0.3.0、警告の文、角度の試験）が先にある。
- **形（ボタン、chat の推奨と違う）.** 「二つとも前に」：4-1（ねじれ一本、答えは式で分かる）と 4-2（ねじれ二本、トーラス上で谷 − 峠 + 山 = 0 の検算つき）を別々の短報にし、両方をクリスマス前の予定とする。
- **分担（ボタン、chat の推奨どおり）.** 3-1 と同じ：正の束＝Astra が部品 0.3.0 で、検算の束＝Muse が部品・正の束・その文書を見ずに別に書く。研究 PC は Dig。
- 設計書は chat が書く。封をする情報（答えの控え、下見）は 3-1 と同じくハッシュだけを記録する。

## 裁定：作業の順番（Judge、07:11 JST）

- Judge：「順番　3-1　角度試験　ソフト開発」。
- 1. 3-1 の公開 → 2. 角度の試験（課題 4、sin x = x/3） → 3. ソフト開発（0.3.0 の警告の文、クリスマス公開）。系列 4 はその後に入る（クリスマス前は予定のまま）。chat が 07:10 に書いた「4-1 の設計書を並行して書き始める」は取り消し、順番に従う。

## 裁定：系列 4 の 4 本（Judge、2026-12-14 10:50 JST、言葉とボタンへの記入。chat の推奨とは違う）

- Judge の最初の案：「4-1 量子もつれ１　4-2 量子もつれ２　4-3 シュレンガー方程式の固有値問題　4-4 量子カオスと半古典論」。
- ボタンへの記入で確定：**4-1 立体配座、4-2 量子もつれ（1 と 2 を一本に）、4-3 シュレーディンガー方程式の固有値問題、4-4 量子カオス。**
- これで 07:09 の「4-1 ねじれ一本・4-2 ねじれ二本」は置き換わる。立体配座は 4-1 一本（ねじれ一本と二本をどう一本にまとめるかは設計で決める）。
- **GE 1.0 の条件は 4-1〜4-4 の 4 本すべて**（chat の推奨「4-1・4-2 でそろう」は採られなかった）。時期は予定のまま（クリスマス前）。
- chat が述べた見立て（記録）：4-2 は PPT 判定（2×2 で必要十分）と CHSH（Horodecki の式）で、もつれなし／もつれ・破らない／破るの三つの地図。答え合わせは Werner 状態の p = 1/3、1/√2。4-3 は部品に区間の常微分方程式の道具がないので、答えが sin・cos・tan の式になるポテンシャル（有限の井戸型、Kronig–Penney など）を選ぶのが堅実。4-4 は統計（準位の間隔）は GE の形に乗らない。囲めるのは古典の周期軌道の数や半古典の数え上げの側。

## 4-4 の扱い：保留（Judge、2026-12-14 11:31 JST、ボタンへの記入）

- chat の難しさの見立て（11:26）：易しい順に 4-2 ★1、4-1 ★2、4-3 ★3、4-4 ★4。4-4 は重ねた写像で区間が太り、題（量子カオス）と中身（古典の周期軌道）がずれる危険がある。
- Judge：「4-4を外すか」→ chat の推奨（1.0 の条件から外して 1.0 の後に回す）に対し、**「保留」**。
- 4-4 を 1.0 の条件に入れるかどうかは未決。10:50 の裁定（1.0 は 4-1〜4-4 の 4 本）は、まだ置き換えない。作業は 4-1 から順に進め、4-4 の判断を待つ。

## 4-1 の形：一本のまま（Judge、2026-12-14 11:33 JST、ボタン、chat の推奨どおり）

- Judge：「4-1を２本に分けようか」→ chat の推奨（一本のまま）を採る。
- **4-1 ＝ 本題：ねじれ二本（トーラスの上の谷・峠・山、谷 − 峠 + 山 = 0 の検算）、答え合わせ：ねじれ一本.** 3-1 の「連続した反応＝本題、一つの反応＝答え合わせ」と同じ構図。
- 理由（chat）：ねじれ一本は V′ = sin φ ×（cos φ の 2 次式）となり、谷の数が 2 次方程式で決まる。一本だけの短報には答えの分からない部分がない。番号はずらさない。

## 裁定：日程（Judge、2026-12-14 12:0x JST、ボタンへの記入。chat の推奨「公開が先」とは違う）

| 日 | 予定 |
|---|---|
| 12/14 | 3-1 を Zenodo に投稿 |
| 12/15 | ソフトの β 版を完成 |
| 12/16〜12/23 | ソフトの試験の期間 |
| 12/17 | 4-1 を投稿 |
| 12/19 | 4-2 を投稿 |
| 12/21 | 4-3 を投稿 |

- 系列 4 は β 版の試験の期間の中に入る（計画 `PLAN_SERIES_4_AS_SOFTWARE_TEST_20261214.md` の §5 は「系列 4 が先」の側。見つかったものは公開の前に直せる）。公開は試験の期間の後（クリスマス）。
- 07:11 の順番（3-1 → 角度の試験 → ソフト → 系列 4）は、この日程に置き換わる。角度の試験は試験の期間（12/16〜）に入れる（chat の読み。Judge の確認待ちではなく、日程から従う）。
- 4-1 を 12/17 に投稿するには、設計を 12/14 中に固め、12/16 に作り手の束・検算の束・研究 PC の本番、12/17 に短報と査読を済ませる必要がある。chat は 4-1 の設計を今から書く。

## 4-1 の設計と答えの控えの封（chat、2026-12-14 12:3x JST）

- 設計：`DESIGN_EXPERIMENT_4_1_20261214.md`。本題 κ = 1/2、答え合わせ κ = 0、(u, v) = (V₁/V₃, V₂/V₃) ∈ [−8, 8] × [−4, 4]、64 × 64。κ と平面の範囲は、**結合のある模型を前もって数値で探らずに**決めた（3-1 の「監査が事前の数値探索でパラメータを選んだ」逸脱をくり返さない）。範囲は、ねじれ一本の式（§5）で谷が 1・2・3 個の領域がすべて入るように選んだ。
- **答えの控え（κ = 0）は封をする.** ハッシュだけを記録し、両方の本番が終わるまで、作り手にも中身を渡さない。
  - `ANSWER_KEY_EXPERIMENT_4_1.md` SHA-256 `b6305057f545f4910198c99e7876d79353233e8b00c2109b1675c312a335b02d`
  - 作った台本 `make_answer_key_4_1.py` SHA-256 `008fe53c55435c1377e1faa6a9211d5422f421cf5221bc19ab9d9bc9d4f5f666`

## 裁定：4-1 の設計を承認、依頼を出す（Judge、2026-12-14 12:5x JST、ボタン、chat の推奨どおり）

- 設計 `DESIGN_EXPERIMENT_4_1_20261214.md`（d4cf9cf）を承認。依頼 `REQUEST_MUSE_EXPERIMENT_4_1_CHECK_20261214.md`、`REQUEST_ASTRA_EXPERIMENT_4_1_PRIMARY_20261214.md`（6c22c4d）を出す。
- Muse に渡すのは設計書と Muse への依頼書だけ。Astra は β 版が固まりしだい着手。

## 裁定：4-1 検算の束（Muse v1）の本番を研究 PC で流す（Judge、2026-12-14 17:3x JST、ボタン、chat の推奨どおり）

- 監査 `CHAT_AUDIT_MUSE_EXPERIMENT_4_1_CHECK_V1_20261214.md`（受け入れ）。依頼 `REQUEST_DIG_EXPERIMENT_4_1_CHECK_FULL_20261214.md`。結果は封をしたまま（報告はハッシュと時間だけ）。突き合わせの台本 `chat_checks/compare_4_1.py`（SHA-256 `8d0fd8e0af57fbd49907381d04e3e5ee87101f30710d67fa547d05238bb517fc`）は、どの本番の結果より前に commit 済み（0ec1899）。

## 4-4 の保留が解けた・4-5 を足す（Judge、2026-12-14 21:28 JST）

- 「4-4入れて4-5総評入れよう」：4-4（量子カオス）は 1.0 に入れる。4-5 は系列 4 の総評（新しい計算なし）。12/25 の「GeoEnclosure 1.0 まとめ」に入る（`../ge_tool_20261213/JUDGE_RULING_GE_TOOL_FORM_SCOPE_20261213.md`）。

## 裁定：4-1 の短報を承認（Judge、2026-12-15 04:57 JST）

- 「通読済　承認」：日本語の参考訳を通読し、短報（c48e56d の版、査読 2 本を反映）と表題を承認。
  - 表題：GeoEnclosure Experiment 4-1: A Conformation Map of a Chain with Two Torsion Angles — Coupling Creates Bands with Five and Seven Minima, and the Two Bundles Agree on Every Cell That Both Count
  - 副題：The first full use of the angle operations of the GeoEnclosure software package (beta 0.3.0); minima − saddles + maxima = 0 was checked on every counted cell
- 封をした答えの控えを開ける：`ANSWER_KEY_EXPERIMENT_4_1.md`（SHA-256 b6305057…b02d）と台本 `chat_checks/make_answer_key_4_1.py`（008fe53c…f666）。どちらも 12-14 の記録のハッシュと一致。
- 次：Dig に正の束の本番の出力を zip にしてもらい、3-1 と同じ形で Zenodo の束を作る。投稿は 12/17 の予定。

## 裁定：4-2 の設計を承認、依頼を出す（Judge、2026-12-15 08:5x JST、ボタン、chat の推奨どおり）

- 設計 `DESIGN_EXPERIMENT_4_2_20261215.md`（714fa2b）を承認。依頼 `REQUEST_ASTRA_EXPERIMENT_4_2_PRIMARY_20261215.md`、`REQUEST_MUSE_EXPERIMENT_4_2_CHECK_20261215.md` を出す。部品は 0.3.2（10bfc1e）。

## 4-2 の答えの控えの封（chat、2026-12-15 09:0x JST）

- 答え合わせの模型（N = |01⟩⟨01|）の区画ごとの答え。chat の台本で、有理数の Bernstein の上下限（区画を最大 6 段まで 4 分割）で分類を厳密に示し、示せない区画には厳密な証拠（区画の中で式が 0 になる点、または符号の違う 2 点）を求めた。証拠のない区画は 0。
- 台本 `make_answer_key_4_2.py` SHA-256 `f79dc45174fc16bfe6b4c5cb50e99cdfe6e5f95a7165bcaf9f998a1094e59574`。
- 控え `ANSWER_KEY_4_2_CHECK_MODEL.csv` SHA-256 `9c796fdd5a88f0cc31e8fd22f42ad3a1042ec4c4eafd86c50131548c41439925`（4,096 区画）。
- どちらも両方の本番が終わるまで記録に入れず、作り手にも渡さない。数の内訳も開けるときまで書かない。

## 裁定：4-2 検算の束（Muse v1）の本番を承認（Judge、2026-12-15 09:1x JST、ボタン、chat の推奨どおり）

- 監査 `CHAT_AUDIT_MUSE_EXPERIMENT_4_2_CHECK_V1_20261215.md`（受け入れ）。依頼 `REQUEST_DIG_EXPERIMENT_4_2_CHECK_FULL_20261215.md`。結果は封をしたまま（報告はハッシュと時間だけ）。zip（`cf477ad6…6dd`）は正の束の本番が終わるまでリポジトリに入れない。

## 裁定：4-2 正の束の本番を承認（Judge、2026-12-15 09:37 JST「承認」）

- Astra の枝 `astra/entanglement-4-2-20261215` @ `9b0b3ef`。承認は chat の監査の前に出されたので、監査 `CHAT_AUDIT_ASTRA_EXPERIMENT_4_2_PRIMARY_20261215.md` の合格（09:4x）をもって有効とした。依頼 `REQUEST_DIG_EXPERIMENT_4_2_PRIMARY_FULL_20261215.md`。

## 裁定：4-3 の設計を承認、依頼を出す（Judge、2026-12-15 12:4x JST、ボタン、chat の推奨どおり）

- 設計 `DESIGN_EXPERIMENT_4_3_20261215.md`（33ce52b、下見の図 `preview_4_3.png`）を承認。依頼 `REQUEST_ASTRA_EXPERIMENT_4_3_PRIMARY_20261215.md`、`REQUEST_MUSE_EXPERIMENT_4_3_CHECK_20261215.md`。部品は 0.3.2（10bfc1e）。

## 4-3 の答えの控えの封（chat、2026-12-15 12:5x JST）

- 答え合わせの模型（σ = 0）の区画ごとの束縛状態の数。x = R w + arcsin w が R と w のどちらにも増えることを使い、区画の左下と右上の角の値（60 桁、余裕 10⁻⁵⁰）の間に (n − ½)π が入るかで決めた。あいまいな区画は 0。
- 台本 `make_answer_key_4_3.py` SHA-256 `87a1010884118b2c8b8b404bc42c0f63a24532d227a7e455581c5f86e648beea`。
- 控え `ANSWER_KEY_4_3_CHECK_MODEL.csv` SHA-256 `988147a1d4d9fbe94cc8a3c9d85e0b53d24e96038046ecc9a6a18c4b76c7c021`（4,096 区画）。
- どちらも両方の本番が終わるまで記録に入れず、作り手にも渡さない。

## 裁定：4-3 正の束の本番を承認（Judge、2026-12-15 13:0x JST、ボタン、chat の推奨どおり）

- Astra の枝 `astra/stepped-well-4-3-20261215` @ `4f75504`。監査 `CHAT_AUDIT_ASTRA_EXPERIMENT_4_3_PRIMARY_20261215.md`（受け入れ）。依頼 `REQUEST_DIG_EXPERIMENT_4_3_PRIMARY_FULL_20261215.md`。検算の束（Muse）は v2 を待つ。

## 4-2：検算の束の本番の記録と、封を開ける（chat、2026-12-15 13:1x JST）

- Dig の記録 `RECORD_DIG_EXPERIMENT_4_2_CHECK_FULL_20261215.md`（本番完了 12:49:33 JST、両模型とも終了 0、例外なし）。CSV の SHA-256 は記録と一致（本題 `70b4e04a…7c7e`、答え合わせ `8f8d79ad…a81f`、各 4,096 行）。
- 正の束の本番は Dig の記録で 10:15:05 JST に完了済み（出力 zip はまだ chat に届いていない）。両方の本番が終わったので、**答えの控えと台本の封を開け**、ハッシュが 09:0x の記録と一致することを確かめて `results_4_2/` と `chat_checks/` に入れた。Muse の zip（`cf477ad6…`）も `muse_zips/` に入れた。
- 先に分かったこと：**検算の束の答え合わせの模型は、封をした答えと 4,096 区画すべてで一致**（数えた 3,943 区画で食い違い・言い過ぎ 0、未決 153 区画は控えの未決とちょうど同じ）。
- 正の束との突き合わせ（`chat_checks/compare_4_2.py`、d85a651）は、正の束の出力が届いてから。

## 4-3：正の束の本番の受領（chat、2026-12-15 13:4x JST）

- Dig の本番は 13:00:45 JST に完了、終了 0（記録の SHA-256 `a651d59b…28af`）。cells.csv：本題 `a323b8ae…291e`、答え合わせ `9779fa91…d02b`（Dig の記録と一致）。
- **検算の束（Muse v2）の本番がまだなので、Dig の記録と CSV はリポジトリに入れず、chat の手元の封のフォルダに置く**（区画の内訳が書いてあるため）。ハッシュだけをここに記録する。
- 突き合わせの台本 `chat_checks/compare_4_3.py` を、検算の束の本番の結果より前に commit する（この commit）。

## 裁定：4-3 検算の束（Muse v2）の本番を承認（Judge、2026-12-15 14:2x JST、ボタン、chat の推奨どおり）

- 監査 `CHAT_AUDIT_MUSE_EXPERIMENT_4_3_CHECK_V2_20261215.md`（受け入れ）。依頼 `REQUEST_DIG_EXPERIMENT_4_3_CHECK_FULL_20261215.md`。zip `0bf066c5…6968`。

## 4-3：両方の本番が終わり、封を開ける（chat、2026-12-15 14:4x JST）

- 検算の束（Muse v2）の本番 14:27:55 JST 完了。答えの控えと台本の封を開け、ハッシュが 12:5x の記録と一致することを確かめた。正の束の記録と CSV も手元の封から記録に入れた。結果：`CHAT_AUDIT_EXPERIMENT_4_3_RESULTS_20261215.md`（食い違い 0）。

## 4-2：突き合わせ完了（chat、2026-12-15 15:0x JST）

- 正の束の cells.csv（plus0・zero1、stdlib）を受領し、記録のハッシュと一致。結果：`CHAT_AUDIT_EXPERIMENT_4_2_RESULTS_20261215.md`（両模型の全区画で両束が一致、答え合わせは控えとも全区画一致）。

## 裁定：4-2・4-3 の短報（通読済）を査読にかける。題は今の案（Judge、2026-12-15 15:4x JST、ボタン 2 問、chat の推奨どおり）

- 4-2：「GeoEnclosure Experiment 4-2: An Entanglement Map of Two Qubits with Coloured Noise — Two Independent Bundles Give the Same Class on All 8,192 Cells and Reproduce the Sealed Closed Form」
- 4-3：「GeoEnclosure Experiment 4-3: The Number of Bound States of a Stepped Quantum Well over a Whole Parameter Plane — Two Independent Bundles Agree on Every Cell That Both Count, and the Primary Bundle Reproduces the Sealed Closed Form on Every Cell」
- 査読は 4-1 と同じく、Judge が日本語の参考訳と図を他の AI に渡す。査読の記録は `note_4_2/REVIEW_LOG_4_2_*.md`、`note_4_3/REVIEW_LOG_4_3_*.md`。

## 4-2 の題の変更（2026-12-15 16:2x JST）

Codex の査読で本題にも境の閉じた式があると分かり（chat が確かめた）、事後の照合で未決の位置まで全区画で一致した。Judge の裁定：題を査読者の案に変える（「Codex 案の題に変える」。chat の推奨は題を据え置き、本文で事後の照合として区別する案だった）。日本語：「独立した二つの束が未決を含む 8,192 区画すべてで一致し、両模型の境の式とも一致した」。本文では、本題の式による照合は封をしていない事後のものと明記する。
