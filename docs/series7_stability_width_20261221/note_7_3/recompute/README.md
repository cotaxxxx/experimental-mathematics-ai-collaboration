# 執筆者の再計算（浮動小数点。区間の保証はない）

- `recompute_7_3.py`　谷の追跡、V = 0 の g、谷の消える g。numpy と jax が要る。k は −11 から 10（n₁ = 2/3 + 4k/3）
- `summarize_7_3.py`　集計。本文で「執筆者の計算」とした数をすべて出す（`summary.txt`）
- `recompute_7_3_cells.csv`　4,048 組。`g_eff`、もとの整数の代表、`g_of_ref1`（[1] の g）、ラベル、V と D（10⁻³⁶ M₄⁴）、ヘッセ行列の最小固有値（10 変数。長さは対数、ずれ d は 1000 倍した座標）
- `recompute_7_3_columns.csv`　22 列。`g_zero` は V = 0、`g_fold` は谷と峠の合体。どちらも g_eff

時間がかかるので、列を分けて並べて流す。

```bash
python recompute_7_3.py a.json 0 1 2 3 4 5 6 7 8 9 10
```

```bash
python recompute_7_3.py b.json -1 -2 -3 -4 -5 -6 -7 -8 -9 -10 -11
```

```bash
python summarize_7_3.py recompute_7_3 a.json b.json
```
