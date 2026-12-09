# Judge 裁定：実例 3　Astra の検算の束の入口 STOP の扱い

- 日付：2026-12-10。裁定者：Judge（古田勝士）。記録：chat（Claude）。
- 対象：GeoEnclosure `astra/lens-image-count-check-20261210` @ 53805549679cb5b8bb073cc45e458b870c100e4e（束 SHA-256 a72e6f39…a37f）。
- 監査：`CHAT_AUDIT_ASTRA_LENS_CHECK_BUNDLE_5380554.md`（35cef526c2e6749038db24f9e212669fb82cf1d3）。

## 裁定

Judge の選択：**「判定だけ直す」**。

1. 入口の原票 7 点（`entry_results/point_0.json`〜`point_6.json`）は測り直さない。
2. 入口の判定を、計画書の文言（時間は上限だけ）に戻した修正版を作る。計画書にない下限 `0 < CPU 秒` を外す。それ以外の判定条件、上限、入力、計算のコードは変えない。
3. 旧版の `entry.py`、STOP の `summary.json`、REPORT の STOP の記述は束に残す。修正版の結果は旧版の結果と並べて書く。
4. 修正の commit は chat が監査する。監査が済むまで本計算には進まない。
5. 研究 PC での実行は、これまでどおり、正の束の固定と監査、Judge の実行承認の後に各系一回。

## 理由（監査の要約）

- 7 点とも solver と reader の像の数、境目の内外が期待と一致した。
- 不合格の 3 点は CPU 秒が 0.0 と記録された点だけで、作業機の時計の刻み（約 4 ミリ秒）より短かったことによる。
- 下限は事前登録の計画書にも固定入力にもない。

## Astra への依頼

承認名 `LENS_CHECK_ENTRY_AMENDMENT_APPROVAL`。同じ枝に commit を積む（既存の commit は書き換えない）。

- 修正版の入口判定を足す。旧版はそのまま残し、どちらの版がどの結果を出したかを台帳と REPORT で区別できるようにする。
- 修正版は保存済みの原票だけを読む。新しい測定をしない。
- `FROZEN.sha256` と `identity.json` の結びつき（固定時の一覧のハッシュ）を、旧版について保ったままにする。修正版の同一性の持ち方は Astra が決めて書く。
- 「何を見て直したか」を書く：入口の STOP、原票の 0.0、chat の監査 35cef52、この裁定。
- 人工試験は修正後のコードでも流し、記録を残す。
- 束を作り直し、新しい SHA-256 を返す。旧い束（a72e6f39…a37f）は消さない。
- 独立性は変わらない。`claude-code/lens-image-count-*` と chat の `chat_checks/` は見ない。
