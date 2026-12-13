# GeoEnclosure 0.2

    problem = Task 3: e^x = 3x on [0,3]
    formula = F(x) = exp(x) - 3x
    axis 0 = x [0,3]
    claim = Count the real solutions of e^x = 3x in the closed interval [0,3]. The sum of roots=1 leaves is a total count only if the undecided length is 0.
    boundaries = The domain is closed and its boundary is included. Leaves are closed boxes and adjacent leaves share faces. NO_SOLUTION asserts no root in the whole closed leaf. A leaf is labelled roots=1 only when the Krawczyk image lies strictly inside the leaf with q<1, which places its unique root in the open interior of that leaf; a root on a shared face or on the outer boundary is therefore never counted, and no root is counted in two leaves.
    singularities = F'(x) = e^x - 3 vanishes at x = ln 3; no region is excluded; a box where Krawczyk is inconclusive is split, and at the depth limit it is recorded UNDECIDED with reason DEPTH.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 19 / 2000
    limits = Depth limit 30 bisections from the root (root depth 0), per box; inner call limit なし (one sign test and one Krawczyk test per classified box, no inner search).
    backend = stdlib
    ledger_sha256 = 033a7da27a4987d542dea0c3d1c6d55e6749e787583f552fc616eb68516a0b8a

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 10 | 1 | 3 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 10 | 1 | 3 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 2 27/32 9/32 roots=1
    主張 claimed NO_SOLUTION NO_SOLUTION 8 69/32 23/32 -
