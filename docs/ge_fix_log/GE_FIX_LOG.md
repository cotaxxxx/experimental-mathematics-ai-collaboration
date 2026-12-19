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
| 2 | 2026-12-19 | 実験 6-1、正の束 | 観測式が区画の軸だけの台帳を、部品が正しい台帳として受け入れる。台帳から判定を確かめられない | 軸だけのとき `cover.run` が警告を出す（台帳のバイトは変えない）。README と LEDGER_FORMAT §7 に注意を書く | 候補 |
| 3 | 2026-12-19 | 実験 6-1、正の束の SOFTWARE_FINDINGS | 整数の冪や Horner 評価の補助がない | 多項式の評価の補助を足すか、説明書に書き方の例を置く | 直した（0.4.0、GeoEnclosure commit 9be6b4d） |
| 4 | 2026-12-19 | 実験 6-1、正の束の SOFTWARE_FINDINGS | 飛び地の区画だけを流す方法が説明書にない（試しの外を除外として登録すればできる） | 説明書の例にする | 候補 |
| 5 | 2026-12-19 | 実験 6-1、Ollama の試し（qwen2.5-coder 14B） | 有理数でない値（float など）を渡すと `rational: expected str` とだけ言う。本当は Fraction、int、有理数の文字列を受け取る。渡した型も言わない。モデルは 8 回直しても抜けられなかった。trial.zip で確認：`i/40`（float）を Box に渡していた。説明書には float を拒むと書いてあり、モデルは誤りの行に触れなかったので、主因ではなく助長した要因 | 文言を「expected Fraction, int or rational string, got float」のようにする。float は「Fraction("1/4") か "1/4" で渡す」と例を添える | 候補 |
| 6 | 2026-12-19 | 実験 6-1、Ollama の試し | 1 次元の根を求める道具がないため、モデルが `en.roots` を作り出した（ほかに `en.axis`、`en.div` など部品にない名前も使った）。#1 と同じ穴を、別のモデルが別の形で示した | #1 の `roots1d` を公開すれば両方に効く。説明書の冒頭に「よくある書き間違い」の短い表を置く | 候補 |
| 7 | 2026-12-19 | 実験 6-1、Ollama の試し 3 | `Box` には `midpoint()` があるが、`Interval` にはない（`bounds()` だけ）。モデルは区間の midpoint を 6 回続けて呼んだ | `Interval.midpoint() -> Q` を足す。または API.md の Interval の節に「中心は bounds() から作る。midpoint は Box だけ」と書く | 直した（0.4.0、GeoEnclosure commit 9be6b4d） |

## 出どころのファイル

- `docs/series6_quantum_gravity_20261218/GE_FINDINGS_FROM_6_1_20261219.md`（1〜4）
- `docs/series6_quantum_gravity_20261218/ollama_trial/RECORD_OLLAMA_TRIAL_6_1_20261219.md` と `CHAT_AUDIT_OLLAMA_TRIAL_6_1_20261219.md`（5、6）、`CHAT_AUDIT_OLLAMA_TRIAL_3_6_1_20261219.md`（6 の補い、7）
- 0.4.0 の依頼書の控え（1、2 と説明書。保留）：`docs/series6_quantum_gravity_20261218/REQUEST_ASTRA_GE_PACKAGE_0_4_0_20261219.md`

## 書き足し方

実験ごとに、作り手が部品でつまずいた所、説明書が足りなかった所、監査が気づいた所を一行ずつ足す。直したら、状態を「直した（0.x.y、commit）」に変える。行は消さない。
