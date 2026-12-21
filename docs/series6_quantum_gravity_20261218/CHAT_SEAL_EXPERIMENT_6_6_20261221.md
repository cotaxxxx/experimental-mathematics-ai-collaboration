# 封：実験数学 6-6 の答えの控え（Reissner–Nordström）（2026-12-21）

記録：Claude（監査）。両方の束の本番が終わるまで、ここにはハッシュだけを書く。控えの中身と台本は研究リポジトリに入れず、作り手にも渡さない（保管のため Judge に渡す）。小さい試しとも照らさない。

| ファイル | SHA-256 |
|---|---|
| `make_answer_key_6_6.py`（監査の台本、正確な有理数の計算だけ） | `30f96fdc67a2d39cb4611266a9b2e25b33380e8b81700362d0fe75829b7df8f8` |
| `ANSWER_KEY_6_6_CHECK_RN.csv`（4,096 行、列 `i,j,label`） | `4a42bb13ec482c4119d21e8b84d56da16ea024295d542a383db0363fb615aefb` |

**作り方。** RN では、外側の光の輪の位置 x_c を変数にすると w が x_c の 2 次式で書け、三つの符号がそれぞれ x_c の低い次数の多項式の符号に帰着する（監査が手で導いた）。境の w を有理数の上下の評価で区画の境から離れていることを確かめ、境を含む閉じた区画は未決にした。答えは w だけで決まり、γ の向きには同じ。

照らし方：両方の束の `cells_check.csv` と、組（h, L, t, s_Ω, s_λ, s_Q）で照らす。控えで未決の区画は照らさない。

## 検算の束（Muse v1）の本番の結果（開けずに受け取ったハッシュ）

| ファイル | SHA-256 | 受け取り |
|---|---|---|
| `production_check_6_6.zip`（Dig、研究 PC） | `d3aec7116760fe1046718f2a343dc860fb16837ccad57e1f778b633b3f521fe2` | 2026-12-21 13:57 JST、Judge が中継（ハッシュだけ） |

中身は、正の束の本番が終わるまで監査も開けない。

## 正の束（Codex v1）の本番の結果（開けずに受け取ったハッシュ）

2026-12-21 18:45 JST、Judge が中継した Dig の報告。関門：照合 21 件、自己試験 93 件・失敗 0、試しの CSV と台帳 4 本が同一。本番（本題 64 秒・RN 39 秒）と全葉の再生（42 秒・28 秒）はすべて終了コード 0。CSV は見出しを除き各 4,096 行。

| ファイル | SHA-256 |
|---|---|
| `production_primary_6_6.zip`（642,129 B） | `8ffa676409e7fabdbab373cd5a237dbb5692701be3086e862dabb352e3d012af` |
| `main/cells_main.csv` | `175952870f98ee16c7bccffead4b23896529b50b05e5f99a3f89284b6789eaef` |
| `check/cells_check.csv` | `2325448118e8b303f9dc3c8a0bd8a757de1aecbf28b6cf4226ff34ef0943a681` |
| `main/ledger/ledger.jsonl` | `1537ee4d005cd856cfb44525bea2e5dade2ce29f56516e9342d3be0f582f82d5` |
| `check/ledger/ledger.jsonl` | `e78efd8e8401e5374d2c42f3516f34643b37fa35f63fb35b1076e28014ed9496` |
| `verify_main.log` | `eef01f17961e878efdc04b4db6b1d62d3595d24ea246077ab743ef2c89df71a4` |
| `verify_check.log` | `e6a2619893d7a3b0232800c06324670b6da6ce2acbfae388d6f8a24c7af3cfa1` |

検算の束の結果 zip（`production_check_6_6.zip`、24,492 B）は、13:57 に記録したハッシュ `d3aec711…` のもの。両方の本番が揃った。開けるのは Judge の裁定のあと。
