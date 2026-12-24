"""Run every example of the guide and compare what it prints (audit's script). usage: python run_guide_examples.py GUIDE.md WORKDIR
Each ```python block runs as its own program; a ```sh block that starts with "python -m geoenclosure.check" runs as written.
The ```text block that follows gives the expected standard output; a line holding … matches any line with the same beginning."""
import pathlib, re, subprocess, sys
text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"); W = pathlib.Path(sys.argv[2]); W.mkdir(parents=True)
blocks = re.findall(r"^```(python|sh|text)\n(.*?)^```$", text, re.M | re.S); bad = n = 0
for i, (kind, body) in enumerate(blocks):
    if kind == "python": cmd = [sys.executable, "-c", body]
    elif kind == "sh" and body.startswith("python -m geoenclosure.check"): cmd = [sys.executable] + body.split()[1:]
    else: continue
    want = blocks[i + 1][1].splitlines() if i + 1 < len(blocks) and blocks[i + 1][0] == "text" else None
    r = subprocess.run(cmd, cwd=W, capture_output=True, text=True, encoding="utf-8"); got = r.stdout.splitlines(); n += 1
    ok = r.returncode == 0 and want is not None and len(got) == len(want) and all(g.startswith(w.split("…")[0]) if "…" in w else g == w for g, w in zip(got, want))
    print("OK " if ok else "BAD", "example", n, kind)
    if not ok: bad += 1; print("--- got\n" + r.stdout + "--- want\n" + "\n".join(want or ["(none)"]) + "\n--- stderr\n" + r.stderr[-3000:])
print("EXAMPLES", n, "FAILURES", bad); sys.exit(int(bad > 0 or n == 0))
