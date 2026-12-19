# GeoEnclosure 0.3

    problem = exp6_4_main_prod
    formula = m(r)=r^3/(r^3+w(r+gamma)); A(r)=2r^4/S(r)-r^2; E(r)=r^6-r^5+2wr^4+(2g-3)wr^3+(w-4g)wr^2+2gw^2 r+g^2 w^2; Phi(c)=eta_h+a_e^2 c-xi_h^2 c/(1-c), c in {0,1/4,1/2}. Probes: [r_+, P_A(r_+)] where P_A(r_+)>0 <=> k=1.
    axis 0 = w [0,1]
    axis 1 = gamma [0,8]
    claim = Certify (k, e90, e60, e45) on each cell of [0,1]x[0,8] (64x64 grid).
    boundaries = Closed rational cells [i/64,(i+1)/64] x [j/8,(j+1)/8]; a cell is COUNTED iff all sub-leaves agree on (k,e90,e60,e45).
    singularities = r > 0 strictly bounded below by dyadic 2^(-m) <= min(a0/2, 1/2) when k=1, excluding r=0 where w=0 or gamma=0 has multiple roots of E(r); S(r)>=r^3>0.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 22013 / 500000
    limits = max_cell_depth=4 splits; roots1d.isolate(max_depth=24, max_evals=2000, tighten=10); bisect_tighten_steps=10; mean-value form for A and Delta''
    backend = stdlib
    ledger_sha256 = 4a31b413260b02a4e52d3572bedfed14ae675e3c4409f38048d417db988915c4

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 6902 | 6902/11007 | 61431/8192 | 61431/65536 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 4105 | 4105/11007 | 4105/8192 | 4105/65536 |
| 全体 total | 11007 | 1 | 8 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 3133 22909/4096 22909/32768 0,0,0,0
    主張 claimed DECIDED ANSWER 1704 41/32 41/256 1,0,0,0
    主張 claimed DECIDED ANSWER 1211 2567/8192 2567/65536 1,1,0,0
    主張 claimed DECIDED ANSWER 854 1275/4096 1275/32768 1,1,1,0
    未決 undecided UNDECIDED INNER_LIMIT 87 87/8192 87/65536 -
    未決 undecided UNDECIDED SIGN 4018 2009/4096 2009/32768 -
