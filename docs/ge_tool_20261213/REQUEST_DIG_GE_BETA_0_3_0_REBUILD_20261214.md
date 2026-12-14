# 依頼：Dig へ　GeoEnclosure 0.3.0 β 版の作り直しと自己試験（2026-12-14）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_GE_BETA_0_3_0_20261214.md`。0.2.0・0.3.0 のときと同じ手順。

1. `cotaxxxx/GeoEnclosure` の `astra/ge-package-v0-1-20261213` を `b7445206e534aeaeeff3de729df30db742ed0607` で取り出す（新しい空のフォルダ）。
2. bwrap の隔離（ネットワークなし）で `package/` から `python -B build_backend.py` を 2 回。ZIP と wheel の SHA-256 が 2 回とも、次と一致するか：
   - ZIP `e3815b2b58f729a8afb521c90bfee69e47622a77b72f54b29908f75dcb47a573`
   - wheel `c232f421abb85c5fd7f3409330c38fbcfae6e2e487fb1cf3fd72463bf0cc7738`
3. ZIP と wheel の中に `LICENSE`（MIT）があり、リポジトリ最上位の `LICENSE` とバイトが同じか。
4. 自己試験（ZIP から、stdlib と arb）。`FAILURES` の数と終了コード。
5. 合わなければ止まって報告。push しない。新しい部品は入れない（python-flint 0.9.0 は既存のものを使う）。

報告：二つのハッシュの一致、LICENSE の一致、自己試験の結果、Python と FLINT の版。
