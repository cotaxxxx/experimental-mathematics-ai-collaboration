# 依頼書：Astra 宛　実例 2 検算の束・reader の修正

- 日付：2026-12-09
- 承認名：`ROCHE_CHECK_READER_AMENDMENT_APPROVAL`
- Judge の回答：「Astra に reader の修正を依頼」（chat の推奨と同じ）
- 対象：`astra/roche-limit-check-20261209` @ `c8ef556`。実行の記録は `dig/roche-limit-check-result-20261209` @ `73d5b75`
- **独立性：正の束（Claude Code）の枝、その結果の枝 `dig/roche-limit-primary-result-*`、chat の `chat_checks/`、`CHAT_AUDIT_CLAUDECODE_*`、`CHAT_AUDIT_ROCHE_PRIMARY_*`、`MUSE_REVIEW_*` は読まない。**

## 起きたこと

研究 PC で一回流した。前提の検査（archive、synthetic、campaign、entry verify）はすべて通った。

- solver：`COVERED`。呼び出し 1,335 回、訪問 88、CPU 0.32 秒。台帳 119 行。
- reader：`UNCONFIRMED`、理由 `reader did not certify RISING`。

chat が台帳の全行を reader の包みで読んで調べた（登録された実行のやり直しではない）。reader の条件が成り立たない葉は、76 枚のうち次の 2 枚だけである。

| 行 | tag | X | 量 | solver の記録 | reader 自身の包み |
|---|---|---|---|---|---|
| 10 | RISING | [897/8192, 127/1024] | tangent | [0.0055, 0.4532] | [−0.0034, 0.4564] |
| 44 | CONCAVE | [2325/8192, 611/2048] | curvature | [−1.447, −0.0063] | [−1.490, +0.0641] |

solver と reader の区間が交わらない行は一つもない。reader の包みが少し広く、solver がぎりぎりで読んだ符号を読めなかった、という形である。

もう一点。`reader.py` の `graph` にある `h.clip(unpack(row["h"]))` と `f[k].clip(unpack(row["fields"][k]))` は、`clip` が新しい区間を返すだけなので、返り値を捨てていて何もしていない。意図を報告してほしい。

## 頼むこと

reader を、**solver の記録に頼らずに**全部の葉を読めるように直す。

1. **方針.** reader が自分の包みで葉の条件を確かめられないとき、reader がその葉の X を自分で二分し、半分ずつ自分の包みで読む。両方で条件が成り立てば、その葉は確認できたとする。深さの上限と呼び出しの上限は、コードを書く前に決めて文書に書く。呼び出しの上限は事前登録の 8,192 を超えない。
2. **solver の記録で区間を狭めない.** 上の二行の `clip` を「効くように直す」ことはしない。reader が solver の区間と共通部分を取ると、solver の主張をそのまま受け取ることになる。二行は削るか、検査（交わることの確認）に変える。
3. **solver と台帳は変えない.** `solver.py`、`fields.py`、`moments.py`、節点表、登録済みの `ledger.jsonl`・`result.json` には触れない。
4. **二つの reader を並べる.** 事前登録どおりの reader は `reader0` として残す。直した reader を別の名前で足す。記録には両方の結果を載せる（`reader0` は UNCONFIRMED のまま）。
5. **文書.** PLAN と DERIVATION は末尾への追記だけにする。「事前登録の後の修正」であること、何を見て直したか（上の表）、何を見ていないかを書く。二分した葉での条件から元の葉での主張が従うことを、一段落で書く。
6. **届く範囲の見積もり.** 直した reader が、上の 2 枚を何段の二分で読めると見込むかを、紙の概算で書く。**登録済みの台帳に直した reader を流さない**（それは chat が監査で行い、本番は研究 PC で一回だけ流す）。人工の台帳（synthetic_campaign）での確認は流してよい。確認できない葉を二分して読む場合の人工の例を一つ足す。
7. **改ざんの検査.** 二分で読むようにしても、誤った tag の葉（傾きの符号が逆、など）が確認されないことを、人工の例で確かめる。

## 返してほしいもの

- 枝 `astra/roche-limit-check-20261209` への追加の commit（束の SHA-256 を更新）
- 報告：commit、束の SHA-256、`clip` の二行の意図、決めた上限、概算、人工の確認の結果

## この後の順番

1. Astra が直した束を出す。
2. chat が差分を監査する。登録済みの台帳に直した reader を流して、届くかどうかを見る。
3. Judge が実行を承認する。
4. 研究 PC で、登録済みの台帳に対して `reader0` と直した reader を一回ずつ流す。solver は流し直さない。
