# 依頼書：Astra 宛　GeoEnclosure ツール（Python の部品）v0.1 の実装

- 日付：2026-12-13。承認名：`GE_PACKAGE_V0_1_DESIGN_APPROVAL`（Judge「承認」15:15 JST）。
- 必ず先に読むこと（この依頼書と同じ commit）：
  - 設計書 `docs/ge_tool_20261213/DESIGN_GE_TOOL_v0_1_20261213.md`（SHA-256 `dadebcc0c8f55cc2d1fcd85ae16aeb812a8d0870d4a0096f670148a347cd2caa`）
  - 裁定 `docs/ge_tool_20261213/JUDGE_RULING_GE_TOOL_FORM_SCOPE_20261213.md`
- 置き場所：GeoEnclosure リポジトリの枝 `astra/ge-package-v0-1-20261213`、場所 `package/`。main には入れない。
- 独立性：検算の束の枝（`muse/…`）は見ない。

## 目的

どこの AI でも、コードを実行できる環境なら、GeoEnclosure の Enclose（包む）と Read（読む）を使える Python の部品を作る。結果は同じ形の台帳に残す。

いちばん大事なのは台帳である。次の三つを、別々の欄に、数と体積の割合で書く。三つを足すと範囲全体になる。
1. 主張したこと
2. 最初から外したこと
3. 未決とその理由

別の AI が実例 5 の「外した 0.42%」を「未決」と誤読した件（`docs/analytic_handoff_20261213/`）を、形の上で起こらなくするのが狙いである。

## 土台（変えない）

- Python 3.10 以上。区間演算は python-flint（Arb）。箱の端は有理数（`fmpq`）。
- 使う python-flint の版を固定し、`pyproject.toml` に書く。
- python-flint 以外の部品は入れない。入れたいときは、理由を書いて止める（Judge の承認が要る）。
- 参考にしてよいもの：GeoEnclosure main の `reader/GER2/geoenclosereader/`（GeoEncloseReader 0.6.0）の `interval.py` にある端点安全な演算の教訓。そのまま写す必要はない。

## 段取り（この順で。各段で commit）

1. **形式を先に決める（コードより前）.**
   - `package/LEDGER_FORMAT.md`：台帳の形式の仕様。頭書きの必須欄、葉の行、理由の符号の一覧、`CLAIMS.md` の三つの欄の定義と、足して全体になることの検算方法。有理数の書き方も決める。
   - `package/API.md`：公開する関数と型（設計書 §3 の 7 モジュール、`classify(box)` の五つの判定）。
   - **ここで一度止めて報告する。** `LEDGER_FORMAT.md` は検算の作り手（Muse）に渡す唯一の資料になるので、監査と Judge の確認を先に受ける。
2. **コードと自己試験.**
   - 部品の本体、`python -m geoenclosure.selftest`（FAILURES 0 を表示）。
   - 答えの分かっている小さな試し：
     - 1 変数の根の存在と一意性
     - 根のない箱の除外
     - `EXCLUDED` が事前の宣言にないときに止まること
     - 頭書きが欠けたら止まること
     - 「厳密に 0」と「0 を含む」の区別
     - 敷き詰めの確認が、わざと抜いた葉を見つけること
3. **合格の題を組む（使う AI の立場で）.**
   - `package/acceptance/lagrange/`：実例 1。μ ∈ [10⁻⁴, 1/2] で零がちょうど 5 つ。
   - `package/acceptance/truss_2_1/`：2-1。①と②の 64×64 区画で、区画ごとの数を出す。
   - 書くのは問題の定義と `classify` だけにし、探索と台帳は部品に任せる。部品の内部に題ごとの特別扱いを入れない。
   - 公開の結果（数や地図）を入力に使わない。照合は監査と研究 PC が後で行う。
   - 頭書きの `claim`、`excluded`、`conventions` を、題ごとに書く。
4. **小さな煙の検査だけ.** 手元では範囲を縮めた試しだけを行う。本番（全範囲）は、監査と Judge の承認の後に研究 PC で一度だけ。
5. **見積もり.** 二つの題の判定回数、研究 PC の時間、台帳の大きさ。

## 返してほしいもの

- 段 1 の commit と、`LEDGER_FORMAT.md`・`API.md` の SHA-256（ここで止まる）
- 承認の後：段 2〜5 の commit、束の SHA-256、自己試験の出力、煙の検査の結果、見積もり
- 固定した python-flint の版
- 設計書から外れた所があれば、その一覧と理由

## しないこと

- 研究 PC での本番の実行（承認の後）。
- PyPI への登録、MCP の窓口、Measure の支援、解析への受け渡し（設計書 §8）。
- main への merge。
