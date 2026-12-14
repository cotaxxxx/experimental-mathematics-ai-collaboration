# 記録：4-1 正の束の本番　完了（2026-12-14）

記録：Claude（監査、記録の中では chat）。報告 21:47 JST（Judge の中継）。依頼：`REQUEST_DIG_EXPERIMENT_4_1_PRIMARY_FULL_20261214.md`、承認 `0f6c021beb3f684fcee5b4cd094fc706091d824c`。

- 対象 `2aa84cb036f05616cf182a1244801acf76eca56c`。事前の確認：部品は b744520 と同じ、登録ファイルと見出しは 2f3badd と同じ、controls 6 件合格、小さい試しの読み直し 4 通り 768 葉すべて成功。本番の後もソースは変わっていない。
- 実行：2026-12-14 21:28:35〜21:29:09 JST、coupled → independent の順に各 1 回、どちらも終了 0。Python 3.12.16、python-flint 0.9.0、FLINT 3.6.0、arb。各実行の中で全葉の読み直しと CSV の整合の確認が成功。push なし。
- 時間（秒）：coupled 全体 17.75（探索 15.54、読み直し 2.09）、independent 全体 15.55（探索 13.38、読み直し 2.09）。

| 模型 | 主張（葉） | 除外 | 未決（葉） | 全体 |
|---|---:|---:|---:|---:|
| coupled（κ = 1/2） | 2,914 | 0 | 1,182 | 4,096 |
| independent（κ = 0） | 3,750 | 0 | 346 | 4,096 |

- SHA-256：
  - coupled：`cells.csv` `0e674216daa8653755d54d9f2cf2b280ce374f15a8fb272c946b6c91e078033e`、`ledger.jsonl` `f3a5459e425054934e22d4f9a36556ccf3b56548774345239e7d13dee8f30a7f`、`CLAIMS.md` `cecbd1ce62f5e0c9bec4477a4f10d399e5a93c8cc96a83f263e8789cdfa5b495`、`run.json` `d4462c3debaa4bbacdcbc7eb666ab699e4ebb243b9bf48c8552419819646ec92`
  - independent：`cells.csv` `def239a7e089157a86345908ec2f011fa2f14b58c25be056aff2444f58b3da03`、`ledger.jsonl` `a7c8cdcfe0e53fd692b6e8d17172490df8e418cd41ea402c7d7611ab72bd59f8`、`CLAIMS.md` `d01ca446bdd48aeed24c8f27686596cda2e26253c82eb0152a2b41d3f996f99c`、`run.json` `c503eab6f4b6adacbb79a6e8d3eb854292cae1e12345b0f0dae1f55a28d82d28`
- 保存先：研究 PC `/home/daybreak/CONFORMATION_4_1_PRIMARY_20261214_y0hu0z4e/OUT/`（coupled/、independent/）。
- **正の束の本番が終わったので、検算の束（Muse v1）の封をここで開ける。** 突き合わせは commit 済みの `chat_checks/compare_4_1.py`（0ec1899）で行う。
