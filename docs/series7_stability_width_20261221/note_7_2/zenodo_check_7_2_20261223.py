# Zenodo check of 7-2, 7-1 and 6-6 (same checks as the 6-6 script; IPv4 only).
# 7-1 is looked up by its concept number; Zenodo redirects to the published version.
# Run: python3 -I -u zenodo_check_7_2_20261223.py
import json, hashlib, urllib.request, zipfile, time, socket
_gai = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [r for r in _gai(*a, **k) if r[0] == socket.AF_INET] or _gai(*a, **k)
UA = {"User-Agent": "GeoEnclosure-check/1.0"}
REC = {
 "7-2": ("25559899", "25559898", [
  ("GeoEnclosure_Experiment_7-2_EN.md", 34039, "1e31ee3827e27ed03776e55ebfbf269b80d95f0604e3550dcdd403e1ffcfe2d1", "b1fda7e1be792bbf9c06b2e5b909f777"),
  ("GeoEnclosure_Experiment_7-2_package_v1.0.zip", 75618959, "7346a687d803314a92df2c00f65c8c18e211c4c0647c8a547d6b4a4907a560f4", "637941ee145d084b8716aab4c09b021d"),
  ("GeoEnclosure_Experiment_7-2_figures.zip", 441941, "e71777b924a490b3704a8588d336c6610e546c47a20d55a5e7a02f5039ee907a", "6d245429b05e0c2bb790391033bfbcc7")]),
 "7-1": ("25523451", "25523451", [
  ("GeoEnclosure_Experiment_7-1_EN.md", 36048, "3759bae680bdb284bc3c14832e40861639e309343a4e51b4a6488aa17bea2ff6", "180e1146c1592551672072c62cbc5fc8"),
  ("GeoEnclosure_Experiment_7-1_package_v1.0.zip", 2661290, "8364d3fc1314511c0b7ca7acbe764b46599950af1e4ee02f05038f09b7ed0090", "c9636a8a18ca04f9ab1ed44803d4129a"),
  ("GeoEnclosure_Experiment_7-1_figures.zip", 483934, "c9ea83ba3554846e0bc38c632f00fbbfdbca98c7521d2206e84dc60ff53cf7bd", "d268e466fe4e0ec0777132fed39d699a")]),
 "6-6": ("25486443", "25486442", [
  ("GeoEnclosure_Experiment_6-6_EN.md", 36019, "22efee04efeb2888d1fe179b3bbe43334aa5f82e295a95043941707299895f6f", "61ecb3deb117cc3b9f698ac779d84cae"),
  ("GeoEnclosure_Experiment_6-6_package_v1.0.zip", 5579245, "24cb1dd55a203b38d4e8e87312d3872f60c85ba2ddd2add415b6d6a5f20ca9d7", "27e47d361a5d88f37e479ed68b36cdeb"),
  ("GeoEnclosure_Experiment_6-6_figures.zip", 244500, "5bb6a236e35ed1328b2bbdc8a8fef767c8a41440faeb1c738c5fa4d32e03c759", "28eff0f838c9fa4f5d5135e0f38cce31")]),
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
    if d.get("conceptdoi") != "10.5281/zenodo." + cid: print("   CONCEPT NG"); allok = False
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
