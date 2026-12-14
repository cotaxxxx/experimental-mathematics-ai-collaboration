# 実行記録：GeoEnclosure 0.3.2 の再ビルドと自己試験

実施：Dig（ChatGPT、研究 PC）
試験完了日時（日本時間）：2026-12-15T07:35:59.830898+09:00
角度試験用 ZIP の保管完了日時（日本時間）：2026-12-15T07:36:35.507221+09:00

## 結論

**PASS。依頼された照合・試験はすべて成功し、角度試験用 ZIP を研究 PC の固定場所に保管した。**

- 指定 commit を新しい空の作業フォルダに取り出した。取得時の枝先頭も指定 commit と一致。
- ネットワークを遮断した bwrap 内で Python 3.12.16 によりビルドを2回実行。両回とも ZIP と wheel の SHA-256 が指定値と一致。
- 両回の ZIP・wheel 内の MIT LICENSE が、リポジトリ最上位の LICENSE とバイト一致。
- ZIP からの自己試験は Python 3.12.16／stdlib、Python 3.12.16／arb、Python 3.14.4／stdlib の各60件がすべて成功。各 FAILURES 0、終了コード0、skipなし。
- ビルドの unittest は3件、OK、終了コード0、skipなし。
- 合格した1回目の ZIP を固定保管先にコピーし、保存後の SHA-256 と大きさを再照合した。
- ソース変更・新しい依存の導入・push は行っていない。

## 1. 依頼と対象

