# Judge 裁定：Muse の N = 7 identify の落ちを、Muse が直し、identify だけを一度流す

- 日時：2026-12-12 00:0x JST、Judge（古田勝士）。監査（Claude、記録の中では chat）が出したボタンで「Muse が直し identify だけ流す（推奨）」を選んだ。
- 記録：Claude。時刻はこの記録を加えた commit を正とする。
- 根拠：監査 `CHAT_AUDIT_MUSE_COORBITAL_N7_CHECK_RESULT_ec4de6a.md`（89527b0）。

## 決定

1. `identify.py` は、`PLAN_INPUTS.json` の `identification` を辞書として読む（`["match_tolerance_rad"]`）。N = 7 の `PLAN_INPUTS.json` では、これが文字列になっていて落ちた。
   - N = 6 の束では辞書だった（`match_tolerance_rad` 1e-6）。
   - 入口と人工の試しは、identify の関数を直接呼んでいたので、この食い違いに気づけなかった。
2. Muse が直す。直す前の `PLAN_INPUTS.json` と、落ちた記録（ログ、終了コード 1）は残す。
   - 監査の案：コードは変えず、`PLAN_INPUTS_v2.json` を足す。中身は `identification` を辞書（`match_tolerance_rad` と説明）にしたもので、ほかは元と同じ。`identify.py` の `--inputs` に渡す。
   - 許容幅は、事前登録の時点で決めていなかった。N = 6 と同じ 1e-6 rad にするかどうかを含めて、Muse が理由を書く。
3. 研究 PC で流すのは identify だけ、一度だけ。solver と reader は流し直さない。いま出ている `result.json` を使う。solver のものは研究 PC の原本で、SHA-256 は `RESULT_FILES.json` で照合する。
4. 順番：
   - まず、監査の reader の除外の読み直し（`muse_reader_exclusion_recheck.py`）。
   - 次に、Astra の正の束の本番（07afb41）。
   - identify は、Astra の本番が終わってから流す。研究 PC では一度に一つの束。identify は数え上げを流し直さないので、急がない。

## 追記：Muse の直し（zip）の監査（2026-12-12 00:0x JST）

- zip `coorbital-n7-identify-fix.zip`、SHA-256 `57c03487cef529915cd26a0fd1bd0f5fb2d77d893dafc3521355bfd116a03add`。中身は 3 ファイル。
  - `PLAN_INPUTS_v2.json`
  - `AMENDMENT_IDENTIFY.md`
  - `RUN_PC.md`（追記だけ）
- 監査が機械的に照合した。`PLAN_INPUTS.json` との違いは `identification` だけで、辞書（`match_tolerance_rad` 1e-6 と元の説明文）になった。候補・上限・ほかの項目は同じ。コード（`identify.py` ほか）は変更なし。
- 許容幅 1e-6 rad の理由が書かれていて、監査も同意する。
  - いちばん近い候補どうし（B60.55 と C60.39）は、最大の隙間で約 2.7×10⁻³ rad 離れている。1e-6 rad は、取り違えが起こる幅より 3 桁小さい。
  - `identify()` の既定値も 1e-6 で、N = 6 と同じ値。
- Muse は、エラーの文面だけを見て直したと書いている。solver と reader の結果の数は、Muse に見せていない。
- **判定：登録してよい。** identify は、裁定どおり Astra の本番の後に一度だけ流す。
