# GeoEnclosure 0.2

    problem = Task 1
    formula = F=(x^2+y^2-4,xy-1); probes F1,F2 and row-major Jacobian 2x,2y,y,x.
    axis 0 = x [-3,3]
    axis 1 = y [-3,3]
    claim = Count distinct real zeros over the entire original closed domain; sum positive leaf counts only as a complete count if no leaves are excluded or undecided.
    boundaries = Include every outer endpoint. Enclose both sides of each shared face; claim a positive count only when all roots in a leaf are strictly interior. NO_SOLUTION excludes even face roots. Otherwise split or mark undecided; a complete cover cannot double-count roots.
    singularities = No domain singularities; failed or singular Krawczyk test is inconclusive, not exclusion.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 47 / 8191
    limits = No inner subsearch; at most one Krawczyk test per visited tile (tasks 1 and 3) or one diagonal intersection and endpoint straddle test (task 2); outer depth at most 40 bisections from depth 0; inconclusive terminal tiles marked DEPTH.
    backend = stdlib
    ledger_sha256 = de85836b6cf43b80aac29f1f2574156d4d25db751b8a6f0d49ca426a32d6426b

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 24 | 1 | 36 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 24 | 1 | 36 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 4 9/4 1/16 roots=1
    主張 claimed NO_SOLUTION NO_SOLUTION 20 135/4 15/16 -
