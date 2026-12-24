# GeoEnclosure software 1.1 Guide

**For people, and for AIs, using it for the first time**

2026-12-24 · Katsushi Furuta (DAYBREAK) · English version

This guide takes you as far as making your first ledger and reading it. The promises in detail are in the Specification; every function is in `API.md` inside the zip, which is authoritative.

## 1. What the tool does

It examines the value of an expression **cell by cell**, not point by point.

> **Decide what to measure, enclose the values in intervals, read the signs, and leave each decision in a ledger.**

Suppose you want to say "there are 2 solutions for every b". Testing 1,000 values of b still leaves the gaps between them. GeoEnclosure takes a whole cell of b at once and returns an interval that is certain to contain the value. If that interval **does not contain 0**, the sign is settled for the whole cell. If its lower or upper end is 0, it cannot be called positive or negative throughout. If both ends are 0, the value is known to be 0.

The results fall into three classes. **Always report the three together.**

| Class | Meaning |
|---|---|
| **Claimed** | The answer is settled: "2 solutions", "the value is positive", "no solution" and so on |
| **Excluded** | Cells that were ruled out before the calculation, with a written reason |
| **Undecided** | Cells that could not be settled. The reason for stopping is kept |

**The grade of every result is `DIAGNOSTIC_ONLY`.** A ledger that passes the check is not a mathematical proof.

## 2. Setting up

Python 3.10 or later is enough. No other package is needed, and the zip can be used without unpacking it.

```sh
export PYTHONPATH="$PWD/geoenclosure-1.1.0.zip"
python -m geoenclosure.selftest --backend stdlib
```

The first line is for macOS and Linux. In Windows PowerShell write `$env:PYTHONPATH = "$PWD\geoenclosure-1.1.0.zip"`.

If the exit code is 0 and the last line is `FAILURES 0`, the self-test has passed in this environment.

There are two backends. `stdlib` runs on Python alone. `arb` is available when `python-flint` 0.9.0 is installed, and is faster for heavy calculations. **Use one backend for the whole of a ledger.**

## 3. Enclosing values in intervals

```python
from geoenclosure import enclose as en
from geoenclosure.read import sign

with en.precision(64, backend="stdlib"):
    x = en.interval(1, 2)              # every x from 1 to 2
    y = en.sq(x) - en.point(2)         # x² − 2
    print(*y.bounds())
    print(sign(y).value)
    print(en.decimals(en.sqrtp(en.point(2)), 6))
```

```text
-1 2
CONTAINS_ZERO
('1.414213', '1.414214')
```

- `y` is an interval that contains x² − 2 wherever x lies between 1 and 2. Since [−1, 2] contains 0, the cell as a whole can be called neither positive nor negative (`CONTAINS_ZERO`). [0, 1] and [−1, 0] give the same answer. Only [0, 0] is `EXACT_ZERO`.
- Write `"1/10"`, not `0.1`. A computer's floating-point number cannot represent 0.1 exactly. To keep errors from entering unnoticed, all floating-point numbers are refused, including those such as `0.25` that happen to be exact.
- Use `decimals` for anything shown on a screen or in a table. It rounds the lower end towards −∞ and the upper end towards +∞. For example, −1/3 to two places becomes [−0.34, −0.33].

## 4. Your first ledger

**For each b with 0 ≤ b ≤ 4, how many distinct real solutions does t² + b t + 1 = 0 have?**

The sign of the discriminant D = b² − 4 decides: none if it is negative, 2 if it is positive, and 1 (a double root) if it is 0. In this example only cells with a strict sign receive an answer.

Running the program creates a folder `result`. If a file or folder of that name already exists, give another name in `out`, and use the same name in the next section.

```python
from geoenclosure import box, cover, enclose as en, ledger
from geoenclosure.expr import axis, sq, trees
from geoenclosure.read import Sign, sign

b = axis(0)
header = ledger.Header(
    problem=ledger.Problem(
        "Real solutions of a quadratic", ["b"], "t^2 + b t + 1 = 0, D = b^2 - 4",
        trees(sq(b) - 4),                                      # observation 0: D
        rules=[ledger.Rule("DECIDED", "roots=2", [(0, "POS")]),
               ledger.Rule("NO_SOLUTION", None, [(0, "NEG")])]),
    domain=box.Box([(0, 4)], backend="stdlib"),
    claim="Count the real solutions for each cell of b.",
    excluded="なし",                                            # the fixed word for "none"
    conventions=ledger.Conventions("Closed cells. A shared b belongs to both sides.",
                                   "D = 0 stays undecided."),
    budget=100,
    limits="Split down to width 1/4. Limit on inner calculations: なし.",
    format=ledger.FORMAT4)

def classify(tile):
    s = sign(ledger.evaluate(header, tile)[0])                 # the value the ledger will hold
    if s is Sign.POS:
        return cover.DECIDED("roots=2")
    if s is Sign.NEG:
        return cover.NO_SOLUTION
    low, high = tile.bounds[0]
    return cover.UNDECIDED("DEPTH") if high - low <= en.exact("1/4") else cover.SPLIT(0)

summary = cover.run(header, classify, out="result")
print("claimed", summary.claimed.leaves, "excluded", summary.excluded.leaves,
      "undecided", summary.undecided.leaves)
print("undecided fraction", summary.undecided.volume_fraction)
```

