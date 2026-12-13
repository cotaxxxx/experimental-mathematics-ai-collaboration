# 記録：3-1 正の束の本番の出力　ファイルの SHA-256（Dig の SHA256SUMS、2026-12-14 06:52 JST、Judge の中継）

依頼：`REQUEST_DIG_EXPERIMENT_3_1_PRIMARY_OUTPUT_ZIP_20261214.md`。zip そのものは、届いた時にこの一覧で照らす。

```
3b32b7e42a8eb63a85b9e00ec2a6966570b12d437e1f67d776ecb498ab4d0f8c  ./run.json
7b4ddabdf7b7ad9fd262fca6e030cc9d4a9ff3e797250150ee89fb8c308922de  ./series/CLAIMS.md
f8ff16ac16964d391a9f65f068ecf88bcd1ca9bfeb6ee19658e394512c404500  ./series/cells.csv
3a46c43a6fef00585983eaef2fda6252d92545d2839cc0d213a347544d360687  ./series/ledger.jsonl
4f6e9e8dc8b05bde1ac479204b59a7d1e75bfb902b486412d3bcb095a071c76b  ./series/strips.jsonl
7acdec5b325fea14055d2d1430b6b63ab05c060b0fd1a5579fba3ff5baa22b87  ./single/CLAIMS.md
6aa665f8ae88af998cfaab0181c11acc5185461bef9a1d8324c2862fe948fc5f  ./single/cells.csv
ca24783dcd4d1f2082a5f176aedd63b208a5035eba573a70899e11812c64451d  ./single/ledger.jsonl
4378fd02be38cb929a4c7bd0d44962969249f7bb0e83b7624ba3fda56b73dee4  ./single/strips.jsonl
```

- `series/cells.csv` と `single/cells.csv` は、突き合わせに使った CSV（`results/primary_bundle_*`）と一致。

## Dig の報告（06:53 JST、Judge の中継）：PASS

- zip：`cstr-3-1-primary-full-output-20261214.zip`、1,061,015 B、SHA-256 `2d141b7a87aa4f0c2595a6eefd2984659324fb3819d220a2dbf612b1230e97da`。10 ファイル（出力 9 ＋ `SHA256SUMS.txt`）を `primary_full/` の下に収録。対象 3b3fece、承認 5c58104。
- 元の出力 9/9 一致、cells.csv 2 本は記録の値と一致、展開後の `sha256sum -c` 9/9、元ファイルとバイト一致。
- 展開先で `run.py verify` を 1 回：PASS、終了 0、3.54 秒。verify は本番のファイル集合との完全一致を求めるので、`SHA256SUMS.txt` だけを一時的に退避し、終了後に戻した（元の OUT と zip は変えていない）。
- 再計算なし、新しい部品なし、push なし。完了 06:51:07 JST。zip は研究 PC の Judge のダウンロードフォルダ。
