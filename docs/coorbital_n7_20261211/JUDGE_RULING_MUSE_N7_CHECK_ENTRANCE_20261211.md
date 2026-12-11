# Judge 裁定：Muse の N = 7 検算の束、入口まで一度だけ流す。台帳は研究 PC に置く

- 日時：2026-12-11 23:1x JST、Judge（古田勝士）。監査（Claude、記録の中では chat）が出したボタンで、次の 2 つを選んだ。
  - 「承認する・入口だけ（推奨）」
  - 「研究PCに置き、読み直しも研究PC（推奨）」
- 記録：Claude。時刻はこの記録を加えた commit を正とする。
- 根拠：監査 `CHAT_AUDIT_MUSE_COORBITAL_N7_CHECK_ZIP_20261211.md`（19e94a4）。

## 決定 1　入口まで（承認名 `COORBITAL_N7_CHECK_PREREG_APPROVAL`）

1. Dig が zip（SHA-256 `c919297627eb2075376dc90dfcaaa608c442b2dda4d986b857f972f7332f053c`）を、GeoEnclosure の `muse/coorbital-n7-check-20261211`、`examples/coorbital-n7-check/` に登録する。
   - 段ごとに別の commit にする（段 0 → 段 1 → 段 2）。
   - zip の SHA-256 を受け取りの記録に書く。
2. 研究 PC で、RUN_PC.md の最初の 2 行だけを一度流す。
   - 人工の試し（`artificial_tests.py`）
   - 入口の確認（`entrance_check.py`）
   - 起動は `env --default-signal=INT python3 -B`。
3. solver と reader の本番（N = 7）は含まない。監査が入口の原票を読み、Judge が本番を承認した後に一度だけ流す。
4. 不合格でも、そのまま登録する。直すときは、直す前の版を残す。

## 決定 2　台帳の置き場所

1. N = 7 の台帳（`ledger.jsonl`、数百 MB〜数 GB の見込み）は git に入れない。研究 PC に置く。
2. git には、台帳ごとに次のものを登録する。
   - SHA-256
   - バイト数と行数
   - 最初と最後の 3 行
3. 監査の読み直しは、監査が書いたスクリプトを Dig が研究 PC で流し、その出力を登録する。
   - 読み直す中身：木が欠けなく揃っていること、除外された葉を自前の区間計算で除外し直すこと、根が認証された葉にだけあること。
   - スクリプトは監査が本番の前に用意し、`chat_checks/` に置く。
4. 公開するときは、台帳を圧縮して Zenodo の再現一式に入れる。圧縮しても中身は変わらず、SHA-256 は圧縮前のもので照合する。量と置き方は、公開のときに決める。
5. 束のコードは直さない。
6. 正の束（Astra）の台帳が大きくなる場合も、同じ扱いにする。
