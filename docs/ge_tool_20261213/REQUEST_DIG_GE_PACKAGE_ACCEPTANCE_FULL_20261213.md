# 依頼書：Dig 宛　GeoEnclosure 部品 v0.1 合格の題の本番（一度だけ）

- 日付：2026-12-13。承認：Judge「承認」（ボタン、19:1x JST）。
- 対象：GeoEnclosure の枝 `astra/ge-package-v0-1-20261213` @ `e59e5f13070daeb7f2455f343a3d1f5e93272d37`。
- 監査：`docs/ge_tool_20261213/CHAT_AUDIT_ASTRA_GE_PACKAGE_STAGE3_4_20261213.md`。
- 環境：前回の作業フォルダ `~/ge_pkg_check_20261213` の `flintlib`（python-flint 0.9.0、FLINT 3.6.0）とシステムの Python 3.14.4。新しく入れるものはない。
- 結果の置き場所：GeoEnclosure の新しい枝 `dig/ge-package-v0-1-acceptance-20261213`。e59e5f1 から切り、`package/evidence/acceptance_full/` だけを足す。ほかの枝と main には push しない。force-push もしない。

## 手順

```bash
set -eu
W=~/ge_pkg_check_20261213; cd "$W"
git -C src fetch --quiet origin astra/ge-package-v0-1-20261213
git -C src checkout --quiet e59e5f13070daeb7f2455f343a3d1f5e93272d37
git -C src status --short | head          # 何も出ないこと（作業フォルダが汚れていない）
cd src/package
sha256sum acceptance/lagrange/headers.jsonl acceptance/truss_2_1/headers.jsonl
PYTHONPATH="$W/flintlib:$PWD" /usr/bin/python3 -B - <<'EOF'
from functools import partial
from hashlib import sha256
from pathlib import Path
from time import perf_counter_ns
import csv, platform, flint
from geoenclosure import check, cover, ledger
from acceptance.lagrange import problem as lagrange
from acceptance.truss_2_1 import problem as truss

print("python", platform.python_version(), "python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)
out = Path("evidence/acceptance_full")
collections = [
    (lagrange, "39b84b8cf2d410573d3acc80652027d22d2959c4b048f4dfdb940057ef1e5d6a"),
    (truss, "889fbd0cbcbb42db209a267024cd42ecebef6dbfe5a5619fa4d7801434dad0a0"),
]
jobs = []
for module, digest in collections:
    registered = Path(module.__file__).with_name("headers.jsonl").read_bytes()
    definitions = list(module.cases())
    if (sha256(registered).hexdigest() != digest or
            registered != b"".join(ledger.header_bytes(h) for _, h in definitions)):
        raise ValueError("registration mismatch")
    for name, header in definitions:
        if not name.endswith("-full"):
            continue
        classify = module.classify
        if module is truss:
            classify = partial(classify, region=int(name[1]))
        jobs.append((name, header, classify))
print("jobs", [j[0] for j in jobs])
assert [j[0] for j in jobs] == ["arb-full", "stdlib-full", "r1-full", "r2-full"]

out.mkdir(parents=True)
with (out / "measurements.csv").open("x", newline="", encoding="utf-8") as f:
    rows = csv.writer(f, lineterminator="\n")
    rows.writerow(["case", "calls", "leaves", "claimed", "excluded", "undecided",
                   "run_ns", "replay_ns", "matches", "ledger_sha256"])
    for name, header, classify in jobs:
        directory = out / name
        start = perf_counter_ns()
        s = cover.run(header, classify, out=directory)
        middle = perf_counter_ns()
        r = check.verify(directory, leaves=range(s.total.leaves), backend=header.backend)
        end = perf_counter_ns()
        if (directory / "ledger.jsonl").read_bytes().splitlines(True)[0] != ledger.header_bytes(header):
            raise ValueError("output header differs from registration")
        if r.summary != s:
            raise ValueError("summary mismatch")
        matches = sum(len(v) for v in r.replay.values() if v != "NOT_EVALUATED")
        rows.writerow([name, s.calls, s.total.leaves, s.claimed.leaves, s.excluded.leaves,
                       s.undecided.leaves, middle-start, end-middle, matches, s.ledger_sha256])
        f.flush()
        print(name, "calls", s.calls, "leaves", s.total.leaves, "claimed", s.claimed.leaves,
              "excluded", s.excluded.leaves, "undecided", s.undecided.leaves,
              "run_s", round((middle-start)/1e9, 2), "replay_s", round((end-middle)/1e9, 2))
EOF
cat evidence/acceptance_full/*/CLAIMS.md
sha256sum evidence/acceptance_full/*/ledger.jsonl evidence/acceptance_full/*/CLAIMS.md evidence/acceptance_full/measurements.csv
```

続いて、結果だけを新しい枝に commit して push する。

```bash
cd "$W/src"
git checkout --quiet -b dig/ge-package-v0-1-acceptance-20261213
git add package/evidence/acceptance_full
git -c user.name=Dig -c user.email=dig@daybreak.local commit --quiet -m "Acceptance full runs (research PC, once): Example 1 arb/stdlib, 2-1 r1/r2 arb"
git push --quiet origin dig/ge-package-v0-1-acceptance-20261213
git rev-parse HEAD
```

## 止まる条件

- 頭書きの登録のハッシュが合わない（registration mismatch）。
- 作業フォルダが汚れている。
- 例外で止まった。`.partial` のファイルが残る。
- 包み直しで不一致が出た（CheckError）。

どの場合も、その時点で止め、出力をそのまま報告する。一度止まったら、再実行は Judge の承認の後にする。

## 報告

- 四つの事例それぞれの判定回数、葉、主張、除外、未決、時間
- 四つの `CLAIMS.md` の全文
- SHA-256 の一覧
- push した commit
- python と FLINT の版、開始と終了の時刻

公開の結果との突き合わせは監査（chat）が行う。Dig は行わない。

## 追記：作業フォルダの未追跡ファイルで止まった件（19:3x JST）と Judge の裁定

- Dig の報告：`git status --short` に `?? package/dist/` が出た。段 2 の確認で組み立て直した配布物である。本番は 0 回。
- Judge 裁定（ボタン、Dig の案、chat の推奨どおり）：`mv "$W/src/package/dist" "$W/stage2_dist"` で git の外へ移す。作業フォルダが空の状態（`git status --short` が何も出さない）を確かめてから、本番を一度だけ行う。ほかの手順は変えない。
