# GeoEnclosure 0.3

    problem = Experiment 6-2 v3 / DEP 1-loop type II (full)
    formula = DEP 1-loop type II d=4 (Eqs. 21-34,48) at N_V=12; F=(bG/G,bL) on box B=[1/16,64]x[-64,15/32]
    axis 0 = N_S [0,64]
    axis 1 = N_D [0,32]
    claim = Count all simple fixed points (n) and critical-exponent types (r_pp, r_pm, r_mm, c_p, c_m) and boundary winding W in B uniformly over each parameter cell.
    boundaries = Closed parameter cells [i,i+1]x[j/2,(j+1)/2] and closed box B=[1/16,64]x[-64,15/32]; cells with possible roots on dB are UNDECIDED.
    singularities = G=0 and L=1/2 lie outside B (G>=1/16, u=1-2L>=1/16); degenerate roots or det M=0 or disc=0 or Re(theta)=0 are UNDECIDED.
    excluded = なし
    evidence_grade = DIAGNOSTIC_ONLY
    calls = 16601 / 50000
    limits = 2D box search (2x2 dyadic-G x dyadic-u initial tiles): max 3000 boxes, max depth 16, max 4 hull-merge rounds, max 6 Krawczyk contractions; type non-degeneracy sub-cover: max depth 2; boundary dB (42 dyadic-G/u segments): max depth 14 per segment; parameter sub-split: max +2 levels per cell.
    backend = stdlib
    ledger_sha256 = 7ca9d17e1aab11b6a964a5d5e21753d477c8e9b8792ef5c71294aea0b7715f20

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3637 | 3637/8301 | 1465 | 1465/2048 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 4664 | 4664/8301 | 583 | 583/2048 |
| 全体 total | 8301 | 1 | 2048 | 1 |

## 内訳

    主張 claimed DECIDED ANSWER 720 1001/8 1001/16384 n=1;r_pp=1;r_pm=0;r_mm=0;c_p=0;c_m=0;W=1
    主張 claimed NO_SOLUTION NO_SOLUTION 2917 10719/8 10719/16384 -
    未決 undecided UNDECIDED BOUNDARY 1236 309/2 309/4096 -
    未決 undecided UNDECIDED INNER_LIMIT 3428 857/2 857/4096 -
