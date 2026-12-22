# Build the Zenodo files of GeoEnclosure Experiment 7-1 (Version 1.0), byte-reproducibly.
# Usage: python3 -I build_package_7_1.py <repo_docs_dir> <uploads_dir> <ge_license> <out_dir>
# Never runs bundle code. Inputs are checked against the SHA-256 recorded in the audit records.
import sys, hashlib, zipfile, pathlib
DOCS, UP, LIC, OUT = (pathlib.Path(a) for a in sys.argv[1:5])
S = DOCS / "series7_stability_width_20261221"; N = S / "note_7_1"; R = S / "result_7_1"
EPOCH = (2026, 12, 22, 0, 0, 0)
def sha(b): return hashlib.sha256(b).hexdigest()
def want(path, prefix):
    b = pathlib.Path(path).read_bytes()
    if not sha(b).startswith(prefix): sys.exit(f"hash mismatch: {path} {sha(b)[:16]} != {prefix}")
    return b
def note(src, pairs):
    t = pathlib.Path(src).read_text(encoding="utf-8")
    for o, n in pairs:
        if t.count(o) != 1: sys.exit(f"{src}: expected one '{o}'")
        t = t.replace(o, n)
    return t.encode("utf-8")
en = note(N / "CHAT_DRAFT_EXPERIMENT_7_1_NOTE_EN_20261222.md", [("](figure_7_1/figure_7_1_en.png)", "](../figure/figure_7_1_en.png)"),
    ("DAYBREAK · English version (authoritative)", "DAYBREAK · Version 1.0")])
ja = note(N / "CHAT_DRAFT_EXPERIMENT_7_1_NOTE_JA_20261222.md", [("](figure_7_1/figure_7_1_ja.png)", "](../figure/figure_7_1_ja.png)"),
    ("DAYBREAK · 日本語版（参考訳。正本は英語版）", "DAYBREAK · 版 1.0（英語版が正本。これは日本語の参考訳）")])
F = {"README.md": (N / "package_7_1/README.md").read_bytes(), "LICENSE": want(LIC, "2d234e6a"),
     "LICENSE-docs": (N / "package_7_1/LICENSE-docs").read_bytes(),
     "note/GeoEnclosure_Experiment_7-1_EN.md": en, "note/GeoEnclosure_Experiment_7-1_JA_reference.md": ja}
for n in ("figure_7_1_en.png", "figure_7_1_ja.png", "make_figure_7_1.py"): F["figure/" + n] = (N / "figure_7_1" / n).read_bytes()
F["component/geoenclosure-0.6.0.zip"] = want(UP / "6b6fef03-geoenclosure-0.6.0.zip", "b6ec8fe1")
F["primary/codex_7_1_primary_bundle.zip"] = want(UP / "32b2e1c9-production_primary_7_1.zip", "12870908")
F["check/muse_7_1_check_bundle_v2.zip"] = want(UP / "12bb9230-7-1_____v2.zip", "aac8e799")
F["third_trial/perplexity_7_1_third_bundle_v1.zip"] = want(UP / "b40c9b1c-experiment_7_1_third_bundle_20261222.zip", "d580bba3")
for n, src, h in (("main_ledger.jsonl", "dc1921e8-main_-_ledger.jsonl", "2d25b53a"), ("check_ledger.jsonl", "0cdf04ce-check_-_ledger.jsonl", "533b081f"),
                  ("main_seconds.txt", "a4cc264f-main_-_seconds.txt", "c695aa91"), ("check_seconds.txt", "ef3ecc49-check_-_seconds.txt", "80c8de1e"),
                  ("approval.txt", "dc2c8f8a-approval.txt", "e2016193")): F["results/primary_full/" + n] = want(UP / src, h)
