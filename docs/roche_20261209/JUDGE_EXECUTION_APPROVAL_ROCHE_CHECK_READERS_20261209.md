# Judge 実行承認：実例 2 検算の束・二つの reader を登録済みの台帳に流す

- 日付：2026-12-09
- 承認名：`ROCHE_CHECK_READER_RUN_APPROVAL`
- Judge の回答：「承認する」（ボタン。chat の推奨と同じ）
- 根拠：`CHAT_AUDIT_ASTRA_ROCHE_READER_AMENDMENT_151f1f0.md`（PASS、`233e93ad66ea86c01c8ba3f07132de1499a78342`）
- **実行承認の commit：この文書を登録した commit の 40 桁の SHA。** 結果の登録に添える。
- **独立性：この文書と検算の結果は Claude Code（正の束の作り手）に見せない。正の結果は Astra に見せない。**

## 流すもの

- 束：`cotaxxxx/GeoEnclosure` 枝 `astra/roche-limit-check-20261209`、commit `151f1f02c23f8879e7fd6db21fc83e2ffd1894fe`、`roche-limit-check.tar.gz` の SHA-256 `7295e5d6841fe4dd0fa2020228f289bd62c4367f8c4573e856de60327a1db911`。
- 入力：登録済みの検算の結果 `dig/roche-limit-check-result-20261209` @ `73d5b756fe31c9410c3104e3f466f809c16948ad` の `examples/roche-limit/results/output/` にある `identity.json`、`result.json`、`ledger.jsonl`（研究 PC に残っている原票でよい。reader がハッシュを照合する）。
- **solver は流し直さない。入口の再測定もしない。**

## 手順（Dig）

束の `RUN_PC.md` のとおり。

```bash
sha256sum --check roche-limit-check.tar.gz.sha256
tar -xzf roche-limit-check.tar.gz
cd roche-limit-check
sha256sum --quiet --check SHA256SUMS.txt
python3 -B synthetic_campaign_reader1.py
python3 -B run_readers.py "$ROCHE_REGISTERED_OUTPUT" "$ROCHE_READER_OUTPUT"
```

- `ROCHE_REGISTERED_OUTPUT` は入力三本のあるディレクトリの絶対パス。`ROCHE_READER_OUTPUT` はその外に作る新しいディレクトリの絶対パス（まだ存在しないこと）。
- 人工の検査が PASS でなければ、`run_readers.py` は流さずに報告する。
- `run_readers.py` は一回だけ。reader0 は UNCONFIRMED（終了値 2）が見込まれ、そのまま reader1 に進む。全体の終了値と、`reader0.json`・`reader1.json`・`comparison.json` を記録する。
- 所要は数秒の見込み。ほかの重い計算と重ねない。

## 決まり

1. 一回だけ。途中で止まったら、ある出力と欠けた出力をそのまま登録して報告する。やり直さない。
2. 結果は枝 `dig/roche-limit-check-result-20261209` に、先の記録を残したまま追加で登録する（上書きしない）。終了値、この承認の commit、束の SHA-256、Python の版を添える。
3. 状態は `DIAGNOSTIC_ONLY`。採否は chat の結果監査の後で Judge が決める。
4. chat の作業機での監査の実行（reader1 は VERIFIED、1,381 回）は、登録する結果ではない。研究 PC の一回が記録になる。
