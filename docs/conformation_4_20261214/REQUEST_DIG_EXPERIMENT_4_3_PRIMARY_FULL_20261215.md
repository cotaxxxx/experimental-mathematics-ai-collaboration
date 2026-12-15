# 依頼：Dig へ　4-3 正の束の本番（2026-12-15）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_EXPERIMENT_4_3_PRIMARY_20261215.md`。承認：Judge（`JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md`）。4-2 の正の束と同じ手順。

1. `cotaxxxx/GeoEnclosure` の枝 `astra/stepped-well-4-3-20261215` を `4f75504` の完全な ID で新しい空のフォルダに取り出す（`git rev-parse` で 40 桁を記録）。`git diff --quiet 10bfc1eb4b60d84594215f904a4f7efd394906e5 HEAD -- package/`（部品が 0.3.2 のまま）を確かめる。
2. bwrap の隔離（ネットワークなし）。python-flint 0.9.0・FLINT 3.6.0 は既存のもの（flintlib）。新しい部品は入れない。Python と FLINT の版を記録する。
3. `examples/stepped-well-4-3/` の README のとおり：見出しと小さい試しの SHA256SUMS の照合、`registration.py`（登録した見出しとバイトが同じか）、単体試験、そして本番を一回（両模型、arb、README の本番の命令）。最初の失敗で止まり、やり直さない（単調性の違反で止まった場合も、そのまま報告）。
4. 報告：2 模型の `cells.csv`・`ledger.jsonl`・`CLAIMS.md` の SHA-256、行数、時間、終了コード、各 CLAIMS の三区分の表、出力直下の所見。出力一式を zip にして SHA256SUMS を付け、Judge に渡す（Judge から chat へ）。
5. push しない。
