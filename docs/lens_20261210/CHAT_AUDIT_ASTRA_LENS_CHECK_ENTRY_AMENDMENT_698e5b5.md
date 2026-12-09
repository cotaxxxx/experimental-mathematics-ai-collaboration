# chat 監査：実例 3　Astra の検算の束　入口判定の修正

- 日付：2026-12-10。監査者：chat（Claude）。承認名 `LENS_CHECK_ENTRY_AMENDMENT_APPROVAL`、裁定 8fd45a68acf4ac1e7bad3ad7c6520d7c7f8941c8。
- 対象：GeoEnclosure `astra/lens-image-count-check-20261210` @ 698e5b5a8fda49f325aaa75b44a6f9fe4c8b193b（親 5380554、既存 commit の書き換えなし）。
- 改訂束：`lens-image-count-check-entry-amended.tar.gz`、SHA-256 a202aee664927572728919059a4559d623a3e9dc804c7f306b027b92ab664862。

## 判定

**通す。** 裁定の 7 項目をすべて満たしている。検算の束（改訂版）は、研究 PC での実行を待つ状態になった。実行は、正の束の固定と監査、Judge の実行承認の後に各系一回。

## 確かめたこと

| 項目 | 結果 |
|---|---|
| 変更の範囲 | 追加 10 ファイル、変更は REPORT.md（追記のみ）と SHA256SUMS.txt。削除なし。`examples/lens-image-count/` の外に変更なし |
| 旧版の保全 | `entry.py`、`solver.py`、`reader.py`、計算のコード、原票 7 点、STOP の `summary.json`、`identity.json` は `FROZEN.sha256` と旧 SHA256SUMS の値のまま |
| 判定式の差 | `entry.py` と `entry_amended.py` の `verdict` を構文木で比べ、差は 1 行だけ：`0 < t <= 上限` → `t <= 上限` |
| 起動用 solver | `solver.py` と `solver_amended.py` の差は 1 行だけ（入口判定の読み込み先）。`reader.py` は旧版をそのまま使う |
| 修正版に測定の入口がない | `entry_amended.py` は保存済みの原票を読むだけで、測定の経路を持たない |
| 一覧のハッシュ | `SHA256SUMS.txt`、`FROZEN.sha256`、`AMENDMENT.sha256` の全行が一致 |
| 改訂束 | SHA-256 が外側の記録と一致。展開した中身は枝のファイルと一致 |
| 旧い束 | 枝と改訂束の中の `lens-image-count-check.tar.gz` は a72e6f39…a37f のまま |
| 読み直しの再現 | chat の環境で `entry_amended.py` を流し、旧版 STOP（4/7）、修正版 PASS（7/7）、費用の見積もり 166.6168463360002 CPU 秒を再現。`assessment.json` と一致 |
| 人工試験の再現 | `synthetic_entry_amendment.py` を流し、`campaign.json` と `gate_tests.json` が保存済みの記録とバイト一致。`campaign.json` は旧 `synthetic_results.json` ともバイト一致 |
| 判定の人工例 | 8 例。0.0 秒の記録を受理し、時間の上限超過、経過時間の超過、像の数の誤り、境目の誤り、包囲の幅の超過、全体の費用の超過を不合格にする |
| 「何を見て直したか」 | REPORT に、入口の STOP、原票の 0.0、監査 35cef52、裁定 8fd45a6 を明記 |

## 留意

- 研究 PC で使う手順は `RUN_PC_AMENDED.md`。旧 `RUN_PC.md` は旧束の記録として残っている。Dig は改訂束（a202aee6…4862）を使う。
- 前の監査の条件は残る：DERIVATION.md の Muse 査読、短報に「検算は紙の証明と厳密な点検査で、区間による被覆ではない」と書くこと。
- chat が走らせたのは、人工試験と保存済み原票の読み直しだけである。
