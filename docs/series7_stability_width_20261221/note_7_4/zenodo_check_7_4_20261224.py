# Zenodo check of 7-4, 7-3, 6-5 and 6-4 (same checks as the 7-2 script; IPv4 only). Reads only.
# Run: python3 -I -u zenodo_check_7_4_20261224.py
import json, hashlib, urllib.request, zipfile, time, socket
_gai = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [r for r in _gai(*a, **k) if r[0] == socket.AF_INET] or _gai(*a, **k)
UA = {"User-Agent": "GeoEnclosure-check/1.0"}
REC = {
 "7-4": ("25598704", "25598703", [
  ("GeoEnclosure_Experiment_7-4_EN.md", 12139, "9eca281c98e481b5c529f8b14f9c3a2200f95d9093d1e1df92ed032e9a3c1f13", "31664d1c93debf16d6cbf9fecd69f2d6"),
  ("GeoEnclosure_Experiment_7-4_package_v1.0.zip", 10742267, "17199c49493f3ff7a4224708fd41e8a740569a0b9b64347953c385a4aeb2932d", "41b676f3007824439f34bdedcd694e85"),
  ("GeoEnclosure_Experiment_7-4_figures.zip", 195717, "c3021dcfb5cba422b504489c78c2d37d877e1c781544856bd06b6730257ab46f", "3857833f934e91fb5253b8c6516648b6")]),
 "7-3": ("25596484", "25596483", [
  ("GeoEnclosure_Experiment_7-3_EN.md", 27731, "b5a5232600cdccf00be0da59b9066830b8e177a7b51986a241d9853bbffc5b35", "0f8eba21db3d41c967cca456c6b6dbe9"),
  ("GeoEnclosure_Experiment_7-3_package_v1.0.zip", 79401069, "49f6acae13b12b592b8a3b066e95e3442668e6370733d0100101e47b1d87b512", "235f4e83d136cdfd674230b000ce5fd8"),
  ("GeoEnclosure_Experiment_7-3_figures.zip", 277208, "a7c4131890a7eeb9f839f27685aa905b1dc953338810bece5655caad6765de03", "a160f9985cb7195dacd06a01e60dfd70")]),
 "6-5": ("25446954", "25446953", [
  ("GeoEnclosure_Experiment_6-5_EN.md", 52319, "a73d73aae6d2d86c4a2229f8109221a02baa85d436adb5e49fa269b6bdd72e12", "e2ef0a25598839d74c6d56b145bd00bd"),
  ("GeoEnclosure_Experiment_6-5_package_v1.0.zip", 6315530, "6f50707fcc41f0a5db3a20ce4b8cb785ff948ab4ff8bf499a31fe6cfd4067a99", "705fae4497f2dd3dd2bbd4c28422c22d"),
  ("GeoEnclosure_Experiment_6-5_figures.zip", 162069, "2c142e60819d31bb7eb4a1f7e1546a0e36b76dd7d9913159ac13d9d9bb96a8cd", "a4cb1ad2b8bc57381a739e8e65e94eb0")]),
 "6-4": ("25435590", "25435589", [
  ("GeoEnclosure_Experiment_6-4_EN.md", 41345, "3055d35127ac3c968e1582b47963b1f43150d1ff900abff928c898b8e7aab678", "a7ee744efac6f3ff4c58325c34740cf9"),
  ("GeoEnclosure_Experiment_6-4_package_v1.0.zip", 3093494, "70f11bec2a7149f03f1e98d25a4b386effc725e7a01c8853863912159980b429", "2bf2e473213ceebb055dcdfc055beb93"),
  ("GeoEnclosure_Experiment_6-4_figures.zip", 335690, "2e31a5f5b6cc864a70cc9e4c51684a5e8d33e93d03b500f84bd9f41655d3aaf7", "62d73735829a1a313c72a888d19772b5")]),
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
raise SystemExit(0 if allok else 1)
