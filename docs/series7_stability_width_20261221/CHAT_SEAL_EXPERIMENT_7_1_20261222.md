# 封：実験数学 7-1 の答えの控え（答え合わせの模型 γ = 0）（2026-12-22）

記録：Claude（監査）。設計 `DESIGN_EXPERIMENT_7_1_20261221.md`（承認：Judge、12-22 16:4x）§3 の封。**両方の束の本番が終わるまで、控えの中身は書かない。ハッシュだけ記録する。**

## 封をしたファイル

ファイルは監査の作業場所にあり、研究リポジトリにはまだ置かない。

| ファイル | 大きさ | SHA-256 |
|---|---:|---|
| `make_answer_key_7_1.py` | 10,980 B | `22e83f70d8674b5f190080689fabbe0fb45d60eda43fcf77efe7ab1ec3f8f3f5` |
| `ANSWER_KEY_7_1_CHECK_GAMMA0.csv` | 106,122 B | `8c0835996b8d2af27ecc159201549df06bd183625ed89be59e219938cf5f8420` |
| `ANSWER_KEY_7_1_WIDTHS_GAMMA0.json` | 5,774 B | `fb13453f566057fde21719e6637b2a3703a6e617e085f127a93ba5f9ae1e863d` |
| `ANSWER_KEY_7_1_LOG.txt` | 2,185 B | `fb6692596add3b797ab53ce6128d2ed586e6af2677b7e0404fa0afaf9a6e94d7` |

## 作り方（中身に触れない範囲）

- 有理数の正確な計算だけで作った（Python の標準ライブラリ。所要 56 秒）。
- 区画の列ごとの判定は、次の手順による。
  1. 判別式と、二つずつの終結式（w の多項式。正確な補間で求め、補間点の外の 1 点で検算）の根を、Sturm 列で区間に閉じ込める。
  2. 根を含む列は未決にする。ただし D の外で起きる二重根は、決まった条件（その列の唯一の事象で、両端と中点で構造が同じ）を満たせば戻す。
  3. 残りの列は中点で構造を決め、両端でも同じことを確かめる。
- 幅と隙間は、列の両端の w で 32 桁まで書いた。

## 照らし方（設計 §3）

- 組 (h, a, b, e) が一致すること。
- 束の幅・隙間の区間が、控えの両端の値を含むこと。
- 照らすのは、両方の束の本番の結果の SHA-256 を CSV ごとに記録してから（6-6 の教訓）。

## 検算の束（Muse v2）の本番の結果：ハッシュのみ（2026-12-22 18:3x 受領、未開封）

Dig 報告：bwrap 隔離・ネットワーク遮断。入力束 18,793 B の SHA-256 一致、内部ハッシュ 9 件一致。tests.py exit 0。試しの再現 4 本 SAME。再試行なし。
本番：答え合わせ 18:08:51–18:09:00（8.91 s、exit 0）、本題 18:09:00–18:09:27（26.78 s、exit 0）、20 並列。

| ファイル | 行数 | SHA-256 |
|---|---:|---|
| cells_check.csv | 4,097 | e586f23eeaa7ec67617dff096fdd0f9b3e544da2c0404ea826ffc0c965125f97 |
| widths_check.csv | 2,049 | c26092047e738e47c9dff756622726397733ec8168bcdbc362bc2d202ab1f877 |
| cells_main.csv | 4,097 | f2183a1056e4ba4e69886b370dff92e53d82706947e46cac4123580d174c21c9 |
| widths_main.csv | 951 | 02cf83355c8481cb02a3f0900ca0b5f8bf0e71ab6c5ac4c22dc6a9c533a40ae8 |
| run_check.log | 1 | 9ac0b2bf96eec4138be03648a425bad1a5a929523893e2b31fba91c2cd4ce7e9 |
| run_main.log | 1 | dd1576da8c69d65bb5fc0ab35e30d1caf3d5c04422ed7c4cdb40c5958b50c47e |
| tests.log | 1 | 37e693ea5083f8090081faca6297535995cfb379066d52cccdecdc66b54d9cc3 |

結果の zip：production_check_7_1.zip、SHA-256 6ad68f33ed34486919d21268af08b119b1b7616e8553baff6f44106ba2f16315（Judge 保管、研究 PC の保存先でもハッシュ一致）。
Dig は CSV の中身を見ておらず、正の束には関与していない。監査も中身を開いていない。開封は正の束（Codex）の本番の後。

## 正の束（Codex v1）の本番の結果：ハッシュ（2026-12-22 18:5x 受領、照合の前に記録）

Dig 報告：18:41:35–18:48:51、終了コード 0、関門 4/4、一回のみ。結果の zip：production_primary_7_1_result.zip、1,189,404 B、SHA-256 1644f80c50886a873787491d442d4de0caffd6e732c4dc8ef0bca2b70147deae（Judge 保管）。
Judge が個別のファイルとして中継したものを、監査が受け取った時点で計算した値（行数は Dig の報告と一致。台帳の値は verify.json の ledger_sha256 と一致）。

| ファイル | 行数 | SHA-256 |
|---|---:|---|
| cells_main.csv | 4,097 | 34bbcf90bb39abcce96db276de6e701656432f7efe27d739746a30e2e45bf45b |
| widths_main.csv | 625 | 9eba406fe6949ef532b66e6d7745091bbbe6473122a6ff673cede1d4f07a264f |
| cells_check.csv | 4,097 | 0f28343f13e4b8339b9a840917fe6f993890d67ab05f2d130878fcc8eb43fb3a |
| widths_check.csv | 1,793 | caf46df5c54275af1e937518f303af38dadb617810731fb85066f09b16e910d5 |
| main/ledger.jsonl | 5,785 | 2d25b53a7511080651dfeb7c4cd92f6fa6e59b7d0d09ffa18859cea2e5deb999 |
| check/ledger.jsonl | 5,761 | 533b081fd89b2f63e2eacf36cac4e58912ae7b46fbb9157730ac6344cd135d6d |
| main/verify.json | 27 | 339f3434da496fac76639e32668e4a2bad898099368ec74aba03174dc11c59f2 |
| check/verify.json | 28 | 9d35f773790d2dde8d47d223f2370394c086d18a41d89276b63a91505097e683 |
| approval.txt | 1 | e20161937d11e4e50e159cc487fd17f58d74819c60e56ee5e1cf9608350fc5dc |
| run_full.log | 2 | 2f04eb233b3db45ccc7d7df258a8912a79e3e2c2df054e4558c79ffc680c216a |

approval.txt の中身は承認の commit d4a5d5dbaedd67638a6812f6d638dc5541ab55fb と一致。
これで正と検算の両方の本番が終わった。以後、結果を開いて照合してよい。