```text
claimed 6 excluded 0 undecided 2
undecided fraction 1/8
```

![Figure 1](figure/guide_example_en.png)

**Figure 1.** Top: D = b² − 4 and the box that encloses it on each cell. Bottom: the 8 leaves of the ledger. Only the two cells on either side of b = 2, where the interval of D contains 0, remain undecided.

The same 8 leaves as a table:

| Cell of b | Interval of D | Decision under these rules |
|---|---|---|
| [0, 1] | [−4, −3] | 0 solutions |
| [1, 3/2] | [−3, −7/4] | 0 solutions |
| [3/2, 7/4] | [−7/4, −15/16] | 0 solutions |
| [7/4, 2] | [−15/16, 0] | undecided |
| [2, 9/4] | [0, 17/16] | undecided |
| [9/4, 5/2] | [17/16, 9/4] | 2 solutions |
| [5/2, 3] | [9/4, 5] | 2 solutions |
| [3, 4] | [5, 12] | 2 solutions |

**The undecided fraction is measured by length.** The two undecided leaves have a combined length of 1/2; divided by the whole length 4, that is 1/8. Counted by leaves, the fraction would be 2/8 = 1/4.

`format` in the header is the ledger format. Three can be written: 0.3 (the default), 0.4 and 0.5. Here the rules of 0.4 check the sign of D. That the sign of D gives the number of solutions rests on the property of the discriminant of a quadratic. If you leave out the precision, it is 128 bits.

To check both the root windows and what lies outside them over a scanned range, use format 0.5: record the scan and its cover, state the required number in the `counts` of a rule, and replay every leaf. A person still has to check what the function, its derivative and the exclusion conditions mean. See section 7 of the Specification and section 10 of `LEDGER_FORMAT.md`.

**The two undecided leaves are not a failure.** At b = 2 we know that D = 0 and there is one real solution. Both neighboring closed cells have 2 as an end, so neither can satisfy a rule that D is positive, or negative, on the whole cell.

The program issues one `LedgerWarning`. An interval that is found for a leaf and attached to the ledger, such as a root window, is called a **witness**. The warning says that the rule for `roots=2` refers to neither a witness nor a count on a scan. Here the sign of the discriminant alone settles the answer, so the warning can stand. In a problem that uses root windows, check again whether the rule examines them.

## 5. Checking the ledger

The folder `result` holds two files: `ledger.jsonl`, the record leaf by leaf, and `CLAIMS.md`, the summary. One line checks every leaf. Its argument is the folder that holds the two files.

```sh
python -m geoenclosure.check result
```

It prints the following (the hash is left out).

```text
geoenclosure.check 1.1.0
ledger: geoenclosure/0.4, written by package 1.1.0, backend stdlib, 128 bits
ledger_sha256: …
leaves: 8 = claimed 6 + excluded 0 + undecided 2
replayed: 8 leaves; 0 were never evaluated in the run
claimed leaves with a rule: 0 referring to a witness or a count, 6 not; without a rule: 0
claimed leaves with a recomputed cover: 0
PASS
DIAGNOSTIC_ONLY: the ledger agrees with its own records. This is not a mathematical proof.
```

What is recomputed is the observations of the leaves that the run evaluated and, in format 0.5, every piece of the covers recorded for them. `classify` is not run, and witnesses such as root windows are not searched for again. Leaves that were never evaluated because the budget ran out are counted separately.

The check does not use the maker's program. **Whoever receives a ledger can therefore check it on their own machine.** What it examines is whether the record reproduces as written. Whether the question was put correctly is for a person to read and judge.

When `cover.run` has finished, the leaves have not yet been recomputed. After a production run, always run this line. Exit code 0 is a pass, 1 a failed check or an unreadable file, and 2 a usage error. If it fails, keep the output and look for the cause.

## 6. Two common patterns

### Counting roots (one variable)

```python
from geoenclosure import enclose as en, roots1d

p = lambda x: en.horner([1, -3, 0, 1], x)       # x³ − 3x + 1 (lowest degree first)
dp = lambda x: en.horner([-3, 0, 3], x)         # its derivative
with en.precision(64, backend="stdlib"):
    r = roots1d.isolate(-2, 2, p, dp, max_depth=20, max_evals=2000)
    print(r.complete, len(r.windows))
```

```text
True 3
```

This assumes, as here, that the function is continuously differentiable on the range and that `p` and `dp` enclose the values of the function and of its derivative. If `complete` is `True`, each window holds exactly one simple root in its interior and the range examined holds no other root. If it is `False`, the number of roots is undecided. The reason is in `r.reason` and `r.detail`.

