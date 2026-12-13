# 監査：Muse の台帳の検算器 fix3（形式 0.1 と 0.2）（2026-12-13）

記録：Claude（監査、記録の中では chat）。受け取り 22:29 JST（Judge の中継）。依頼：`REQUEST_MUSE_GE_LEDGER_CHECKER_FIX3_20261213.md`。

- zip：`muse_zips/geoenclosure-ledger-checker-fix3-20261213.zip`、SHA-256 `f96b11202b8b883171060752d5856c597ec3cb3aebe36c673d9b5d5328ef3b3e`。中の SHA256SUMS.txt で 4 ファイル一致（checker.py、tests.py、README.md、AMBIGUITIES.md）。
- 読むだけ。コードは chat の環境で実行していない。

## 確かめたこと

- **独立性**：README に、正本 LEDGER_FORMAT 0.2（`ed5360b1…d00f`）だけから作り、他の実装・台帳は見ていないと明記。
- **版の組**：0.2/0.2.0 と 0.1/0.1.0 の二組だけを認め、表題は CLAIMS.md の組み直しのバイト照合に含める。0.1 の exp・logp と新しい二つの状態は、再評価の指定がなくても形式の段で拒む（読み 11・12）。
- **stdlib の exp（`_fp_exp_interval`）を読んで確かめた.** |x| ≤ 1/2 に縮め、項を外向きに丸めた区間で回す。残りの上界は (1/2)^n/(n+1)! の 2 倍で、真の上界 2·(1/2)^(n+1)/(n+1)! の 2 倍にあたる（大きめで安全）。m 回の二乗は下を床、上を天井。負の x はそのまま Taylor で、包みは区間で保たれる。
- **stdlib の ln（`_fp_ln_interval`、`_fp_atanh2_interval`）**：q = 2^k r（1 ≤ r < 2）、ln r = 2 atanh((r−1)/(r+1))、比は 1/3 未満。残りは 4·y^(2n+3)/(2n+3) で、真の上界 2·(9/8)·y^(2n+3)/(2n+3) より大きい。k < 0 の掛け算は端を入れ替えている。
- **床（`_floor_scaled`）**：包み [lo, hi]（尺度 2^t）を 2^(t−p) で割った床が一致すれば、それが ⌊2^p f(q)⌋。一致しなければ t を 128 ずつ上げる（最大 64 回）。正しい。
- 方法は部品（Astra）の `_transcendental.py` と同じ系統（縮めて級数、atanh）だが、コードは別物で、定義が「格子への床」なので、どの正しい方法でも同じ端になる（読み 13）。
- 読み 1〜10 は fix2 から変えていない（読み 1 は Judge の裁定どおり `"0.9.0"` で締める）。

## 残る点

- 研究 PC で自己試験と、次の台帳への適用を行う（依頼 `REQUEST_DIG_MUSE_CHECKER_FIX3_20261213.md`）：0.2.0 の実例 1（6 本、Arb と stdlib）、2-2 で公開した 4 本（0.1）、他の AI での試験の 9 本（0.2、stdlib、exp を含む 3 本を含む）。
