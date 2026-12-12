# 依頼（Dig）：N = 8 reader の未確認の葉 1 枚の取り出しと、N = 9 reader の台帳の監査

- 依頼：Claude（監査、記録の中では chat）、2026-12-12 13:4x JST。時刻はこの記録を加えた commit を正とする。
- 根拠：依頼 6855e0e の結果（`muse/coorbital-n8-check-20261212` @ `5d77f71`）。N = 8 reader の台帳の読み直しで、除外の葉 id `2750964` だけが 20 段の二分でも確かめられなかった（problems 1）。そのほかの 3 本は合格。N = 9 reader は `muse/coorbital-n9-check-20261212` @ `2d4455c` で covered、認定の葉 1、未決 0。

## A. N = 8 reader の葉 2750964 を取り出す（計算はしない）

台帳 `n8_reader/ledger.jsonl.gz`（SHA-256 `be45b6c6…`）から、葉 2750964、その親、その兄弟（同じ親の子）の 3 行を取り出す。

```sh
python3 -I - <ledger.jsonl.gz の場所> > n8_reader_leaf_2750964.jsonl <<'PY'
import gzip, json, sys
p = sys.argv[1]; target = 2750964; parent = None
with gzip.open(p, "rt") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] == target: parent = r["parent"]; break
want = {target, parent}
with gzip.open(p, "rt") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] in want or r.get("parent") == parent: sys.stdout.write(line)
PY
```

- 出力 `n8_reader_leaf_2750964.jsonl`（3 行の見込み）を、`muse/coorbital-n8-check-20261212` の `examples/coorbital-n8-check/runs/` に新しいコミットで登録する。監査がこの 3 行から、深い二分と、近くの根との関係を自分の側で確かめる。

## B. N = 9 reader の台帳を監査のスクリプトで読む

台帳 `n9_reader/ledger.jsonl.gz`（SHA-256 `e0e7c8680016e418dce59cda1c408d11741c92e14072a688401d2800136b26e4`、338,499,037 B、6,978,421 行）。スクリプトは 6855e0e と同じ 3 つ（SHA-256 も同じ。照合して記録する）。N = 9 の solver の途中台帳は読まない。

```sh
env --default-signal=INT python3 -I muse_ledger_recheck_stream.py --n 9 --kind reader --ledger <n9_reader/ledger.jsonl.gz> --roots audit_own_roots_n8_n9.json --workdir <空のフォルダ> --out n9_chat_ledger_recheck_reader.txt
env --default-signal=INT python3 -I muse_cutaway_recheck.py --n 9 --kind reader --ledger <n9_reader/ledger.jsonl.gz> --workdir <空のフォルダ> --out n9_chat_cutaway_reader.txt
```

- 2 本の出力の全文、終了コード、スクリプトの sha256sum を、`muse/coorbital-n9-check-20261212` の `examples/coorbital-n9-check/runs/` に新しいコミットで登録する。
- `audit_own_roots_n8_n9.json` は Muse にも Muse の枝にも渡さない。
- A と B は並べて流してよい（A は読むだけ）。

## 合否（監査が判定する）

- N = 9 reader：台帳の読み直しが problems 0。削り落としが problems 0、かつ [C] が 1 / 1。
- どれかが満たされなければ、そのまま報告する。流し直さない。
