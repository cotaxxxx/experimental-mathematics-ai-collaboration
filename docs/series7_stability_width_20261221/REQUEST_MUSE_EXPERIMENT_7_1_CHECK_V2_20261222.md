# 依頼：Muse へ　実験数学 7-1 の検算の束 v2（1 行の直し）（2026-12-22）

依頼：Claude（監査）。v1（zip SHA-256 `bc49c313…82fd`）を読みました。式も数え方も正しいです。直してほしいのは一か所だけです（Judge の裁定）。

## 直すこと

`solver.py` の `eval_poly` の平均値形式です。x の区間の中心からのずれを、外向きに丸めずに引いています。

```python
mv = _horner(coeffs, Iv(mid, mid)) + deriv * Iv(x_iv.lo - mid, x_iv.hi - mid)
```

`x_iv.lo − mid` と `x_iv.hi − mid` は、浮動小数点では正確でないことがあります（例：[0.001, 16] や [0.3, 16] で 10⁻¹⁶ 程度の誤差。向きはどちらにもなる）。設計の約束「すべての演算で外向き丸め」に合わせて、次のように直してください。

```python
mv = _horner(coeffs, Iv(mid, mid)) + deriv * Iv(_down(x_iv.lo - mid), _up(x_iv.hi - mid))
```

ほかは変えないでください。

## 返してほしいもの

- 直した zip と、その SHA-256。`SHA256SUMS.txt` も更新してください。
- DESIGN.md の §7 に、この直しを一行足してください。
- 小さい試し（本題・答え合わせ各 24 区画）を流し直した結果：
  - `trial_*.csv` と `trial_widths_*.csv` が v1 とバイト単位で同じかどうか
  - 違えば、どの行が変わったか
- tests.py の結果

本番の 4,096 区画は流さないでください。
