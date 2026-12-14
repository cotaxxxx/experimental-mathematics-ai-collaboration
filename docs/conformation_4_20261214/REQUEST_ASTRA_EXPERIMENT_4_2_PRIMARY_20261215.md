# 依頼：Astra へ　実験数学 4-2 の正の束（部品の試験を兼ねる）（2026-12-15）

依頼：Claude（監査、記録の中では chat）。裁定：`JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md`（4-2 の設計の承認）。設計：`DESIGN_EXPERIMENT_4_2_20261215.md`。計画：`PLAN_SERIES_4_AS_SOFTWARE_TEST_20261214.md`。

- **独立性**：検算の束（Muse）の中身、監査の `chat_checks/`、封をした答えの控えは見ない（控えはハッシュだけが記録にある）。
- **部品**：0.3.2（`astra/ge-package-v0-1-20261213` @ `10bfc1e`）。**公開の API だけ**を使う。内部に頼らないと書けなかった所は `SOFTWARE_FINDINGS.md` に書く。
- **枝**：`cotaxxxx/GeoEnclosure` の `astra/entanglement-4-2-20261215`、`examples/entanglement-4-2/`。親は 10bfc1e。
- **計算の前に登録する（commit）**：
  - 判定の式（det ρ^{T_B}、相関行列 T、W = U − sI の主小行列式）を、多項式に正確に展開してから包むか、区間のまま計算するか（設計書 §4 の 1）。
  - 区画の中を分ける規則と上限（深さ、回数）。
  - 二つの模型（本題 N = |+0⟩⟨+0|、答え合わせ N = |01⟩⟨01|）× 二つの backend の台帳の見出し。観測式には判定に使った多項式を入れる。
  - 小さい試しの 24 区画（模型ごと）。
- **小さい試し**：stdlib と arb の両方で。
- **本番は両方の backend で**（設計書 §4 の 2）。全区画で両者を比べ、食い違いを `SOFTWARE_FINDINGS.md` に書く。
- **出すもの**：模型ごと・backend ごとの `cells.csv`（列 `i, j, status, class, reason`、class は `SEP`・`ENT`・`BELL`）、`ledger.jsonl`、`CLAIMS.md`。`SOFTWARE_FINDINGS.md` と、使った公開関数の一覧。
- SEP と判定した区画で W の主小行列式が負になる箱が出たら、未決にせず止まる（設計書 §3 の検算）。
- 本番は研究 PC（Dig）で一回。Judge の承認を受けてから。
- 報告：commit、登録した見出しの SHA-256、小さい試しの結果と時間（両 backend）、見つかったこと。止まる。
- 日程：12/19 に短報を出す。本番の手前まで 12/16 中が目安。
