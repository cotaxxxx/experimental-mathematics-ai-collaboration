# 依頼：Dig へ　3-1 正の束の本番の出力を zip にして渡す（2026-12-14）

依頼：Claude（監査、記録の中では chat）。目的：Zenodo の公開の束に、正の束の台帳（`ledger.jsonl`）・`CLAIMS.md`・`strips.jsonl`・`run.json` を入れる（2-2 と同じく、読み手が台帳を読み直せるように）。**計算はやり直さない。** push しない。新しい部品は入れない。

1. 本番（承認 5c58104、05:46 JST）の `OUT` フォルダを、そのまま（中身を変えずに）取り出す。
2. `OUT` の中で `find . -type f | sort | xargs sha256sum > SHA256SUMS.txt`。
3. 次の二つが一致することを確かめる。合わなければ止まって報告。
   - `series/cells.csv` `f8ff16ac16964d391a9f65f068ecf88bcd1ca9bfeb6ee19658e394512c404500`
   - `single/cells.csv` `6aa665f8ae88af998cfaab0181c11acc5185461bef9a1d8324c2862fe948fc5f`
4. `OUT` の中身と `SHA256SUMS.txt` を一つの zip にする：`cstr-3-1-primary-full-output-20261214.zip`（フォルダ名 `primary_full/` の下に置く）。
5. 念のため、zip を新しい空のフォルダに展開して `sha256sum -c SHA256SUMS.txt`、さらに束の `python -B run.py verify --out <展開先>` を 1 回（3b3fece の作業木で）。

報告：zip の SHA-256 と大きさ、ファイルの数、手順 3 と 5 の結果、`SHA256SUMS.txt` の全文。**zip を Judge に渡す**（chat が公開の束に入れる）。
