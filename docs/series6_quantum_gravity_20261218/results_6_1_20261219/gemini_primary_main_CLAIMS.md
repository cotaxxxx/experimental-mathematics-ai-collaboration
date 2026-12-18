# GeoEnclosure 0.3

    problem = exp6_1_bonanno_reuter_main
    formula = f(x) = 1 - 2x^2/(x^3 + w(x + gamma))
    axis 0 = w [0,8/5]
    axis 1 = gamma [0,8]
    claim = Count (h, p_u, p_s, a, m_plus, m_minus) on 64x64 cells over [0, 8/5] x [0, 8].
    boundaries = closed 64x64 cells; w=0 undecided; roots counted strictly inside D via monotone endpoint sign and merged-window check
    singularities = Q(x)>0 on x>0; w=0 and x->0+ handled explicitly
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 36327 / 500000
    limits = inner 1D root isolation: max_x_depth=12, max_x_evals=400 (monotone endpoint sign + merged-window check); cell subsplit max_extra_w=2, max_extra_g=2
    backend = stdlib
    ledger_sha256 = 7273cb3412e7092eecc18cb8299d600dc5baffb93c1af3c43683d5510d14ab84

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 7082 | 3541/9082 | 26747/2560 | 26747/32768 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 11082 | 5541/9082 | 6021/2560 | 6021/32768 |
| 全体 total | 18164 | 1 | 64/5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 4522 1241/160 1241/2048 h=0,p_u=0,p_s=0,a=1,m_plus=0,m_minus=0
    主張 claimed DECIDED ANSWER 1532 1843/2560 1843/32768 h=0,p_u=0,p_s=0,a=1,m_plus=1,m_minus=1
    主張 claimed DECIDED ANSWER 1028 631/320 631/4096 h=2,p_u=1,p_s=0,a=0,m_plus=1,m_minus=0
    未決 undecided UNDECIDED BOUNDARY 8383 9343/5120 9343/65536 -
    未決 undecided UNDECIDED SIGN 2699 2699/5120 2699/65536 -