for n, h in {"primary_cells_main.csv": "34bbcf90", "primary_widths_main.csv": "9eba406f", "primary_cells_check.csv": "0f28343f", "primary_widths_check.csv": "caf46df5",
             "primary_main_verify.json": "339f3434", "primary_check_verify.json": "9d35f773", "primary_run_full.log": "2f04eb23",
             "checker_cells_main.csv": "f2183a10", "checker_widths_main.csv": "02cf8335", "checker_cells_check.csv": "e586f23e", "checker_widths_check.csv": "c2609204",
             "checker_run_main.log": "dd1576da", "checker_run_check.log": "9ac0b2bf", "checker_tests.log": "37e693ea",
             "key_unsealed/make_answer_key_7_1.py": "22e83f70", "key_unsealed/ANSWER_KEY_7_1_CHECK_GAMMA0.csv": "8c083599",
             "key_unsealed/ANSWER_KEY_7_1_WIDTHS_GAMMA0.json": "fb13453f", "key_unsealed/ANSWER_KEY_7_1_LOG.txt": "fb669259"}.items(): F["results/" + n] = want(R / n, h)
for n in ("primary_main_CLAIMS.md", "primary_check_CLAIMS.md", "compare_three_7_1_rel.py", "compare_three_7_1_out.txt",
          "compare_primary_key_7_1.py", "compare_primary_key_7_1_out.txt"): F["results/" + n] = (R / n).read_bytes()
for p in sorted((S / "exact_map_7_1").iterdir()):
    if p.is_file(): F["exact_map_7_1/" + p.name] = p.read_bytes()
for p in sorted((S / "review_7_1").glob("REVIEW*")): F["review/" + p.name] = p.read_bytes()
for p in sorted(N.glob("chat_check_*")): F[("review/" if "review" in p.name or "third" in p.name else "chat_checks/") + p.name] = p.read_bytes()
F["chat_checks/NOTE_check_numbers_7_1.txt"] = (N / "NOTE_check_numbers_7_1.txt").read_bytes()
A = "audit/series7_stability_width_20261221/"
for p in sorted(S.glob("*.md")): F[A + p.name] = p.read_bytes()
F[A + "chat_check_codex_formulas_7_1.py"] = (S / "chat_check_codex_formulas_7_1.py").read_bytes()
for p in sorted(R.glob("RECORD*.md")): F[A + "result_7_1/" + p.name] = p.read_bytes()
for p in sorted(N.glob("*.md")):
    if p.name.startswith(("REQUEST", "CHAT_DRAFT")): F[A + "note_7_1/" + p.name] = p.read_bytes()
for p in sorted((DOCS / "ge_software_0_6_0_20261220").glob("*.md")): F["audit/ge_software_0_6_0_20261220/" + p.name] = p.read_bytes()
F["audit/ge_fix_log/GE_FIX_LOG.md"] = (DOCS / "ge_fix_log/GE_FIX_LOG.md").read_bytes()
F["audit/build_package_7_1.py"] = pathlib.Path(__file__).read_bytes()
F["SHA256SUMS.txt"] = "".join(f"{sha(F[k])}  {k}\n" for k in sorted(F)).encode()
def wz(path, files, top):
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(files):
            zi = zipfile.ZipInfo(top + k, EPOCH); zi.external_attr = 0o644 << 16
            zi.compress_type = zipfile.ZIP_STORED if k.endswith((".zip", ".png")) else zipfile.ZIP_DEFLATED
            z.writestr(zi, files[k], compresslevel=9 if zi.compress_type == zipfile.ZIP_DEFLATED else None)
OUT.mkdir(parents=True, exist_ok=True); T = "GeoEnclosure_Experiment_7-1"
(OUT / f"{T}_EN.md").write_bytes(en)
wz(OUT / f"{T}_package_v1.0.zip", F, f"{T}_package_v1.0/")
wz(OUT / f"{T}_figures.zip", {k[7:]: F[k] for k in F if k.startswith("figure/")}, f"{T}_figures/")
(OUT / "PACKAGE_7-1_v1.0_SHA256SUMS.txt").write_bytes(F["SHA256SUMS.txt"])
print(len(F), "files")
