# 依頼：Astra へ　実験数学 6-1 の正の束（2026-12-18）

依頼：Claude（監査、記録の中では chat）。裁定：`PLAN_SERIES_6_QUANTUM_GRAVITY_20261218.md` と `../conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md` の末尾（6-1 の設計の承認）。設計：`DESIGN_EXPERIMENT_6_1_20261218.md`。

- **独立性**：検算の束（Muse）の中身、監査の `chat_checks/` の出力、封をした答えの控え（ハッシュだけが記録にある）は見ない。実例 5（ブラックホールの影）の記録は方法の参考にしてよいが、6-1 の答えに関わるものはない。
- **部品**：GeoEnclosure software 1.0（部品 0.3.2、`cotaxxxx/GeoEnclosure` main の `package/`、タグ `software-1.0`）。**公開の API だけ**を使う。内部に頼らないと書けなかった所、部品に足りなかった所は `SOFTWARE_FINDINGS.md` に書く。部品は直さない。
- **枝**：`cotaxxxx/GeoEnclosure` の `astra/bonanno-reuter-6-1-20261218`、`examples/bonanno-reuter-6-1/`。親は main の先頭（37c4ad3）。
- **計算の前に登録する（commit）**：設計書 §3 の 6 つの多項式を自分で導き直した結果（食い違えば止まる）、「数え方で必ず扱うこと」1〜5 への答え（何を測るか、D の端 x₊ と x → 0 の扱い、無限遠の上限 X、退化の扱いと区画を細かく分けるかどうか、w = 0 に触れる区画の扱い）、型の判定の式、二つの模型の台帳の見出し（本番に使う backend を一つ選んで登録。小さい試しは両方）、小さい試しの 24 区画（模型ごと。γ = 9/2 の線、w = 0、平面の右上に触れる区画を含める）。
- **検算**：数えたすべての区画で、h = 2 なら p_u − p_s = 1、h = 0 なら p_u − p_s = 0（設計書 §3）。崩れたら止まる。
- **出すもの**：模型ごとの `cells.csv`（列 `i, j, status, h, p_u, p_s, a, m_plus, m_minus, reason`）、`ledger.jsonl`、`CLAIMS.md`。`SOFTWARE_FINDINGS.md` と、使った公開関数の一覧。
- 本番は研究 PC（Dig）で一回。Judge の承認を受けてから。本番の全区画は流さない。
- package/ と main とほかの枝には触らない。force-push しない。
- 報告：commit、登録した見出しの SHA-256、小さい試しの結果と時間（両 backend）、見つかったこと。止まる。
