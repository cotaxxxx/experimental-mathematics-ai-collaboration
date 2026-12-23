# Build the Zenodo files of GeoEnclosure Experiment 7-3 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_7_3.py <repo_docs_dir> <uploads_dir> <component_zip> <ge_license> <out_dir> <date YYYY-MM-DD>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, hashlib, zipfile, pathlib, re
DOCS, UP, COMP, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:6]); DATE = sys.argv[6]
S = DOCS / "series7_stability_width_20261221"; N = S / "note_7_3"; R = S / "result_7_3"
EPOCH = tuple(map(int, DATE.split("-"))) + (0, 0, 0)
sha = lambda b: hashlib.sha256(b).hexdigest()
def want(path, h):
    b = pathlib.Path(path).read_bytes()
    if not sha(b).startswith(h): sys.exit(f"hash mismatch: {path} {sha(b)[:16]} != {h}")
    return b
def note(src, pairs):
    t = pathlib.Path(src).read_text(encoding="utf-8")
    for o, n in pairs:
        if t.count(o) != 1: sys.exit(f"{src}: expected one '{o}'")
        t = t.replace(o, n)
    return t.encode("utf-8")
en = note(N / "CHAT_DRAFT_EXPERIMENT_7_3_NOTE_EN_20261223.md", [("](figure_7_3/map_7_3_en.png)", "](../figure/map_7_3_en.png)"),
    ("2026-12-23 · DAYBREAK · English version (authoritative)", f"{DATE} · DAYBREAK · Version 1.0")])
ja = note(N / "CHAT_DRAFT_EXPERIMENT_7_3_NOTE_JA_20261223.md", [("](figure_7_3/map_7_3_ja.png)", "](../figure/map_7_3_ja.png)"),
    ("2026-12-23 · DAYBREAK · 日本語参考版（正本は英語版）", f"{DATE} · DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])
T = "GeoEnclosure_Experiment_7-3"
F = {"README.md": note(N / "package_7_3/README.md", [("@DATE@", DATE)]), "LICENSE": want(LIC, "2d234e6a"),
     "LICENSE-docs": (N / "package_7_3/LICENSE-docs").read_bytes(), f"note/{T}_EN.md": en, f"note/{T}_JA_reference.md": ja}
for n in ("map_7_3_en.png", "map_7_3_ja.png"): F["figure/" + n] = (R / n).read_bytes()
F["component/geoenclosure-0.6.0.zip"] = want(COMP, "b6ec8fe1")
F["primary/codex_7_3_primary_bundle_v2.zip"] = want(UP / "d2c5b7a9-EXPERIMENT_7_3_PRIMARY_TRIAL_V2_20261223.zip", "5f81b1b6")
F["check/muse_7_3_check_bundle_v2_1.zip"] = want(next(UP.glob("adf9039d-7-3*v2.1.zip")), "363862bf")
F["production/production_primary_7_3_small.zip"] = want(UP / "4d5bec05-production_primary_7_3_small.zip", "62e69d19")
F["production/production_check_7_3_result.zip"] = want(UP / "50922553-production_check_7_3_result1.zip", "c3dc82bf")
F["ledger/ledger.jsonl"] = want(UP / "ledger_1.jsonl", "5ced757d997f6a5a4b48db3ee2c5481ceec67b66863c07c94463d95e86cc0ecc")
seal = (S / "CHAT_SEAL_EXPERIMENT_7_3_20261223.md").read_text(encoding="utf-8")
for p in sorted(R.rglob("*")):
    if not p.is_file() or "__pycache__" in p.parts: continue
    b = p.read_bytes(); rel = p.relative_to(R).as_posix()
    if rel.endswith(".csv") and sha(b) not in seal: print("not in the seal record:", rel, sha(b))
    F["result_7_3/" + rel] = b
for n in ("compare_7_3.py", "observe_7_3.py", "map_7_3.py", "map_7_3_en.py", "run_lowmem_7_3.py"): F[n] = (S / n).read_bytes()
for d in ("ledger_read_7_3", "preview_7_3"):
    for p in sorted((S / d).iterdir()):
        if p.is_file(): F[f"{d}/{p.name}"] = p.read_bytes()
for p in sorted((N / "recompute").iterdir()): F["note_7_3/recompute/" + p.name] = p.read_bytes()
for p in sorted(N.glob("*check*")): F["note_7_3/" + p.name] = p.read_bytes()
for p in sorted(N.glob("REVIEW*")) + sorted(N.glob("CHAT_AUDIT_REVIEW*")): F["review/" + p.name] = p.read_bytes()
A = "audit/series7_stability_width_20261221/"
for p in sorted(S.glob("*7_3*.md")): F[A + p.name] = p.read_bytes()
for p in sorted(N.glob("*.md")):
    if p.name.startswith(("REQUEST", "CHAT_DRAFT", "DRAFT", "BRIEF", "CHANGES")): F[A + "note_7_3/" + p.name] = p.read_bytes()
for p in sorted((DOCS / "seed_mtheory_ds_20261222").glob("*.md")): F["audit/seed_mtheory_ds_20261222/" + p.name] = p.read_bytes()
F["audit/build_package_7_3.py"] = pathlib.Path(__file__).read_bytes()
known = {b"25378300", b"25523451", b"25559898"}
for k in F:
    if k.endswith((".md", ".py", ".txt")):
        for d in set(re.findall(rb"zenodo\.(\d{6,})", F[k])) - known: print("check DOI", d.decode(), "in", k)
        if b"antml" in F[k] or b"<cite" in F[k]: print("citation tag in", k)
F["SHA256SUMS.txt"] = "".join(f"{sha(F[k])}  {k}\n" for k in sorted(F)).encode()
def wz(path, files, top):
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(files):
            zi = zipfile.ZipInfo(top + k, EPOCH); zi.external_attr = 0o644 << 16
            st = k.endswith((".zip", ".png")); zi.compress_type = zipfile.ZIP_STORED if st else zipfile.ZIP_DEFLATED
            z.writestr(zi, files[k], compresslevel=None if st else 9)
OUT.mkdir(parents=True)
(OUT / f"{T}_EN.md").write_bytes(en)
wz(OUT / f"{T}_package_v1.0.zip", F, f"{T}_package_v1.0/")
wz(OUT / f"{T}_figures.zip", {**{k[7:]: F[k] for k in F if k.startswith("figure/")}, "map_7_3.py": F["map_7_3.py"], "map_7_3_en.py": F["map_7_3_en.py"]}, f"{T}_figures/")
(OUT / "PACKAGE_7-3_v1.0_SHA256SUMS.txt").write_bytes(F["SHA256SUMS.txt"])
print(len(F), "files")
