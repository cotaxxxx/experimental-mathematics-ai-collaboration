#!/usr/bin/env python3
"""研究 PC で GeoEnclosure 0.7.0 の試験を全部流す（監査の台本、2026-12-24）。
使い方：  python3 run_tests_0_7_0.py --rehearse     練習。今ある 0.6.0 で環境だけを確かめる（数分）
          python3 run_tests_0_7_0.py                 本番。0.7.0 を試す
同じフォルダか「ダウンロード」に GE_0_7_0_request.zip を、本番では GE_0_7_0_return.zip も置く。
すべて bwrap の中（ネットワークなし、書けるのは新しい作業フォルダだけ）。何も導入しない。結果は一つの zip。"""
import hashlib, io, json, os, pathlib, shutil, subprocess, sys, tempfile, time, zipfile
from concurrent.futures import ThreadPoolExecutor
REQ = "d0c4ef0665c7e95f8c9b99c96759d264d85155a86b76b2d6a628142ba2e774f7"
sha = lambda b: hashlib.sha256(b).hexdigest(); H = pathlib.Path.home(); here = pathlib.Path(__file__).resolve().parent
rehearse = "--rehearse" in sys.argv[1:]
def stop(m): print("\n止まりました：" + m); sys.exit(2)
def find(stem):
    c = [p for d in dict.fromkeys((here, pathlib.Path.cwd(), H / "Downloads", H / "ダウンロード", H)) if d.is_dir() for p in d.glob(stem + "*.zip")]
    return sorted(c, key=lambda p: p.stat().st_mtime, reverse=True)
if not shutil.which("bwrap"): stop("bwrap がありません。")
r = next((p for p in find("GE_0_7_0_request") if sha(p.read_bytes()) == REQ), None)
if r is None: stop("GE_0_7_0_request.zip（監査が送ったもの）が見つかりません。")
W = pathlib.Path(tempfile.mkdtemp(prefix="GE070_REHEARSE_" if rehearse else "GE070_TEST_", dir=here)); logs = W / "logs"; logs.mkdir()
z = zipfile.ZipFile(r); get = lambda n: z.read("GE_0_7_0_request/" + n)
old = W / "geoenclosure-0.6.0.zip"; old.write_bytes(get("base/geoenclosure-0.6.0.zip"))
for n in ("fuzz_ge_0_7_0.py", "fuzz_ge_0_6_0_cover.py", "fuzz_ge_0_5_0.py", "compat_ge_0_5_0.py"): (W / n).write_bytes(get("tests/" + n))
L = zipfile.ZipFile(io.BytesIO(get("tests/old_ledgers.zip")))
for i in L.infolist():
    p = W / i.filename
    if not p.resolve().is_relative_to(W.resolve()): stop("台帳の zip の名前がおかしい。")
    p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(L.read(i))
if rehearse: G = old
else:
    c = find("GE_0_7_0_return")
    if not c: stop("GE_0_7_0_return.zip が見つかりません。")
    q = zipfile.ZipFile(c[0]); n = [x for x in q.namelist() if x.split("/")[-1] == "geoenclosure-0.7.0.zip"]
    if len(n) != 1: stop("返却の zip の中に geoenclosure-0.7.0.zip が一つだけありません。")
    G = W / "geoenclosure-0.7.0.zip"; G.write_bytes(q.read(n[0])); print("使った返却 zip:", c[0], sha(c[0].read_bytes()))
print("試す部品:", G.name, sha(G.read_bytes()))
def box(py, pkg, args):
    return ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--cap-drop", "ALL", "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp",
            "--bind", str(W), str(W), "--chdir", str(W), "--setenv", "PYTHONPATH", str(pkg), "--setenv", "PYTHONDONTWRITEBYTECODE", "1", "--", str(py), *args]
# Python を探す：3.10 以上。版と、python-flint 0.9.0 の有無で分ける
cand = [shutil.which(x) for x in ("python3.11", "python3.13", "python3")]
for d, sub, _ in os.walk(H):
    if len(pathlib.Path(d).relative_to(H).parts) >= 6: sub[:] = []
    sub[:] = [s for s in sub if s not in ("node_modules", ".git", "site-packages", "__pycache__") and not s.startswith("GE070_")]
    if "pyvenv.cfg" in _ : cand.append(d + "/bin/python"); sub[:] = []
