#!/usr/bin/env python3
"""自己試験 117 件が、わざと入れた 12 種類の誤りを全部見つけるかを確かめる（誤りの種類は Codex の査読の mutations.py による）。
使い方：GE_1_1_test_2 フォルダの中（kit/ の隣）に置き、python3 mutation_check_1_1.py
bwrap の中で stdlib だけを使う。使い捨ての写しに誤りを入れる。部品そのものは変えない。"""
import hashlib, os, pathlib, re, shutil, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor
here = pathlib.Path(__file__).resolve().parent; Z = here / "kit/geoenclosure-1.1.0.zip"
WANT = "4b1ec6ec4b6f0e17c2cb8d2c98cd269db95dffab13b6ebd73be536fb7db6d82b"
C = [("group sign", "matrix", "c += S[m][i] * S[k][j]", "c -= S[m][i] * S[k][j]"),
 ("strict positive", "matrix", "return self.margin > 0", "return self.margin >= 0"),
 ("drop later columns", "matrix", "for j in range(i):\n            size =", "for j in range(min(i, 1)):\n            size ="),
 ("break downward rounding", "enclose", 'a // b if direction == "down"', '-(-a // b) if direction == "down"'),
 ("no coarsening of positive point", "enclose", 'return interval(significant(lo, bits, "down"), significant(hi, bits, "up"))', 'return x if lo == hi and lo > 0 else interval(significant(lo, bits, "down"), significant(hi, bits, "up"))'),
 ("swap decimals endpoints", "enclose", 'return decimal(lo, places, "down"), decimal(hi, places, "up")', 'return decimal(hi, places, "down"), decimal(lo, places, "up")'),
 ("ignore all", "check", "selected = None\n", "selected = set()\n"),
 ("omit replay of covers", "check", "ledger.check_cover(h, leaf)", "pass"),
 ("skip CLI backend", "check", "every else (), args.backend)", "every else (), None)"),
 ("reverse division", "expr", 'return _node("div", other, self)', 'return _node("div", self, other)'),
 ("reverse multiplication", "expr", 'return _node("mul", self, other)', 'return _node("mul", other, self)'),
 ("loose range check", "expr", 'require(low <= high, "reversed range")', "pass")]
if hashlib.sha256(Z.read_bytes()).hexdigest() != WANT: sys.exit("kit の部品が候補 2 と違います")
W = pathlib.Path(tempfile.mkdtemp(prefix="GE110_MUTATION_", dir=here))
def job(i):
    d = W / f"m{i:02d}"
    with zipfile.ZipFile(Z) as z: z.extractall(d)
    if i:
        _, mod, a, b = C[i - 1]; p = d / "geoenclosure" / (mod + ".py"); s = p.read_text(encoding="utf-8")
        if s.count(a) != 1: return i, None, f"置き換える所が {s.count(a)} か所"
        p.write_text(s.replace(a, b), encoding="utf-8")
    if "--apply-only" in sys.argv: return i, True, "applied"
    r = subprocess.run(["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--cap-drop", "ALL", "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp", "--bind", str(d), str(d), "--chdir", str(d),
        "--setenv", "PYTHONPATH", str(d), "--setenv", "PYTHONDONTWRITEBYTECODE", "1", "--", sys.executable, "-m", "geoenclosure.selftest", "--backend", "stdlib"], capture_output=True, text=True, timeout=600)
    t = r.stdout + r.stderr; (W / f"m{i:02d}.log").write_text(t, encoding="utf-8")
    if "Ran 117 tests" not in t: return i, None, "117 件が流れていません"
    return i, r.returncode != 0, ", ".join(sorted(set(re.findall(r"^(?:FAIL|ERROR): (\w+)", t, re.M))))
with ThreadPoolExecutor(max(1, min(6, (os.cpu_count() or 2) // 2))) as ex: res = list(ex.map(job, range(len(C) + 1)))
bad = 0
for i, hit, info in res:
    ok = hit is (i > 0) if "--apply-only" not in sys.argv else bool(hit); bad += not ok
    print("OK " if ok else "BAD", i, C[i - 1][0] if i else "(誤りなし。合格するはず)", "|", {True: "見つけた", False: "落ちなかった", None: "実行できず"}[hit], "|", info)
for i in range(len(C) + 1): shutil.rmtree(W / f"m{i:02d}", ignore_errors=True)
print("MUTATIONS", len(C), "PROBLEMS", bad); print("記録:", W); sys.exit(int(bad > 0))
