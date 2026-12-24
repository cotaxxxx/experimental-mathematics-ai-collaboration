"""Build GeoEnclosure_software_1.1_documents.zip (six documents, the figures and their script) and copies of the English files.
usage: python3 -I build_documents_1_1.py OUTDIR YYYY-MM-DD    Same input, same bytes."""
import hashlib, pathlib, sys, zipfile
M = pathlib.Path(__file__).resolve().parent / "manual"; O = pathlib.Path(sys.argv[1]); O.mkdir(); date = sys.argv[2]
T = "GeoEnclosure_software_1.1_documents"; F = {}
for d in ("Guide", "AI_Prompts", "Specification"):
    for l in ("EN", "JA"):
        n = f"GeoEnclosure_software_1.1_{d}_{l}.md"; b = (M / n).read_bytes(); assert f"\n{date} · ".encode() in b, n
        F[n] = b
        if l == "EN": (O / n).write_bytes(b)
for n in ("guide_example_en.png", "guide_example_ja.png"): F["figure/" + n] = (M / "figure" / n).read_bytes()
F["fig_guide.py"] = (M / "fig_guide.py").read_bytes(); F["run_guide_examples.py"] = (M / "run_guide_examples.py").read_bytes()
F["LICENSE.txt"] = b"Documents and figures: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/\nScripts (fig_guide.py, run_guide_examples.py): MIT License, as in the GeoEnclosure software package.\nCopyright (c) 2026 Katsushi Furuta (DAYBREAK)\n"
F["SHA256SUMS.txt"] = "".join(f"{hashlib.sha256(F[k]).hexdigest()}  {k}\n" for k in sorted(F)).encode()
with zipfile.ZipFile(O / (T + ".zip"), "w", zipfile.ZIP_DEFLATED) as z:
    for k in sorted(F):
        i = zipfile.ZipInfo(f"{T}/{k}", tuple(map(int, date.split("-"))) + (0, 0, 0)); i.external_attr = 0o644 << 16; i.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(i, F[k], compresslevel=9)
