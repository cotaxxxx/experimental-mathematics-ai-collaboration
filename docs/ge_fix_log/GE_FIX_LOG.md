# GeoEnclosure software 修正の記録（通し）

Judge の方針（2026-12-19）：「いろいろ試してからね」。修正はすぐには出さず、実験で見つかった弱点をここに通し番号で残す。まとめて直すときは、この表から選ぶ。各項目の詳細は出どころのファイルにある。

- 公開中の部品：GeoEnclosure software 1.0（パッケージ 0.3.2、doi:10.5281/zenodo.25378300）
- 状態の書き方：
  - **候補**：見つかったが、まだ直していない
  - **依頼済**：作り手に渡した
  - **直した**：版と commit を書く
  - **見送り**：理由を書く

| # | 見つけた日 | 出どころ | 弱点 | 直し方の候補 | 状態 |
|---|---|---|---|---|---|
| 1 | 2026-12-19 | 実験 6-1、正の束（部品を作っていない AI） | パラメータで動く根の範囲が x の割り目をまたぐと、`krawczyk.test` が UNIQUE_ROOT を返さない。二分を深くしても決まらない | 動く根の窓の道具 `roots1d`（符号と単調性、保留区間の連結）を公開 API に足す。API.md の krawczyk の節に弱点を書く | 直した（0.4.0、GeoEnclosure commit 9be6b4d） |
| 2 | 2026-12-19 | 実験 6-1、正の束 | 観測式が区画の軸だけの台帳を、部品が正しい台帳として受け入れる。台帳から判定を確かめられない | 軸だけのとき `cover.run` が警告を出す（台帳のバイトは変えない）。README と LEDGER_FORMAT §7 に注意を書く | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 3 | 2026-12-19 | 実験 6-1、正の束の SOFTWARE_FINDINGS | 整数の冪や Horner 評価の補助がない | 多項式の評価の補助を足すか、説明書に書き方の例を置く | 直した（0.4.0、GeoEnclosure commit 9be6b4d） |
| 4 | 2026-12-19 | 実験 6-1、正の束の SOFTWARE_FINDINGS | 飛び地の区画だけを流す方法が説明書にない（試しの外を除外として登録すればできる） | 説明書の例にする | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 5 | 2026-12-19 | 実験 6-1、Ollama の試し（qwen2.5-coder 14B） | 有理数でない値（float など）を渡すと `rational: expected str` とだけ言う。本当は Fraction、int、有理数の文字列を受け取る。渡した型も言わない。モデルは 8 回直しても抜けられなかった。trial.zip で確認：`i/40`（float）を Box に渡していた。説明書には float を拒むと書いてあり、モデルは誤りの行に触れなかったので、主因ではなく助長した要因 | 文言を「expected Fraction, int or rational string, got float」のようにする。float は「Fraction("1/4") か "1/4" で渡す」と例を添える | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 6 | 2026-12-19 | 実験 6-1、Ollama の試し | 1 次元の根を求める道具がないため、モデルが `en.roots` を作り出した（ほかに `en.axis`、`en.div` など部品にない名前も使った）。#1 と同じ穴を、別のモデルが別の形で示した | #1 の `roots1d` を公開すれば両方に効く。説明書の冒頭に「よくある書き間違い」の短い表を置く | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 7 | 2026-12-19 | 実験 6-1、Ollama の試し 3 | `Box` には `midpoint()` があるが、`Interval` にはない（`bounds()` だけ）。モデルは区間の midpoint を 6 回続けて呼んだ | `Interval.midpoint() -> Q` を足す。または API.md の Interval の節に「中心は bounds() から作る。midpoint は Box だけ」と書く | 直した（0.4.0、GeoEnclosure commit 9be6b4d） |
| 8 | 2026-12-19 | 実験 6-3、正の束の SOFTWARE_FINDINGS F-1・F-5 | 台帳の観測式は軸だけを参照でき、内側の変数 x の区間（根の窓）や小区画を書けない。判定の中心が台帳から再生できない | 葉ごとに任意の有理区間とその上の式の値を記録できる欄を足す。小区画を台帳に出す形も検討する | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 9 | 2026-12-19 | 実験 6-3、正の束 F-2 | `roots1d` の tighten は窓を真ん中で割るので、根が区画の中で動く窓は一度も縮まない | 両端を別々に二分で動かす形（正の束の `count.shrink`）にするか、その選択肢を足す | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 10 | 2026-12-19 | 実験 6-3、正の束 F-3 | `isolate` は端が 0 で p が 0 になる区間と、半無限の区間を扱えない。0 の近くと無限遠の補題を作り手が自分で書いた | 近零の補題（最初の厳密な係数と下の係数の弱い符号）と裾の補題（Σ sup abs(cₖ)·X^{k−n} < 1）を部品に入れる | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 11 | 2026-12-19 | 実験 6-3、正の束 F-4 | パラメータの区間を係数に入れた horner が、9 次の多項式の値が小さい所で広すぎ、`isolate` が上限で止まる。作り手が小区画への分割を自分で書いた | 係数がパラメータの多項式である 1 変数多項式の中心形・平均値形の囲みか、`isolate` がパラメータの箱を分ける形 | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 12 | 2026-12-19 | 実験 6-3、正の束 F-6 | 台帳の理由コードが決まった語だけで、自前の補題の失敗の種類や、どの多項式で止まったかが台帳に残らない | 理由コードに添える自由な短い説明の欄 | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 13 | 2026-12-19 | 実験 6-3、正の束の監査 | `count.shrink` のように窓の端の符号が厳密であることに頼る使い方が、API.md §8 の約束を読まないと分からない | API.md §8 に「complete の窓の端の符号は厳密」と、使い方の例を書く | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 14 | 2026-12-20 | 実験 6-4、正の束（Gemini） | 台帳の `probes` は閉じた式しか書けないので、方程式の根（r*）に依る量（Φ）を観測式として台帳に残せない | 「根の窓」を観測式に書ける形（窓の端と、その中で囲む式）を検討する。当面は API.md に制約として書く | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 15 | 2026-12-20 | 実験 6-4、正の束（Gemini） | stdlib で `sqrtp` から得た端をそのまま `roots1d.isolate` の端に渡すと、Fraction の分母がふくらんで 6 次式の評価が極端に遅くなる（版 1 の試しが時間切れ） | API.md §8 に「端は簡単な二進有理数に丸めて渡す」と注意を書く。端を内側の二進有理数へ丸める小道具を足すことも検討 | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 16 | 2026-12-20 | 実験 6-4、正の束（Gemini） | `Header(evidence_grade=...)` に DIAGNOSTIC_ONLY 以外を渡すと `ValueError: wrong evidence grade` だけが出て、受け付ける値が分からない | 誤りの文に受け付ける値（DIAGNOSTIC_ONLY）を書く | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 17 | 2026-12-20 | 実験 6-4、突き合わせ | w = 0 の端を含む区画（Kerr の列）で、stdlib の囲みが γ の大きい所で広がり、正の束は 64 区画中 51 区画を未決にした（検算の束は全部数えた） | 端の多重根の近くでの囲み方（平均値形の中心の取り方、端で分ける規則）を、例として説明書に書くことを検討 | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |
| 18 | 2026-12-20 | 実験 6-4、答え合わせの i = 22 の原因調べ（`docs/series6_quantum_gravity_20261218/RECORD_EXPERIMENT_6_4_I22_CAUSE_20261220.md`） | `isolate` の区間の端を、パラメータとともに動く根が横切ると、呼び出し全体が `SIGN` になり、区画を分けても横切る点を含む小区画が残る。理由の文からは、どこで止まったか分からない | API.md §8 に注意を書く。端を選ぶ小道具 `roots1d.clear_end`。`Roots1D.detail` で止まった場所を返す | 直した（0.5.0、GeoEnclosure commit bac0663・c6c5b06・cdda823。1.1 として未公開） |

