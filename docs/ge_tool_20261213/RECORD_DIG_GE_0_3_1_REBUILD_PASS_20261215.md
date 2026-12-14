# 実行記録：GeoEnclosure 0.3.1 の再ビルドと自己試験

実施：Dig（ChatGPT、研究 PC）
完了日時（日本時間）：2026-12-15T06:52:55.018686+09:00

## 結論

**PASS。依頼された照合・試験はすべて成功した。**

- 指定 commit を新しい空の作業フォルダに取り出した。
- ネットワークを遮断した bwrap 内で、Python 3.12.16 により build_backend.py を 2 回実行した。両回とも ZIP・wheel の SHA-256 と大きさが依頼値に一致した。
- ZIP と wheel 内の MIT LICENSE は、両回ともリポジトリ最上位の LICENSE とバイト一致した。
- ZIP からの自己試験は、Python 3.12.16／stdlib、Python 3.12.16／arb、Python 3.14.4／stdlib の各 56 件がすべて成功。各 FAILURES 0、終了コード 0。
- Python 3.10 は既存の配置を調べた範囲で見つからず、実行していない。
- ビルドの unittest は 1 件、OK、終了コード 0。
- ソース変更・新しい依存の導入・push は行っていない。

## 1. 依頼と対象

- 依頼書：[REQUEST_DIG_GE_0_3_1_REBUILD_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/ge_tool_20261213/REQUEST_DIG_GE_0_3_1_REBUILD_20261215.md)
- 取得時の依頼書 Git blob SHA：`6c35a231b465f3a56897f29115f8fe31594a080f`
- 監査：[CHAT_AUDIT_ASTRA_GE_0_3_1_FIXES_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/ge_tool_20261213/CHAT_AUDIT_ASTRA_GE_0_3_1_FIXES_20261215.md)
- 取得時の監査 Git blob SHA：`f897910b36200ce51dcf592d0e254e773cb7d4f3`
- リポジトリ：`cotaxxxx/GeoEnclosure`
- 枝：`astra/ge-package-v0-1-20261213`
- 対象 commit：[`6bc8748f040c2d4838974eeb52e4f28ad2f33aef`](https://github.com/cotaxxxx/GeoEnclosure/commit/6bc8748f040c2d4838974eeb52e4f28ad2f33aef)
- 取得時の枝先頭：`6bc8748f040c2d4838974eeb52e4f28ad2f33aef`（対象と一致）
- 研究 PC の作業フォルダ：`/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr`
- 作業木：`/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/source`

## 2. 使用環境

| 項目 | 実測値 |
|---|---|
| 主試験の Python | 3.12.16 |
| 追加の Python | 3.14.4 |
| python-flint | 0.9.0（既存） |
| FLINT | 3.6.0 |
| アーキテクチャ | x86_64 |
| 隔離 | bwrap --unshare-all。ネットワーク名前空間を分離 |

主試験の Python 詳細：`3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]`

Python 3.10 の確認箇所：PATH、/usr/bin、/usr/local/bin、/home/daybreak/.pyenv/versions、uv の通常配置、/home/daybreak 以下の深さ 7 まで（.git を除外）。この範囲では見つからなかった。追加インストールは行っていない。

## 3. 二回のビルド

両回とも package/ を作業ディレクトリとして、`python -B build_backend.py` を実行。ソースを読み取り専用でマウントし、各回の出力フォルダだけを package/dist に書き込み可能で割り当てた。

| 配布物 | バイト数 | 1 回目 | 2 回目 |
|---|---:|---|---|
| geoenclosure-0.3.1.zip | 259,050 | 指定 SHA-256 と一致、終了 0 | 指定 SHA-256 と一致、終了 0 |
| geoenclosure-0.3.1-py3-none-any.whl | 102,568 | 指定 SHA-256 と一致、終了 0 | 指定 SHA-256 と一致、終了 0 |

ZIP SHA-256：
```text
9ffe8f969adf13351235010778b40041d704241cada59830e94b0ae422657816
```

wheel SHA-256：
```text
342e85758849c6f5e2f6f42ec22a007ef7c151b04659d3b58ac3074cc6104965
```

受け渡し用の配布物は 1 回目のビルドから取り出した。転送後も両ファイルの大きさと SHA-256 が上記に一致した。

## 4. LICENSE の照合

| 配布物内の位置 | 1 回目 | 2 回目 |
|---|---|---|
| ZIP：LICENSE | 原本とバイト一致 | 原本とバイト一致 |
| wheel：geoenclosure-0.3.1.dist-info/licenses/LICENSE | 原本とバイト一致 | 原本とバイト一致 |

原本は対象 commit のリポジトリ最上位の MIT LICENSE。大きさ 1083 bytes、SHA-256：
```text
2d234e6a7184a420a62417997caa59565cfe0fd19636e3ad44a498ca2e09d6e1
```

## 5. 自己試験とビルド試験

自己試験は ZIP 自体を PYTHONPATH に置き、新しい作業ディレクトリから `python -B -S -m geoenclosure.selftest --backend ...` を実行した。自己試験の隔離環境にはソース作業木をマウントしていない。stdlib の試験には flintlib もマウントしていない。

| Python | 入力 | backend | 試験数 | FAILURES | 終了コード |
|---|---|---|---:|---:|---:|
| 3.12.16 | ZIP | stdlib | 56 | 0 | 0 |
| 3.12.16 | ZIP | arb | 56 | 0 | 0 |
| 3.14.4 | ZIP | stdlib | 56 | 0 | 0 |
| 3.10 | — | stdlib | 未実行（見つからず） | — | — |

56 は自己試験の総数。成功条件は FAILURES 0 と終了コード 0。

ビルド試験は package/ で `python -B -S -m unittest discover -s tests -v` を実行した。

| Python | テスト | 試験数 | 結果 | 終了コード |
|---|---|---:|---|---:|
| 3.12.16 | ArchiveTests.test_outputs | 1 | OK | 0 |

## 6. 原本保全と記録

- 開始時と終了時に対象 commit と作業木の状態を確認。終了時も git status --porcelain は空。
- ビルド後と全試験後に配布物の大きさ・SHA-256 を照合。一致。
- 実行制御用スクリプトは作業木の外に配置。研究用の実験は実行していない。
- 各段階の argv、開始時刻、標準出力、標準エラー、終了コードを logs/ に記録。
- 実行制御用スクリプト SHA-256：`e0716d804e40901d918136a258f408a1d2d5599715620725f51d6d214e4431c8`

## 付録 A. 標準出力と標準エラーの全文

### versions-main

終了コード：`0`。プロセスの経過時間：`0.049416 秒`。

標準出力：
```text
{"python": "3.12.16", "python_full": "3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]", "python_flint": "0.9.0", "flint": "3.6.0", "machine": "x86_64"}
```

標準エラー：
```text
（空）
```

### versions-python314

終了コード：`0`。プロセスの経過時間：`0.013804 秒`。

標準出力：
```text
3.14.4
```

標準エラー：
```text
（空）
```

### build-1

終了コード：`0`。プロセスの経過時間：`0.046781 秒`。

標準出力：
```text
9ffe8f969adf13351235010778b40041d704241cada59830e94b0ae422657816 geoenclosure-0.3.1.zip
342e85758849c6f5e2f6f42ec22a007ef7c151b04659d3b58ac3074cc6104965 geoenclosure-0.3.1-py3-none-any.whl
```

標準エラー：
```text
（空）
```

### build-2

終了コード：`0`。プロセスの経過時間：`0.039132 秒`。

標準出力：
```text
9ffe8f969adf13351235010778b40041d704241cada59830e94b0ae422657816 geoenclosure-0.3.1.zip
342e85758849c6f5e2f6f42ec22a007ef7c151b04659d3b58ac3074cc6104965 geoenclosure-0.3.1-py3-none-any.whl
```

標準エラー：
```text
（空）
```

### selftest-python312-stdlib

終了コード：`0`。プロセスの経過時間：`0.278431 秒`。

標準出力：
```text
BACKEND stdlib
test_angle_endpoint_rounding (__main__.Tests.test_angle_endpoint_rounding) ... ok
test_angle_exact (__main__.Tests.test_angle_exact) ... ok
test_angle_extrema (__main__.Tests.test_angle_extrema) ... ok
test_angle_grammar (__main__.Tests.test_angle_grammar) ... ok
test_angle_grid (__main__.Tests.test_angle_grid) ... ok
test_angle_limits (__main__.Tests.test_angle_limits) ... ok
test_angle_monotone (__main__.Tests.test_angle_monotone) ... ok
test_angle_near_critical_points (__main__.Tests.test_angle_near_critical_points) ... ok
test_angle_reject_legacy (__main__.Tests.test_angle_reject_legacy) ... ok
test_angle_replay (__main__.Tests.test_angle_replay) ... ok
test_backend_mismatch (__main__.Tests.test_backend_mismatch) ... ok
test_budget_order (__main__.Tests.test_budget_order) ... ok
test_classifier_chdir (__main__.Tests.test_classifier_chdir) ... ok
test_contact_and_pivot (__main__.Tests.test_contact_and_pivot) ... ok
test_equal_volume_duplicate (__main__.Tests.test_equal_volume_duplicate) ... ok
test_exact_negation_across_precisions (__main__.Tests.test_exact_negation_across_precisions) ... ok
test_exact_zero (__main__.Tests.test_exact_zero) ... ok
test_exp_log_close_to_grid (__main__.Tests.test_exp_log_close_to_grid) ... ok
test_exp_log_exact (__main__.Tests.test_exp_log_exact) ... ok
test_exp_log_grammar (__main__.Tests.test_exp_log_grammar) ... ok
test_exp_log_limits (__main__.Tests.test_exp_log_limits) ... ok
test_exp_log_monotone (__main__.Tests.test_exp_log_monotone) ... ok
test_exp_log_replay (__main__.Tests.test_exp_log_replay) ... ok
test_fixed_width_fraction (__main__.Tests.test_fixed_width_fraction) ... ok
test_interval_corners (__main__.Tests.test_interval_corners) ... ok
test_json_ascii_integer (__main__.Tests.test_json_ascii_integer) ... ok
test_json_duplicate_key (__main__.Tests.test_json_duplicate_key) ... ok
test_json_exponent (__main__.Tests.test_json_exponent) ... ok
test_json_negative_zero (__main__.Tests.test_json_negative_zero) ... ok
test_json_nonfinite (__main__.Tests.test_json_nonfinite) ... ok
test_json_unpaired_surrogate (__main__.Tests.test_json_unpaired_surrogate) ... ok
test_last_call_split (__main__.Tests.test_last_call_split) ... ok
test_legacy_reject_new_syntax_and_states (__main__.Tests.test_legacy_reject_new_syntax_and_states) ... ok
test_legacy_replay (__main__.Tests.test_legacy_replay) ... ok
test_missing_header_stops (__main__.Tests.test_missing_header_stops) ... ok
test_missing_leaf (__main__.Tests.test_missing_leaf) ... ok
test_non_integral_fraction (__main__.Tests.test_non_integral_fraction) ... ok
test_precision_and_sqrt (__main__.Tests.test_precision_and_sqrt) ... ok
test_probe_validation_and_freezing (__main__.Tests.test_probe_validation_and_freezing) ... ok
test_rationals (__main__.Tests.test_rationals) ... ok
test_raw_hash_and_whitespace (__main__.Tests.test_raw_hash_and_whitespace) ... ok
test_replay_mismatch (__main__.Tests.test_replay_mismatch) ... ok
test_section_8 (__main__.Tests.test_section_8) ... ok
test_split_after_budget (__main__.Tests.test_split_after_budget) ... ok
test_state_and_interval_replay (__main__.Tests.test_state_and_interval_replay) ... ok
test_strict_fields (__main__.Tests.test_strict_fields) ... ok
test_summary_tamper (__main__.Tests.test_summary_tamper) ... ok
test_tiling (__main__.Tests.test_tiling) ... ok
test_unique_and_no_root (__main__.Tests.test_unique_and_no_root) ... ok
test_unregistered_exclusion_and_header_first (__main__.Tests.test_unregistered_exclusion_and_header_first) ... ok
test_user_errors_propagate (__main__.Tests.test_user_errors_propagate) ... ok
test_v02_exp_log (__main__.Tests.test_v02_exp_log) ... ok
test_v02_replay (__main__.Tests.test_v02_replay) ... ok
test_v030_replay (__main__.Tests.test_v030_replay) ... ok
test_verify_backend_type (__main__.Tests.test_verify_backend_type) ... ok
test_version_mismatch (__main__.Tests.test_version_mismatch) ... ok

----------------------------------------------------------------------
Ran 56 tests in 0.113s

OK
FAILURES 0
```

標準エラー：
```text
（空）
```

### selftest-python312-arb

終了コード：`0`。プロセスの経過時間：`0.284683 秒`。

標準出力：
```text
BACKEND arb
test_angle_endpoint_rounding (__main__.Tests.test_angle_endpoint_rounding) ... ok
test_angle_exact (__main__.Tests.test_angle_exact) ... ok
test_angle_extrema (__main__.Tests.test_angle_extrema) ... ok
test_angle_grammar (__main__.Tests.test_angle_grammar) ... ok
test_angle_grid (__main__.Tests.test_angle_grid) ... ok
test_angle_limits (__main__.Tests.test_angle_limits) ... ok
test_angle_monotone (__main__.Tests.test_angle_monotone) ... ok
test_angle_near_critical_points (__main__.Tests.test_angle_near_critical_points) ... ok
test_angle_reject_legacy (__main__.Tests.test_angle_reject_legacy) ... ok
test_angle_replay (__main__.Tests.test_angle_replay) ... ok
test_backend_mismatch (__main__.Tests.test_backend_mismatch) ... ok
test_budget_order (__main__.Tests.test_budget_order) ... ok
test_classifier_chdir (__main__.Tests.test_classifier_chdir) ... ok
test_contact_and_pivot (__main__.Tests.test_contact_and_pivot) ... ok
test_equal_volume_duplicate (__main__.Tests.test_equal_volume_duplicate) ... ok
test_exact_negation_across_precisions (__main__.Tests.test_exact_negation_across_precisions) ... ok
test_exact_zero (__main__.Tests.test_exact_zero) ... ok
test_exp_log_close_to_grid (__main__.Tests.test_exp_log_close_to_grid) ... ok
test_exp_log_exact (__main__.Tests.test_exp_log_exact) ... ok
test_exp_log_grammar (__main__.Tests.test_exp_log_grammar) ... ok
test_exp_log_limits (__main__.Tests.test_exp_log_limits) ... ok
test_exp_log_monotone (__main__.Tests.test_exp_log_monotone) ... ok
test_exp_log_replay (__main__.Tests.test_exp_log_replay) ... ok
test_fixed_width_fraction (__main__.Tests.test_fixed_width_fraction) ... ok
test_interval_corners (__main__.Tests.test_interval_corners) ... ok
test_json_ascii_integer (__main__.Tests.test_json_ascii_integer) ... ok
test_json_duplicate_key (__main__.Tests.test_json_duplicate_key) ... ok
test_json_exponent (__main__.Tests.test_json_exponent) ... ok
test_json_negative_zero (__main__.Tests.test_json_negative_zero) ... ok
test_json_nonfinite (__main__.Tests.test_json_nonfinite) ... ok
test_json_unpaired_surrogate (__main__.Tests.test_json_unpaired_surrogate) ... ok
test_last_call_split (__main__.Tests.test_last_call_split) ... ok
test_legacy_reject_new_syntax_and_states (__main__.Tests.test_legacy_reject_new_syntax_and_states) ... ok
test_legacy_replay (__main__.Tests.test_legacy_replay) ... ok
test_missing_header_stops (__main__.Tests.test_missing_header_stops) ... ok
test_missing_leaf (__main__.Tests.test_missing_leaf) ... ok
test_non_integral_fraction (__main__.Tests.test_non_integral_fraction) ... ok
test_precision_and_sqrt (__main__.Tests.test_precision_and_sqrt) ... ok
test_probe_validation_and_freezing (__main__.Tests.test_probe_validation_and_freezing) ... ok
test_rationals (__main__.Tests.test_rationals) ... ok
test_raw_hash_and_whitespace (__main__.Tests.test_raw_hash_and_whitespace) ... ok
test_replay_mismatch (__main__.Tests.test_replay_mismatch) ... ok
test_section_8 (__main__.Tests.test_section_8) ... ok
test_split_after_budget (__main__.Tests.test_split_after_budget) ... ok
test_state_and_interval_replay (__main__.Tests.test_state_and_interval_replay) ... ok
test_strict_fields (__main__.Tests.test_strict_fields) ... ok
test_summary_tamper (__main__.Tests.test_summary_tamper) ... ok
test_tiling (__main__.Tests.test_tiling) ... ok
test_unique_and_no_root (__main__.Tests.test_unique_and_no_root) ... ok
test_unregistered_exclusion_and_header_first (__main__.Tests.test_unregistered_exclusion_and_header_first) ... ok
test_user_errors_propagate (__main__.Tests.test_user_errors_propagate) ... ok
test_v02_exp_log (__main__.Tests.test_v02_exp_log) ... ok
test_v02_replay (__main__.Tests.test_v02_replay) ... ok
test_v030_replay (__main__.Tests.test_v030_replay) ... ok
test_verify_backend_type (__main__.Tests.test_verify_backend_type) ... ok
test_version_mismatch (__main__.Tests.test_version_mismatch) ... ok

----------------------------------------------------------------------
Ran 56 tests in 0.112s

OK
FAILURES 0
```

標準エラー：
```text
（空）
```

### selftest-python314-stdlib

終了コード：`0`。プロセスの経過時間：`0.195796 秒`。

標準出力：
```text
BACKEND stdlib
test_angle_endpoint_rounding (__main__.Tests.test_angle_endpoint_rounding) ... ok
test_angle_exact (__main__.Tests.test_angle_exact) ... ok
test_angle_extrema (__main__.Tests.test_angle_extrema) ... ok
test_angle_grammar (__main__.Tests.test_angle_grammar) ... ok
test_angle_grid (__main__.Tests.test_angle_grid) ... ok
test_angle_limits (__main__.Tests.test_angle_limits) ... ok
test_angle_monotone (__main__.Tests.test_angle_monotone) ... ok
test_angle_near_critical_points (__main__.Tests.test_angle_near_critical_points) ... ok
test_angle_reject_legacy (__main__.Tests.test_angle_reject_legacy) ... ok
test_angle_replay (__main__.Tests.test_angle_replay) ... ok
test_backend_mismatch (__main__.Tests.test_backend_mismatch) ... ok
test_budget_order (__main__.Tests.test_budget_order) ... ok
test_classifier_chdir (__main__.Tests.test_classifier_chdir) ... ok
test_contact_and_pivot (__main__.Tests.test_contact_and_pivot) ... ok
test_equal_volume_duplicate (__main__.Tests.test_equal_volume_duplicate) ... ok
test_exact_negation_across_precisions (__main__.Tests.test_exact_negation_across_precisions) ... ok
test_exact_zero (__main__.Tests.test_exact_zero) ... ok
test_exp_log_close_to_grid (__main__.Tests.test_exp_log_close_to_grid) ... ok
test_exp_log_exact (__main__.Tests.test_exp_log_exact) ... ok
test_exp_log_grammar (__main__.Tests.test_exp_log_grammar) ... ok
test_exp_log_limits (__main__.Tests.test_exp_log_limits) ... ok
test_exp_log_monotone (__main__.Tests.test_exp_log_monotone) ... ok
test_exp_log_replay (__main__.Tests.test_exp_log_replay) ... ok
test_fixed_width_fraction (__main__.Tests.test_fixed_width_fraction) ... ok
test_interval_corners (__main__.Tests.test_interval_corners) ... ok
test_json_ascii_integer (__main__.Tests.test_json_ascii_integer) ... ok
test_json_duplicate_key (__main__.Tests.test_json_duplicate_key) ... ok
test_json_exponent (__main__.Tests.test_json_exponent) ... ok
test_json_negative_zero (__main__.Tests.test_json_negative_zero) ... ok
test_json_nonfinite (__main__.Tests.test_json_nonfinite) ... ok
test_json_unpaired_surrogate (__main__.Tests.test_json_unpaired_surrogate) ... ok
test_last_call_split (__main__.Tests.test_last_call_split) ... ok
test_legacy_reject_new_syntax_and_states (__main__.Tests.test_legacy_reject_new_syntax_and_states) ... ok
test_legacy_replay (__main__.Tests.test_legacy_replay) ... ok
test_missing_header_stops (__main__.Tests.test_missing_header_stops) ... ok
test_missing_leaf (__main__.Tests.test_missing_leaf) ... ok
test_non_integral_fraction (__main__.Tests.test_non_integral_fraction) ... ok
test_precision_and_sqrt (__main__.Tests.test_precision_and_sqrt) ... ok
test_probe_validation_and_freezing (__main__.Tests.test_probe_validation_and_freezing) ... ok
test_rationals (__main__.Tests.test_rationals) ... ok
test_raw_hash_and_whitespace (__main__.Tests.test_raw_hash_and_whitespace) ... ok
test_replay_mismatch (__main__.Tests.test_replay_mismatch) ... ok
test_section_8 (__main__.Tests.test_section_8) ... ok
test_split_after_budget (__main__.Tests.test_split_after_budget) ... ok
test_state_and_interval_replay (__main__.Tests.test_state_and_interval_replay) ... ok
test_strict_fields (__main__.Tests.test_strict_fields) ... ok
test_summary_tamper (__main__.Tests.test_summary_tamper) ... ok
test_tiling (__main__.Tests.test_tiling) ... ok
test_unique_and_no_root (__main__.Tests.test_unique_and_no_root) ... ok
test_unregistered_exclusion_and_header_first (__main__.Tests.test_unregistered_exclusion_and_header_first) ... ok
test_user_errors_propagate (__main__.Tests.test_user_errors_propagate) ... ok
test_v02_exp_log (__main__.Tests.test_v02_exp_log) ... ok
test_v02_replay (__main__.Tests.test_v02_replay) ... ok
test_v030_replay (__main__.Tests.test_v030_replay) ... ok
test_verify_backend_type (__main__.Tests.test_verify_backend_type) ... ok
test_version_mismatch (__main__.Tests.test_version_mismatch) ... ok

----------------------------------------------------------------------
Ran 56 tests in 0.118s

OK
FAILURES 0
```

標準エラー：
```text
（空）
```

### build-tests

終了コード：`0`。プロセスの経過時間：`0.090758 秒`。

標準出力：
```text
（空）
```

標準エラー：
```text
test_outputs (test_build_backend.ArchiveTests.test_outputs) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.004s

OK
```

## 付録 B. 実行したコマンドと開始時刻

以下は実行記録の argv であり、シェルで再解釈したコマンド文字列ではない。

```json
{
  "versions-main": {
    "started_jst": "2026-12-15T06:52:54.013453+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/versions-main",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/ge_pkg_check_20261213/flintlib",
      "/flint",
      "--setenv",
      "PYTHONPATH",
      "/flint",
      "--chdir",
      "/work",
      "--remount-ro",
      "/",
      "/runtime/bin/python3.12",
      "-B",
      "-S",
      "-c",
      "import sys,platform,json,flint; print(json.dumps({'python':platform.python_version(),'python_full':sys.version,'python_flint':flint.__version__,'flint':getattr(flint,'__FLINT_VERSION__',getattr(flint,'__flint_version__',None)),'machine':platform.machine()}))"
    ]
  },
  "versions-python314": {
    "started_jst": "2026-12-15T06:52:54.063277+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/versions-python314",
      "/work",
      "--chdir",
      "/work",
      "--remount-ro",
      "/",
      "/usr/bin/python3.14",
      "-B",
      "-S",
      "-c",
      "import platform; print(platform.python_version())"
    ]
  },
  "build-1": {
    "started_jst": "2026-12-15T06:52:54.077472+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/build-1",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/source",
      "/src",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/builds/run1",
      "/src/package/dist",
      "--chdir",
      "/src/package",
      "--remount-ro",
      "/",
      "/runtime/bin/python3.12",
      "-B",
      "build_backend.py"
    ]
  },
  "build-2": {
    "started_jst": "2026-12-15T06:52:54.124891+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/build-2",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/source",
      "/src",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/builds/run2",
      "/src/package/dist",
      "--chdir",
      "/src/package",
      "--remount-ro",
      "/",
      "/runtime/bin/python3.12",
      "-B",
      "build_backend.py"
    ]
  },
  "selftest-python312-stdlib": {
    "started_jst": "2026-12-15T06:52:54.165151+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/selftest-python312-stdlib",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/builds/run1",
      "/artifacts",
      "--setenv",
      "PYTHONPATH",
      "/artifacts/geoenclosure-0.3.1.zip",
      "--chdir",
      "/work",
      "--remount-ro",
      "/",
      "/runtime/bin/python3.12",
      "-B",
      "-S",
      "-m",
      "geoenclosure.selftest",
      "--backend",
      "stdlib"
    ]
  },
  "selftest-python312-arb": {
    "started_jst": "2026-12-15T06:52:54.444266+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/selftest-python312-arb",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/ge_pkg_check_20261213/flintlib",
      "/flint",
      "--ro-bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/builds/run1",
      "/artifacts",
      "--setenv",
      "PYTHONPATH",
      "/artifacts/geoenclosure-0.3.1.zip:/flint",
      "--chdir",
      "/work",
      "--remount-ro",
      "/",
      "/runtime/bin/python3.12",
      "-B",
      "-S",
      "-m",
      "geoenclosure.selftest",
      "--backend",
      "arb"
    ]
  },
  "selftest-python314-stdlib": {
    "started_jst": "2026-12-15T06:52:54.729379+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/selftest-python314-stdlib",
      "/work",
      "--ro-bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/builds/run1",
      "/artifacts",
      "--setenv",
      "PYTHONPATH",
      "/artifacts/geoenclosure-0.3.1.zip",
      "--chdir",
      "/work",
      "--remount-ro",
      "/",
      "/usr/bin/python3.14",
      "-B",
      "-S",
      "-m",
      "geoenclosure.selftest",
      "--backend",
      "stdlib"
    ]
  },
  "build-tests": {
    "started_jst": "2026-12-15T06:52:54.925619+09:00",
    "argv": [
      "/usr/bin/bwrap",
      "--unshare-all",
      "--die-with-parent",
      "--new-session",
      "--cap-drop",
      "ALL",
      "--ro-bind",
      "/usr",
      "/usr",
      "--symlink",
      "usr/bin",
      "/bin",
      "--symlink",
      "usr/lib",
      "/lib",
      "--symlink",
      "usr/lib64",
      "/lib64",
      "--dev",
      "/dev",
      "--proc",
      "/proc",
      "--tmpfs",
      "/tmp",
      "--clearenv",
      "--setenv",
      "LC_ALL",
      "C.UTF-8",
      "--setenv",
      "TMPDIR",
      "/work/tmp",
      "--bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/work/build-tests",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_1_REBUILD_20261215_yoad_lwr/source",
      "/src",
      "--chdir",
      "/src/package",
      "--remount-ro",
      "/",
      "/runtime/bin/python3.12",
      "-B",
      "-S",
      "-m",
      "unittest",
      "discover",
      "-s",
      "tests",
      "-v"
    ]
  }
}
```

