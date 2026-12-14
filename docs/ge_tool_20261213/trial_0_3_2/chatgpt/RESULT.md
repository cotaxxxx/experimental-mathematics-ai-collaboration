# sin(x) = x/3 on the closed interval [-3, 4]

Run date: 2026-12-15, Asia/Tokyo. All angles are in radians.

## Supported result

The completed ledger supports a **total of 3 solutions**, with the package's
evidence grade **DIAGNOSTIC_ONLY**. The complete closed interval was covered;
there are no excluded or undecided leaves.

The numerical evidence comes from the unedited package-generated ledger and
CLAIMS pair. Successful self-tests and replay do not promote this result to a
mathematical proof or certification. The package checker verifies structure,
accounting, the summary/hash relationship, and selected interval observations;
it does not validate the caller's mathematical reasoning.

## Claim, exclusions, and unresolved region

In one dimension, the reported volume is interval length. The denominator is
the entire domain, whose length is 7.

| Category | Leaves | Leaf fraction | Length | Length fraction |
|---|---:|---:|---:|---:|
| Claimed | 7 | 1 | 7 | 1 |
| Excluded | 0 | 0 | 0 | 0 |
| Undecided | 0 | 0 | 0 | 0 |
| Total | 7 | 1 | 7 | 1 |

The claimed category contains three roots=1 leaves and four NO_SOLUTION
leaves. The former have total length 35/8 (5/8 of the domain); the latter have
total length 21/8 (3/8 of the domain). These lengths describe the classified
regions, not a length assigned to the roots themselves.

No exclusion was declared: the header uses the required literal "なし".
There are no undecided reasons to report because no undecided leaf occurred.
Neither the depth cap nor the outer call budget was reached.

## Why each leaf has its recorded decision

Let F(x) = sin(x) - x/3 and F'(x) = cos(x) - 1/3. Every sign in the table below
is read from the ledger's recorded interval endpoints, not a floating-point
approximation.

| Leaf | Closed interval | Decision | Recorded reason |
|---:|---|---|---|
| 0 | [-3, -5/4] | roots=1 | F'(X) < 0, F(-3) > 0, and F(-17/8) < 0 |
| 1 | [-5/4, -13/16] | NO_SOLUTION | The entire F(X) interval is strictly negative |
| 2 | [-13/16, -3/8] | NO_SOLUTION | The entire F(X) interval is strictly negative |
| 3 | [-3/8, 1/2] | roots=1 | F'(X) > 0 and F(0) is exactly [0,0], with 0 strictly interior |
| 4 | [1/2, 11/8] | NO_SOLUTION | The entire F(X) interval is strictly positive |
| 5 | [11/8, 9/4] | NO_SOLUTION | The entire F(X) interval is strictly positive |
| 6 | [9/4, 4] | roots=1 | F'(X) < 0, F(9/4) > 0, and F(25/8) < 0 |

For leaves 0 and 6, continuity gives existence strictly between the two
anchors, and the strictly negative derivative gives uniqueness on the whole
closed leaf. For leaf 3, the exact-zero interior anchor gives existence and the
strictly positive derivative gives uniqueness. The remaining four leaves are
root-free because their residual intervals exclude zero.

Consequently the three roots are located in (-3, -17/8), at 0, and in
(9/4, 25/8), respectively. These are brackets supported by the recorded
observations; no additional decimal approximation is claimed.

The closed leaves meet only at endpoints and cover [-3,4] without gaps. Each
counted root is strictly inside its leaf, and all other leaves are root-free
including their boundaries. Thus no root is duplicated on a shared face, and
neither original endpoint is omitted. Under the README's position-space
counting rule, 1 + 1 + 1 is the total because excluded and undecided are zero.

A separate read-only review assessed every leaf from the recorded rational
intervals and the script. It found all seven decisions justified and confirmed
the dyadic paths, consecutive coverage, exact total length, header identity,
and call accounting. This review did not execute another cover or independently
validate the package's transcendental implementation.

## Execution and package verification

Only the supplied ZIP and its three specified documentation files were used
for the mathematical workflow. No website, external reference, or package
installation was used. The package itself was not modified.

- Python: 3.12.16.
- Backend: stdlib, because python-flint was unavailable.
- Precision: 128 bits; the documented irrational-result grid spacing is 2^-128.
- The package's self-test was the first numerical execution: 60 tests passed,
  FAILURES 0, exit status 0.
- The pilot on [-3,1/2] was registered separately, then covered in 7 of 31
  calls. It produced four claimed leaves, two roots, and no excluded or
  undecided leaves. All 48 observations matched during its checker replay.
- The full header and classifier were registered before the full cover.
  Exact header bytes were compared with the Git blob and later with the
  ledger's first line.
- Full cover: 13 of 63 classifier calls used (13/63, approximately 20.63%).
  Six internal split nodes plus seven visited leaves account for all 13 calls.
- Maximum leaf depth: 4; registered maximum depth: 8.
- Full cover elapsed time reported by the script: about 0.012716 seconds,
  excluding the subsequent explicit checker call. This is a single local
  timing observation, not a benchmark claim.
- The package's check.verify selected all seven leaves: structure, tiling,
  accounting, and summary/hash checks passed. Twelve registered probes per
  leaf produced **84 INTERVAL_MATCH** results, no state matches, and no
  unvisited leaves.

The complete, unabridged script output, including all self-test lines,
registration records, per-leaf explanations, and generated summaries, is in
console_output.txt. The main ledger and CLAIMS are the files at this bundle's
root. Pilot outputs are kept separately under pilot/.

## Reproduction

Keep the script and supplied ZIP together. From the extracted bundle, run:

```sh
python3 -I -S run_tasks.py geoenclosure-0.3.2.zip --out reproduction
```

Use a new output directory. The -S option prevents site packages from being
loaded, preserving this run's standard-library backend even on a system with
python-flint installed. The script needs Python 3.10 or later and local Git;
it does not access a network. It reruns the package self-test, registers a
pilot, runs and checks it, then separately registers, runs, and checks the full
problem. The new main pair appears in reproduction/result/.

The script refuses a ZIP whose SHA-256 differs from the supplied input.
Local commit timestamps and performance timings will change on reproduction;
they do not enter the ledger. The original registration history is preserved
in registration.bundle, with convenient commit/header identifiers in
registration.json and the exact declaration lines under prereg/.

## Identification

Supplied ZIP SHA-256:

```text
055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596
```

Main ledger SHA-256:

```text
1ceadf1706f89e3c261403a44e27e75dd0714b9136322332af44911548f8dd23
```

Main header SHA-256:

```text
ce245014c0db97a97f144f729bb6df841ccabd584fd3ac0c6a9f57edaa87770c
```

Executed script SHA-256:

```text
847fb0d2efbcae446170bb060731b558463646be93bf9907d6983f1ca390f616
```

Pilot registration: 9eb6512afe4d990135d18660b3b2345e5e310d56.

Full registration: 56e12ddf14b5dc89014f856d920c4f08082b00ac.

## Documentation relied upon

All references below are inside the supplied ZIP:

- README.md: "Start with a self-test", "Angles in radians", "Commit the
  header before calculation", "Interpreting counts and volumes", "Recover
  the bisection depth", and "When can you add root counts?".
- API.md: sections 1-3 and 5-7 for boxes, interval operations and signs,
  covers, declaration fields, and checker behavior.
- LEDGER_FORMAT.md: sections 1, 3-7 for categories, headers, leaves, exact
  tiling/call accounting, the fixed summary format, and replay expressions.

The complete list of encountered documentation issues and constraints is in
DOCUMENTATION_NOTES.md.
