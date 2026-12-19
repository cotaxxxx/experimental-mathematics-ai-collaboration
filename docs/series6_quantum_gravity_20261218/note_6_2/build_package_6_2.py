# Build the Zenodo files of GeoEnclosure Experiment 6-2 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_6_2.py <repo_docs_dir> <uploads_dir> <ge032_zip> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, os, hashlib, zipfile, pathlib

DOCS, UP, GE032, OUT = (pathlib.Path(a) for a in sys.argv[1:5])
S6 = DOCS / "series6_quantum_gravity_20261218"
N = S6 / "note_6_2"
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

note_en = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_2_NOTE_EN_20261219.md",
    "](figure_6_2/figure_6_2_en.png)", "](../figure/figure_6_2_en.png)",
    "2026-12-19 · DAYBREAK · draft (chat, English; intended as the authoritative version)",
    "2026-12-19 · DAYBREAK · Version 1.0")
note_ja = published_note(N / "CHAT_DRAFT_EXPERIMENT_6_2_NOTE_JA_20261219.md",
    "](figure_6_2/figure_6_2_ja.png)", "](../figure/figure_6_2_ja.png)",
    "2026-12-19 · DAYBREAK · 下書き（chat、日本語。英語版を正本にする予定）",
    "2026-12-19 · DAYBREAK · 版 1.0（英語版が正本。これは参考訳）")

R = S6 / "results_6_2_20261219"
C = S6 / "chat_checks"
F = {}  # package path -> bytes
F["README.md"] = (N / "package_6_2/README.md").read_bytes()
F["LICENSE"] = want(DOCS.parent.parent / "geoenclosure/LICENSE", "2d234e6a")
F["LICENSE-docs"] = (N / "package_6_2/LICENSE-docs").read_bytes()
F["note/GeoEnclosure_Experiment_6-2_EN.md"] = note_en
F["note/GeoEnclosure_Experiment_6-2_JA_reference.md"] = note_ja
for n in ("figure_6_2_en.png", "make_figure_6_2_en.py", "figure_6_2_ja.png", "make_figure_6_2.py"):
    F["figure/" + n] = (N / "figure_6_2" / n).read_bytes()
# bundles, byte for byte as received (hashes from the audit records)
F["primary/gemini_6_2_primary_v1.zip"] = want(UP / "c5b20790-exp6_2_primary_bundle.zip", "ce79fa9a")
F["primary/gemini_6_2_primary_v2.zip"] = want(UP / "fa13621a-exp6_2_primary_gemini_v2_20261219.zip", "59b88370")
F["primary/gemini_6_2_primary_v3.zip"] = want(UP / "9e010012-exp6_2_primary_gemini_v3_20261219.zip", "6d2fd380")
F["primary/GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip"] = want(GE032, "055a5336")
F["check/muse_6_2_check_v1.zip"] = want(UP / "efcbbd82-6-2____.zip", "1c78749e")
F["check/muse_6_2_check_v2.zip"] = want(UP / "18a93b78-6-2______2.zip", "2828d1b6")
F["check/muse_6_2_check_v3.zip"] = want(UP / "15363f97-asymptotic-safety-6-2-check-v3.zip", "a252f159")
# full runs (hashes from RECORD_DIG_EXPERIMENT_6_2_RUNS)
F["results/primary_full/dep_1loop/cells_dep_1loop.csv"] = want(R / "cells_dep_1loop.csv", "b2e68465")
F["results/primary_full/dep_1loop/ledger.jsonl"] = want(UP / "00845521-ledger_full_dep_1loop_-_ledger.jsonl", "7ca9d17e")
F["results/primary_full/dep_1loop/CLAIMS.md"] = want(R / "CLAIMS_primary_dep_1loop.md", "e51cfeab")
F["results/primary_full/dep_pert/cells_dep_pert.csv"] = want(R / "cells_dep_pert.csv", "f57e1a80")
F["results/primary_full/dep_pert/ledger.jsonl"] = want(UP / "6204be6a-ledger_full_dep_pert_-_ledger.jsonl", "424a9fd6")
F["results/primary_full/dep_pert/CLAIMS.md"] = want(R / "CLAIMS_primary_dep_pert.md", "5ff4b431")
F["results/check_full/cells_main.csv"] = want(R / "cells_main.csv", "5d4790f3")
F["results/check_full/cells_check.csv"] = want(R / "cells_check.csv", "55cec37a")
F["results/compare_main.json"] = (R / "cmp_main.json").read_bytes()
F["results/compare_check.json"] = (R / "cmp_check.json").read_bytes()
F["results/exp6_2_maps.png"] = (R / "exp6_2_maps.png").read_bytes()
F["results/make_overview_maps_6_2.py"] = (R / "make_figure_6_2.py").read_bytes()
# sealed answer and the audit's scripts
F["chat_checks/SEALED_6_2_answer_key.zip"] = want(DOCS.parent.parent / "sealed_6_2/SEALED_6_2_answer_key.zip", "a4b0d9d5")
F["chat_checks/ANSWER_KEY_6_2_CHECK_MODEL.csv"] = want(C / "ANSWER_KEY_6_2_CHECK_MODEL.csv", "4509fa01")
F["chat_checks/make_answer_key_6_2.py"] = want(C / "make_answer_key_6_2.py", "7dc19ed1")
F["chat_checks/compare_6_2.py"] = want(C / "compare_6_2.py", "5bf6fc83")
for n in ("verify_key_undecided_n31_6_2.py", "verify_key_undecided_gmax_6_2.py", "NOTES_POSTHOC_CHECKS_6_2.md",
          "dep_transcription_6_2.py", "dep_transcription_check_6_2.py"):
    F["chat_checks/" + n] = (C / n).read_bytes()
