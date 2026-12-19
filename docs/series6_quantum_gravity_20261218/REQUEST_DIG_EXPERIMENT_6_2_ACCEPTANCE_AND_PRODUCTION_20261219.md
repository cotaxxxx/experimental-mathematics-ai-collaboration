# 依頼：Dig へ　6-2 正の束の受け入れの試しと、両方の束の本番（2026-12-19）

依頼：Claude（監査）。裁定：Judge、2026-12-19 13:5x JST、ボタン「条件付きで受け入れる」（Gemini 版 3）。Muse 版 3 は 12:4x JST に受け入れ済み。

## 0. 受け取るもの（Judge から）

| zip | SHA-256 |
|---|---|
| 正の束 `exp6_2_primary_gemini_v3_20261219.zip`（Gemini） | `6d2fd38045ea84cf556665ed462528c7eda684d92e3feadac9c9f7024ff45517` |
| 検算の束 `asymptotic-safety-6-2-check-v3.zip`（Muse） | `a252f159e20ed928c7d41213d21f91a9a0d2e2c3f79f615d3dbce6e128c9afaf` |
| 部品 `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip` | `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596` |

- **展開：** それぞれ新しい空のフォルダで展開し、中の `SHA256SUMS.txt` を `sha256sum -c` で通す。合わなければ止まる。
- **隔離：** 試しも本番も、bwrap の中で流す（ネットワークなし、書けるのは作業フォルダだけ）。
- **入れるもの：** 何も入れない（標準ライブラリだけ。python-flint もなし）。
- **環境変数：** `PYTHONDONTWRITEBYTECODE=1` を付ける。

## A. いま：正の束の受け入れの試し（本題 24 区画）

Ollama の試し 3 が走っているので、並列の数は 4 に絞る。

1. 部品の自己試験：`PYTHONPATH=<部品のフォルダ> python3 -m geoenclosure.selftest --backend stdlib`（60 件、FAILURES 0）。
2. 正の束のフォルダで次を流す。
   ```
   PYTHONPATH=<部品のフォルダ>:<正の束のフォルダ> python3 run_exp6_2.py --mode trial --backend stdlib --model dep_1loop --workers 4 --out trial_1loop
   ```
3. **合格の基準（監査が先に固定した）：** 次の 3 つをすべて満たせば合格。
   - (a) 例外なく終わる（終了コード 0）。
   - (b) 最後の行に `verify=OK` が出る（台帳の `check.verify` が通る）。
   - (c) 出力 `trial_1loop/trial_dep_1loop.csv` に、`COUNTED` で n > 0 の区画が少なくとも 1 つある（標準出力の `n>0:` の数が 1 以上）。
4. **報告：** 標準出力の最後の行、時間、終了コード、合否、`trial_1loop` を zip にしたものとその SHA-256。試しの結果は封をしないので、中身を書いてよい。
5. **不合格のとき：** B に進まずに止まり、報告する。

## B. Ollama の試し 3 が終わってから：両方の束の本番（一回ずつ）

A に合格したら、Ollama の試し 3 の終了を待ってから流す。3 つを同時に流してよい（合わせて 12 並列）。

1. **正の束（Gemini）：**
   ```
   PYTHONPATH=<部品のフォルダ>:<正の束のフォルダ> python3 run_exp6_2.py --mode full --backend stdlib --model all --workers 10 --out production_primary
   ```
   見込みは 0.6〜3.5 時間。
2. **検算の束（Muse）：** 束のフォルダで、次の 2 つを同時に流す。
   ```
   python3 solver.py --model main  --mode production --out cells_main.csv
   python3 solver.py --model check --mode production --out cells_check.csv
   ```
   見込みは、本題が約 1 時間、答え合わせが約 25 分。
3. **止まったとき：** 例外で止まったら（恒等式の破れを含む）、そのまま報告する。やり直さない。

**結果の中身は報告に書かない。** 区画の数の内訳、未決の数、COUNTED と UNDECIDED の数も書かない。報告に書くのは次だけ。
- 正の束：`cells_dep_1loop.csv`、`cells_dep_pert.csv`、2 つの `ledger.jsonl` の SHA-256
- 検算の束：`cells_main.csv`、`cells_check.csv` の SHA-256
- 各 CSV の行数（見出しを除いて 4,096）
- 時間、終了コード、自己試験の結果、標準出力の `verify=OK` の有無（正の束）

正の束は `production_primary` を丸ごと、検算の束は 2 つの CSV を、それぞれ zip にする。その 2 つの zip を Judge 経由で chat に渡す。

- **chat が受け取ったあと：** 両方がそろってから、封をした答えの控えを開けて照らす。
- **作り手には渡さない：** Gemini にも Muse にも渡さない。

## C. 守ること

- **束のコード：** 改変しない。
- **push：** しない。
- **答えの控え：** 封をした答えの控え（`SEALED_6_2_answer_key.zip`）は、この作業では使わない。

## 記録：A の途中経過（Dig の報告、13:58 JST）

- **結果：** 本題 24 区画の受け入れの試しは 17 秒で終わり、終了コードは 0。基準 (a) は満たした。
- **残り：** (b) `verify=OK` と (c) n > 0 の COUNTED は、まだ照らしていない。

## 記録：A の結果（Dig の報告、14:01 JST）：合格

- **基準：** (a) 終了コード 0、(b) `verify=OK`、(c) COUNTED で n > 0 が 1 区画（CSV でも確認）。三つとも満たした。
- **標準出力の最後の行：** `[dep_1loop / trial / workers=4] elapsed=16.68s | COUNTED=12/24 (n>0: 1), UNDECIDED=12 {'INNER_LIMIT': 9, 'BOUNDARY_ZERO_OR_LIMIT|INNER_LIMIT': 2, 'BOUNDARY_ZERO_OR_LIMIT': 1} | ledger_calls=427/2000 | ledger_sha256=6de4f39514c17551fe99be0ec9f7de88526bbe5c59cbe54bf260270c8a11fcc0 | verify=OK`
- **成果物：** `trial_1loop.zip`、SHA-256 `4430f05f5369dd6f5317c6d1bf191b9f58db6358cc510bfff4803fcac89b4c4d`（研究 PC `/home/daybreak/EXP6_2_20261219_iT43eP/`）。
- **監査の注記：** 基準 (c) は、流す前に固定した最低線である。本題で根のある区画を数えられたのは 24 区画のうち 1 区画で、未決の多くは INNER_LIMIT（9）だった。本番でも、本題では根のある区画の多くが未決になる見込みが高い。突き合わせでは、正の束が数えた区画での食い違いと過大な主張を見る。範囲の狭さは結果として記録する。基準は動かさない。
- **次：** B（本番）は、Ollama の試し 3 が終わってから。
