# Build the Zenodo files of GeoEnclosure Experiment 6-4 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_6_4.py <repo_docs_dir> <uploads_dir> <ge040_zip> <ge_license> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, os, hashlib, zipfile, pathlib

DOCS, UP, GE040, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:6])
S6 = DOCS / "series6_quantum_gravity_20261218"
N = S6 / "note_6_4"
R = S6 / "result_6_4"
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

note_en = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_4_NOTE_EN_20261220.md", [
    ("](figure_6_4/figure_6_4_en.png)", "](../figure/figure_6_4_en.png)"),
    ("](figure_6_4/figure_6_4_2_en.png)", "](../figure/figure_6_4_2_en.png)"),
    ("2026-12-20 · DAYBREAK · English version (authoritative)", "2026-12-20 · DAYBREAK · Version 1.0")])
note_ja = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_4_NOTE_JA_20261220.md", [
    ("](figure_6_4/figure_6_4_ja.png)", "](../figure/figure_6_4_ja.png)"),
    ("](figure_6_4/figure_6_4_2_ja.png)", "](../figure/figure_6_4_2_ja.png)"),
    ("2026-12-20 · DAYBREAK · 下書き（chat、日本語。英語版を正本にする予定）", "2026-12-20 · DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])

F = {}
F["README.md"] = (N / "package_6_4/README.md").read_bytes()
F["LICENSE"] = want(LIC, "2d234e6a")
F["LICENSE-docs"] = (N / "package_6_4/LICENSE-docs").read_bytes()
F["note/GeoEnclosure_Experiment_6-4_EN.md"] = note_en
F["note/GeoEnclosure_Experiment_6-4_JA_reference.md"] = note_ja
for n in ("figure_6_4_en.png", "figure_6_4_ja.png", "figure_6_4_2_en.png", "figure_6_4_2_ja.png", "make_figure_6_4.py", "make_figure_6_4_2.py"):
    F["figure/" + n] = (N / "figure_6_4" / n).read_bytes()
# bundles and component, byte for byte (hashes from the audit records)
F["primary/gemini_6_4_primary_v2.zip"] = want(UP / "a06e95f4-exp_6_4_primary_v2_20261220.zip", "e02a33a6")
F["primary/geoenclosure-0.4.0.zip"] = want(GE040, "bf9363c2")
F["check/muse_6_4_check_v1.zip"] = want(UP / "14eb396c-spin-shadow-6-4-check-20261220.zip", "1208f8da")
# primary production run (ledger and run.log hashes from RECORD_DIG_EXPERIMENT_6_4_PRODUCTION_HASHES; CLAIMS hashed on receipt)
P = "results/primary_full/"
for m, led, lh, cl, ch in (("main", "b8c2794c-ledger_prod_main_-_ledger.jsonl", "4a31b413", "74ae5a1c-ledger_prod_main_-_CLAIMS.md", "de4ba53f"),
                           ("check", "8645ff40-ledger_prod_check_-_ledger.jsonl", "16e487d8", "4064b6ba-ledger_prod_check_-_CLAIMS.md", "60d4ab31")):
    F[P + "ledger_prod_" + m + "/ledger.jsonl"] = want(UP / led, lh)
    F[P + "ledger_prod_" + m + "/CLAIMS.md"] = want(UP / cl, ch)
F[P + "run.log"] = want(R / "primary_run.log", "bda368bc")
# tables, logs, comparison outputs, replay, answer key
for n, h in {"primary_cells_main.csv": "38732775", "primary_cells_check.csv": "6b32c628", "checker_cells_main.csv": "5f51e7fd",
             "checker_cells_check.csv": "ec8097ae", "checker_run_main.log": "b2bff4fd", "checker_run_check.log": "90b99524",
             "replay_6_4.json": "da3ed52a"}.items():
    F["results/" + n] = want(R / n, h)
for n in ("compare_main.json", "compare_check.json", "stats_6_4.json"):
    F["results/" + n] = (R / n).read_bytes()
K = R / "answer_key"
for n, h in (("SEALED_6_4_answer_key.zip", "20b2c317"), ("ANSWER_KEY_6_4_CHECK_GAMMA0.csv", "58259e35"), ("KEY_6_4_LOG.txt", "7ff43204"),
             ("make_answer_key_6_4.py", "8116a791"), ("float_crosscheck_6_4.py", "c4e07941"), ("FLOAT_CROSSCHECK_6_4_OUTPUT.txt", "3dec5405")):
    F["results/answer_key/" + n] = want(K / n, h)
C = S6 / "chat_checks"
F["chat_checks/compare_6_4.py"] = want(C / "compare_6_4.py", "0966c48b")
F["chat_checks/stats_6_4.py"] = (C / "stats_6_4.py").read_bytes()
F["chat_checks/ledger_replay_6_4.py"] = want(C / "ledger_replay_6_4.py", "be58a8c4")
F["chat_checks/endpoint_crossing_scan_6_4.py"] = (C / "endpoint_crossing_scan_6_4.py").read_bytes()
# records
A6 = "audit/series6_quantum_gravity_20261218/"
for p in sorted(S6.glob("*.md")):
    if "6_4" in p.name or p.name.startswith("PLAN_SERIES_6"):
        F[A6 + p.name] = p.read_bytes()
for p in sorted(N.iterdir()):
    if p.is_file() and p.name.startswith(("REVIEW", "REQUEST", "CHAT_DRAFT")):
        F[A6 + "note_6_4/" + p.name] = p.read_bytes()
G = DOCS / "ge_software_1_1_20261219"
for n in ("RECORD_GE_0_4_0_REVIEW_FIXES_20261219.md", "REQUEST_CLAUDE_CODE_REVIEW_GE_0_4_0_20261219.md", "REQUEST_DIG_GE_0_4_0_SELFTEST_20261219.md",
          "REVIEW_CLAUDE_CODE_GE_0_4_0_20261219.txt", "REVIEW_SECOND_GE_0_4_0_20261219.txt"):
    F["audit/ge_software_1_1_20261219/" + n] = (G / n).read_bytes()
F["audit/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md"] = (DOCS / "conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md").read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_6_4.py"] = pathlib.Path(__file__).read_bytes()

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
(OUT / "GeoEnclosure_Experiment_6-4_EN.md").write_bytes(note_en)
write_zip(OUT / "GeoEnclosure_Experiment_6-4_package_v1.0.zip", F, "GeoEnclosure_Experiment_6-4_package_v1.0/")
write_zip(OUT / "GeoEnclosure_Experiment_6-4_figures.zip",
          {n: F["figure/" + n] for n in ("figure_6_4_en.png", "make_figure_6_4.py", "figure_6_4_2_en.png", "make_figure_6_4_2.py")},
          "GeoEnclosure_Experiment_6-4_figures/")
(OUT / "PACKAGE_6-4_v1.0_SHA256SUMS.txt").write_bytes(sums)
for n in sorted(os.listdir(OUT)):
    b = (OUT / n).read_bytes()
    print(f"{len(b):>10}  {sha(b)}  {hashlib.md5(b).hexdigest()}  {n}")
print("files in package:", len(F))
