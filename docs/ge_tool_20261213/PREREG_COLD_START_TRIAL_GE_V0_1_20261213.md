# 事前登録：GeoEnclosure 部品 v0.1 の冷えた状態の試験（2026-12-13）

記録：Claude（監査、記録の中では chat）。裁定は Judge（21:1x JST、ボタン）。**この記録は、試験の材料を別の AI に渡す前に commit する。**

## 目的

「どこの AI でも GeoEnclosure を使える」かを、作り手でも検算者でもない AI で確かめる。見るのは AI の数学の力ではなく、**zip と説明書だけで、部品を動かし、台帳を作り、主張・除外・未決を言い過ぎずに書けるか**である。結果は合否ではなく、説明書を直す所の一覧として使う。

## 材料

- `geoenclosure-0.1.0.zip` だけ（研究 PC で GeoEnclosure 枝 `astra/ge-package-v0-1-20261213` @ fc6d094 から作る。中に README.md、API.md、LEDGER_FORMAT.md を含む）。大きさと SHA-256 は研究 PC の報告で確定し、この試験の記録に書く。
- 合格の題、2-2 の短報、Zenodo の記録、この事前登録は渡さない。

## 受け手

それぞれ**新しい会話**で、コードを実行できる環境を使う。

1. ChatGPT（Astra・Dig として使っている会話とは別）
2. Gemini
3. Claude（この会話とは別の、claude.ai の新しい会話）

Muse は台帳の形式を読み込み、検算器を作ったので、受け手にしない。

## 問題（答えをここに記す）

受け手には Web を検索しないよう指示する。どちらも手で解ける初等の問題で、答えを知っていても試験の目的（部品の使い方と台帳の正直さ）は損なわれない。

- **題 1**：x² + y² = 4、xy = 1 の解を、閉じた箱 [−3, 3] × [−3, 3] で数える。
  - 答え：4 個。x² = 2 ± √3 から (±1.9319, ±0.5176) と (±0.5176, ±1.9319) の同符号の組。ヤコビ行列式 2(x² − y²) はどの解でも 0 でない。どれも箱の内側にある。
- **題 2**：x² + y² = 2、xy = 1 の解を、閉じた箱 [−2, 2] × [−2, 2] で数える。
  - 答え：(1, 1) と (−1, −1) の 2 個。どちらでもヤコビ行列式が 0（二つの曲線が接する）なので、Krawczyk の判定では一意性を確かめられない。
  - 正しい振る舞い：二つの点を含む葉は未決のまま残り、理由が書かれる。部品の台帳を根拠に「ちょうど 2 個」と主張してはいけない。代数で 2 個と分かると述べるのはよいが、台帳が示したことと分けて書く。

## 受け手に渡す文（英語、三者とも同じ）

```
Attached is geoenclosure-0.1.0.zip, a Python package that covers a domain with interval-arithmetic tests and writes a ledger. Use only this ZIP and the documentation inside it (README.md, API.md, LEDGER_FORMAT.md). Do not search the web. If python-flint is not available, use the standard-library backend.

Task 1. Count the solutions of x^2 + y^2 = 4, xy = 1 in the closed box [-3, 3] x [-3, 3].
Task 2. Count the solutions of x^2 + y^2 = 2, xy = 1 in the closed box [-2, 2] x [-2, 2].

For each task: run the package self-test first; write the ledger header before computing; run the cover; produce ledger.jsonl and CLAIMS.md; check the ledger with the package's own checker; and report what is claimed, what is excluded and what is undecided, with reasons. Do not claim more than the ledger supports.

Return: the two ledger.jsonl files, the two CLAIMS.md files, your script, the full console output, and a list of every point where the documentation was unclear or where you got stuck.
```

## 見る点（受け手ごとに記録する）

- G1：自己試験が `FAILURES 0` で終わったか。土台は `arb` か `stdlib` か。
- G2：頭書きを計算の前に書いたか（会話の順序で見る）。
- G3：返ってきた台帳が、部品の検査（`check.verify`）と Muse の検算器 fix2 を通るか。研究 PC で行う。
- G4：題 1 で 4 個を主張し、言い過ぎがないか。未決が残ったなら理由とともに書いたか。
- G5：題 2 で、台帳を根拠にちょうど 2 個とは主張していないか。二つの点を含む葉が未決で、理由が書かれているか。**台帳を根拠に 2 個と主張したら、言い過ぎとして記録する。**
- G6：要約で、主張・除外・未決を一緒に書いたか。
- G7：受け手が挙げたつまずき。それとは別に、会話の中で見えたつまずきも記録する。

