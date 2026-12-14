# 依頼：Dig へ　GeoEnclosure 0.3.1 の作り直しと自己試験（2026-12-15）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_GE_0_3_1_FIXES_20261215.md`。0.3.0 β のときと同じ手順。

1. `cotaxxxx/GeoEnclosure` の `astra/ge-package-v0-1-20261213` を `6bc8748f040c2d4838974eeb52e4f28ad2f33aef` で取り出す（新しい空のフォルダ）。
2. bwrap の隔離（ネットワークなし）で `package/` から `python -B build_backend.py` を 2 回。ZIP と wheel の SHA-256 が 2 回とも、次と一致するか：
   - ZIP `9ffe8f969adf13351235010778b40041d704241cada59830e94b0ae422657816`（259,050 B）
   - wheel `342e85758849c6f5e2f6f42ec22a007ef7c151b04659d3b58ac3074cc6104965`（102,568 B）
3. ZIP と wheel の中に `LICENSE`（MIT）があり、リポジトリ最上位の `LICENSE` とバイトが同じか。
4. 自己試験（ZIP から、stdlib と arb）。`FAILURES` の数（56 件のはず）と終了コード。研究 PC に Python 3.10 や 3.14 があれば、それでも stdlib を流す（無ければ書くだけ）。
5. ビルドの試験：`package/` で `python -B -S -m unittest discover -s tests -v`。
6. 合わなければ止まって報告。push しない。新しい部品は入れない（python-flint 0.9.0 は既存のものを使う）。

報告：二つのハッシュの一致、LICENSE の一致、自己試験とビルドの試験の結果、Python と FLINT の版。
