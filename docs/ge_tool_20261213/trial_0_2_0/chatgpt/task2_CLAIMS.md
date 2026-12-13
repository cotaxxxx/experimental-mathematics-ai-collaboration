# GeoEnclosure 0.2

    problem = Task 2
    formula = F=(x^2+y^2-2,xy-1); F1-2F2=(x-y)^2, so real zeros equivalent to x=y=t,t^2=1; probes F1,F2,x-y,I=clip(x,y),I^2-1.
    axis 0 = x [-2,2]
    axis 1 = y [-2,2]
    claim = Count distinct real zeros over the entire original closed domain; sum positive leaf counts only as a complete count if no leaves are excluded or undecided.
    boundaries = Include every outer endpoint. Enclose both sides of each shared face; claim a positive count only when all roots in a leaf are strictly interior. NO_SOLUTION excludes even face roots. Otherwise split or mark undecided; a complete cover cannot double-count roots.
    singularities = Original Jacobian singular at roots; exact real diagonal reduction. On a signed diagonal interval, t^2 is strictly monotone. Opposite strict endpoint signs certify one interior zero; empty intersection or strict diagonal residual certifies no root.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 3 / 8191
    limits = No inner subsearch; at most one Krawczyk test per visited tile (tasks 1 and 3) or one diagonal intersection and endpoint straddle test (task 2); outer depth at most 40 bisections from depth 0; inconclusive terminal tiles marked DEPTH.
    backend = stdlib
    ledger_sha256 = 786e892441dc48db38b9310ff8d8c48d0f3c5cc70dbb221e6450bfa1656e6767

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 2 | 1 | 16 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 2 | 1 | 16 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 2 16 1 roots=1