## 出どころのファイル

- `docs/series6_quantum_gravity_20261218/GE_FINDINGS_FROM_6_1_20261219.md`（1〜4）
- `docs/series6_quantum_gravity_20261218/ollama_trial/RECORD_OLLAMA_TRIAL_6_1_20261219.md` と `CHAT_AUDIT_OLLAMA_TRIAL_6_1_20261219.md`（5、6）、`CHAT_AUDIT_OLLAMA_TRIAL_3_6_1_20261219.md`（6 の補い、7）
- 実験 6-3 の正の束の `SOFTWARE_FINDINGS.md`（8〜12）と、その監査 `docs/series6_quantum_gravity_20261218/CHAT_AUDIT_CLAUDE_CODE_EXPERIMENT_6_3_PRIMARY_V1_20261219.md`（13）
- 実験 6-4 の正の束の `SOFTWARE_FINDINGS.md`（14〜16）と突き合わせの記録 `docs/series6_quantum_gravity_20261218/RECORD_EXPERIMENT_6_4_RESULT_20261220.md`（17）、i = 22 の原因の記録 `RECORD_EXPERIMENT_6_4_I22_CAUSE_20261220.md`（18）
- 実験 6-6 の正の束（Codex）と第三の束（Gemini）の `SOFTWARE_FINDINGS.md`、監査 `docs/series6_quantum_gravity_20261218/CHAT_AUDIT_GEMINI_EXPERIMENT_6_6_PRIMARY_V1_20261221.md`（27〜31）
- 実験 6-5 の正の束の `SOFTWARE_FINDINGS.md`（v1・v2・v2.1、19〜26）と監査 `docs/series6_quantum_gravity_20261218/CHAT_AUDIT_GEMINI_EXPERIMENT_6_5_PRIMARY_V1_20261220.md`（19〜22）
- 0.4.0 の依頼書の控え（1、2 と説明書。保留）：`docs/series6_quantum_gravity_20261218/REQUEST_ASTRA_GE_PACKAGE_0_4_0_20261219.md`

