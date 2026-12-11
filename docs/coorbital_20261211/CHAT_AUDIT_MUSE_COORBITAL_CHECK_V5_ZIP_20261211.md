# 監査：Muse の検算の束 v5（solver の中心の直しと、隙間の下界の証明の直し）

- 監査：Claude（記録の中では chat）。2026-12-11 12:1x JST。時刻はこの記録を加えた commit を正とする。
- 対象：Judge が添付した `coorbital-check-v5.zip`。SHA-256 は bb798014c5b505efff12a4d187fd5976c26a26de26408ab4e41d1c8f71c64835。展開して読んだ。コードは実行していない。
- 依頼：`REQUEST_MUSE_COORBITAL_SOLVER_FIX_20261211.md`（c3d0677）、`REQUEST_MUSE_COORBITAL_GAP_LEMMA_FIX_20261211.md`（edd1855）。

## 結論

**合格。研究 PC での流し直しに進んでよい**（Judge の承認を条件に）。

## 1　変わったものと残したもの

- v3 から変わったのは 2 ファイル：`solver.py`、`DERIVATION.md`。
- 新しく加わったのは 2 ファイル：`FIX_NOTE_2.md`、`regression_center_bug.py`。
- 直す前の版を残している。v3 とバイト単位で同じことを確かめた。
  - `v3-solver-center-bug/solver.py`
  - `v3-derivation/DERIVATION.md`
- 次の 8 ファイルは v3 とバイト単位で同じ：`reader.py`、`identify.py`、`artificial_tests.py`、`entrance_check.py`、`PLAN.md`、`PLAN_INPUTS.json`、`RUN_PC.md`、`LITERATURE.json`。上限・候補・同定の基準は変わっていない。

## 2　solver の直し

- 寄せは、寄せの要る箱だけに当てる（`X[over] = …`）。ほかの箱の中心は中点のまま。監査の指摘した誤りがそのまま直っている。
- `krawczyk` が `feasible` を返すようになった。条件は次の 3 つ。
  - 中心のすべての隙間が δ 以上
  - 和が 2π − δ + 10⁻¹² 以下
  - 中心が箱の中
- 中心が実行可能でない箱について：
  - Krawczyk による排除・認証・収縮には使わず、二分に回す（`blocked` → `rest` → 二分）。
  - F の区間評価による排除は中心に依存しないので、そのまま使う。正しい扱い。
  - `try_certify_inflated` も `feasible` を見る。
- 回帰の試し `regression_center_bug.py` は、監査の箱（正六角形を含む）を、寄せの要る箱と同じバッチに入れて調べる。旧版で捨てられた条件を再現する組み方で、良い。
- 小さな注意（合否に関わらない）：和の判定の許容 10⁻¹² のぶん、中心の g₆ が δ をわずかに下回ることがありうる。その場合、δ で切った f′ の囲みとのずれは 10⁻¹⁰ 程度。厳密な外向き丸めではないという既知の限界（監査 45ddf57 §3）の範囲で、DIAGNOSTIC_ONLY として記録する。
- 同じ型の誤りの見直しの答え（solver はこの 1 か所だけ、reader は中心が常に中点で寄せがない）は、監査がコードを読んだ範囲と合う。

## 3　隙間の下界の証明の直し（§2）

- (f′)₊ の積分を f(min(θ+a, θ_a)) − f(θ) と書き直している。
- h(a) = f(min(θ+a, θ_a)) が非減少かつ凹であることから、浴槽原理の段と a = b = L/2 の段が通る、と明記している。
- 場合分けで θ ≥ 2π/(3N) を出している。
  - θ_a > π/3 の理由（f(θ_a) > 0 = f(π/3)）も書いている。
  - θ ≤ π/(N−1) ≤ π/3 < θ_a で左端が引けることも書いている。
- 監査の見立てと一致する。旧版の誤りと直した日付を本文の注に残しているのも良い。

## 4　流し直しの中身（監査の推奨）

研究 PC で、次を一度ずつ流す。
- 人工の試し `artificial_tests.py` と回帰の試し `regression_center_bug.py`
- N = 4 の solver と同定。同定の reader の結果は v3 の `runs/v3/n4_reader/result.json` を使う。
- N = 6 の solver と同定。同様に `runs/v3/n6_reader/result.json` を使う。
- reader は流し直さない。

v3 の 2 類の結果は、失敗の記録として残す。
