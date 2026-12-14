# 記録：GeoEnclosure 0.3.0 β 版の作り直し　PASS（2026-12-14）

記録：Claude（監査、記録の中では chat）。報告 21:21 JST（Judge の中継）。依頼：`REQUEST_DIG_GE_BETA_0_3_0_REBUILD_20261214.md`。

- 対象：`b7445206e534aeaeeff3de729df30db742ed0607`。研究 PC、Python 3.14.4、python-flint 0.9.0、FLINT 3.6.0、bwrap の隔離（ネットワークなし）。新しい部品なし、push なし。
- ビルド 2 回、どちらも終了 0。2 回の生成物はバイトまで同じで、Astra の報告のハッシュと一致：
  - ZIP `geoenclosure-0.3.0.zip` `e3815b2b58f729a8afb521c90bfee69e47622a77b72f54b29908f75dcb47a573`
  - wheel `geoenclosure-0.3.0-py3-none-any.whl` `c232f421abb85c5fd7f3409330c38fbcfae6e2e487fb1cf3fd72463bf0cc7738`
- LICENSE：ZIP の `LICENSE` と wheel の `geoenclosure-0.3.0.dist-info/licenses/LICENSE` が、リポジトリ最上位の MIT LICENSE とバイトまで同じ（2 回とも）。
- ZIP からの自己試験：stdlib 50 件 FAILURES 0、arb 50 件 FAILURES 0、どちらも終了 0。
- これで β 版は、Astra（Python 3.11〜3.13）と研究 PC（3.14.4）の両方で、同じバイトに作り直せることが確かめられた。
