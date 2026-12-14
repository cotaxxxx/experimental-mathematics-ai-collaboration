#!/usr/bin/env python3
"""Offline GeoEnclosure 0.3.2 trial: count sin(x) = x/3 on [-3, 4].

Run with a fresh output directory, for example:
  python3 -I run_tasks.py geoenclosure-0.3.2.zip --out sin_x_run

Only the supplied ZIP, Python's standard library, and the local Git executable
are needed. If python-flint is absent, the documented stdlib backend is used.
The ZIP is imported directly; nothing is installed or fetched. The package's
self-test runs before constructing either problem header or doing target
equation calculations. A pilot and the full problem are separately registered
in local Git before their covers. All stdout/stderr is retained in
console_output.txt. The generated ledger/CLAIMS pairs are never edited.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import traceback
import zipfile


EXPECTED_ZIP_SHA256 = "055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596"
PRECISION_BITS = 128
PILOT_BUDGET = 31
PILOT_DEPTH = 4
# Exact, fixed anchors declared before any target-function evaluation.
ANCHORS = tuple(sorted({Fraction(-3) + Fraction(7 * j, 8) for j in range(9)} | {Fraction(0)}))


class Tee:
    def __init__(self, terminal, log):
        self.terminal = terminal
        self.log = log

    def write(self, data):
        self.terminal.write(data)
        self.log.write(data)
        self.log.flush()
        return len(data)

    def flush(self):
        self.terminal.flush()
        self.log.flush()


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def plain_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def depth(domain, tile):
    # README.md, "Recover the bisection depth"; no undocumented Box fields.
    level = 0
    for (a, b), (lo, hi) in zip(domain.bounds, tile.bounds, strict=True):
        ratio = (b - a) / (hi - lo)
        n = int(ratio)
        if n < 1 or ratio != n or n & (n - 1):
            raise ValueError("Expected an exact power-of-two width ratio")
        level += n.bit_length() - 1
    return level


def execute(archive, output):
    print("GeoEnclosure sin(x) = x/3 offline trial")
    print("Started UTC:", utc_now())
    print("Command:", plain_json(sys.argv))
    print("Python:", sys.version.replace("\n", " "))
    print("Archive:", archive)
    archive_sha = digest(archive)
    print("Archive SHA-256:", archive_sha)
    if archive_sha != EXPECTED_ZIP_SHA256:
        raise ValueError("This script is pinned to the supplied ZIP bytes")
    with zipfile.ZipFile(archive) as z:
        for name in ("README.md", "API.md", "LEDGER_FORMAT.md"):
            print(name + " SHA-256:", hashlib.sha256(z.read(name)).hexdigest())

    backend = "stdlib" if importlib.util.find_spec("flint") is None else "arb"
    print("Selected backend:", backend)
    print("No installation or network access is performed by this script.")

    # The first numerical execution is the package's own self-test.
    launcher = (
        "import runpy,sys; "
        "sys.path.insert(0,sys.argv[1]); "
        "sys.argv=['geoenclosure.selftest','--backend',sys.argv[2]]; "
        "runpy.run_module('geoenclosure.selftest',run_name='__main__')"
    )
    command = [sys.executable, "-I", "-u", "-c", launcher, str(archive), backend]
    print("\nSELFTEST BEGIN", utc_now())
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    selftest_lines = []
    assert process.stdout is not None
    for line in process.stdout:
        selftest_lines.append(line)
        print(line, end="")
    code = process.wait()
    print("SELFTEST EXIT STATUS:", code)
    print("SELFTEST END", utc_now())
    if code != 0 or not any(line.strip() == "FAILURES 0" for line in selftest_lines):
        raise RuntimeError("Package self-test did not report FAILURES 0 with exit status 0")

    sys.path.insert(0, str(archive))
    from geoenclosure import box, check, cover, enclose as en, ledger
    from geoenclosure.read import Sign, sign

    print("Package imported directly from:", ledger.__file__)
    print("Precision bits:", PRECISION_BITS)
    print("Fixed anchors (radians):", ", ".join(map(str, ANCHORS)))
    print("Probe 0: F(X) = sin(X) - X/3")
    print("Probe 1: F'(X) = cos(X) - 1/3")
    for i, q in enumerate(ANCHORS, 2):
        print(f"Probe {i}: F({q})")

    def residual_expr(arg):
        return ["sub", ["sin", arg], ["div", arg, ["q", "3"]]]

    probes = [residual_expr(["axis", 0]), ["sub", ["cos", ["axis", 0]], ["q", "1/3"]]]
    probes += [residual_expr(["q", str(q)]) for q in ANCHORS]

    def residual(x):
        # Same expression tree and operation order as every registered F probe.
        return en.sin(x) - x / en.point(3)

    def make_header(name, bounds, budget, max_depth):
        return ledger.Header(
            problem=ledger.Problem(
                name,
                ["x"],
                "F(x) = sin(x) - x/3; F'(x) = cos(x) - 1/3; x in radians. "
                "Probes: F(X), F'(X), then F(q) in this exact anchor order: "
                + ", ".join(map(str, ANCHORS)) + ". No reduction is used.",
                probes,
            ),
            domain=box.Box([bounds], backend=backend),
            claim="Count all real zeros of F in this closed position interval. "
                  "A roots=1 leaf has a strictly signed derivative and either "
                  "an exact-zero interior anchor or opposite strict signs at "
                  "two distinct anchors within the leaf. NO_SOLUTION requires "
                  "a strict F(X) sign, or a strict derivative and equal strict "
                  "signs at both actual endpoints. Sum positive leaf counts "
                  "only as a total if excluded and undecided are both zero; "
                  "otherwise the sum is only a lower bound.",
            excluded="なし",
            conventions=ledger.Conventions(
                "Include both endpoints of the original domain and every leaf. "
                "Shared faces belong to both interval enclosures. Count a "
                "root only if strictly inside its leaf; NO_SOLUTION applies "
                "to the entire closed leaf. Any unresolved possible boundary "
                "root remains undecided at the stated stopping limit.",
                "F is smooth throughout this domain. A derivative interval "
                "containing zero does not establish singularity or absence "
                "of roots; split or leave undecided.",
            ),
            budget=budget,
            limits=f"Maximum outer midpoint-bisection depth {max_depth}, "
                   "root at depth 0, only axis 0. At most one interval "
                   "residual test, one interval derivative test, and ten "
                   "fixed-anchor residual tests per classifier call. Inner "
                   "search and its call limit: なし. No new anchors or "
                   "precision changes during a run. If still inconclusive "
                   "at the depth cap, return UNDECIDED/DEPTH. Driver budget "
                   "exhaustion produces UNDECIDED/BUDGET.",
            precision_bits=PRECISION_BITS,
        )

    def classifier_for(header, max_depth):
        reasons = {}

        def classify(tile):
            key = tuple((str(lo), str(hi)) for lo, hi in tile.bounds)
            x, = en.from_box(tile)
            fx = residual(x)
            if sign(fx) in (Sign.NEG, Sign.POS):
                reasons[key] = "NO_SOLUTION: 0 is outside the recorded interval F(X)"
                return cover.NO_SOLUTION

            slope = sign(en.cos(x) - en.point("1/3"))
            if slope in (Sign.NEG, Sign.POS):
                lo, hi = (Fraction(str(q)) for q in tile.bounds[0])
                signs = {q: sign(residual(en.point(str(q))))
                         for q in ANCHORS if lo <= q <= hi}
                for q, state in signs.items():
                    if state == Sign.EXACT_ZERO and lo < q < hi:
                        reasons[key] = f"roots=1: F({q}) is exactly zero, {q} is " \
                                       f"strictly interior, and F'(X) is {slope.name}"
                        return cover.DECIDED("roots=1")

                orientation = (Sign.NEG, Sign.POS) if slope == Sign.POS else (Sign.POS, Sign.NEG)
                anchor_items = list(signs.items())
                for (qa, sa), (qb, sb) in zip(anchor_items, anchor_items[1:]):
                    if (sa, sb) == orientation:
                        reasons[key] = f"roots=1: F({qa}) is {sa.name}, F({qb}) " \
                                       f"is {sb.name}, and F'(X) is {slope.name}; " \
                                       "continuity gives an interior root, " \
                                       "strict monotonicity gives uniqueness"
                        return cover.DECIDED("roots=1")

                if lo in signs and hi in signs and signs[lo] == signs[hi] \
                        and signs[lo] in (Sign.NEG, Sign.POS):
                    reasons[key] = "NO_SOLUTION: strict monotonicity and the same " \
                                   "strict F sign at both actual closed endpoints"
                    return cover.NO_SOLUTION

            if depth(header.domain, tile) >= max_depth:
                reasons[key] = "UNDECIDED/DEPTH: sufficient sign/monotonicity tests " \
                               "remain inconclusive at the registered depth cap"
                return cover.UNDECIDED("DEPTH")
            return cover.SPLIT(0)

        return classify, reasons

    # A fresh local repository records exact declaration bytes and this script.
    prereg = output / "prereg"
    prereg.mkdir()
    shutil.copyfile(Path(__file__).resolve(), prereg / "run_tasks.py")
    (prereg / "source_zip_sha256.txt").write_text(archive_sha + "  geoenclosure-0.3.2.zip\n", encoding="utf-8")
    empty_template = output / "empty_git_template"
    empty_template.mkdir()
    git_env = os.environ.copy()
    git_env["GIT_CONFIG_NOSYSTEM"] = "1"
    git_env["GIT_CONFIG_GLOBAL"] = os.devnull
    git_env["GIT_TERMINAL_PROMPT"] = "0"

    def git(*args, binary=False):
        command = ["git", "-c", "user.name=GeoEnclosure offline trial",
                   "-c", "user.email=geoenclosure-trial@users.noreply.github.com",
                   "-c", "commit.gpgsign=false", "-c", "core.hooksPath=" + str(empty_template),
                   "-C", str(prereg), *args]
        result = subprocess.run(command, check=True, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, env=git_env)
        if result.stderr:
            print(result.stderr.decode(), end="")
        return result.stdout if binary else result.stdout.decode().strip()

    git("init", "--quiet", "--template=" + str(empty_template))
    registrations = []

    def register(label, header):
        data = ledger.header_bytes(header)
        filename = label + "_header.jsonl"
        path = prereg / filename
        with path.open("xb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        git("add", "--", "run_tasks.py", "source_zip_sha256.txt", filename)
        print(git("commit", "-m", "Register " + label + " header and classifier before calculation"))
        ref = git("rev-parse", "HEAD")
        commit_time = git("show", "-s", "--format=%cI", ref)
        if git("show", ref + ":" + filename, binary=True) != data:
            raise ValueError("Registered and planned header bytes differ")
        if git("show", ref + ":run_tasks.py", binary=True) != Path(__file__).read_bytes():
            raise ValueError("Registered and running classifier scripts differ")
        record = {"run": label, "commit": ref, "commit_time": commit_time,
                  "header_sha256": hashlib.sha256(data).hexdigest(),
                  "script_sha256": digest(Path(__file__)),
                  "header_matches_git": True, "script_matches_git": True}
        registrations.append(record)
        print("PREREGISTRATION:", plain_json(record))
        return data

    def run_cover(label, header, max_depth, destination):
        registered = register(label, header)
        classifier, reasons = classifier_for(header, max_depth)
        print("\nCOVER BEGIN:", label, utc_now())
        start = time.perf_counter()
        summary = cover.run(header, classifier, out=destination)
        elapsed = time.perf_counter() - start
        ledger_path = destination / "ledger.jsonl"
        first_line = ledger_path.open("rb").readline()
        if first_line != registered:
            raise ValueError("Ledger first line differs from the registered header")
        print("COVER END:", label, "elapsed_seconds=", format(elapsed, ".6f"))
        print("Exact registered first-line match: True")

        # The documented public checker; explicitly select every leaf.
        indices = list(range(summary.total.leaves))
        report = check.verify(destination, leaves=indices, backend=header.backend)
        matches = Counter()
        for states in report.replay.values():
            if isinstance(states, str):
                matches[states] += 1
            else:
                matches.update(states)
        print("PACKAGE CHECK:", plain_json({
            "structure_accounting_hash": "PASS", "all_leaves_selected": indices,
            "replay_status_counts": dict(matches), "tiling_leaves": report.tiling.leaves,
            "tiling_splits": report.tiling.splits, "tiling_volume": str(report.tiling.volume),
        }))
        print("Checker scope: observations and accounting; it does not rerun or validate the classifier.")

        rows = [json.loads(line) for line in ledger_path.read_text(encoding="utf-8").splitlines()]
        leaves = rows[1:]
        roots = 0
        root_boxes = []
        for index, row in enumerate(leaves):
            key = tuple(tuple(pair) for pair in row["box"])
            explanation = reasons.get(key, "UNDECIDED/BUDGET: the driver did not visit this box")
            print(f"LEAF {index}: box={row['box']} depth={len(row['path'])} "
                  f"decision={row['decision']} label={row['label']} "
                  f"reason_code={row['reason_code']}; {explanation}")
            if row["decision"] == "DECIDED":
                match = re.fullmatch(r"roots=([1-9][0-9]*)", row["label"])
                if not match:
                    raise ValueError("Unexpected root-count label")
                roots += int(match[1])
                root_boxes.append(row["box"])

        totals = {}
        for category in ("claimed", "excluded", "undecided", "total"):
            group = getattr(report.summary, category)
            totals[category] = {"leaves": group.leaves,
                                "leaf_fraction": str(group.leaf_fraction),
                                "volume": str(group.volume),
                                "volume_fraction": str(group.volume_fraction)}
        complete = summary.excluded.leaves == 0 and summary.undecided.leaves == 0
        outcome = {"run": label, "evidence_grade": "DIAGNOSTIC_ONLY",
                   "root_count_kind": "total" if complete else "lower_bound",
                   "roots": roots, "root_boxes": root_boxes, "totals": totals,
                   "calls": summary.calls, "budget": summary.budget,
                   "budget_fraction": str(Fraction(summary.calls, summary.budget)),
                   "max_leaf_depth": max(len(row["path"]) for row in leaves),
                   "ledger_sha256": summary.ledger_sha256,
                   "replay_status_counts": dict(matches), "elapsed_seconds": elapsed}
        print("RESULT:", plain_json(outcome))
        print("\nPACKAGE-GENERATED CLAIMS BEGIN")
        print((destination / "CLAIMS.md").read_text(encoding="utf-8"), end="")
        print("PACKAGE-GENERATED CLAIMS END\n")
        return outcome

    # Register and run a small pilot first, as instructed by the README.
    pilot_header = make_header("Pilot: sin(x) = x/3 on [-3, 1/2]", (-3, "1/2"), PILOT_BUDGET, PILOT_DEPTH)
    pilot = run_cover("pilot", pilot_header, PILOT_DEPTH, output / "pilot")
    # Budget/depth selection is fixed in this preregistered script and uses only
    # the completed pilot. No classifier or anchors are changed after the pilot.
    main_budget = max(63, 4 * pilot["calls"] + 1)
    main_depth = max(8, pilot["max_leaf_depth"] + 2)
    print("FULL-RUN LIMIT SELECTION:", plain_json({
        "rule": "budget=max(63,4*pilot_calls+1); depth=max(8,pilot_max_leaf_depth+2)",
        "budget": main_budget, "maximum_depth": main_depth,
        "pilot_undecided_leaves": pilot["totals"]["undecided"]["leaves"],
    }))
    main_header = make_header("sin(x) = x/3 on the closed interval [-3, 4]", (-3, 4), main_budget, main_depth)
    main = run_cover("main", main_header, main_depth, output / "result")
    (output / "registration.json").write_text(json.dumps(registrations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "run_summary.json").write_text(json.dumps({"pilot": pilot, "main": main}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    git("bundle", "create", str(output / "registration.bundle"), "--all")
    print("Completed UTC:", utc_now())
    print("Final result:", main["roots"], main["root_count_kind"], "roots; DIAGNOSTIC_ONLY")
    print("RUN STATUS: SUCCESS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_path", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="New output directory; existing directories are refused")
    args = parser.parse_args()
    archive = args.zip_path.resolve(strict=True)
    output = args.out.resolve()
    output.mkdir(parents=True, exist_ok=False)
    stdout, stderr = sys.stdout, sys.stderr
    status = 0
    with (output / "console_output.txt").open("x", encoding="utf-8", newline="\n") as log:
        sys.stdout, sys.stderr = Tee(stdout, log), Tee(stderr, log)
        try:
            execute(archive, output)
        except Exception:
            traceback.print_exc()
            print("RUN STATUS: FAILED")
            status = 1
        finally:
            sys.stdout.flush()
            sys.stderr.flush()
            sys.stdout, sys.stderr = stdout, stderr
    return status


if __name__ == "__main__":
    raise SystemExit(main())
