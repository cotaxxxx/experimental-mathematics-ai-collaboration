# 依頼：Dig へ　Muse の台帳の検算器 fix3 を流す（2026-12-13）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_MUSE_GE_LEDGER_CHECKER_FIX3_20261213.md`。push はしない。新しい部品は入れない。

- 検算器：experimental-mathematics-ai-collaboration の `docs/ge_tool_20261213/muse_zips/geoenclosure-ledger-checker-fix3-20261213.zip`（SHA-256 `f96b11202b8b883171060752d5856c597ec3cb3aebe36c673d9b5d5328ef3b3e`）。他の作り手のコードなので、空のフォルダで `python3 -I` で流す（前回の bwrap の隔離を使ってよい）。
- 自己試験：`python3 -I tests.py` を、python-flint のない Python 3.14.4 と、venv312（python-flint 0.9.0、FLINT 3.6.0）の両方で。

## 流す台帳（すべて `python3 -I checker.py ledger.jsonl CLAIMS.md --all-leaves`）

1. **0.2.0 の実例 1、6 本**（前回の依頼 `REQUEST_DIG_GE_PACKAGE_0_2_0_20261213.md` で作ったもの。Arb 3 本は venv312、stdlib 3 本はどちらでも）。台帳の SHA-256 は `RECORD_DIG_GE_PACKAGE_0_2_0_PASS_20261213.md` の値。
2. **2-2 で公開した 4 本**（形式 0.1。GeoEnclosure 枝 `dig/ge-package-v0-1-acceptance-20261213` @ a1b969a の `package/evidence/acceptance_full/` の r1-full、r2-full、arb-full、stdlib-full）。Arb は venv312。
3. **他の AI での試験の 9 本**（形式 0.2、stdlib。前回の再現の作業フォルダ `/home/daybreak/GE_TRIAL_REPRODUCE_20261213_b2Hz4y/` のもの）。

## 報告

自己試験の件数と結果（2 つの Python）、台帳ごとの終了コード、再評価した葉の数と一致の数。終了コード 1 があれば、そこで止めて理由の行を書く。
