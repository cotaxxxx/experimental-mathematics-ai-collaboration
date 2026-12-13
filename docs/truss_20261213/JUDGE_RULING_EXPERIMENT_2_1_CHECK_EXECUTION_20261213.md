# 裁定：実験数学 2-1 検算の束（Muse、fix1）の本番の実行承認（2026-12-13）

記録：Claude（監査、記録の中では chat）。ボタンで問い、chat の推奨（承認）を添えた。Judge の答えは「**承認**」。

- 対象：`muse_zips/truss-2-1-check-20261213-fix1.zip`。SHA-256 `851a0631a74e9d1017b9443f941ca7e56188f621d0b56eba3e0ee403c29f351a`。旧 zip も同じフォルダに残す。
- 監査：a381c23（旧 zip）、1b2f307（fix1）。
- 実行：研究 PC で一度だけ流す。
  - 範囲 ① と ② の各々で、solver と reader を一回ずつ、計 4 回。
  - そのあと、照合のスクリプトを 2 回流す。
  - 再試行はしない。
  - メモリの上限を実行の環境で決める。
- 正の束の結果と監査の下見は、Muse と Muse の枝に渡さない。
- 実行者：Dig。依頼書は `REQUEST_DIG_TRUSS_2_1_CHECK_RUN_20261213.md`（同じ commit）。

## 追記：numpy がなく止まった件（2026-12-13 09:5x JST）

- Dig の報告：
  - 研究 PC のふだんの python3 に numpy がなかった（ModuleNotFoundError）。
  - zip の取得・照合・展開の前に止めた。本番は 0 回。新しく入れたものはない。
- ボタンで問い、chat の推奨を添えた。Judge の答えは「**既存の隔離環境を使う**」。
- 決まったこと：
  1. 2026-12-12 に事後承認した隔離環境（Python 3.12.16、NumPy 2.3.5。JUDGE_RULING_DIG_PYTHON312_ENV_RETRO_APPROVAL）の python で流す。
  2. 新しいものは入れない。その環境にも手を加えない。
  3. 実行の記録に、使った python のパスと版、numpy の版を残す。
  4. それ以外の手順は依頼書のとおり。
