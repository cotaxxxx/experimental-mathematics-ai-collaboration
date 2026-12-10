# Judge 裁定：実例 4（ロッシュ・ローブ）研究 PC での実行の承認

- 日付：2026-12-10。裁定者：Judge（古田勝士）。記録：chat（Claude）。ボタン「両方承認、査読は並行」。
- 承認名：`ROCHE_LOBE_EXECUTION_APPROVAL`。**この記録の commit ID（40 桁）が実行承認の commit である。**
- 監査：正の束 `CHAT_AUDIT_CLAUDE_CODE_ROCHE_LOBE_PRIMARY_BUNDLE_ee41074.md`（a756831）、検算の束 `CHAT_AUDIT_ASTRA_ROCHE_LOBE_CHECK_BUNDLE_0bfc30d.md`（de1ff50）。

## 裁定

1. 正の束は、場合 W（μ ∈ [0, 1/2]、帯なし）と場合 M（μ ∈ [2⁻¹⁴, 1/2 − 2⁻⁸]）を、四つの版（`naive`、`ge`、`naive-r1`、`ge-r1`）で、同じ条件（版ごと・場合ごとに判定 2²⁶ 回まで）で流す。
2. 検算の束は、`RUN_PC.md` のとおり solver と reader を各一回流す。
3. Muse の査読（二つの導出）は並行して行い、結果は実行の判定に使わず短報に反映する。

## 承認する束

| 束 | 作り手 | GeoEnclosure の枝と commit | 同一性 |
|---|---|---|---|
| 正の束 | Claude Code | `claude-code/roche-lobe-20261210` @ ee4107468d55751fc55249acba81b462877dab9c | `SHA256SUMS.txt` の SHA-256 890fac7d12da18116957ac96b64c17670ea63bea6e766cdae08297b5f7b7659c |
| 検算の束 | Astra | `astra/roche-lobe-check-20261210` @ 0bfc30d8f3598da72854ea054c171275026b903a | `roche-lobe-check.tar.gz` の SHA-256 14832bc4cafe4b4c4672b66df02eb9cd8dc8fb3851a55029b1260656402445d4 |

## 決まり

- 各束、各場合を一回だけ流す。流し直さない。予算・範囲・版は変えない。時間では打ち切らない。
- 起動は `env --default-signal=INT`。止めるときは SIGINT を一度だけ。
- 出力先は新しい空のディレクトリ。BUDGET・UNRESOLVED の版、未決の葉、止まった実行も消さずに持ち帰る。
- 二つの束は別々のディレクトリで動かす。照合は chat が行う。作り手に相手の結果を見せない（両方の採否まで）。
- 新しいパッケージは入れない。
- 証拠の格は DIAGNOSTIC_ONLY。

## Dig への手順

### 正の束（Claude Code）

```sh
git clone https://github.com/cotaxxxx/GeoEnclosure.git lobe_primary && cd lobe_primary
git checkout ee4107468d55751fc55249acba81b462877dab9c
cd examples/roche-lobe
sha256sum SHA256SUMS.txt           # 890fac7d…659c
./build.sh
python3 -B smoke_checks.py         # 24 / 24
C=ee4107468d55751fc55249acba81b462877dab9c
A=<この記録の commit ID（40 桁）>
env --default-signal=INT python3 -B run_case.py --problem real --case W --bundle-commit $C --judge-execution $A ../../runs/lobe_W
env --default-signal=INT python3 -B run_case.py --problem real --case M --bundle-commit $C --judge-execution $A ../../runs/lobe_M
python3 -I -B verify_certificate.py --jobs 4 ../../runs/lobe_W
python3 -I -B verify_certificate.py --jobs 4 ../../runs/lobe_M
```

見込み：実行器は数分、読み直しは W の素朴版の葉が多く 4 並列で 15〜30 分。`build.sh`・煙の検査が通らない、または `run_case.py` が 0 以外で終わったら、直さずに止めて報告する。結果の枝：`dig/roche-lobe-primary-result-20261210`。

### 検算の束（Astra）

GeoEnclosure 0bfc30d の `examples/roche-lobe/` から `roche-lobe-check.tar.gz` と `.sha256` を新しい空のディレクトリに取り出し、`RUN_PC.md` の「束・人工試験・保存した入口」を全部通してから：

```sh
export ROCHE_LOBE_EXECUTION_APPROVAL=<この記録の commit ID（40 桁）>
env --default-signal=INT python3 -B solver.py ../lobe_solver --execution-approval "${ROCHE_LOBE_EXECUTION_APPROVAL:?}"
env --default-signal=INT python3 -B reader.py ../lobe_solver ../lobe_reader
```

結果の枝：`dig/roche-lobe-check-result-20261210`。

### 記録すること

承認 commit、束の commit と SHA-256、OS・CPU・Python・コンパイラの版、開始と終了の時刻、全コマンドの出力と終了コード、出力の全ファイルとその SHA-256。
