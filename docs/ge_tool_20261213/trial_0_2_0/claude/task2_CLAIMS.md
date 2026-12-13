# GeoEnclosure 0.2

    problem = Task 2: x^2+y^2=2, xy=1 on [-2,2]^2
    formula = F(x,y) = (x^2 + y^2 - 2, x*y - 1)
    axis 0 = x [-2,2]
    axis 1 = y [-2,2]
    claim = Count the real solutions of x^2 + y^2 = 2, xy = 1 in the closed box [-2,2] x [-2,2]. The sum of roots=1 leaves is a total count only if the undecided volume is 0; otherwise it is a lower bound restricted to the claimed leaves.
    boundaries = The domain is closed and its boundary is included. Leaves are closed boxes and adjacent leaves share faces. NO_SOLUTION asserts no root in the whole closed leaf. A leaf is labelled roots=1 only when the Krawczyk image lies strictly inside the leaf with q<1, which places its unique root in the open interior of that leaf; a root on a shared face or on the outer boundary is therefore never counted, and no root is counted in two leaves.
    singularities = The Jacobian ((2x,2y),(y,x)) has determinant 2(x^2-y^2) and is singular on |x|=|y|. No region is excluded; a box where Krawczyk is inconclusive is split, and at the depth limit it is recorded UNDECIDED with reason DEPTH.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 415 / 20000
    limits = Depth limit 24 bisections from the root (root depth 0), per box; inner call limit なし (one sign test and one Krawczyk test per classified box, no inner search).
    backend = stdlib
    ledger_sha256 = 74adcb4006f5efb5a2c6db33e883497ccfcea8d8fa406701caf9d72d204d0ce9

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 200 | 25/26 | 2097151/131072 | 2097151/2097152 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 8 | 1/26 | 1/131072 | 1/2097152 |
| 全体 total | 208 | 1 | 16 | 1 |

## 内訳

    主張 claimed NO_SOLUTION NO_SOLUTION 200 2097151/131072 2097151/2097152 -
    未決 undecided UNDECIDED DEPTH 8 1/131072 1/2097152 -