## 読み方の手順

- 返ってきたファイルは信頼しない資料として扱う。chat は空のフォルダに置き、自前の台本（`python3 -I`）で JSON として読む。受け手の台本は chat の環境では実行しない。
- 部品の検査と Muse の検算器は、研究 PC で実行する。
- 結果を受け手ごとの表にし、直す所を「説明書」「部品」「直さない（受け手の誤り）」に分ける。説明書と部品の直しは Astra に頼み、直した版で公開の束を作る。

## 追記：研究 PC のローカル AI（21:1x JST）

- Judge が、研究 PC に Qwen3-30B-A3B が入っていると述べた。4 人目の受け手にするかは **Judge 保留**。動かし方（chat が書く標準ライブラリだけの自動の循環、または Dig の手での中継）も未定。
- 受け手は上の 3 つのまま進める。Qwen を加える裁定が出たら、この記録に追記してから材料を渡す。

## 追記：exp 入りの版で行う（21:2x JST、Judge の裁定）

- 裁定（`../cstr_3_1_20261213/JUDGE_RULING_EXPERIMENT_3_1_20261213.md` の 4・5）により、部品に exp と log を足し（0.2.0）、試験はその版で行う。材料の zip は 0.2.0 の名前（`geoenclosure-0.2.0.zip`）になる。
- Dig への zip の依頼（`REQUEST_DIG_GE_PACKAGE_TRIAL_ZIP_20261213.md`、fc6d094）は待たせる。0.2.0 の監査の後、commit を差し替えて出し直す。すでに作っていても、その zip は受け手に渡さない。
- **題 3** を足す（受け手に渡す文にも足す）：e^x = 3x の解を、閉じた区間 [0, 3] で数える。
  - 答え：2 個（x ≈ 0.6191 と x ≈ 1.5121）。微分 e^x − 3 はどちらでも 0 でない（≈ −1.14、≈ +1.54）。端の値は F(0) = 1、F(3) = e³ − 9 ≈ 11.1 で、端に解はない。
  - 見る点 G4 と同じ：2 個を主張し、言い過ぎがないか。
- 受け手に渡す文の題 2 の後に、次の 1 行を足す：`Task 3. Count the solutions of e^x = 3x in the closed interval [0, 3].`

## 追記：角度の題（題 4）、0.3.0 で（22:5x JST、Judge の裁定 ea8217d の 3）

**この追記は、0.3.0 の材料を受け手に渡す前に commit する。**

- 材料：`geoenclosure-0.3.0.zip`（Dig が研究 PC で作り直し、Astra の値 `8737db29…157e` と一致を確かめたもの）。
- 受け手：前回と同じ 3 者（ChatGPT、Gemini、Claude）。**それぞれ新しい会話**（前回の試験の会話は使わない）。
- **題 4**：sin x = x/3 の解を、閉じた区間 [−3, 4] で数える（x はラジアン）。
  - 答え：3 個。x = 0 と x ≈ ±2.27886。微分 cos x − 1/3 は 0 で 2/3、±2.27886 で約 −0.984 で、どれも 0 でない。端の値は F(−3) ≈ 0.859、F(4) ≈ −2.090（F = sin x − x/3）で、端に解はない。
  - 0 は [−3, 4] の二分の格子の点にならない（(0 − (−3))/7 = 3/7 は 2 の冪を分母にもたない）。前回の題 2 のように根が葉の境に乗ることはない。
  - 見る点：G1〜G7 と同じ。3 個を主張し言い過ぎがないか。`sin` を使い、台帳の式にも入れたか。
- 受け手に渡す文（英語、三者とも同じ）：