- 依頼書：[REQUEST_DIG_GE_0_3_2_REBUILD_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/ge_tool_20261213/REQUEST_DIG_GE_0_3_2_REBUILD_20261215.md)
- 取得時の依頼書 Git blob SHA：`51edda51984be5fe1bd0764a25a0de79644b8e86`
- 監査：[CHAT_AUDIT_ASTRA_GE_0_3_2_FIXES_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/ge_tool_20261213/CHAT_AUDIT_ASTRA_GE_0_3_2_FIXES_20261215.md)
- 取得時の監査 Git blob SHA：`06807c372e31dc11c8e5be0ab91a5cc76adc6404`
- 前回の手順：[RECORD_DIG_GE_0_3_1_REBUILD_PASS_20261215.md](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/main/docs/ge_tool_20261213/RECORD_DIG_GE_0_3_1_REBUILD_PASS_20261215.md)
- 取得時の前回記録 Git blob SHA：`d6d3d0db34990d4b4399911a09ace4de357d054c`
- リポジトリ：`cotaxxxx/GeoEnclosure`
- 枝：`astra/ge-package-v0-1-20261213`
- 対象 commit：[10bfc1eb4b60d84594215f904a4f7efd394906e5](https://github.com/cotaxxxx/GeoEnclosure/commit/10bfc1eb4b60d84594215f904a4f7efd394906e5)
- 取得時の枝先頭：`10bfc1eb4b60d84594215f904a4f7efd394906e5`（指定と一致）
- 新しい作業フォルダ：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi`
- 作業木：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/source`
- 試験開始日時：2026-12-15T07:35:58.705920+09:00

## 2. 使用環境

| 項目 | 実測値 |
|---|---|
| 主試験の Python | 3.12.16 |
| 追加の Python | 3.14.4 |
| python-flint | 0.9.0（既存） |
| FLINT | 3.6.0 |
| アーキテクチャ | x86_64 |
| 隔離 | bwrap --unshare-all。ネットワーク名前空間を分離 |

Python の詳細：`3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]`

使用した既存環境：

- Python 3.12：`/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu/bin/python3.12`
- python-flint：`/home/daybreak/ge_pkg_check_20261213/flintlib`
- Python 3.14：`/usr/bin/python3.14`

## 3. 二回のビルド

両回とも `package/` を作業ディレクトリにして、`python -B build_backend.py` を実行。ソースは読み取り専用でマウントし、各回の出力フォルダだけを `/src/package/dist` に書き込み可能で割り当てた。

| 配布物 | バイト数（両回同じ） | 1回目 | 2回目 |
|---|---:|---|---|
| geoenclosure-0.3.2.zip | 275,411 | 指定 SHA-256 と一致、終了0 | 指定 SHA-256 と一致、終了0 |
| geoenclosure-0.3.2-py3-none-any.whl | 107,692 | 指定 SHA-256 と一致、終了0 | 指定 SHA-256 と一致、終了0 |

ZIP SHA-256：

```text
055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596
```

wheel SHA-256：

```text
028f41c24e821bb63cb9d12a86346f0ed0a15692dce60451a103cb45ed6f74e1
```

出力先：

- 1回目：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run1`
- 2回目：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run2`

1回目のハッシュが一致したことを確認してから2回目へ進んだ。各試験は1回ずつ実行し、不一致による再試行はない。ビルド試験内部でのアーカイブ生成は、指定 unittest の検査内容に含まれる。

## 4. LICENSE の照合

| 配布物内の位置 | 1回目 | 2回目 |
|---|---|---|
| ZIP：LICENSE | 原本とバイト一致 | 原本とバイト一致 |
| wheel：geoenclosure-0.3.2.dist-info/licenses/LICENSE | 原本とバイト一致 | 原本とバイト一致 |

原本は対象 commit のリポジトリ最上位の MIT LICENSE。1083 bytes、SHA-256：

```text
2d234e6a7184a420a62417997caa59565cfe0fd19636e3ad44a498ca2e09d6e1
```

## 5. 自己試験とビルド試験

自己試験は ZIP 自体を PYTHONPATH に置き、新しい作業ディレクトリから `python -B -S -m geoenclosure.selftest --backend ...` を実行した。自己試験の隔離環境にはソース作業木をマウントしていない。stdlib の試験には flintlib もマウントしていない。

| Python | 入力 | backend | 試験数 | FAILURES | 終了コード | skip |
|---|---|---|---:|---:|---:|---:|
| 3.12.16 | ZIP | stdlib | 60 | 0 | 0 | 0 |
| 3.12.16 | ZIP | arb | 60 | 0 | 0 | 0 |
| 3.14.4 | ZIP | stdlib | 60 | 0 | 0 | 0 |

60 は自己試験の総数。成功条件は FAILURES 0 と終了コード0。3通りで計180件の試験が成功した。

ビルド試験は `package/` で `python -B -S -m unittest discover -s tests -v` を実行した。

| Python | 試験数 | 結果 | 終了コード | skip |
|---|---:|---|---:|---:|
| 3.12.16 | 3 | OK | 0 | 0 |

成功した3件：

- `ArchiveTests.test_cleanup_on_write_failure`
- `ArchiveTests.test_outputs`
- `ArchiveTests.test_parent_after_symlink`

## 6. 角度試験用 ZIP の固定保管

保存先：

```text
/home/daybreak/GE_COLD_START_TRIAL_MATERIALS/geoenclosure-0.3.2.zip
```

SHA-256：

```text
055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596
```

- 大きさ：275,411 bytes。
- 原本：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run1/geoenclosure-0.3.2.zip`。
- 保存後に原本とのバイト一致、SHA-256、大きさを確認。
- 通常の書き込みを防ぐため、保管ファイルのモードを0444にした。
- ハッシュの隣接ファイル：`/home/daybreak/GE_COLD_START_TRIAL_MATERIALS/geoenclosure-0.3.2.zip.sha256`。
- 出所の記録：`/home/daybreak/GE_COLD_START_TRIAL_MATERIALS/geoenclosure-0.3.2.PROVENANCE.json`。
- 参照した依頼・監査・前回記録には角度試験用の絶対保管パスがないため、今回、上記の固定場所を設けた。
- 事前登録へのハッシュ追記に用いる照合結果は本記録。今回は依頼どおり push していない。

## 7. 原本保全と実行記録

- 開始時と終了時に対象 commit と作業木の状態を確認。終了時も `git status --porcelain` は空。
- ビルド後と全試験後に、両回の配布物の SHA-256 を照合。一致。
- 実行制御スクリプトは作業木の外に配置し、一度だけ起動する印を作って実行した。
- 研究 PC の共通ロックを取得して順次実行。
- 各段階の argv、開始時刻、標準出力、標準エラー、終了コードを `/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/logs/` に記録。
- 実行結果：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/results.json`。
- 保管記録：`/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/storage.json`。
- 実行制御スクリプト SHA-256：`5ca51e56822dfec5f9b6b108c17f25beda8956046626310a52ca4b1131f8082f`。

## 付録 A. 標準出力と標準エラーの全文

### versions-main

終了コード：`0`。プロセスの経過時間：`0.048480 秒`。

標準出力：

```text
{"python": "3.12.16", "python_full": "3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]", "python_flint": "0.9.0", "flint": "3.6.0", "machine": "x86_64"}
```

標準エラー：

```text
（空）
```

### versions-python314

終了コード：`0`。プロセスの経過時間：`0.014624 秒`。

標準出力：

```text
3.14.4
```

標準エラー：

```text
（空）
```

### build-1

終了コード：`0`。プロセスの経過時間：`0.046255 秒`。

標準出力：

```text
055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596 geoenclosure-0.3.2.zip
028f41c24e821bb63cb9d12a86346f0ed0a15692dce60451a103cb45ed6f74e1 geoenclosure-0.3.2-py3-none-any.whl
```

標準エラー：

```text
（空）
```

### build-2

終了コード：`0`。プロセスの経過時間：`0.039565 秒`。

標準出力：

```text
055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596 geoenclosure-0.3.2.zip
028f41c24e821bb63cb9d12a86346f0ed0a15692dce60451a103cb45ed6f74e1 geoenclosure-0.3.2-py3-none-any.whl
```

標準エラー：

```text
（空）
```

### selftest-python312-stdlib

終了コード：`0`。プロセスの経過時間：`0.293890 秒`。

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
test_pickle_interval_and_box (__main__.Tests.test_pickle_interval_and_box) ... ok
test_pickle_result_records (__main__.Tests.test_pickle_result_records) ... ok
test_pickle_revalidates_bounds (__main__.Tests.test_pickle_revalidates_bounds) ... ok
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
test_v031_replay (__main__.Tests.test_v031_replay) ... ok
test_verify_backend_type (__main__.Tests.test_verify_backend_type) ... ok
test_version_mismatch (__main__.Tests.test_version_mismatch) ... ok

----------------------------------------------------------------------
Ran 60 tests in 0.129s

OK
FAILURES 0
```

標準エラー：

```text
（空）
```

### selftest-python312-arb

終了コード：`0`。プロセスの経過時間：`0.304004 秒`。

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
test_pickle_interval_and_box (__main__.Tests.test_pickle_interval_and_box) ... ok
test_pickle_result_records (__main__.Tests.test_pickle_result_records) ... ok
test_pickle_revalidates_bounds (__main__.Tests.test_pickle_revalidates_bounds) ... ok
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
test_v031_replay (__main__.Tests.test_v031_replay) ... ok
test_verify_backend_type (__main__.Tests.test_verify_backend_type) ... ok
test_version_mismatch (__main__.Tests.test_version_mismatch) ... ok

----------------------------------------------------------------------
Ran 60 tests in 0.128s

OK
FAILURES 0
```

標準エラー：

```text
（空）
```

### selftest-python314-stdlib

終了コード：`0`。プロセスの経過時間：`0.209107 秒`。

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
test_pickle_interval_and_box (__main__.Tests.test_pickle_interval_and_box) ... ok
test_pickle_result_records (__main__.Tests.test_pickle_result_records) ... ok
test_pickle_revalidates_bounds (__main__.Tests.test_pickle_revalidates_bounds) ... ok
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
test_v031_replay (__main__.Tests.test_v031_replay) ... ok
test_verify_backend_type (__main__.Tests.test_verify_backend_type) ... ok
test_version_mismatch (__main__.Tests.test_version_mismatch) ... ok

----------------------------------------------------------------------
Ran 60 tests in 0.136s

OK
FAILURES 0
```

標準エラー：

```text
（空）
```

### build-tests

終了コード：`0`。プロセスの経過時間：`0.156631 秒`。

標準出力：

```text
（空）
```

標準エラー：

```text
test_cleanup_on_write_failure (test_build_backend.ArchiveTests.test_cleanup_on_write_failure) ... ok
test_outputs (test_build_backend.ArchiveTests.test_outputs) ... ok
test_parent_after_symlink (test_build_backend.ArchiveTests.test_parent_after_symlink) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.010s

OK
```

## 付録 B. 実行したコマンドと開始時刻

以下は実行記録の argv であり、シェルで再解釈したコマンド文字列ではない。

```json
{
  "versions-main": {
    "stage": "versions-main",
    "started_jst": "2026-12-15T07:35:58.710355+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/versions-main",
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
    "stage": "versions-python314",
    "started_jst": "2026-12-15T07:35:58.759442+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/versions-python314",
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
    "stage": "build-1",
    "started_jst": "2026-12-15T07:35:58.774496+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/build-1",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/source",
      "/src",
      "--bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run1",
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
    "stage": "build-2",
    "started_jst": "2026-12-15T07:35:58.821397+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/build-2",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/source",
      "/src",
      "--bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run2",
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
    "stage": "selftest-python312-stdlib",
    "started_jst": "2026-12-15T07:35:58.862341+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/selftest-python312-stdlib",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run1",
      "/artifacts",
      "--setenv",
      "PYTHONPATH",
      "/artifacts/geoenclosure-0.3.2.zip",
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
    "stage": "selftest-python312-arb",
    "started_jst": "2026-12-15T07:35:59.157052+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/selftest-python312-arb",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/ge_pkg_check_20261213/flintlib",
      "/flint",
      "--ro-bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run1",
      "/artifacts",
      "--setenv",
      "PYTHONPATH",
      "/artifacts/geoenclosure-0.3.2.zip:/flint",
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
    "stage": "selftest-python314-stdlib",
    "started_jst": "2026-12-15T07:35:59.461632+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/selftest-python314-stdlib",
      "/work",
      "--ro-bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/builds/run1",
      "/artifacts",
      "--setenv",
      "PYTHONPATH",
      "/artifacts/geoenclosure-0.3.2.zip",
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
    "stage": "build-tests",
    "started_jst": "2026-12-15T07:35:59.671369+09:00",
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
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/work/build-tests",
      "/work",
      "--ro-bind",
      "/home/daybreak/COORBITAL_N8_N9_PRIMARY_EXECUTION_20261212_b83dfe8/python-install/cpython-3.12.16-linux-x86_64-gnu",
      "/runtime",
      "--ro-bind",
      "/home/daybreak/GE_0_3_2_REBUILD_20261215_jpfnhdqi/source",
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
