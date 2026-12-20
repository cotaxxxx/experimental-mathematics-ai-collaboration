# Build the Zenodo files of GeoEnclosure Experiment 6-5 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_6_5.py <repo_docs_dir> <uploads_dir> <ge050_zip> <ge_license> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, os, hashlib, zipfile, pathlib

DOCS, UP, GE050, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:6])
S6 = DOCS / "series6_quantum_gravity_20261218"
N = S6 / "note_6_5"
R = S6 / "result_6_5"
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

note_en = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_5_NOTE_EN_20261220.md", [
    ("](figure_6_5/figure_6_5_en.png)", "](../figure/figure_6_5_en.png)"),
    ("2026-12-20 · DAYBREAK · English version (authoritative)", "2026-12-20 · DAYBREAK · Version 1.0")])
note_ja = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_5_NOTE_JA_20261220.md", [
    ("](figure_6_5/figure_6_5_ja.png)", "](../figure/figure_6_5_ja.png)"),
    ("2026-12-20 · DAYBREAK · 日本語版（参考訳。正本は英語版）", "2026-12-20 · DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])

F = {}
F["README.md"] = (N / "package_6_5/README.md").read_bytes()
F["LICENSE"] = want(LIC, "2d234e6a")
F["LICENSE-docs"] = (N / "package_6_5/LICENSE-docs").read_bytes()
F["note/GeoEnclosure_Experiment_6-5_EN.md"] = note_en
F["note/GeoEnclosure_Experiment_6-5_JA_reference.md"] = note_ja
for n in ("figure_6_5_en.png", "figure_6_5_ja.png", "make_figure_6_5.py"):
    F["figure/" + n] = (N / "figure_6_5" / n).read_bytes()
# bundles and component, byte for byte (hashes from the audit records)
F["primary/gemini_6_5_primary_v2_1.zip"] = want(UP / "4a3b901a-exp65_primary_v2_1_20261220.zip", "efc43929")
F["primary/geoenclosure-0.5.0.zip"] = want(GE050, "da05664f")
F["check/muse_6_5_check_v2.zip"] = want(UP / "0cf2cced-equatorial-6-5-check-v2-20261220.zip", "0c1de811")
# primary production run (RECORD_DIG_EXPERIMENT_6_5_PRODUCTION_HASHES; CLAIMS, verify and replay outputs hashed on receipt)
P = "results/primary_full/"
for m, led, lh, cl, ch in (("main", "7c03d0b3-full_main_ledger_-_ledger.jsonl", "d0ccba53", "c6cc7973-full_main_ledger_-_CLAIMS.md", "da88db89"),
                           ("check", "ledger.jsonl", "f5e2a1e4", "e6d9c114-full_check_ledger_-_CLAIMS.md", "567e7eee")):
    F[P + "full_" + m + "_ledger/ledger.jsonl"] = want(UP / led, lh)
    F[P + "full_" + m + "_ledger/CLAIMS.md"] = want(UP / cl, ch)
for n, src, h in (("run_main.log", "be38b25f-run_main.log", "0b585288"), ("run_check.log", "00b58d10-run_check.log", "965a0fe2"),
                  ("full_main_verify.json", "3af69a7a-full_main_verify.json", "0028aeb5"),
                  ("full_check_verify.json", "9b8e300b-full_check_verify.json", "d8a7a169"),
                  ("replay_all_main.json", "62ae6ee1-replay_all_main.json", "ce032dd7"),
                  ("replay_all_check.json", "cb1be0ed-replay_all_check.json", "18b9e8e4")):
    F[P + n] = want(UP / src, h)
# tables, logs, comparison outputs
for n, h in {"primary_cells_main.csv": "33fa131b", "primary_cells_check.csv": "9013261a",
             "checker_cells_main.csv": "ae94e594", "checker_cells_check.csv": "136be252"}.items():
    F["results/" + n] = want(R / n, h)
F["results/checker_run_main.log"] = want(UP / "ee8a5d3e-run_main.log", "37f9c21b")
F["results/checker_run_check.log"] = want(UP / "672835e1-run_check.log", "c0908b63")
for n in ("compare_main.json", "compare_check.json", "check_numbers_6_5_output.txt"):
    F["results/" + n] = (R / n).read_bytes()
# sealed answer and preview (hashes as sealed; CHAT_SEAL_EXPERIMENT_6_5)
for n, src, h in (("ANSWER_KEY_6_5_CHECK_GAMMA0.csv", "cdc63fb5-ANSWER_KEY_6_5_CHECK_GAMMA0.csv", "af86cf4b"),
                  ("KEY_6_5_CURVES.txt", "bf970777-KEY_6_5_CURVES.txt", "0786ebb0"),
                  ("KEY_6_5_LOG.txt", "a8aae550-KEY_6_5_LOG.txt", "2b415077"),
                  ("FLOAT_CROSSCHECK_6_5_OUTPUT.txt", "3fd90201-FLOAT_CROSSCHECK_6_5_OUTPUT.txt", "cd0dd047"),
                  ("FLOAT_PREVIEW_6_5_GAMMA9_2.csv", "5b19be17-FLOAT_PREVIEW_6_5_GAMMA9_2.csv", "90c86bf6"),
                  ("make_answer_key_6_5.py", "2b11577d-make_answer_key_6_5.py", "165bf868"),
                  ("float_6_5.py", "6f060058-float_6_5.py", "9ea8e93c")):
    F["results/answer_key/" + n] = want(UP / src, h)
C = S6 / "chat_checks"
F["chat_checks/compare_6_5.py"] = want(C / "compare_6_5.py", "2d84265d")
F["chat_checks/verify_all_6_5.py"] = want(C / "verify_all_6_5.py", "918e3438")
for n in ("check_formulas.py", "check_tail2.py", "deg_probe_6_5.py"):
    F["chat_checks/muse65/" + n] = (C / "muse65" / n).read_bytes()
for n in ("check_numbers_6_5.py", "chat_check_review1_6_5.py", "chat_check_jaen_numbers_6_5.py"):
    F["chat_checks/" + n] = (N / n).read_bytes()
# records
A6 = "audit/series6_quantum_gravity_20261218/"
for p in sorted(S6.glob("*.md")):
    if "6_5" in p.name or p.name.startswith("PLAN_SERIES_6"):
        F[A6 + p.name] = p.read_bytes()
for p in sorted(N.iterdir()):
    if p.is_file() and p.name.startswith(("REVIEW", "REQUEST", "CHAT_DRAFT")) and p.suffix in (".md", ".txt"):
        F[A6 + "note_6_5/" + p.name] = p.read_bytes()
G = DOCS / "ge_software_0_5_0_20261220"
for n in ("DESIGN_GE_0_5_0_20261220.md", "JUDGE_RULING_GE_0_5_0_20261220.md", "RECORD_DIG_GE_0_5_0_TESTS_20261220.md",
          "RECORD_GE_0_5_0_REVIEW_FIXES_20261220.md", "REQUEST_CODEX_REVIEW_GE_0_5_0_20261220.md",
          "REQUEST_DIG_GE_0_5_0_SELFTEST_20261220.md", "REVIEW_OUTSIDE_GE_0_5_0_20261220.txt"):
    F["audit/ge_software_0_5_0_20261220/" + n] = (G / n).read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_6_5.py"] = pathlib.Path(__file__).read_bytes()

# the DOI reserved for this record must not appear in the package; it is named here only by the SHA-256 of its number
import re
RESERVED_SHA = "fd193c6e4b243da4"
for k, b in F.items():
    if k.endswith((".md", ".txt", ".py", ".json", ".csv")):
        for d in set(re.findall(rb"zenodo\.(\d{7,9})", b)):
            if sha(d).startswith(RESERVED_SHA): sys.exit(f"reserved DOI found in {k}")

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
(OUT / "GeoEnclosure_Experiment_6-5_EN.md").write_bytes(note_en)
write_zip(OUT / "GeoEnclosure_Experiment_6-5_package_v1.0.zip", F, "GeoEnclosure_Experiment_6-5_package_v1.0/")
write_zip(OUT / "GeoEnclosure_Experiment_6-5_figures.zip",
          {n: F["figure/" + n] for n in ("figure_6_5_en.png", "make_figure_6_5.py")},
          "GeoEnclosure_Experiment_6-5_figures/")
(OUT / "PACKAGE_6-5_v1.0_SHA256SUMS.txt").write_bytes(sums)
for n in sorted(os.listdir(OUT)):
    b = (OUT / n).read_bytes()
    print(f"{len(b):>10}  {sha(b)}  {hashlib.md5(b).hexdigest()}  {n}")
print("files in package:", len(F))
