# GeoEnclosure 0.5

    problem = 6-6 check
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
    ledger_sha256 = e78efd8e8401e5374d2c42f3516f34643b37fa35f63fb35b1076e28014ed9496

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3264 | 51/64 | 51/5 | 51/64 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 832 | 13/64 | 13/5 | 13/64 |
| 全体 total | 4096 | 1 | 64/5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 1152 18/5 9/32 0,0,0,none,none,none
    主張 claimed DECIDED ANSWER 192 3/5 3/64 0,1,1,+,-,+
    主張 claimed DECIDED ANSWER 1728 27/5 27/64 2,1,0,+,+,+
    主張 claimed DECIDED ANSWER 192 3/5 3/64 2,1,0,+,-,+
    未決 undecided UNDECIDED U_W_ZERO 64 1/5 1/64 -
    未決 undecided UNDECIDED U_H_SCAN 128 2/5 1/32 -
    未決 undecided UNDECIDED U_P_SCAN 128 2/5 1/32 -
    未決 undecided UNDECIDED U_SIGNS 512 8/5 1/8 -
