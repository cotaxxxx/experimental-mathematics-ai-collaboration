# Documentation notes and encountered constraints

Task: count the solutions of sin(x) = x/3 on the closed interval [-3, 4], using
only the supplied GeoEnclosure 0.3.2 ZIP and its README.md, API.md, and
LEDGER_FORMAT.md. No web search, external mathematical reference, package
installation, or package-source modification was used.

## Overall outcome

The task completed. There were no runtime errors, failed self-tests, failed
checker replays, or unresolved documentation blockers. Only the documented
public API was used for the mathematical computation.

## Documentation limitation actually encountered

### Adaptive endpoint tests cannot be expressed directly as probes

README.md, "Angles in radians", explains existence and uniqueness using
endpoint residual signs and an interval derivative sign. When translating this
to an adaptive cover, I needed to decide how to record the varying endpoints
for replay. The complete expression grammar in LEDGER_FORMAT.md §7 provides
whole-axis intervals and fixed rational constants but no operation extracting
the current leaf's lower endpoint, upper endpoint, or midpoint. It also has no
operation that directly records a Krawczyk result.

This is a limitation in expressiveness, not contradictory syntax. Recording
only F(X) and F'(X) would not, by itself, record the sign-change existence
evidence needed for the intended classifier.

Resolution: before any target-function calculation, declare ten fixed rational
anchors:

    -3, -17/8, -5/4, -3/8, 0, 1/2, 11/8, 9/4, 25/8, 4

The header registers twelve probes: F(X), F'(X), then F(q) for each anchor in
that order. The classifier accepts a root only when its existence can be read
from these registered anchors within the leaf, and a strict derivative sign
establishes uniqueness. Exact F(0) = [0,0] is used only when 0 is strictly
inside the leaf. Every quantity used for the successful decisions is therefore
present in the ledger and included in the package's replay.

The limitation remains relevant in other problems: if a finer leaf contains no
suitable registered anchors, further subdivision alone may not resolve it.
The script would retain an undecided leaf at the registered depth or budget
limit; it never adds anchors during a run. That situation did not occur here.

## Environment constraint encountered, with a documented resolution

python-flint was unavailable in the installed Python 3.12.16 environment.
The user and README.md explicitly permit the standard-library backend, so the
run used backend=stdlib with precision_bits=128. No installation was attempted.
This was an expected fallback, not a documentation defect or blocker.

## Details that required care but were clear in the documentation

These are included to distinguish implementation choices from actual
ambiguities. None remained unresolved.

1. **Ordinary self-test versus release acceptance matrix.** README.md's startup
   procedure was applied to the installed interpreter and available backend:
   60 tests, FAILURES 0, exit status 0. API.md's separate Python 3.11/3.13 and
   dual-backend release acceptance matrix was not claimed as executed.
2. **Predeclaration has two parts.** README.md asks for a Git registration of
   the classifier and exact header bytes, while cover.run also writes the
   header before its first classifier call. Both were performed for the pilot
   and full run. Local commit history and header hashes are retained.
3. **Depth is enforced by the caller.** The limits field is descriptive text.
   The script implements the registered cap using the README's exact
   width-ratio method; it does not assume cover.run enforces that text.
4. **A successful check does not validate classification logic.** API.md §7
   and LEDGER_FORMAT.md §7 explicitly limit replay to the registered
   observations. All leaves were selected for replay. A separate read-only
   assessment checked each decision against the recorded rational intervals;
   it did not independently reimplement the package's trigonometric arithmetic.
5. **The generated summary has a fixed byte format.** LEDGER_FORMAT.md §6
   requires the checker to regenerate CLAIMS.md exactly. The package-generated
   file was preserved unchanged; the interpretation is in RESULT.md instead.
6. **Leaf counts and root counts differ.** The README's position-space rule
   permits adding roots=1 only when the entire closed leaf has exactly one
   root, strictly inside it. NO_SOLUTION belongs to claimed, not excluded.
   The final result is seven claimed leaves containing three roots in total.

No other unclear documentation point or place where execution got stuck was
encountered during this task.
