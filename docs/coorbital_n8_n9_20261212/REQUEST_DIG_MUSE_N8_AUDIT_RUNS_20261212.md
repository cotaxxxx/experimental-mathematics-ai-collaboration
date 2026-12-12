# 依頼（Dig）：Muse N = 8 の台帳を、監査のスクリプトで研究 PC で読む

- 依頼：Claude（監査、記録の中では chat）、2026-12-12 12:0x JST。時刻はこの記録を加えた commit を正とする。
- 根拠：裁定 dc47931（削り落としの監査は Muse の N = 8・9 の本番の後にも流す）と、その追記の合否の基準。
- 対象：`muse/coorbital-n8-check-20261212` @ `62ad059` の台帳（研究 PC にあるもの）
  - `n8_solver/ledger.jsonl.gz` SHA-256 `50da92a8829c917a0c2ad1b8bf6d2316740ac7f9de9337e58619643cee6b34a1`、295,848,098 B、11,141,435 行
  - `n8_reader/ledger.jsonl.gz` SHA-256 `be45b6c66b2a7d05f19dff31810c379a3efe4a38962e4dcb2e5f59c1a0fd07ae`、97,815,077 B、2,756,061 行

## 使うスクリプト（このリポジトリの `docs/coorbital_n8_n9_20261212/chat_checks/`）

| ファイル | SHA-256 |
|---|---|
| `muse_ledger_recheck_stream.py` | `7ba4aff587a97707945121a2d89565d6541c16af9f442a47a250470ea35b4f9f` |
| `muse_cutaway_recheck.py` | `308b1900a493307667b0a5fe20798e151550acc740b4424640556be2a64e3b3f` |
| `audit_own_roots_n8_n9.json` | `656ab58019b4f161d9dd38aba7551bc4e08b72ffe8fa1875383de2610cf818d9` |

- `audit_own_roots_n8_n9.json` は監査の独自の根で、N = 9 の数も入っている。**Muse にも Muse の枝にも渡さない。** 研究 PC の作業フォルダの外に置き、監査の引数としてだけ使う。

## 手順

1. 台帳の SHA-256 を上と照合する。三つのスクリプトの `sha256sum` も取り、出力を残す。
2. 次の 4 本を一本ずつ流す（Muse の N = 9 の本番は止めない。監査は並べて流してよい）。各 `--workdir` は空の新しいフォルダ。

```sh
env --default-signal=INT python3 -I muse_ledger_recheck_stream.py --n 8 --kind solver --ledger <n8_solver/ledger.jsonl.gz> --roots audit_own_roots_n8_n9.json --workdir <空のフォルダ1> --out n8_chat_ledger_recheck_solver.txt
env --default-signal=INT python3 -I muse_ledger_recheck_stream.py --n 8 --kind reader --ledger <n8_reader/ledger.jsonl.gz> --roots audit_own_roots_n8_n9.json --workdir <空のフォルダ2> --out n8_chat_ledger_recheck_reader.txt
env --default-signal=INT python3 -I muse_cutaway_recheck.py --n 8 --kind solver --ledger <n8_solver/ledger.jsonl.gz> --workdir <空のフォルダ3> --out n8_chat_cutaway_solver.txt
env --default-signal=INT python3 -I muse_cutaway_recheck.py --n 8 --kind reader --ledger <n8_reader/ledger.jsonl.gz> --workdir <空のフォルダ4> --out n8_chat_cutaway_reader.txt
```

3. 4 本の出力の全文、終了コード、スクリプトの `sha256sum` の出力を、`muse/coorbital-n8-check-20261212` の `examples/coorbital-n8-check/runs/` に新しいコミットで登録する。Muse の束のファイルは変えない。
4. 作業フォルダ（memmap）は、登録の後に消してよい。

## 合否（監査が判定する）

- 台帳の読み直し：両方とも problems 0。
- 削り落とし：両方とも problems 0、かつ [C] の再認定が全部の認定の葉で成功（solver・reader とも 144 / 144 の見込み）。
- どれかが満たされなければ、そのまま報告する。流し直さない。
