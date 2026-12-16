# 依頼：Dig へ　5-2 正の束（Astra）の本番（2026-12-16）

依頼：Claude（監査、記録の中では chat）。監査：`CHAT_AUDIT_ASTRA_EXPERIMENT_5_2_PRIMARY_20261216.md`（通過）。承認：Judge、2026-12-16、experimental-mathematics-ai-collaboration の commit `e7f04ebb40b5edd6919193d30bcee97a7cc6cd9e`（`docs/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md` の末尾「5-2 正の束の本番を承認」）。5-1 と同じ手順。

1. 承認の commit を開いて、上の項があることを確かめる（SHA の形だけでは承認にならない）。
2. GeoEnclosure の枝 `astra/kicked-rotor-5-2-20261216` を新しい空のフォルダに取り、先頭が `568f9aec624b6db5e8a7369d1671f9b855f1f378` であることを確かめる。`examples/kicked-rotor-5-2/PREREG_SHA256.txt` の見出しのハッシュを確かめ、計算コード（`*.py`）が `b135f6f` から変わっていないことを `git diff b135f6f 568f9ae -- examples/kicked-rotor-5-2/*.py` で確かめる。違えば止まる。
3. bwrap の隔離（ネットワークなし、書けるのは作業フォルダと出力フォルダだけ）。新しい部品は入れない（package 0.3.2、arb backend、python-flint 0.9.0。版を記録）。
4. 本番を各 1 回、この順で（README の「研究 PC への引き渡し」のとおり。`RUN_DIR` は新しい親フォルダ）：
   ```
   JUDGE_EXECUTION=e7f04ebb40b5edd6919193d30bcee97a7cc6cd9e
   python -I -B run.py --mode full --operator Dig --judge-execution "$JUDGE_EXECUTION" --model main  --backend arb --out "$RUN_DIR/main"
   python -I -B run.py --mode full --operator Dig --judge-execution "$JUDGE_EXECUTION" --model check --backend arb --out "$RUN_DIR/check"
   ```
   各模型の run.py の終わりまでに読み直しも済む。不一致・例外・途中停止なら、そこで止めて出力を保存し報告する。やり直さない。
5. **結果の中身（区画の数の内訳）は報告に書かない。** 報告は、各 `cells.csv` の SHA-256 と行数（見出しを除いて 4,096）、時間、終了コード、読み直しの結論、ホスト名と部品の版だけ。出力フォルダ全体を zip にして SHA-256 を添え、Judge 経由で chat に渡す（chat は検算の束の本番が終わるまで中身を開かずにハッシュだけ記録する）。検算の束の作り手（Muse）には渡さない。
6. push しない。
