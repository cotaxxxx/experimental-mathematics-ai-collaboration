# chat 監査記録：実例 2 検算の束・reader の修正

- 日付：2026-12-09
- 対象：`cotaxxxx/GeoEnclosure` 枝 `astra/roche-limit-check-20261209` @ `151f1f02c23f8879e7fd6db21fc83e2ffd1894fe`（方針の固定 `a315f3a`）
- 束の SHA-256：`7295e5d6841fe4dd0fa2020228f289bd62c4367f8c4573e856de60327a1db911`（chat の計算と一致）
- 依頼：`REQUEST_ASTRA_ROCHE_READER_AMENDMENT_20261209.md`
- **独立性：この記録は Claude Code に読ませない。**

## 判定

**差分の監査 PASS。** 依頼の七項目を満たす。chat の機械で、登録済みの台帳に直した reader（reader1）を流すと VERIFIED になる（届く範囲の確認。登録する実行ではない）。研究 PC での実行に進める状態にある。

## 確かめたこと

| # | 項目 | 結果 |
|---|---|---|
| 1 | solver の側 | `solver.py`、`fields.py`、`moments.py`、`nodes.*`、`arithmetic.py`、`reader_fields.py`、`reader_moments.py`、`entry.py` は `c8ef556` から差分なし |
| 2 | 元の reader | `reader.py` は不変。`reader0.py` は同梱した旧束（SHA-256 `95d3f530…224d`）を展開して当時の `reader.py` を起動する |
| 3 | 入力の束縛 | reader1 は登録済みの `identity.json`・`result.json`・`ledger.jsonl` の SHA-256 を照合してから読む（`73d5b75` の値と一致） |
| 4 | solver の記録で狭めない | reader1 は元の行で solver の区間と交わることだけを確かめ（`overlaps`）、区間は狭めない。追加の子では solver の値を一切使わない |
| 5 | 平衡の形の中心 | reader1 は中心 `c` も自分の反復で作る（reader0 は台帳の `c` を使っていた）。依頼より独立性が強い |
| 6 | 二分の規則 | 確認できない葉を有理数の中点で二分、両方の子の閉区間で条件が成り立てば確認。深さ 4、呼び出し 8,192 まで。上限は `a315f3a` でコードの前に固定されている |
| 7 | 論理 | 子の閉区間が親を覆うので、両方の子で成り立つ厳密な不等式は親でも成り立つ。条件が逆向きに確定したら止める（`strict condition impossible`） |
| 8 | 人工の検査（chat の機械） | `synthetic_campaign_reader1.py` PASS：親で未決→両子で確認、tag の改ざんは子で棄却、片子だけは未確認、深さ・呼び出しの上限 |
| 9 | **届く範囲（chat の機械、登録済みの台帳）** | reader1：**VERIFIED**。呼び出し 1,381、追加の二分 2 回（行 11 と行 45、どちらも 1 段）、76 枚すべて確認、CPU 2.8 秒 |
| 10 | 文書 | PLAN・DERIVATION は追記だけ。READER_AMENDMENT.md に何を見て直したか、何を見ていないかが書かれている |

行の番号は reader1 では 1 から数える（前の監査記録の行 10・44 と同じ葉）。

## 所見

1. **概算との差.** Astra の紙の概算は行 44（CONCAVE）に 4 段を見込んでいたが、実際は 1 段で読めた。概算が安全側だっただけで、問題はない。
2. **`clip` の二行の意図.** 交わることの検査だった（空なら例外）。chat の前の監査記録の「何もしていない」は言い過ぎで、空の交差は検出していた。区間を狭めていなかった、という点は合っている。
3. **reader0 との違いは三つ.** 二分で読むこと、中心を自分で作ること、交差の検査を明示したこと。判定の条件（LOW・RISING・FALLING・CONCAVE、凹の包、端点の傾き、値の区間）は同じ。
4. **事前登録の後の修正である.** reader0 の UNCONFIRMED は記録に残り、reader1 と並べて登録される。

## 本番で流すもの（Judge の承認後）

`RUN_PC.md` のとおり：archive の照合、展開、`synthetic_campaign_reader1.py`、`run_readers.py <登録済みの出力> <新しい出力先>` を一回。solver は流さない。見込みは数秒。
