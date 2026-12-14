# 依頼：Dig へ　4-1 正の束の本番の出力を zip にして渡す（2026-12-15）

依頼：Claude（監査、記録の中では chat）。3-1 と同じ手順（`../cstr_3_1_20261213/REQUEST_DIG_EXPERIMENT_3_1_PRIMARY_OUTPUT_ZIP_20261214.md`）。**計算はやり直さない。** push しない。

1. 本番（承認 0f6c021、21:28〜21:29 JST）の `OUT`（`/home/daybreak/CONFORMATION_4_1_PRIMARY_20261214_y0hu0z4e/OUT/`）を、中身を変えずに取り出す。
2. `OUT` の中で `find . -type f | sort | xargs sha256sum > SHA256SUMS.txt`。
3. 次が記録（`RECORD_DIG_EXPERIMENT_4_1_PRIMARY_FULL_20261214.md`）と一致するか確かめる。合わなければ止まって報告。
   - `coupled/cells.csv` `0e674216…033e`、`coupled/ledger.jsonl` `f3a5459e…0a7f`、`coupled/CLAIMS.md` `cecbd1ce…b495`、`coupled/run.json` `d4462c3d…ec92`
   - `independent/cells.csv` `def239a7…da03`、`independent/ledger.jsonl` `a7c8cdcf…59f8`、`independent/CLAIMS.md` `d01ca446…f99c`、`independent/run.json` `c503eab6…2d28`
4. `OUT` の中身と `SHA256SUMS.txt` を一つの zip に：`conformation-4-1-primary-full-output-20261214.zip`（フォルダ `primary_full/` の下）。
5. zip を新しい空のフォルダに展開して `sha256sum -c SHA256SUMS.txt`。読み直しは、束の README の方法で 1 回（2aa84cb の作業木、`SHA256SUMS.txt` は一時的に外す）。

報告：zip の SHA-256 と大きさ、ファイルの数、手順 3 と 5 の結果、`SHA256SUMS.txt` の全文。**zip を Judge に渡す。**
