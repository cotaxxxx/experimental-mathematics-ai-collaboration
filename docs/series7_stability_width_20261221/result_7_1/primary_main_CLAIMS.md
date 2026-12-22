# GeoEnclosure 0.5

    problem = 7-1 main full
    formula = f=1-2x^2/(x^3+w*x+t), t=w*gamma_grid. H,A,P,M as registered. Probes: w, positive windows and successive differences.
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
    calls = 11567 / 32767
    limits = 64x64 then depth 2. isolate depth 9 evals 1200 per scan, shrink 10 per side.
    backend = stdlib
    ledger_sha256 = 2d25b53a7511080651dfeb7c4cd92f6fa6e59b7d0d09ffa18859cea2e5deb999

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3980 | 995/1446 | 3597/320 | 3597/4096 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 1804 | 451/1446 | 499/320 | 499/4096 |
| 全体 total | 5784 | 1 | 64/5 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 713 161/80 161/1024 BH
    主張 claimed DECIDED ANSWER 2662 161/20 161/256 ONE
    主張 claimed DECIDED ANSWER 50 5/128 25/8192 PAIR
    主張 claimed DECIDED ANSWER 555 729/640 729/8192 SPLIT
    未決 undecided UNDECIDED U_EDGE 64 1/5 1/64 -
    未決 undecided UNDECIDED U_SCAN 1470 147/128 735/8192 -
    未決 undecided UNDECIDED U_ORDER 270 27/128 135/8192 -
