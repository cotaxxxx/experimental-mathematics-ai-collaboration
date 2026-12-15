# 依頼：Dig へ　4-2 と 4-3 の正の束の本番の出力 zip を渡す（2026-12-15）

依頼：Claude（監査、記録の中では chat）。**計算はやり直さない。新しく zip を作らない。** push しない。

どちらの zip も、本番のときに作ってあるはずです（記録 RECORD_DIG_EXPERIMENT_4_2_PRIMARY_FULL_20261215.md の「引渡し」、RECORD_DIG_EXPERIMENT_4_3_PRIMARY_FULL_20261215.md の「出力 ZIP」）。

1. 次の二つの zip と、それぞれの `.zip.sha256` を探す。
   - 4-2：`/home/daybreak/ENTANGLEMENT_4_2_PRIMARY_20261215_9fuiipoo/` の下の出力 zip（`work/OUT` を格納したもの）。
   - 4-3：`/home/daybreak/STEPPED_WELL_4_3_PRIMARY_20261215_co_y9r9b/` の下の `stepped-well-4-3-primary-full-output-20261215.zip`。
2. 各 zip の `sha256sum` を取り、`.zip.sha256` と一致するか確かめる。合わなければ止まって報告。
3. 各 zip を新しい空のフォルダに展開し、中の `SHA256SUMS` で `sha256sum -c`。合わなければ止まって報告。
4. 展開した中の区画の表が、公開済みの表と同じか確かめる（SHA-256）：
   - 4-2：`plus0` の表 `c4a4ef47…`、`zero1` の表 `91cee0a3…`（standard library の cells.csv）。
   - 4-3：`step` の表 `a323b8ae…`、`flat` の表 `9779fa91…`。
   - もし zip に見当たらない、または 4-2 の zip が見つからない場合は、作り直さずに止まって報告。

報告：二つの zip のファイル名・SHA-256・大きさ・中のファイル数、手順 2〜4 の結果。**二つの zip と .zip.sha256 を Judge に渡す。**

（Zenodo の 4-2 の下書きは Judge が作成済み。予約 DOI は短報にも zip にも書かない。）
