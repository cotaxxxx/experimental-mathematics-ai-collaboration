# Judge 裁定：実例 3（重力レンズの像の数）研究 PC での実行の承認

- 日付：2026-12-10。裁定者：Judge（古田勝士）。記録：chat（Claude）。
- 承認名：`LENS_EXECUTION_APPROVAL`。**この記録の commit ID（40 桁）が実行承認の commit である。**
- 監査：正の束 `CHAT_AUDIT_CLAUDE_CODE_LENS_PRIMARY_BUNDLE_a125187.md`（01f5598）、検算の束 `CHAT_AUDIT_ASTRA_LENS_CHECK_BUNDLE_5380554.md`（35cef52）と `CHAT_AUDIT_ASTRA_LENS_CHECK_ENTRY_AMENDMENT_698e5b5.md`（f41d771）。

## 裁定

Judge の選択：

1. **帯の幅 η：登録のまま 1/8**（場合 T は 1/256）。範囲は事前登録のとおり変えない。
2. **両方の束の研究 PC での実行を承認する。Muse の査読は並行して行う。**

## 承認する束

| 束 | 作り手 | GeoEnclosure の枝と commit | 同一性 |
|---|---|---|---|
| 正の束 | Claude Code | `claude-code/lens-image-count-20261210` @ a1251875ecbe7e8950f43040e98773c662db6179 | `SHA256SUMS.txt` の SHA-256 3dcddd6368680b820f8d1554c9719b30ed661912abffc5ffd9a6bb0dad4f0b03 |
| 検算の束（改訂版） | Astra | `astra/lens-image-count-check-20261210` @ 698e5b5a8fda49f325aaa75b44a6f9fe4c8b193b | `lens-image-count-check-entry-amended.tar.gz` の SHA-256 a202aee664927572728919059a4559d623a3e9dc804c7f306b027b92ab664862 |

## 決まり

- 各束、各場合を一回だけ流す。流し直さない。予算・帯の幅・範囲は変えない。時間では打ち切らない。
- 起動は `env --default-signal=INT`。止めるときは SIGINT を一度だけ送る。
- 出力先は新しい空のディレクトリ。止まった実行、BUDGET の版、未決の葉も消さずに持ち帰る。
- 両方の束は別々のディレクトリで動かす。結果の照合は chat が行う。
- 作り手に、相手の束の結果を見せない（両方が採否を受けるまで）。
- 証拠の格は DIAGNOSTIC_ONLY。

## Dig への依頼

研究 PC で、次の順に実行し、結果を GeoEnclosure の結果の枝（正の束は `dig/lens-image-count-primary-result-20261210`、検算は `dig/lens-image-count-check-result-20261210`）に登録する。

### 正の束（Claude Code）

```sh
git clone https://github.com/cotaxxxx/GeoEnclosure.git lens_primary && cd lens_primary
git checkout a1251875ecbe7e8950f43040e98773c662db6179
cd examples/lens-image-count
sha256sum SHA256SUMS.txt          # 3dcddd63…0b03 であること
./build.sh
python3 -B smoke_checks.py        # 23 / 23
C=a1251875ecbe7e8950f43040e98773c662db6179
A=<この記録の commit ID（40 桁）>
env --default-signal=INT python3 -B run_case.py --case M --bundle-commit $C --judge-execution $A ../../runs/lens_M
env --default-signal=INT python3 -B run_case.py --case T --bundle-commit $C --judge-execution $A ../../runs/lens_T
python3 -I -B verify_certificate.py --jobs 4 ../../runs/lens_M
python3 -I -B verify_certificate.py --jobs 4 ../../runs/lens_T
```

見込み：全体で 30 分以内（素朴版が 2²⁶ 回を使い切ると 1 場合 5〜10 分）。`build.sh` か煙の検査が通らなければ、そこで止めて報告する。

### 検算の束（Astra、改訂版）

GeoEnclosure の 698e5b5 の `examples/lens-image-count/` から、`lens-image-count-check-entry-amended.tar.gz` と `lens-image-count-check-entry-amended.tar.gz.sha256` を新しい空のディレクトリに取り出し、`RUN_PC_AMENDED.md` の手順に従う。`LENS_EXECUTION_APPROVAL` には、この記録の commit ID（40 桁）を入れる。

```sh
export LENS_EXECUTION_APPROVAL=<この記録の commit ID（40 桁）>
# RUN_PC_AMENDED.md の「束・原票・人工試験の照合」を全部通してから
env --default-signal=INT python3 -B solver_amended.py ../lens_solver --execution-approval "${LENS_EXECUTION_APPROVAL:?}"
env --default-signal=INT python3 -B reader.py ../lens_solver ../lens_reader
```

旧 `RUN_PC.md` と旧 `solver.py` は使わない（旧版の入口判定は STOP のため、起動しない）。

### 記録すること

承認 commit、束の commit と SHA-256、OS・CPU・Python・SymPy・コンパイラの版、開始と終了の時刻、全コマンドの出力と終了コード、出力ディレクトリの全ファイルとその SHA-256。

## Muse の査読

Astra の導出への依頼（47f3db8）に加え、Claude Code の DERIVATION.md の査読を依頼する。結果は実行の判定には使わず、短報の文面に反映する。
