# GeoEnclosure 0.3

    problem = exp6_1_bonanno_reuter_gamma0
    formula = f0(x) = 1 - 2x/(x^2 + w) (gamma = 0)
    axis 0 = w [0,8/5]
    axis 1 = gamma [0,8]
    claim = Count (h, p_u, p_s, a, m_plus, m_minus) on 64x64 cells over [0, 8/5] x [0, 8].
    boundaries = closed 64x64 cells; w=0 undecided; roots counted strictly inside D via monotone endpoint sign and merged-window check
    singularities = Q(x)>0 on x>0; w=0 and x->0+ handled explicitly
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 30847 / 500000
    limits = inner 1D root isolation: max_x_depth=12, max_x_evals=400 (monotone endpoint sign + merged-window check); cell subsplit max_extra_w=4, max_extra_g=0
    backend = stdlib
    ledger_sha256 = 7b2ac33961de4021913564b97882491193606a5d240996e0e306cfdae0ccf374

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 9984 | 156/241 | 231/20 | 231/256 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 5440 | 85/241 | 5/4 | 25/256 |
| 全体 total | 15424 | 1 | 64/5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 448 9/8 45/512 h=0,p_u=0,p_s=0,a=1,m_plus=0,m_minus=0
    主張 claimed DECIDED ANSWER 2368 133/80 133/1024 h=0,p_u=0,p_s=0,a=1,m_plus=1,m_minus=1
    主張 claimed DECIDED ANSWER 3712 89/80 89/1024 h=0,p_u=1,p_s=1,a=1,m_plus=1,m_minus=0
    主張 claimed DECIDED ANSWER 3456 153/20 153/256 h=2,p_u=1,p_s=0,a=0,m_plus=1,m_minus=0
    未決 undecided UNDECIDED BOUNDARY 4608 87/80 87/1024 -
    未決 undecided UNDECIDED SIGN 832 13/80 13/1024 -
