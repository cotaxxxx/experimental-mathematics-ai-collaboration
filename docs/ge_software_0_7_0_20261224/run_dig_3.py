"""Third run on the research PC: the examples of both guides with the release zip, then the Zenodo check. Standard library only.
usage: python3 run_dig_3.py        (inside the unpacked folder; writes GE_1_1_dig_3_result.zip next to it)
It goes on after a failure, changes nothing outside this folder, and prints one line per job."""
import hashlib, os, pathlib, platform, subprocess, sys, time, zipfile
H = pathlib.Path(__file__).resolve().parent; R = H / "result"; R.mkdir()
bad = []; lines = []
def say(s):
    print(s, flush=True); lines.append(s)
def job(name, cmd, cwd, env=None, limit=3600):
    t = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=limit); rc, out = p.returncode, p.stdout
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", e.stdout or b""
    (R / (name + ".log")).write_bytes(out)
    if rc != 0: bad.append(name)
    last = out.decode("utf-8", "replace").strip().splitlines()[-1:] or [""]
    say(f"{'OK ' if rc == 0 else 'BAD'} {name}  exit {rc}  {time.time() - t:.0f} s  {last[0][:150]}")
say(f"start {time.strftime('%Y-%m-%d %H:%M:%S')}  Python {platform.python_version()}  {platform.platform()}")
for l in (H / "SHA256SUMS.txt").read_text().splitlines():
    h, f = l.split("  ", 1)
    if hashlib.sha256((H / f).read_bytes()).hexdigest() != h: say("BAD sha256 " + f); sys.exit(2)
say("OK  sha256 of the files in this folder")
env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
env.update(PYTHONPATH=str(H / "geoenclosure-1.1.0.zip"), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
for lang in ("EN", "JA"):
    job(f"guide_{lang}", [sys.executable, "run_guide_examples.py", f"GeoEnclosure_software_1.1_Guide_{lang}.md", str(H / f"work_{lang}")], H, env)
D = H / "download"; D.mkdir()
job("zenodo", [sys.executable, "-I", "-u", str(H / "zenodo_check_7_4_20261224.py")], D, None, 7200)
say(f"end {time.strftime('%Y-%m-%d %H:%M:%S')}")
say("ALL PASS" if not bad else "FAILED: " + ", ".join(bad))
(R / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out = H.parent / "GE_1_1_dig_3_result.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(R.iterdir()): z.write(p, "result/" + p.name)
print("RESULT", out, hashlib.sha256(out.read_bytes()).hexdigest()); sys.exit(bool(bad))
