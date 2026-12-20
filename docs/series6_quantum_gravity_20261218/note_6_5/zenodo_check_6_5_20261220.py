# Zenodo check of 6-5 (same checks as the 6-4 script; IPv4 only).
# Run: python3 -I -u zenodo_check_6_5_20261220.py
import json, hashlib, urllib.request, zipfile, time, socket
_gai = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [r for r in _gai(*a, **k) if r[0] == socket.AF_INET] or _gai(*a, **k)
UA = {"User-Agent": "GeoEnclosure-check/1.0"}
REC = {
 "6-5": ("25446954", "25446953", [
  ("GeoEnclosure_Experiment_6-5_EN.md", 52319, "a73d73aae6d2d86c4a2229f8109221a02baa85d436adb5e49fa269b6bdd72e12", "e2ef0a25598839d74c6d56b145bd00bd"),
  ("GeoEnclosure_Experiment_6-5_package_v1.0.zip", 6315530, "6f50707fcc41f0a5db3a20ce4b8cb785ff948ab4ff8bf499a31fe6cfd4067a99", "705fae4497f2dd3dd2bbd4c28422c22d"),
  ("GeoEnclosure_Experiment_6-5_figures.zip", 162069, "2c142e60819d31bb7eb4a1f7e1546a0e36b76dd7d9913159ac13d9d9bb96a8cd", "a4cb1ad2b8bc57381a739e8e65e94eb0")]),
}
def opn(url, t=30):
    last = None
    for k in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t)
        except Exception as e:
            last = e; print('      attempt', k + 1, 'failed:', repr(e)[:120]); time.sleep(5 * (k + 1))
    raise last
def inner_sums(fn):
    z = zipfile.ZipFile(fn)
    names = [i.filename for i in z.infolist() if not i.is_dir()]
    sums = sorted([n for n in names if n.endswith("SHA256SUMS.txt")], key=len)[0]
    base = sums[: -len("SHA256SUMS.txt")]
    lines = [l for l in z.read(sums).decode().splitlines() if l.strip()]
    bad = 0
    for l in lines:
        h, p = l.split(None, 1)
        if hashlib.sha256(z.read(base + p.strip())).hexdigest() != h: bad += 1
    return len(names), len(lines), bad
allok = True
for name, (rid, cid, files) in REC.items():
    print(f"== {name}  record {rid}")
    try:
        with opn(f"https://zenodo.org/api/records/{rid}") as r: d = json.load(r)
    except Exception as e:
        print("   API NG:", e); allok = False; continue
    m = d.get("metadata", {})
    print("   title   :", (m.get("title") or "")[:100])
    print("   date    :", m.get("publication_date"), "| version:", m.get("version"), "| type:", (m.get("resource_type") or {}).get("title"))
    print("   doi     :", d.get("doi"), "| concept:", d.get("conceptdoi"))
    print("   license :", m.get("license"), "| keywords:", len(m.get("keywords") or []), "| related:", len(m.get("related_identifiers") or []))
    api = {f.get("key"): f for f in d.get("files", [])}
    for fn, size, sha, md5 in files:
        f = api.get(fn)
        if not f:
            print("   MISSING :", fn); allok = False; continue
        ok = f.get("size") == size and f.get("checksum") == "md5:" + md5
        allok &= ok
        print("   API", "OK" if ok else "NG", ":", fn, f.get("size"), f.get("checksum"))
        url = (f.get("links") or {}).get("self") or f"https://zenodo.org/records/{rid}/files/{fn}?download=1"
        h, h5, n = hashlib.sha256(), hashlib.md5(), 0
        try:
            with opn(url, 120) as r, open(fn, "wb") as out:
                while True:
                    b = r.read(1 << 20)
                    if not b: break
                    h.update(b); h5.update(b); out.write(b); n += len(b)
            ok = n == size and h.hexdigest() == sha and h5.hexdigest() == md5
        except Exception as e:
            print("      download NG:", e); allok = False; continue
        allok &= ok
        print("      download", "OK" if ok else "NG", n, "sha256", h.hexdigest()[:12])
        if ok and fn.endswith("package_v1.0.zip"):
            nf, nl, bad = inner_sums(fn)
            allok &= bad == 0
            print(f"      zip: files {nf}, SHA256SUMS lines {nl}, mismatches {bad}")
    extra = set(api) - {x[0] for x in files}
    if extra: print("   EXTRA   :", sorted(extra)); allok = False
    for doi in (d.get("doi"), d.get("conceptdoi")):
        try:
            with opn("https://doi.org/" + doi) as r: print("   resolve :", doi, "->", r.status, r.geturl())
        except Exception as e:
            print("   resolve :", doi, "NG", e); allok = False
print("ALL OK" if allok else "SOMETHING NG")
