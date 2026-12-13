# GeoEnclosure 0.2

    problem = Task 1: x^2+y^2=4, xy=1 on [-3,3]^2
    formula = F(x,y) = (x^2 + y^2 - 4, x*y - 1)
    axis 0 = x [-3,3]
    axis 1 = y [-3,3]
    claim = Count the real solutions of x^2 + y^2 = 4, xy = 1 in the closed box [-3,3] x [-3,3]. The sum of roots=1 leaves is a total count only if the undecided volume is 0; otherwise it is a lower bound restricted to the claimed leaves.
    boundaries = The domain is closed and its boundary is included. Leaves are closed boxes and adjacent leaves share faces. NO_SOLUTION asserts no root in the whole closed leaf. A leaf is labelled roots=1 only when the Krawczyk image lies strictly inside the leaf with q<1, which places its unique root in the open interior of that leaf; a root on a shared face or on the outer boundary is therefore never counted, and no root is counted in two leaves.
    singularities = The Jacobian ((2x,2y),(y,x)) has determinant 2(x^2-y^2) and is singular on |x|=|y|. No region is excluded; a box where Krawczyk is inconclusive is split, and at the depth limit it is recorded UNDECIDED with reason DEPTH.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 47 / 20000
    limits = Depth limit 24 bisections from the root (root depth 0), per box; inner call limit なし (one sign test and one Krawczyk test per classified box, no inner search).
    backend = stdlib
    ledger_sha256 = eaf3c13755f689ea2f38db4b2d7e908d2eae611d8ce719385de77bbe9065d4df

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 24 | 1 | 36 | 1 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 0 | 0 | 0 | 0 |
| 全体 total | 24 | 1 | 36 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 4 9/4 1/16 roots=1
    主張 claimed NO_SOLUTION NO_SOLUTION 20 135/4 15/16 -
