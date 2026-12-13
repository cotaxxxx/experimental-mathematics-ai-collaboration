# GeoEnclosure 0.2.0 — run notes and documentation feedback

## Scope and execution

- Input: uploaded `geoenclosure-0.2.0(1).zip`, SHA-256 `4bdef9129c0fe54de135a174dd990d179dc9140a6422cd34c335a701778a7c7f`.
- Used the attached archive directly on the Python import path; consulted README.md, API.md and LEDGER_FORMAT.md only. No web, package installations, external mathematical sources, remote Git or prior problem solutions. No changes to package code.
- Python 3.13.5; python-flint absent, so backend stdlib throughout, precision 128 bits. No Arb run or cross-version acceptance testing claimed.
- For each task, the package self-test completed first (38 tests, FAILURES 0, exit status 0). The header and script were committed to a local isolated Git repository before calling cover.run. The registered Git header bytes were compared to the planned and actual ledger header. The local timestamp is not independent proof of preregistration time. No task cover was rerun.
- Common choices: 8191 outer calls, maximum depth 40, longest side split with lowest-axis tie break, no inner subsearch. Both faces of every tile included in interval calculations. Claim positive count only for roots strictly interior to their tile; root-free leaves exclude even boundary roots. If no test succeeds, split or report DEPTH. The package handles BUDGET.
- The canonical CLAIMS.md files are unchanged package outputs. The decision traces and replay JSON files are supplemental caller records, not a change to ledger format.

## Results

| Task | Root count (DIAGNOSTIC_ONLY) | Claimed leaves / volume | Excluded leaves / volume | Undecided leaves / volume | Calls | Replay |
|---|---:|---|---|---|---:|---|
| 1 | 4 | 24 / 36 | 0 / 0 | 0 / 0 | 47 | 144 INTERVAL_MATCH (24 leaves) |
| 2 | 2 | 2 / 16 | 0 / 0 | 0 / 0 | 3 | 10 INTERVAL_MATCH (2 leaves) |
| 3 | 2 | 10 / 3 | 0 / 0 | 0 / 0 | 19 | 20 INTERVAL_MATCH (10 leaves) |

All claimed leaf and volume fractions are 1; excluded and undecided fractions are 0. No exclusion was declared. No unvisited, state-only, depth-limited, or otherwise undecided leaf. The package's structure/accounting check passed separately from full numerical replay in every task.

Task 1: Original two residuals and Jacobian; 18 leaves have a strict residual sign, 2 have strict Krawczyk separation, 4 have a strictly interior Krawczyk image and q_upper < 1 (one root each). Root-free area 135/4; root-containing area 9/4. Zero-based root leaves: 3,6,17,20. Closed boxes, with roots strictly interior: [-9/4,-3/2] x [-3/4,0]; [-3/4,0] x [-9/4,-3/2]; [0,3/4] x [3/2,9/4]; [3/2,9/4] x [0,3/4].

Task 2: The original equations are used for the residual probes, but the caller supplies an exact real zero-set reduction, declared in the header before the run. For F1=x²+y²-2 and F2=xy-1, F1-2F2=(x-y)². Every real zero lies on x=y=t, with t²=1; conversely this gives both residuals zero. Intersect the two coordinate ranges and evaluate t²-1. On [-2,0] it is strictly decreasing and its endpoint residuals are 3,-1. On [0,2] it is strictly increasing and the endpoint residuals are -1,3. Each interval contains exactly one strictly interior root by continuity and strict monotonicity. The two original two-dimensional leaves [-2,0] x [-2,2] and [0,2] x [-2,2] therefore each contain one root; their common face x=0 contains none. There are no separate root-free leaves; this does not mean every point is a root. This is not a Krawczyk certificate for the singular original system and does not test the ability to isolate singular roots automatically.

Task 3: F=exp(x)-3x and J=exp(x)-3. One leaf has strict residual sign, seven have strict Krawczyk separation, two have strict Krawczyk inclusion and q_upper < 1. Root-free length 69/32; root-containing length 27/32. Zero-based root leaves 0,5: [0,3/4], [3/2,51/32], with roots strictly interior.

The counts are obtained by summing the roots=1 labels on a complete cover; strict interior containment prevents duplicate face roots. Verification reproduces the recorded probe intervals and accounting, not arbitrary caller mathematics. The supplementary trace records the Krawczyk image, q_upper and endpoint signs; a post-run exact rational check of terminal traces confirmed that each stored strict decision inequality holds and that residuals agree with ledger probes. This is not an independent recalculation of Krawczyk images or a higher evidence grade.

## Documentation ambiguities, design choices and difficulties (complete observed list)

1. Initial request had no accessible attachment. The second upload resolved this. No substitute package was used.
2. python-flint was unavailable. The documented offline stdlib fallback worked without installation. No issue with the exponential domain on [0,3].
3. An initial tool invocation using a streaming session was rejected by the execution environment before the script or cover ran. A normal synchronous invocation succeeded; no cover or self-test was repeated because of this.
4. API section 2 does not explicitly list the Interval.bounds() method in its public-method table; README's exp/logp example demonstrates it. Used that documented example for the trace. It worked. Suggest adding its exact signature and return types to API.md.
5. The package is a driver, not an automatic root solver; the caller must supply equations, derivatives, domain-specific counting logic, and singularity treatment. Task 2 required the explicit real diagonal reduction above. The original Jacobian determinant is 2(x²-y²), zero on the diagonal, so a direct regular-root Krawczyk claim would be inappropriate. No such attempt or claim was made.
6. The docs require shared-face ownership but do not supply a general mechanism for boundary roots. The chosen conservative convention is strict interior positive claims only, even on the external domain boundary. Had an actual boundary root remained, this convention could produce an undecided leaf. In these three runs none did; all domain faces were covered by the established classifications. The classifier receives Box, not path/depth; the outer depth is inferred exactly from ratios of original side widths to tile widths. This is a caller design choice, not a package limitation on tiling.
7. The documents specify fixed probes and say the checker does not re-run classify. There is no documented probe for the dynamically generated Krawczyk image, q_upper, or tile endpoint values. A separate trace records these, and its stored strict inequalities were checked, but the package checker itself does not validate those certificates or count labels. Suggest a documented certificate/replay extension if such validation is desired.
8. The fixed summary template aggregates leaves and volumes rather than summing root counts into a separate total. Kept the canonical CLAIMS.md exactly as generated; report the sum of root labels separately. Root-free areas count as claimed, not excluded; area is not a root count.
9. The README recommends a Git registration and explains why a ledger hash is not evidence of timing. Used a local Git history and retained header hashes and commit times; no externally trusted timestamp or remote registration claimed. Budget, depth, and split rule were chosen by the caller and recorded before calculation.
10. The API describes broader acceptance testing on two Python versions and both backends; this exercise only ran the actual available Python/stdlib combination per task. No claim of broader acceptance compliance.

No additional package exceptions, unclear runtime states, or computational blockers encountered after the successful attachment. All three task covers completed on the first actual attempt.

## Reproduce

Use the original supplied ZIP (not included in this result bundle). Example: `python -u run_tasks.py --zip /path/to/geoenclosure-0.2.0.zip --out new_results > console_output.txt 2>&1`. The script chooses the available documented backend; reproducing these exact ledgers requires stdlib, 128 bits. Local Git must be installed for the optional registration protocol used by the script. The registration bundle contains the actual three local commits. `console_output.txt` is the complete stdout/stderr of the successful run, including the self-tests, Git registration, coverage, replay counts, and canonical summaries. Earlier attachment and tool-launch blockers are documented above, not represented as package run output.
