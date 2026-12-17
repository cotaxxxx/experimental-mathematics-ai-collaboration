# Zenodo check of 4-3, 5-1, 5-2 (API values, re-download, inner SHA256SUMS, DOI resolve). Run: python3 -I zenodo_check_20261217.py
import json, hashlib, urllib.request, zipfile, time
UA = {"User-Agent": "GeoEnclosure-check/1.0"}
REC = {
 "4-3": ("25281607", "25281606", [
  ("GeoEnclosure_Experiment_4-3_EN.md", 21788, "b1c627ee73968c8b21d54484348f572f7cfe4887a919fe7832462000ebcc7286", "cd06c9ea57ab3ec1642cddeeb7c43303"),
  ("GeoEnclosure_Experiment_4-3_package_v1.0.zip", 4866525, "8e654e1a083815ed4b091f78a26d5f1ff6155e54f7925780d1dd6ede3655173f", "46ecd554b3c80860029f2e0c58a0afcd"),
  ("GeoEnclosure_Experiment_4-3_figure_1.zip", 114683, "9dee9d7b7ae604fa1524252894c63c88da0eb5687be9cb3903cc53179f626444", "7f60c35465cb83f455f47fc644ea4cbd")]),
 "5-1": ("25285312", "25285311", [
  ("GeoEnclosure_Experiment_5-1_EN.md", 27564, "e1a82de665ecc23a4fb54a4d8046ab40fc16f6be456c22ced63555e660b426ef", "2c136f8bc6acc682f8d5e8a2b28c1cff"),
  ("GeoEnclosure_Experiment_5-1_package_v1.0.zip", 227732478, "e814de680de5ec58586c2728376093fc2b824067bc11e2d93d8b2dcc07c47159", "6b103fea44799aeb512f7230e35eb861"),
  ("GeoEnclosure_Experiment_5-1_figure_1.zip", 121248, "0bba0a83cd5777a70fd41f586d8e8cbf7844cd40256ab18dfa1d51acfe6733de", "587da8ce17252fe52832ff5c7810f8fe")]),
 "5-2": ("25306626", "25306625", [
  ("GeoEnclosure_Experiment_5-2_EN.md", 26338, "0fd76fb2d7e44f47f827347f319e25488886b219b3647314414f5dc6681959a7", "0a5a677989bbaedd007bc483bdef95b4"),
  ("GeoEnclosure_Experiment_5-2_package_v1.0.zip", 20047514, "d35aa2e03ee257ea97d21bb84d98699659d042f543abf2f7971c6ef6a1542eaf", "a39c317c36f7636befbaebda8e2277ae"),
  ("GeoEnclosure_Experiment_5-2_figure_1.zip", 137605, "bea9dcfc932341f03423a5cc7f68c54fd647348be92b81dca3c3af30022c70e7", "6655b62e0f5ff8bb6c72340ed4251011")]),
}
def opn(url, t=120):
    last = None
    for k in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t)
        except Exception as e:
            last = e; time.sleep(5 * (k + 1))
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
            with opn(url, 900) as r, open(fn, "wb") as out:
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
