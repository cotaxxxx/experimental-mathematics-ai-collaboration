# 依頼：Astra へ　実験数学 4-1 の正の束（部品の試験を兼ねる）（2026-12-14）

依頼：Claude（監査、記録の中では chat）。裁定：`JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md`。設計：`DESIGN_EXPERIMENT_4_1_20261214.md`。計画：`PLAN_SERIES_4_AS_SOFTWARE_TEST_20261214.md`。

- **独立性**：検算の束（Muse）の中身、監査の `chat_checks/`、封をした答えの控えは見ない（控えはハッシュだけが記録にある）。
- **部品**：β 版（12/15 に固まる commit）。**公開の API だけ**を使う。下線で始まる内部を import しない。内部に頼らないと書けなかった所は、それ自体を `SOFTWARE_FINDINGS.md` に書く。
- **枝**：`cotaxxxx/GeoEnclosure` の `astra/conformation-4-1-20261215`、`examples/conformation-4-1/`。
- **計算の前に登録する（commit）**：数え方（設計書 §4 の 1・2 の扱い、各停留点を一度だけ数える保証、(0,0)・(0,π)・(π,0)・(π,π) を式で扱うか区間で扱うか、ヘッセ行列の符号の読み方）、二つの模型（κ = 1/2、κ = 0）の台帳の見出し、小さい試しの 24 区画（模型ごと）。
- **小さい試し**：stdlib と arb の両方で流し、判定が食い違わないかを確かめる。
- **出すもの**：模型ごとの `cells.csv`（列 `i, j, status, minima, saddles, maxima, reason`）、`ledger.jsonl`、`CLAIMS.md`。`SOFTWARE_FINDINGS.md` と、使った公開関数の一覧。
- 数えた区画で 谷 − 峠 + 山 ≠ 0 が出たら、未決にせず止まる。
- 本番は研究 PC（Dig）で一回。Judge の承認を受けてから。
- 報告：commit、登録した見出しの SHA-256、小さい試しの結果と時間（両 backend）、見つかったこと。止まる。
- 日程：12/17 に短報を出す予定。β 版が固まりしだい始めて、12/16 中に本番の手前まで。
