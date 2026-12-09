# Judge 実行承認（二回目）：実例 2 正の束を起動し直す

- 日付：2026-12-09
- 承認名：`ROCHE_PRIMARY_RELAUNCH_APPROVAL`
- Judge の回答：「束を変えず起動し直す」（chat の推奨と同じ）
- 根拠：`CHAT_AUDIT_ROCHE_PRIMARY_RUN_6ff2059.md`
- **実行承認の commit：この文書を登録した commit の 40 桁の SHA。** `--judge-execution` に渡す。

## なぜ起動し直してよいか

一回目（承認 `2e60038`）は smoke の中断の試験で止まり、本番（`run_case.py`）は一度も起動していない。正の束の本番の結果は誰も見ていない。変えるのは起動の環境（信号の扱い）だけで、束・入力・予算・分割・版・合否の基準は変えない。「失敗の後に設定を変えた再実行はしない」という決まりが守るのは、結果を見てからの変更であり、これには当たらないと Judge が判断した。

## 流すもの

正の束だけ。束は一回目と同じ：枝 `claude-code/roche-limit-20261209`、commit `2e9dbbb202ad6336c91e81cf7824461b56815e39`、`SHA256SUMS.txt` の SHA-256 `fe51a295116bfacd92a77c69024e7a5825e206195c5cb04382b2f74f0793fd35`。検算の束は流さない。

## 手順（Dig）

0. **始める前に**
   - 一回目の smoke が残した子プロセス（`run_case.py … SMOKE_A_interrupt.json`）が残っていないことを確かめる。残っていたら報告して止める（勝手に殺さない）。
   - 一回目の制御がどう起動されたか（`nohup`、`&`、`setsid`、サービスなど）を記録に書く。
1. 新しいディレクトリに取り出し、`bash build.sh`（`rk_env` = 15）。
2. smoke、本番、読み直しの**三つとも**、中断の信号を既定に戻して起動する：

```sh
env --default-signal=INT python3 -B smoke_checks.py
env --default-signal=INT python3 -B run_case.py --inputs PLAN_INPUTS.json \
    --bundle-commit 2e9dbbb202ad6336c91e81cf7824461b56815e39 \
    --judge-execution <この承認の commit> <新しい出力先>
(cd <出力先> && sha256sum -c RESULT_SHA256SUMS.txt)
env --default-signal=INT python3 -I -B verify_certificate.py --jobs 8 <出力先>
```

   `env` が `--default-signal` を知らない場合（coreutils 8.31 より前）は、起動せずに報告する。
3. smoke の最後の行が `38/38 checks hold` でなければ**止めて報告**。本番は流さない。三回目の起動はしない（その場合は束の修正に回す）。

## 決まり

1. 本番は一回だけ。途中で止まったら原票をそのまま登録して報告する。
2. ほかの重い計算と重ねない。
3. 結果は枝 `dig/roche-limit-primary-result-20261209` に、一回目の記録を残したまま追加で登録する（上書きしない）。
4. 正の結果を Astra に見せない。検算の結果を Claude Code に見せない。
5. 状態は `DIAGNOSTIC_ONLY`。採否は chat の監査の後で Judge が決める。
