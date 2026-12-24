"""Inspect the supplied pair without modifying it."""

import hashlib
import platform
import subprocess
import sys
import zipfile
from pathlib import Path

print(platform.platform(), sys.version)
for line in Path("SHA256SUMS.txt").read_text().splitlines():
    hexdigest, file = line.split(maxsplit=1)
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest() == hexdigest
    print("OK", hexdigest, file)


def files(vers):
    with zipfile.ZipFile("geoenclosure-" + vers + ".zip") as z:
        assert len(z.namelist()) == len(set(z.namelist()))
        return {n: z.read(n) for n in z.namelist()}


a, b = files("0.6.0"), files("1.1.0")
print("old", len(a), "new", len(b), "same", sum(a.get(k) == v for k, v in b.items()))
for k in sorted(set(a) | set(b)):
    if a.get(k) != b.get(k):
        print("changed" if k in a else "added", k)
assert (
    a["prereg/v060_selftests.jsonl"].replace(b"0.6.0", b"1.1.0")
    == b["prereg/v110_selftests.jsonl"]
)
print("prereg versions OK")


def norm(data):
    return [r for r in data.splitlines() if not r.startswith((b"diff -ruN ", b"--- ", b"+++ "))]


r = subprocess.run(["diff", "-ruN", "v060", "v110"], stdout=subprocess.PIPE)
assert r.returncode == 1
assert norm(r.stdout) == norm(Path("geoenclosure-1.1.0-vs-0.6.0.diff").read_bytes())
print("diff hunks identical ignoring filenames and timestamps")
