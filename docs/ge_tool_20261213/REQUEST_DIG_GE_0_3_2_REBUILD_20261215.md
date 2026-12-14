# 依頼：Dig へ　GeoEnclosure 0.3.2 の作り直しと自己試験（2026-12-15）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_GE_0_3_2_FIXES_20261215.md`。0.3.1 のとき（`RECORD_DIG_GE_0_3_1_REBUILD_PASS_20261215.md`）と同じ手順。**12/25 に出す版**で、角度の試験の材料にもなる。

1. `cotaxxxx/GeoEnclosure` の `astra/ge-package-v0-1-20261213` を `10bfc1eb4b60d84594215f904a4f7efd394906e5` で取り出す（新しい空のフォルダ）。
2. bwrap の隔離（ネットワークなし）で `package/` から `python -B build_backend.py` を 2 回。ZIP と wheel の SHA-256 が 2 回とも、次と一致するか：
   - ZIP `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`
   - wheel `028f41c24e821bb63cb9d12a86346f0ed0a15692dce60451a103cb45ed6f74e1`
3. ZIP と wheel の中の `LICENSE`（MIT）が、リポジトリ最上位の `LICENSE` とバイトが同じか。
4. 自己試験（ZIP から）：Python 3.12 の stdlib と arb、3.14 の stdlib。`FAILURES` の数（60 件のはず）と終了コード。
5. ビルドの試験：`package/` で `python -B -S -m unittest discover -s tests -v`（3 件のはず）。
6. 合わなければ止まって報告。push しない。新しい部品は入れない。
7. 一致したら、ZIP `geoenclosure-0.3.2.zip` を角度の試験の材料として、研究 PC の決まった場所に保管し、場所と SHA-256 を報告に書く。

報告：二つのハッシュの一致、LICENSE の一致、自己試験とビルドの試験の結果、Python と FLINT の版、保管した場所。
