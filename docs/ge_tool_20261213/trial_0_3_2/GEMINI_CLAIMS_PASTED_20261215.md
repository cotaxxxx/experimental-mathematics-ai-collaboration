# GeoEnclosure 0.3

    problem = Solutions of sin(x) = x/3 on [-3, 4]
    formula = F(x) = sin(x) - x/3 (x in radians), F'(x) = cos(x) - 1/3
    axis 0 = x [-3,4]
    claim = Count the real solutions of sin(x) = x/3 (x in radians) in the closed interval [-3, 4].
    boundaries = Closed domain [-3, 4]. Assign roots=1 only when Krawczyk certifies a strictly interior unique root (KStatus.UNIQUE_ROOT); assign NO_SOLUTION only when interval enclosure of F(x) excludes 0 or Krawczyk returns KStatus.NO_ROOT.
    singularities = No singular roots expected; any leaf still unresolved at max_depth=20 is left UNDECIDED with reason DEPTH.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 17 / 200
    limits = max_depth=20 (outer bisection depth)
    backend = stdlib
    ledger_sha256 = 63dd9c4de4f8642b19524e9dc16ea2fadcec9a3462a75330ce2e92b2c6109ff8

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 9 | 1 | 7 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 9 | 1 | 7 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 3 35/16 5/16 roots=1
    主張 claimed NO_SOLUTION NO_SOLUTION 6 77/16 11/16 -
