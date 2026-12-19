# Build the Zenodo files of GeoEnclosure Experiment 6-3 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_6_3.py <repo_docs_dir> <uploads_dir> <ge040_zip> <ge_license> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, os, hashlib, zipfile, pathlib

DOCS, UP, GE040, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:6])
S6 = DOCS / "series6_quantum_gravity_20261218"
N = S6 / "note_6_3"
R = S6 / "result_6_3"
EPOCH = (2026, 12, 20, 0, 0, 0)

def sha(b): return hashlib.sha256(b).hexdigest()

def want(path, prefix):
    b = pathlib.Path(path).read_bytes()
    if not sha(b).startswith(prefix):
        sys.exit(f"hash mismatch: {path} {sha(b)[:16]} != {prefix}")
    return b

def published_note(src, pairs):
    t = pathlib.Path(src).read_text(encoding="utf-8")
    for o, n in pairs:
        if t.count(o) != 1: sys.exit(f"{src}: expected one '{o}'")
        t = t.replace(o, n)
    return t.encode("utf-8")

note_en = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_3_NOTE_EN_20261220.md", [
    ("](figure_6_3/figure_6_3_en.png)", "](../figure/figure_6_3_en.png)"),
    ("](figure_6_3/figure_6_3_2_en.png)", "](../figure/figure_6_3_2_en.png)"),
    ("2026-12-20 · DAYBREAK · English version (authoritative)", "2026-12-20 · DAYBREAK · Version 1.0")])
note_ja = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_3_NOTE_JA_20261219.md", [
    ("](figure_6_3/figure_6_3_ja.png)", "](../figure/figure_6_3_ja.png)"),
    ("](figure_6_3/figure_6_3_2_ja.png)", "](../figure/figure_6_3_2_ja.png)"),
    ("2026-12-19 · DAYBREAK · 下書き（chat、日本語。英語版を正本にする予定）", "2026-12-20 · DAYBREAK · 版 1.0（英語版が正本。これは参考訳）")])

F = {}
F["README.md"] = (N / "package_6_3/README.md").read_bytes()
F["LICENSE"] = want(LIC, "2d234e6a")
F["LICENSE-docs"] = (N / "package_6_3/LICENSE-docs").read_bytes()
F["note/GeoEnclosure_Experiment_6-3_EN.md"] = note_en
F["note/GeoEnclosure_Experiment_6-3_JA_reference.md"] = note_ja
for n in ("figure_6_3_en.png", "figure_6_3_ja.png", "figure_6_3_2_en.png", "figure_6_3_2_ja.png", "make_figure_6_3.py", "make_figure_6_3_2.py"):
    F["figure/" + n] = (N / "figure_6_3" / n).read_bytes()
# bundles and component, byte for byte (hashes from the audit records)
F["primary/claude_code_6_3_primary_v1.zip"] = want(UP / "1412bb68-exp63_primary_bundle_20261219.zip", "e20b9a12")
F["primary/geoenclosure-0.4.0.zip"] = want(GE040, "bf9363c2")
F["check/muse_6_3_check_v1.zip"] = want(UP / "9b342199-regular-bh-6-3-check-20261219.zip", "3e72890b")
# primary production run (hashes from RECORD_DIG_EXPERIMENT_6_3_PRODUCTION_HASHES; CLAIMS hashed on receipt)
P = "results/primary_full/"
for m, led, lh, cl, ch in (("main", "bacf2ae4-main_-_ledger.jsonl", "34fa47bf", "20aafebe-main_-_CLAIMS.md", "5e815a82"),
                           ("check", "ee5a6b05-check_-_ledger.jsonl", "61184193", "a2b6f8d7-check_-_CLAIMS.md", "72a6b200"),
                           ("hayward", "feb1183c-hayward_-_ledger.jsonl", "83723236", "4afb30ff-hayward_-_CLAIMS.md", "0720a11d"),
                           ("bardeen", "d998c357-bardeen_-_ledger.jsonl", "0451a582", "13e0c7fd-bardeen_-_CLAIMS.md", "e1b26e68")):
    F[P + m + "/ledger.jsonl"] = want(UP / led, lh)
    F[P + m + "/CLAIMS.md"] = want(UP / cl, ch)
