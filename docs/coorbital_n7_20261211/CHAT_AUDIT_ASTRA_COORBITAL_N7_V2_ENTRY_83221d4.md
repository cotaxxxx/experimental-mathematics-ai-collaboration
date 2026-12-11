# 監査と Judge 裁定：Astra の N = 7 正の束 v2（入口 PASS、83221d4）と本番の承認

- 監査：Claude（記録の中では chat）。2026-12-11 23:4x JST。時刻はこの記録を加えた commit を正とする。
- 対象：GeoEnclosure `astra/coorbital-n7-20261211`。
  - 7c8e850：AMENDMENT と v1 の保存
  - b33e32b：v2 のコードと固定入力
  - 83221d4：入口の原票、報告、束
- v2 の束 `coorbital-n7-primary-v2.tar.gz` の SHA-256 `a20da27d8360b7c47b130a70d0c4837150dad9bdba1b5136b0c86bb4b0896c1b`。登録された束から監査が計算した値と一致した。
- 監査は枝を別の場所で読んだ。束のコードは実行していない。

## 確かめたこと

1. **v1 から v2 への変更は、裁定 12a36b8 の範囲だけ。**
   - コードの差は `entry.py` の 1 行だけ。正七角形の半径を、`S>>16` から設定の `entry_regular_radius_bits` に替えた。
   - `PLAN_INPUTS.json` に `"entry_regular_radius_bits": 18` を 1 行足した。
   - `PLAN.md` は入口 3 の半径だけを 2⁻¹⁸ に改めた。
   - ほかのコード（campaign、certify、forces、geometry、interval、io_record、n7_pc_runner、synthetic）に差はない。
2. **v1 は残っている。** `development/v1_entry_stop/` に、v1 のコード、事前登録、入口の原票（STOP）、人工の試しの結果（FAIL を含む）、束がある。束の SHA-256 は `917b2613…` のまま。
3. **入口は 18/18 PASS**（`entry_results/summary.json`）。
   - 正七角形の上界は、地図 A で 0.5832268917928047、地図 O で 0.1717684755532609。
   - 監査の独立の計算（0.5832、0.1718。`chat_checks/astra_n7_heptagon_contraction_check_output.txt`）と合う。
4. **本番の起動まわり**（`n7_pc_runner.py`、README）。
   - 4 つの工程（素朴版の生産、素朴版の読み直し、GeoEnclosure 版の生産、GeoEnclosure 版の読み直し）を順に流す。
   - 起動のたびに、束の目録と保存済みの入口を確かめる。
   - 40 桁の実行承認（依頼の commit とは別のもの）がないと動かない。
   - reader は、solver の台帳の SHA-256 を照合してから読む。
   - 台帳は gzip で書く。
   - 起動は `env --default-signal=INT`。スクリプトの名前は Python 標準のモジュール名とぶつからない。
   - 依存は mpmath 1.3.0 と numpy 2.3.5 で、研究 PC にあるものと同じ。

## 判定：本番へ進めてよい

## Judge 裁定（2026-12-11 23:4x JST）

- Judge がボタンで「承認・Muse の後に流す（推奨）」を選んだ。
- **実行承認は、この記録を加えた commit（40 桁）とする。** Dig は、この値を `--judge-execution` に渡す。
- 研究 PC では一度に一つの束にする。Muse の検算の束の本番（13e8de6）が終わり、その登録が済んでから流す。
- 4 つの工程を README の順に、それぞれ一度だけ流す。BUDGET でも、そのまま登録する。
- 台帳（`ledger.jsonl.gz`、`reader.jsonl.gz`）が 100 MB を超えたら、git には入れず研究 PC に置く（裁定 9709d47 の決定 2）。git には SHA-256・大きさ・行数だけを登録する。
