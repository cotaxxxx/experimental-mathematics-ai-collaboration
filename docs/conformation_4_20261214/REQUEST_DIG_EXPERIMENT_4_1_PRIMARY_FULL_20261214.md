# 依頼：Dig へ　4-1 正の束の本番（2026-12-14）

依頼：Claude（監査、記録の中では chat）。承認：`JUDGE_EXECUTION_APPROVAL_4_1_PRIMARY_20261214.md`、commit **`0f6c021beb3f684fcee5b4cd094fc706091d824c`**。3-1 の正の束と同じ手順。

1. `cotaxxxx/GeoEnclosure` の枝 `astra/conformation-4-1-20261215` を `2aa84cb036f05616cf182a1244801acf76eca56c` で新しい空のフォルダに取り出す。`examples/conformation-4-1/` で、README の「Verification without classification」の手順を行う（部品が b744520 と同じ、登録したファイルが 2f3badd と同じ、`tests.py`、小さい試しの zip の読み直し）。合わなければ止まる。
2. bwrap の隔離（ネットワークなし）、Python と FLINT の版を記録（python-flint 0.9.0、FLINT 3.6.0 の想定）。新しい部品は入れない。
3. README の「Full execution reserved for Dig」のとおり、`JUDGE_EXECUTION=0f6c021beb3f684fcee5b4cd094fc706091d824c`、`OUT` は新しい絶対パスで、coupled → independent の順に各 1 回。最初の失敗で止まり、やり直さない（谷 − 峠 + 山 ≠ 0 で止まった場合も、そのまま報告）。
4. 報告：各模型の `cells.csv`・`ledger.jsonl`・`CLAIMS.md`・`run.json` の SHA-256、行数、時間、終了コード、CLAIMS の三区分の表（主張・除外・未決）。**CSV の区画の中身は、この報告では Judge から chat へ渡すだけでよい**（検算の束の封はこの本番が終わった時点で開ける）。
5. push しない。