### Checking for a valley (positive definiteness)

```python
from geoenclosure import enclose as en, matrix

with en.precision(64, backend="stdlib"):
    e = lambda v: en.interval(en.exact(v) - en.exact("1/100"), en.exact(v) + en.exact("1/100"))
    H = [[e(5), e(2)], [e(2), e(1)]]            # matrix of second derivatives, with widths
    print(bool(matrix.definite(H)))
    print(bool(matrix.definite(H, matrix.suggest(H))))
```

```text
False
True
```

Let a function be twice continuously differentiable. **At a point where the gradient is 0 (a stationary point)**, if the matrix of second derivatives is positive definite, the point is a strict local minimum. The calculation above establishes only that the matrix is positive definite. That the box holds a stationary point has to be shown separately, for example with `krawczyk.test` applied to the gradient (see section 4 of `API.md`). The first `False` means "not shown this way"; it does not mean "not positive definite". With the transformation proposed by `suggest`, the second line shows it.

## 7. Deciding what to measure

This is the part the tool does not decide for you. **Before the calculation, write down these seven things.**

1. **Question**: the number of what, or the sign of what, do you want to know?
2. **Quantity to measure**: which quantity gives the answer once its sign is read? (The discriminant, in the example above.)
3. **Range**: which box is examined?
4. **What to leave out**: places excluded in advance, such as the neighborhood of a singularity, with the reasons
5. **Boundaries**: how is a solution at the edge of a cell counted?
6. **Limits**: how many evaluations, and how fine a subdivision?
7. **Answer check**: on which problem with a known answer will the same setup be tried first?

Before the calculation starts, save the program and the header returned by `ledger.header_bytes(header)`, and record their hashes somewhere else as well. After the run, compare the first line of `ledger.jsonl`, including its final newline, byte by byte with the saved header. Check too that the conditions are those of the approved design.

When many cells stay undecided, ask **whether a different quantity could be measured** before splitting further. The same expression can give intervals of very different width when it is factored differently or written in other coordinates.

## 8. Where people stumble

| What was done | What happens | Do this instead |
|---|---|---|
| Wrote `0.25` | It is refused | Write `"1/4"` |
| Put results in a table with `float` or `round` | The interval may miss the true value | `en.decimals(x, places)` |
| Rounded a very small number with `dyadic` | On the given grid it becomes 0, or very wide compared with the value | `en.coarsen(x, significant_bits)`. For the difference see section 4 of the Specification and section 2 of `API.md` |
| Read undecided as "no solution" | Wrong | Undecided means "not known". Report the fraction |
| Reported claims without mentioning exclusions | It looks as if only the convenient range was examined | Give claimed, excluded and undecided together |
| Added up root counts of neighboring cells | Wrong: each cell has its own b | Do not add them |
| A root lies at the end of the range given to `roots1d.isolate` | The number of roots cannot be settled | Keep the original range and the rule for its ends. If you widen only the search, check separately whether each root belongs to the original range. If that cannot be settled, leave it undecided |
| Read `PASS` as a proof | Wrong | It says only that the record reproduces as written |

## 9. Letting an AI use it

For consulting on a design, running a calculation and making an independent check, use the **prompt collection** (`GeoEnclosure_software_1.1_AI_Prompts_EN.md`). For a quick try, give the AI the zip and paste this:

```
First read README.md, API.md and LEDGER_FORMAT.md in the attached GeoEnclosure zip.
Before calculating, show me the question, the quantity to measure, the range, the exclusions, the boundary rules, the limits and the answer check. Do not run the calculation until I approve.
Keep to the approved conditions. Report claimed, excluded and undecided together, by number of leaves and by fraction of volume.
Write the production ledger to a new folder named result, and check every leaf with this command:
python -m geoenclosure.check result --leaves all
Show the command's output and exit code as they are. If the check failed or was not run, say so. The grade of the result is DIAGNOSTIC_ONLY.

Question: [ ]
```

**Deciding what to measure is a person's work.** If you leave that entirely to the AI, you may not notice that your question has been replaced by one that is easier to answer. For results that matter, have a different maker solve the problem without this package, and compare.

## 10. Where not to use it

- Do not make it the only basis for a decision that affects safety, human life or money.
- Do not use "GeoEnclosure approved it" to lend authority to a conclusion. It is not a certification or guarantee.
- A ledger received from someone else can be checked as data. **Read a program before you run it, and run it in isolation.**

The package and documents come without warranty, and responsibility for any result lies with the user. For details read the Warnings in `README.md` inside the zip.

---

Documents: CC BY 4.0. Package: MIT. Draft, figure, English version and the parts added in software 1.1: Claude (Anthropic). Software 1.0: ChatGPT (OpenAI). Reviews of the Japanese version: Gemini (Google) and Codex (OpenAI, which also proposed revised wording). Policy, rulings and the decision to publish: the author.
