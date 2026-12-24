# Build the Zenodo files of GeoEnclosure Experiment 7-4 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_7_4.py <repo_docs_dir> <production_dir> <ge_license> <out_dir> <date YYYY-MM-DD> <DOI of 7-3>
# Never runs bundle code. The ledger and tables are checked against the SHA-256 recorded in the seal record.
import sys, hashlib, zipfile, pathlib, re
DOCS, PROD, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:5]); DATE, DOI = sys.argv[5:7]
if not re.fullmatch(r"10\.5281/zenodo\.\d+", DOI): sys.exit("DOI of 7-3: 10.5281/zenodo.NNN")
S = DOCS / "series7_stability_width_20261221"; N = S / "note_7_4"; R = S / "result_7_4"
EPOCH = tuple(map(int, DATE.split("-"))) + (0, 0, 0); T = "GeoEnclosure_Experiment_7-4"
sha = lambda b: hashlib.sha256(b).hexdigest()
def note(src, pairs):
    t = pathlib.Path(src).read_text(encoding="utf-8")
    for o, n in pairs:
        if t.count(o) != 1: sys.exit(f"{src}: expected one '{o}'")
        t = t.replace(o, n)
    return t.encode("utf-8")
PH = "doi:【7-3 の公開のあとに入れる】"
en = note(N / "CHAT_DRAFT_EXPERIMENT_7_4_NOTE_EN_20261224.md", [("](figure_7_4/fig_7_4_en.png)", "](../figure/fig_7_4_en.png)"), (PH, "doi:" + DOI),
    ("2026-12-24 · DAYBREAK · English version (authoritative)", f"{DATE} · DAYBREAK · Version 1.0")])
ja = note(N / "CHAT_DRAFT_EXPERIMENT_7_4_NOTE_JA_20261224.md", [("](figure_7_4/fig_7_4_ja.png)", "](../figure/fig_7_4_ja.png)"), (PH, "doi:" + DOI),
    ("2026-12-24 · DAYBREAK · 日本語参考版（正本は英語版）", f"{DATE} · DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])
F = {"README.md": note(N / "package_7_4/README.md", [("@DATE@", DATE), ("@DOI73@", DOI)]), "LICENSE": LIC.read_bytes(),
     "LICENSE-docs": (N / "package_7_4/LICENSE-docs").read_bytes(), f"note/{T}_EN.md": en, f"note/{T}_JA_reference.md": ja}
if not sha(F["LICENSE"]).startswith("2d234e6a"): sys.exit("licence")
for n in ("fig_7_4_en.png", "fig_7_4_ja.png"): F["figure/" + n] = (N / "figure_7_4" / n).read_bytes()
led = (PROD / "ledger_primary.jsonl").read_bytes()
if not (sha(led).startswith("a97f39d8") and sha(led).endswith("f0ca")): sys.exit("ledger")
F["ledger/ledger_primary.jsonl"] = led
for p in sorted(PROD.rglob("*")):
    r = p.relative_to(PROD).as_posix()
    if p.is_file() and (r.startswith(("logs/", "compare/")) or r in ("replay_primary.log", "SHA256SUMS.txt")): F["production/" + r] = p.read_bytes()
for n in ("cells_primary.csv", "points.csv"):
    if (PROD / n).read_bytes() != (R / "primary" / n).read_bytes(): sys.exit(n)
if (PROD / "cells_check.csv").read_bytes() != (R / "check/cells_check.csv").read_bytes(): sys.exit("cells_check")
def tree(d, top):
    for p in sorted(d.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts: F[top + "/" + p.relative_to(d).as_posix()] = p.read_bytes()
for d in ("result_7_4", "drivers_7_4", "preview_7_4_test"): tree(S / d, d)
F["result_7_3/primary/cells_main.csv"] = (S / "result_7_3/primary/cells_main.csv").read_bytes()
for n in ("compare_7_4.py", "fig_7_4.py", "ledger_read_7_3/read_ledger_7_3.py", "ledger_read_7_3/read_ledger_7_4.py"): F[n] = (S / n).read_bytes()
for p in sorted(N.glob("*check*")): F["note_7_4/" + p.name] = p.read_bytes()
for p in sorted(N.glob("REVIEW*")) + sorted(N.glob("CHAT_AUDIT_REVIEW*")): F["review/" + p.name] = p.read_bytes()
A = "audit/series7_stability_width_20261221/"
for p in sorted(S.glob("*7_4*.md")): F[A + p.name] = p.read_bytes()
for p in sorted(N.glob("*.md")):
    if p.name.startswith(("REQUEST", "CHAT_DRAFT", "MEMO")): F[A + "note_7_4/" + p.name] = p.read_bytes()
F["audit/build_package_7_4.py"] = pathlib.Path(__file__).read_bytes()
known = {b"25378300", b"25523451", b"25559898", DOI.split(".")[-1].encode()}
for k in F:
    if k.endswith((".md", ".py", ".txt", ".log")):
        for d in set(re.findall(rb"zenodo\.(\d{6,})", F[k])) - known: print("check DOI", d.decode(), "in", k)
        if k.split("/")[-1] != "build_package_7_4.py" and (b"antml" in F[k] or b"<cite" in F[k]): print("citation tag in", k)
F["SHA256SUMS.txt"] = "".join(f"{sha(F[k])}  {k}\n" for k in sorted(F)).encode()
def wz(path, files, top):
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(files):
            zi = zipfile.ZipInfo(top + k, EPOCH); zi.external_attr = 0o644 << 16; st = k.endswith(".png")
            zi.compress_type = zipfile.ZIP_STORED if st else zipfile.ZIP_DEFLATED
            z.writestr(zi, files[k], compresslevel=None if st else 9)
OUT.mkdir(parents=True)
(OUT / f"{T}_EN.md").write_bytes(en)
wz(OUT / f"{T}_package_v1.0.zip", F, f"{T}_package_v1.0/")
wz(OUT / f"{T}_figures.zip", {k.split("/")[-1]: F[k] for k in F if k.startswith("figure/") or k == "fig_7_4.py"}, f"{T}_figures/")
(OUT / "PACKAGE_7-4_v1.0_SHA256SUMS.txt").write_bytes(F["SHA256SUMS.txt"])
print(len(F), "files")
