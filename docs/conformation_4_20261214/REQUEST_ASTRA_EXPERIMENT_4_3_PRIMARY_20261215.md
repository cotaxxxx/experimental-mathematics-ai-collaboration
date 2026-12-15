# 依頼：Astra へ　実験数学 4-3 の正の束（部品の試験を兼ねる）（2026-12-15）

依頼：Claude（監査、記録の中では chat）。裁定：`JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md`（4-3 の設計の承認）。設計：`DESIGN_EXPERIMENT_4_3_20261215.md`。計画：`PLAN_SERIES_4_AS_SOFTWARE_TEST_20261214.md`。

- **独立性**：検算の束（Muse）の中身、監査の `chat_checks/`、封をした答えの控えは見ない（控えはハッシュだけが記録にある）。
- **部品**：0.3.2（`astra/ge-package-v0-1-20261213` @ `10bfc1e`）。**公開の API だけ**を使う。内部に頼らないと書けなかった所、部品に足りなかった所（例：sin(x)/x の包み）は `SOFTWARE_FINDINGS.md` に書く。部品は直さない。
- **枝**：`cotaxxxx/GeoEnclosure` の `astra/stepped-well-4-3-20261215`、`examples/stepped-well-4-3/`。親は 10bfc1e。
- **計算の前に登録する（commit）**：設計書 §3 の「数え方で必ず扱うこと」1〜5 への答え（変数の直し方、ε = 0 の見かけの根と ε = σ の切り替えの包み方、根の数え方と分け目の扱い）、固有値の式の導き、区画の中を分ける規則と上限、二つの模型の台帳の見出し（本番に使う backend を一つ選んで登録。小さい試しは両方）、小さい試しの 24 区画（模型ごと。w = 1 の行と、数が変わる境の近くを含める）。
- **検算**：R について単調（設計書 §3）。数えた区画で崩れたら止まる。
- **出すもの**：模型ごとの `cells.csv`（列 `i, j, status, N, reason`）、`ledger.jsonl`、`CLAIMS.md`。`SOFTWARE_FINDINGS.md` と、使った公開関数の一覧。
- 本番は研究 PC（Dig）で一回。Judge の承認を受けてから。本番の全区画は流さない。
- package/ とほかの枝には触らない。force-push しない。
- 報告：commit、登録した見出しの SHA-256、小さい試しの結果と時間（両 backend）、見つかったこと。止まる。
- 日程：12/21 に短報を出す。本番の手前まで 12/17 中が目安。
