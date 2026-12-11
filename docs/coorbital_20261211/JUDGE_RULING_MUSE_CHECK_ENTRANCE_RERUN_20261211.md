# Judge 裁定：Muse の検算の束 v3 で入口だけを再実行し、合格なら本番へ

- 日時：2026-12-11 10:3x（JST）、Judge（古田勝士）。ボタンで「承認する・入口だけ（推奨）」と「採否の前までに（推奨）」を選んだ。記録：Claude（監査、記録の中では chat）。時刻はこの記録を加えた commit を正とする。
- **この記録を加えた commit の 40 桁の ID を、Muse の束 v3 の入口の再実行と本番の実行の承認とする。**
- 監査：`CHAT_AUDIT_MUSE_COORBITAL_CHECK_BUNDLE_ZIP_20261211.md`（45ddf57、追記 a6cb2ae）。

## 経緯

- 入口は 10:23 に研究 PC で一度流れ、FAIL した（3613a11）。θ_a の区間の条件の誤りによるもので、候補 6 点の確認は全部合格していた。
- Muse の v3（`coorbital-check-v3.zip`、SHA-256 f6b08b106a23f159ab092f87a138f4810c4136ad17f07e8cfaaf857bd9e6e987）は、その区間を [1.88, 1.90] に直した。監査が正しいことを確かめた。
- v3 の `FIX_NOTE.md` にある「Judge が入口だけの再実行を承認し、合格したら本番へ進む」は、Judge 本人の承認であることをこのボタンで確かめた。

## 決定

1. Dig が v3 を別の commit で登録する。直す前の版（zip）と、一度目の入口の FAIL の記録は、そのまま残す。どちらも公開物の失敗の記録になる。
2. **入口だけを v3 で一度再実行する。** 人工の試しは再実行しない。理由は、コードの本体（`solver.py`、`reader.py`、`identify.py`、`artificial_tests.py`）が直す前とバイト単位で同じで、同じコードで合格済み（c4b2fda）だから。
3. **入口が PASS なら、`RUN_PC.md` の順に本番を一度流す**（N = 4 の solver → reader → 同定、N = 6 の solver → reader → 同定）。
   - 各段一回、再試行しない。起動は `env --default-signal=INT`、`OPENBLAS_NUM_THREADS=1`、一度に一つの束。
   - 終了コードと台帳・結果をすべて残す。
   - 入口が FAIL なら本番に進まない。
4. 結果は `muse/coorbital-check-20261211` の `examples/coorbital-check/runs/` に、v3 の commit の上に登録する。
5. **隙間の下界の証明の一歩（DERIVATION.md §2）は、採否の裁定の前までに Muse に直してもらう。** 依頼書は `REQUEST_MUSE_COORBITAL_CHECK_AMENDMENT_20261211.md` の「直し 2」。計算には影響しない（主張は場合分けで正しく示せる、監査 45ddf57 §2）。
6. Muse は、正の束の結果を見ないまま。

## 追記（2026-12-11 12:0x JST）：solver を直して流し直す

- v3 の本番（a3e0f87）で、N = 6 の solver が正六角形を含む箱を誤って捨てた（2 類）。reader は 3 類だった。
- 監査（ff55589）は、原因を `krawczyk` の中心の寄せの誤りと特定した。バッチの中に寄せの要る箱があると、ほかの箱の中心が上の角になる。
- Judge はボタンで「直して solver を流し直す（推奨）」を選んだ。
  1. Muse に直しを頼む（`REQUEST_MUSE_COORBITAL_SOLVER_FIX_20261211.md`）。直す前の版を残す。
  2. 監査が直した版を確かめ、Judge の承認の後に、研究 PC で次を各一回流す。
     - 人工の試し
     - N = 4 の solver と同定
     - N = 6 の solver と同定
     - reader は流し直さない。
  3. 2 類になった solver の台帳と結果は、失敗の記録としてそのまま残し、公開物に入れる。

## 追記（2026-12-11 12:2x JST）：v5 で solver を流し直す（承認）

- **この追記を加えた commit の 40 桁の ID を、v5 の流し直しの承認とする。**
- 監査：`CHAT_AUDIT_MUSE_COORBITAL_CHECK_V5_ZIP_20261211.md`（173e955、合格）。Judge はボタンで「今流す（推奨）」を選んだ。
- 対象：`coorbital-check-v5.zip`（SHA-256 bb798014c5b505efff12a4d187fd5976c26a26de26408ab4e41d1c8f71c64835）。Dig が `muse/coorbital-check-20261211` に別の commit で登録する。v3 の結果と直す前の版は残す。
- 研究 PC で各一回流す。
  1. `artificial_tests.py`
  2. `regression_center_bug.py`
  3. N = 4 の solver → 同定（reader の結果は `runs/v3/n4_reader/result.json`）
  4. N = 6 の solver → 同定（reader の結果は `runs/v3/n6_reader/result.json`）
- 決まり：
  - reader は流し直さない。
  - 1 か 2 が失敗したら 3・4 に進まない。
  - 起動は `env --default-signal=INT`、`OPENBLAS_NUM_THREADS=1`。再試行しない。
  - 結果は `runs/v5/` に登録する。
