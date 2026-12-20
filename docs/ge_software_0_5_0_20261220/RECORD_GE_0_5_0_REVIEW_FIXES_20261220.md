# 記録：部品 0.5.0 の外の査読と直し（2026-12-20）

査読の原文：`REVIEW_OUTSIDE_GE_0_5_0_20261220.txt`（11:21 JST 受領）。依頼は Codex 宛て（`REQUEST_CODEX_REVIEW_GE_0_5_0_20261220.md`）だったが、報告の査読者欄は「ChatGPT（GPT-6.2／OpenAI）」。どちらも OpenAI で、作り手（Claude）とは系統が違う。記録には報告の名乗りのまま書く。

**判定：** 軽微修正後の公開を推奨（MINOR REVISION）。数学的健全性を破る問題は 0 件。`poly.near_zero`・`tail`・`enclose`、`roots1d.shrink`・`clear_end`・`isolate`、0.4.0 の追加（midpoint・powi・horner）、`dyadic`、形式 0.4 の規則の強制と証人・説明の検査は、いずれも指摘なし。査読者の環境で stdlib の自己試験 78 件、FAILURES 0。

| # | 指摘 | 重さ | 直し（GeoEnclosure commit `cdda823`） |
|---|---|---|---|
| F-01 | `ledger.evaluate` が見出しの精度ではなく、その時の精度で評価する（査読者が再現：精度 2 ビットで台帳の観測と違う区間） | 中 | `precision(h.precision_bits, backend=h.backend)` で評価するように直した。回帰試験 `test_evaluate_uses_header_precision` を足した |
| F-02 | arb では証人の端点が外向きに丸められ、`lo`・`hi`・`mid` は丸めた後の端点に基づくことの注意が足りない | 低 | API.md の `Witness` と LEDGER_FORMAT.md §9 の `wit` の行に注意を書いた（規則はその変換後の点の符号を確かめる。端点を揃えたいときは、その精度で正確な二進有理数を使う） |
| F-03 | 「package_version だけが違う」が、台帳全体の SHA-256 や CLAIMS.md のハッシュも同じと読まれうる | 低 | API.md・LEDGER_FORMAT.md・README の該当文を、`ledger.jsonl` の行ごとの話で、台帳の SHA-256 と `CLAIMS.md` の `ledger_sha256` は変わる、と直した |
| F-04 | 規則が一部の label にしかないとき、規則で覆われない主張が見えにくい | 低（任意） | `CheckReport.unruled`（規則で覆われない、調べた主張の葉の数。どの形式でも）を足した。試験で形式 0.4 の例は 0、§8 の 0.3 の例は 2 を確かめる |

- 自己試験は 79 件になった。zip を作り直した：`geoenclosure-0.5.0.zip`、SHA-256 `da05664f2036fe3095b224922d746ca4dbb826f0bd702ad7acaea05c1f8193c3`（374,277 バイト）。
- 研究 PC で、自己試験 4 本と反例探し 4 本を流し直してもらう（`REQUEST_DIG_GE_0_5_0_SELFTEST_20261220.md` の追記 2）。
