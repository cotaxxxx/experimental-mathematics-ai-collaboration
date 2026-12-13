# 依頼：Dig へ　GE 部品 0.3.0 の確認（2026-12-13）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_GE_PACKAGE_0_3_0_TRIG_20261213.md`。push はしない。新しい部品は入れない。venv312（python-flint 0.9.0、FLINT 3.6.0）を使う。手順は 0.2.0 の依頼（`REQUEST_DIG_GE_PACKAGE_0_2_0_20261213.md`）と同じで、次だけ変える。

1. GeoEnclosure 枝 `astra/ge-package-v0-1-20261213` を **8a27cbe** で、きれいな作業木に取り出す。
2. `build_backend.py` を 2 回。期待：zip `8737db29196411b5364944914350c471026b67bdb3efdba735d6581b6bf8157e`、wheel `54748eb822f584a6563d96c9c90aa544ad058ad7166d0c4b4b10c45ad6ee6406`。zip だけで stdlib の自己試験（`python3 -S` と、`-I` の起動例の両方）。**zip を Judge に渡す**（角度の題の試験に使う）。
3. 研究 PC で自己試験 arb・stdlib（各 50 件、FAILURES 0）。
4. 実例 1 の全範囲：`prereg/v03_lagrange.jsonl`（7b09283 で登録）の 6 本を、`STAGE_TRIG.md` の台本で full を含めて流し、全葉を `check.verify` で読み直す。full の 2 本が未決 0・すべて roots=5 か。
5. 0.3.0 の `check.verify` で、次を全葉読み直す（形式の後方互換）：2-2 で公開した 4 本（0.1）、0.2.0 の実例 1 の 6 本（0.2）、他の AI での試験の 9 本（0.2）。

報告：8a27cbe の確認、2 回の SHA-256 と期待との一致、自己試験、実例 1 の 6 本の表、互換の読み直しの結果。
