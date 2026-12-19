# Zenodo check of 6-1 and 6-2, v2 (same checks as v1; IPv4 only, shorter API timeout, prints each failed attempt).
# Run: python3 -I -u zenodo_check_6_1_6_2_v2_20261220.py
import json, hashlib, urllib.request, zipfile, time, socket
_gai = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [r for r in _gai(*a, **k) if r[0] == socket.AF_INET] or _gai(*a, **k)
UA = {"User-Agent": "GeoEnclosure-check/1.0"}
REC = {
 "6-1": ("25415507", "25415506", [
  ("GeoEnclosure_Experiment_6-1_EN.md", 27045, "620776cab10ae1251a52fe76226128ff99a1fb5ccbdf28b4c02674f9767b2d59", "f50a9ee0d8ae394d4dbb0caf0c5ea90a"),
  ("GeoEnclosure_Experiment_6-1_package_v1.0.zip", 1135029, "0b43f5546df26a7a068517750cfbb348babb80f2f103c95bf8e864c9671454bf", "a815780ef31d461d19e60b399243e480"),
  ("GeoEnclosure_Experiment_6-1_figure_1.zip", 77092, "490db742c30e39f7d2645b7876f046ad0ecc71fd606a0f380db1624c8307c1de", "19af87e6aab2a3a58057d6c7a513b611")]),
 "6-2": ("25416800", "25416799", [
  ("GeoEnclosure_Experiment_6-2_EN.md", 33134, "1d1d160408f7813ad00a46e410405ae7668b3ae79de904c3a59198ad9d9311ff", "5731c5752504827473468ee989d02da7"),
  ("GeoEnclosure_Experiment_6-2_package_v1.0.zip", 1425536, "3eb03c0f8a638c8fdbe2a78b70ded5967b4a627022a174542574db52c67adf4e", "daa945372bc6fe43d5c1b9a92acbe559"),
  ("GeoEnclosure_Experiment_6-2_figure_1.zip", 138431, "8a5bbbff0da61cfa3f2a7a27ad9b5c1fd2e51b1fec940991be3b31a712a1d6ac", "51e5e9b061bfd8f1194083daa93e05a4")]),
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
