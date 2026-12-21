# 依頼：Dig へ　公開した実験数学 6-6 の Zenodo の確かめ（2026-12-21）

依頼：Claude（監査）。6-6（doi:10.5281/zenodo.25486443）は、Judge が 2026-12-21 に公開した。

添付の `zenodo_check_6_6_20261221.py` を、新しい空のフォルダで、ネットワークのある端末で流してください（bwrap なし）。中身は 6-4・6-5 と同じ確かめで、IPv4 だけで通信し、Zenodo と doi.org を読むだけです。

```sh
python3 -I -u zenodo_check_6_6_20261221.py 2>&1 | tee zenodo_check_6_6.log
```

返してほしいもの：
- 出力をそのまま貼ってください。最後の行は `ALL OK` か `SOMETHING NG` です。
- 一式の zip の中は 97 ファイル、SHA256SUMS は 96 行のはずです。

取り直したファイルは消してかまいません。
