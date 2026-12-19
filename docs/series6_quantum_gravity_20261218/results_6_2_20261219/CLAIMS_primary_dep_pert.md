# GeoEnclosure 0.3

    problem = Experiment 6-2 v3 / DEP perturbative (full)
    formula = DEP perturbative (Eqs. 35-36) at N_V=12: bG=2G+G^2/(6pi)*A, bL=-2L+G/(4pi)*B+GL/(6pi)*C; box B=[1/16,64]x[-64,15/32]
    axis 0 = N_S [0,64]
    axis 1 = N_D [0,32]
    claim = Count all simple fixed points (n) and critical-exponent types (r_pp, r_pm, r_mm, c_p, c_m) and boundary winding W in B uniformly over each parameter cell.
    boundaries = Closed parameter cells [i,i+1]x[j/2,(j+1)/2] and closed box B=[1/16,64]x[-64,15/32]; cells with possible roots on dB are UNDECIDED.
    singularities = G=0 and L=1/2 lie outside B (G>=1/16, u=1-2L>=1/16); degenerate roots or det M=0 or disc=0 or Re(theta)=0 are UNDECIDED.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 14523 / 50000
    limits = 2D box search (2x2 dyadic-G x dyadic-u initial tiles): max 3000 boxes, max depth 16, max 4 hull-merge rounds, max 6 Krawczyk contractions; type non-degeneracy sub-cover: max depth 2; boundary dB (42 dyadic-G/u segments): max depth 14 per segment; parameter sub-split: max +2 levels per cell.
    backend = stdlib
    ledger_sha256 = 424a9fd6742c4a4843a4bd386fe22c96d0ac379f445fb6bc6209a549f6de2668

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 4509 | 4509/7262 | 13631/8 | 13631/16384 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 2753 | 2753/7262 | 2753/8 | 2753/16384 |
| 全体 total | 7262 | 1 | 2048 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 33 33/8 33/16384 n=1;r_pp=0;r_pm=1;r_mm=0;c_p=0;c_m=0;W=-1
    主張 claimed DECIDED ANSWER 2408 5831/8 5831/16384 n=1;r_pp=1;r_pm=0;r_mm=0;c_p=0;c_m=0;W=1
    主張 claimed NO_SOLUTION NO_SOLUTION 2068 7767/8 7767/16384 -
    未決 undecided UNDECIDED BOUNDARY 480 60 15/512 -
    未決 undecided UNDECIDED INNER_LIMIT 1775 1775/8 1775/16384 -
    未決 undecided UNDECIDED SIGN 498 249/4 249/8192 -
