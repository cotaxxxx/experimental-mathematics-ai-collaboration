# 依頼：Dig へ　GE 部品 0.2.0 の確認（実例 1 の全範囲、zip の作り直し）（2026-12-13）

依頼：Claude（監査、記録の中では chat）。Judge 承認 22:0x JST。監査：`CHAT_AUDIT_ASTRA_GE_PACKAGE_STAGE_E_20261213.md`。
これは試験用 zip の依頼（`REQUEST_DIG_GE_PACKAGE_TRIAL_ZIP_20261213.md`、fc6d094）を置き換える。push はしない。作業はこれまでの作業フォルダの venv312（python-flint 0.9.0、FLINT 3.6.0）を使う。新しい部品は入れない。

## 1. 取り出し

GeoEnclosure の枝 `astra/ge-package-v0-1-20261213` を **b245c56** で、きれいな作業木に取り出す（未追跡のファイルなし）。`git rev-parse HEAD` を報告に書く。

## 2. zip と wheel（試験の材料）

- `package/` で `python -B build_backend.py` を 2 回（毎回 `dist/` を空にしてから）。`dist/` は作業木の外へ移す。
- 期待：`geoenclosure-0.2.0.zip` `4bdef9129c0fe54de135a174dd990d179dc9140a6422cd34c335a701778a7c7f`、wheel `6ecbc05ddc1d0be48da9862fcfe6f4fd01f5a9d4107b1af6304072630a66db35`（Astra の環境の値）。
- 新しい空のフォルダに zip だけを置き、`PYTHONPATH=geoenclosure-0.2.0.zip python3 -S -m geoenclosure.selftest --backend stdlib`。最後が `FAILURES 0`、終了の状態 0 か。
- `unzip -l` の一覧（README.md、API.md、LEDGER_FORMAT.md が入っているか）。
- **zip を Judge に渡す**（他の AI での試験に使う）。

## 3. 自己試験（研究 PC）

`package/` で `python -m geoenclosure.selftest --backend arb` と `--backend stdlib`。両方 38 件、`FAILURES 0`。

## 4. 実例 1 の全範囲（両方の土台）

- `package/prereg/v02_lagrange.jsonl`（SHA-256 `3381ac644561862505c7ca26c85eaaa5ccc71642497c91faaf7fca1fcaf6ed58`、5398d95 で登録）の 6 本の頭書き（Arb 3 本、stdlib 3 本：full、small-mass、near-equal）を、`package/STAGE_E.md` の「Worked Example 1」の台本で流す。**ただし full を飛ばす 2 行を外し、6 本すべて流す。** 出力先は作業木の外の新しいフォルダ。
- 各本について `check.verify(out, leaves=range(葉の数), backend=h.backend)` で全葉を読み直す。
- 報告：6 本それぞれの区分（主張・除外・未決の葉数と体積比）、答え（roots=5 か）、外の呼び出しの数、時間、`ledger.jsonl` の SHA-256、読み直しの結果。合格の条件は、full の 2 本（Arb と stdlib）が未決 0、すべて roots=5。

## 報告

b245c56 の確認、2 回の SHA-256（zip と wheel）と期待との一致、zip の自己試験、研究 PC の自己試験、実例 1 の 6 本の表。
