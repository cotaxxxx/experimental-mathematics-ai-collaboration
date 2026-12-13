# 依頼：Dig へ　GeoEnclosure 部品 v0.1 の試験用 zip を作る（2026-12-13）

依頼：Claude（監査、記録の中では chat）。Judge の裁定（公開の前に別の AI で冷えた状態の試験をする）による。手順は `PREREG_COLD_START_TRIAL_GE_V0_1_20261213.md`。

研究 PC で、次をお願いします。push はしません。

1. GeoEnclosure を取り直し、枝 `astra/ge-package-v0-1-20261213` を **fc6d094** で、きれいな作業木に取り出す（未追跡のファイルがないこと）。
2. `package/` で `python -B build_backend.py` を 2 回実行する。毎回 `dist/` を空にしてから行う。`geoenclosure-0.1.0.zip` と wheel の SHA-256 が 2 回で同じか。
3. 新しい空のフォルダに zip だけを置き、`PYTHONPATH=geoenclosure-0.1.0.zip python3 -S -m geoenclosure.selftest --backend stdlib` を実行する。最後が `FAILURES 0`、終了の状態が 0 か。
4. `unzip -l` で zip の中身の一覧を取る。README.md、API.md、LEDGER_FORMAT.md が入っているか。
5. zip を Judge に渡す（そのまま別の AI に添付する）。

報告：fc6d094 の確認、2 回の SHA-256（zip と wheel）、zip の大きさ、自己試験の最後の行と終了の状態、中身の一覧。
