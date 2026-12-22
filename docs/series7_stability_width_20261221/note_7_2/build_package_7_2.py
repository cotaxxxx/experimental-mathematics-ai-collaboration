# Build the Zenodo files of GeoEnclosure Experiment 7-2 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_7_2.py <repo_docs_dir> <uploads_dir> <component_zip> <ge_license> <out_dir> <date YYYY-MM-DD>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, hashlib, zipfile, pathlib, re
DOCS, UP, COMP, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:6]); DATE = sys.argv[6]
S = DOCS / "series7_stability_width_20261221"; N = S / "note_7_2"; R = S / "result_7_2"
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
en = note(N / "CHAT_DRAFT_EXPERIMENT_7_2_NOTE_EN_20261223.md", [("](figure_7_2/figure_7_2_en.png)", "](../figure/figure_7_2_en.png)"),
    ("2026-12-23 · DAYBREAK · English version (authoritative)", f"{DATE} · DAYBREAK · Version 1.0")])
ja = note(N / "CHAT_DRAFT_EXPERIMENT_7_2_NOTE_JA_20261222.md", [("](figure_7_2/figure_7_2_ja.png)", "](../figure/figure_7_2_ja.png)"),
    ("2026-12-22 · DAYBREAK · 日本語版（参考訳。正本は英語版）", f"{DATE} · DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])
F = {"README.md": note(N / "package_7_2/README.md", [("@DATE@", DATE)]), "LICENSE": want(LIC, "2d234e6a"),
     "LICENSE-docs": want(N / "package_7_2/LICENSE-docs", "564b8e06"),
     "note/GeoEnclosure_Experiment_7-2_EN.md": en, "note/GeoEnclosure_Experiment_7-2_JA_reference.md": ja}
for n in ("figure_7_2_en.png", "figure_7_2_ja.png", "make_figure_7_2.py", "curves_7_2.py"): F["figure/" + n] = (N / "figure_7_2" / n).read_bytes()
F["component/geoenclosure-0.6.0.zip"] = want(COMP, "b6ec8fe1")
F["primary/codex_7_2_primary_bundle.zip"] = want(UP / "91379e79-EXPERIMENT_7_2_PRIMARY_TRIAL_20261222.zip", "f3ca13a2")
F["check/muse_7_2_check_bundle.zip"] = want(UP / "ef9e1dd1-experiment-7-2-check-20261222.zip", "b5e6d630")
F["results/primary_full/production_primary_7_2_result.zip"] = want(UP / "production_primary_7_2_result.zip", "e3ef94e5")
seal = (S / "CHAT_SEAL_EXPERIMENT_7_2_20261222.md").read_text(encoding="utf-8"); design = (S / "DESIGN_EXPERIMENT_7_2_20261222.md").read_text(encoding="utf-8")
for p in sorted(R.rglob("*")):
    if not p.is_file() or "__pycache__" in p.parts: continue
    b = p.read_bytes(); rel = p.relative_to(R).as_posix()
    if "/" in rel and p.name != "preview_7_2.py" and sha(b) not in seal and sha(b) not in design: sys.exit(f"not in the seal record: {rel}")
    F["results/" + rel] = b
for p in sorted(N.glob("REVIEW*")) + sorted(N.glob("CHAT_AUDIT_REVIEW*")): F["review/" + p.name] = p.read_bytes()
for p in sorted(N.glob("chat_check_*")) + sorted(S.glob("chat_check_*_7_2.py")): F["chat_checks/" + p.name] = p.read_bytes()
A = "audit/series7_stability_width_20261221/"
for p in sorted(S.glob("*7_2*.md")): F[A + p.name] = p.read_bytes()
for p in sorted(N.glob("*.md")):
    if p.name.startswith(("REQUEST", "CHAT_DRAFT", "CHAT_AUDIT_PERPLEXITY")): F[A + "note_7_2/" + p.name] = p.read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_7_2.py"] = pathlib.Path(__file__).read_bytes()
known = {b"25378300", b"25446954", b"25523451", b"25415507", b"25486443"}
for k in F:
    if k.endswith((".md", ".py", ".txt")):
        for d in set(re.findall(rb"zenodo\.(\d{6,})", F[k])) - known: print("check DOI", d, "in", k)
F["SHA256SUMS.txt"] = "".join(f"{sha(F[k])}  {k}\n" for k in sorted(F)).encode()
def wz(path, files, top):
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(files):
            zi = zipfile.ZipInfo(top + k, EPOCH); zi.external_attr = 0o644 << 16
            st = k.endswith((".zip", ".png")); zi.compress_type = zipfile.ZIP_STORED if st else zipfile.ZIP_DEFLATED
            z.writestr(zi, files[k], compresslevel=None if st else 9)
OUT.mkdir(parents=True); T = "GeoEnclosure_Experiment_7-2"
(OUT / f"{T}_EN.md").write_bytes(en)
wz(OUT / f"{T}_package_v1.0.zip", F, f"{T}_package_v1.0/")
wz(OUT / f"{T}_figures.zip", {k[7:]: F[k] for k in F if k.startswith("figure/")}, f"{T}_figures/")
(OUT / "PACKAGE_7-2_v1.0_SHA256SUMS.txt").write_bytes(F["SHA256SUMS.txt"])
print(len(F), "files")