probe = "import sys,importlib.metadata as m\ntry: f=m.version('python-flint')\nexcept Exception: f=''\nprint('%d.%d'%sys.version_info[:2],f)"
env = {}
for p in filter(None, cand):
    if not os.path.exists(p): continue
    try: a = subprocess.run([p, "-I", "-c", probe], capture_output=True, text=True, timeout=20).stdout.split()
    except Exception: continue
    if a and tuple(map(int, a[0].split("."))) >= (3, 10):
        env.setdefault((a[0], "stdlib"), p)
        if a[1:] == ["0.9.0"]: env.setdefault((a[0], "arb"), p)
vs = [v for v in ("3.11", "3.13") if (v, "stdlib") in env] or sorted({v for v, _ in env})[-1:]
runs = [(v, b, env[v, b]) for v in vs for b in ("stdlib", "arb") if (v, b) in env]
for x in runs: print("環境:", *x)
arb = [x for x in runs if x[1] == "arb"]; missing = [f"Python {v}（{b}）" for v in ("3.11", "3.13") for b in ("stdlib", "arb") if (v, b) not in env]
if missing: print("見つからない環境:", "、".join(missing))
jobs = [(f"selftest_{v}_{b}", p, G, ["-m", "geoenclosure.selftest", "--backend", b], "FAILURES 0") for v, b, p in runs]
main = runs[-1] if not arb else arb[-1]; py = main[2]
if not rehearse:
    for b in ("stdlib", "arb") if arb else ("stdlib",):
        for s in "12":
            jobs += [(f"fuzz070_{b}_{s}", py, G, ["fuzz_ge_0_7_0.py", b, s, "2000"], "TOTAL VIOLATIONS+ERRORS 0"),
                     (f"fuzz060_{b}_{s}", py, G, ["fuzz_ge_0_6_0_cover.py", b, s, "300", "fuzz060_out"], "TOTAL VIOLATIONS+ERRORS 0"),
                     (f"fuzz050_{b}_{s}", py, G, ["fuzz_ge_0_5_0.py", b, s, "2000", "fuzz050_out"], "TOTAL VIOLATIONS+ERRORS 0")]
    jobs += [("check_all", py, G, ["-m", "geoenclosure.check", "old_ledgers/6-5/001"], "")]
jobs += [("compat_060", py, old, ["compat_ge_0_5_0.py", "compat_060.json", "old_ledgers"], ""), ] + ([] if rehearse else [("compat_070", py, G, ["compat_ge_0_5_0.py", "compat_070.json", "old_ledgers"], "")])
def run(j):
    name, p, pkg, a, need = j; t = time.time()
    try: c = subprocess.run(box(p, pkg, a), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=7200); out, code = c.stdout, c.returncode
    except subprocess.TimeoutExpired as e: out, code = (e.stdout or b"") + b"\nTIMEOUT 7200 s\n", -1
    (logs / (name + ".log")).write_bytes(out); text = out.decode("utf-8", "replace"); ok = code == 0 and (not need or need in text.splitlines())
    if name.startswith("fuzz070"): ok = ok and "NONTRIVIAL True" in text
    tests = next((x for x in text.splitlines() if x.startswith("Ran ")), "")
    print(("合格  " if ok else "不合格"), name, tests, f"{time.time() - t:.0f} 秒", flush=True)
    return {"job": name, "ok": ok, "exit": code, "tests": tests, "seconds": round(time.time() - t, 1), "command": a, "python": str(p)}
with ThreadPoolExecutor(max(1, min(8, (os.cpu_count() or 2) // 2))) as ex: res = list(ex.map(run, jobs))
same = None
if not rehearse:
    a, b = W / "compat_060.json", W / "compat_070.json"; same = a.is_file() and b.is_file() and a.read_bytes() == b.read_bytes(); print("合格  " if same else "不合格", "古い台帳の読み比べ（0.6.0 と同じ）")
ok = all(x["ok"] for x in res) and same is not False
summary = {"rehearse": rehearse, "package": G.name, "sha256": sha(G.read_bytes()), "ok": ok, "compat_same": same, "missing": missing, "jobs": res}
(W / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
O = here / (W.name + "_result.zip")
with zipfile.ZipFile(O, "w", zipfile.ZIP_DEFLATED) as o:
    for p in sorted(W.rglob("*")):
        if p.is_file() and "old_ledgers" not in p.parts and p.suffix != ".zip": o.write(p, W.name + "/" + p.relative_to(W).as_posix())
print("\n" + ("すべて合格" if ok else "不合格があります。直さず、そのまま送ってください") + ("（練習）" if rehearse else "") + (f"。ただし、ない環境：{'、'.join(missing)}" if missing else "")); print("監査へ送るファイル:", O)
sys.exit(int(not ok))
