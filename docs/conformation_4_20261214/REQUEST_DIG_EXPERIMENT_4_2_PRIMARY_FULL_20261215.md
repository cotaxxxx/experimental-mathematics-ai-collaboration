# 依頼：Dig へ　4-2 正の束の本番（2026-12-15）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_EXPERIMENT_4_2_PRIMARY_20261215.md`。承認：Judge（2026-12-15 09:37 JST「承認」、`JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md`）。4-1 の正の束と同じ手順。

1. `cotaxxxx/GeoEnclosure` の枝 `astra/entanglement-4-2-20261215` を `9b0b3ef16b1269c148e8763e762df6b52487b693` で新しい空のフォルダに取り出す。`git diff --quiet 10bfc1eb4b60d84594215f904a4f7efd394906e5 9b0b3ef -- package/`（部品が 0.3.2 のまま）を確かめる。
2. bwrap の隔離（ネットワークなし）。python-flint 0.9.0・FLINT 3.6.0 は既存のもの（`flintlib`）を使い、新しい部品は入れない。Python と FLINT の版を記録する。
3. `examples/entanglement-4-2/` の README のとおり、`PYTHONPATH=<取り出した所>/package`（と flintlib）で：
   - `(cd headers && sha256sum -c SHA256SUMS)`、`(cd pilot && sha256sum -c SHA256SUMS)`
   - `python3 -B registration.py`（登録した見出しとバイトが同じか）
   - `python3 -B -m unittest -v test_primary`
   - 本番を一回：`python3 -B run.py full --judge-approved --out <新しい絶対パス>`（両模型・両 backend）
   最初の失敗で止まり、やり直さない（SEP の箱で負の小行列式が出て止まった場合も、そのまま報告）。
4. 報告：4 組（plus0・zero1 × stdlib・arb）の `cells.csv`・`ledger.jsonl`・`CLAIMS.md` の SHA-256、行数、`metrics.csv`、出力直下の `SOFTWARE_FINDINGS.md`、時間、終了コード、各 CLAIMS の三区分の表。出力一式を zip にして SHA256SUMS を付け、Judge に渡す（Judge から chat へ）。
5. この本番が終わったら、検算の束（Muse v1）の本番の CSV も Judge に渡してよい（封はここで開ける）。
6. push しない。
