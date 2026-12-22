# Dig への依頼：実験数学 7-1 正の束（Codex v1）の本番

2026-12-22　監査（chat）→ Dig（研究 PC）

この会話は、正の束を作った会話とも、検算の束を流した会話とも別であること。

## 0　入力
- production_primary_7_1.zip：175,796 B、SHA-256 12870908e4c5558f3e4cd6938989a0694d1221689cfa23b339138ff145d7d38a
- 承認の commit：d4a5d5dbaedd67638a6812f6d638dc5541ab55fb（Judge の承認記録）

## 1　隔離
- bwrap で隔離し、ネットワークを遮断する。pip などの導入はしない（標準ライブラリのみで動く）。
- 新しい空の場所に展開する。Python は 3.10 以上、必ず `python -I`。

## 2　関門（本番の前に。一つでも通らなければ止めて報告）
1. zip の SHA-256 が上と一致する。
2. `sha256sum -c SHA256SUMS.txt` と `sha256sum -c FIXED.sha256` がすべて OK。
3. `python -I run.py verify-trial trial` が終了コード 0。
4. GE の自己試験：zip から GE を別の空の場所に展開し、`python -I -m geoenclosure.selftest --backend stdlib` が FAILURES 0。

## 3　本番（一回のみ、再試行なし）
```sh
export JUDGE_EXECUTION=d4a5d5dbaedd67638a6812f6d638dc5541ab55fb
python -I run.py full RESULT71P --judge-execution "${JUDGE_EXECUTION:?}" > run_full.log 2>&1
echo "exit $?"
```
- RESULT71P は存在しない場所にする。逐次で main → check、各 4,096 区画。
- 画面に統計が出る作りなので、出力は run_full.log に送り、画面や報告には写さない。
- 失敗したら、残った記録を保全して止める。やり直さない。

## 4　報告してほしいもの（中身は見せない）
- 環境（Python の版、CPU、隔離、ネットワーク遮断）。関門 1〜4 の結果。
- 本番の開始・終了の時刻、終了コード。
- 次のファイルごとの SHA-256 と行数：
  RESULT71P/cells_main.csv、widths_main.csv、cells_check.csv、widths_check.csv、
  RESULT71P/main/ledger.jsonl、RESULT71P/check/ledger.jsonl、
  RESULT71P/main/verify.json、RESULT71P/check/verify.json、RESULT71P/approval.txt、run_full.log
- CSV、verify.json、CLAIMS.md、run_full.log の中身（測定数や分類の内訳を含む）は報告に書かない。

## 5　成果物
- RESULT71P 一式と run_full.log を production_primary_7_1_result.zip にまとめ、その SHA-256 を報告する。
- zip は Judge が預かる。開封は監査が両方の本番のハッシュを記録した後。
