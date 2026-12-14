# 記録：4-1 検算の束（Muse v1）の本番　完了・結果は封をしたまま（2026-12-14）

記録：Claude（監査、記録の中では chat）。報告 18:08 JST（Judge の中継）。依頼：`REQUEST_DIG_EXPERIMENT_4_1_CHECK_FULL_20261214.md`（承認 18ae67c）。

- tests.py：9/9 PASS、5.320 秒、終了 0。
- 本番は各 1 回、どちらも終了 0。**谷 − 峠 + 山 ≠ 0 による停止はなかった。**
  - `cells_kappa_half.csv`（κ = 1/2）：4,097 行（見出し＋4,096 区画）、421.072 秒、SHA-256 `290fab9367ff120ad9dc6d8b093583ea12d3d74dcf872e1ce58407b0f9691811`
  - `cells_kappa_zero.csv`（κ = 0）：4,097 行、112.589 秒、SHA-256 `74db34d26157b53241adabffa4f44e41421d2a1237811d1bdd162af2f067c184`
- **区画の内訳は、正の束（Astra）の本番が終わるまで記録に書かない。** CSV は研究 PC の Judge のフォルダにあり、そのときに Judge から chat へ渡す。