F[P + "run_report.json"] = want(UP / "3871a180-run_report.json", "3587a0d3")
F[P + "run.log"] = want(UP / "7c4772bd-run.log", "b498bd18")
# tables, comparison outputs, answer key
cells = {"primary_main_cells.csv": "25587077", "primary_check_cells.csv": "28e802e8", "primary_hayward_cells.csv": "960a9667",
         "primary_bardeen_cells.csv": "730ec242", "checker_cells_main.csv": "16bed1f5", "checker_cells_check.csv": "4487cfbb",
         "checker_cells_lines_hayward.csv": "baff8e8a", "checker_cells_lines_bardeen.csv": "a6178baf"}
for n, h in cells.items():
    F["results/" + n] = want(R / n, h)
for n in ("compare_main.json", "compare_check.json", "compare_hayward.json", "compare_bardeen.json", "lines_primary.json", "lines_check.json", "stats_6_3.json"):
    F["results/" + n] = (R / n).read_bytes()
K = R / "answer_key"
for n, h in (("SEALED_6_3_answer_keys.zip", "9ca5d898"), ("ANSWER_KEY_6_3_CHECK_PLANE.csv", "0508da6f"),
             ("ANSWER_KEY_6_3_HAYWARD_LINE.csv", "66e7ce03"), ("ANSWER_KEY_6_3_BARDEEN_LINE.csv", "6c7124af"),
             ("KEY_6_3_CRITICAL_VALUES_LOG.txt", "24dd7b7a"), ("make_answer_key_6_3.py", "beeb52b0"), ("float_crosscheck_6_3.py", "7ca41187")):
    F["results/answer_key/" + n] = want(K / n, h)
C = S6 / "chat_checks"
F["chat_checks/compare_6_3.py"] = want(C / "compare_6_3.py", "2cf75abc")
F["chat_checks/stats_6_3.py"] = (C / "stats_6_3.py").read_bytes()
# records
A6 = "audit/series6_quantum_gravity_20261218/"
for p in sorted(S6.glob("*.md")):
    if "6_3" in p.name or p.name.startswith("PLAN_SERIES_6"):
        F[A6 + p.name] = p.read_bytes()
for p in sorted(N.iterdir()):
    if p.is_file() and p.name.startswith(("REVIEW", "REQUEST", "CHAT_DRAFT")):
        F[A6 + "note_6_3/" + p.name] = p.read_bytes()
G = DOCS / "ge_software_1_1_20261219"
for n in ("RECORD_GE_0_4_0_REVIEW_FIXES_20261219.md", "REQUEST_CLAUDE_CODE_REVIEW_GE_0_4_0_20261219.md", "REQUEST_DIG_GE_0_4_0_SELFTEST_20261219.md",
          "REVIEW_CLAUDE_CODE_GE_0_4_0_20261219.txt", "REVIEW_SECOND_GE_0_4_0_20261219.txt"):
    F["audit/ge_software_1_1_20261219/" + n] = (G / n).read_bytes()
F["audit/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md"] = (DOCS / "conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md").read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_6_3.py"] = pathlib.Path(__file__).read_bytes()

sums = "".join(f"{sha(F[k])}  {k}\n" for k in sorted(F)).encode()
F["SHA256SUMS.txt"] = sums

def write_zip(path, files, top):
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(files):
            zi = zipfile.ZipInfo(top + k, EPOCH)
            zi.external_attr = 0o644 << 16
            zi.compress_type = zipfile.ZIP_STORED if k.endswith((".zip", ".png")) else zipfile.ZIP_DEFLATED
            z.writestr(zi, files[k], compresslevel=9 if zi.compress_type == zipfile.ZIP_DEFLATED else None)

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "GeoEnclosure_Experiment_6-3_EN.md").write_bytes(note_en)
write_zip(OUT / "GeoEnclosure_Experiment_6-3_package_v1.0.zip", F, "GeoEnclosure_Experiment_6-3_package_v1.0/")
write_zip(OUT / "GeoEnclosure_Experiment_6-3_figures.zip",
          {n: F["figure/" + n] for n in ("figure_6_3_en.png", "make_figure_6_3.py", "figure_6_3_2_en.png", "make_figure_6_3_2.py")},
          "GeoEnclosure_Experiment_6-3_figures/")
(OUT / "PACKAGE_6-3_v1.0_SHA256SUMS.txt").write_bytes(sums)
for n in sorted(os.listdir(OUT)):
    b = (OUT / n).read_bytes()
    print(f"{len(b):>10}  {sha(b)}  {hashlib.md5(b).hexdigest()}  {n}")
print("files in package:", len(F))
