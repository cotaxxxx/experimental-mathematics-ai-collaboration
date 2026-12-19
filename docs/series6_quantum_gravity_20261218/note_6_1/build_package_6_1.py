# Build the Zenodo files of GeoEnclosure Experiment 6-1 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_6_1.py <repo_docs_dir> <uploads_dir> <ge032_zip> <muse_v1_members_dir> <sealed_zip> <ge_repo> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, os, hashlib, zipfile, pathlib

DOCS, UP, GE032, MUSE1, SEALED, GEREPO, OUT = (pathlib.Path(a) for a in sys.argv[1:8])
S6 = DOCS / "series6_quantum_gravity_20261218"
N = S6 / "note_6_1"
R = S6 / "results_6_1_20261219"
C = S6 / "chat_checks"
EPOCH = (2026, 12, 19, 0, 0, 0)

def sha(b): return hashlib.sha256(b).hexdigest()

def want(path, prefix):
    b = pathlib.Path(path).read_bytes()
    if not sha(b).startswith(prefix):
        sys.exit(f"hash mismatch: {path} {sha(b)[:16]} != {prefix}")
    return b

def published_note(src, fig_old, fig_new, head_old, head_new):
    t = pathlib.Path(src).read_text(encoding="utf-8")
    for o, n in ((fig_old, fig_new), (head_old, head_new)):
        if t.count(o) != 1: sys.exit(f"{src}: expected one '{o}'")
        t = t.replace(o, n)
    return t.encode("utf-8")

note_en = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_1_NOTE_EN_20261219.md",
    "](figure_6_1/figure_6_1_en.png)", "](../figure/figure_6_1_en.png)",
    "2026-12-19 · DAYBREAK · draft (chat, English; intended as the canonical version)",
    "2026-12-19 · DAYBREAK · Version 1.0")
note_ja = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_1_NOTE_JA_20261219.md",
    "](figure_6_1/figure_6_1_ja.png)", "](../figure/figure_6_1_ja.png)",
    "2026-12-19 · DAYBREAK · 下書き（chat、日本語。英語版を正本にする予定）",
    "2026-12-19 · DAYBREAK · 版 1.0（英語版が正本。これは参考訳）")

F = {}
F["README.md"] = (N / "package_6_1/README.md").read_bytes()
F["LICENSE"] = want(GEREPO / "LICENSE", "2d234e6a")
F["LICENSE-docs"] = (N / "package_6_1/LICENSE-docs").read_bytes()
F["note/GeoEnclosure_Experiment_6-1_EN.md"] = note_en
F["note/GeoEnclosure_Experiment_6-1_JA_reference.md"] = note_ja
for n in ("figure_6_1_en.png", "figure_6_1_ja.png", "make_figure_6_1.py"):
    F["figure/" + n] = (N / "figure_6_1" / n).read_bytes()
# bundles, byte for byte as received (hashes from the audit records)
F["primary/gemini_6_1_primary_v1.zip"] = want(UP / "e411f1ba-exp6_1_primary_gemini_20261219.zip", "37e17d24")
F["primary/gemini_6_1_primary_v2.zip"] = want(DOCS.parent.parent / "send_6_1/exp6_1_primary_gemini_v2_20261219.zip", "fedb1ba4")
F["primary/GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip"] = want(GE032, "055a5336")
# The v1 zip (b2c14755..., 16,966 B) is not at hand; its members are included, byte for byte as inside the zip,
# with the research PC's member hashes (RECORD_DIG_6_1_CHECK_ZIP_MEMBERS_20261219.md). MUSE1 is the folder of the 8 members.
for name, prefix in (("DESIGN.md", "08c2b2fa"), ("solver.py", "d27cea6c"), ("tests.py", "3a2b7f2c"),
                     ("trial_main.csv", "45607042"), ("trial_check.csv", "4eed332b"), ("README.md", "a26bf6f2"),
                     ("TRIAL.md", "d3e145c3"), ("SHA256SUMS.txt", "a1b1237e")):
    F["check/muse_6_1_check_v1/quantum-bh-6-1-check/" + name] = want(MUSE1 / name, prefix)