## 書き足し方

実験ごとに、作り手が部品でつまずいた所、説明書が足りなかった所、監査が気づいた所を一行ずつ足す。直したら、状態を「直した（0.x.y、commit）」に変える。行は消さない。
| 19 | 2026-12-20 | 実験 6-5、正の束（Gemini）v1 の小さい試し | 形 0.4 の観測式は `horner` などの素朴な区間評価だけで、`poly.enclose`（Horner と平均値形の交差）を持たない。そのため、分類器が根の窓を正しく見つけても、`ledger.evaluate` での符号が厳密にならず、区画が未決になる（試しの未決の葉の約 4 割） | 観測式の演算に、平均値形で囲む多項式の評価（例 `["poly_mv", x, c0, …, cn]`）を足すことを検討する | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 20 | 2026-12-20 | 実験 6-5、正の束（Gemini）v1 | 形 0.4 の規則は、決まった数の証人に対する符号の条件だけを書ける。そのため、「窓の外に根がない」（網羅性）や `near_zero`・`tail` の結論、窓の順序を、台帳の上で確かめられない。数（「ちょうど n 個」）の主張は、規則では下限しか支えない | 規則に「r の範囲を証人の窓と、符号が一定の小片で覆う」ことを書ける形（覆いの証人、可変長の小片の列）を検討する。1.1 の公開の前に、説明書に「規則が支えるのは局所の事実だけ」と書く | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 21 | 2026-12-20 | 実験 6-5、正の束（Gemini）v1 | 何も要求しない label（ここでは (0,0,0,0,0)）に `w + 1 > 0` のような常に成り立つ規則を当てても、`ruled` に数えられる | `CheckReport` で、証人の観測を一つも参照しない規則を別に数える（または警告する）ことを検討する | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 22 | 2026-12-20 | 実験 6-5、正の束（Gemini）v2 の小さい試し | 形 0.4 の観測式では、`["clip",u,v]` の片方が状態（例 `"DIV_ZERO"`）になると、状態がそのまま伝わる。そのため「v が使えるときだけ交差し、使えないときは u を使う」と書けない。規則も「かつ」だけで、「または」を書けない。逆行の光の輪 F₋ の打ち消しを有理化形で抑える観測式が、F₊ が 0 を含む所で状態になり、試しの SIGN 未決の最大の原因になった | 状態を無視して交差する演算（例 `["clip_ok",u,v]`：v が状態なら u）か、規則に「いずれかの観測が条件を満たす」を書ける形を検討する | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 23 | 2026-12-20 | 実験 6-5、正の束（Gemini）v2 の SOFTWARE_FINDINGS (C) | 未決の理由コード `ledger.REASONS` が決まった 8 語だけで、問題に固有の理由（例：根が 3 個以上で数の上限を超えた `TOO_MANY`）を書けない。作り手は `INCOMPLETE` に `note="TOO_MANY: …"` を添え、集計で読み分けた | 除外の `X_*` と同じように、問題に固有の未決の理由を登録できる形（例 `U_*`）にする。または `TOO_MANY` を標準の語に足す | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 24 | 2026-12-20 | 実験 6-5、正の束（Gemini）v2 の SOFTWARE_FINDINGS (E) | `poly.enclose` は点の区間（lo = hi）でも導関数と平均値形を作るので、点での評価が遅い。作り手は点のときだけ `horner` に切り替える包み関数を自分で書いた | `poly.enclose` に点の区間の近道を入れる（結果は Horner の値と同じ） | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 25 | 2026-12-20 | 実験 6-5、正の束（Gemini）v2 の SOFTWARE_FINDINGS (E) | `poly.enclose` の平均値形は r の方向だけなので、係数に入ったパラメータ（w, a）の方向の打ち消しが過大に評価され、逆行の光の輪の数が `INNER_LIMIT` で未決になる（本題 14 葉、答え合わせ 10 葉）。#11 と同じ穴が別の形で出た | #11 の直し（パラメータの箱についての中心形、またはパラメータの箱を分ける `isolate`）を優先する | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 26 | 2026-12-20 | 実験 6-5、正の束（Gemini）v2 の SOFTWARE_FINDINGS (E)・§3 | stdlib（Fraction）と arb（fmpq）の有理数の型の違いを、作り手が自前の変換（`_qs`・`_to_frac`）で吸収した。並列の実行（`ProcessPoolExecutor` で区画を分け、最後に一つの `cover.run` で台帳を書く）も作り手が自分で組んだ | 型をそろえる公開の小道具（例 `enclose.to_fraction`）を足す。並列の書き方を説明書の例にする | 直した（0.6.0、GeoEnclosure commit 63970fd・ec13488・8a769ea・156a35b・9701397・dbff7b6・415b7d0。外部の査読 3 回（同じ系統 2 回・Codex 1 回）の直しを入れ、研究 PC の試験合格（12-21 06:10）、Codex の再査読 ACCEPT（12-21）。0.6.0 確定（コード 415b7d0、文書を直した最終 5e4b5b3。Gemini の査読も ACCEPT）、1.1 の公開は 7-2 の後（Judge の予定 12-21）。1.1 として未公開） |
| 27 | 2026-12-21 | 実験 6-6、正の束（Codex）と第三の束（Gemini）の SOFTWARE_FINDINGS | 区画を分けた子葉を、64×64 の区画ごとの結果（CSV）にまとめる処理がない。二つの束とも、台帳から自前で組み直した | 台帳を格子の区画ごとにまとめる公開の小道具（例 `check.by_cell(out, grid)`：全子葉が同じラベルの DECIDED なら数える）か、説明書の例にする | 候補 |
| 28 | 2026-12-21 | 実験 6-6、第三の束（Gemini）・正の束（Codex） | 観測式の JSON の式木（`["add", ["mul", …]]`）を組む補助がなく、作り手ごとに `Q`・`ADD`・`MUL`・`POLY_MV` などを書いている。14 次の G_λ の係数を手で式木にすると、書き間違いが入りやすい | 式木を組む小さな公開の補助（例 `ledger.expr`）か、係数の列を有理数の多項式から作る例を説明書に置く | 候補 |
| 29 | 2026-12-21 | 実験 6-6、第三の束（Gemini） | `ScanEnds` に宣言した係数を、`ledger.scan_functions` から取り出せない。`poly.near_zero` と `poly.tail` に渡すため、作り手が同じ係数を区間演算で組み直した（二重の記述） | `scan_functions` が ends の係数の区間も返す | 候補 |
| 30 | 2026-12-21 | 実験 6-6、正の束（Codex）・第三の束（Gemini） | `cover.run` の後の既定の確かめは、構造と勘定だけ。全葉の再生は、別に `check.verify(out, leaves=range(n))` を呼ぶ必要がある。Gemini の束は本番で葉の約 1% しか再生しない設定だった | `check.verify(out, leaves="all")` のような全葉の指定か、`python -m geoenclosure.check OUT` の入口を足す。説明書の「本番の手順」に全葉の再生を書く | 候補 |
| 31 | 2026-12-21 | 実験 6-6、正の束（Codex）の SOFTWARE_FINDINGS 4 | 並列で分類しても、`cover.run` の書き込みと再計算は一本なので、全格子では所要時間の多くを占めうる（本番 64 秒、全葉の再生 42 秒） | 測ってから決める。書き込みの再計算を並列にするかどうか | 候補（測定待ち） |
