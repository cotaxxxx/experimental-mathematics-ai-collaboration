# GeoEnclosure 0.2.0 — Execution report

**All three tasks completed successfully.** The covers have no excluded or undecided leaves. The package's own checker passed structural verification and numerical replay of every leaf.

The evidence grade remains **`DIAGNOSTIC_ONLY`**, in accordance with the package documentation.

## 1. Results

| Item | Task 1 | Task 2 | Task 3 |
|---|---:|---:|---:|
| Distinct solutions counted | **4** | **2** | **2** |
| Classifier calls | 47 | 3 | 19 |
| Total leaves | 24 | 2 | 10 |
| Leaves containing one root | 4 | 2 | 2 |
| Root-free leaves | 20 | 0 | 8 |
| Excluded leaves | 0 | 0 | 0 |
| Undecided leaves | 0 | 0 | 0 |
| Self-tests passed | 38/38 | 38/38 | 38/38 |
| Ledger checker | PASS | PASS | PASS |
| All-leaf numerical replay | PASS | PASS | PASS |

### Coverage

| Category | Task 1 (area) | Task 2 (area) | Task 3 (length) |
|---|---:|---:|---:|
| 主張 Claimed | 36 (100%) | 16 (100%) | 3 (100%) |
| 除外 Excluded | 0 | 0 | 0 |
| 未決 Undecided | 0 | 0 | 0 |

`NO_SOLUTION` leaves belong to the claimed category, not the excluded category.

## 2. Deliverables

**GeoEnclosure_0.2.0_three_tasks_results.zip[Download the complete results ZIP](sandbox:/mnt/data/GeoEnclosure_0.2.0_three_tasks_results.zip)**

The archive includes the original package-generated ledgers, claims, registered headers, local Git registration history, decision traces, replay results and SHA-256 manifest.

Individual files:

| Task | Ledger | Claims |
|---|---|---|
| Task 1 | ledger.jsonl[ledger.jsonl](sandbox:/mnt/data/ge_results/results/task1/ledger.jsonl) | CLAIMS.md[CLAIMS.md](sandbox:/mnt/data/ge_results/results/task1/CLAIMS.md) |
| Task 2 | ledger.jsonl[ledger.jsonl](sandbox:/mnt/data/ge_results/results/task2/ledger.jsonl) | CLAIMS.md[CLAIMS.md](sandbox:/mnt/data/ge_results/results/task2/CLAIMS.md) |
| Task 3 | ledger.jsonl[ledger.jsonl](sandbox:/mnt/data/ge_results/results/task3/ledger.jsonl) | CLAIMS.md[CLAIMS.md](sandbox:/mnt/data/ge_results/results/task3/CLAIMS.md) |

run_tasks.py[Python execution script](sandbox:/mnt/data/ge_results/run_tasks.py) · console_output.txt[Full console output](sandbox:/mnt/data/ge_results/console_output.txt) · NOTES.md[Detailed findings and documentation feedback](sandbox:/mnt/data/ge_results/NOTES.md)

## 3. Mathematical classification

### Task 1 — Four solutions

The original system and its Jacobian were supplied to the package's Krawczyk test.

| Root-containing box: x | y | Roots |
|---|---|---:|
| \([-9/4,-3/2]\) | \([-3/4,0]\) | 1 |
| \([-3/4,0]\) | \([-9/4,-3/2]\) | 1 |
| \([0,3/4]\) | \([3/2,9/4]\) | 1 |
| \([3/2,9/4]\) | \([0,3/4]\) | 1 |

Of the remaining 20 leaves, 18 were established as root-free by strict residual signs and two by Krawczyk separation.

### Task 2 — Two solutions

The original Jacobian is singular at the solutions. I therefore declared an exact algebraic reduction in the header before computation:

\[
F_1-2F_2
=x^2+y^2-2xy
=(x-y)^2.
\]

Every real solution must satisfy \(x=y=t\). The remaining equation becomes

\[
t^2-1=0.
\]

The package's interval operations established opposite endpoint signs on each of the two monotonic intervals.

| Diagonal interval | Left residual | Right residual | Roots |
|---|---:|---:|---:|
| \([-2,0]\) | 3 | −1 | 1 |
| \([0,2]\) | −1 | 3 | 1 |

The original two-dimensional domain was completely covered in three classifier calls.

**This result uses caller-supplied geometric reduction. It is not a successful Krawczyk test of the singular original system.**

### Task 3 — Two solutions

The package's `exp` operation and Krawczyk test were used with

\[
F(x)=e^x-3x,\qquad F'(x)=e^x-3.
\]

| Root-containing interval | Roots |
|---|---:|
| \([0,3/4]\) | 1 |
| \([3/2,51/32]\) | 1 |

Eight remaining leaves were established as root-free: one by strict residual sign and seven by Krawczyk separation.

## 4. Verification and execution conditions

| Parameter | Value |
|---|---|
| Package version | 0.2.0 |
| Python | 3.13.5 |
| Backend | `stdlib` |
| Precision | 128 bits |
| Budget per task | 8,191 calls |
| Maximum subdivision depth | 40 |
| Package modifications | None |
| Web searches | None |
| Cover retries | None |

Each header and the execution script were committed locally to Git before its cover began. The registered header bytes were identical to the corresponding actual ledger header.

All 174 recorded interval observations matched exactly during replay.

The checker validates tiling, accounting and recorded interval observations. It does **not** independently establish the correctness of arbitrary caller-supplied classification logic. Supplemental decision traces have therefore been retained.

## 5. Documentation ambiguities and difficulties

| No. | Issue | Resolution |
|---:|---|---|
| 1 | Initial ZIP attachment unavailable | Resolved by the second upload. |
| 2 | python-flint unavailable | Used the documented standard-library backend. |
| 3 | Initial streaming execution invocation rejected | Used synchronous execution. No computation had started. |
| 4 | `Interval.bounds()` is demonstrated in README but not explicitly listed in the API method table | Used the README example successfully. |
| 5 | Singular-root classification is not automatic | Supplied the exact diagonal reduction for Task 2. |
| 6 | No general automatic shared-face root ownership mechanism | Required strictly interior roots for positive claims. |
| 7 | Classifier receives a box rather than its subdivision depth | Derived depth from exact rational side-length ratios. |
| 8 | Fixed probes cannot directly record dynamically generated Krawczyk images and contraction bounds | Retained separate decision traces. |
| 9 | `CLAIMS.md` aggregates leaves and volumes rather than the global root count | Summed the positive root labels separately without modifying `CLAIMS.md`. |
| 10 | Local Git registration cannot independently authenticate registration time | Preserved the complete local registration history without claiming external timestamp verification. |

The budget, depth limit, subdivision rule and Task 2 reduction were decisions I made and registered before computation.

No further computational blockers or package exceptions were encountered.

**Final assessment: all three tasks achieved complete diagnostic coverage, with solution counts of 4, 2 and 2. No exclusions, no undecided leaves and no elevation beyond `DIAGNOSTIC_ONLY`.**