# full runs (hashes from RECORD_DIG_EXPERIMENT_6_1_RUNS)
F["results/gemini_primary_main_cells.csv"] = want(R / "gemini_primary_main_cells.csv", "4955ef8b")
F["results/gemini_primary_main_ledger.jsonl"] = want(UP / "98e4221f-production_main_stdlib_-_ledger.jsonl", "7273cb34")
F["results/gemini_primary_main_CLAIMS.md"] = want(R / "gemini_primary_main_CLAIMS.md", "451dd3ef")
F["results/gemini_primary_gamma0_cells.csv"] = want(R / "gemini_primary_gamma0_cells.csv", "6acfde36")
F["results/gemini_primary_gamma0_ledger.jsonl"] = want(UP / "643095d9-production_gamma0_stdlib_-_ledger.jsonl", "7b2ac339")
F["results/gemini_primary_gamma0_CLAIMS.md"] = want(R / "gemini_primary_gamma0_CLAIMS.md", "5c32dc78")
F["results/muse_check_cells_main.csv"] = want(R / "muse_check_cells_main.csv", "5a2586ec")
F["results/muse_check_cells_check.csv"] = want(R / "muse_check_cells_check.csv", "5438420b")
F["results/compare_main.json"] = (R / "compare_main.json").read_bytes()
F["results/compare_gamma0_with_key.json"] = (R / "compare_gamma0_with_key.json").read_bytes()
F["results/exp6_1_main_map.png"] = (R / "exp6_1_main_map.png").read_bytes()
# sealed answer and the audit's scripts (hashes from CHAT_SEAL_EXPERIMENT_6_1)
F["chat_checks/SEALED_6_1_answer_key.zip"] = want(SEALED, "47b5ed32")
F["chat_checks/ANSWER_KEY_6_1_CHECK_MODEL.csv"] = want(C / "ANSWER_KEY_6_1_CHECK_MODEL.csv", "c4b394bc")
F["chat_checks/make_answer_key_6_1.py"] = want(C / "make_answer_key_6_1.py", "1a8f6f6a")
F["chat_checks/compare_6_1.py"] = want(C / "compare_6_1.py", "2f3a1aaf")
# records (the Ollama trials that reused the 6-1 problem are not part of this experiment)
A6 = "audit/series6_quantum_gravity_20261218/"
for p in sorted(S6.glob("*.md")):
    if ("6_1" in p.name and "OLLAMA" not in p.name) or p.name.startswith("PLAN_SERIES_6"):
        F[A6 + p.name] = p.read_bytes()
for p in sorted(N.iterdir()):
    if p.is_file() and p.name.startswith(("REVIEW", "REQUEST_CHATGPT", "REQUEST_DIG", "RECORD_DIG", "CHAT_DRAFT")):
        F[A6 + "note_6_1/" + p.name] = p.read_bytes()
F["audit/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md"] = (DOCS / "conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md").read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_6_1.py"] = pathlib.Path(__file__).read_bytes()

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
(OUT / "GeoEnclosure_Experiment_6-1_EN.md").write_bytes(note_en)
write_zip(OUT / "GeoEnclosure_Experiment_6-1_package_v1.0.zip", F, "GeoEnclosure_Experiment_6-1_package_v1.0/")
write_zip(OUT / "GeoEnclosure_Experiment_6-1_figure_1.zip",
          {"figure_6_1_en.png": F["figure/figure_6_1_en.png"], "make_figure_6_1.py": F["figure/make_figure_6_1.py"]},
          "GeoEnclosure_Experiment_6-1_figure_1/")
(OUT / "PACKAGE_6-1_v1.0_SHA256SUMS.txt").write_bytes(sums)
for n in sorted(os.listdir(OUT)):
    b = (OUT / n).read_bytes()
    print(f"{len(b):>10}  {sha(b)}  {hashlib.md5(b).hexdigest()}  {n}")
print("files in package:", len(F))