F["chat_checks/verify_key_undecided_n31_6_2_output.txt"] = (N / "package_6_2/verify_key_undecided_n31_6_2_output.txt").read_bytes()
F["chat_checks/verify_key_undecided_gmax_6_2_output.txt"] = (N / "package_6_2/verify_key_undecided_gmax_6_2_output.txt").read_bytes()
# records
A6 = "audit/series6_quantum_gravity_20261218/"
for p in sorted(S6.glob("*.md")):
    if "6_2" in p.name or p.name.startswith("PLAN_SERIES_6"):
        F[A6 + p.name] = p.read_bytes()
for p in sorted(N.iterdir()):
    if p.is_file() and (p.name.startswith(("REVIEW", "PRIOR_WORK", "REQUEST_CHATGPT"))):
        F[A6 + "note_6_2/" + p.name] = p.read_bytes()
F[A6 + "note_6_2/CHAT_DRAFT_EXPERIMENT_6_2_NOTE_JA_20261219.md"] = (N / "CHAT_DRAFT_EXPERIMENT_6_2_NOTE_JA_20261219.md").read_bytes()
F[A6 + "note_6_2/CHAT_DRAFT_EXPERIMENT_6_2_NOTE_EN_20261219.md"] = (N / "CHAT_DRAFT_EXPERIMENT_6_2_NOTE_EN_20261219.md").read_bytes()
F["audit/conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md"] = (DOCS / "conformation_4_20261214/JUDGE_RULING_SERIES_4_CONFORMATION_20261214.md").read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_6_2.py"] = pathlib.Path(__file__).read_bytes()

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
(OUT / "GeoEnclosure_Experiment_6-2_EN.md").write_bytes(note_en)
write_zip(OUT / "GeoEnclosure_Experiment_6-2_package_v1.0.zip", F, "GeoEnclosure_Experiment_6-2_package_v1.0/")
write_zip(OUT / "GeoEnclosure_Experiment_6-2_figure_1.zip",
          {"figure_6_2_en.png": F["figure/figure_6_2_en.png"], "make_figure_6_2_en.py": F["figure/make_figure_6_2_en.py"]},
          "GeoEnclosure_Experiment_6-2_figure_1/")
(OUT / "PACKAGE_6-2_v1.0_SHA256SUMS.txt").write_bytes(sums)
for n in sorted(os.listdir(OUT)):
    b = (OUT / n).read_bytes()
    print(f"{len(b):>10}  {sha(b)}  {hashlib.md5(b).hexdigest()}  {n}")
print("files in package:", len(F))
