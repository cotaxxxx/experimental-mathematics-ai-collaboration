# GeoEnclosure 0.5

    problem = 6-6 main
    formula = H=0 horizons; P=0 D-rings; G_Omega,G_lambda,K on x_c; see REGISTRATION.md
    axis 0 = w [0,8/5]
    axis 1 = gamma [0,8]
    claim = Each counted closed cell has a single (h,L,t,s_Omega,s_lambda,s_Q); signs of eikonal expression only.
    boundaries = Closed cells; strict signs and simple roots; shared faces included in both cells
    singularities = x>0; H roots excluded from D; w=0 cell undecided
    excluded = なし
    undecided U_W_ZERO = w=0 belongs to the closed cell; Schwarzschild has zero signs
    undecided U_END = near-zero or tail positivity not certified
    undecided U_H_SCAN = horizon scan incomplete
    undecided U_H_COUNT = horizon count not among registered simple-root patterns
    undecided U_H_GAP = strict negativity of ring polynomial throughout outer horizon window not certified
    undecided U_P_SCAN = ring scan incomplete
    undecided U_P_COUNT = ring count not among registered simple-root patterns
    undecided U_SIGNS = frequency/decrement/ratio comparison not strictly signed
    undecided U_RULE = other required witness endpoint, domain or separation observation not strict
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 8191 / 8191
    limits = 64x64 fixed; no extra cell splitting; split=2 parameter enclosure; x scan depth=14, evals=6000; shrink 12 each end 24 total; eps=2^-2..2^-16; X=16
    backend = stdlib
    ledger_sha256 = 1537ee4d005cd856cfb44525bea2e5dade2ce29f56516e9342d3be0f582f82d5

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3345 | 3345/4096 | 669/64 | 3345/4096 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 751 | 751/4096 | 751/320 | 751/4096 |
| 全体 total | 4096 | 1 | 64/5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 2997 2997/320 2997/4096 0,0,0,none,none,none
    主張 claimed DECIDED ANSWER 99 99/320 99/4096 0,1,1,+,-,+
    主張 claimed DECIDED ANSWER 249 249/320 249/4096 2,1,0,+,-,+
    未決 undecided UNDECIDED U_W_ZERO 64 1/5 1/64 -
    未決 undecided UNDECIDED U_H_SCAN 100 5/16 25/1024 -
    未決 undecided UNDECIDED U_H_GAP 11 11/320 11/4096 -
    未決 undecided UNDECIDED U_P_SCAN 116 29/80 29/1024 -
    未決 undecided UNDECIDED U_SIGNS 460 23/16 115/1024 -
