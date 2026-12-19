# GeoEnclosure 0.3

    problem = exp6_4_check_prod
    formula = m(r)=r^3/(r^3+w*r), gamma=0; A(r)=2r^4/S(r)-r^2; E(r)=r^6-r^5+2wr^4-3wr^3+w^2 r^2; Phi(c)=eta_h+a_e^2 c-xi_h^2 c/(1-c), c in {0,1/4,1/2}. Probes: [r_+, P_A(r_+)] where P_A(r_+)>0 <=> k=1.
    axis 0 = w [0,1]
    claim = Certify (k, e90, e60, e45) on each cell of [0,1]x[0,8] (64x64 grid).
    boundaries = Closed rational cells [i/64,(i+1)/64] x [j/8,(j+1)/8]; a cell is COUNTED iff all sub-leaves agree on (k,e90,e60,e45).
    singularities = r > 0 strictly bounded below by dyadic 2^(-m) <= min(a0/2, 1/2) when k=1, excluding r=0 where w=0 or gamma=0 has multiple roots of E(r); S(r)>=r^3>0.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 209 / 500000
    limits = max_cell_depth=4 splits; roots1d.isolate(max_depth=24, max_evals=2000, tighten=10); bisect_tighten_steps=10; mean-value form for A and Delta''
    backend = stdlib
    ledger_sha256 = 16e487d8fe45de8831dc8f7a3be84ab93661c6ae238cb6e84d7dff33b4b68ae8

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 94 | 94/105 | 1013/1024 | 1013/1024 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 11 | 11/105 | 11/1024 | 11/1024 |
| 全体 total | 105 | 1 | 1 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 36 429/1024 429/1024 1,0,0,0
    主張 claimed DECIDED ANSWER 32 135/512 135/512 1,1,0,0
    主張 claimed DECIDED ANSWER 26 157/512 157/512 1,1,1,0
    未決 undecided UNDECIDED SIGN 11 11/1024 11/1024 -
