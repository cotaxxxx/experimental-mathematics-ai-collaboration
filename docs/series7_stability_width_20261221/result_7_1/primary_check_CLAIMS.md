# GeoEnclosure 0.5

    problem = 7-1 check full
    formula = f=1-2x^2/(x^3+w*x+t), t=0. H,A,P,M as registered. Probes: w, positive windows and successive differences.
    axis 0 = w [0,8/5]
    axis 1 = gamma_grid [0,8]
    claim = Local band types under REGISTRATION.md. Widths computed separately.
    boundaries = Closed cells, strict sigma, include static S
    singularities = x>0 only
    excluded = なし
    undecided U_EDGE = w includes zero
    undecided U_SCAN = no complete simple root cover
    undecided U_ORDER = unregistered pattern or windows overlap
    undecided U_SKIP = outside trial sample
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 11519 / 32767
    limits = 64x64 then depth 2. isolate depth 9 evals 1200 per scan, shrink 10 per side.
    backend = stdlib
    ledger_sha256 = 533b081fd89b2f63e2eacf36cac4e58912ae7b46fbb9157730ac6344cd135d6d

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 4544 | 71/90 | 117/10 | 117/128 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 1216 | 19/90 | 11/10 | 11/128 |
| 全体 total | 5760 | 1 | 64/5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 2560 147/20 147/256 BH
    主張 claimed DECIDED ANSWER 384 11/10 11/128 ONE
    主張 claimed DECIDED ANSWER 896 7/5 7/64 PAIR
    主張 claimed DECIDED ANSWER 704 37/20 37/256 SPLIT
    未決 undecided UNDECIDED U_EDGE 64 1/5 1/64 -
    未決 undecided UNDECIDED U_SCAN 1152 9/10 9/128 -
