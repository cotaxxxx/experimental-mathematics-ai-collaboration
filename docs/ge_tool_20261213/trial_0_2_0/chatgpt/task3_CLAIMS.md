# GeoEnclosure 0.2

    problem = Task 3
    formula = F=exp(x)-3x; probes F and derivative exp(x)-3.
    axis 0 = x [0,3]
    claim = Count distinct real zeros over the entire original closed domain; sum positive leaf counts only as a complete count if no leaves are excluded or undecided.
    boundaries = Include every outer endpoint. Enclose both sides of each shared face; claim a positive count only when all roots in a leaf are strictly interior. NO_SOLUTION excludes even face roots. Otherwise split or mark undecided; a complete cover cannot double-count roots.
    singularities = No domain singularities; failed or singular Krawczyk test is inconclusive, not exclusion.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 19 / 8191
    limits = No inner subsearch; at most one Krawczyk test per visited tile (tasks 1 and 3) or one diagonal intersection and endpoint straddle test (task 2); outer depth at most 40 bisections from depth 0; inconclusive terminal tiles marked DEPTH.
    backend = stdlib
    ledger_sha256 = 2bd8cc852bbe4aa42d2c2a2729d7c435cbeb527025e3ea4f8a52c87cfb55e28a

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 10 | 1 | 3 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 10 | 1 | 3 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 2 27/32 9/32 roots=1
    主張 claimed NO_SOLUTION NO_SOLUTION 8 69/32 23/32 -
