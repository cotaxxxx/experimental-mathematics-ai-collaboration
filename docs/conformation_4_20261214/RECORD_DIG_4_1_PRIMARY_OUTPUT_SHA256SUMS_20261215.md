# 記録：4-1 正の束の本番の出力　ファイルの SHA-256（Dig の SHA256SUMS、2026-12-15 05:18 JST、Judge の中継）

依頼：`REQUEST_DIG_EXPERIMENT_4_1_PRIMARY_OUTPUT_ZIP_20261215.md`。zip そのものは、届いた時にこの一覧で照らす。

```
cecbd1ce62f5e0c9bec4477a4f10d399e5a93c8cc96a83f263e8789cdfa5b495  ./coupled/CLAIMS.md
0e674216daa8653755d54d9f2cf2b280ce374f15a8fb272c946b6c91e078033e  ./coupled/cells.csv
f3a5459e425054934e22d4f9a36556ccf3b56548774345239e7d13dee8f30a7f  ./coupled/ledger.jsonl
d4462c3debaa4bbacdcbc7eb666ab699e4ebb243b9bf48c8552419819646ec92  ./coupled/run.json
d01ca446bdd48aeed24c8f27686596cda2e26253c82eb0152a2b41d3f996f99c  ./independent/CLAIMS.md
def239a7e089157a86345908ec2f011fa2f14b58c25be056aff2444f58b3da03  ./independent/cells.csv
a7c8cdcfe0e53fd692b6e8d17172490df8e418cd41ea402c7d7611ab72bd59f8  ./independent/ledger.jsonl
c503eab6f4b6adacbb79a6e8d3eb854292cae1e12345b0f0dae1f55a28d82d28  ./independent/run.json
```

- 8 ファイルとも、本番の記録（`RECORD_DIG_EXPERIMENT_4_1_PRIMARY_FULL_20261214.md`）のハッシュと一致。二つの `cells.csv` は、突き合わせに使った `results/primary_bundle_*_cells.csv` と一致。

## zip の受領（05:19 JST、Judge がこのチャットに添付）

- `conformation-4-1-primary-full-output-20261214.zip`、928,434 B、SHA-256 `3336b2eb00794ef3c02016637e41852f45952913b018b9399065ac0e13f38c09`。9 ファイル（出力 8 ＋ `SHA256SUMS.txt`）を `primary_full/` の下に収録。
- chat が新しい空のフォルダで展開し、`sha256sum -c` 8/8 OK、一覧は上の記録と一致。この中身を公開の一式の `results/primary_full/` に入れる。
