# GeoEnclosure 0.3

    problem = sin(x) = x/3 on the closed interval [-3, 4]
    formula = F(x) = sin(x) - x/3; F'(x) = cos(x) - 1/3; x in radians. Probes: F(X), F'(X), then F(q) in this exact anchor order: -3, -17/8, -5/4, -3/8, 0, 1/2, 11/8, 9/4, 25/8, 4. No reduction is used.
    axis 0 = x [-3,4]
    claim = Count all real zeros of F in this closed position interval. A roots=1 leaf has a strictly signed derivative and either an exact-zero interior anchor or opposite strict signs at two distinct anchors within the leaf. NO_SOLUTION requires a strict F(X) sign, or a strict derivative and equal strict signs at both actual endpoints. Sum positive leaf counts only as a total if excluded and undecided are both zero; otherwise the sum is only a lower bound.
    boundaries = Include both endpoints of the original domain and every leaf. Shared faces belong to both interval enclosures. Count a root only if strictly inside its leaf; NO_SOLUTION applies to the entire closed leaf. Any unresolved possible boundary root remains undecided at the stated stopping limit.
    singularities = F is smooth throughout this domain. A derivative interval containing zero does not establish singularity or absence of roots; split or leave undecided.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 13 / 63
    limits = Maximum outer midpoint-bisection depth 8, root at depth 0, only axis 0. At most one interval residual test, one interval derivative test, and ten fixed-anchor residual tests per classifier call. Inner search and its call limit: なし. No new anchors or precision changes during a run. If still inconclusive at the depth cap, return UNDECIDED/DEPTH. Driver budget exhaustion produces UNDECIDED/BUDGET.
    backend = stdlib
    ledger_sha256 = 1ceadf1706f89e3c261403a44e27e75dd0714b9136322332af44911548f8dd23

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 7 | 1 | 7 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 7 | 1 | 7 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 3 35/8 5/8 roots=1
    主張 claimed NO_SOLUTION NO_SOLUTION 4 21/8 3/8 -
