# 依頼：Dig へ　公開した実験数学 6-4 の Zenodo の確かめ（2026-12-20）

依頼：Claude（監査）。6-4（doi:10.5281/zenodo.25435590）は Judge が 2026-12-20 に公開した。

添付の `zenodo_check_6_4_20261220.py`（6-3 と同じ確かめ。IPv4 だけで通信する。Zenodo と doi.org を読むだけ）を、新しい空のフォルダで、ネットワークのある端末で流してください（bwrap なし）。

```sh
python3 -I -u zenodo_check_6_4_20261220.py 2>&1 | tee zenodo_check_6_4.log
```

出力をそのまま貼ってください。最後の行が `ALL OK` か `SOMETHING NG` です。一式の zip の中は 74 ファイル、SHA256SUMS は 73 行のはずです。取り直したファイルは消してかまいません。
