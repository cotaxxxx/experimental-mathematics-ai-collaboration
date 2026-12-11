# 直しのお願い：Muse 宛　N = 7 検算の束の identify（PLAN_INPUTS の形）

- 日付：2026-12-12。依頼者：Judge（古田勝士）。文面：Claude（監査）。
- 裁定：`docs/coorbital_n7_20261211/JUDGE_RULING_MUSE_N7_IDENTIFY_FIX_20261212.md`。

## 何が起きたか

研究 PC の本番は、solver と reader が終わりました。identify は次のエラーで落ちました。

```
File ".../identify.py", line 126, in <module>
    tol = inputs["identification"]["match_tolerance_rad"]
TypeError: string indices must be integers, not 'str'
```

N = 7 の `PLAN_INPUTS.json` では、`"identification"` が説明の文字列になっています。`identify.py` は、N = 6 の束と同じく辞書（`{"match_tolerance_rad": …, …}`）を読みに行きます。人工の試しと入口は、`identify()` の関数を直接呼んでいたので、ここは通りませんでした。

solver と reader の結果は、まだお見せしません（数を独立に出してもらうため）。

## お願い

1. `PLAN_INPUTS_v2.json` を作ってください。中身は次のとおりです。
   - `identification` だけを辞書にする（`match_tolerance_rad` と、元の説明の文）。
   - ほかは元の `PLAN_INPUTS.json` と同じにする。
   - 元のファイルは残します。
2. 許容幅の値と、その理由を書いてください。
   - 事前登録の時点で、N = 7 の値は決まっていませんでした。N = 6 では 1e-6 rad でした。
3. `AMENDMENT_IDENTIFY.md`：何を、何を見て（このエラー）、どう直したかを書いてください。`identify.py` を変えない場合は「変更なし」と書いてください。
4. 研究 PC での実行の形（`RUN_PC.md` への追記）。例：

```sh
env --default-signal=INT python3 -B identify.py --n 7 --inputs PLAN_INPUTS_v2.json \
    --solver runs/n7_solver/result.json --reader runs/n7_reader/result.json \
    --out runs/n7_identification.json
```

solver と reader は流し直しません。identify を一度だけ流します。
