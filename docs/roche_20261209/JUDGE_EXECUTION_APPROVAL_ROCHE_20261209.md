# Judge 実行承認：実例 2（ロッシュ限界）本番

- 日付：2026-12-09
- 承認名：`ROCHE_EXECUTION_APPROVAL`
- Judge の回答：「承認する」（chat の推奨と同じ）
- 根拠：`CHAT_AUDIT_CLAUDECODE_ROCHE_THREE_VERSIONS_2e9dbbb.md`（PASS）、`CHAT_AUDIT_ASTRA_ROCHE_CHECK_BUNDLE_c8ef556.md`（PASS）、裁定書 §6・§8
- **実行承認の commit：この文書を登録した commit の 40 桁の SHA。** 正の束の `--judge-execution` と、検算の束の `ROCHE_RUN_APPROVAL` に同じ値を渡す。

## 流すもの（研究 PC、Dig が操作）

| 順 | 束 | 枝 | commit | 束の SHA-256 |
|---|---|---|---|---|
| 1 | 正の束（三つの版） | `claude-code/roche-limit-20261209` | `2e9dbbb202ad6336c91e81cf7824461b56815e39` | `SHA256SUMS.txt` = `fe51a295116bfacd92a77c69024e7a5825e206195c5cb04382b2f74f0793fd35` |
| 2 | 検算の束 | `astra/roche-limit-check-20261209` | `c8ef556` | `roche-limit-check.tar.gz` = `95d3f530…224d`（枝の `.sha256` と照合） |

二つの枝は同じパス `examples/roche-limit/` を使う。**別々の新しいディレクトリに取り出す。**

### 1. 正の束

手順は束の README「研究 PC で実行する際の手順」のとおり。

1. `bash build.sh`（`rk_env` が 15 であること）。
2. `python3 -B smoke_checks.py`（最後の行が `38/38 checks hold`）。成り立たなければ**停止して報告**。本番は流さない。
3. `python3 -B run_case.py --inputs PLAN_INPUTS.json --bundle-commit 2e9dbbb202ad6336c91e81cf7824461b56815e39 --judge-execution <この承認の commit> <新しい出力先>`
4. `(cd <出力先> && sha256sum -c RESULT_SHA256SUMS.txt)`
5. `python3 -I -B verify_certificate.py --jobs 8 <出力先>`

版を選ぶ引数は付けない。実行器が `naive`、`ge`、`ge0` を一回ずつ流す。入口の確認は流さない。

### 2. 検算の束（正の束が終わってから）

手順は束の `RUN_PC.md` のとおり。

1. `sha256sum --check`、展開、`synthetic.py`、`synthetic_campaign.py`、`entry.py verify entry_results`。
2. `OPENBLAS_NUM_THREADS=1 python3 -B solver.py "$ROCHE_RUN_OUT" --execution-approval "$ROCHE_RUN_APPROVAL"` を一回。
3. COVERED のときだけ `python3 -B reader.py "$ROCHE_RUN_OUT" "$ROCHE_RUN_OUT/reader.json"` を一回。

## 決まり

1. どちらも**一回だけ**。入力・予算・分割・版を変えた再実行はしない。途中で止まったら、原票をそのまま登録して報告する。続行ややり直しは別の裁定。
2. 正の束の結果が何であっても（BUDGET、INCONSISTENT を含む）、検算の束は流す。検算の束の前提の検査（手順 1）が落ちたときだけ流さずに報告する。
3. ほかの重い計算と重ねない（時間を記録するため）。
4. 結果は別々の枝に登録する。正の結果を Astra に、検算の結果を Claude Code に見せない。
   - 正：`dig/roche-limit-primary-result-20261209`
   - 検算：`dig/roche-limit-check-result-20261209`
5. 結果の数値を見て合否・予算・版の定義を変えない。採否は chat の監査の後で Judge が決める。
6. 状態は `DIAGNOSTIC_ONLY`。Judge の採否まで、数値を結論として使わない。

## 見込み（chat の見積もり。基準ではない）

正の束：build と smoke で数分、実行器は三つの版で 15 分前後、読み直しは 20 分前後。検算の束：数十分以内。
