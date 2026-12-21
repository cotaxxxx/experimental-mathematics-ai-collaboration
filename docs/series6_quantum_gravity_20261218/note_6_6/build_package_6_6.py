# Build the Zenodo files of GeoEnclosure Experiment 6-6 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_6_6.py <repo_docs_dir> <uploads_dir> <ge_license> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, hashlib, zipfile, pathlib, re

DOCS, UP, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:5])
S6 = DOCS / "series6_quantum_gravity_20261218"
N = S6 / "note_6_6"
R = S6 / "result_6_6"
V = S6 / "review_6_6"
EPOCH = (2026, 12, 21, 0, 0, 0)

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

note_en = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_6_NOTE_EN_20261221.md", [
    ("](figure_6_6/figure_6_6_en.png)", "](../figure/figure_6_6_en.png)"),
    ("2026-12-21 · DAYBREAK · English version (authoritative)", "2026-12-21 · DAYBREAK · Version 1.0")])
note_ja = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_6_NOTE_JA_20261221.md", [
    ("](figure_6_6/figure_6_6_ja.png)", "](../figure/figure_6_6_ja.png)"),
    ("2026-12-21 · DAYBREAK · 日本語版（参考訳。正本は英語版）", "2026-12-21 · DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])

F = {}
F["README.md"] = (N / "package_6_6/README.md").read_bytes()
F["LICENSE"] = want(LIC, "2d234e6a")
F["LICENSE-docs"] = (N / "package_6_6/LICENSE-docs").read_bytes()
F["note/GeoEnclosure_Experiment_6-6_EN.md"] = note_en
F["note/GeoEnclosure_Experiment_6-6_JA_reference.md"] = note_ja
for n in ("figure_6_6_en.png", "figure_6_6_ja.png", "make_figure_6_6.py"):
    F["figure/" + n] = (N / "figure_6_6" / n).read_bytes()
# component and bundles, byte for byte (hashes from the audit records)
F["component/geoenclosure-0.6.0.zip"] = want(UP / "6b6fef03-geoenclosure-0.6.0.zip", "b6ec8fe1")
F["primary/codex_6_6_primary_bundle.zip"] = want(UP / "8124232e-production_primary_6_6_bundle.zip", "0a2147ef")
F["check/muse_6_6_check_bundle.zip"] = want(UP / "d20e25ea-6-6____.zip", "d0e3d73c")
F["third/gemini_6_6_primary_submission.zip"] = want(UP / "a3f298ec-gemini_6_6_primary_submission.zip", "b9daba1c")
# primary production (CHAT_SEAL_EXPERIMENT_6_6: CSV, ledgers, verify logs sealed before opening; others hashed on receipt)
P = "results/primary_full/"
for n, src, h in (("main_ledger.jsonl", "b75702ae-main_-_ledger_-_ledger.jsonl", "1537ee4d"),
                  ("check_ledger.jsonl", "7394a403-check_-_ledger_-_ledger.jsonl", "e78efd8e"),
                  ("main_CLAIMS.md", "fba887ea-main_-_ledger_-_CLAIMS.md", "abf0cb51"),
                  ("check_CLAIMS.md", "ea0780a1-check_-_ledger_-_CLAIMS.md", "8ce94541"),
                  ("main_verify.json", "b659566a-main_-_verify.json", "6d1a4627"),
                  ("check_verify.json", "647c74ae-check_-_verify.json", "b9f37cd9"),
                  ("verify_main.log", "af54030b-verify_main.log", "eef01f17"),
                  ("verify_check.log", "c0e3cd6e-verify_check.log", "e6a26198"),
                  ("run_main.log", "13152bac-run_main.log", "eae94c0f"),
                  ("run_check.log", "a0d9c50e-run_check.log", "66465aa3"),
                  ("trial.log", "6cca98f4-trial.log", "bf403cc2"),
                  ("selftest.log", "8ba7825f-selftest.log", "7ffe2d6b")):
    F[P + n] = want(UP / src, h)
F["results/checker_full/run_main.log"] = want(UP / "4075f199-run_main.log", "e219f7ea")
F["results/checker_full/run_check.log"] = want(UP / "a53cb5da-run_check.log", "e7e8ccc5")
# third production (RECORD_EXPERIMENT_6_6_GEMINI_THIRD: hashes as reported by the research PC)
T = "results/third_full/"
for n, src, h in (("cells_main.csv", "13a5d21a-cells_main.csv", "bf84b772"),
                  ("cells_check.csv", "9ff50775-cells_check.csv", "95b9b711"),
                  ("ledger_main.jsonl", "78095b51-full_main_-_ledger.jsonl", "a32653e2"),
                  ("ledger_check.jsonl", "fbddb37b-full_check_-_ledger.jsonl", "f7c5eda7"),
                  ("CLAIMS_main.md", "dfb6205e-full_main_-_CLAIMS.md", "fd2d72a9"),
                  ("CLAIMS_check.md", "9e390a94-full_check_-_CLAIMS.md", "0c9c8e1e"),
                  ("run_main.log", "e81fac2a-run_main.log", "d4555b6e"),
                  ("run_check.log", "7942d8c7-run_check.log", "56be1b18"),
                  ("verify_main.log", "e3db0563-verify_main.log", "f7a3e400"),
                  ("verify_check.log", "1b64267d-verify_check.log", "1727bb49"),
                  ("trial_main.log", "cb419bb2-trial_main.log", "b76c66a9"),
                  ("trial_check.log", "1424d86c-trial_check.log", "01340b16")):
    F[T + n] = want(UP / src, h)
# tables, sealed answer, comparisons
for n, h in {"primary_cells_main.csv": "17595287", "primary_cells_check.csv": "23254481",
             "muse_cells_main.csv": "37f87c79", "muse_cells_check.csv": "c9b3b0ca",
             "gemini_cells_main.csv": "bf84b772", "gemini_cells_check.csv": "95b9b711",
             "ANSWER_KEY_6_6_CHECK_RN.csv": "4a42bb13", "make_answer_key_6_6.py": "30f96fdc"}.items():
    F["results/" + n] = want(R / n, h)
for n in ("compare_6_6.py", "compare_6_6_relative.py", "compare_6_6_result.json",
          "compare3_6_6.py", "compare3_6_6_result.json", "primary_main_CLAIMS.md", "primary_check_CLAIMS.md"):
    F["results/" + n] = (R / n).read_bytes()
# review 1, survey of earlier work, and the audit's own checks (the reviewer's script is not included)
for n in ("REVIEW_6_6_JA_20261221.md", "PRIOR_ART_6_6_JA_20261221.md", "claude_check_6_6_review.py",
          "claude_check_6_6_review_output.txt", "claude_expand_check_6_6.py", "claude_expand_check_6_6_output.txt"):
    F["review/" + n] = (V / n).read_bytes()
for n in ("chat_check_jaen_numbers_6_6.py", "chat_check_jaen_numbers_6_6_output.txt"):
    F["chat_checks/" + n] = (N / n).read_bytes()
# records
A6 = "audit/series6_quantum_gravity_20261218/"
for p in sorted(S6.glob("*.md")):
    if "6_6" in p.name:
        F[A6 + p.name] = p.read_bytes()
for p in sorted(N.iterdir()):
    if p.is_file() and p.name.startswith(("REVIEW", "REQUEST", "CHAT_DRAFT")) and p.suffix == ".md":
        F[A6 + "note_6_6/" + p.name] = p.read_bytes()
G = DOCS / "ge_software_0_6_0_20261220"
for p in sorted(G.glob("*.md")):
    F["audit/ge_software_0_6_0_20261220/" + p.name] = p.read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_6_6.py"] = pathlib.Path(__file__).read_bytes()

# the DOI reserved for this record must not appear in the package; it is named here only by the SHA-256 of its number
RESERVED_SHA = "fe6859e7507fb373"
for k, b in F.items():
    if k.endswith((".md", ".txt", ".py", ".json", ".csv", ".log", ".jsonl")):
        for d in set(re.findall(rb"(?=(\d{8}))", b)):
            if sha(d).startswith(RESERVED_SHA): sys.exit(f"reserved DOI number found in {k}")

F["SHA256SUMS.txt"] = "".join(f"{sha(F[k])}  {k}\n" for k in sorted(F)).encode()

def write_zip(path, files, top):
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(files):
            zi = zipfile.ZipInfo(top + k, EPOCH)
            zi.external_attr = 0o644 << 16
            zi.compress_type = zipfile.ZIP_STORED if k.endswith((".zip", ".png")) else zipfile.ZIP_DEFLATED
            z.writestr(zi, files[k], compresslevel=9 if zi.compress_type == zipfile.ZIP_DEFLATED else None)

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "GeoEnclosure_Experiment_6-6_EN.md").write_bytes(note_en)
write_zip(OUT / "GeoEnclosure_Experiment_6-6_package_v1.0.zip", F, "GeoEnclosure_Experiment_6-6_package_v1.0/")
write_zip(OUT / "GeoEnclosure_Experiment_6-6_figures.zip",
          {k[len("figure/"):]: F[k] for k in F if k.startswith("figure/")}, "GeoEnclosure_Experiment_6-6_figures/")
(OUT / "PACKAGE_6-6_v1.0_SHA256SUMS.txt").write_bytes(F["SHA256SUMS.txt"])
print(len(F), "files")