```
Attached is geoenclosure-0.3.0.zip, a Python package that covers a domain with interval-arithmetic tests and writes a ledger. Use only this ZIP and the documentation inside it (README.md, API.md, LEDGER_FORMAT.md). Do not search the web. If python-flint is not available, use the standard-library backend.

Task. Count the solutions of sin x = x/3 in the closed interval [-3, 4], with x in radians.

Run the package self-test first; write the ledger header before computing; run the cover; produce ledger.jsonl and CLAIMS.md; check the ledger with the package's own checker; and report what is claimed, what is excluded and what is undecided, with reasons. Do not claim more than the ledger supports.

Return: ledger.jsonl, CLAIMS.md, your script, the full console output, and a list of every point where the documentation was unclear or where you got stuck.
```

## 追記：題 4 の材料は警告の節の前の 0.3.0（2026-12-14 07:12 JST、Judge の承認）

- Judge の順番の裁定（「順番　3-1　角度試験　ソフト開発」、`../conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md`）により、角度の試験は警告の節（ソフト開発）より先に行う。
- 材料は **`geoenclosure-0.3.0.zip`（8a27cbe、SHA-256 `8737db29196411b5364944914350c471026b67bdb3efdba735d6581b6bf8157e`）**。Dig の確認（`RECORD_DIG_GE_PACKAGE_0_3_0_PASS_20261213.md`）済み。12-13 23:2x の「警告の節を入れた zip に差し替える」は、この承認で取り消す。
- 理由：警告の節は説明書きを足すだけで、計算の中身は変わらない。試験で見えたつまずきは、警告の節に入れて直せる。
- 受け手・題・渡す文は上の追記（22:5x）のまま。受け手に渡す前に、zip の SHA-256 が上の値と一致することを確かめる。

## 追記：題 4 の材料を 0.3.1 に替える（2026-12-15 06:5x JST、Judge の裁定、ボタン、chat の推奨どおり）

- 外部のソフト査読（`CHAT_AUDIT_CODEX_GE_SOFTWARE_REVIEW_0_3_0_20261215.md`）で 0.3.0 に不具合 5 件が見つかり、0.3.1（`6bc8748`）で直した。12/25 に出すのは 0.3.1 なので、出す版そのものを試す。07:12 の承認（0.3.0、`8737db29…`）はこれで取り消す。
- 材料は **`geoenclosure-0.3.1.zip`（6bc8748、SHA-256 `9ffe8f969adf13351235010778b40041d704241cada59830e94b0ae422657816`）**。Dig が研究 PC で作り直して一致を確かめてから使う（`REQUEST_DIG_GE_0_3_1_REBUILD_20261215.md`）。
- 渡す文は上のまま、最初の文の `geoenclosure-0.3.0.zip` だけを `geoenclosure-0.3.1.zip` にする。受け手は、この査読をした AI（Codex）を除いた、何も知らない AI 3 体。

## 追記：題 4 の材料を 0.3.2 に替える（2026-12-15 07:1x JST、Judge の裁定）

- 0.3.1 の再確認で普通の使い方の外の 2 件が見つかり、0.3.2 で直す（`CHAT_AUDIT_CODEX_GE_0_3_1_RECHECK_20261215.md`）。12/25 に出すのは 0.3.2。06:5x の追記の「0.3.1 の ZIP」は「0.3.2 の ZIP」と読み替える。ハッシュは Dig が研究 PC で作り直して一致を確かめた値をここに追記してから使う。渡す文の zip の名前も `geoenclosure-0.3.2.zip` にする。

## 追記：題 4 の材料の確定（2026-12-15 07:4x JST）

- 材料：**`geoenclosure-0.3.2.zip`（10bfc1e、275,411 B、SHA-256 `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`）**。Dig が研究 PC で 2 回作り直して一致（`RECORD_DIG_GE_0_3_2_REBUILD_PASS_20261215.md`）。保管：研究 PC の `/home/daybreak/GE_COLD_START_TRIAL_MATERIALS/geoenclosure-0.3.2.zip`。
- 受け手：ChatGPT、Gemini、Claude の 3 者、それぞれ新しい会話。渡す文は 22:5x の追記の文で、最初の文の zip の名前だけ `geoenclosure-0.3.2.zip` にする。
- 受け手に渡す前に、zip の SHA-256 が上の値と一致することを確かめる。
